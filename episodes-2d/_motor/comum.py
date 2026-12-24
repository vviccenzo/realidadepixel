"""Base dos episódios que citam obras (padrão v2): paleta extra, Remo com articulações certas, objetos e laço de quadro.
Uso: import comum as C; C.cores(dict(nome='#hex')) ANTES de importar novo; ver ep_titanic.py."""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
E.COLS = list(E.COLS)
import novo as N
from novo import K, W, ST, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import panel, POINT
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; eout = ep.eout; keyp = E.keyp
Y0, Y1 = 140, 346; D = DURATION; LOOPEND = 1.0
BASE_CORES = dict(vd='#58d070', vm='#d83a3a', vm2='#ff5a4a', am='#ffb040', am2='#ffd34d', branco='#f4f4f4', cz='#8a94a0', cz2='#c4ccd4', cz0='#4a5260')

def cores(d):
    for n, c in {**BASE_CORES, **d}.items():
        if c not in E.COLS: E.COLS.append(c)
        K[n] = hx(c)
    ep.BASE = E.COLS; ep.K.clear(); ep.K.update(K)

def material(nome, tons):
    """material novo (4 tons, do escuro ao claro) para o rig"""
    aliens._m(nome, tons)
    for c in tons:
        if c not in E.COLS: E.COLS.append(c)
    ep.BASE = E.COLS

def variante(nome, troca):
    """o Remo com materiais trocados: troca = {'preto': 'laranja', ...}; '*' vale para todos os que sobrarem"""
    def b(p):
        out, J = remo(p); return [(troca.get(m, troca.get('preto' if m == 'bota_' else '*', troca.get('*', m))), f) for m, f in out], J
    b.__name__ = 'remo_' + nome; return b

def putc(img, pose, x, ground=GROUND, scale=0.8, yaw=None, build=remo, shadow=True, rot=0, sq=1.0):
    yw = E.YAW if yaw is None else yaw
    _, bb = put(img, build, pose, x, ground, scale=scale, yaw=yaw, shadow=shadow, rot=rot, sq=sq)
    im, info, bot = E.sprite(build, pose, scale, yw); Hh, Wd = im.shape[:2]
    X = int(round(x - Wd / 2)); Y = int(round(ground - bot)); ox, oy = Wd // 2, 4
    return {k: (X + ox + (v[0] - ox) * scale, Y + Hh - oy - (Hh - oy - v[1]) * scale) for k, v in info.items()}, bb

WAVE = P(armL=(2.6, 0.5, 0.6), armR=(0.2, 0.3, 0.4)); WAVE2 = P(armL=(2.6, 0.9, 1.2), armR=(0.2, 0.3, 0.4))
POINTC = P(armL=(1.7, 0.1, 0.05), armR=(0.15, 0.25, 0.4), chest=(0.1, 0, 0))
KNEEL = P(legL=(0.15, 0.15, 1.75), legR=(0.0, 0.15, 1.65), armL=(0.7, 0.2, 0.9), armR=(0.7, 0.2, 0.9), chest=(0.1, 0, 0), head=(0.0, 0.1, 0))
HUG = P(armL=(0.9, 0.05, 2.0), armR=(0.9, 0.05, 2.0), chest=(0.2, 0, 0), head=(0.15, 0, 0), legL=(0.15, 0.1, 0.3), legR=(-0.05, 0.1, 0.3))
def waving(t): return breathe(WAVE if int(t * 4) % 2 else WAVE2, t)
def tremble(p, t, a=0.05): return dict(p, chest=(p['chest'][0] + a * (1 if int(t * 12) % 2 else -1), p['chest'][1], p['chest'][2]))
def apontar(t, t0, pose=POINT): return keyp([(0, breathe(IDLE, t)), (.2, pose), (9, pose)], t - t0)

def ok(img, cx, cy):
    for w, c in ((7, K['ink']), (4, K['vd'])): line(img, cx - 9, cy, cx - 2, cy + 7, c, w); line(img, cx - 2, cy + 7, cx + 11, cy - 9, c, w)
    return (cx - 13, cy - 13, cx + 15, cy + 12)
