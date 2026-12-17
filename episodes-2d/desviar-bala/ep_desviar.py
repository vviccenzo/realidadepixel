"""Dá pra desviar de uma bala? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: sem casaco preto longo, sem óculos escuros, sem chuva de código; o Remo de jaqueta curta vinho.
Nenhuma arma aparece apontada: o disparo é só um clarão fora de quadro.
python3 ep_desviar.py --frames 1,9.5   |   python3 ep_desviar.py A END tag"""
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
from rig import V, sd_box, sd_ell, sd_capsule

E.COLS = list(E.COLS)
for nome, cor in (('lime', '#b8ff3d'), ('cyan', '#4cd8e8'), ('vinho', '#7a1e34'), ('gal0', '#2a2e36'), ('gal1', '#3e4450'), ('fly', '#2e6a9a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('vinho', ['#160c1c', '#4e1424', '#7a1e34', '#a8403e'])
aliens._m('calca', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('tenis', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('sombra', ['#160c1c', '#160c1c', '#2e1e36', '#4e3046'])

def _tags(P):
    """marca peças: perna (canela), tênis, braço"""
    L, _ = rig.parts(P); tags = []; nsc = 0; arm = False; legs = True; nl = 0
    for m, f in L:
        if m == 'robe': legs = False
        if m == 'scarf':
            nsc += 1; arm = True
            if nsc <= 2: continue
            tags.append('arm'); continue
        if m in ('wool', 'inside', 'cape'): continue
        if legs and m == 'leath':
            nl += 1; tags.append('shin' if nl % 3 == 1 else 'shoe'); continue
        tags.append('arm' if arm and m in ('robe', 'leath') else m)
    return tags

def jaqueta(P):
    """jaqueta curta vinho, calça cinza e tênis brancos"""
    out, J_ = remo(P); tg = _tags(P); new = []
    for i, (m, f) in enumerate(out):
        tag = tg[i] if i < len(tg) else None
        if tag == 'arm': m = 'vinho'
        elif tag == 'shoe': m = 'tenis'
        elif tag == 'shin': m = 'calca'
        else: m = {'preto2': 'vinho', 'preto': 'calca'}.get(m, m)
        new.append((m, f))
    return new, J_
def colega(P):
    out, J_ = remo(P)
    return [('sombra', f) for m, f in out], J_

ACCS = dict(hook='#b8ff3d', ch1='#ffd34d', ch2='#ff7a3d', ch3='#4dffb8', ch4='#ff7a3d', score='#ffd34d', joke='#b8ff3d')
CH = dict(gancho='hook', reflexo='ch1', bala='ch2', mosca='ch3', longe='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['reflexo']: '1 REFLEXO', S['bala']: '2 BALA', S['mosca']: '3 MOSCA', S['longe']: '4 LONGE'}
LAB = [(0.0, W('O', 'gancho', 1), 'DÁ PRA DESVIAR', 'DE UMA BALA?', 'white'),
       (W('O', 'gancho', 1), S['reflexo'], 'COBAIA: REMO', None, 'acc'),
       (S['reflexo'] + 1.2, W('É', 'reflexo'), '233 MILÉSIMOS', 'PRA REAGIR', 'acc'),
       (W('É', 'reflexo'), S['bala'], 'QUASE UM QUARTO', 'DE SEGUNDO', 'white'),
       (S['bala'] + 1.2, W('A', 'bala'), '375 METROS', 'POR SEGUNDO', 'acc'),
       (W('A', 'bala'), S['mosca'], 'A 5 METROS:', '13 MILÉSIMOS', 'white'),
       (S['mosca'] + 1.2, W('Mas', 'mosca'), 'MOSCA: ~300', 'NÓS: ~65', 'acc'),
       (W('Mas', 'mosca'), S['longe'], '4X NÃO É 18X', None, 'white'),
       (S['longe'] + 1.2, W('Mas', 'longe'), 'MAIS DE 87', 'METROS', 'acc'),
       (W('Mas', 'longe'), S['placar'], 'VER, ADIVINHAR', 'E SAIR', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'DE PERTO', 'acc'),
       (S['loop'], W('A', 'loop'), 'MODO LENTO', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('duzentos', 'reflexo'), 0.35), (W('oitenta', 'bala'), 0.15), (W('dezoito', 'bala'), 0.05),
                        (W('A', 'mosca'), 0.2), (W('Mas', 'mosca'), 0.1), (W('Distância', 'longe'), 0.3), (W('Mas', 'longe'), 0.15),
                        (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
ARC = P(chest=(-1.0, 0, 0), head=(-0.5, 0, 0), pel=(-0.15, 0, 0), legL=(0.75, 0.15, 1.3), legR=(0.25, 0.15, 1.1),
        armL=(1.3, 0.7, 0.3), armR=(1.1, 0.8, 0.3), hips_y=-6.0)
ARC_MID = mixp(IDLE, ARC, 0.5)
POSE_OK = P(armL=(0.4, 0.5, 1.6), armR=(1.4, 0.3, 0.3), chest=(-0.05, 0.1, 0), head=(-0.1, 0.15, 0))
READY = P(armL=(0.7, 0.15, 1.1), armR=(0.2, 0.25, 0.4), chest=(0.15, 0, 0), head=(0.15, 0.05, 0))
PRESS = P(armL=(1.05, 0.1, 0.25), armR=(0.2, 0.25, 0.4), chest=(0.25, 0, 0), head=(0.2, 0.05, 0))
TOSS0 = P(armL=(2.4, 0.2, 1.4), armR=(0.2, 0.3, 0.4), chest=(-0.1, 0.2, 0))
TOSS1 = P(armL=(1.3, 0.1, 0.2), armR=(0.2, 0.3, 0.4), chest=(0.1, -0.1, 0))

def ghost(img, build, pose, x, col, scale=0.8, ground=GROUND, flip=False):
    """rastro de câmera lenta: cópia do corpo só em pontilhado"""
    im, info, bot = E.sprite(build, pose, scale, E.YAW, flip)
    X = int(round(x - im.shape[1] / 2)); Y = int(round(ground - bot))
    ys, xs = np.nonzero(im[..., 3] > 0)
    ok = ((ys + xs) % 2 == 0)
    ys, xs = ys[ok] + Y, xs[ok] + X
    ok = (ys >= 0) & (ys < AH) & (xs >= 0) & (xs < AW)
    img[ys[ok], xs[ok]] = col

def slowmo(img, k):
    """tom esverdeado da câmera lenta"""
    if k <= 0: return img
    return (img.astype(np.float32) * (1 - 0.32 * k) + K['lime'].astype(np.float32) * 0.32 * k * 0.6).astype(np.uint8)

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_hall():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'gal0'), (150, 'gal1')])
    for x0 in (20, 92, 164, 236):   # pilastras
        img[(yy > 150) & (yy < GROUND) & (xx >= x0) & (xx < x0 + 14)] = K['gal0']
        img[(yy > 150) & (yy < GROUND) & (xx >= x0) & (xx < x0 + 3)] = K['st0']
    for x0 in range(30, AW, 60):   # luz de cima
        m = (np.abs(xx - x0) < 4 + (yy - 150) * 0.25) & (yy > 150) & (yy < GROUND) & ((xx + yy) % 3 == 0); img[m] = K['st0']
    img[yy >= GROUND] = K['st0']; img[(yy >= GROUND) & ((xx // 20 + yy // 10) % 2 == 0)] = K['gal1']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (150, 'b1')])
    img[(yy > 150) & (yy < GROUND) & (xx % 30 == 0)] = K['b0']
    img[yy >= GROUND] = K['st0']; img[yy >= GROUND + 4] = K['st1']
    img[(yy >= GROUND + 4) & ((xx // 16 + yy // 8) % 2 == 0)] = K['st0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_range():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'gal0'), (150, 'deep')])
    for x0 in range(0, AW, 40): img[(yy > 150) & (yy < 236) & (xx >= x0) & (xx < x0 + 2)] = K['gal1']
    img[(yy >= 236) & (yy < GROUND)] = K['gal1']
    img[yy >= GROUND] = K['br1']; img[yy >= GROUND + 3] = K['br0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_kitchen():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'sk1'), (150, 'sk2')])
    img[(yy > 150) & (yy < 222) & ((xx // 8 + yy // 8) % 2 == 0)] = K['f2']
    rect(img, 186, 160, 56, 40, K['ink']); rect(img, 188, 162, 52, 36, K['b4']); disc(img, 226, 174, 7, K['f2'])
    rect(img, 213, 162, 2, 36, K['ink'])
    rect(img, 0, 236, AW, 26, K['ink']); rect(img, 0, 237, AW, 4, K['br2']); rect(img, 0, 241, AW, 21, K['br1'])   # mesa
    img[yy >= GROUND] = K['st1']; img[(yy >= GROUND) & ((xx // 12 + yy // 6) % 2 == 0)] = K['st2']; img[yy >= GROUND + 40] = K['st0']
    return img
def build_office():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (150, 'st0')])
    rect(img, 36, 162, 40, 28, K['ink']); rect(img, 38, 164, 36, 24, K['b4'])
    img[yy >= GROUND] = K['b1']; img[(yy >= GROUND) & (xx % 16 == 0)] = K['b0']; img[yy >= GROUND + 40] = K['ink']
    return img
BG = dict(hall=build_hall(), lab=build_lab(), range=build_range(), kitchen=build_kitchen(), office=build_office())
LUGAR = dict(gancho='hall', reflexo='lab', bala='range', mosca='kitchen', longe='range', placar='lab', loop='office')

def ambient(img, place, t):
    rng = np.random.default_rng(4)
    if place in ('hall', 'range'):
        for k in range(14):   # poeira na luz
            x = (rng.uniform(0, AW) + t * rng.uniform(2, 6)) % AW; y = 160 + (rng.uniform(0, 90) + t * 3) % 90
            if (t + k) % 2 < 1.6: rect(img, x, y, 1, 1, K['st2'])

# ---------------- objetos ----------------
def clock(img, cx, cy, r, ang, acc):
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['white'])
    for k in range(12):
        a = k * math.pi / 6; rect(img, cx + math.cos(a) * (r - 3) - 1, cy + math.sin(a) * (r - 3) - 1, 2, 2, K['ink'])
    line(img, cx, cy, cx + math.cos(ang) * (r - 4), cy + math.sin(ang) * (r - 4), K['f0'], 2)
    line(img, cx, cy, cx + math.cos(ang * 0.08) * (r - 9), cy + math.sin(ang * 0.08) * (r - 9), K['ink'], 2)
    disc(img, cx, cy, 2, K['ink'])
    return (cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3)

def bullet(img, x, y, t, d=1, rings=True, s=1.0):
    """projétil cinza-metálico com anéis de ar atrás"""
    if rings:
        for k in range(3):
            rx = x - d * (10 + k * 9) * s; rr = (4 + k * 3) * s
            for a in np.linspace(-1.3, 1.3, 14): rect(img, rx - d * math.cos(a) * rr * 0.4, y + math.sin(a) * rr, 1, 1, K['st2'])
    rect(img, x - d * 6 * s - (0 if d > 0 else 0), y - 3 * s, 8 * s, 6 * s, K['ink'])
    disc(img, x + d * 2 * s, y, 3 * s, K['ink'])
    rect(img, x - d * 5 * s if d > 0 else x - 1, y - 2 * s, 7 * s, 4 * s, K['st1'])
    disc(img, x + d * 2 * s, y, 2 * s, K['st2']); rect(img, x - 3 * s, y - 2 * s, 4 * s, 1, K['white'])
    return (int(x - 40 * s), int(y - 12 * s), int(x + 10 * s), int(y + 12 * s))

def muzzle_flash(img, x, y, k):
    if k <= 0 or k > 1: return
    r = 14 * (1 - k)
    for j in range(8):
        a = j * math.pi / 4; line(img, x, y, x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6, K['f2'], 2)
    disc(img, x, y, r, K['white'])

def lamp(img, x, y, on):
    line(img, x, 150, x, y - 8, K['ink'], 1)
    rect(img, x - 7, y - 9, 15, 5, K['ink']); rect(img, x - 6, y - 8, 13, 3, K['st1'])
    disc(img, x, y, 7, K['ink']); disc(img, x, y, 6, K['f2'] if on else K['st0'])
    if on:
        for j in range(8):
            a = j * math.pi / 4; line(img, x + math.cos(a) * 10, y + math.sin(a) * 10, x + math.cos(a) * 15, y + math.sin(a) * 15, K['f2'], 1)
    return (x - 16, y - 16, x + 16, y + 16)

def button(img, x, pressed):
    rect(img, x - 12, GROUND - 46, 25, 46, K['ink']); rect(img, x - 11, GROUND - 45, 23, 45, K['st1'])
    h = 3 if pressed else 7
    rect(img, x - 8, GROUND - 46 - h, 17, h + 1, K['ink']); rect(img, x - 7, GROUND - 46 - h + 1, 15, h, K['f0'])
    return (x - 13, GROUND - 56, x + 13, GROUND)

def ruler(img, x0, x1, y, m0, m1, step, acc, lbl=True):
    rect(img, x0, y, x1 - x0, 3, K['f2']); rect(img, x0, y + 3, x1 - x0, 1, K['ink'])
    n = int((m1 - m0) / step)
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n; rect(img, x, y - 3, 1, 6, K['f2'])
    return (x0 - 1, y - 4, x1 + 1, y + 5)

def target(img, x, y, hole):
    rect(img, x - 1, y - 21, 22, 42, K['ink']); rect(img, x, y - 20, 20, 40, K['white'])
    for r in (8, 5, 2): disc(img, x + 10, y, r, K['f0'] if r != 5 else K['white'])
    rect(img, x + 9, y + 20, 2, GROUND - y - 20, K['ink'])
    if hole:
        disc(img, x + 10, y, 3, K['ink'])
        for j in range(5):
            a = j * 1.3; line(img, x + 10, y, x + 10 + math.cos(a) * 7, y + math.sin(a) * 7, K['st0'], 1)
    return (x - 2, y - 22, x + 22, GROUND)

def stopwatch(img, x, y, ms, acc):
    s = f'{int(ms)} MS'
    disc(img, x + 10, y + 10, 12, K['ink']); disc(img, x + 10, y + 10, 10, K['white'])
    a = -math.pi / 2 + ms / 1000 * math.tau * 2
    line(img, x + 10, y + 10, x + 10 + math.cos(a) * 8, y + 10 + math.sin(a) * 8, K['f0'], 1)
    rect(img, x + 8, y - 4, 5, 3, K['ink'])
    b = panel(img, s, x + 26, y + 2, acc)
    return (x - 3, y - 5, b[2], y + 24)

def fly(img, x, y, t, s=1.0, flying=False):
    """mosca varejeira original: corpo azul-metálico, asas transparentes pontilhadas"""
    wing = math.sin(t * 60) if flying else 0.2
    for d in (-1, 1):   # asas
        wx, wy = x - 2 * s, y - 5 * s - wing * 4 * s
        for i in range(int(9 * s)):
            for j in range(int(5 * s)):
                if (i + j) % 2 == 0: rect(img, wx + d * i * 0.6 - i * 0.6, wy - j + i * 0.2 * d, 1, 1, K['b4'])
    disc(img, x - 4 * s, y, 5 * s, K['ink']); disc(img, x - 4 * s, y, 4 * s, K['fly'])
    rect(img, x - 6 * s, y - 2 * s, 3 * s, 1, K['b4'])
    disc(img, x + 3 * s, y - 1 * s, 3.5 * s, K['ink']); disc(img, x + 3 * s, y - 1 * s, 2.5 * s, K['fly'])
    disc(img, x + 6 * s, y - 2 * s, 2.5 * s, K['f0'])   # olho grande
    if not flying:
        for i in range(3): line(img, x - 4 * s + i * 3 * s, y + 3 * s, x - 6 * s + i * 4 * s, y + 7 * s, K['ink'], 1)
    return (int(x - 12 * s), int(y - 14 * s), int(x + 10 * s), int(y + 8 * s))

def film(img, x0, y, w, nframes, t, col, lbl):
    """fita de filme passando: quadros por segundo diferentes"""
    rect(img, x0 - 1, y - 1, w + 2, 22, K['ink']); rect(img, x0, y, w, 20, K['deep'])
    fw = w / (nframes / 10)
    off = (t * 40) % fw
    x = x0 - off
    while x < x0 + w:
        a, b = max(x0, x + 1), min(x0 + w, x + fw - 1)
        if b > a: rect(img, a, y + 4, b - a, 12, col)
        x += fw
    for k in range(0, w, 6): rect(img, x0 + k, y + 1, 3, 2, K['st1']); rect(img, x0 + k, y + 17, 3, 2, K['st1'])
    rect(img, x0 - 1, y + 21, tw(lbl, 2) + 6, 18, K['ink']); draw_text(img, lbl, x0 + 2, y + 24, K['white'], 2)
    return (x0 - 2, y - 2, x0 + w + 2, y + 40)

def slipper(img, x, y):
    rect(img, x - 18, y - 6, 36, 10, K['ink']); rect(img, x - 17, y - 5, 34, 8, K['b2'])
    rect(img, x - 6, y - 12, 14, 7, K['ink']); rect(img, x - 5, y - 11, 12, 5, K['b3'])
    return (x - 19, y - 13, x + 19, y + 5)

def bars(img, x, y, vals, acc):
    for i, (v, lbl, c) in enumerate(vals):
        h = int(v * 3.5)
        rect(img, x + i * 50 - 1, y - h - 1, 32, h + 1, K['ink']); rect(img, x + i * 50, y - h, 30, h, c)
        rect(img, x + i * 50 + 15 - tw(lbl, 2) // 2 - 3, y - h - 19, tw(lbl, 2) + 6, 18, K['ink'])
        draw_text(img, lbl, x + i * 50 + 15 - tw(lbl, 2) // 2, y - h - 16, K['white'], 2)
    return (x - 2, y - 18 * 4 - 18, x + 50 * len(vals), y + 1)

def pillar(img, x):
    rect(img, x - 1, 160, 22, GROUND - 160, K['ink']); rect(img, x, 160, 20, GROUND - 160, K['st1']); rect(img, x, 160, 4, GROUND - 160, K['st2'])
    return (x - 2, 160, x + 22, GROUND)

def desk(img, x):
    rect(img, x - 1, GROUND - 40, 72, 6, K['ink']); rect(img, x, GROUND - 39, 70, 4, K['br2'])
    rect(img, x + 4, GROUND - 34, 4, 34, K['br0']); rect(img, x + 62, GROUND - 34, 4, 34, K['br0'])
    rect(img, x + 26, GROUND - 58, 26, 18, K['ink']); rect(img, x + 27, GROUND - 57, 24, 14, K['b3'])
    return (x - 2, GROUND - 59, x + 72, GROUND)

def paperball(img, x, y):
    disc(img, x, y, 4, K['ink']); disc(img, x, y, 3, K['white']); rect(img, x - 1, y - 1, 2, 1, K['st1'])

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
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0; slow = 0
    if cena == 'gancho':
        tTi = W('tiro', 'gancho') - t0; tTe = W('tempo', 'gancho') - t0; tDo = W('dobra', 'gancho') - t0
        tPa = W('passa', 'gancho') - t0; tO = W('O', 'gancho', 1) - t0
        slow = ease(cl((u - tTe) / 0.5)) * (1 - ease(cl((u - tO + 0.3) / 0.5)))
        # relógio gigante que desacelera
        ang = t * 6 if u < tTe else (tTe + t0) * 6 + (u - tTe) * lerp(6, 0.3, ease(cl((u - tTe) / 1.2)))
        if u > tO: ang = t * 6
        occ.append(clock(img, 206, 182, 22, ang, acc))
        if u < tDo: pose = pose_for('look', u, t) if u < tTi else pose_for('recoil', min(u - tTi, 0.2), t)
        elif u < tO:
            k = cl((u - tDo) / 1.2)
            pose = mixp(IDLE, ARC, ease(k))
            for j, kk in enumerate((0.25, 0.5, 0.75)):   # rastros
                if k > kk: ghost(img, jaqueta, mixp(IDLE, ARC, kk), 96 - 4 * j, K['cyan'])
        else:
            k = u - tO
            pose = E.keyp([(0, ARC), (0.5, IDLE), (0.9, POSE_OK), (99, POSE_OK)], k)
            if k > 0.9: pose = breathe(POSE_OK, t)
        inf, bb = put(img, jaqueta, pose, 96); occ.append(bb)
        if tTi - 0.1 < u < tTi + 0.25: muzzle_flash(img, 270, 196, (u - tTi + 0.1) / 0.35)
        if tTi < u < tO:   # o projétil entra devagar e passa raspando por cima
            k = cl((u - tTi) / (tPa + 0.8 - tTi)); k = 1 - (1 - k) ** 0.6 if u < tTe else k
            bx = lerp(280, 20, ease(k) if u > tTe else k * 0.2)
            occ.append(bullet(img, bx, 196, t, d=-1))
            hx_, hy_ = J(inf, 'head')
            if abs(bx - hx_) < 18:   # anéis ondulando a franja
                for j in range(5): rect(img, hx_ - 4 + j * 2, hy_ - 10 + 2 * math.sin(t * 30 + j), 1, 3, K['lime'])
        if u > tTe: wmood = 'wow'
    elif cena == 'reflexo':
        tL = W('luz', 'reflexo') - t0; tTr = W('três', 'reflexo') - t0; tSo = W('só', 'reflexo') - t0; tN = W('não', 'reflexo') - t0
        on = u > tL
        occ.append(lamp(img, 216, 176, on if u < tSo - 0.4 else (u > tSo)))
        if tL < u < tL + 0.07: flash = 1
        if u < tSo - 0.4:
            ms = 233 * cl((u - tL) / (tTr + 0.2 - tL)) if on else 0
            pressed = u > tTr + 0.2
            pose = READY if not pressed else E.keyp([(0, READY), (0.15, PRESS), (99, PRESS)], u - tTr - 0.2)
            if not on: pose = breathe(READY, t)
        else:   # repete: a mão para no meio do caminho
            ms = 233 * cl((u - tSo) / 0.9)
            pressed = False
            pose = mixp(READY, PRESS, 0.45 * ease(cl((u - tSo) / 0.4)))
            if u > tSo + 0.5: occ.append(panel(img, 'AINDA FALTA', 60, 160, K['f0'])); wmood = 'squint'
        occ.append(button(img, 150, pressed))
        inf, bb = put(img, jaqueta, pose, 112, scale=0.8); occ.append(bb)
        if u > tL: occ.append(stopwatch(img, 166, 212, ms, acc))
    elif cena == 'bala':
        tU = W('Uma', 'bala') - t0; tTr = W('trezentos', 'bala') - t0; tFa = W('Faz', 'bala') - t0; tOi = W('oitenta', 'bala') - t0
        tA = W('A', 'bala') - t0; tCh = W('chega', 'bala') - t0; tSe = W('Seu', 'bala') - t0; tDz = W('dezoito', 'bala') - t0
        inf, bb = put(img, jaqueta, react(u, t, [tTr + 0.2, tOi + 0.2, tDz + 0.2]), 34, scale=0.7); occ.append(bb)
        if u < tFa:   # o projétil cruza a tela
            k = ((u - tU) % 1.8) / 0.5 if u > tU else 9
            if k < 1: occ.append(bullet(img, lerp(50, 290, k), 214, t)); muzzle_flash(img, 52, 214, k * 3)
            occ.append(ruler(img, 60, 240, 246, 0, 10, 1, acc))
            if u > tTr: occ.append(panel(img, '375 M/S', 110, 166, acc))
        elif u < tA:   # recua: em 233 MS ela anda 87 m
            k = cl((u - tFa) / (tOi - tFa + 0.6))
            occ.append(ruler(img, 60, 240, 246, 0, 87, 10, acc))
            bx = lerp(60, 238, ease(k))
            occ.append(bullet(img, bx, 222, t, s=0.7))
            occ.append(stopwatch(img, 96, 160, 233 * k, acc))
            if u > tOi:
                occ.append(panel(img, '87 M', 196, 226 - 2, acc))
                if u - tOi < 0.15: shake = 2
        else:   # alvo de papel a 5 m: 13 MS
            occ.append(ruler(img, 60, 240, 246, 0, 10, 1, acc))
            occ.append(target(img, 150, 214, u > tCh + 0.3))
            k = cl((u - tCh) / 0.3)
            if u > tCh and k < 1: occ.append(bullet(img, lerp(60, 160, k), 214, t)); muzzle_flash(img, 60, 214, k * 2)
            if tCh + 0.3 < u < tCh + 0.6: shake = 2
            if u > tCh: occ.append(stopwatch(img, 70, 160, 13 * min(1, k), acc))
            occ.append(panel(img, '5 M', 108, 250 - 2 - 22, acc)) if u < tSe else None
            if u > tDz: occ.append(panel(img, 'X18', 196, 168, K['f0'])); wmood = 'squint'
    elif cena == 'mosca':
        tA = W('A', 'mosca') - t0; tG = W('gente', 'mosca') - t0; tPo = W('por', 'mosca', 1) - t0; tPe = W('pegar', 'mosca') - t0
        tM = W('Mas', 'mosca') - t0
        if u < tM:
            if u > tA - 0.3:   # duas fitas: nós (65) e a mosca (300)
                occ.append(film(img, 60, 156, 120, 300, t, K['fly'], 'MOSCA 300'))
                if u > tG - 0.2: occ.append(film(img, 60, 198, 120, 65, t, acc, 'NÓS 65'))
            if u < tPe - 1.0: occ.append(fly(img, 206, 230, t, 1.4))
            else:   # o chinelo desce devagar e a mosca sai antes
                k = cl((u - tPe + 1.0) / 1.6)
                sy = lerp(176, 232, ease(k))
                occ.append(slipper(img, 206, sy))
                fk = cl((u - tPe + 0.8) / 1.2)
                occ.append(fly(img, lerp(206, 150, fk), lerp(230, 236 - 12 * math.sin(fk * 6), fk), t, 1.4, flying=fk > 0))
                if k >= 1 and u < tPe + 0.9: shake = 1
                slow = 0.6 if k < 1 else 0
            inf, bb = put(img, jaqueta, pose_for('look', u, t) if u < tPe else pose_for('shrug', u, t), 44, scale=0.7); occ.append(bb)
        else:   # 4X perto de 18X
            occ.append(bars(img, 104, 236, [(4, '4X', acc), (18, '18X', K['f0'])], acc))
            inf, bb = put(img, jaqueta, react(u, t, [tM + 0.6]), 52, scale=0.7); occ.append(bb)
            occ.append(fly(img, 118, 236 - 16 - 24, t, 1.0))
            wmood = 'squint'
    elif cena == 'longe':
        tD = W('Distância', 'longe') - t0; tCo = W('começa', 'longe') - t0; tAd = W('adivinhar', 'longe') - t0
        tNa = W('Na', 'longe') - t0; tNo = W('não', 'longe') - t0
        occ.append(ruler(img, 40, 236, 252, 0, 100, 10, acc))
        if u < tNa:
            k = cl((u - tD) / (tCo + 0.8 - tD)) if u > tD else 0
            bx = lerp(46, 200, k)
            if u > tD and k < 1: occ.append(bullet(img, bx, 214, t, s=0.5, rings=k > 0.1)); muzzle_flash(img, 44, 214, k * 6)
            occ.append(stopwatch(img, 110, 160, 233 * cl((u - tD) / 0.9) if u > tD else 0, acc))
            stepk = ease(cl((u - tCo) / 0.4)) if u > tCo else 0
            pose = pose_for('look', u, t) if u < tCo else (pose_for('walk', u, t) if stepk < 1 else breathe(IDLE, t))
            inf, bb = put(img, jaqueta, pose, 214 + 18 * stepk, scale=0.6, flip=True); occ.append(bb)
            if u > tAd:   # três setas possíveis piscando
                for j, dy in enumerate((-24, 0, 24)):
                    if int(t * 4 + j) % 3:
                        line(img, 150, 214, 196, 214 + dy, K['f0'], 2); line(img, 196, 214 + dy, 190, 210 + dy, K['f0'], 2); line(img, 196, 214 + dy, 190, 218 + dy, K['f0'], 2)
                occ.append((148, 186, 200, 242))
        else:   # quem escapa é quem não está na linha
            occ.append(pillar(img, 150))
            for x in range(40, 150, 8): rect(img, x, 214, 4, 1, K['f0'])
            inf, bb = put(img, jaqueta, breathe(POSE_OK, t) if u > tNo else pose_for('look', u, t), 206, scale=0.6, flip=True); occ.append(bb)
            if u > tNo:
                for j in range(8):
                    a = ((u - tNo) * 0.8 + j / 8) % 1.0
                    rect(img, 154 + j * 2, 170 + a * 80, 1, 1, K['st2'])
            occ.append(panel(img, 'FORA DA LINHA', 52, 168, acc)) if u > tNo + 0.3 else None
    elif cena == 'placar':
        ts = [W('ver', 'placar'), W('Desviar', 'placar'), W('Desviar', 'placar', 1)]
        inf, bb = put(img, jaqueta, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 34, scale=0.75); occ.append(bb)
        items = [('CÂMERA LENTA', 'meio'), ('DESVIAR LONGE', 'meio'), ('DESVIAR PERTO', 'x')]
        rect(img, 56, 160, 184, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 75, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 65, y + 6, K['lime'])
                    elif who == 'meio': icon_meio(img, 65, y + 6, K['f2'])
                    else: icon_x(img, 65, y + 6, K['f0'])
        occ.append((54, 158, 240, 228))
        if t > W('Veredito', 'placar'): occ.append(bullet(img, 220, 246, t, d=-1, s=1.0))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tDe = W('Desviou', 'loop') - t0; tTe = W('testa', 'loop') - t0; tA = W('A', 'loop') - t0
        occ.append(desk(img, 150))
        tTo = tDe - 0.5
        ppose = E.keyp([(0, breathe(IDLE, t)), (tTo - 0.3, TOSS0), (tTo, TOSS1), (tTo + 0.6, breathe(IDLE, t))], u)
        inf2, bb2 = put(img, colega, ppose, 226, scale=0.7, flip=True); occ.append(bb2)
        if tDe < u < tTe + 0.2: slow = ease(cl((u - tDe) / 0.4))
        if u < tDe: pose = pose_for('look', u, t)
        elif u < tTe:
            k = cl((u - tDe) / 1.0)
            pose = mixp(IDLE, ARC, ease(k))
            for j, kk in enumerate((0.3, 0.6)):
                if k > kk: ghost(img, jaqueta, mixp(IDLE, ARC, kk), 86 - 4 * j, K['cyan'])
        else:
            pose = E.keyp([(0, ARC), (0.15, mixp(ARC, OUCH_ := P(chest=(-0.3, 0, 0.2), head=(-0.4, 0, 0.3), armL=(1.4, 0.3, 1.8), armR=(0.3, 0.3, 0.4)), 0.5)),
                           (0.5, OUCH_), (1.4, OUCH_), (99, OUCH_)], u - tTe)
            if u - tTe > 1.4: pose = breathe(OUCH_, t)
        inf, bb = put(img, jaqueta, pose, 86); occ.append(bb)
        if tTo < u < tTe:   # bolinha devagar até a testa
            hx_, hy_ = J(inf, 'head')
            k = cl((u - tTo) / (tTe - tTo))
            bx = lerp(212, hx_ + 4, k); by = lerp(196, hy_ - 2, k) - 30 * math.sin(k * math.pi)
            paperball(img, bx, by); occ.append((int(bx - 5), int(by - 5), int(bx + 5), int(by + 5)))
        elif u >= tTe:
            hx_, hy_ = J(inf, 'head')
            k = cl((u - tTe) / 0.8)
            paperball(img, hx_ + 4 + 30 * k, hy_ - 2 - 20 * math.sin(k * math.pi) + 60 * k * k)
            if u - tTe < 0.15: shake = 1
            wmood = 'squint'
        if u > tA:   # o relógio volta a desacelerar
            ang = t * lerp(6, 0.5, ease(cl((u - tA) / 1.5)))
            occ.append(clock(img, 196, 180, 18, ang, acc)); slow = 0.5 * ease(cl((u - tA) / 1.0))
            wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    img = slowmo(img, slow)
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
