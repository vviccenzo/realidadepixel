"""Teia que para um trem? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: macacão escuro com faixas cor de ferrugem, óculos de laboratório e um carretel no antebraço.
Nada de máscara, rede no corpo, símbolo no peito ou vermelho e azul.
python3 ep_teia.py --frames 1,9.5   |   python3 ep_teia.py A END tag"""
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
for nome, cor in (('silk', '#ede6d6'), ('rust', '#b8572e'), ('g0', '#24442e'), ('g1', '#4e8a4a'), ('trainb', '#5a6e8a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('ferrugem', ['#46282e', '#8a4e44', '#b8572e', '#e07a44'])
aliens._m('carretel', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('bronze', ['#46282e', '#6a4232', '#946244', '#e07a44'])
aliens._m('lente', ['#10142e', '#3456a0', '#6e98d8', '#a8dcff'])
import rig
from rig import V, sd_box, sd_ell, sd_capsule

def teia(P):
    """o Remo da teia: faixas de ferrugem nos braços, óculos na testa e carretel no antebraço direito"""
    out, J_ = remo(P)
    hc, Rh = J_['head'], J_['Rhd']
    ex = []
    for s in 'LR':
        sh, el, wr = J_['sh' + s], J_['el' + s], J_['wr' + s]
        for a, b in ((0.25, 0.42), (0.6, 0.77)):   # duas fitas amarradas no braço
            ex.append(('ferrugem', lambda p, a_=sh + (el - sh) * a, b_=sh + (el - sh) * b: sd_capsule(p, a_, b_ + V(0, 1.2, 0), 4.6, 4.4)))
    el, wr = J_['elR'], J_['wrR']
    ex.append(('carretel', lambda p, a_=el + (wr - el) * 0.18, b_=el + (wr - el) * 0.78: sd_capsule(p, a_, b_, 4.4, 4.4)))
    ex.append(('carretel', lambda p, a_=el + (wr - el) * 0.3, b_=el + (wr - el) * 0.36: sd_capsule(p, a_, b_, 5.2, 5.2)))
    ex.append(('bronze', lambda p, a_=el + (wr - el) * 0.78, b_=el + (wr - el) * 0.98: sd_capsule(p, a_, b_, 3.0, 1.8)))
    ex.append(('bronze', lambda p, c=hc + Rh @ V(0, 4.4, -0.4): np.maximum(sd_ell(p, c, V(7.4, 1.4, 7.8), Rh), -sd_ell(p, c, V(6.6, 2.0, 7.0), Rh))))
    for sg in (1, -1):   # óculos de proteção redondos na testa
        ex.append(('bronze', lambda p, c=hc + Rh @ V(sg * 2.9, 4.8, 6.6): sd_ell(p, c, V(2.6, 2.4, 1.3), Rh)))
        ex.append(('lente', lambda p, c=hc + Rh @ V(sg * 2.9, 4.8, 7.4): sd_ell(p, c, V(1.9, 1.7, 0.9), Rh)))
    return out + ex, J_

ACCS = dict(hook='#f2a83b', ch1='#5fd068', ch2='#e85a9b', ch3='#4cc9e8', ch4='#a77be8', score='#f2a83b', joke='#f2a83b')
CH = dict(gancho='hook', forca='ch1', seda='ch2', campea='ch3', pulso='ch4', placar='score', loop='joke')
LUGAR = dict(gancho='city', forca='track', seda='lab', campea='river', pulso='bio', placar='city', loop='room')
S = ST
SEALS = {S['forca']: '1 FORÇA', S['seda']: '2 SEDA', S['campea']: '3 CAMPEÃ', S['pulso']: '4 PULSO'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'TEIA PARA', 'UM TREM?', 'white'),
       (W('O', 'gancho') - 0.1, S['forca'], 'COBAIA: REMO', None, 'acc'),
       (S['forca'] + 1.2, W('É', 'forca'), '300 MIL', 'NEWTONS', 'acc'),
       (W('É', 'forca'), S['seda'], '30 TONELADAS', '= ~20 CARROS', 'white'),
       (W('A', 'seda'), W('E', 'seda', 1), 'SEDA DE JARDIM', '1,5 A 12 GPA', 'acc'),
       (W('E', 'seda', 1), S['campea'], 'O TREM PEDE', '3,12 GPA', 'white'),
       (W('ela', 'campea'), W('E', 'campea', 1), '10 VEZES', 'O KEVLAR', 'acc'),
       (W('E', 'campea', 1), S['pulso'], 'TEIA SOBRE', 'UM RIO', 'white'),
       (S['pulso'] + 1.2, W('Em', 'pulso'), 'GENTE NÃO TEM', 'GLÂNDULA', 'acc'),
       (W('Em', 'pulso'), S['placar'], '2023: LAGARTA', 'FIA 6X O KEVLAR', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'EM PARTE', 'FALTA A GLÂNDULA', 'acc'),
       (S['loop'], W('A', 'loop'), 'COLOU O CABELO', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['forca'], 0.3), (W('Nessa', 'seda'), 0.6), (W('ela', 'campea'), 0.7), (W('Gente', 'pulso'), 0.45),
                        (W('Veredito', 'placar'), 0.5)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
SHOOT = P(armR=(1.65, 0.12, 0.12), armL=(0.3, 0.35, 0.7), chest=(-0.05, -0.2, 0), head=(-0.1, -0.05, 0), legL=(0.3, 0.1, 0.2), legR=(-0.25, 0.1, 0.3))
SHOOT_UP = P(armR=(2.9, 0.1, 0.12), armL=(0.3, 0.4, 0.7), head=(-0.4, 0, 0), chest=(-0.1, 0, 0))
PULLB = P(armR=(1.2, 0.15, 0.4), armL=(1.0, 0.2, 0.9), chest=(-0.25, -0.1, 0), head=(-0.1, 0, 0), legL=(0.5, 0.1, 0.4), legR=(-0.4, 0.1, 0.2))
WRIST = P(armR=(1.3, 0.05, 1.7), armL=(0.25, 0.3, 0.5), head=(0.35, -0.15, 0), chest=(0.1, -0.1, 0))

def shoot_pose(u, t, ts):
    """antecipa, estica o braço e segura vivo"""
    p = E.keyp([(0, breathe(IDLE, t)), (ts - 0.25, mixp(breathe(IDLE, t), PULLB, 0.4)), (ts, SHOOT), (99, SHOOT)], u)
    if u > ts + 0.2: p = dict(p, armR=(p['armR'][0] + 0.04 * math.sin(t * 5), p['armR'][1], p['armR'][2]))
    return p

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def skyline(img, seed, col, wcol, base, hmin, hmax, wins=True):
    rng = np.random.default_rng(seed); x = -4
    while x < AW:
        w = int(rng.integers(20, 44)); h = int(rng.integers(hmin, hmax)); top = base - h
        img[max(0, top):base, max(0, x):x + w] = K[col]
        if wins:
            for wy in range(top + 5, base - 6, 9):
                for wx in range(x + 4, x + w - 4, 7):
                    if rng.random() < 0.35 and wx >= 0 and wy >= 0: img[wy:wy + 3, wx:wx + 2] = K[wcol]
        x += w + int(rng.integers(1, 6))
WINDOWS = [(int(x), int(y)) for x, y in zip(np.random.default_rng(3).uniform(0, AW, 26), np.random.default_rng(4).uniform(160, 240, 26))]
def build_city(dim=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (180, 'b1')])
    disc(img, 60, 40, 11, K['f2']); disc(img, 66, 36, 10, K['ink'])
    rng = np.random.default_rng(2)
    for k in range(40): img[int(rng.uniform(0, 170)), int(rng.uniform(0, AW))] = K['white']
    skyline(img, 5, 'deep', 'f1', 236, 40, 110)
    rect(img, 0, 214, AW, 4, K['st0']); rect(img, 0, 218, AW, 2, K['ink'])   # trilho elevado ao fundo
    for x in range(10, AW, 40): rect(img, x, 220, 4, 30, K['st0'])
    skyline(img, 9, 'ink', 'f2', 250, 10, 40)
    rect(img, 204, 168, 70, 120, K['deep']); rect(img, 204, 168, 70, 3, K['haze'])   # prédio vizinho
    for wy in range(178, 250, 11):
        for wx in range(212, 270, 12): rect(img, wx, wy, 4, 5, K['b0'])
    floor(img, GROUND, 'st0', 'deep', 'ink'); rect(img, 0, GROUND, 150, 3, K['st1'])   # parapeito
    if dim: img[:] = (img.astype(np.float32) * 0.55).astype(np.uint8)
    return img
def build_track():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (110, 'b0'), (190, 'deep')])
    rng = np.random.default_rng(7)
    for k in range(30): img[int(rng.uniform(0, 170)), int(rng.uniform(0, AW))] = K['white']
    skyline(img, 11, 'b0', 'f1', 250, 30, 90)
    floor(img, GROUND, 'st0', 'deep', 'ink')
    rect(img, 0, GROUND - 3, AW, 3, K['st1']); rect(img, 0, GROUND + 3, AW, 5, K['ink'])   # trilho e viga
    for x in range(-6, AW, 54): rect(img, x, GROUND + 8, 10, 60, K['st0']); rect(img, x, GROUND + 8, 2, 60, K['st1'])
    rect(img, 14, 168, 6, GROUND - 168, K['st0']); rect(img, 14, 168, 2, GROUND - 168, K['st1'])   # poste da teia
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['purp']
    img[(yy % 26 == 0) & (yy < GROUND)] = K['deep']
    rect(img, 20, 52, 230, 4, K['br1'])
    for i, x in enumerate(range(30, 240, 26)):
        h = 10 + (i * 7) % 14; rect(img, x, 52 - h, 10, h, K['b3']); rect(img, x + 2, 52 - h + 4, 6, h - 5, K['haze'])
    rect(img, 0, 236, AW, 6, K['br1']); rect(img, 0, 242, AW, 20, K['br0'])   # bancada ao fundo
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_river():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (80, 'purp'), (150, 'br2'), (200, 'f1')])
    rng = np.random.default_rng(8)
    for side in (0, 1):   # mata nas duas margens
        for k in range(26):
            x = rng.uniform(-10, 60) if side == 0 else rng.uniform(210, 280); y = rng.uniform(150, 240)
            disc(img, x, y, rng.uniform(8, 16), K['g0'] if k % 3 else K['g1'])
    rect(img, 18, 150, 7, 120, K['br0']); rect(img, 246, 150, 7, 120, K['br0'])   # troncos que seguram a teia
    img[(yy >= 226) & (xx > 40) & (xx < 230)] = K['b2']
    img[(yy >= 232) & (xx > 30) & (xx < 240)] = K['b1']
    img[(yy >= 226) & ((xx <= 40) | (xx >= 230))] = K['g0']
    floor(img, GROUND, 'g0', 'b0', 'ink')
    img[(yy >= GROUND) & (yy < GROUND + 22) & (xx > 50) & (xx < 220)] = K['b1']
    return img
