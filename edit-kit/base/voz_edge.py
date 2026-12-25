#!/usr/bin/env python3
"""voz_edge.py: narração grátis com edge-tts para o realidadepixel.

Substitui o `voz.py tts` (ElevenLabs) e gera os MESMOS arquivos:
  voz.wav      voz mono 48 kHz, todas as cenas em sequência
  words.json   [{"w": "palavra,", "t0": s, "t1": s}, ...]  (pontuação colada)
  scenes.json  {"nome_da_cena": inicio_s, ..., "_end": duracao_total}

Depois disso o fluxo continua igual: `voz.py mix`, `voz.py mux`, `voz.py medir`,
ou copiar words.json e scenes.json para a pasta do episódio e renderizar.

Uso:
  python voz_edge.py tts roteiro.txt [--voice pt-BR-AntonioNeural] [--rate +0%]
                     [--pitch +0Hz] [--respiro 0.45] [--cauda 0.8] [--saida voz.wav]
  python voz_edge.py previa voz.wav words.json scenes.json [--saida previa.mp4]
  python voz_edge.py vozes

Requisitos: pip install edge-tts numpy pillow ; ffmpeg no PATH.
"""
import argparse
import asyncio
import json
import os
import re
import subprocess
import sys
import wave

import numpy as np

SR = 48000
TAG_RE = re.compile(r"\[[^\]]*\]")


# ---------------------------------------------------------------- roteiro
def ler_roteiro(caminho):
    """Lê blocos '# nome' do roteiro. Retorna [(nome, texto_sem_tags)]."""
    cenas, nome, linhas = [], None, []
    tinha_tag = False
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            s = linha.strip()
            if s.startswith("#"):
                if nome is not None:
                    cenas.append((nome, " ".join(linhas)))
                nome, linhas = s.lstrip("#").strip(), []
            elif s:
                if TAG_RE.search(s):
                    tinha_tag = True
                linhas.append(s)
    if nome is not None:
        cenas.append((nome, " ".join(linhas)))
    if tinha_tag:
        print("aviso: o edge-tts não entende [serious]/[dramatic]; as tags foram removidas.")
    out = []
    for nome, txt in cenas:
        txt = re.sub(r"\s+", " ", TAG_RE.sub("", txt)).strip()
        if txt:
            out.append((nome, txt))
    if not out:
        sys.exit("roteiro sem cenas: use blocos que começam com '# nome_da_cena'")
    return out


def tokens_do_texto(txt):
    """Palavras do roteiro com a pontuação colada ("dragão?", "fogo...")."""
    toks = []
    for t in txt.split():
        if not any(c.isalnum() for c in t) and toks:
            toks[-1] += t          # "..." ou "—" solto vai para a palavra anterior
        elif any(c.isalnum() for c in t):
            toks.append(t)
    return toks


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


# ---------------------------------------------------------------- edge-tts
async def _sintetizar(texto, voz, rate, pitch, proxy):
    import edge_tts
    com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch,
                               boundary="WordBoundary", proxy=proxy)
    mp3, bounds = bytearray(), []
    async for ch in com.stream():
        if ch["type"] == "audio":
            mp3 += ch["data"]
        elif ch["type"] == "WordBoundary":
            t0 = ch["offset"] / 1e7
            bounds.append((ch["text"], t0, t0 + ch["duration"] / 1e7))
    return bytes(mp3), bounds


def decodificar(mp3):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-f", "f32le",
                        "-ac", "1", "-ar", str(SR), "pipe:1"],
                       input=mp3, capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32)


def casar_palavras(toks, bounds, cena):
    """Associa cada palavra do roteiro (com pontuação) aos tempos do edge-tts."""
    words, j = [], 0
    for tok in toks:
        alvo, acc, t0, t1 = norm(tok), "", None, None
        while j < len(bounds) and len(acc) < len(alvo):
            txt, a, b = bounds[j]
            acc += norm(txt)
            t0 = a if t0 is None else t0
            t1 = b
            j += 1
        if t0 is None:  # acabaram os tempos: encosta no fim
            ult = words[-1]["t1"] if words else 0.0
            t0, t1 = ult, ult + 0.25
            print(f"  aviso [{cena}]: sem tempo para '{tok}', estimado")
        elif acc != alvo:
            print(f"  aviso [{cena}]: '{tok}' casou com '{acc}' (confira)")
        words.append({"w": tok, "t0": round(t0, 3), "t1": round(t1, 3)})
    if j < len(bounds):
        print(f"  aviso [{cena}]: {len(bounds) - j} tempos sobraram sem palavra")
    return words


