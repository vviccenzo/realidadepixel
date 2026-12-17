#!/usr/bin/env python3
"""voz.py: voz do ElevenLabs -> words.json/scenes.json -> mixagem -> vídeo final.

Subcomandos:
  tts      Gera a voz cena por cena no ElevenLabs (endpoint /with-timestamps) e escreve
           voz.mp3 + words.json + scenes.json, com tempos reais tirados do próprio áudio.
  alinhar  Para um áudio que você baixou do site (sem tempos): corta a fala por silêncio
           (RMS -38 dB) e distribui as palavras do roteiro nos trechos (programação dinâmica).
  mix      Voz + música + efeitos -> mix.wav a -14 LUFS, pico <= -1 dBTP.
  mux      Junta vídeo (sem áudio) + mix.wav -> mp4 final (vídeo copiado, AAC 256k 48 kHz).
  medir    Mostra LUFS integrado e true peak de um arquivo.

Formato do roteiro (roteiro.txt): uma cena por bloco, começando com "# nome_da_cena".
Tags do v3 ([serious], [dramatic]) são enviadas ao TTS, mas saem da legenda.

    # hook
    [serious] Dá pra virar um dragão gigante comendo uma fruta?...
    # fruta
    Primeiro... a fruta.

Requer: ffmpeg no PATH, numpy, requests (só para tts). Chave em ELEVENLABS_API_KEY.
"""
import argparse, base64, json, os, re, subprocess, sys, tempfile, wave
import numpy as np

TAG = re.compile(r'\[[^\]]*\]')


# ---------------------------------------------------------------- roteiro
def ler_roteiro(path):
    cenas, nome, linhas = [], None, []
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('#'):
            if nome is not None: cenas.append((nome, ' '.join(linhas).strip()))
            nome, linhas = ln.lstrip('#').strip(), []
        elif ln.strip():
            linhas.append(ln.strip())
    if nome is not None: cenas.append((nome, ' '.join(linhas).strip()))
    if not cenas: sys.exit('roteiro sem cenas: comece cada cena com "# nome"')
    return cenas


def palavras_legenda(txt):
    return [w for w in TAG.sub(' ', txt).split() if re.search(r'\w', w)]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: sys.exit(f'falhou: {" ".join(cmd)}\n{r.stderr[-2000:]}')
    return r.stderr


