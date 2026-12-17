"""Correr mais rápido que o som — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: sem uniforme vermelho, sem raio no peito, sem capacete de asinhas. Rastro em linhas retas verde-limão.
python3 ep_supervelocidade.py --frames 1,9.5   |   python3 ep_supervelocidade.py A END tag"""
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

E.COLS = list(E.COLS)
for nome, cor in (('lime', '#c6f432'), ('lime2', '#7ea01e'), ('graf', '#3a3e48'), ('navy', '#1a2350'), ('track', '#b8483a'),
                  ('track2', '#8a3028'), ('sky', '#9ad0ec'), ('sky2', '#cde8f4'), ('pink', '#ee4266'), ('teal', '#3bceac'),
                  ('vio', '#540d6e'), ('vio2', '#c77dff'), ('grass', '#4a8a3a'), ('yel', '#ffd23f'), ('tunnel', '#5a6a80')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('grafite', ['#160c1c', '#2e1e36', '#3a3e48', '#525a6a'])
aliens._m('limao', ['#4a6010', '#7ea01e', '#c6f432', '#e8ff90'])
aliens._m('lente', ['#2e3a14', '#7ea01e', '#c6f432', '#fff8e7'])
aliens._m('tenis', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('navy', ['#10142e', '#1a2350', '#1e2e5e', '#3456a0'])
import rig
from rig import V, sd_box, sd_capsule

SHOE = {3, 4, 8, 9}
HAIR_FROM = 32

def corredor(P):
    """macacão grafite com faixas verde-limão nas laterais, óculos espelhados verdes, tênis brancos"""
    out, J_ = remo(P)
    out = [(('tenis' if i in SHOE else {'preto': 'grafite', 'preto2': 'grafite'}.get(m, m)), f) for i, (m, f) in enumerate(out)]
    Rch, ch = J_['Rch'], J_['chest']; Rh, hc = J_['Rhd'], J_['head']; Rp, pv = J_['Rpel'], J_['pelvis']
    extra = [('limao', lambda p, c=ch + Rch @ V(-12.4, -1, 0): sd_box(p, c, (0.9, 10.0, 3.2), 0.4, Rch)),
             ('limao', lambda p, c=ch + Rch @ V(12.4, -1, 0): sd_box(p, c, (0.9, 10.0, 3.2), 0.4, Rch)),
             ('lente', lambda p, c=hc + Rh @ V(0, 1.4, 6.0): sd_box(p, c, (6.2, 1.7, 1.6), 0.8, Rh))]
    for s in ('L', 'R'):
        sg = 1 if s == 'L' else -1
        extra.append(('limao', lambda p, a=J_['hp' + s] + V(sg * 4.4, 0, 0), b=J_['kn' + s] + V(sg * 3.8, 0, 0): sd_capsule(p, a, b, 1.1, 1.0)))
        extra.append(('limao', lambda p, a=J_['kn' + s] + V(sg * 3.6, 0, 0), b=J_['an' + s] + V(sg * 3.0, 3, 0): sd_capsule(p, a, b, 1.0, 0.9)))
    return out + extra, J_

def velocista(P):
    out, J_ = remo(P)
    return [('navy', f) for m, f in out], J_

ACCS = dict(hook='#c6f432', ch1='#ffd23f', ch2='#ee4266', ch3='#3bceac', ch4='#c77dff', score='#c6f432', joke='#c6f432')
CH = dict(gancho='hook', recorde='ch1', energia='ch2', pe='ch3', ar='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['recorde']: '1 RECORDE', S['energia']: '2 ENERGIA', S['pe']: '3 PÉ', S['ar']: '4 AR'}
tO = W('O', 'gancho')
LAB = [(0.0, tO - 0.1, 'MAIS RÁPIDO', 'QUE O SOM?', 'white'),
       (tO - 0.1, S['recorde'], 'COBAIA: REMO', None, 'acc'),
       (S['recorde'] + 1.2, W('O', 'recorde', 1), 'RECORDE:', '44,7 KM/H', 'acc'),
       (W('O', 'recorde', 1), W('quase', 'recorde'), 'SOM:', '1.235 KM/H', 'white'),
       (W('quase', 'recorde'), S['energia'], '28 VEZES', 'MAIS RÁPIDO', 'acc'),
       (S['energia'] + 1.2, W('Duas', 'energia'), 'ENERGIA CRESCE', 'AO QUADRADO', 'white'),
       (W('Duas', 'energia'), W('Vinte', 'energia'), '2X MAIS RÁPIDO', '= 4X ENERGIA', 'acc'),
       (W('Vinte', 'energia'), W('É', 'energia'), '28X MAIS RÁPIDO', '= 780X ENERGIA', 'acc'),
       (W('É', 'energia'), S['pe'], '780 VELOCISTAS', None, 'white'),
       (S['pe'] + 1.2, W('Um', 'pe'), 'E NO HUMANO?', 'O FREIO É O PÉ', 'white'),
       (W('Um', 'pe'), W('limite', 'pe'), 'PÉ NO CHÃO:', 'MENOS DE 0,1 S', 'acc'),
       (W('limite', 'pe'), W('No', 'pe'), 'LIMITE: TEMPO,', 'NÃO FORÇA', 'white'),
       (W('No', 'pe'), S['ar'], 'MÁXIMO:', 'CERCA DE 60 KM/H', 'acc'),
       (S['ar'] + 1.2, W('Na', 'ar'), '92 POR CENTO', 'VAI PRO AR', 'acc'),
       (W('Na', 'ar'), W('peso', 'ar') - 0.1, 'NO SOM: QUASE', '7 TONELADAS', 'acc'),
       (W('peso', 'ar') - 0.1, W('E', 'ar', 1), '= 6 CARROS', None, 'white'),
       (W('E', 'ar', 1), S['placar'], 'ONDA DE CHOQUE', None, 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'SÓ DE AVIÃO', 'acc'),
       (W('Mas', 'loop'), W('A', 'loop'), 'UMA HORA', 'ATRASADO', 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('quase', 'recorde'), 0.25), (W('setecentas', 'energia'), 0.1), (W('sessenta', 'pe'), 0.3),
                        (W('sete', 'ar'), 0.1), (W('choque', 'ar'), 0.03), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
RUN_A = P(pel=(0.15, 0, 0), chest=(0.35, 0.1, 0), head=(-0.25, 0, 0), legL=(1.1, 0.05, 0.4), legR=(-0.7, 0.05, 1.4), footL=-0.2, footR=0.5,
          armL=(-0.9, 0.15, 1.3), armR=(1.0, 0.15, 1.4))
RUN_B = dict(RUN_A, legL=RUN_A['legR'], legR=RUN_A['legL'], footL=RUN_A['footR'], footR=RUN_A['footL'], armL=RUN_A['armR'], armR=RUN_A['armL'],
             chest=(0.35, -0.1, 0))
CROUCH = P(pel=(0.5, 0, 0), chest=(0.7, 0, 0), head=(-0.6, 0, 0), legL=(1.2, 0.1, 1.6), legR=(0.3, 0.1, 1.8), footR=0.4,
           armL=(0.6, 0.2, 0.3), armR=(0.5, 0.2, 0.3), hips_y=-6)
LOOKBACK = P(chest=(0.0, -0.4, 0), head=(0.0, -0.9, 0.05), armL=(0.2, 0.4, 0.6), armR=(0.3, 0.5, 0.8), legL=(0.2, 0.1, 0.3), legR=(-0.1, 0.1, 0.3))
RYAW = math.pi / 2 * 0.86

def run(u, period=0.42):
    ph = (u % period) / period
    return E.keyp([(0, RUN_A), (0.5, RUN_B), (1.0, RUN_A)], ph)

# ---------------- desenho básico ----------------
def ell(img, cx, cy, a, b, col, ol=None):
    if ol is not None:
        m = ((xx - cx) / (a + 1)) ** 2 + ((yy - cy) / (b + 1)) ** 2 < 1; img[m] = ol
    m = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1; img[m] = col

def sparkles(img, cx, cy, t, r=20, n=8, col=None):
    col = K['lime'] if col is None else col
    for k in range(n):
        a = k * math.tau / n + t * 2.2; ph = (t * 1.7 + k * 0.37) % 1.0
        x = cx + math.cos(a) * r * (0.5 + 0.5 * ph); y = cy + math.sin(a) * r * (0.5 + 0.5 * ph)
        s = 2 if ph < 0.5 else 1
        rect(img, x - s, y, 2 * s + 1, 1, col); rect(img, x, y - s, 1, 2 * s + 1, col)

def trail(img, x, t, n=6, L=70, y0=GROUND - 70, col=None):
    """rastro: linhas retas verde-limão com pontilhado"""
    col = K['lime'] if col is None else col
    for j in range(n):
        y = y0 + j * 11
        ln = L * (0.6 + 0.4 * math.sin(t * 9 + j * 1.7))
        for q in range(int(ln)):
            if q % 3 != 2 and (q > ln * 0.4 or q % 2 == 0): rect(img, x - q - 6, y, 1, 2, col if q < ln * 0.7 else K['lime2'])

def dial(img, cx, cy, v, vmax, acc, label):
    disc(img, cx, cy, 30, K['ink']); disc(img, cx, cy, 28, K['st0'])
    for k in range(11):
        a = math.pi + k * math.pi / 10
        line(img, cx + math.cos(a) * 22, cy + math.sin(a) * 22, cx + math.cos(a) * 27, cy + math.sin(a) * 27, K['st2'] if k < 8 else K['f0'], 1)
    a = math.pi + math.pi * cl(v / vmax)
    line(img, cx, cy, cx + math.cos(a) * 24, cy + math.sin(a) * 24, acc, 2); disc(img, cx, cy, 3, K['st2'])
    rect(img, cx - 30, cy, 60, 30, K['ink'])
    draw_text(img, label, cx - tw(label, 2) // 2, cy + 6, acc, 2)
    return (cx - 31, cy - 31, cx + 31, cy + 30)

def car(img, x, y, col, s=1.0):
    w, h = int(30 * s), int(10 * s)
    rect(img, x - 1, y - h - 1, w + 2, h + 2, K['ink']); rect(img, x, y - h, w, h, col)
    rect(img, x + int(6 * s), y - h - int(7 * s), int(16 * s), int(8 * s), K['ink']); rect(img, x + int(7 * s), y - h - int(6 * s), int(14 * s), int(6 * s), K['sky2'])
    for wx in (x + int(6 * s), x + int(23 * s)): disc(img, wx, y, max(2, 4 * s), K['ink'])
    return (x - 2, y - h - int(8 * s), x + w + 2, y + int(4 * s))

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_avenue():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'sky'), (185, 'sky2')])
    rng = np.random.default_rng(3)
    x = 0
    while x < AW:
        w = int(rng.uniform(28, 50)); h = int(rng.uniform(40, 90))
        rect(img, x, GROUND - h, w - 2, h, K['st1'] if rng.uniform() < 0.5 else K['b3'])
        for wy in range(GROUND - h + 6, GROUND - 14, 10):
            for wx in range(x + 4, x + w - 8, 8): rect(img, wx, wy, 4, 5, K['b2'])
        x += w
    # semáforo
    rect(img, 230, 186, 3, 76, K['ink']); rect(img, 224, 168, 15, 34, K['ink'])
    floor(img, GROUND, 'st0', 'ink', 'ink')
    for x in range(0, AW, 24): rect(img, x, GROUND + 12, 12, 2, K['white'])
    return img
def build_track():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'sky'), (180, 'sky2')])
    rect(img, 0, 200, AW, 40, K['st1'])   # arquibancada
    for y in range(204, 238, 6):
        for x in range(0, AW, 5): img[y, x] = K['b2'] if (x // 5 + y) % 3 else K['f1']
    img[(yy >= 238) & (yy < GROUND)] = K['grass']
    floor(img, GROUND, 'track', 'track2', 'ink')
    for y in (GROUND + 8, GROUND + 18, GROUND + 30): img[yy == y] = K['white']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b0']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['b1']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_tunnel():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['tunnel']
    img[yy < 150] = K['b0']; img[(yy >= 150) & (yy < 154)] = K['st0']
    for k in range(6):
        r = 30 + k * 40
        m = (np.abs(np.hypot((xx - 135) / 1.0, (yy - 210) / 1.1) - r) < 1.5) & (yy >= 154)
        img[m] = K['st0']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (230, 'b0')])
    img[(xx % 22 == 0) & (yy < 230)] = K['b0']
    # cama
    rect(img, 20, 226, 90, 22, K['ink']); rect(img, 22, 228, 86, 14, K['white']); rect(img, 22, 240, 86, 6, K['b2'])
    rect(img, 18, 210, 6, 52, K['br1']); rect(img, 106, 226, 6, 36, K['br1'])
    rect(img, 26, 220, 20, 8, K['st2'])
    # criado-mudo
    rect(img, 196, 232, 40, 30, K['br1']); rect(img, 196, 232, 40, 3, K['br2'])
    floor(img, GROUND, 'br1', 'br0', 'ink')
    return img