def build_bio():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['deep']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['purp']
    for sy in (166, 204):   # prateleiras de casulos
        rect(img, 150, sy, 110, 3, K['br1'])
        for k in range(8):
            x = 156 + k * 13; disc(img, x, sy - 4, 4, K['f2'], K['ink']); rect(img, x - 2, sy - 5, 4, 1, K['sk2'])
    rect(img, 0, 236, AW, 6, K['st1']); rect(img, 0, 242, AW, 20, K['st0'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
CEIL = 158
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (CEIL - 8, 'st0'), (CEIL, 'purp')])
    rect(img, 0, CEIL, AW, 2, K['ink'])
    rect(img, 170, 172, 44, 40, K['ink']); rect(img, 172, 174, 40, 36, K['b0'])   # janela
    rect(img, 191, 174, 2, 36, K['ink']); rect(img, 172, 191, 40, 2, K['ink'])
    disc(img, 200, 182, 4, K['f2'])
    rect(img, 150, 236, 110, 26, K['b1']); rect(img, 150, 232, 110, 6, K['white']); rect(img, 236, 220, 24, 14, K['st1'])   # cama
    rect(img, 20, 190, 30, 72, K['br0']); rect(img, 22, 192, 26, 34, K['br1']); rect(img, 22, 228, 26, 32, K['br1'])   # armário
    floor(img, GROUND, 'br1', 'br0', 'ink')
    return img
