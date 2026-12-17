#!/usr/bin/env python3
"""resync.py: re-sincroniza um episódio 2D já pronto com uma narração nova.

Episódios antigos (tornado, bolso, digital) têm tempos absolutos no código, ligados à
fala estimada. Em vez de reescrever cada tempo, este script:

1. casa as palavras em comum entre a narração antiga (words_antigo.json) e a nova
   (words.json gerado pelo voz_edge.py) e monta um mapa de tempo novo -> antigo;
2. renderiza cada quadro novo t chamando frame(mapa(t)) do episódio, ou seja, a
   animação, os títulos e o Watt andam no ritmo da voz nova;
3. desenha a legenda com as palavras novas, no tempo real t;
4. roda o script de áudio do episódio com os tempos dos efeitos e da música
   convertidos para a linha do tempo nova.

Uso, de dentro da pasta do episódio:
  python resync.py mapa  MODULO                       # mostra o mapa e as cenas
  python resync.py render MODULO A B tag              # parte do vídeo (A e B no tempo novo)
  python resync.py stills MODULO 1,10.5               # PNGs para revisar
  python resync.py audio MODULO script_de_audio.py    # gera sfx.wav/som2.wav e musica.wav

Arquivos esperados na pasta: words_antigo.json (narração antiga, a que o episódio
usa para os tempos) e words_voz.json (narração nova).
"""
import difflib, importlib, json, os, pickle, runpy, subprocess, sys
import numpy as np

HERE = os.getcwd()
sys.path.insert(0, HERE)


def norm(w):
    return ''.join(c for c in w.lower() if c.isalnum())


def carregar_mapa():
    old = json.load(open(os.path.join(HERE, 'words_antigo.json'), encoding='utf-8'))
    new = json.load(open(os.path.join(HERE, 'words_voz.json'), encoding='utf-8'))
    d_old = old[-1]['t1'] + 1.2
    d_new = new[-1]['t1'] + 1.2
    sm = difflib.SequenceMatcher(None, [norm(w['w']) for w in old], [norm(w['w']) for w in new], autojunk=False)
    pares = [(0.0, 0.0)]
    for bl in sm.get_matching_blocks():
        for k in range(bl.size):
            o, n = old[bl.a + k], new[bl.b + k]
            pares.append((n['t0'], o['t0']))
    pares.append((d_new, d_old))
    # mantém só pares estritamente crescentes nos dois eixos
    limpo = [pares[0]]
    for n, o in pares[1:]:
        if n > limpo[-1][0] + 1e-3 and o > limpo[-1][1] + 1e-3:
            limpo.append((n, o))
    tn = np.array([p[0] for p in limpo]); to = np.array([p[1] for p in limpo])
    return old, new, d_old, d_new, tn, to


OLD, NEW, D_OLD, D_NEW, TN, TO = carregar_mapa()
def novo_p_antigo(t): return float(np.interp(t, TN, TO))
def antigo_p_novo(t): return float(np.interp(t, TO, TN))