BG = dict(avenue=build_avenue(), track=build_track(), lab=build_lab(), tunnel=build_tunnel(), room=build_room())
LUGAR = dict(gancho='avenue', recorde='track', energia='lab', pe='track', ar='tunnel', placar='lab', loop='room')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'avenue':
        on = int(t / 3) % 2
        disc(img, 231, 176, 4, K['f0'] if on else K['st0']); disc(img, 231, 192, 4, K['lime'] if not on else K['st0'])
        for k in range(3):
            x = (k * 90 + t * 20) % (AW + 60) - 30; rect(img, x, 154 + k * 8, 30, 4, K['white'])
    elif place == 'track':
        for k in range(20):
            if int(t * 3 + k) % 4 == 0: img[int(rng.uniform(204, 236)), int(rng.uniform(0, AW))] = K['f2']
    elif place == 'tunnel':
        for k in range(24):   # linhas de ar
            y = rng.uniform(160, 256); sp = rng.uniform(150, 260)
            x = AW - ((t * sp + rng.uniform(0, 400)) % (AW + 80))
            rect(img, x, y, 18, 1, K['white'] if k % 3 else K['st2'])
    else:
        for k in range(12):
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(160, GROUND) + t * 4) % (GROUND - 160) + 160
            img[int(y), int(x)] = K['b2']