def cmd_tts(a):
    cenas = ler_roteiro(a.roteiro)
    proxy = a.proxy or os.environ.get("HTTPS_PROXY") or None
    pasta = os.path.dirname(os.path.abspath(a.saida))
    partes, words, scenes, t = [], [], {}, 0.0
    total_chars = 0
    for i, (nome, txt) in enumerate(cenas):
        total_chars += len(txt)
        mp3, bounds = asyncio.run(_sintetizar(txt, a.voice, a.rate, a.pitch, proxy))
        if not mp3:
            sys.exit(f"cena '{nome}': o edge-tts não devolveu áudio")
        audio = decodificar(mp3)
        dur = len(audio) / SR
        scenes[nome] = round(t, 3)
        for w in casar_palavras(tokens_do_texto(txt), bounds, nome):
            w["t0"] = round(w["t0"] + t, 3)
            w["t1"] = round(w["t1"] + t, 3)
            words.append(w)
        partes.append(audio)
        t += dur
        pausa = a.cauda if i == len(cenas) - 1 else a.respiro
        partes.append(np.zeros(int(round(pausa * SR)), dtype=np.float32))
        t += pausa
        print(f"  {nome:<20} {scenes[nome]:7.2f}s  fala {dur:5.2f}s  {len(bounds)} palavras")
    scenes["_end"] = round(t, 3)

    pcm = np.clip(np.concatenate(partes), -1, 1)
    with wave.open(a.saida, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes((pcm * 32767).astype("<i2").tobytes())
    with open(os.path.join(pasta, "words.json"), "w", encoding="utf-8") as f:
        json.dump(words, f, ensure_ascii=False, indent=1)
    with open(os.path.join(pasta, "scenes.json"), "w", encoding="utf-8") as f:
        json.dump(scenes, f, ensure_ascii=False, indent=1)
    print(f"ok: {a.saida} ({t:.2f}s), words.json ({len(words)} palavras), "
          f"scenes.json ({len(cenas)} cenas), {total_chars} caracteres, custo zero")


def cmd_vozes(a):
    proxy = a.proxy or os.environ.get("HTTPS_PROXY") or None

    async def lst():
        import edge_tts
        return await edge_tts.list_voices(proxy=proxy)
    for v in sorted(asyncio.run(lst()), key=lambda v: v["ShortName"]):
        if v["Locale"].startswith("pt-"):
            print(f'{v["ShortName"]:<34} {v["Gender"]}')


# ---------------------------------------------------------------- prévia
def blocos_legenda(words, cabe):
    """Regra da subtitles() do motor: até 6 palavras, fecha em . ? : e em ...
    com 2+ palavras, e só enquanto cabe em 2 linhas."""
    blocos, cur = [], []
    for w in words:
        if cur and (len(cur) == 6 or not cabe(cur + [w])):
            blocos.append(cur)
            cur = []
        cur.append(w)
        p = w["w"]
        if p.endswith(("...", "…")):
            if len(cur) >= 2:
                blocos.append(cur)
                cur = []
        elif p.endswith((".", "?", ":", "!")):
            blocos.append(cur)
            cur = []
    if cur:
        blocos.append(cur)
    return blocos


def cmd_previa(a):
    """Vídeo de teste 1080x1920 só com a legenda com efeito de leitura e o nome
    da cena. NÃO é o motor: serve para conferir os tempos antes de renderizar."""
    from PIL import Image, ImageDraw, ImageFont
    words = json.load(open(a.words, encoding="utf-8"))
    scenes = json.load(open(a.scenes, encoding="utf-8"))
    W, H, ESC, FPS = 270, 480, 4, 30
    fonte = ImageFont.truetype(a.fonte, 12)
    fonte_p = ImageFont.truetype(a.fonte, 9)
    LARG, Y = 178, 274
    esp = fonte.getlength(" ")

    def linhas(bl):
        out, lin, x = [], [], 0.0
        for w in bl:
            lw = fonte.getlength(w["w"].upper())
            if lin and x + esp + lw > LARG:
                out.append(lin)
                lin, x = [], 0.0
            x += (esp if lin else 0) + lw
            lin.append(w)
        if lin:
            out.append(lin)
        return out

    blocos = blocos_legenda(words, lambda bl: len(linhas(bl)) <= 2)
    janelas = []
    for i, bl in enumerate(blocos):
        ini = bl[0]["t0"] - 0.05
        fim = bl[-1]["t1"] + 0.7
        if i + 1 < len(blocos):
            fim = min(fim, blocos[i + 1][0]["t0"] - 0.05)
        janelas.append((ini, fim, bl))
    ordem = sorted((v, k) for k, v in scenes.items() if k != "_end")
    dur = scenes["_end"]
    DESTAQUE, BRANCO, CINZA, ESCURO = (255, 150, 40), (250, 250, 250), (120, 120, 135), (12, 10, 24)

    def texto(d, xy, s, cor, f):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx or dy:
                    d.text((xy[0] + dx, xy[1] + dy), s, font=f, fill=ESCURO)
        d.text(xy, s, font=f, fill=cor)

    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "pipe:0", "-i", a.voz,
         "-vf", f"scale={W*ESC}:{H*ESC}:flags=neighbor",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-af", "loudnorm=I=-14:TP=-1", "-c:a", "aac", "-b:a", "256k", "-ar", "48000",
         "-ac", "2", "-shortest", a.saida], stdin=subprocess.PIPE)
    for n in range(int(dur * FPS) + 1):
        t = n / FPS
        im = Image.new("RGB", (W, H), (34, 30, 58))
        d = ImageDraw.Draw(im)
        d.fontmode = "1"  # sem antialias: visual pixel art
        cena = next((k for v, k in reversed(ordem) if v <= t), ordem[0][1])
        texto(d, (16, 70), f"cena: {cena}", (190, 190, 210), fonte_p)
        texto(d, (16, 82), f"{t:5.2f}s", (190, 190, 210), fonte_p)
        for ini, fim, bl in janelas:
            if ini <= t < fim:
                for li, lin in enumerate(linhas(bl)):
                    largura = sum(fonte.getlength(w["w"].upper()) for w in lin) + esp * (len(lin) - 1)
                    x = (W - largura) / 2
                    for w in lin:
                        s = w["w"].upper()
                        if w["t0"] <= t < max(w["t1"], w["t0"] + 0.12):
                            cor = DESTAQUE
                        elif t >= w["t1"]:
                            cor = BRANCO
                        else:
                            cor = CINZA
                        texto(d, (round(x), Y + li * 15), s, cor, fonte)
                        x += fonte.getlength(s) + esp
                break
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    ff.wait()
    print(f"ok: {a.saida}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tts", help="gera voz.wav, words.json e scenes.json")
    t.add_argument("roteiro")
    t.add_argument("--voice", default="pt-BR-AntonioNeural")
    t.add_argument("--rate", default="+0%", help="ex.: +10%% ou -10%%")
    t.add_argument("--pitch", default="+0Hz", help="ex.: -5Hz")
    t.add_argument("--respiro", type=float, default=0.45)
    t.add_argument("--cauda", type=float, default=0.8)
    t.add_argument("--saida", default="voz.wav")
    t.add_argument("--proxy", default=None)
    pv = sub.add_parser("previa", help="vídeo de teste com a legenda sincronizada")
    pv.add_argument("voz")
    pv.add_argument("words")
    pv.add_argument("scenes")
    pv.add_argument("--saida", default="previa.mp4")
    pv.add_argument("--fonte", default="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    v = sub.add_parser("vozes", help="lista as vozes em português")
    v.add_argument("--proxy", default=None)
    a = p.parse_args()
    {"tts": cmd_tts, "previa": cmd_previa, "vozes": cmd_vozes}[a.cmd](a)


if __name__ == "__main__":
    main()