def carregar_episodio(modulo):
    m = importlib.import_module(modulo)
    E = m.E
    # legenda nova: blocos calculados com as palavras novas
    sw, sd = E.WORDS, E.DURATION
    E.WORDS, E.DURATION = NEW, D_NEW
    chunks_novos = E._chunks()
    E.WORDS, E.DURATION = sw, sd
    orig = E.subtitles
    estado = {'t': 0.0}

    def legenda(img, _t_antigo, acc):
        salvo = E.CHUNKS
        E.CHUNKS = chunks_novos
        try:
            return orig(img, estado['t'], acc)
        finally:
            E.CHUNKS = salvo
    E.subtitles = legenda

    # títulos extras, na linha do tempo nova (titulos_voz.json), para falas que não
    # existiam no vídeo antigo: [{"de": ["Palavra", "cena", k opcional], "ate": ["Palavra", "cena"] | "cena",
    #                              "titulo": "...", "sub": null, "cor": "acc" | "white"}]
    extras = []
    arq = os.path.join(HERE, 'titulos_voz.json')
    if os.path.exists(arq) and hasattr(m, 'label_at'):
        cenas = json.load(open(os.path.join(HERE, 'voz', 'scenes.json'), encoding='utf-8'))

        def onde(ref):
            if isinstance(ref, str):
                return cenas[ref]
            palavra, cena, *k = ref
            k = k[0] if k else 0
            for w in NEW:
                if w['t0'] >= cenas[cena] and w['w'].strip('.,?:!') == palavra:
                    if k == 0:
                        return w['t0'] - 0.1
                    k -= 1
            raise KeyError(ref)
        for e in json.load(open(arq, encoding='utf-8')):
            extras.append((onde(e['de']), onde(e['ate']), e['titulo'], e.get('sub'), e.get('cor', 'acc')))
        orig_label = m.label_at

        def label(t_antigo):
            for a, b, mm, s, c in extras:
                if a <= estado['t'] < b:
                    return mm, s, c
            return orig_label(t_antigo)
        m.label_at = label

    def quadro(t, chk=None):
        estado['t'] = t
        n0 = len(chk) if chk is not None else 0
        img = m.frame(min(novo_p_antigo(t), D_OLD - 1 / 30), chk)
        if chk is not None and len(chk) > n0:
            chk[-1]['t'] = t
        return img
    return m, quadro


def cmd_mapa(modulo):
    print(f'antigo {D_OLD:.2f}s -> novo {D_NEW:.2f}s, {len(TN)} pontos de ancoragem')
    passo = max(1, len(TN) // 25)
    for i in range(0, len(TN), passo):
        print(f'  novo {TN[i]:7.2f}  ->  antigo {TO[i]:7.2f}')


def cmd_render(modulo, a, b, tag):
    m, quadro = carregar_episodio(modulo)
    AW, AH = m.AW, m.AH
    out = os.path.join(HERE, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M',
                          '-maxrate', '12M', '-bufsize', '12M', '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30',
                          out + '.tmp.mp4'], stdin=subprocess.PIPE)
    b = min(b, D_NEW)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(np.ascontiguousarray(quadro(f / 30, chk)).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0:
        os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(HERE, f'{tag}.pkl'), 'wb'))
    print('ok', tag, p.returncode)


def cmd_stills(modulo, lista):
    from PIL import Image
    m, quadro = carregar_episodio(modulo)
    os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
    for ts in lista.split(','):
        img = quadro(float(ts))
        Image.fromarray(np.repeat(np.repeat(img, 4, 0), 4, 1)).save(os.path.join(HERE, 'stills', f'r{float(ts):06.2f}.png'))


def cmd_audio(modulo, script):
    import som2, musica2
    mp = antigo_p_novo
    seg = lambda S: [(mp(a), mp(b), *r) for a, b, *r in S]
    ob, om = som2.build, musica2.build

    def som(D, SEGS, SIL, EV, final_t=None, *a, **k):
        EV2 = [(mp(t), *r) for t, *r in EV]
        return ob(D_NEW, seg(SEGS), seg(SIL), EV2, mp(final_t) if final_t is not None else D_NEW - 0.3, *a, **k)

    def mus(D, SEGS, SIL, clim, end, *a, **k):
        clim2 = (mp(clim[0]), mp(clim[1])) if clim else clim
        return om(D_NEW, seg(SEGS), seg(SIL), clim2, mp(end), *a, **k)
    som2.build, musica2.build = som, mus
    runpy.run_path(os.path.join(HERE, script), run_name='__main__')


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'mapa': cmd_mapa(sys.argv[2])
    elif c == 'render': cmd_render(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
    elif c == 'stills': cmd_stills(sys.argv[2], sys.argv[3])
    elif c == 'audio': cmd_audio(sys.argv[2], sys.argv[3])
    else: sys.exit(__doc__)