# ---------------- objetos ----------------
def balloon(img, x, y, s, col):
    w = tw(s, 2) + 10
    rect(img, x - 1, y - 1, w + 2, 20, K['ink']); rect(img, x, y, w, 18, K['white'])
    line(img, x + 6, y + 18, x + 2, y + 24, K['ink'], 2)
    draw_text(img, s, x + 5, y + 3, col, 2)
    return (x - 2, y - 2, x + w + 2, y + 26)

def sound_arcs(img, x, cy, t, col):
    for k in range(4):
        r = 10 + k * 9
        for a in np.linspace(-0.8, 0.8, 18):
            rect(img, x + math.cos(a) * r, cy + math.sin(a) * r * 1.4, 1, 2, col)

def blocks(img, x0, y0, n, col, lbl, bw=5):
    for i in range(n):
        rect(img, x0 + i * (bw + 1), y0, bw, 10, col)
    draw_text(img, lbl, x0, y0 + 13, K['white'], 2)

def graph(img, k, t, acc, marks):
    x0, x1, y0, y1 = 80, 232, 158, 246
    rect(img, x0 - 2, y0 - 2, x1 - x0 + 6, y1 - y0 + 6, K['ink'])
    rect(img, x0, y1, x1 - x0, 2, K['st2']); rect(img, x0, y0, 2, y1 - y0, K['st2'])
    n = int(120 * cl(k))
    for i in range(n):
        u = i / 119; x = x0 + u * (x1 - x0 - 4); y = y1 - u * u * (y1 - y0 - 4)
        rect(img, x, y - 1, 2, 3, acc)
    for (u, lbl) in marks:
        x = x0 + u * (x1 - x0 - 4); y = y1 - u * u * (y1 - y0 - 4)
        disc(img, x, y, 3, K['white'], K['ink'])
        tx = min(x + 6, x1 - tw(lbl, 2) - 2) if u < 0.5 else x - tw(lbl, 2) - 8
        rect(img, tx - 2, y - 2 + (8 if u < 0.5 else 4), tw(lbl, 2) + 4, 18, K['ink'])
        draw_text(img, lbl, tx, y + (8 if u < 0.5 else 4) + 1, K['white'], 2)
    return (x0 - 3, y0 - 3, x1 + 4, y1 + 5)