def xis(img, cx, cy, r=9):
    for w, c in ((7, K['ink']), (4, K['vm'])): line(img, cx - r, cy - r, cx + r, cy + r, c, w); line(img, cx + r, cy - r, cx - r, cy + r, c, w)
    return (cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4)
def carimbo(img, s, cx, cy, sc=2, col=None):
    col = K['vm'] if col is None else col
    w = tw(s, sc) + 12; h = 7 * sc + 10; x0 = int(cx - w / 2); y0 = int(cy - h / 2)
    rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['ink']); rect(img, x0, y0, w, h, col); rect(img, x0 + 2, y0 + 2, w - 4, h - 4, K['white']); draw_text(img, s, x0 + 6, y0 + 5, col, sc)
    return (x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2)
def relogio(img, cx, cy, r, a, col):
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['white'])
    for k in range(12): b = k * math.pi / 6; rect(img, cx + math.cos(b) * (r - 3), cy + math.sin(b) * (r - 3), 2, 2, K['st0'])
    line(img, cx, cy, cx + math.sin(a) * (r - 6), cy - math.cos(a) * (r - 6), col, 2); line(img, cx, cy, cx + math.sin(a / 12) * (r - 12), cy - math.cos(a / 12) * (r - 12), K['ink'], 3)
    return (cx - r - 2, cy - r - 2, cx + r + 3, cy + r + 3)
def seta(img, x0, y0, x1, y1, col, w=3):
    a = math.atan2(y1 - y0, x1 - x0)
    for ww, c in ((w + 3, K['ink']), (w, col)):
        line(img, x0, y0, x1, y1, c, ww)
        for s in (-1, 1): line(img, x1, y1, x1 - 8 * math.cos(a + s * .6), y1 - 8 * math.sin(a + s * .6), c, ww)
def mistura(img, mask, cor, k):
    """mistura a cor na área (água, vidro, sombra)"""
    img[mask] = (img[mask] * (1 - k) + np.array(cor, float) * k).astype(np.uint8)
def novo_fundo(topo):
    im = np.zeros((AH, AW, 3), np.uint8); im[:] = hx(topo); return im
def estrelas(im, y0, y1, n, seed=1, cor='white'):
    r = np.random.default_rng(seed)
    for _ in range(n): im[int(r.uniform(y0, y1)), int(r.uniform(0, AW))] = K[cor]

class Cena:
    """estado de um quadro"""
    def __init__(s): s.occ = []; s.humor = 'ok'; s.tremer = 0; s.pun = None; s.flash = 0
    def add(s, b):
        if b is not None: s.occ.append(b)
        return b
def cena_em(t): return [k for k in N.ORDEM if ST[k] <= t][-1]
def fechar(img, s, t, ta, ch, accs, needle, seals, lab, check):
    if s.pun is not None: img = N.punch(img, s.pun[0], s.pun[1], 2, Y0, Y1); s.occ = []
    if s.tremer:
        k = int(s.tremer * (1 if int(t * 12) % 2 else -1)); img = np.roll(img, k, 0)
        if k > 0: img[:k] = img[k]
        elif k < 0: img[k:] = img[k - 1]
    return N.finish(img, t, ch, accs, s.occ, s.humor, needle(t), seals, lab, s.flash, check, tw_=ta)
def poli(img, pts, col, borda=None):
    """polígono cheio (par-ímpar) com contorno opcional"""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; x0, x1 = max(0, int(min(xs))), min(AW, int(max(xs)) + 2); y0, y1 = max(0, int(min(ys))), min(AH, int(max(ys)) + 2)
    if x1 <= x0 or y1 <= y0: return None
    X = xx[y0:y1, x0:x1] + .01; Y = yy[y0:y1, x0:x1] + .01; m = np.zeros(X.shape, bool)
    for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]):
        if b != d: m ^= ((b > Y) != (d > Y)) & (X < (c - a) * (Y - b) / (d - b) + a)
    img[y0:y1, x0:x1][m] = col
    if borda is not None:
        for (a, b), (c, d) in zip(pts, pts[1:] + pts[:1]): line(img, a, b, c, d, borda, 1)
    return (x0, y0, x1, y1)