BG = dict(city=build_city(), cityd=build_city(True), track=build_track(), lab=build_lab(), river=build_river(), bio=build_bio(), room=build_room())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('city', 'track'):
        for i, (x, y) in enumerate(WINDOWS):   # janelas acendendo e apagando
            if int(t * 1.5 + i * 0.7) % 4 == 0 and place == 'city' and y < 236: rect(img, x, y, 2, 3, K['f1'])
        for k in range(3):   # nuvem passando
            x = (rng.uniform(0, AW) + t * 6) % (AW + 60) - 30; rect(img, x, 60 + k * 30, 40, 3, K['b0'])
    elif place == 'river':
        for k in range(24):   # brilho na água
            x = (rng.uniform(40, 230) + t * 12) % 190 + 40; y = rng.uniform(228, 258)
            if int(t * 3 + k) % 3: rect(img, x, y, 3, 1, K['b3'])
        for k in range(6):   # vaga-lumes
            x = rng.uniform(20, 250) + 6 * math.sin(t + k); y = rng.uniform(160, 220) + 4 * math.sin(t * 1.3 + k)
            if int(t * 4 + k) % 3: rect(img, x, y, 1, 1, K['f2'])
    elif place == 'lab':
        if int(t * 2) % 2: rect(img, 30, 51, 10, 1, K['b4'])
    elif place == 'bio':
        for k in range(8):
            if int(t * 1.7 + k) % 5 == 0: rect(img, 154 + k * 13, 196, 4, 1, K['white'])
    elif place == 'room':
        if int(t * 0.8) % 2: rect(img, 200, 181, 1, 1, K['white'])