def tiny_runner(img, x, y, t, col):
    ph = math.sin(t * 14 + x * 0.3)
    disc(img, x, y - 9, 2, col); rect(img, x - 1, y - 7, 3, 5, col)
    line(img, x, y - 2, x + 2 * ph, y + 2, col, 1); line(img, x, y - 2, x - 2 * ph, y + 2, col, 1)

def foot(img, cx, ground, lift, acc):
    """tênis em close: pisa e sai"""
    y = ground - lift
    rect(img, cx - 34, y - 20, 70, 20, K['ink']); rect(img, cx - 33, y - 19, 68, 14, K['white'])
    rect(img, cx - 33, y - 6, 68, 5, K['lime'])
    for k in range(4): line(img, cx - 14 + k * 8, y - 18, cx - 10 + k * 8, y - 10, K['st1'], 1)
    rect(img, cx - 34, y - 44, 26, 26, K['ink']); rect(img, cx - 33, y - 43, 24, 25, K['graf'])
    rect(img, cx - 33, y - 43, 3, 25, K['lime'])
    return (cx - 36, y - 46, cx + 38, ground + 2)

def stopwatch(img, cx, cy, t, col):
    disc(img, cx, cy, 15, K['ink']); disc(img, cx, cy, 13, K['white']); rect(img, cx - 3, cy - 20, 6, 5, K['ink'])
    a = t * 6
    line(img, cx, cy, cx + math.cos(a) * 10, cy + math.sin(a) * 10, col, 2)
    return (cx - 16, cy - 21, cx + 16, cy + 16)