def duracao(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout
    return float(out.strip())


# ---------------------------------------------------------------- tts (ElevenLabs)
def tts_cena(texto, voice, model, key, stability):
    import requests
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_192'
    body = dict(text=texto, model_id=model, voice_settings=dict(stability=stability, similarity_boost=0.75))
    r = requests.post(url, json=body, headers={'xi-api-key': key}, timeout=300)
    if r.status_code != 200: sys.exit(f'ElevenLabs {r.status_code}: {r.text[:500]}')
    j = r.json()
    al = j.get('alignment') or j.get('normalized_alignment')
    return base64.b64decode(j['audio_base64']), al


def palavras_do_alinhamento(al):
    """Agrupa caracteres em palavras (separadas por espaço); descarta [tags] e símbolos soltos."""
    out, cur, t0, t1, dentro_tag = [], '', None, None, False
    for ch, a, b in zip(al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']):
        if ch == '[': dentro_tag = True
        if dentro_tag:
            if ch == ']': dentro_tag = False
            continue
        if ch.isspace():
            if cur: out.append((cur, t0, t1))
            cur, t0 = '', None
            continue
        if t0 is None: t0 = a
        cur += ch; t1 = b
    if cur: out.append((cur, t0, t1))
    return [(w, a, b) for w, a, b in out if re.search(r'\w', w)]


def cmd_tts(a):
    key = os.environ.get('ELEVENLABS_API_KEY') or sys.exit('defina ELEVENLABS_API_KEY')
    cenas = ler_roteiro(a.roteiro)
    tmp = tempfile.mkdtemp(prefix='voz_')
    pad = a.respiro
    words, scenes, lista, t = [], {}, [], 0.0
    for i, (nome, txt) in enumerate(cenas):
        mp3, al = tts_cena(txt, a.voice, a.model, key, a.stability)
        f = os.path.join(tmp, f'{i:02d}.mp3'); open(f, 'wb').write(mp3)
        wv = os.path.join(tmp, f'{i:02d}.wav')
        run(['ffmpeg', '-y', '-v', 'error', '-i', f, '-ar', '48000', '-ac', '1', wv])
        d = duracao(wv)
        scenes[nome] = round(t, 3)
        for w, x0, x1 in palavras_do_alinhamento(al):
            words.append(dict(w=w, t0=round(t + x0, 3), t1=round(t + x1, 3)))
        lista.append(wv); t += d
        gap = pad if i < len(cenas) - 1 else a.cauda
        if gap > 0:
            s = os.path.join(tmp, f'{i:02d}_sil.wav')
            run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', str(gap), s])
            lista.append(s); t += gap
        print(f'{nome:12s} {scenes[nome]:7.2f}s  ({d:.2f}s de fala)')
    scenes['_end'] = round(t, 3)
    cat = os.path.join(tmp, 'lista.txt')
    open(cat, 'w').write(''.join(f"file '{p}'\n" for p in lista))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', cat, '-c:a', 'pcm_s16le', a.saida])
    json.dump(words, open(os.path.join(a.pasta, 'words.json'), 'w'), ensure_ascii=False)
    json.dump(scenes, open(os.path.join(a.pasta, 'scenes.json'), 'w'))
    print(f'ok: {a.saida}  {len(words)} palavras  duração {t:.2f}s')


# ---------------------------------------------------------------- alinhar (áudio sem tempos)
def segmentos(audio, limiar=-38.0, gap_min=0.25, seg_min=0.15):
    tmp = tempfile.mktemp(suffix='.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-i', audio, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', tmp])
    with wave.open(tmp) as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp)
    hop = 320  # 20 ms
    n = len(x) // hop
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms)
    voz = db > limiar
    segs, ini = [], None
    for i, v in enumerate(np.append(voz, False)):
        if v and ini is None: ini = i
        if not v and ini is not None: segs.append([ini * 0.02, i * 0.02]); ini = None
    fund = []
    for s in segs:
        if fund and s[0] - fund[-1][1] < gap_min: fund[-1][1] = s[1]
        else: fund.append(s)
    return [(round(a, 3), round(b, 3)) for a, b in fund if b - a >= seg_min]


def silabas(w):
    w = re.sub(r'[^a-záéíóúâêôãõàçü]', '', w.lower())
    return max(len(re.findall(r'[aeiouáéíóúâêôãõàü]+', w)), 1)


def pontuacao(w):
    if w.endswith(('...', '?', '.', ':', '!')): return 0.0
    if w.endswith(','): return 0.3
    return 1.0


def distribuir(words, segs):
    """Programação dinâmica: cada trecho de fala recebe um bloco contínuo de palavras,
    com custo pela diferença entre duração real e duração esperada (sílabas)."""
    sy = np.array([silabas(w) for w in words], float)
    D = np.array([b - a for a, b in segs])
    k = D.sum() / sy.sum()
    W, S = len(words), len(segs)
    if S > W: sys.exit(f'{S} trechos de fala para {W} palavras: aumente --gap-min')
    cs = np.concatenate([[0], np.cumsum(sy)])
    INF = 1e18
    dp = np.full((S + 1, W + 1), INF); bk = np.zeros((S + 1, W + 1), int); dp[0, 0] = 0
    for s in range(1, S + 1):
        for j in range(1, W + 1):
            best, bi = INF, -1
            for i in range(max(0, j - 25), j):
                if dp[s - 1, i] >= INF: continue
                esp = (cs[j] - cs[i]) * k
                c = ((D[s - 1] - esp) / max(0.25, 0.25 * esp + 0.2)) ** 2
                if s < S: c += 6 * pontuacao(words[j - 1])
                if dp[s - 1, i] + c < best: best, bi = dp[s - 1, i] + c, i
            dp[s, j], bk[s, j] = best, bi
    j, grupos = W, []
    for s in range(S, 0, -1):
        i = bk[s, j]; grupos.append((i, j)); j = i
    grupos = grupos[::-1]
    out = []
    for (i, j), (a, b) in zip(grupos, segs):
        tot, t = cs[j] - cs[i], a
        for w in range(i, j):
            d = (b - a) * sy[w] / tot
            out.append(dict(w=words[w], t0=round(t, 3), t1=round(t + d, 3))); t += d
    return out, grupos


def cmd_alinhar(a):
    cenas = ler_roteiro(a.roteiro)
    words, inicio_cena = [], []
    for nome, txt in cenas:
        inicio_cena.append((nome, len(words))); words += palavras_legenda(txt)
    segs = segmentos(a.audio, a.limiar, a.gap_min)
    out, grupos = distribuir(words, segs)
    scenes = {nome: round(max(0.0, out[idx]['t0'] - 0.15), 3) for nome, idx in inicio_cena}
    scenes[cenas[0][0]] = 0.0
    scenes['_end'] = round(duracao(a.audio), 3)
    json.dump(out, open(os.path.join(a.pasta, 'words.json'), 'w'), ensure_ascii=False)
    json.dump(segs, open(os.path.join(a.pasta, 'segs.json'), 'w'))
    json.dump(scenes, open(os.path.join(a.pasta, 'scenes.json'), 'w'))
    for (i, j), (x, y) in zip(grupos, segs): print(f'{x:7.2f}-{y:7.2f}  {" ".join(words[i:j])}')
    print('ok:', len(segs), 'trechos,', len(out), 'palavras. Confira os trechos acima.')


# ---------------------------------------------------------------- mix
def medir(path):
    e = run(['ffmpeg', '-i', path, '-af', 'loudnorm=print_format=summary', '-f', 'null', '-'])
    I = float([l for l in e.splitlines() if 'Input Integrated' in l][0].split()[-2])
    TP = float([l for l in e.splitlines() if 'Input True Peak' in l][0].split()[-2])
    return I, TP


def cmd_mix(a):
    ins, chains, nomes = [], [], []
    k = 0
    if a.voz:
        ins += ['-i', a.voz]
        chains.append(f'[{k}]aformat=channel_layouts=mono,aresample=48000,highpass=f=80,'
                      f'acompressor=threshold=-20dB:ratio=3:attack=5:release=120,pan=stereo|c0=c0|c1=c0,asplit=2[v][vsc]')
        k += 1
    if a.musica:
        ins += ['-i', a.musica]
        chains.append(f'[{k}]aresample=48000,aformat=channel_layouts=stereo,volume={a.musica_db}dB[m0]')
        if a.voz:
            chains.append('[m0][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[m]')
        else:
            chains.append('[m0]anull[m]')
        nomes.append('[m]'); k += 1
    elif a.voz:
        chains.append('[vsc]anullsink')
    if a.sfx:
        ins += ['-i', a.sfx]
        chains.append(f'[{k}]aresample=48000,aformat=channel_layouts=stereo,volume={a.sfx_db}dB[s]')
        nomes.append('[s]'); k += 1
    if a.voz: nomes.insert(0, '[v]')
    if not nomes: sys.exit('passe ao menos --voz, --musica ou --sfx')
    base = ';'.join(chains)
    g = 0.0
    for it in range(6):
        fc = (base + ';' + ''.join(nomes) + f'amix=inputs={len(nomes)}:normalize=0:duration=longest,volume={g}dB,'
              'aresample=192000,alimiter=limit=0.75:attack=2:release=60:level=false,aresample=48000[o]')
        run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', fc, '-map', '[o]', '-ar', '48000', '-ac', '2', a.saida])
        I, TP = medir(a.saida)
        print(f'ganho {g:+.1f} dB -> {I:.1f} LUFS, pico {TP:.1f} dBTP')
        if abs(I - a.alvo) < 0.3 and TP <= -1.0: break
        g += a.alvo - I
    print('ok:', a.saida)


def cmd_mux(a):
    run(['ffmpeg', '-y', '-v', 'error', '-i', a.video, '-i', a.audio, '-map', '0:v', '-map', '1:a',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-shortest', a.saida])
    print('ok:', a.saida, f'{duracao(a.saida):.2f}s')


def cmd_medir(a):
    I, TP = medir(a.arquivo); print(f'{I:.1f} LUFS  {TP:.1f} dBTP')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest='cmd', required=True)
    t = sp.add_parser('tts'); t.add_argument('roteiro'); t.add_argument('--voice', required=True)
    t.add_argument('--model', default='eleven_v3'); t.add_argument('--stability', type=float, default=0.5)
    t.add_argument('--respiro', type=float, default=0.45, help='silêncio entre cenas (s)')
    t.add_argument('--cauda', type=float, default=0.8, help='silêncio no fim (s)')
    t.add_argument('--saida', default='voz.wav'); t.add_argument('--pasta', default='.')
    t.set_defaults(f=cmd_tts)
    al = sp.add_parser('alinhar'); al.add_argument('audio'); al.add_argument('roteiro')
    al.add_argument('--limiar', type=float, default=-38.0); al.add_argument('--gap-min', type=float, default=0.25)
    al.add_argument('--pasta', default='.'); al.set_defaults(f=cmd_alinhar)
    m = sp.add_parser('mix'); m.add_argument('--voz'); m.add_argument('--musica'); m.add_argument('--sfx')
    m.add_argument('--musica-db', type=float, default=-13); m.add_argument('--sfx-db', type=float, default=-8)
    m.add_argument('--alvo', type=float, default=-14); m.add_argument('--saida', default='mix.wav')
    m.set_defaults(f=cmd_mix)
    x = sp.add_parser('mux'); x.add_argument('video'); x.add_argument('audio'); x.add_argument('--saida', default='final.mp4')
    x.set_defaults(f=cmd_mux)
    md = sp.add_parser('medir'); md.add_argument('arquivo'); md.set_defaults(f=cmd_medir)
    a = p.parse_args(); a.f(a)


if __name__ == '__main__':
    main()
