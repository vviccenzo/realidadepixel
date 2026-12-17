"""O estalo que apaga tudo? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: capa curta cinza-chumbo e manopla de placas de cobre e prata só na mão esquerda,
com três cristais quadrados (verde-água, branco e laranja) no dorso. Nada de roxo, dourado, seis pedras ou capacete.
python3 ep_estalo.py --frames 1,9.5   |   python3 ep_estalo.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, eout, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import J, seg, darken, panel, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('copper', '#c27a3e'), ('teal', '#3ec2b0'), ('g1', '#4e8a4a'), ('rock', '#6a6070')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('cobre', ['#46282e', '#8a4e44', '#c27a3e', '#fbe2a0'])
aliens._m('prata', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('cristal_a', ['#1e2e5e', '#3ec2b0', '#3ec2b0', '#fff8e7'])
aliens._m('cristal_b', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('cristal_c', ['#a8403e', '#e07a44', '#e07a44', '#fbe2a0'])
aliens._m('chumbo', ['#160c1c', '#2e1e36', '#525a6a', '#6e5a7e'])
import rig
from rig import V, sd_box, sd_ell, sd_capsule, frame_from

def _glove(P, J_, thimbles_only=False):
    d = J_['d2L']; Rh = frame_from(d, up=J_['Rch'] @ V(0, 0, 1)); wr = J_['wrL']; palm = wr + d * 3.0
    if thimbles_only:
        return [('cobre', lambda p, c=palm + d * 5.6: sd_box(p, c, (2.3, 1.4, 1.5), 0.8, Rh))]
    ex = [('cobre', lambda p, a=J_['elL'] + (wr - J_['elL']) * 0.35, b=wr: sd_capsule(p, a, b, 3.9, 3.6)),
          ('prata', lambda p, a=wr - d * 0.4, b=wr + d * 0.6: sd_capsule(p, a, b, 4.2, 4.2)),
          ('cobre', lambda p, c=palm, Rh=Rh: sd_box(p, c, (2.7, 3.2, 1.7), 1.0, Rh)),
          ('prata', lambda p, c=palm + d * 3.6, Rh=Rh: sd_box(p, c, (2.4, 2.1, 1.6), 0.9, Rh))]
    for i, m in enumerate(('cristal_a', 'cristal_b', 'cristal_c')):   # três cristais em fila no dorso
        for zs in (1, -1):
            ex.append((m, lambda p, c=palm + Rh @ V(0, -1.6 + i * 1.6, zs * 1.8), Rh=Rh: sd_box(p, c, (0.7, 0.7, 0.5), 0.1, Rh)))
    return ex

def manopla(P):
    """o Remo do estalo: capa curta cinza-chumbo e manopla na mão esquerda"""
    out, J_ = remo(P)
    L, _ = rig.parts(P)
    capa = [('chumbo', f) for m, f in L if m == 'cape'][:2]
    return capa + out + _glove(P, J_), J_

def dedais(P):
    """o Remo de laboratório com dedais de metal"""
    out, J_ = remo(P)
    return out + _glove(P, J_, True), J_

ACCS = dict(hook='#f2a83b', ch1='#5fd068', ch2='#e85a9b', ch3='#4cc9e8', ch4='#a77be8', score='#f2a83b', joke='#f2a83b')
CH = dict(gancho='hook', rapido='ch1', aceleracao='ch2', atrito='ch3', luva='ch4', placar='score', loop='joke')
LUGAR = dict(gancho='space', rapido='lab', aceleracao='lab2', atrito='bench', luva='shop', placar='spaced', loop='space')
S = ST
SEALS = {S['rapido']: '1 RAPIDEZ', S['aceleracao']: '2 GIRO', S['atrito']: '3 ATRITO', S['luva']: '4 LUVA'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'O ESTALO QUE', 'APAGA TUDO?', 'white'),
       (W('O', 'gancho') - 0.1, S['rapido'], 'COBAIA: REMO', None, 'acc'),
       (S['rapido'] + 1.2, W('vinte', 'rapido'), '7 MILÉSIMOS', 'DE SEGUNDO', 'acc'),
       (W('vinte', 'rapido'), S['aceleracao'], '20 VEZES MAIS', 'QUE PISCAR', 'white'),
       (S['aceleracao'] + 1.2, W('E', 'aceleracao', 1), '7.800 GRAUS', 'POR SEGUNDO', 'acc'),
       (W('E', 'aceleracao', 1), S['atrito'], 'ARRANCADA 3X', 'UM ARREMESSADOR', 'white'),
       (W('Com', 'atrito'), W('O', 'atrito', 2), 'POUCO: ESCORREGA', 'MUITO: TRAVA', 'acc'),
       (W('O', 'atrito', 2), S['luva'], 'NA MEDIDA CERTA', None, 'white'),
       (S['luva'] + 1.2, W('Pra', 'luva'), 'DEDAIS DE METAL', 'ESTALO DESPENCA', 'acc'),
       (W('Pra', 'luva'), S['placar'], 'LUVA PRECISA', 'DE PONTA NUA', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'A LUVA ESTRAGA', 'acc'),
       (S['loop'], W('A', 'loop'), 'SILÊNCIO TOTAL', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['aceleracao'], 0.55), (S['atrito'], 0.5), (W('O', 'luva'), 0.1), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
SNAP0 = P(armL=(1.25, 0.25, 1.3), armR=(0.2, 0.3, 0.5), chest=(-0.05, 0.2, 0), head=(0.05, 0.25, 0))   # mão erguida, pronta
SNAP1 = P(armL=(1.45, 0.3, 1.0), armR=(0.2, 0.3, 0.5), chest=(-0.1, 0.25, 0), head=(-0.05, 0.25, 0))   # estalou
EAR = P(armL=(1.6, 0.5, 2.2), armR=(0.3, 0.4, 0.8), head=(0.15, 0.4, 0.35), chest=(0.05, 0.2, 0.1))

def snap_pose(u, t, ts):
    """ergue a mão, segura vivo, estala (antecipa -> ação -> acomoda)"""
    p = E.keyp([(0, breathe(IDLE, t)), (max(0.01, ts - 0.6), SNAP0), (ts - 0.08, SNAP0), (ts, SNAP1), (ts + 0.5, SNAP1), (ts + 1.0, SNAP0)], u)
    if u > ts + 1.0 or u < ts - 0.6: p = dict(p, hips_y=p.get('hips_y', 0) - 0.6 * (int(t * 12) // 6 % 2))
    return p

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_space(dim=False):
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['ink']
    rng = np.random.default_rng(9)
    for k in range(90): img[int(rng.uniform(0, AH)), int(rng.uniform(0, AW))] = K['white'] if k % 4 else K['b3']
    d = np.hypot(xx - 210, yy - 190); img[d < 46] = K['b1']; img[(d < 46) & (xx - 210 + yy - 190 < -20)] = K['b2']
    img[(d < 46) & (np.abs(yy - 190 - (xx - 210) * 0.25) < 3)] = K['b3']   # faixa de nuvem no planeta
    img[(np.abs(np.hypot((xx - 210) * 0.45, yy - 190) - 30) < 1.2) & ((yy > 190) | (d > 46))] = K['haze']   # anel
    # plataforma de pedra flutuante
    for y in range(GROUND, AH):
        k = (y - GROUND) / 120; half = 130 * (1 - k) ** 1.3
        if half < 4: break
        img[y, int(135 - half):int(135 + half)] = K['rock'] if (y - GROUND) % 9 else K['purp']
    img[GROUND:GROUND + 3, 6:264] = K['st1']
    if dim: img[:GROUND - 4] = (img[:GROUND - 4].astype(np.float32) * 0.6).astype(np.uint8)
    return img
def build_lab(screen=False):
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['ink']
    img[(yy % 24 == 0) & (yy < GROUND)] = K['deep']
    for x in (30, 240):   # luzes de estúdio
        rect(img, x - 1, 160, 3, GROUND - 160, K['st0']); rect(img, x - 7, 150, 14, 10, K['st1'])
    if screen:
        rect(img, 50, 152, 170, 96, K['deep']); rect(img, 52, 154, 166, 92, K['b0'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_bench():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b0']
    img[(yy % 20 == 0) & (yy < GROUND)] = K['b1']
    rect(img, 0, 240, AW, 6, K['br1']); rect(img, 0, 246, AW, 16, K['br0'])
    for i, x in enumerate((20, 46, 220, 246)):   # potes de creme e luvas de borracha
        if i < 2: rect(img, x - 7, 226, 14, 14, K['white']); rect(img, x - 8, 222, 16, 5, K['b3'])
        else: disc(img, x, 232, 7, K['f1']); rect(img, x - 3, 222, 2, 10, K['f1']); rect(img, x + 1, 221, 2, 10, K['f1'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['br0']
    img[(yy % 18 == 0) & (yy < GROUND)] = K['ink']
    rect(img, 0, 150, AW, 3, K['st0'])
    for k in range(9):   # dedais pendurados
        x = 22 + k * 28; L = 8 + (k * 5) % 12
        rect(img, x, 153, 1, L, K['st1']); rect(img, x - 3, 153 + L, 7, 6, K['copper']); rect(img, x - 2, 153 + L, 2, 2, K['f2'])
    rect(img, 196, 236, 50, 8, K['st0']); rect(img, 210, 244, 20, 18, K['st0']); rect(img, 192, 236, 10, 4, K['st0'])   # bigorna
    floor(img, GROUND, 'st0', 'ink', 'ink')
    return img
BG = dict(space=build_space(), spaced=build_space(True), lab=build_lab(), lab2=build_lab(True), bench=build_bench(), shop=build_shop())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('space', 'spaced'):
        for k in range(30):
            if int(t * 3 + k * 1.7) % 6 == 0: img[int(rng.uniform(0, 250)), int(rng.uniform(0, AW))] = K['b4']
        for k in range(5):   # pedrinhas flutuando
            x = 30 + k * 50 + 3 * math.sin(t + k); y = 270 + k % 2 * 14 + 3 * math.sin(t * 1.3 + k)
            rect(img, x, y, 4, 3, K['rock'])
    elif place in ('lab', 'lab2'):
        if int(t * 2) % 2: rect(img, 26, 154, 8, 2, K['f2']); rect(img, 236, 154, 8, 2, K['f2'])
    elif place == 'shop':
        for k in range(9):
            if int(t * 1.3 + k) % 4 == 0: rect(img, 22 + k * 28 - 2, 153 + 8 + (k * 5) % 12, 1, 1, K['white'])

# ---------------- objetos ----------------
def big_hand(img, cx, cy, ph, t, glove=False, thimble=0, cream=False, rubber=False, ghost=False, tremble=0.0, s=1.0):
    """mão grande de perfil, dedos pra direita: o médio trava no polegar (ph 0) e bate na palma (ph 1)"""
    sk = (K['sk0'], K['sk1'], K['sk2'])
    if glove: sk = (K['br1'], K['copper'], K['f2'])
    ol = K['ink']
    S_ = lambda dx, dy: (cx + dx * s, cy + dy * s)
    def limb(pts, w, col=None, hi=True):
        col = sk[1] if col is None else col; w = max(2, int(w * s))
        if ghost:
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                for k in range(0, 12, 2):
                    u = k / 11; rect(img, lerp(ax, bx, u), lerp(ay, by, u) - w / 2, 1, 1, K['b4']); rect(img, lerp(ax, bx, u), lerp(ay, by, u) + w / 2, 1, 1, K['b4'])
            return
        for (ax, ay), (bx, by) in zip(pts, pts[1:]): line(img, ax, ay, bx, by, ol, w + 2)
        for (ax, ay), (bx, by) in zip(pts, pts[1:]): line(img, ax, ay, bx, by, col, w)
        for (ax, ay) in pts[1:-1]: disc(img, ax, ay, w / 2, col)
        if hi:
            for (ax, ay), (bx, by) in zip(pts, pts[1:]): line(img, ax, ay - w // 3, bx, by - w // 3, sk[2], 1)
    tr = tremble * math.sin(t * 50) * 1.2
    # antebraço e palma
    limb([S_(-34, 44), S_(-8, 10)], 18)
    if not ghost:
        disc(img, *S_(4, 0), 17 * s, ol); disc(img, *S_(4, 0), 16 * s, sk[1]); disc(img, *S_(0, -5), 8 * s, sk[2])
        if glove:
            line(img, *S_(-28, 36), *S_(-14, 20), K['st1'], int(12 * s)); rect(img, *S_(-12, 4), 4 * s, 4 * s, K['st1'])
    else:
        for a in range(0, 360, 18): rect(img, cx + (4 + math.cos(math.radians(a)) * 16) * s, cy + math.sin(math.radians(a)) * 16 * s, 1, 1, K['b4'])
    # anelar e mínimo dobrados
    limb([S_(14, 2), S_(26, 4), S_(22, 12)], 7, sk[0], hi=False)
    limb([S_(10, 9), S_(21, 12), S_(17, 18)], 6, sk[0], hi=False)
    # polegar
    th = [S_(-4, -8), S_(8, -18), S_(18, -26)]
    limb(th, 9)
    # indicador, solto um pouco acima
    ix = [S_(14, -10), S_(30, -18), S_(40, -14)]
    limb(ix, 7)
    # médio: travado no polegar -> bate na palma
    k = ease(ph)
    j1 = (lerp(30, 30, k), lerp(-10, 0, k)); tp = (lerp(21 + tr, 14, k), lerp(-24, 10, k))
    md = [S_(14, -4), S_(*j1), S_(*tp)]
    limb(md, 8)
    if not ghost:
        for (x, y) in (ix[-1], th[-1], md[-1]): rect(img, x - 1, y - 2 * s, 2 * s, 2 * s, sk[2])   # unhas
    if glove and not ghost:
        for i, c in enumerate((K['teal'], K['white'], K['f1'])):   # cristais no dorso
            x, y = S_(-6 + i * 7, 4)
            rect(img, x - 1, y - 1, 5 * s + 2, 5 * s + 2, ol); rect(img, x, y, 5 * s, 5 * s, c)
            if int(t * 3 + i) % 3 == 0: rect(img, x, y, 1, 1, K['white'])
    tips = [ix[-1], th[-1], md[-1]]
    for (x, y) in tips[:thimble]:
        disc(img, x, y, 6 * s, ol); disc(img, x, y, 5 * s, K['copper']); rect(img, x - 2, y - 3 * s, 2, 2, K['f2'])
    if ghost:   # na luva que funcionaria, as pontas dos dedos ficam de fora (pele)
        for x, y in tips: disc(img, x, y, 4.5 * s, K['sk2'], ol)
    if cream:
        for x, y in tips[1:]: disc(img, x + 1, y - 1, 3.5 * s, K['white']); rect(img, x + 2, y + 3, 1, 3, K['white'])
    if rubber:
        for x, y in tips[1:]: disc(img, x, y, 5 * s, K['f1'], ol)
    return (int(cx - 44 * s), int(cy - 34 * s), int(cx + 48 * s), int(cy + 48 * s)), md[-1]

def ring(img, x, y, k, col, n=3):
    for j in range(n):
        a = (k + j / n) % 1.0; r = 4 + a * 34
        for i in range(24):
            ang = i * math.tau / 24
            if a < 0.8: rect(img, x + math.cos(ang) * r, y + math.sin(ang) * r * 0.8, 1, 1, col if a < 0.5 else K['st1'])

def camera_hs(img, x, y, t):
    """câmera ultrarrápida no tripé"""
    line(img, x + 10, y + 16, x, GROUND, K['st0'], 2); line(img, x + 10, y + 16, x + 20, GROUND, K['st0'], 2); line(img, x + 10, y + 16, x + 10, GROUND, K['st0'], 2)
    rect(img, x - 1, y - 1, 30, 18, K['ink']); rect(img, x, y, 28, 16, K['st1']); rect(img, x + 28, y + 3, 8, 10, K['st0'])
    disc(img, x + 36, y + 8, 4, K['b2'], K['ink'])
    if int(t * 3) % 2: rect(img, x + 3, y + 3, 3, 3, K['f0'])
    draw_text(img, 'REC', x + 8, y + 4, K['ink'], 1) if False else None
    return (x - 2, y - 2, x + 42, GROUND)

def stopwatch(img, cx, cy, v, acc):
    disc(img, cx, cy, 22, K['ink']); disc(img, cx, cy, 20, K['st2']); rect(img, cx - 3, cy - 27, 6, 5, K['st1'])
    a = -math.pi / 2 + math.tau * (v / 0.01)
    line(img, cx, cy, cx + math.cos(a) * 16, cy + math.sin(a) * 16, K['f0'], 2)
    s = f'{v:.3f} S'.replace('.', ','); panel(img, s, cx - (tw(s, 2) + 10) // 2, cy + 26, acc)
    return (cx - (tw(s, 2) + 12) // 2, cy - 28, cx + (tw(s, 2) + 12) // 2, cy + 48)

def eye(img, cx, cy, lid, t):
    """olho grande piscando devagar (lid 0 aberto, 1 fechado)"""
    disc(img, cx, cy, 25, K['ink']); disc(img, cx, cy, 23, K['white'])
    disc(img, cx - 3, cy, 10, K['b2']); disc(img, cx - 3, cy, 5, K['ink']); rect(img, cx - 6, cy - 4, 2, 2, K['white'])
    h = int(46 * lid)
    if h > 0:
        m = (np.hypot(xx - cx, yy - cy) < 24) & (yy < cy - 23 + h)
        img[m] = K['sk1']; img[m & (yy >= cy - 23 + h - 2)] = K['sk0']
        for i in range(5): rect(img, cx - 14 + i * 7, cy - 23 + h, 1, 4, K['ink'])
    return (cx - 26, cy - 26, cx + 26, cy + 26)

def protractor(img, cx, cy, r, ang, acc):
    for a in np.linspace(math.pi, math.tau, 60):
        rect(img, cx + math.cos(a) * r, cy + math.sin(a) * r, 2, 2, K['st2'])
    for k in range(19):
        a = math.pi + k * math.pi / 18; L = 8 if k % 3 == 0 else 4
        line(img, cx + math.cos(a) * r, cy + math.sin(a) * r, cx + math.cos(a) * (r - L), cy + math.sin(a) * (r - L), K['st1'], 1)
    rect(img, cx - r, cy, 2 * r, 2, K['st2'])
    line(img, cx, cy, cx + math.cos(ang) * (r - 4), cy + math.sin(ang) * (r - 4), acc, 3); disc(img, cx, cy, 3, K['white'])
    return (int(cx - r - 2), int(cy - r - 2), int(cx + r + 2), int(cy + 4))

def pitcher(img, x, y, t, spin):
    """silhueta de arremessador genérico (boné sem logo), braço girando"""
    col = K['haze']
    disc(img, x, y, 6, col); rect(img, x - 7, y - 6, 12, 3, col); rect(img, x + 2, y - 4, 7, 2, col)
    rect(img, x - 6, y + 6, 12, 22, col); line(img, x - 3, y + 28, x - 9, y + 50, col, 4); line(img, x + 3, y + 28, x + 10, y + 50, col, 4)
    a = spin; sx, sy = x + 4, y + 9
    line(img, sx, sy, sx + math.cos(a) * 18, sy + math.sin(a) * 18, col, 4)
    disc(img, sx + math.cos(a) * 20, sy + math.sin(a) * 20, 3, K['white'])
    return (x - 12, y - 10, x + 26, y + 52)

def vbar(img, x, base, h, w, col, lbl, val=None):
    rect(img, x - 1, base - h - 1, w + 2, h + 1, K['ink']); rect(img, x, base - h, w, h, col)
    draw_text(img, lbl, x + w // 2 - tw(lbl, 2) // 2, base + 3, K['white'], 2)
    if val and h > 18: draw_text(img, val, x + w // 2 - tw(val, 2) // 2, base - h + 4, K['ink'], 2)
    return (min(x, x + w // 2 - tw(lbl, 2) // 2) - 1, int(base - h - 1), max(x + w, x + w // 2 + tw(lbl, 2) // 2) + 1, base + 18)

def stamp(img, s, x, y, col, k):
    if k <= 0: return None
    w = tw(s, 2) + 12; h = 22; off = int(6 * (1 - eout(cl(k / 0.25))))
    rect(img, x - 2 - off, y - 2 - off, w + 4 + 2 * off, h + 4 + 2 * off, col); rect(img, x - off + 1, y - off + 1, w - 2 + 2 * off, h - 2 + 2 * off, K['ink'])
    draw_text(img, s, x + 6, y + 4, col, 2)
    return (x - 2 - off, y - 2 - off, x + w + 2 + off, y + h + 2 + off)

def spring(img, a, b, k, col):
    """mola entre a ponta do dedo e o polegar"""
    n = 9; (x0, y0), (x1, y1) = a, b
    dx, dy = x1 - x0, y1 - y0; L = max(1, math.hypot(dx, dy)); nx, ny = -dy / L, dx / L
    pts = [(x0 + dx * i / n + nx * (4 if i % 2 else -4) * (0 < i < n), y0 + dy * i / n + ny * (4 if i % 2 else -4) * (0 < i < n)) for i in range(n + 1)]
    for p, q in zip(pts, pts[1:]): line(img, p[0], p[1], q[0], q[1], col, 1)

def meter(img, y, v, acc):
    """medidor de atrito: pouco / certo / muito; v de 0 a 1"""
    labs = ['POUCO', 'CERTO', 'MUITO']; x = 40
    for i, l in enumerate(labs):
        w = tw(l, 2) + 2
        lit = (i == 1 and abs(v - 0.5) < 0.12)
        rect(img, x - 1, y - 1, w + 2, 8, K['ink']); rect(img, x, y, w, 6, K['g1'] if lit else (K['st0'] if i != 1 else K['deep']))
        draw_text(img, l, x + 1, y + 9, K['white'] if lit else K['st1'], 2)
        x += w + 4
    mx = 40 + (x - 44) * v
    rect(img, mx - 1, y - 6, 3, 14, K['ink']); rect(img, mx, y - 5, 1, 12, acc)
    return (38, y - 7, x, y + 24)

def pix_vanish(img, box, k, col_fn, seed):
    """objeto se desfaz em quadradinhos que sobem"""
    if k <= 0: return
    x0, y0, x1, y1 = box
    sub = img[y0:y1, x0:x1].copy()
    rng = np.random.default_rng(seed)
    for yy_ in range(0, y1 - y0, 2):
        for xx_ in range(0, x1 - x0, 2):
            d = rng.uniform(0, 0.6)
            kk = cl((k - d) / 0.6)
            if kk <= 0: continue
            col = sub[yy_, xx_]
            img[y0 + yy_:y0 + yy_ + 2, x0 + xx_:x0 + xx_ + 2] = BGCUR[0][y0 + yy_:y0 + yy_ + 2, x0 + xx_:x0 + xx_ + 2]
            if kk < 1:
                ny = y0 + yy_ - kk * 40 - rng.uniform(0, 10); nx = x0 + xx_ + math.sin(kk * 6 + xx_) * 3
                rect(img, nx, ny, 2, 2, col)
BGCUR = [None]

def props(img, t, vanish):
    """pedra, cone, planta e pedra: metade some"""
    boxes = []
    def rock(x): disc(img, x, GROUND - 7, 8, K['rock'], K['ink']); rect(img, x - 4, GROUND - 11, 3, 2, K['st1']); return (x - 9, GROUND - 16, x + 10, GROUND)
    def cone(x):
        for i in range(22): rect(img, x - i * 0.35, GROUND - 22 + i, 1 + i * 0.7, 1, K['f1'] if (i // 5) % 2 == 0 else K['white'])
        rect(img, x - 10, GROUND - 2, 20, 2, K['ink']); return (x - 10, GROUND - 23, x + 11, GROUND)
    def plant(x):
        rect(img, x - 6, GROUND - 10, 12, 10, K['br1']); rect(img, x - 7, GROUND - 11, 14, 2, K['br2'])
        for k in range(5):
            a = -math.pi / 2 + (k - 2) * 0.4 + 0.05 * math.sin(t * 2 + k)
            line(img, x, GROUND - 11, x + math.cos(a) * 14, GROUND - 11 + math.sin(a) * 14, K['g1'], 2)
        return (x - 12, GROUND - 27, x + 12, GROUND)
    for i, (f, x) in enumerate(((rock, 150), (cone, 178), (plant, 206), (rock, 234))):
        b = f(x); boxes.append(b)
        if i in (1, 2): pix_vanish(img, b, vanish, None, i)
    return (140, GROUND - 28, 245, GROUND)

def cricket(img, x, t):
    rect(img, x, GROUND - 4, 8, 3, K['g1']); rect(img, x + 7, GROUND - 5, 3, 3, K['g1'])
    line(img, x + 2, GROUND - 3, x - 2, GROUND - 8, K['g1'], 1); line(img, x + 9, GROUND - 5, x + 14, GROUND - 10, K['g1'], 1)
    if int(t * 4) % 2: rect(img, x + 2, GROUND - 7, 3, 1, K['white']); rect(img, x + 1, GROUND - 10, 1, 1, K['white'])
    return (x - 3, GROUND - 12, x + 15, GROUND)

def puff(img, x, y, k):
    for i in range(4):
        a = (k * 0.7 + i * 0.25) % 1.0
        disc(img, x + 2 + i * 3 + a * 8, y - 4 - a * 20, 2 + a * 3, K['st1'] if i % 2 else K['st2'])

def zoom(img, cx, cy, z):
    if z <= 1.001: return img
    ys = np.clip(((np.arange(AH) - cy) / z + cy).astype(int), 0, AH - 1)
    xs = np.clip(((np.arange(AW) - cx) / z + cx).astype(int), 0, AW - 1)
    return img[ys][:, xs]

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t); BGCUR[0] = img.copy()
    occ = []; flash = 0; wmood = 'ok'; shake = 0; zm = None
    if cena == 'gancho':
        tE = W('estalar', 'gancho') - t0; tM = W('metade', 'gancho') - t0; tN = W('Na', 'gancho') - t0; tS = W('Só', 'gancho') - t0
        tR = W('estraga', 'gancho') - t0; tO = W('O', 'gancho') - t0
        if u < tS:
            van = cl((u - tM) / 1.4) if u > tM else 0
            occ.append(props(img, t, van))
            if u < tN: pose = snap_pose(u, t, tM - 0.05)
            else: pose = pose_for('flex', (u - tN) % 3.0, t)
            inf, bb = put(img, manopla, pose, 74); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            if int(t * 6) % 2 or u > tN: disc(img, hx_, hy_, 3, acc)
            if tE < u < tM - 0.05:   # detalhe da mão (inset)
                rect(img, 128, 158, 110, 92, K['ink']); rect(img, 130, 160, 106, 88, K['deep'])
                bbh, tip = big_hand(img, 180, 200, 0.0, t, glove=True, tremble=0.5, s=0.85); occ.append((126, 156, 240, 252))
            if tM - 0.05 < u < tM + 0.6:
                if u < tM + 0.05: flash = 1
                ring(img, hx_, hy_, (u - tM) * 1.5, acc)
            if u > tN:
                rng = np.random.default_rng(int(t * 15))
                for j in range(8): rect(img, hx_ + rng.uniform(-10, 10), hy_ + rng.uniform(-12, 6), 1, 1, K['white'] if j % 2 else acc)
            wmood = 'wow' if u > tM else 'ok'
        elif u < tO:   # na vida real: luva de metal estraga o estalo
            img[:] = BG['lab']; ambient(img, 'lab', t)
            inf, bb = put(img, dedais, snap_pose(u - tS, t, tR - tS), 90); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            if u > tR: puff(img, hx_, hy_ - 4, u - tR); E.qmark(img, bb[2] + 2, bb[1] - 4, acc); wmood = 'squint'
        else:   # vai testar: clarão e estalo seco
            img[:] = BG['lab']; ambient(img, 'lab', t)
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, snap_pose(k, t, 0.9), 120, yaw=0.2); occ.append(bb)
            if 0.9 < k < 1.5: hx_, hy_ = J(inf, 'wrL'); ring(img, hx_, hy_, (k - 0.9) * 1.5, acc)
    elif cena == 'rapido':
        tU = W('Um', 'rapido') - t0; tS7 = W('sete', 'rapido') - t0; tV = W('vinte', 'rapido') - t0; tA = W('Antes', 'rapido') - t0
        tSa = W('saiu', 'rapido') - t0; tB = W('bateu', 'rapido') - t0; tBa = W('barulho', 'rapido') - t0
        if u < tU:   # câmera ultrarrápida filmando o estalo
            occ.append(camera_hs(img, 150, 196, t))
            cyc = (u % 1.6)
            inf, bb = put(img, remo, snap_pose(cyc, t, 0.9), 70); occ.append(bb)
            if 0.9 < cyc < 1.3:
                hx_, hy_ = J(inf, 'wrL'); ring(img, hx_, hy_, (cyc - 0.9) * 2, acc)
                if cyc < 0.97: flash = 1
        elif u < tV:   # o estalo inteiro em 1 quadro, depois em câmera lenta + cronômetro
            k = u - tS7
            ph = 1.0 if 0 < k < 0.07 else (cl((k - 0.4) / 1.0) if k > 0.4 else 0)
            bbh, tip = big_hand(img, 92, 212, ph, t); occ.append(bbh)
            v = 0.007 * ph
            occ.append(stopwatch(img, 186, 190, v, acc))
            if ph >= 1 and k > 1.4: ring(img, tip[0], tip[1], (k - 1.4) * 1.5, acc)
        elif u < tA:   # 20 estalos cabem numa piscada
            k = u - tV; lid = math.sin(math.pi * cl(k / (tA - tV)))
            occ.append(eye(img, 186, 200, lid, t))
            n = min(20, int(k / ((tA - tV) * 0.9) * 20) + 1)
            bbh, tip = big_hand(img, 76, 214, (n % 2) * 1.0, t, s=0.8); occ.append(bbh)
            occ.append(panel(img, f'{n} ESTALOS', 136, 236, acc))
        else:   # câmera lenta: sai do polegar, bate na palma, faz o barulho
            k = u - tA; fim = S['aceleracao'] - t0; lid = cl(k / (fim - tA)) * 0.8
            occ.append(eye(img, 200, 196, lid, t))
            ph = seg(u, [(tA, 0), (tSa - 0.1, 0.05), (tSa + 0.4, 0.45), (tB, 0.8), (tB + 0.3, 1.0)])
            bbh, tip = big_hand(img, 96, 214, ph, t); occ.append(bbh)
            if u > tBa: ring(img, tip[0], tip[1], (u - tBa) * 1.2, acc)
            wmood = 'wow' if u > tBa else 'ok'
    elif cena == 'aceleracao':
        tS7 = W('sete', 'aceleracao') - t0; tSe = W('Se', 'aceleracao') - t0; tE1 = W('E', 'aceleracao', 1) - t0; tAr = W('arremessador', 'aceleracao') - t0
        tEm = W('É', 'aceleracao') - t0
        if u < tSe:   # transferidor e contador de graus
            k = cl((u - tS7) / 1.3) if u > tS7 else 0
            v = int(7800 * eout(k))
            ang = math.pi + (math.pi * ((v / 7800) * 21.7)) % math.pi
            occ.append(protractor(img, 135, 236, 74, ang, acc))
            occ.append(panel(img, f'{v} GRAUS/S', 135 - (tw(f'{v} GRAUS/S', 2) + 10) // 2, 176, acc))
            inf, bb = put(img, remo, react(u, t, [tS7 + 0.2]), 40, scale=0.62); occ.append(bb)
        elif u < tE1:   # o dedo vira ponteiro: 20 voltas
            k = cl((u - tSe - 0.8) / 2.6)
            turns = 20 * k; ang = -math.pi / 2 + turns * math.tau
            cx, cy = 150, 206
            disc(img, cx, cy, 36, K['ink']); disc(img, cx, cy, 34, K['deep'])
            for i in range(12): a = i * math.tau / 12; rect(img, cx + math.cos(a) * 30, cy + math.sin(a) * 30, 2, 2, K['st1'])
            line(img, cx, cy, cx + math.cos(ang) * 28, cy + math.sin(ang) * 28, K['sk1'], 5); disc(img, cx + math.cos(ang) * 28, cy + math.sin(ang) * 28, 3, K['sk2'], K['ink'])
            for j in range(1, 5):   # rastro
                a2 = ang - j * 0.25; rect(img, cx + math.cos(a2) * 26, cy + math.sin(a2) * 26, 2, 2, acc)
            disc(img, cx, cy, 4, K['white'])
            occ.append((cx - 37, cy - 37, cx + 37, cy + 37))
            s_ = f'{int(turns)} VOLTAS'; occ.append(panel(img, s_, cx - (tw(s_, 2) + 10) // 2, 246, acc))
            inf, bb = put(img, remo, pose_for('look', u, t), 52, scale=0.62); occ.append(bb)
        elif u < tEm:   # dedo contra arremessador
            occ.append(pitcher(img, 60, 190, t, t * 9))
            k = ease(cl((u - tAr) / 1.0)) if u > tAr else 0
            occ.append(vbar(img, 100, 246, 30 * k + 2, 28, K['st1'], 'BRAÇO', '1X' if k > 0.9 else None))
            occ.append(vbar(img, 180, 246, 86 * k + 2, 28, acc, 'DEDO', '3X' if k > 0.9 else None))
            wmood = 'wow' if k > 0.9 else 'ok'
        else:   # o mais acelerado do corpo: medalha TOP 1 na ponta do dedo
            bbh, tip = big_hand(img, 100, 214, 0.0, t); occ.append(bbh)
            k = u - tEm - 0.4
            if k > 0:
                mx, my = tip[0] + 20, tip[1] + 6
                r = 15 * eout(cl(k / 0.25)) + 2 * math.sin(k * 20) * math.exp(-k * 6)
                line(img, tip[0], tip[1], mx, my, K['f0'], 2)
                disc(img, mx + 18, my + 2, r + 1, K['ink']); disc(img, mx + 18, my + 2, r, K['f2']); disc(img, mx + 18, my + 2, r - 3, K['f1'])
                if r > 12: draw_text(img, 'TOP', mx + 18 - tw('TOP', 1) // 2, my - 4, K['ink'], 1); draw_text(img, '1', mx + 17, my + 3, K['ink'], 2)
                occ.append((int(tip[0]), int(my - 18), int(mx + 36), int(my + 20)))
                if k < 0.1: shake = 2
            wmood = 'wow'
    elif cena == 'atrito':
        tT = W('trava', 'atrito') - t0; tSo = W('solta', 'atrito') - t0; tC = W('Com', 'atrito') - t0; tC1 = W('Com', 'atrito', 1) - t0
        tO = W('O', 'atrito', 2) - t0
        if u < tC:   # a mola: trava, acumula e solta
            k = u - tT
            if u < tSo: ph = 0; str_ = cl(k / (tSo - tT))
            else: ph = cl((u - tSo) / 0.15); str_ = 0
            bbh, tip = big_hand(img, 120, 214, ph, t, tremble=str_); occ.append(bbh)
            if u < tSo and u > tT:
                spring(img, (tip[0] + 2, tip[1] - 2), (tip[0] + 2 + 30 * str_ + 8, tip[1] - 30 * str_ - 8), str_, acc)
            if tSo < u < tSo + 0.8: ring(img, tip[0], tip[1], (u - tSo) * 1.5, acc);
            inf, bb = put(img, remo, react(u, t, [tSo + 0.1]), 222, flip=True, scale=0.6); occ.append(bb)
            wmood = 'wow' if tSo < u < tSo + 1 else 'ok'
        else:
            if u < tC1:   # creme: escorrega antes de travar
                k = (u - tC) % 1.6; ph = 0.35 * ease(cl((k - 0.3) / 0.5))
                bbh, tip = big_hand(img, 120, 194, ph, t, cream=True); v = 0.08
                if k > 0.8: puff(img, tip[0], tip[1], k - 0.8); wmood = 'squint'
            elif u < tO:   # borracha: gruda, treme e sai lento
                k = (u - tC1) % 2.2; ph = 0 if k < 1.0 else ease(cl((k - 1.0) / 1.0))
                bbh, tip = big_hand(img, 120, 194, ph, t, rubber=True, tremble=1.0 if k < 1.0 else 0); v = 0.92
                wmood = 'squint'
            else:   # na medida certa: estala forte
                k = (u - tO) % 1.4; ph = 0 if k < 0.6 else cl((k - 0.6) / 0.08)
                bbh, tip = big_hand(img, 120, 194, ph, t); v = 0.5
                if k > 0.68: ring(img, tip[0], tip[1], (k - 0.68) * 1.4, acc)
                wmood = 'wow'
            occ.append(bbh)
            vv = v + 0.03 * math.sin(t * 7)
            occ.append(meter(img, 240, vv, acc))
    elif cena == 'luva':
        tD = W('dedais', 'luva') - t0; tO = W('O', 'luva') - t0; tOu = W('Ou', 'luva') - t0; tPr = W('Pra', 'luva') - t0; tMa = W('mal', 'luva') - t0
        if u < tO:   # dedais encaixam com clique
            n = 0 if u < tD else min(3, int((u - tD) / 0.3) + 1)
            bbh, tip = big_hand(img, 120, 210, 0.0, t, thimble=n); occ.append(bbh)
            inf, bb = put(img, remo, pose_for('look', u, t), 220, flip=True, scale=0.6); occ.append(bb)
        elif u < tOu:   # a velocidade despenca
            k = u - tO - 0.6; drop = ease(cl(k / 0.9)) if k > 0 else 0
            occ.append(vbar(img, 70, 246, 86, 32, K['st1'], 'NU', None))
            hb = 86 - 70 * drop + (3 * math.sin(k * 20) * math.exp(-k * 3) if k > 0.9 else 0)
            occ.append(vbar(img, 150, 246, hb, 32, acc, 'DEDAL', None))
            for j in range(3):
                if 0 < k < 1.0: rect(img, 154 + j * 10, 246 - hb - 8 - j * 3, 2, 5, K['white'])
            wmood = 'squint' if drop > 0.5 else 'ok'
        elif u < tPr:   # o Remo de dedais estala: só um tic
            inf, bb = put(img, dedais, snap_pose(u - tOu, t, tMa - tOu), 90); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            if u > tMa:
                puff(img, hx_, hy_ - 4, u - tMa)
                if u < tMa + 0.8: draw_text(img, 'tic', hx_ + 10, hy_ - 18, K['st1'], 2); occ.append((int(hx_) + 8, int(hy_) - 20, int(hx_) + 36, int(hy_) - 2))
            wmood = 'squint'
        else:   # a manopla que funcionaria: ponta dos dedos de fora
            bbh, tip = big_hand(img, 120, 210, 0.0, t, ghost=True); occ.append(bbh)
            sc = ((u - tPr) * 0.7) % 1.0; rect(img, 80, 160 + sc * 96, 90, 1, acc)
            inf, bb = put(img, remo, pose_for('look', u, t), 222, flip=True, scale=0.6); occ.append(bb)
    elif cena == 'placar':
        ts = [W('estalo', 'placar'), W('Estalar', 'placar'), W('Sumir', 'placar')]
        inf, bb = put(img, manopla, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('ESTALO RÁPIDO', 'ok'), ('COM LUVA', 'meio'), ('SUMIR COM TUDO', 'x')]
        rect(img, 60, 158, 184, 64, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 64, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 233, y + 7, K['g1'])
                    elif who == 'meio': icon_meio(img, 233, y + 7, K['f2'])
                    else: icon_x(img, 233, y + 7, K['f0'])
        occ.append((58, 156, 246, 224))
        tV = W('Veredito', 'placar')
        if t > tV + 0.6: occ.append(stamp(img, 'IMPOSSÍVEL', 94, 228, K['f0'], t - tV - 0.6))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tE = W('Estalou', 'loop') - t0; tNi = W('ninguém', 'loop') - t0; tN = W('Nem', 'loop') - t0; tA = W('A', 'loop') - t0
        occ.append(props(img, t, 0))
        occ.append(cricket(img, 118, t))
        if u < tN: pose = snap_pose(u, t, tE + 0.5)
        else: pose = E.keyp([(0, SNAP0), (0.4, EAR), (99, EAR)], u - tN)
        if u > tN + 0.5: pose = dict(pose, head=(0.15, 0.4, 0.35 + 0.05 * math.sin(t * 3)))
        inf, bb = put(img, manopla, pose, 74); occ.append(bb)
        hx_, hy_ = J(inf, 'wrL')
        if u > tNi and int(t * 2) % 2:   # cri-cri do grilo, sem nada mais
            draw_text(img, 'cri cri', 120, GROUND - 46, K['st1'], 2); occ.append((118, GROUND - 48, 120 + tw('cri cri', 2) + 2, GROUND - 32))
        if u > tA:
            if int(t * 5) % 2: disc(img, hx_, hy_, 3, K['teal'])
            zm = (hx_, hy_, 1 + 0.3 * ease(cl((u - tA) / 2.5)))
        wmood = 'squint' if u > tNi else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    if zm:
        img = zoom(img, *zm)
        occ = [(int(zm[0] - 50), int(max(150, zm[1] - 70)), int(zm[0] + 50), 262)]
    return N.finish(img, t, ch, ACCS, [o for o in occ if o], wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