def muscle(img, cx, cy, col):
    ell(img, cx, cy, 14, 9, col, K['ink']); ell(img, cx - 4, cy - 3, 5, 3, K['white'])
    rect(img, cx + 10, cy - 2, 10, 6, K['ink']); rect(img, cx + 11, cy - 1, 8, 4, col)
    return (cx - 16, cy - 11, cx + 22, cy + 11)

def scale_beam(img, cx, cy, tilt, t, acc):
    """balança: cronômetro de um lado, músculo do outro"""
    rect(img, cx - 2, cy, 4, 60, K['st1']); rect(img, cx - 14, cy + 58, 28, 4, K['st1'])
    dx = math.cos(tilt) * 60; dy = math.sin(tilt) * 60
    line(img, cx - dx, cy - dy, cx + dx, cy + dy, K['st2'], 3)
    lx, ly = cx - dx, cy - dy + 22; rx, ry = cx + dx, cy + dy + 22
    for (x, y) in ((lx, ly), (rx, ry)):
        line(img, x - 14, y, x + 14, y, K['st2'], 2)
    stopwatch(img, lx, ly - 18, t, acc); muscle(img, rx, ry - 12, K['sk1'])
    draw_text(img, 'TEMPO', lx - tw('TEMPO', 2) // 2, ly + 5, acc, 2); draw_text(img, 'FORÇA', rx - tw('FORÇA', 2) // 2, ry + 5, K['white'], 2)
    return (cx - 82, cy - 46, cx + 82, cy + 64)

def pie(img, cx, cy, r, frac, col):
    ang = np.arctan2(yy - cy, xx - cx); ang = (ang + math.pi / 2) % math.tau
    d = np.hypot(xx - cx, yy - cy)
    img[d < r + 1] = K['ink']; img[d < r] = K['st1']
    img[(d < r) & (ang < frac * math.tau)] = col
    return (cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2)

def alarm_clock(img, cx, cy, ang, t, ring=False):
    j = 1 if ring and int(t * 20) % 2 else 0
    cx += j
    disc(img, cx - 9, cy - 13, 5, K['ink']); disc(img, cx + 9, cy - 13, 5, K['ink'])
    disc(img, cx - 9, cy - 13, 4, K['lime']); disc(img, cx + 9, cy - 13, 4, K['lime'])
    disc(img, cx, cy, 14, K['ink']); disc(img, cx, cy, 12, K['white'])
    for k in range(12):
        a = k * math.tau / 12; rect(img, cx + math.cos(a) * 10, cy + math.sin(a) * 10, 1, 1, K['ink'])
    line(img, cx, cy, cx + math.cos(ang) * 9, cy + math.sin(ang) * 9, K['ink'], 1)
    line(img, cx, cy, cx + math.cos(ang / 12 - 1.2) * 6, cy + math.sin(ang / 12 - 1.2) * 6, K['f0'], 2)
    rect(img, cx - 9, cy + 12, 3, 4, K['ink']); rect(img, cx + 7, cy + 12, 3, 4, K['ink'])
    return (cx - 16, cy - 20, cx + 16, cy + 17)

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
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    w = lambda word, k=0: W(word, cena, k) - t0
    if cena == 'gancho':
        tA = w('Atravessar'); tC = w('chegar'); tG = w('grito')
        if u < tO:
            if u < tA:   # na largada
                p = E.keyp([(0, CROUCH), (0.6, dict(CROUCH, hips_y=-5)), (1.2, CROUCH)], u % 1.2)
                inf, bb = put(img, corredor, p, 60, yaw=RYAW); occ.append(bb)
                if int(t * 4) % 2: hx_, hy_ = J(inf, 'head'); rect(img, hx_ + 4, hy_ - 2, 2, 2, K['white'])
            elif u < tC:   # dispara: atravessa a tela várias vezes
                k = u - tA
                x = (40 + k * 420) % 320 - 30
                inf, bb = put(img, corredor, run(u, 0.25), x, yaw=RYAW); occ.append(bb)
                trail(img, bb[0] + 4, t, 6, 90, bb[1] + 10)
                if k < 0.1: flash = 1
            else:   # chega antes do próprio grito: o balão vem atrás
                k = u - tC
                pose = E.keyp([(0, run(u, 0.25)), (0.3, P(chest=(0.3, 0, 0), legL=(0.5, 0.1, 0.6), legR=(-0.2, 0.1, 0.8))),
                               (0.7, breathe(IDLE, t)), (1.2, LOOKBACK), (99, LOOKBACK)], k)
                inf, bb = put(img, corredor, pose, 186, yaw=RYAW); occ.append(bb)
                if k < 0.5: trail(img, bb[0] + 4, t, 6, int(60 * (1 - k * 2)) + 2, bb[1] + 10)
                bx = lerp(30, 150, cl((k - 0.6) / 1.4))
                if k > 0.6: occ.append(balloon(img, int(bx) - 30, 176, 'AAH!', K['ink']))
                if k > 2.0: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
            wmood = 'wow'
        else:   # rebobina: o Remo normal, cobaia
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t) if k < 1.3 else pose_for('strain', k, t), 80); occ.append(bb)
            if u > w('testar'): occ.append(panel(img, 'SOM?', 150, 190, acc))
    elif cena == 'recorde':
        tQ = w('quarenta'); tE = w('É'); tO2 = w('O', 1); tQu = w('quase')
        if u < tO2:   # velocista genérico corre; o velocímetro sobe
            inf, bb = put(img, velocista, run(u, 0.3), 70, yaw=RYAW); occ.append(bb)
            trail(img, bb[0] + 4, t, 5, 40, bb[1] + 14, K['b3'])
            v = 44.7 * ease(cl((u - 1.6) / (tQ - 1.4)))
            occ.append(dial(img, 176, 194, v, 60, acc, f'{v:.1f}'.replace('.', ',')))
            if u > tE:   # o carrinho da rua no mesmo ritmo
                occ.append(car(img, 150 + 4 * math.sin(t * 3), 254, K['f0']))
                for q in range(3): rect(img, 140 - q * 8, 246 + q * 2, 5, 1, K['white'])
        else:   # o som passa como um raio; 1 bloco contra 28
            k = u - tO2
            inf, bb = put(img, velocista, run(u, 0.3), 60, yaw=RYAW); occ.append(bb)
            sx = lerp(-40, 320, (k * 0.9) % 1.0)
            sound_arcs(img, sx, 200, t, K['white'])
            if u > tQu:
                rect(img, 92, 170, 146, 72, K['ink']); occ.append((90, 168, 240, 244))
                rect(img, 98, 176, 8, 10, K['b3']); draw_text(img, 'HUMANO 1X', 112, 176, K['white'], 2)
                n = int(28 * ease(cl((u - tQu) / 1.0)))
                for i in range(n): rect(img, 98 + (i % 14) * 9, 196 + (i // 14) * 12, 8, 10, acc)
                draw_text(img, 'SOM 28X', 98, 222, acc, 2)
            if u > tQu + 1.2: wmood = 'squint'
    elif cena == 'energia':
        tD = w('Duas'); tV = w('Vinte'); tE = w('É')
        if u < tE:
            inf, bb = put(img, remo, react(u, t, [1.6, tD + 0.3, tV + 0.3]), 40); occ.append(bb)
            marks = []
            if u > w('quatro'): marks.append((2 / 28 * 3.5, '2X = 4X'))
            if u > w('setecentas'): marks.append((1.0, '28X = 780X'))
            occ.append(graph(img, cl((u - w('cresce')) / 2.0), t, acc, marks))
            if w('setecentas') < u < w('setecentas') + 0.3: shake = 2
        else:   # 780 velocistas
            k = u - tE
            n = int(780 * ease(cl((k - 0.4) / 3.0)))
            cols = 26; rows = 30
            for i in range(min(n, 26 * 7)):
                x = 48 + (i % cols) * 7; y = 172 + (i // cols) * 13
                tiny_runner(img, x, y, t, acc if i % 9 else K['white'])
            occ.append((40, 158, 232, 262))
            occ.append(panel(img, f'{n}', 108, 244 - 0, acc) if False else None)
            rect(img, 104, 250, 66, 18, K['ink']); draw_text(img, f'{n}X', 110, 253, K['white'], 2); occ.append((102, 248, 172, 270))
            wmood = 'wow'
    elif cena == 'pe':
        tU = w('Um'); tL = w('limite'); tN = w('No'); tPra = w('Pra')
        if u < tU:   # câmera lenta: o Remo corre devagar, o pé destaca
            inf, bb = put(img, corredor, run(u, 1.6), 100, yaw=RYAW); occ.append(bb)
            for side in ('anL', 'anR'):
                fx, fy = J(inf, side)
                if fy > GROUND - 14:
                    for q in range(5): rect(img, fx - 8 + q * 4, GROUND + 2, 2, 1, acc)
                    disc(img, fx, fy - 2, 8, acc) if int(t * 4) % 2 else None
        elif u < tL:   # o pé toca e sai; 0,1 s
            ph = (u % 0.9) / 0.9
            lift = seg(ph * 0.9, [(0, 30), (0.2, 0), (0.45, 0), (0.7, 30), (0.9, 30)])
            occ.append(foot(img, 120, GROUND, lift, acc))
            occ.append(stopwatch(img, 200, 190, t, acc))
            occ.append(panel(img, '0,1 S', 180, 214, acc))
            if lift < 1: [rect(img, 84 + q * 10, GROUND + 3, 6, 1, K['white']) for q in range(7)]
        elif u < tN:   # tempo vence a força
            tilt = -0.32 * ease(cl((u - tL - 0.3) / 0.8))
            occ.append(scale_beam(img, 140, 196, tilt, t, acc))
        else:   # velocímetro trava em 60
            k = u - tN
            v = 60 * ease(cl((k - 0.3) / 1.4))
            if u > tPra: v = 60 + 1.5 * math.sin(t * 30)
            occ.append(dial(img, 176, 200, v, 80, acc, f'{int(v)}'))
            inf, bb = put(img, corredor, run(u, 0.3) if u < tPra else pose_for('strain', u, t), 66, yaw=RYAW if u < tPra else None); occ.append(bb)
            if u < tPra: trail(img, bb[0] + 4, t, 5, 50, bb[1] + 12)
            if u > tPra: E.stamp_x(img, 150, 172, 202, 198, K['f0']) if int(t * 3) % 2 else None
            wmood = 'squint' if u > tPra else 'ok'
    elif cena == 'ar':
        tQu = w('quase'); tNa = w('Na'); tS = w('sete'); tE = w('E', 1); tCh = w('choque')
        lean = P(chest=(0.5, 0, 0), head=(-0.3, 0, 0), armL=(0.6, 0.6, 0.9), armR=(0.5, 0.6, 1.0), legL=(0.5, 0.1, 0.6), legR=(-0.5, 0.1, 0.4))
        pose = run(u, 0.32) if u < tNa else E.keyp([(0, lean), (0.3, dict(lean, chest=(0.55, 0.05, 0))), (0.6, lean)], u % 0.6)
        inf, bb = put(img, corredor, pose, 84, yaw=RYAW); occ.append(bb)
        hx_, hy_ = J(inf, 'chest')
        if u < tNa:
            if u > tQu - 0.2: occ.append(pie(img, 192, 196, 26, 0.92 * ease(cl((u - tQu + 0.2) / 1.0)), acc))
        elif u < tE:
            # seta empurrando o peito
            ax = hx_ + 18
            line(img, ax + 40, hy_, ax, hy_, K['white'], 4)
            line(img, ax, hy_, ax + 8, hy_ - 7, K['white'], 4); line(img, ax, hy_, ax + 8, hy_ + 7, K['white'], 4)
            if u > tS:
                for i in range(6):   # seis carros empilhados caem
                    ti = tS + i * 0.18
                    if u < ti: continue
                    fall = cl((u - ti) / 0.3)
                    y = lerp(150, 258 - i * 15, eout(fall))
                    occ.append(car(img, 168 + (i % 2) * 6, int(y), [K['f0'], K['b3'], K['yel'], K['st2'], K['pink'], K['teal']][i], 1.4))
                if u < tS + 1.4: shake = 1
            occ.append((ax - 2, hy_ - 9, ax + 42, hy_ + 9))
        else:   # onda de choque
            k = u - tCh
            cx_ = bb[2] + 2
            for q in range(30):   # cone branco na frente do corpo
                yv = 160 + q * 3.4; xv = cx_ + abs(yv - hy_) * 0.5
                rect(img, xv, yv, 2, 2, K['white'])
            if k > 0:
                if k < 0.07: flash = 1
                for r in range(3):
                    rr = ((k * 1.2 + r / 3) % 1) * 90
                    for a in np.linspace(-1.2, 1.2, 30):
                        x = cx_ + math.cos(a) * rr; y = hy_ + math.sin(a) * rr
                        if 152 < y < 262: rect(img, x, y, 2, 2, acc)
                if k < 0.4: shake = 2
            occ.append((cx_, 156, 246, 262))
            wmood = 'wow'
    elif cena == 'placar':
        ts = [W('correr', 'placar'), W('Sessenta', 'placar'), W('Velocidade', 'placar')]
        tV = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tV else 'look', u, t), 40); occ.append(bb)
        items = [('CORRER 44', 'ok'), ('CORRER 60', 'meio'), ('PASSAR O SOM', 'x')]
        rect(img, 64, 160, 172, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 70, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 224, y + 7, K['lime'])
                    elif who == 'meio': icon_meio(img, 224, y + 7, K['f2'])
                    else: icon_x(img, 224, y + 7, K['f0'])
        occ.append((62, 158, 238, 228))
        if t > tV:   # o avião passa no fundo
            x = lerp(260, 80, cl((t - tV - 1.0) / 3.0))
            rect(img, x, 242, 40, 7, K['st2']); rect(img, x + 14, 236, 10, 18, K['st1']); rect(img, x + 34, 236, 6, 8, K['st1'])
            occ.append((int(x) - 1, 234, int(x) + 42, 256))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tC = w('Correu'); tD = w('despertador'); tM = w('Mas'); tA = w('A')
        ang = -math.pi / 2 + (2.6 if u > tM else 0)
        if u > tA: ang -= (u - tA) * 8
        occ.append(alarm_clock(img, 216, 214, ang, t, ring=u < tC))
        if u < tC:   # acorda no susto
            inf, bb = put(img, remo, pose_for('recoil', u % 2.0, t) if u > 0.6 else breathe(IDLE, t), 64); occ.append(bb)
        elif u < tD + 0.4:   # dispara até o despertador
            x = lerp(64, 176, eout(cl((u - tC) / 0.6)))
            inf, bb = put(img, remo, run(u, 0.25), x, yaw=RYAW); occ.append(bb)
            trail(img, bb[0] + 4, t, 6, 70, bb[1] + 10)
        else:   # congela de susto, suor pingando
            k = u - tD - 0.4
            pose = pose_for('recoil', k, t) if u < tM + 1.2 and u > tM else breathe(dict(IDLE, head=(0.1, 0.5, 0)), t)
            inf, bb = put(img, remo, pose, 176); occ.append(bb)
            if u > tM:
                hx_, hy_ = J(inf, 'head')
                for q in range(3):
                    a = (t * 1.3 + q * 0.33) % 1.0; rect(img, hx_ - 6 + q * 5, hy_ - 2 + a * 22, 1, 2, K['b4'])
                if u < tA: occ.append(panel(img, '+1 HORA', 100, 166, acc))
        wmood = 'squint' if u > tM else 'ok'
        if t > DURATION - 0.6: flash = 1
    occ = [o for o in occ if o]
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