# ---------------- objetos ----------------
def web(img, a, b, t, sag=6.0, wob=0.0, col=None, w=1):
    """fio branco-perolado com um brilho que corre por ele"""
    (x0, y0), (x1, y1) = a, b
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 2))
    col = K['silk'] if col is None else col
    pts = []
    for i in range(n + 1):
        k = i / n
        x = lerp(x0, x1, k); y = lerp(y0, y1, k) + sag * 4 * k * (1 - k) + wob * math.sin(t * 40) * math.sin(math.pi * k)
        pts.append((x, y))
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]): line(img, xa, ya, xb, yb, col, w)
    sh = int(((t * 1.4) % 1.0) * n)
    for j in (sh, (sh + n // 2) % n):
        x, y = pts[j]; rect(img, x, y - 1, 1, 1, K['white'])
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (int(min(xs)) - 1, int(min(ys)) - 2, int(max(xs)) + 2, int(max(ys)) + 2)

def train(img, x, y, t, light=True, n=4):
    """metrô genérico: vagões cinza-azulados com faixa amarela, sem logotipo; x = frente"""
    L = 58; x = int(x)
    for i in range(n):
        x0 = x + i * (L + 3)
        if x0 > AW: break
        rect(img, x0 - 1, y - 1, L + 2, 30, K['ink']); rect(img, x0, y, L, 28, K['trainb'])
        rect(img, x0, y + 18, L, 3, K['f2']); rect(img, x0, y, L, 2, K['st1'])
        for wx in range(x0 + 6, x0 + L - 8, 13): rect(img, wx, y + 5, 9, 8, K['b0']); rect(img, wx, y + 5, 9, 1, K['b3'])
        rect(img, x0 + 8, y + 28, 6, 3, K['ink']); rect(img, x0 + L - 14, y + 28, 6, 3, K['ink'])
    rect(img, x - 4, y + 4, 5, 22, K['trainb']); rect(img, x - 4, y + 5, 3, 9, K['b0'])   # cabine arredondada
    if light:
        rect(img, x - 4, y + 20, 3, 3, K['white'])
        for k in range(28):   # facho do farol (cone)
            hh = 1 + k * 0.45
            for j in range(int(-hh), int(hh) + 1):
                if (k + j) % 2 == 0: rect(img, x - 6 - k, y + 21 + j, 1, 1, K['f2'] if abs(j) > hh * 0.5 else K['white'])
    return (int(x - 6), y - 2, min(AW, x + n * (L + 3)), y + 32)

def gauge(img, cx, cy, v, acc):
    """dinamômetro: de 0 a 400 mil N, zona vermelha no fim"""
    disc(img, cx, cy, 31, K['ink']); disc(img, cx, cy, 29, K['st1']); disc(img, cx, cy, 26, K['st0'])
    for k in range(9):
        a = math.pi + k * math.pi / 8
        line(img, cx + math.cos(a) * 19, cy + math.sin(a) * 19, cx + math.cos(a) * 25, cy + math.sin(a) * 25, K['f0'] if k >= 6 else K['st2'], 2 if k >= 6 else 1)
    a = math.pi + math.pi * cl(v / 400)
    line(img, cx, cy, cx + math.cos(a) * 23, cy + math.sin(a) * 23, acc, 2); disc(img, cx, cy, 3, K['st2'])
    rect(img, cx - 31, cy + 2, 62, 28, K['ink'])
    s = f'{int(round(v))} MIL N'; draw_text(img, s, cx - tw(s, 2) // 2, cy + 8, acc, 2)
    rect(img, cx - 3, cy + 30, 6, 6, K['st1'])   # gancho
    return (cx - 32, cy - 32, cx + 32, cy + 36)

def car(img, x, y, col):
    rect(img, x - 1, y + 2, 17, 8, K['ink']); rect(img, x, y + 3, 15, 5, col); rect(img, x + 3, y, 9, 5, K['ink']); rect(img, x + 4, y + 1, 7, 3, col)
    rect(img, x + 5, y + 1, 2, 2, K['b4']); rect(img, x + 8, y + 1, 2, 2, K['b4']); rect(img, x + 2, y + 8, 3, 3, K['ink']); rect(img, x + 10, y + 8, 3, 3, K['ink'])

def cars_on_thread(img, cx, t, n, u, acc):
    """N carros pendurados num fio só"""
    wob = 1.5 * math.sin(t * 9) * cl(n / 20)
    top = 150; hook = 166
    line(img, cx, top, cx + wob, hook, K['silk'], 1); rect(img, cx + wob - 3, hook, 7, 2, K['st2'])
    cols = [K['f0'], K['b3'], K['f2'], K['st2'], K['g1']]
    for i in range(int(n)):
        r, c = divmod(i, 5)
        x = cx + wob - 40 + c * 17; y = hook + 4 + r * 13
        line(img, cx + wob, hook + 1, x + 5, y, K['st0'], 1)
    for i in range(int(n)):
        r, c = divmod(i, 5)
        x = cx + wob - 40 + c * 17; y = hook + 4 + r * 13
        drop = 0
        ti = i * 0.075
        if u is not None: drop = (1 - ease(cl((u - ti) / 0.2))) * 30
        car(img, x, y - drop, cols[i % 5])
    return (int(cx - 44), top, int(cx + 48), hook + 58)

def microscope(img, x, y, t, acc):
    rect(img, x - 18, y + 52, 36, 6, K['st1']); rect(img, x - 18, y + 58, 36, 2, K['ink'])
    rect(img, x + 6, y + 10, 6, 44, K['st0']); rect(img, x - 14, y + 36, 26, 4, K['st1'])
    line(img, x + 9, y + 12, x - 4, y + 2, K['st2'], 5); rect(img, x - 8, y - 2, 6, 6, K['st1'])
    rect(img, x - 6, y + 20, 6, 14, K['st2'])
    # lente de aumento: fio grosso de seda com fibras
    cx, cy = x + 62, y + 22
    disc(img, cx, cy, 25, K['ink']); disc(img, cx, cy, 23, K['b0'])
    for k in range(-2, 3):
        yy_ = cy + k * 3 + math.sin(t * 2 + k) * 1
        line(img, cx - 20, yy_, cx + 20, yy_ + 2, K['silk'] if k % 2 else K['st2'], 1)
    sc = (t * 0.8) % 1.0; rect(img, cx - 20, cy - 20 + sc * 40, 40, 1, acc)
    line(img, x + 2, y + 34, cx - 24, cy, K['st2'], 1)
    return (x - 20, y - 4, cx + 26, y + 60)

GX0, GX1 = 40, 200
def gx(v): return GX0 + (GX1 - GX0) * v / 12
def ruler(img, y, t, band, marker, acc):
    """régua de 0 a 12 GPa; faixa da seda de jardim e o marcador 3,12"""
    rect(img, GX0 - 2, y - 2, GX1 - GX0 + 4, 14, K['ink']); rect(img, GX0, y, GX1 - GX0, 10, K['st0'])
    if band > 0:
        xa, xb = gx(1.5), gx(lerp(1.5, 12, band)); rect(img, xa, y + 1, xb - xa, 8, acc)
        for k in range(int(xa), int(xb), 6): rect(img, k + int(t * 8) % 6, y + 4, 2, 1, K['white'])
    for v in range(0, 13):
        rect(img, gx(v), y + 10, 1, 4 if v % 3 else 7, K['white'])
    for v in (0, 3, 6, 9, 12):
        s = str(v); draw_text(img, s, gx(v) - tw(s, 2) // 2, y + 19, K['white'], 2)
    occ = (GX0 - 4, y - 2, GX1 + 8, y + 34)
    if marker is not None:   # cai do alto e encaixa
        mx = gx(3.12); my = y - 6 - 26 * (1 - eout(cl(marker / 0.5))) + (2 * math.sin(marker * 20) * cl(1 - (marker - 0.5) * 3) if marker > 0.5 else 0)
        rect(img, mx - 1, my - 6, 3, 14, K['ink']); rect(img, mx, my - 5, 1, 12, K['white'])
        s = '3,12'; draw_text(img, s, mx + 4, my - 6, K['white'], 2)
        occ = (occ[0], int(min(occ[1], my - 8)), occ[2], occ[3])
    return occ

def stamp(img, s, x, y, col, k):
    """carimbo que cai: começa grande e assenta"""
    if k <= 0: return None
    sc = 2
    w = tw(s, sc) + 12; h = 7 * sc + 8; off = int(6 * (1 - eout(cl(k / 0.25))))
    rect(img, x - 2 - off, y - 2 - off, w + 4 + 2 * off, h + 4 + 2 * off, col); rect(img, x - off + 1, y - off + 1, w - 2 + 2 * off, h - 2 + 2 * off, K['ink'])
    draw_text(img, s, x + 6, y + 4, col, sc)
    return (x - 2 - off, y - 2 - off, x + w + 2 + off, y + h + 2 + off)

def spider(img, x, y, t, s=1.0, walk=0.0):
    """aranha original: corpo marrom-acinzentado, pernas longas listradas de bege, abdômen com manchas claras"""
    for side in (-1, 1):
        for k in range(4):
            ph = math.sin(t * 8 * walk + k * 1.7 + (side > 0) * 1.2) * 2 * walk
            a = math.radians(-60 + k * 38 + ph * 6)
            kx = x + side * math.cos(a) * 9 * s; ky = y - 5 * s + math.sin(a) * 6 * s - 4 * s
            fx = x + side * math.cos(a) * 17 * s; fy = y + math.sin(a) * 10 * s + 6 * s
            line(img, x, y, kx, ky, K['ink'], 2); line(img, kx, ky, fx, fy, K['ink'], 2)
            line(img, x, y, kx, ky, K['sk1'], 1); line(img, kx, ky, fx, fy, K['br2'] if (k % 2) else K['sk1'], 1)
    disc(img, x, y, 4 * s, K['br1'], K['ink'])
    disc(img, x, y + 8 * s, 6 * s, K['st0'], K['ink'])
    for dx, dy in ((-2, 6), (2, 9), (0, 11), (-2, 10)): rect(img, x + dx * s, y + dy * s, 1, 1, K['sk2'])
    rect(img, x - 1, y - 2 * s, 1, 1, K['white']); rect(img, x + 1, y - 2 * s, 1, 1, K['white'])
    return (int(x - 19 * s), int(y - 12 * s), int(x + 19 * s), int(y + 16 * s))

def orb(img, cx, cy, r, t, k=1.0):
    for i in range(12):
        a = i * math.tau / 12; line(img, cx, cy, cx + math.cos(a) * r * k, cy + math.sin(a) * r * k, K['silk'], 1)
    for rr in range(5, int(r * k), 5):
        for i in range(12):
            a, b = i * math.tau / 12, (i + 1) * math.tau / 12
            line(img, cx + math.cos(a) * rr, cy + math.sin(a) * rr, cx + math.cos(b) * rr, cy + math.sin(b) * rr, K['st2'] if rr % 10 else K['silk'], 1)

def vbar(img, x, base, h, w, col, lbl, val=None):
    rect(img, x - 1, base - h - 1, w + 2, h + 1, K['ink']); rect(img, x, base - h, w, h, col)
    draw_text(img, lbl, x + w // 2 - tw(lbl, 2) // 2, base + 3, K['white'], 2)
    if val and h > 18: draw_text(img, val, x + w // 2 - tw(val, 2) // 2, base - h + 4, K['ink'], 2)
    return (min(x, x + w // 2 - tw(lbl, 2) // 2) - 1, base - h - 1, max(x + w, x + w // 2 + tw(lbl, 2) // 2) + 1, base + 18)

def vest(img, x, y):
    rect(img, x - 1, y - 1, 20, 24, K['ink']); rect(img, x, y, 18, 22, K['st0']); rect(img, x + 6, y, 6, 6, K['ink'])
    for k in range(3): rect(img, x + 2, y + 8 + k * 5, 14, 1, K['st1'])
    return (x - 2, y - 2, x + 20, y + 24)

def xray(img, x, y, t, k, acc, cross):
    """raio X do pulso: dois ossos e músculo, nenhuma glândula"""
    w, h = 96, 76
    rect(img, x - 1, y - 1, w + 2, h + 2, K['b3']); rect(img, x, y, w, h, K['b0'])
    rect(img, x + 6, y + 22, 84, 34, K['b1'])   # músculo
    for dy in (28, 42): rect(img, x + 8, y + dy, 80, 6, K['b4']); disc(img, x + 88, y + dy + 3, 4, K['b4'])
    for j in range(4): rect(img, x + 92 - 2, y + 22 + j * 8, 4, 5, K['b3'])   # ossinhos da mão
    if k < 1:
        sx = x + w * k; rect(img, sx, y, 2, h, acc)
    if cross > 0:
        cx, cy = x + 52, y + 38
        r = 9 * eout(cl(cross / 0.3)); disc(img, cx, cy, r + 2, K['ink'])
        line(img, cx - r, cy - r, cx + r, cy + r, K['f0'], 3); line(img, cx + r, cy - r, cx - r, cy + r, K['f0'], 3)
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def silkworm(img, x, y, t, s=1.0, spit=0.0):
    """bicho-da-seda gordinho: segmentos claros, cabeça pra direita"""
    n = 7
    for i in range(n):
        bx = x + i * 5 * s; by = y + 1.5 * math.sin(t * 5 - i * 0.8)
        disc(img, bx, by, 5 * s, K['white'], K['ink'])
        rect(img, bx - 1, by - 4 * s, 1, 8 * s, K['st2'])
    hx_ = x + n * 5 * s; hy_ = y + 1.5 * math.sin(t * 5 - n * 0.8) - 1
    disc(img, hx_, hy_, 4.2 * s, K['st2'], K['ink']); rect(img, hx_ + 1, hy_ - 2, 1, 1, K['ink'])
    return (int(x - 6 * s), int(y - 7 * s), int(hx_ + 6 * s), int(y + 7 * s)), (hx_ + 4 * s, hy_ + 1)

def gold_spiral(img, sx, sy, t, k):
    pts = []
    for i in range(int(60 * k)):
        a = i * 0.25 + t * 3; r = 2 + i * 0.35
        pts.append((sx + 18 + math.cos(a) * r, sy + math.sin(a) * r * 0.7))
    line(img, sx, sy, *(pts[0] if pts else (sx, sy)), K['f1'], 1)
    for a, b in zip(pts, pts[1:]): line(img, a[0], a[1], b[0], b[1], K['f1'] if int(a[0]) % 3 else K['f2'], 1)

def box_spiders(img, x, y, t, alive, gulp_t):
    w, h = 104, 62
    rect(img, x - 1, y - 1, w + 2, h + 2, K['st2']); rect(img, x, y, w, h, K['b0'])
    rect(img, x + 2, y + 2, 3, h - 4, K['b1'])   # reflexo do vidro
    pos = [(22, 22), (52, 18), (80, 26), (34, 44), (70, 46)]
    for i, (px_, py) in enumerate(pos):
        if i >= alive: continue
        jx = 3 * math.sin(t * 3 + i * 2); jy = 2 * math.cos(t * 2.4 + i)
        spider(img, x + px_ + jx, y + py + jy, t + i, 0.55, walk=1.0)
    if gulp_t is not None and gulp_t < 0.4:   # nuvenzinha de briga
        for k in range(6):
            a = k + t * 10; rect(img, x + 52 + math.cos(a) * 10, y + 32 + math.sin(a) * 6, 3, 3, K['st2'])
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def spool_puff(img, x, y, t, k):
    """o carretel engasga: fiapo caindo e fumacinha"""
    if k <= 0: return
    L = 6 + 4 * math.sin(t * 6)
    line(img, x, y, x + 3, y + L * cl(k * 2), K['silk'], 1)
    for i in range(4):
        a = (k * 0.8 + i * 0.25) % 1.0
        disc(img, x + 2 + i * 2 + a * 6, y - 4 - a * 18, 2 + a * 2, K['st1'] if i % 2 else K['st2'])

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
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0; zm = None
    if cena == 'gancho':
        tO = W('O', 'gancho') - t0; tS = W('soltasse', 'gancho') - t0; tT = W('trem', 'gancho') - t0; tU = W('Uma', 'gancho') - t0
        if u < tO:
            if u > tT:   # o farol do trem invade pela direita, no trilho ao fundo
                tx = lerp(290, 150, ease(cl((u - tT) / 3.0)))
                occ.append(train(img, tx, 192, t))
            if tU < u < tO: pose = pose_for('strain', u, t)
            else: pose = shoot_pose(u, t, tS + 0.1)
            inf, bb = put(img, teia, pose, 70); occ.append(bb)
            if u > tS + 0.1:
                k = eout(cl((u - tS - 0.1) / 0.35)); hx_, hy_ = J(inf, 'wrR')
                tgt = (lerp(hx_, 214, k), lerp(hy_, 172, k))
                occ.append(web(img, (hx_, hy_), tgt, t, sag=4 * k, wob=2 if tU < u else 0))
                if k >= 1 and u < tS + 0.7:
                    for j in range(6): rect(img, 214 + math.cos(j) * 5, 172 + math.sin(j) * 4, 1, 1, K['white'])
            wmood = 'wow' if u > tT else 'ok'
        else:   # vai testar: clarão e o Remo encara a câmera
            k = u - tO
            if k < 0.07: flash = 1
            p = E.keyp([(0, breathe(IDLE, t)), (0.3, P(head=(-0.1, 0, 0), armR=(0.6, 0.5, 1.4), armL=(0.4, 0.3, 0.6))), (9, breathe(P(head=(-0.1, 0, 0), armR=(0.6, 0.5, 1.4), armL=(0.4, 0.3, 0.6)), t))], k)
            inf, bb = put(img, teia, p, 110, yaw=0.15 if k > 0.3 else None); occ.append(bb)
            hx_, hy_ = J(inf, 'wrR')
            if int(t * 4) % 2: rect(img, hx_ - 1, hy_ - 1, 2, 2, acc)
    elif cena == 'forca':
        tT = W('trezentos', 'forca') - t0; tE = W('É', 'forca') - t0; tV = W('vinte', 'forca') - t0; tP = W('pendurados', 'forca') - t0
        if u < tT:   # o trem vem; a teia freia
            tx = lerp(300, 150, eout(cl((u - 0.8) / (tT - 1.0))))
            occ.append(train(img, tx, GROUND - 34, t))
            inf, bb = put(img, teia, pose_for('strain', u, t) if u > 2.5 else shoot_pose(u, t, 1.0), 60); occ.append(bb)
            hx_, hy_ = J(inf, 'wrR')
            if u > 1.0:
                ten = cl((u - 2.5) / 2.0)
                occ.append(web(img, (hx_, hy_), (tx - 4, GROUND - 22), t, sag=6 * (1 - ten), wob=1.5 * ten))
                occ.append(web(img, (17, 170), (tx - 4, GROUND - 24), t, sag=8 * (1 - ten), wob=1.5 * ten))
            if ten > 0.5 if u > 1.0 else False: shake = 1
        elif u < tE:   # dinamômetro: ponteiro sobe com mola e trava no vermelho
            k = u - tT
            v = 300 * (1 - math.exp(-k * 4) * math.cos(k * 14)) if k > 0 else 0
            occ.append(gauge(img, 172, 196, max(0, v), acc))
            inf, bb = put(img, teia, pose_for('strain', u, t), 60); occ.append(bb)
            hx_, hy_ = J(inf, 'wrR')
            occ.append(web(img, (hx_, hy_), (172, 232), t, sag=1, wob=1))
        else:   # 20 carros num fio só
            k = u - tE; n = 0 if u < tV - 0.3 else min(20, int((u - (tV - 0.3)) / 0.075) + 1)
            if u < tV - 0.3: n = 0
            occ.append(cars_on_thread(img, 168, t, n, u - (tV - 0.3), acc))
            pose = pose_for('lookup', u, t)
            inf, bb = put(img, remo, pose, 54); occ.append(bb)
            occ.append(panel(img, f'{n} CARROS', 168 - (tw(f'{n} CARROS', 2) + 10) // 2, 236, acc)) if n else None
            if tP < u < tP + 0.3: shake = 2
            wmood = 'wow' if n >= 20 else 'ok'
    elif cena == 'seda':
        tE = W('E', 'seda') - t0; tA = W('A', 'seda') - t0; tU = W('um', 'seda') - t0; tE1 = W('E', 'seda', 1) - t0; tN = W('Nessa', 'seda') - t0
        if u < tE:   # na ficção: teia mágica, cheia de brilho
            inf, bb = put(img, teia, shoot_pose(u, t, 1.4), 60); occ.append(bb)
            if u > 1.4:
                hx_, hy_ = J(inf, 'wrR'); k = eout(cl((u - 1.4) / 0.4))
                occ.append(web(img, (hx_, hy_), (lerp(hx_, 236, k), lerp(hy_, 190, k)), t, sag=3))
                rng = np.random.default_rng(int(t * 15))
                for j in range(14):
                    sx = lerp(hx_, 236, rng.uniform(0, k)); sy = lerp(hy_, 190, (sx - hx_) / max(1, 236 - hx_)) + rng.uniform(-8, 8)
                    rect(img, sx, sy, 1, 1, acc if j % 2 else K['f2'])
                    if j % 4 == 0: rect(img, sx - 1, sy, 3, 1, K['white']); rect(img, sx, sy - 1, 1, 3, K['white'])
        elif u < tA:   # e na vida real? microscópio
            occ.append(microscope(img, 96, 176, t, acc))
            inf, bb = put(img, remo, pose_for('look', u, t), 52); occ.append(bb)
        else:
            band = ease(cl((u - tU) / 1.0)) if u > tU else 0
            mk = (u - tE1 - 0.6) if u > tE1 + 0.6 else None
            occ.append(ruler(img, 172, t, band, mk, acc))
            inf, bb = put(img, remo, react(u, t, [tU + 0.2, tE1 + 0.7]), 232, flip=True, scale=0.62); occ.append(bb)
            if u > tN: occ.append(stamp(img, 'DENTRO DA FAIXA', 34, 214, K['g1'], u - tN)); wmood = 'wow'
    elif cena == 'campea':
        tEl = W('ela', 'campea') - t0; tD = W('dez', 'campea') - t0; tC = W('coletes', 'campea') - t0; tE1 = W('E', 'campea', 1) - t0
        if tEl <= u < tE1:   # barras: Kevlar contra a seda campeã
            darken(img, None, 0.3)
            occ.append(vbar(img, 70, 246, 10, 30, K['st1'], 'KEVLAR', None))
            if u > tC: occ.append(vest(img, 40, 212))
            steps = 1 + int(9 * cl((u - tD) / 1.2)) if u > tD else 1
            h = steps * 9.4; bnc = 0
            if steps == 10: bnc = 4 * math.exp(-(u - tD - 1.2) * 5) * math.sin((u - tD - 1.2) * 25)
            occ.append(vbar(img, 140, 246, h + bnc, 30, acc, 'SEDA', f'{steps}X'))
            if steps == 10: rect(img, 136, 150, 38, 1, K['white'])
            inf, bb = put(img, remo, react(u, t, [tD + 0.3, tC + 0.2]), 214, flip=True, scale=0.6); occ.append(bb)
            wmood = 'wow' if steps == 10 else 'ok'
        else:   # teia de margem a margem, aranha no centro
            pan = 0
            if u >= tE1: pan = int(30 * math.sin((u - tE1) * 0.9))
            if pan: img = np.roll(img, pan, 1)
            a, b = (22 + pan, 162), (249 + pan, 160)
            occ.append(web(img, a, b, t, sag=10))
            cx = 135 + pan; cy = 196
            orb(img, cx, cy, 26, t, ease(cl((u - 0.8) / 1.0)))
            line(img, cx, 170, cx, cy - 26, K['silk'], 1)
            occ.append((cx - 28, 168, cx + 28, cy + 28))
            occ.append(spider(img, cx + 2 * math.sin(t * 0.7), cy - 4, t, 1.0, walk=0.2))
            inf, bb = put(img, remo, pose_for('lookup', u, t), 30 + pan, scale=0.5, ground=GROUND - 4); occ.append(bb)
    elif cena == 'pulso':
        tG = W('glândula', 'pulso') - t0; tE = W('E', 'pulso') - t0; tC = W('comem', 'pulso') - t0; tEm = W('Em', 'pulso') - t0
        tB = W('bicho-da-seda', 'pulso') - t0; tS6 = W('seis', 'pulso') - t0; tA = W('A', 'pulso') - t0; tPr = W('Pra', 'pulso') - t0
        if u < tE:   # o pulso vazio no raio X
            pose = E.keyp([(0, breathe(IDLE, t)), (0.5, WRIST), (99, WRIST)], u)
            pose = dict(pose, head=(0.35, -0.15 + 0.05 * math.sin(t * 2), 0))
            inf, bb = put(img, remo, pose, 52); occ.append(bb)
            occ.append(xray(img, 132, 166, t, cl((u - 0.8) / 1.6), acc, (u - tG) if u > tG else 0))
            if u > tG + 0.3: wmood = 'squint'
        elif u < tEm:   # aranhas não convivem: comem umas às outras
            alive = 5 - int(cl((u - tC) / 1.2) * 4) if u > tC else 5
            gt = None
            if u > tC: gt = ((u - tC) % 0.3)
            occ.append(box_spiders(img, 120, 170, t, alive, gt if alive > 1 else None))
            inf, bb = put(img, remo, pose_for('shrug' if u > tC + 1.0 else 'look', u, t), 56); occ.append(bb)
            wmood = 'squint' if u > tC else 'ok'
        elif u < tA:   # 2023: o bicho-da-seda com genes de aranha
            if u < tS6:
                bb_, (mx, my) = silkworm(img, 112, 222, t, 1.6); occ.append(bb_)
                if u > tB: gold_spiral(img, mx, my, t, cl((u - tB) / 1.2)); occ.append((int(mx), int(my) - 30, int(mx) + 50, int(my) + 30))
                disc(img, 92, 228, 11, K['f2'], K['ink']); disc(img, 89, 225, 4, K['white'])   # casulo dourado
                occ.append((80, 216, 104, 240))
                inf, bb = put(img, remo, pose_for('look', u, t), 44, scale=0.65); occ.append(bb)
            else:   # barras: Kevlar 1, lagarta 6, aranha campeã 10 (fantasma)
                darken(img, None, 0.22)
                k = ease(cl((u - tS6) / 0.8))
                occ.append(vbar(img, 48, 246, 9.4, 24, K['st1'], 'KEV', None))
                occ.append(vbar(img, 118, 246, 9.4 * lerp(1, 6, k), 24, acc, 'BICHO', '6X' if k > 0.9 else None))
                x, h = 192, 94   # fantasma da campeã
                for yy_ in range(246 - h, 246, 2): rect(img, x, yy_, 1, 1, K['b4']); rect(img, x + 23, yy_, 1, 1, K['b4'])
                for xx_ in range(x, x + 24, 2): rect(img, xx_, 246 - h, 1, 1, K['b3'])
                draw_text(img, '10X', x + 12 - tw('10X', 2) // 2, 246 - h + 4, K['b3'], 2)
                draw_text(img, 'ARANHA', x + 12 - tw('ARANHA', 2) // 2, 249, K['b3'], 2)
                occ.append((x + 12 - tw('ARANHA', 2) // 2 - 1, 246 - h - 1, x + 12 + tw('ARANHA', 2) // 2 + 1, 264))
        else:   # a fábrica de seda é uma lagarta; o pulso continua vazio
            bb_, (mx, my) = silkworm(img, 140, 228, t, 1.0); occ.append(bb_)
            line(img, mx, my, mx + 30, my - 4, K['f2'], 1); disc(img, mx + 34, my - 4, 5, K['br1'], K['ink'])   # carretelzinho enrolando
            rect(img, mx + 34 + 4 * math.cos(t * 8), my - 4 + 4 * math.sin(t * 8), 1, 1, K['f2'])
            occ.append((int(mx) - 2, int(my) - 10, int(mx) + 40, int(my) + 2))
            if u < tPr: inf, bb = put(img, teia, pose_for('look', u, t), 60)
            else:
                inf, bb = put(img, teia, shoot_pose(u - tPr, t, 0.3), 60)
                hx_, hy_ = J(inf, 'wrR'); spool_puff(img, hx_, hy_, t, u - tPr - 0.4)
                if u - tPr > 0.4: wmood = 'squint'
            occ.append(bb)
    elif cena == 'placar':
        ts = [W('seda', 'placar'), W('Parar', 'placar'), W('Teia', 'placar')]
        inf, bb = put(img, teia, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('SEDA AGUENTA', 'ok'), ('PARAR O TREM', 'meio'), ('TEIA DO PULSO', 'x')]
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
        if t > tV + 0.6: occ.append(stamp(img, 'EM PARTE', 104, 228, acc, t - tV - 0.6))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tS = W('Soltou', 'loop') - t0; tG = W('grudou', 'loop') - t0; tT = W('teto', 'loop') - t0; tA = W('A', 'loop') - t0
        x0 = 110
        if u < tG:
            p = E.keyp([(0, breathe(IDLE, t)), (tS - 0.25, mixp(breathe(IDLE, t), PULLB, 0.4)), (tS, SHOOT_UP), (99, SHOOT_UP)], u)
            inf, bb = put(img, teia, p, x0); occ.append(bb)
            if u > tS:
                hx_, hy_ = J(inf, 'wrR'); k = eout(cl((u - tS) / 0.3))
                back = cl((u - tS - 0.6) / 0.5)   # o fio volta e cai no cabelo
                tip = (lerp(hx_, hx_ + 4, k), lerp(hy_, CEIL + 2, k))
                if back > 0: tip = (lerp(tip[0], J(inf, 'head')[0], ease(back)), lerp(CEIL + 2, J(inf, 'head')[1] - 10, ease(back)))
                occ.append(web(img, (hx_, hy_), tip, t, sag=0))
                if back > 0: line(img, tip[0], tip[1], tip[0], CEIL + 2, K['silk'], 1)
        else:   # pendurado pelo cabelo, pernas balançando
            k = u - tG; lift = ease(cl(k / 0.5))
            sw = math.sin(k * 6) * math.exp(-k * 0.6)
            p = P(legL=(0.35 * sw + 0.1, 0.1, 0.5), legR=(-0.35 * sw + 0.05, 0.1, 0.7), armL=(0.6 + 0.4 * math.sin(t * 7), 0.6, 0.8), armR=(0.7, 0.5, 0.4),
                  head=(-0.3, 0, 0), chest=(-0.05, 0, 0.05 * sw))
            tmp = img.copy(); _, b0 = put(tmp, teia, p, x0, shadow=False)
            h = b0[3] - b0[1]
            g = lerp(GROUND, CEIL + 1 + h, lift)
            inf, bb = put(img, teia, p, x0, ground=g, shadow=lift < 0.5); occ.append(bb)
            line(img, J(inf, 'head')[0], CEIL + 1, J(inf, 'head')[0], bb[1] + 2, K['silk'], 1)
            if tT < u < tT + 0.3: shake = 2
            if u > tA:
                hx_, hy_ = J(inf, 'wrR')
                if int(t * 6) % 2: disc(img, hx_, hy_, 2, acc)
                zm = (hx_, hy_, 1 + 0.35 * ease(cl((u - tA) / 2.5)))
            wmood = 'squint'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    if zm:
        img = zoom(img, *zm)
        occ = [(0, int(lerp(zm[1], 150, 0)), 0, 0)]   # com zoom só resta o cenário ampliado
        occ = [(int(zm[0] - 40), int(max(150, zm[1] - 60)), int(zm[0] + 40), 262)]
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
