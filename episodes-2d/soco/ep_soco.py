"""O herói de um soco só — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: macacão grafite com faixa laranja, sem símbolo no peito, cabelo do Remo; robô-caixa genérico.
python3 ep_soco.py --frames 1,9.5   |   python3 ep_soco.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT
import rig
from rig import V, sd_box, sd_ell, sd_capsule, rotz

E.COLS = list(E.COLS)
for nome, cor in (('asf', '#2b2d42'), ('sun1', '#f4a261'), ('sun2', '#e76f51'), ('hot', '#fff4e0'), ('lar', '#f77f00'), ('mus', '#d4a020'),
                  ('tij', '#8a3a2e'), ('reef0', '#0b3a44'), ('reef1', '#177a7a'), ('turq', '#2ec4b6'), ('mag', '#c2367a'), ('robo', '#5fd068')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# ---------------- figurinos ----------------
aliens._m('graf', ['#160c1c', '#2b2d42', '#525a6a', '#8e98a8'])
aliens._m('faixaL', ['#a8403e', '#e76f51', '#f77f00', '#f4a261'])
aliens._m('luva', ['#46282e', '#8a3a2e', '#a8403e', '#e07a44'])
aliens._m('capaM', ['#6a4232', '#946244', '#d4a020', '#fbe2a0'])
aliens._m('sombra', ['#160c1c', '#160c1c', '#2e1e36', '#4e3046'])
aliens._m('luvaA', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
aliens._m('atadura', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])

def _tags(P):
    L, _ = rig.parts(P); tags = []; nsc = 0; arm = False
    for m, f in L:
        if m == 'scarf':
            nsc += 1; arm = True
            if nsc <= 2: continue
            tags.append('arm'); continue
        if m in ('wool', 'inside', 'cape'): continue
        tags.append(('hand' if m == 'skin' else 'arm') if arm and m in ('robe', 'leath', 'skin') else m)
    return tags

CAPE = [0.4]
def heroi(P):
    """macacão grafite, faixa diagonal laranja no peito, luvas curtas vermelho-tijolo, capa curta mostarda rasgada"""
    P = dict(P); P['cape'] = CAPE[0]
    out, J_ = remo(P); tg = _tags(P)
    new = []
    for i, (m, f) in enumerate(out):
        tag = tg[i] if i < len(tg) else None
        if tag == 'arm': m = 'graf'
        elif tag == 'hand': m = 'luva'
        else: m = {'preto2': 'graf', 'preto': 'graf'}.get(m, m)
        new.append((m, f))
    Rch, ch = J_['Rch'], J_['chest']
    L, _ = rig.parts(P)
    capa = [('capaM', f) for m, f in L if m == 'cape'][:2]
    cb = ch + Rch @ V(0, 8, -7.5)
    notch = lambda p, f=capa[1][1], R_=Rch: np.maximum(f(p), -np.minimum.reduce([sd_ell(p, cb + R_ @ V(x, -40, -2), V(3.5, 6, 8), R_) for x in (-9, 0, 9)]))
    capa = [capa[0], ('capaM', notch)]
    new += [('faixaL', lambda p, c=ch + Rch @ V(0, 1.0, 6.6), R_=Rch @ rotz(0.6): sd_box(p, c, (14.0, 2.0, 1.2), 0.6, R_))]
    for s in 'LR':   # punho das luvas
        a, b = J_['el' + s], J_['wr' + s]
        new.append(('luva', lambda p, a=a + (b - a) * 0.6, b=b: sd_capsule(p, a, b, 3.6, 3.4)))
    return capa + new, J_

def boxeador(P):
    """boxeador em silhueta genérica, luvas azuis"""
    out, J_ = remo(P); tg = _tags(P)
    new = [('sombra', f) for m, f in out]
    for s in 'LR':
        c = J_['wr' + s] + J_['d2' + s] * 4.0
        new.append(('luvaA', lambda p, c=c: sd_ell(p, c, V(4.6, 4.6, 4.6))))
    return new, J_

def remo_faixa(P):
    """o Remo com a mão enfaixada por uma fita gigante"""
    out, J_ = remo(P)
    c = J_['wrL'] + J_['d2L'] * 3.5
    out.append(('atadura', lambda p, c=c: sd_ell(p, c, V(6.5, 6.5, 6.5))))
    out.append(('atadura', lambda p, a=J_['elL'], b=J_['wrL']: sd_capsule(p, a + (b - a) * 0.4, b, 4.0, 4.4)))
    return out, J_

ACCS = dict(hook='#f77f00', ch1='#e63946', ch2='#ffb703', ch3='#06d6a0', score='#8ecae6', joke='#f77f00')
CH = dict(gancho='hook', boxe='ch1', elite='ch2', camarao='ch3', placar='score', loop='joke')
S = ST
SEALS = {S['boxe']: '1 BOXE', S['elite']: '2 ELITE', S['camarao']: '3 CAMARÃO'}
LAB = [(0.0, W('Só', 'gancho'), 'UM SOCO SÓ?', None, 'white'),
       (W('Só', 'gancho'), W('O', 'gancho'), 'O MAIS RÁPIDO', 'É DE UM CAMARÃO', 'acc'),
       (W('O', 'gancho'), S['boxe'], 'COBAIA: REMO', None, 'acc'),
       (W('A', 'boxe'), W('E', 'boxe', 1), '3.427 NEWTONS', '350 KG DE UMA VEZ', 'acc'),
       (W('E', 'boxe', 1), S['elite'], 'MÃO A 9 M/S', '33 KM/H', 'white'),
       (S['elite'] + 1.2, W('Mas', 'elite'), '4.800 NEWTONS', 'MEIA TONELADA', 'acc'),
       (W('Mas', 'elite'), S['camarao'], 'TODA FORÇA', 'VOLTA', 'white'),
       (S['camarao'] + 1.2, W('O', 'camarao'), 'GARRA A 23 M/S', 'MAIS QUE O DOBRO', 'acc'),
       (W('O', 'camarao'), S['placar'], 'MINERAL DO', 'SEU OSSO', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'O CAMARÃO VENCE', 'acc'),
       (S['loop'], W('A', 'loop'), 'A PAREDE VENCEU', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('A', 'boxe'), 0.45), (S['elite'], 0.4), (W('toda', 'elite'), 0.2), (W('quebraria', 'elite'), 0.05),
                        (S['camarao'], 0.1), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
PUNCH0 = P(armL=(0.5, 0.2, 1.9), armR=(0.4, 0.3, 1.6), chest=(0.1, 0.4, 0), legL=(0.35, 0.1, 0.5), legR=(-0.35, 0.1, 0.4), hips_y=-1.0)
PUNCH = P(armL=(1.55, 0.05, 0.12), armR=(0.3, 0.3, 1.7), chest=(0.15, -0.4, 0), head=(0.05, -0.1, 0), legL=(0.55, 0.1, 0.4), legR=(-0.5, 0.1, 0.3))
GUARD = P(armL=(0.9, 0.3, 2.0), armR=(0.8, 0.35, 2.1), chest=(0.1, 0.1, 0), legL=(0.3, 0.12, 0.4), legR=(-0.3, 0.12, 0.4), hips_y=-0.8)
BORED = P(armL=(0.1, 0.15, 0.3), armR=(0.1, 0.15, 0.3), head=(0.1, 0.25, 0.08), chest=(0.0, 0.1, 0))
PROUD = P(armL=(1.3, 0.4, 2.2), armR=(0.4, 0.5, 1.6), chest=(-0.08, 0, 0), head=(-0.12, 0.1, 0))
OUCH = P(armL=(1.0, 0.3, 1.6), armR=(1.0, 0.5, 1.2), chest=(0.25, 0.2, 0), head=(0.2, 0.2, 0.15), legL=(0.3, 0.1, 0.5), legR=(-0.2, 0.1, 0.4))

def punch_pose(k, base=None):
    """soco com mola: antecipação (3 quadros), estica, recua"""
    base = base or GUARD
    return E.keyp([(0, base), (0.25, PUNCH0), (0.35, PUNCH), (0.75, PUNCH), (1.2, base)], k)

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_street():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'purp'), (120, 'sun2'), (175, 'sun1'), (210, 'f2')])
    d = np.hypot(xx - 60, yy - 226); img[d < 16] = K['hot']
    rng = np.random.default_rng(6); x = -4
    while x < AW:
        w = int(rng.uniform(20, 36)); top = int(rng.uniform(170, 215))
        img[(yy >= top) & (yy < GROUND) & (xx >= x) & (xx < x + w)] = K['asf'] if x % 2 else K['deep']
        for wy in range(top + 5, GROUND - 10, 8):
            for wx in range(x + 3, x + w - 3, 6):
                if rng.uniform() < 0.35: img[wy:wy + 3, wx:wx + 3] = K['f1']
        x += w + int(rng.uniform(1, 5))
    img[yy >= GROUND] = K['asf']; img[(yy >= GROUND + 14) & (yy < GROUND + 16) & ((xx // 12) % 2 == 0)] = K['f2']
    img[yy >= GROUND + 40] = K['ink']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (150, 'b1')])
    img[(yy > 150) & (yy < GROUND) & (xx % 30 == 0)] = K['b0']
    img[yy >= GROUND] = K['st0']; img[yy >= GROUND + 4] = K['st1']
    img[(yy >= GROUND + 4) & ((xx // 16 + yy // 8) % 2 == 0)] = K['st0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_ring():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (160, 'deep')])
    m = (np.abs(xx - 135) < 20 + (yy - 150) * 0.45) & (yy > 150) & ((xx + yy) % 2 == 0); img[m] = K['purp']
    for ry in (206, 222, 238): img[ry:ry + 2] = K['tij']
    for px_ in (14, 256): img[(yy > 196) & (yy < GROUND) & (xx >= px_ - 2) & (xx < px_ + 2)] = K['st1']
    img[yy >= GROUND] = K['b1']; img[(yy >= GROUND) & (yy < GROUND + 3)] = K['b2']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_reef():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'reef0'), (170, 'reef1')])
    for k in range(6):
        m = (np.abs(xx - (20 + k * 50) - (yy - 150) * 0.3) < 3 + (yy - 150) * 0.02) & (yy > 150) & ((xx + yy) % 2 == 0); img[m] = K['turq']
    rng = np.random.default_rng(8)
    for k in range(14):   # corais
        cx = rng.uniform(0, AW); h = rng.uniform(14, 40)
        for j in range(5):
            a = -math.pi / 2 + (j - 2) * 0.35
            for r in range(int(h)):
                X = int(cx + math.cos(a) * r * 0.6); Y = int(GROUND + math.sin(a) * r)
                if 0 <= X < AW - 1: img[Y, X:X + 2] = K['mag'] if k % 3 == 0 else K['sun2'] if k % 3 == 1 else K['reef0']
    img[yy >= GROUND] = K['sk1']; img[(yy >= GROUND + 3) & ((xx * 7 + yy * 3) % 11 == 0)] = K['sk2']; img[yy >= GROUND + 40] = K['br1']
    return img
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'br0'), (150, 'tij')])
    for ry in range(150, GROUND, 9):
        img[ry] = K['br0']
        off = 0 if (ry // 9) % 2 else 9
        img[(yy > ry) & (yy < ry + 9) & ((xx + off) % 18 == 0)] = K['br0']
    img[yy >= GROUND] = K['br1']; img[(yy >= GROUND) & (xx % 20 == 0)] = K['br0']; img[yy >= GROUND + 40] = K['ink']
    return img
BG = dict(street=build_street(), lab=build_lab(), ring=build_ring(), reef=build_reef(), room=build_room())
LUGAR = dict(gancho='street', boxe='lab', elite='ring', camarao='reef', placar='lab', loop='room')

def ambient(img, place, t):
    rng = np.random.default_rng(2)
    if place == 'reef':
        for k in range(16):   # bolhas subindo
            x = rng.uniform(10, AW - 10) + 2 * math.sin(t * 2 + k); y = GROUND - ((t * rng.uniform(10, 25) + rng.uniform(0, 110)) % 110)
            if y > 152: rect(img, x, y, 2, 2, K['b4'])
    if place == 'street':
        for k in range(4):
            x = (rng.uniform(0, AW) + t * 6) % (AW + 40) - 20; y = 160 + k * 8
            rect(img, x, y, 18, 2, K['sun1'])
    if place == 'lab':
        if int(t * 2) % 2: rect(img, 40, 200, 2, 2, K['robo'])

# ---------------- objetos ----------------
def robot(img, x, y, t, s=1.0, ang=0.0, eyes=True):
    """robô-caixa genérico de 3 olhos verdes; (x, y) = base"""
    w, h = 30 * s, 36 * s
    ca, sa = math.cos(ang), math.sin(ang)
    def R(dx, dy): return (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
    for side in (-1, 1):   # pernas
        a = R(side * 8 * s, 0); b = R(side * 8 * s, -12 * s)
        line(img, a[0], a[1], b[0], b[1], K['ink'], max(2, int(5 * s))); line(img, a[0], a[1], b[0], b[1], K['st1'], max(1, int(3 * s)))
    cx, cy = R(0, -12 * s - h / 2)
    for (dx, dy, rr, c) in ((0, 0, max(w, h) * 0.55, K['ink']),):
        pass
    # corpo como polígono girado
    pts = [R(-w / 2, -12 * s), R(w / 2, -12 * s), R(w / 2, -12 * s - h), R(-w / 2, -12 * s - h)]
    m = np.ones((AH, AW), bool); m2 = np.ones((AH, AW), bool)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        c_ = ((xx - x0) * (y1 - y0) - (yy - y0) * (x1 - x0)); m &= c_ <= 0; m2 &= c_ >= 0
    if m2.sum() > m.sum(): m = m2
    mo = np.zeros_like(m)
    for dx_ in (-1, 0, 1):
        for dy_ in (-1, 0, 1): mo |= np.roll(np.roll(m, dx_, 1), dy_, 0)
    img[mo] = K['ink']; img[m] = K['st2']
    img[m & (((xx - cx) * ca + (yy - cy) * sa) > w * 0.25)] = K['st1']
    img[m & (np.abs(((xx - cx) * -sa + (yy - cy) * ca) - h * 0.1) < 1.5 * s)] = K['st0']
    if eyes:
        for k in (-1, 0, 1):
            ex, ey = R(k * 8 * s, -12 * s - h * 0.65)
            disc(img, ex, ey, 3 * s, K['ink']); disc(img, ex, ey, 2 * s, K['robo'] if int(t * 3 + k) % 4 else K['white'])
    for side in (-1, 1):   # braços
        a = R(side * w / 2, -12 * s - h * 0.6); b = R(side * (w / 2 + 8 * s), -12 * s - h * 0.25 + 3 * math.sin(t * 4 + side))
        line(img, a[0], a[1], b[0], b[1], K['ink'], max(2, int(4 * s))); disc(img, b[0], b[1], 3 * s, K['st0'], K['ink'])
    ant_ = R(0, -12 * s - h); ant2 = R(0, -12 * s - h - 7 * s)
    line(img, ant_[0], ant_[1], ant2[0], ant2[1], K['ink'], 1); disc(img, ant2[0], ant2[1], 2, K['f0'])
    ys, xs = np.nonzero(m)
    if not len(ys): return None
    return (max(0, int(xs.min() - 10 * s)), int(ys.min() - 10 * s), min(AW, int(xs.max() + 10 * s)), min(GROUND + 4, int(ys.max() + 14 * s)))

def star(img, x, y, r, col):
    for k in range(4):
        a = k * math.pi / 2
        line(img, x, y, x + math.cos(a) * r, y + math.sin(a) * r, col, 2)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        line(img, x, y, x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, col, 1)

def dummy(img, x, t, hit=0.0):
    """manequim de testes cinza com cabeça redonda e sensores amarelos"""
    sw = -6 * hit
    rect(img, x - 3, GROUND - 40, 7, 40, K['ink']); rect(img, x - 2, GROUND - 40, 5, 40, K['st0'])
    rect(img, x - 12, GROUND - 4, 25, 4, K['ink'])
    cx = x + sw
    rect(img, cx - 13, GROUND - 82, 26, 44, K['ink']); rect(img, cx - 12, GROUND - 81, 24, 42, K['st1'])
    disc(img, cx, GROUND - 92, 10, K['st1'], K['ink'])
    for (dx, dy) in ((-6, -72), (6, -72), (0, -62), (-6, -52), (6, -52), (-3, -92), (4, -94)):
        rect(img, cx + dx - 1, GROUND + dy - 1, 3, 3, K['f2'] if int(t * 4 + dx) % 3 else K['f1'])
    return (x - 14, GROUND - 104, x + 14, GROUND)

def nbar(img, x, y, w, frac, col, lbl, mark=None):
    rect(img, x - 1, y - 1, w + 2, 14, K['ink']); rect(img, x, y, w, 12, K['deep'])
    rect(img, x, y, max(1, int(w * cl(frac))), 12, col)
    if mark is not None: rect(img, x + int(w * mark), y - 4, 2, 20, K['white'])
    draw_text(img, lbl, x, y + 16, K['white'], 2)
    return (x - 2, y - 5, x + w + 2, y + 32)

def sacks(img, x, n):
    """sacos de cimento empilhados (50 kg cada)"""
    for i in range(n):
        r, c = i // 3, i % 3
        sx = x + c * 18 + (r % 2) * 9; sy = GROUND - 12 - r * 12
        rect(img, sx - 1, sy - 1, 18, 13, K['ink']); rect(img, sx, sy, 16, 11, K['st2']); rect(img, sx + 2, sy + 4, 12, 2, K['st1'])
    return (x - 2, GROUND - 12 - ((n - 1) // 3) * 12 - 2, x + 64, GROUND)

def speedo(img, cx, cy, v, vmax, acc, unit):
    disc(img, cx, cy, 24, K['ink']); disc(img, cx, cy, 22, K['st2'])
    for k in range(9):
        a = math.pi * 0.8 + k * math.pi * 1.4 / 8
        line(img, cx + math.cos(a) * 16, cy + math.sin(a) * 16, cx + math.cos(a) * 21, cy + math.sin(a) * 21, K['ink'], 1)
    a = math.pi * 0.8 + math.pi * 1.4 * cl(v / vmax)
    line(img, cx, cy, cx + math.cos(a) * 18, cy + math.sin(a) * 18, K['f0'], 2); disc(img, cx, cy, 2, K['ink'])
    s = f'{int(v)}'; draw_text(img, s, cx - tw(s, 2) // 2, cy + 6, K['ink'], 2)
    return (cx - 25, cy - 25, cx + 25, cy + 25)

def car_icon(img, x, y):
    rect(img, x - 1, y - 11, 32, 8, K['ink']); rect(img, x, y - 10, 30, 6, K['f0'])
    rect(img, x + 6, y - 17, 16, 7, K['ink']); rect(img, x + 7, y - 16, 14, 6, K['b4'])
    disc(img, x + 7, y - 3, 3, K['ink']); disc(img, x + 23, y - 3, 3, K['ink'])
    return (x - 2, y - 18, x + 32, y + 1)

def arrow(img, x0, y0, x1, y1, col):
    line(img, x0, y0, x1, y1, K['ink'], 6); line(img, x0, y0, x1, y1, col, 4)
    a = math.atan2(y1 - y0, x1 - x0)
    for d in (2.5, -2.5):
        line(img, x1, y1, x1 - math.cos(a + d) * -9, y1 - math.sin(a + d) * -9, col, 3)

def cardboard_building(img, x, t, k):
    rect(img, x - 1, GROUND - 81, 42, 81, K['ink']); rect(img, x, GROUND - 80, 40, 80, K['sk1'])
    for wy in range(GROUND - 72, GROUND - 10, 12):
        for wx in (x + 6, x + 24): rect(img, wx, wy, 9, 7, K['br1'])
    rect(img, x + 40, GROUND - 78, 4, 78, K['br2'])   # dobra do papelão
    return (x - 2, GROUND - 82, x + 45, GROUND)

def shrimp(img, x, y, s, t, claw, flip=False, glow=0):
    """camarão de recife listrado turquesa e magenta, olhos em haste e garra-martelo dobrada como canivete
    claw: 0 = dobrada/armada, 1 = estendida (golpe). (x, y) = cabeça"""
    d = -1 if flip else 1
    n = 9; pts = []
    for i in range(n):   # corpo curvo segmentado
        k = i / (n - 1)
        px_ = x - d * k * 60 * s; py_ = y + 4 * s * math.sin(k * 2.6) + 1.5 * math.sin(t * 3 + k * 4) * s
        pts.append((px_, py_, (9 - 4 * k) * s))
    for (px_, py_, r) in pts: disc(img, px_, py_, r + 1, K['ink'])
    for i, (px_, py_, r) in enumerate(pts):
        disc(img, px_, py_, r, K['turq'] if i % 2 else K['mag'])
        rect(img, px_ - r * 0.4, py_ - r * 0.7, r * 0.6, 1, K['white'])
    tx, ty, _ = pts[-1]   # leque da cauda
    for j in (-1, 0, 1):
        line(img, tx, ty, tx - d * 12 * s, ty + j * 7 * s + 2 * math.sin(t * 4), K['ink'], max(3, int(5 * s)))
        line(img, tx, ty, tx - d * 11 * s, ty + j * 7 * s + 2 * math.sin(t * 4), K['sun2'] if j else K['mag'], max(1, int(3 * s)))
    for i in range(1, 6):   # perninhas nadando
        px_, py_, r = pts[i]
        ph = math.sin(t * 12 + i)
        line(img, px_, py_ + r, px_ + d * 2 * ph * s, py_ + r + 6 * s, K['ink'], 1)
    hx_, hy_, hr = pts[0]
    for j in (-1, 1):   # olhos em haste
        ex = hx_ + d * (6 + 2 * j) * s; ey = hy_ - 12 * s
        line(img, hx_ + d * 3 * s, hy_ - 5 * s, ex, ey, K['ink'], 2)
        disc(img, ex, ey, 3 * s, K['ink']); disc(img, ex, ey, 2 * s, K['turq']); rect(img, ex, ey - 1, 1, 1, K['white'])
    for j in (0, 1):   # antenas
        line(img, hx_ + d * 6 * s, hy_ - 2 * s, hx_ + d * (30 + 8 * j) * s, hy_ - (24 - 10 * j) * s + 2 * math.sin(t * 2 + j), K['sun1'], 1)
    # garra-martelo: pivô visível; antebraço gira de dobrado a estendido
    pv = (hx_ + d * 4 * s, hy_ + 8 * s)
    a0 = math.radians(160) if d > 0 else math.radians(20)
    a1 = math.radians(10) if d > 0 else math.radians(170)
    a = lerp(a0, a1, claw)
    seg1 = (pv[0] + d * 10 * s, pv[1] + 6 * s)
    line(img, pv[0], pv[1], seg1[0], seg1[1], K['ink'], max(4, int(6 * s))); line(img, pv[0], pv[1], seg1[0], seg1[1], K['mag'], max(2, int(4 * s)))
    tip = (seg1[0] + math.cos(a) * 14 * s, seg1[1] - math.sin(a) * 14 * s)
    line(img, seg1[0], seg1[1], tip[0], tip[1], K['ink'], max(4, int(6 * s))); line(img, seg1[0], seg1[1], tip[0], tip[1], K['turq'], max(2, int(4 * s)))
    disc(img, seg1[0], seg1[1], 2.5 * s, K['white'], K['ink'])   # pivô
    disc(img, tip[0], tip[1], 4 * s, K['white'], K['ink'])        # martelo
    if glow: disc(img, tip[0], tip[1], 6 * s, K['hot'])
    xs_ = [p[0] for p in pts] + [hx_ + d * 38 * s, tx - d * 13 * s]; ys_ = [p[1] for p in pts] + [hy_ - 26 * s, hy_ + 26 * s]
    return (int(min(xs_)) - 2, int(min(ys_)) - 2, int(max(xs_)) + 2, int(max(ys_)) + 2), tip

def bubble(img, x, y, k):
    if k <= 0 or k >= 1: return
    r = 4 + 14 * math.sin(k * math.pi)
    for a in np.linspace(0, math.tau, 40): rect(img, x + math.cos(a) * r, y + math.sin(a) * r, 2, 2, K['hot'])

def hammer_zoom(img, cx, cy, t, k):
    """zoom no martelo: casca dura clara por fora, miolo listrado (amortecedor) por dentro"""
    r = 34 * ease(cl(k))
    if r < 2: return None
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['hot'])
    disc(img, cx, cy, r * 0.75, K['ink'])
    for j in range(-6, 7):
        y = cy + j * r * 0.11
        w = math.sqrt(max(0, (r * 0.72) ** 2 - (y - cy) ** 2))
        rect(img, cx - w, y, 2 * w, max(1, int(r * 0.05)), K['turq'] if j % 2 else K['mag'])
    return (int(cx - r - 3), int(cy - r - 3), int(cx + r + 3), int(cy + r + 3))

def tooth_bone(img, x, y):
    rect(img, x - 1, y - 1, 12, 16, K['ink']); rect(img, x, y, 10, 10, K['white']); rect(img, x, y + 10, 4, 4, K['white']); rect(img, x + 6, y + 10, 4, 4, K['white'])
    bx = x + 22
    rect(img, bx, y + 4, 22, 5, K['ink']); rect(img, bx + 1, y + 5, 20, 3, K['white'])
    for (dx, dy) in ((0, 2), (0, 8), (22, 2), (22, 8)): disc(img, bx + dx, y + dy, 3, K['white'], K['ink'])
    return (x - 2, y - 2, bx + 26, y + 16)

def shell(img, x, y, broken, t):
    if broken < 1:
        disc(img, x, y, 11, K['ink']); disc(img, x, y, 10, K['sk2'])
        for j in range(5): line(img, x, y + 9, x - 8 + j * 4, y - 8, K['sk0'], 1)
        if broken > 0.3: line(img, x - 6, y - 4, x + 3, y + 5, K['ink'], 1)
    else:
        for j in range(6):
            a = j * math.pi / 3; d = 6 + (t * 30) % 10
            rect(img, x + math.cos(a) * d, y + math.sin(a) * d, 4, 3, K['sk2'])
    return (x - 12, y - 12, x + 12, y + 12)

def wall(img, x):
    """pilar de tijolo grosso à direita (a parede que vence)"""
    rect(img, x - 2, 150, AW - x + 2, GROUND - 150, K['ink']); rect(img, x, 150, AW - x, GROUND - 150, K['tij'])
    for ry in range(150, GROUND, 9):
        rect(img, x, ry, AW - x, 1, K['br0']); off = 0 if (ry // 9) % 2 else 7
        for bx in range(x + off, AW, 14): rect(img, bx, ry, 1, 9, K['br0'])
        rect(img, x, ry + 1, 3, 7, K['sun2'])
    return (x - 2, 150, AW, GROUND)

def aquarium(img, x, t):
    rect(img, x - 1, GROUND - 48, 52, 34, K['ink']); rect(img, x, GROUND - 47, 50, 32, K['reef1'])
    rect(img, x, GROUND - 47, 50, 3, K['b4'])
    rect(img, x - 10, GROUND - 14, 70, 4, K['br2']); rect(img, x - 6, GROUND - 10, 4, 10, K['br0']); rect(img, x + 52, GROUND - 10, 4, 10, K['br0'])
    return (x - 11, GROUND - 49, x + 61, GROUND)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    CAPE[0] = 0.4 + 0.15 * math.sin(t * 2.6) + 0.05 * math.sin(t * 7.3)
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    if cena == 'gancho':
        tS = W('soco', 'gancho', 1) - t0; tSo = W('Só', 'gancho') - t0; tC = W('camarão', 'gancho') - t0; tO = W('O', 'gancho') - t0
        tT = W('testar', 'gancho') - t0
        if u < tSo:
            hit = tS + 0.35
            if u < tS - 0.3:   # de costas pro robô, entediado
                inf, bb = put(img, heroi, breathe(BORED, t), 96, flip=True)
            else:
                inf, bb = put(img, heroi, punch_pose(u - (tS - 0.3), BORED), 100)
            occ.append(bb)
            if u < hit:
                rx = lerp(240, 150, ease(cl(u / (hit - 0.1))))
                occ.append(robot(img, rx, GROUND - abs(math.sin(u * 6)) * 2, t, 1.4))
            else:   # voa em arco até sumir atrás dos prédios
                k = cl((u - hit) / 1.6)
                cx_ = lerp(170, 250, k); cy_ = 225 - 50 * math.sin(k * math.pi * 0.62) + 10 * k * k
                sc_r = 1.4 - 1.05 * k; ang = k * 9; L_ = 30 * sc_r
                if k < 1: occ.append(robot(img, cx_ - L_ * math.sin(ang), cy_ + L_ * math.cos(ang), t, sc_r, ang=ang))
                else: star(img, 238, 176, 6 + 2 * math.sin(t * 12), K['hot'])
                if u - hit < 0.07: flash = 1
                if u - hit < 0.3: shake = 3
                wmood = 'wow'
        elif u < tO:   # o soco mais rápido é de um camarão
            inf, bb = put(img, heroi, pose_for('look', u, t) if u < tC else pose_for('recoil', u - tC, t), 70); occ.append(bb)
            if u > tC - 0.3:
                k = eout(cl((u - tC + 0.3) / 0.5))
                bb2, tip = shrimp(img, 200, GROUND - 40 - 20 * (1 - k) + 2 * math.sin(t * 3), 0.9 * k + 0.05, t, 1 if (u * 2) % 1 < 0.15 else 0)
                occ.append(bb2)
        else:   # carimbo do laboratório
            k = u - tO
            inf, bb = put(img, heroi, breathe(GUARD, t), 100); occ.append(bb)
            if u > tT:
                s = 'EM TESTE'; kk = cl((u - tT) / 0.15); sc_ = 3
                w_ = tw(s, sc_) + 14
                rect(img, 135 - w_ // 2 - 2, 176, w_ + 4, 34, K['f0']); rect(img, 135 - w_ // 2, 178, w_, 30, K['hot'])
                draw_text(img, s, 135 - tw(s, sc_) // 2, 184, K['f0'], sc_)
                occ.append((135 - w_ // 2 - 3, 175, 135 + w_ // 2 + 3, 211))
                if u - tT < 0.2: shake = 2
    elif cena == 'boxe':
        tE = W('E', 'boxe') - t0; tA = W('A', 'boxe') - t0; tTr = W('três', 'boxe') - t0; tTz = W('trezentos', 'boxe') - t0
        tE2 = W('E', 'boxe', 1) - t0; tN = W('nove', 'boxe') - t0; tTi = W('trinta', 'boxe') - t0
        if u < tE:   # na ficção: um soco derruba um monstro
            img[:] = BG['street']
            k = u - 1.4
            inf, bb = put(img, heroi, punch_pose(k) if k > 0 else breathe(GUARD, t), 90); occ.append(bb)
            fall = ease(cl((k - 0.4) / 0.6))
            occ.append(robot(img, 190 + 20 * fall, GROUND, t, 1.6, ang=fall * 1.5, eyes=fall < 0.9))
            if 0.35 < k < 0.45: flash = 1
            if 0.35 < k < 0.7: shake = 2
        else:
            # boxeador socando o boneco em loop
            cyc = 1.2; ph = (u % cyc)
            hit = 0.35 < ph < 0.6
            inf, bb = put(img, boxeador, punch_pose(ph), 70, scale=0.85); occ.append(bb)
            occ.append(dummy(img, 122, t, 1.0 if hit else 0.0))
            if hit:
                for j in range(4):
                    a = j * math.pi / 2 + 0.6; rect(img, 112 + math.cos(a) * 10, GROUND - 70 + math.sin(a) * 10, 2, 2, K['hot'])
            if u > tTr - 0.2 and u < tE2:
                kk = ease(cl((u - tTr + 0.2) / 1.0))
                occ.append(nbar(img, 150, 166, 80, 0.71 * kk, acc, f'{int(3427 * kk)} N'))
                if u > tTz:
                    n = min(7, int((u - tTz) / 0.18) + 1)
                    occ.append(sacks(img, 160, n))
                    if n >= 7: occ.append(panel(img, '350 KG', 160, 214 - 2, acc))
            if u >= tE2:
                v = 33 * ease(cl((u - tN) / 1.2)) if u > tN else 0
                occ.append(speedo(img, 190, 200, v, 40, acc, 'KM/H'))
                if u > tTi: occ.append(panel(img, '33 KM/H', 160, 234, acc))
                elif u > tN: occ.append(panel(img, '9 M/S', 168, 234, acc))
    elif cena == 'elite':
        tQ = W('quatro', 'elite') - t0; tMe = W('meia', 'elite') - t0; tTo = W('toda', 'elite') - t0; tSu = W('sua', 'elite') - t0
        tFa = W('faixa', 'elite') - t0; tUm = W('Um', 'elite') - t0; tBr = W('braço', 'elite') - t0
        if u < tTo - 0.6:   # o melhor do mundo: barra passa a anterior
            cyc = 1.2; ph = (u % cyc)
            inf, bb = put(img, boxeador, punch_pose(ph), 60, scale=0.85); occ.append(bb)
            occ.append(dummy(img, 112, t, 1.0 if 0.35 < ph < 0.6 else 0.0))
            kk = ease(cl((u - tQ + 0.2) / 1.0)) if u > tQ - 0.2 else 0
            occ.append(nbar(img, 146, 166, 84, 0.71 + 0.29 * kk, acc, f'{int(3427 + 1373 * kk)} N', mark=0.71))
            if u > tMe:
                occ.append(car_icon(img, 168, 238))
                rect(img, 156, 238, 56, 4, K['ink']); rect(img, 157, 239, 54, 2, K['st2'])
                occ.append((154, 218, 214, 244))
        elif u < tUm:   # toda força volta
            k = u - (tTo - 0.6)
            pose = punch_pose(min(k, 0.7)) if k < 0.7 else (PUNCH if u < tFa else breathe(GUARD, t))
            inf, bb = put(img, heroi, pose, 92); occ.append(bb)
            occ.append(dummy(img, 160, t, 1.0 if 0.35 < k < 0.8 else 0.0))
            hx_, hy_ = J(inf, 'wrL')
            if u > tTo and u < tFa:
                arrow(img, hx_ + 4, hy_ - 10, hx_ + 34, hy_ - 10, K['f0'])
                arrow(img, hx_ + 4, hy_ + 10, hx_ - 26, hy_ + 10, K['b3'])
                occ.append((hx_ - 30, hy_ - 18, hx_ + 40, hy_ + 18))
            if u > tSu and u < tFa and int(t * 8) % 2:
                disc(img, hx_ + 3, hy_ + 1, 6, K['f0'])
            if u > tFa:   # faixa se enrolando na mão
                kk = cl((u - tFa) / 0.8)
                for j in range(int(kk * 6)):
                    rect(img, hx_ - 3, hy_ - 5 + j * 2, 8, 1, K['white'])
                occ.append(panel(img, 'FAIXA E LUVA', 64, 166, acc))
        else:   # prédio de cartolina e o braço que racha
            k = u - tUm
            occ.append(cardboard_building(img, 186, t, k))
            pose = punch_pose(k - 0.6) if k > 0.6 else breathe(GUARD, t)
            if u > tBr: pose = OUCH
            inf, bb = put(img, heroi, pose, 120); occ.append(bb)
            if u > tBr - 0.3:   # rachadura desenhada no braço
                ex, ey = J(inf, 'elL'); wx, wy = J(inf, 'wrL')
                mx, my = (ex + wx) / 2, (ey + wy) / 2
                line(img, mx - 3, my - 4, mx, my, K['hot'], 1); line(img, mx, my, mx - 2, my + 4, K['hot'], 1); line(img, mx - 2, my + 4, mx + 2, my + 7, K['hot'], 1)
                wmood = 'squint'
            if u > W('quebraria', 'elite') - t0: occ.append(panel(img, 'QUEBRA ANTES', 64, 166, K['f0']))
    elif cena == 'camarao':
        tCa = W('camarão', 'camarao') - t0; tG = W('garra', 'camarao') - t0; tV = W('vinte', 'camarao') - t0; tDo = W('dobro', 'camarao') - t0
        tO = W('O', 'camarao') - t0; tMa = W('martelo', 'camarao') - t0; tOs = W('ossos', 'camarao') - t0; tB = W('Bate', 'camarao') - t0
        tNq = W('não', 'camarao') - t0
        if u < tO:
            # garra: armada (dobrada), trava 4 quadros, dispara
            if u < tG: claw = 0.15 + 0.1 * math.sin(t * 2)
            elif u < tV: claw = lerp(0.15, 0.0, ease(cl((u - tG) / 0.4)))
            else:
                k = (u - tV) % 1.6
                claw = 1.0 if k < 0.25 else lerp(1.0, 0.0, ease(cl((k - 0.25) / 0.5))) if k < 0.9 else 0.0
            sx = 160 + 6 * math.sin(t * 0.8)
            bb, tip = shrimp(img, sx, 194, 1.5, t, claw, glow=1 if u > tV and (u - tV) % 1.6 < 0.08 else 0); occ.append(bb)
            if u > tV:
                k = ((u - tV) % 1.6) / 0.6
                bubble(img, tip[0] + 8, tip[1], k)
            if u > tCa and u < tG:
                occ.append(panel(img, 'POUCOS CM', 150, 246, acc))
            if u > tDo:   # comparação em barras
                kk = ease(cl((u - tDo) / 0.8))
                rect(img, 52, 226, 188, 44, K['ink'])
                draw_text(img, 'MÃO 9', 58, 230, K['white'], 2); rect(img, 156, 232, int(80 * 9 / 23 * kk), 8, K['b3'])
                draw_text(img, 'GARRA 23', 58, 252, acc, 2); rect(img, 156, 254, int(80 * kk), 8, acc)
                occ.append((50, 224, 242, 272))
        elif u < tB:   # zoom no martelo: casca dura + amortecedor; dente e osso ao lado
            bb, tip = shrimp(img, 214, 236, 0.7, t, 0.1); occ.append(bb)
            occ.append(hammer_zoom(img, 104, 206, t, (u - tMa + 0.3) / 0.6))
            if u > tMa: line(img, 138, 206, tip[0], tip[1], K['white'], 1)
            if u > tOs: occ.append(tooth_bone(img, 160, 168))
            if u > W('amortecedor', 'camarao') - t0: occ.append(panel(img, 'AMORTECEDOR', 58, 248, acc))
        else:   # bate, bate... e não quebra (a concha quebra)
            k = u - tB
            hits = [0, W('bate', 'camarao') - t0 - tB, W('bate', 'camarao') - t0 - tB + 0.35]
            last = max([h for h in hits if k >= h], default=-1)
            claw = 1.0 if 0 <= k - last < 0.15 else 0.2
            bb, tip = shrimp(img, 120, 222, 1.4, t, claw); occ.append(bb)
            nb = sum(1 for h in hits if k >= h)
            occ.append(shell(img, 196, 236, 1 if nb >= 3 else 0.5 * nb, t))
            if 0 <= k - last < 0.08: shake = 1
            if u > tNq: occ.append(panel(img, 'NÃO QUEBRA', 60, 166, acc))
    elif cena == 'placar':
        ts = [W('soco', 'placar'), W('Derrubar', 'placar'), W('Soco', 'placar')]
        inf, bb = put(img, heroi, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 34, scale=0.75); occ.append(bb)
        items = [('MEIA TONELADA', 'meio'), ('UM GOLPE SÓ', 'meio'), ('DESTRÓI PRÉDIO', 'x')]
        rect(img, 56, 160, 184, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 75, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 65, y + 6, K['turq'])
                    elif who == 'meio': icon_meio(img, 65, y + 6, K['f2'])
                    else: icon_x(img, 65, y + 6, K['f0'])
        occ.append((54, 158, 240, 228))
        if t > W('camarão', 'placar'):
            bb2, tip = shrimp(img, 196, 246, 0.6, t, 1 if (t * 1.5) % 1 < 0.12 else 0.1); occ.append(bb2)
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tD = W('Deu', 'loop') - t0; tVe = W('venceu', 'loop') - t0; tAg = W('Agora', 'loop') - t0; tA = W('A', 'loop') - t0
        hitT = tD + 0.3 + 0.35
        if u < tAg:
            k = u - tD - 0.3
            pose = punch_pose(min(k, 0.75), GUARD) if k > 0 else breathe(GUARD, t)
            if u > hitT + 0.5: pose = OUCH if u < tVe else E.keyp([(0, OUCH), (0.2, P(armL=(1.2, 0.2, 0.8), chest=(0.3, 0, 0), head=(0.3, 0, 0))), (0.5, OUCH)], (u - tVe) % 0.5)
            inf, bb = put(img, heroi, pose, 178, flip=False); occ.append(bb)
            occ.append(wall(img, 222))
            if hitT < u < hitT + 0.3: shake = 2
            if u > tVe - 0.2:   # estrela de dor na mão
                hx_, hy_ = J(inf, 'wrL'); star(img, hx_ + 4, hy_, 9 + 2 * math.sin(t * 20), K['f1'])
                wmood = 'squint'
        else:
            occ.append(aquarium(img, 186, t))
            look = u > tA
            pose = breathe(PROUD, t) if not look else pose_for('look', u, t)
            inf, bb = put(img, remo_faixa, pose, 96); occ.append(bb)
            bb2, tip = shrimp(img, 214, GROUND - 32, 0.32, t, 0.1 if (t * 1.2) % 1 > 0.1 else 1); occ.append(bb2)
            if look:
                k = u - tA
                for j in range(3):
                    r = 6 + ((k * 12 + j * 5) % 18)
                    for a in np.linspace(0, math.tau, 24): rect(img, tip[0] + math.cos(a) * r, tip[1] + math.sin(a) * r, 1, 1, K['turq'])
                wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
