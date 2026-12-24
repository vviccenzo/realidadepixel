"""Base comum dos episódios novos (borracha, chute): tempo amarrado à voz, legenda,
Watt, títulos, selos, quantização e render. Cada episódio só define cenários e cenas.

Tudo é relativo à narração: words.json e scenes.json vêm do voz_edge.py, e W() acha a
palavra (diferenciando maiúsculas) depois do início de uma cena."""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import padrao2 as P2
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, wrap

HERE = os.getcwd()   # a pasta do episódio; o motor fica em _motor/
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx

WORDS = json.load(open(os.path.join(HERE, 'words.json'), encoding='utf-8'))
ST = json.load(open(os.path.join(HERE, 'scenes.json'), encoding='utf-8'))
DURATION = ST['_end']
E.DURATION = DURATION
E.WORDS = WORDS
ORDEM = [k for k in ST if k != '_end']


def W(word, cena=None, k=0, fim=False):
    """início (ou fim) da k-ésima palavra igual a `word` depois do início da cena"""
    t0 = ST[cena] if cena else 0.0
    n = 0
    for w in WORDS:
        if w['t0'] >= t0 and w['w'].strip('.,?:!') == word:
            if n == k:
                return w['t1'] if fim else w['t0']
            n += 1
    raise KeyError((word, cena, k))


def fim_cena(cena):
    i = ORDEM.index(cena)
    return ST[ORDEM[i + 1]] if i + 1 < len(ORDEM) else DURATION


def _chunks():
    return P2.chunks(WORDS, tw, E.SUBW, DURATION)
E.CHUNKS = _chunks()


def put(img, build, pose, x, ground=GROUND, flip=False, scale=0.8, rot=0, shadow=True, sq=1.0, yaw=None):
    old = E.YAW
    if yaw is not None: E.YAW = yaw
    r = E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq)
    E.YAW = old
    return r


def needle_from(lista):
    def f(t):
        v = lista[0][1]; prev = v; ta = 0
        for a, n in lista:
            if t >= a: prev, v, ta = v, n, a
        return lerp(prev, v, ease(cl((t - ta) / 0.4))) if ta > 0 else v
    return f


WATT_XY = (238, 140)   # canto de cima à direita da cena (padrão v2)
WATT_T0 = 1.0          # quando o Watt aparece (0 = desde o 1º quadro, para o loop emendar)
WATT_JUMPS = []        # tempos em que o Watt dá um pulo (reação aos momentos grandes)
SEAL_DUR = 1.6         # padrão v2: selo de capítulo na tela por pelo menos 1,5 s
punch = P2.punch


def watt_jump(t):
    """deslocamento vertical do pulo do Watt (antecipa, sobe 12 px, cai com quique), a 12 fps"""
    tq = math.floor(t * 12) / 12
    for a in WATT_JUMPS:
        k = tq - a
        if 0 <= k < 0.6:
            if k < 0.08: return 2                       # antecipação (agacha)
            if k < 0.45: return -int(round(12 * math.sin(math.pi * (k - 0.08) / 0.37)))
            return 1 if k < 0.52 else 0                 # pousa
    return 0


def finish(img, t, ch, accs, occ, wmood, needle, seals, lab, flash, check, tw_=None):
    """tw_: tempo usado na animação do Watt (o loop final passa t - DURATION para emendar com o 1º quadro)"""
    acc = hx(accs[ch])
    tw_ = t if tw_ is None else tw_
    if t >= WATT_T0:
        occ.append(ep.watt(img, WATT_XY[0], WATT_XY[1] + watt_jump(t), tw_, wmood, 1, needle + 0.03 * math.sin(tw_ * 3)))
    sealt = [a for a in seals if a <= t < a + SEAL_DUR]
    if sealt:
        st_ = seals[sealt[0]]; w = tw(st_, 2) + 12; x = (30 + 225 - w) // 2; y = 96
        rect(img, x - 1, y - 1, w + 2, 22, K['ink']); rect(img, x, y, w, 20, acc)
        draw_text(img, st_, x + 6, y + 3, K['ink'], 2); ep.BOXES.append((x - 1, y - 1, x + w + 1, y + 21, st_))
    else:
        for a, b, m, s, c in lab:
            if a <= t < b:
                E.title(img, m, acc if c == 'acc' else K['white'], s)
                break
    E.subtitles(img, t, acc)
    # padrão v2: @ com contorno (fica legível também em fundo claro)
    ep.text(img, '@realidadepixel', (AW - tw('@realidadepixel', 2)) // 2, E.HANDLE_Y, K['f2'], 2, record=False)
    if flash:
        img = np.maximum(img, (img.astype(np.uint16) // 2 + 120).clip(0, 255).astype(np.uint8))
    # sem quantização: toda cor já sai de tons() (degraus fixos por cor)
    if check is not None: check.append(dict(t=t, boxes=list(ep.BOXES), occ=[o for o in occ if o]))
    return img


def checar_titulos(lab):
    for a, b, m, s, c in lab:
        E.title(np.zeros((AH, AW, 3), np.uint8), m, K['white'], s)


def upscale(img): return np.repeat(np.repeat(img, 4, 0), 4, 1)


def main(frame):
    if '--frames' in sys.argv:
        os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
        for ts in sys.argv[sys.argv.index('--frames') + 1].split(','):
            Image.fromarray(upscale(frame(int(float(ts) * 12) / 12))).save(os.path.join(HERE, 'stills', f'f{float(ts):06.2f}.png'))
        return
    if '--testa' in sys.argv:      # só as checagens, 1 pose a cada 3 (rápido): --testa i n
        i, n = int(sys.argv[2]), int(sys.argv[3]); chk = []
        [frame(k / 12, chk) for k in range(i * 3, int(DURATION * 12), n * 3)]; pickle.dump(chk, open(os.path.join(HERE, f't{i}.pkl'), 'wb')); return
    a = float(sys.argv[1]); b = DURATION if sys.argv[2] == 'END' else min(DURATION, float(sys.argv[2])); tag = sys.argv[3]
    out = os.path.join(HERE, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M',
                          '-maxrate', '12M', '-bufsize', '12M', '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30',
                          out + '.tmp.mp4'], stdin=subprocess.PIPE)
    # animação em passos de pixel art: 12 poses por segundo (cada quadro calculado vale 2 ou 3 quadros de vídeo)
    last_k, buf = None, None
    for f in range(int(round(a * 30)), int(round(b * 30))):
        k = int(f / 30 * 12 + 1e-6)
        if k != last_k:
            buf = np.ascontiguousarray(frame(k / 12, chk)).tobytes(); last_k = k
        p.stdin.write(buf)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(HERE, f'{tag}.pkl'), 'wb'))
    print('ok', tag, p.returncode, DURATION)
