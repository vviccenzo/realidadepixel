"""Base comum dos episódios novos (borracha, chute): tempo amarrado à voz, legenda,
Watt, títulos, selos, quantização e render. Cada episódio só define cenários e cenas.

Tudo é relativo à narração: words.json e scenes.json vêm do voz_edge.py, e W() acha a
palavra (diferenciando maiúsculas) depois do início de uma cena."""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, wrap

HERE = os.path.dirname(os.path.abspath(__file__))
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
    out, cur = [], []
    def flush():
        if cur: out.append(list(cur)); cur.clear()
    for w in WORDS:
        txt = w['w'].upper()
        trial = ' '.join(x['txt'] for x in cur + [dict(txt=txt)])
        if cur and (len(wrap(trial, 2, E.SUBW)) > 2 or len(cur) >= 5): flush()
        cur.append(dict(txt=txt, t0=w['t0'], t1=w['t1']))
        if txt.endswith(('.', '?', ':', '!')) or (txt.endswith('...') and len(cur) >= 2): flush()
    flush()
    res = []
    for k, c in enumerate(out):
        a = c[0]['t0'] - 0.05
        nxt = out[k + 1][0]['t0'] - 0.05 if k + 1 < len(out) else DURATION
        res.append((a, min(nxt, c[-1]['t1'] + 0.7), c))
    return res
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


def finish(img, t, ch, accs, occ, wmood, needle, seals, lab, flash, check):
    acc = hx(accs[ch])
    if t >= 1.0:
        occ.append(ep.watt(img, 30, 146, t, wmood, 1, needle + 0.03 * math.sin(t * 3)))
    sealt = [a for a in seals if a <= t < a + 1.2]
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
    draw_text(img, '@realidadepixel', 31, 69, K['f2'], 1)
    if flash:
        img = np.maximum(img, (img.astype(np.uint16) // 2 + 120).clip(0, 255).astype(np.uint8))
    img = ep.quantize(img, accs[ch])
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
            Image.fromarray(upscale(frame(float(ts)))).save(os.path.join(HERE, 'stills', f'f{float(ts):06.2f}.png'))
        return
    a = float(sys.argv[1]); b = DURATION if sys.argv[2] == 'END' else min(DURATION, float(sys.argv[2])); tag = sys.argv[3]
    out = os.path.join(HERE, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M',
                          '-maxrate', '12M', '-bufsize', '12M', '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30',
                          out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(np.ascontiguousarray(frame(f / 30, chk)).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(HERE, f'{tag}.pkl'), 'wb'))
    print('ok', tag, p.returncode, DURATION)
