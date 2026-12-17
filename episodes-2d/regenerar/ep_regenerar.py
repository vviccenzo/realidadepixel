"""Regenerar como o herói das garras — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada da franquia: sem garras, sem costeletas, sem uniforme amarelo e azul. O poder é um brilho verde-menta.
python3 ep_regenerar.py --frames 1,9.5   |   python3 ep_regenerar.py A END tag"""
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
for nome, cor in (('labg', '#cfe1d6'), ('labx', '#24403a'), ('laby', '#36584e'), ('labd', '#8fb0a0'), ('lake', '#3a7ca5'), ('lake2', '#24506e'), ('cut', '#d62828'),
                  ('mint', '#80ffdb'), ('sal', '#ff8fab'), ('sal2', '#ffc6d4'), ('gill', '#e0303a'), ('leaf', '#a7c957'),
                  ('liver', '#9d0208'), ('jak', '#c49a6c'), ('oli0', '#2e3a14'), ('oli1', '#4a5a22'), ('oli2', '#6b7d2a'),
                  ('peach', '#f4a261'), ('sepia', '#d8c8a0'), ('brass', '#c8a040')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
# Remo "regenerador": roupa escura, jaqueta de couro marrom-claro aberta e luvas sem dedo verde-oliva
aliens._m('jaqueta', ['#6a4232', '#946244', '#c49a6c', '#fbe2a0'])
aliens._m('luva', ['#2e3a14', '#4a5a22', '#6b7d2a', '#a7c957'])
import rig
from rig import V, sd_box

JAQ = {15, 16, 20, 21, 22, 26}          # braços (manga longa) e ombros
LUV = {17, 18, 19, 23, 24, 25}          # mãos

def regenerador(P):
    out, J_ = remo(P)
    out = [(('jaqueta' if i in JAQ else 'luva' if i in LUV else m), f) for i, (m, f) in enumerate(out)]
    Rch, ch = J_['Rch'], J_['chest']; Rp, pv = J_['Rpel'], J_['pelvis']
    extra = [('jaqueta', lambda p, c=ch + Rch @ V(-8.4, -1.0, 4.2): sd_box(p, c, (4.4, 10.8, 3.4), 1.4, Rch)),     # lapelas abertas
             ('jaqueta', lambda p, c=ch + Rch @ V(8.4, -1.0, 4.2): sd_box(p, c, (4.4, 10.8, 3.4), 1.4, Rch)),
             ('jaqueta', lambda p, c=ch + Rch @ V(0, -1.0, -3.0): sd_box(p, c, (13.2, 11.0, 4.6), 4.0, Rch)),     # costas
             ('jaqueta', lambda p, c=pv + Rp @ V(-8.6, -2.0, 4.0): sd_box(p, c, (4.2, 5.4, 3.6), 1.4, Rp)),       # barra
             ('jaqueta', lambda p, c=pv + Rp @ V(8.6, -2.0, 4.0): sd_box(p, c, (4.2, 5.4, 3.6), 1.4, Rp)),
             ('jaqueta', lambda p, c=ch + Rch @ V(0, 9.4, -1.0): sd_box(p, c, (9.0, 1.8, 5.6), 1.0, Rch))]        # gola
    return out + extra, J_

ACCS = dict(hook='#80ffdb', ch1='#ff8fab', ch2='#a7c957', ch3='#ff4d6d', ch4='#f4a261', score='#8ecae6', joke='#80ffdb')
CH = dict(gancho='hook', salamandra='ch1', verme='ch2', figado='ch3', cicatriz='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['salamandra']: '1 ANFÍBIO', S['verme']: '2 VERME', S['figado']: '3 FÍGADO', S['cicatriz']: '4 CICATRIZ'}
tO = W('O', 'gancho')
LAB = [(0.0, tO - 0.1, 'REGENERAR', 'QUALQUER FERIDA?', 'white'),
       (tO - 0.1, S['salamandra'], 'COBAIA: REMO', None, 'acc'),
       (S['salamandra'] + 1.2, W('com', 'salamandra'), 'PATA NOVA', 'INTEIRA', 'acc'),
       (W('com', 'salamandra'), W('Em', 'salamandra'), 'OSSO MÚSCULO', 'E NERVO', 'white'),
       (W('Em', 'salamandra'), S['verme'], 'EM SEMANAS', 'ZERO CICATRIZ', 'acc'),
       (S['verme'] + 1.2, W('Um', 'verme'), 'ANO 1898', 'VERME EM PEDAÇOS', 'white'),
       (W('Um', 'verme'), W('refez', 'verme'), '1/279 DO VERME', None, 'acc'),
       (W('refez', 'verme'), S['figado'], 'VERME INTEIRO', 'DE VOLTA', 'acc'),
       (S['figado'] + 1.2, W('Quem', 'figado'), 'E NO HUMANO?', 'O FÍGADO', 'white'),
       (W('Quem', 'figado'), W('em', 'figado'), 'DOA METADE', None, 'acc'),
       (W('em', 'figado'), W('Um', 'figado'), '6 SEMANAS:', '80% DE VOLTA', 'acc'),
       (W('Um', 'figado'), S['cicatriz'], 'DEDO E BRAÇO', 'NÃO VOLTAM', 'white'),
       (S['cicatriz'] + 1.2, W('A', 'cicatriz'), 'HUMANO:', 'CICATRIZ RÁPIDA', 'white'),
       (W('A', 'cicatriz'), W('Pra', 'cicatriz'), 'SALAMANDRA:', 'SEM CICATRIZ', 'acc'),
       (W('Pra', 'cicatriz'), S['placar'], 'MODO SALAMANDRA', 'DESLIGADO', 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'EM PARTE', 'O FÍGADO JÁ FAZ', 'acc'),
       (W('Três', 'loop'), W('A', 'loop'), 'TRÊS DIAS DEPOIS', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['salamandra'] + 2, 0.65), (W('refez', 'verme'), 0.7), (W('Quem', 'figado'), 0.6),
                        (W('Um', 'figado'), 0.3), (W('Pra', 'cicatriz'), 0.35), (W('Cientistas', 'cicatriz'), 0.42),
                        (W('Veredito', 'placar'), 0.45)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
LOOKHAND = P(armL=(1.15, 0.25, 1.75), armR=(0.1, 0.15, 0.4), chest=(0.06, 0.1, 0), head=(0.32, 0.1, 0))

# ---------------- desenho básico ----------------
def ell(img, cx, cy, a, b, col, ol=None):
    if ol is not None:
        m = ((xx - cx) / (a + 1)) ** 2 + ((yy - cy) / (b + 1)) ** 2 < 1; img[m] = ol
    m = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1; img[m] = col

def sparkles(img, cx, cy, t, r=20, n=8, col=None):
    col = K['mint'] if col is None else col
    for k in range(n):
        a = k * math.tau / n + t * 2.2; ph = (t * 1.7 + k * 0.37) % 1.0
        x = cx + math.cos(a) * r * (0.5 + 0.5 * ph); y = cy + math.sin(a) * r * (0.5 + 0.5 * ph)
        s = 2 if ph < 0.5 else 1
        rect(img, x - s, y, 2 * s + 1, 1, col); rect(img, x, y - s, 1, 2 * s + 1, col)

def mint_glow(img, x0, y0, x1, y1, k, t):
    """brilho verde-menta correndo ao longo de um traço (k = quanto já passou)"""
    n = 14
    for i in range(n):
        u = i / (n - 1)
        if u > k: break
        x, y = lerp(x0, x1, u), lerp(y0, y1, u)
        fl = (int(t * 20) + i) % 3
        disc(img, x, y, 2 + (fl == 0), K['mint'])

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_lab(night=True):
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['b0'] if night else K['labg']
    img[(yy % 34 == 0) & (yy < GROUND)] = K['b1'] if night else K['labd']
    img[(xx % 46 == 0) & (yy < GROUND)] = K['b1'] if night else K['labd']
    # janela com lua
    rect(img, 150, 158, 70, 46, K['ink']); rect(img, 152, 160, 66, 42, K['b1'] if night else K['b4'])
    rect(img, 184, 160, 2, 42, K['ink']); rect(img, 152, 180, 66, 2, K['ink'])
    if night: disc(img, 202, 170, 6, K['st2'])
    # bancada
    rect(img, 120, 222, 130, 4, K['st1']); rect(img, 124, 226, 122, 36, K['st0'])
    for x in (140, 180, 220): rect(img, x, 236, 14, 2, K['st1'])
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_tank():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'lake2'), (150, 'lake'), (230, 'lake2')])
    img[((yy * 3 + xx) % 23 == 0) & (yy < 230)] = K['b3']
    # pedras do fundo
    rng = np.random.default_rng(3)
    for k in range(18):
        x = rng.uniform(0, AW); r = rng.uniform(8, 18)
        ell(img, x, GROUND + 6, r, r * 0.6, K['st0'] if k % 2 else K['st1'], K['ink'])
    img[yy > GROUND + 10] = K['br0']
    img[(yy > GROUND + 10) & ((xx + yy) % 7 == 0)] = K['br1']
    return img
def build_bench():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'br0'), (150, 'br1')])
    img[(xx % 30 == 0) & (yy < 236)] = K['br0']
    # mesa de madeira antiga
    rect(img, 0, 236, AW, 5, K['br2']); rect(img, 0, 241, AW, AH - 241, K['br1'])
    img[(yy > 241) & ((yy - 241) % 9 == 0)] = K['br0']
    # microscópio de latão
    mx = 216
    rect(img, mx - 14, 230, 28, 6, K['ink']); rect(img, mx - 13, 231, 26, 4, K['brass'])
    rect(img, mx + 4, 182, 5, 50, K['ink']); rect(img, mx + 5, 183, 3, 48, K['brass'])
    line(img, mx - 8, 170, mx + 6, 205, K['ink'], 5); line(img, mx - 8, 170, mx + 6, 205, K['brass'], 3)
    rect(img, mx - 12, 210, 18, 3, K['br2'])
    return img
def build_exam():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['labx']
    img[(yy % 20 == 0) & (yy < GROUND)] = K['laby']
    rect(img, 0, 236, AW, 2, K['laby'])
    floor(img, GROUND, 'st1', 'st0', 'b0')
    # monitor de imagem
    rect(img, 106, 152, 128, 100, K['ink']); rect(img, 109, 155, 122, 94, K['b0'])
    rect(img, 164, 252, 12, 10, K['st0'])
    return img
def build_skin():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['deep']
    img[((xx + yy * 2) % 9 == 0)] = K['purp']
    return img
def build_desk():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (200, 'b0')])
    img[(xx % 24 == 0) & (yy < 236)] = K['b0']
    rect(img, 104, 226, 150, 5, K['br2']); rect(img, 108, 231, 6, 31, K['br0']); rect(img, 244, 231, 6, 31, K['br0'])
    rect(img, 116, 231, 120, 14, K['br1'])
    floor(img, GROUND, 'br1', 'br0', 'ink')
    # papéis
    for k, (x, y) in enumerate(((150, 222), (164, 220), (176, 223))):
        rect(img, x - 1, y - 1, 18, 5, K['ink']); rect(img, x, y, 16, 3, K['white'] if k % 2 else K['st2'])
    return img
BG = dict(lab=build_lab(), tank=build_tank(), bench=build_bench(), exam=build_exam(), skin=build_skin(), desk=build_desk(),
          labday=build_lab(False))
LUGAR = dict(gancho='lab', salamandra='tank', verme='bench', figado='exam', cicatriz='skin', placar='lab', loop='desk')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'tank':
        for k in range(16):   # bolhas subindo
            x = rng.uniform(10, AW - 10) + 2 * math.sin(t * 2 + k); y = (rng.uniform(150, 260) - t * rng.uniform(10, 25)) % 120 + 150
            disc(img, x, y, 1.5, K['b4'])
        for k in range(5):    # plantas balançando
            x0 = 20 + k * 55
            for j in range(10):
                rect(img, x0 + 4 * math.sin(t * 1.5 + j * 0.4 + k), GROUND + 4 - j * 5, 2, 5, K['oli2'] if j % 2 else K['leaf'])
    elif place in ('lab', 'labday', 'exam', 'bench', 'desk'):
        for k in range(12):   # poeira na luz
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(160, GROUND) + t * 4) % (GROUND - 160) + 160
            img[int(y), int(x)] = K['st2']
    elif place == 'skin':
        for k in range(20):
            x = (rng.uniform(0, AW) + t * 6) % AW; y = rng.uniform(155, 270)
            if int(t * 3 + k) % 3: img[int(y), int(x)] = K['haze']

# ---------------- objetos ----------------
def salamander(img, cx, cy, t, s=1.0, front=1.0, smile=1.0, flip=False):
    """salamandra original: rosa-claro, brânquias em penacho vermelho, sorriso largo, rabo de remo"""
    d = -1 if flip else 1
    sw = math.sin(t * 2.4)
    pts = []
    for i in range(22):
        k = i / 21   # 0 = ponta do rabo, 1 = cabeça
        x = cx + d * (-60 + 92 * k) * s
        y = cy + (3 * math.sin(t * 3 - k * 5) * (1 - k)) * s
        r = (2.5 + 9 * math.sin(math.pi * min(1, k * 1.25)) ** 0.7) * s if k < 0.8 else 9.5 * s
        pts.append((x, y, r))
    # rabo de remo (barbatana)
    for x, y, r in pts[:12]:
        rect(img, x - 1, y - r - 4 * s, 3, 2 * r + 8 * s, K['sal2'])
    # patas (trás e frente): traseira e dianteira
    def leg(px, py, fr, ph):
        if fr <= 0.02: return
        L = 13 * s * fr; a = 1.9 + 0.35 * math.sin(t * 3 + ph)
        ex, ey = px + d * math.cos(a) * -L * 0.3 + d * 4 * s * fr, py + L
        line(img, px, py, ex, ey, K['ink'], int(5 * s) + 2); line(img, px, py, ex, ey, K['sal'], int(5 * s))
        if fr > 0.9:
            for j in range(3): rect(img, ex - 3 * s + j * 3 * s, ey, 2, 2, K['sal2'])
    leg(pts[8][0], pts[8][1] + 4 * s, 1.0, 0)
    for x, y, r in pts: disc(img, x, y, r + 1, K['ink'])
    for i, (x, y, r) in enumerate(pts):
        disc(img, x, y, r, K['sal'])
        disc(img, x - d * r * 0.2, y - r * 0.35, r * 0.5, K['sal2'])
    for x, y, r in pts[4:18:3]: disc(img, x, y - r * 0.2, 1.2 * s, K['gill'])   # pintinhas
    hx_, hy_, hr = pts[-1]
    # brânquias em penacho, 3 de cada lado da cabeça
    for j in range(3):
        a = -2.2 + j * 0.45 + 0.12 * math.sin(t * 5 + j)
        bx, by = hx_ - d * 4 * s, hy_ - 4 * s
        ex, ey = bx + d * math.cos(a) * 14 * s * (-1), by + math.sin(a) * 14 * s
        line(img, bx, by, ex, ey, K['gill'], max(2, int(2 * s)))
        for q in range(1, 5):
            qx, qy = lerp(bx, ex, q / 5), lerp(by, ey, q / 5)
            rect(img, qx - 2, qy - 1, 2, 2, K['gill']); rect(img, qx + 1, qy + 1, 2, 2, K['gill'])
    # olho e sorriso
    ex, ey = hx_ + d * 3 * s, hy_ - 3 * s
    disc(img, ex, ey, 1.8 * s, K['ink'])
    if int(t * 10) % 31: rect(img, ex, ey - 1, 1, 1, K['white'])
    for q in range(9):
        a = q / 8
        sx = hx_ + d * (-2 + 9 * a) * s; sy = hy_ + 2 * s + 2.5 * s * math.sin(math.pi * a) * smile
        rect(img, sx, sy, 2, 1, K['ink'])
    leg(pts[17][0], pts[17][1] + 5 * s, front, 1)
    xs = [p[0] for p in pts]
    return (int(min(xs) - 12 * s), int(cy - 30 * s), int(max(xs) + 12 * s), int(cy + 26 * s))

def stump_dots(img, x, y, k, t):
    """células-coringa: bolinhas coloridas que se juntam no toco"""
    cols = [K['sal'], K['mint'], K['f2'], K['b4'], K['leaf'], K['gill']]
    rng = np.random.default_rng(5)
    for i in range(24):
        a = rng.uniform(0, math.tau); r0 = rng.uniform(18, 40)
        r = r0 * (1 - ease(k)) + 3 * ease(k)
        disc(img, x + math.cos(a + t) * r, y + math.sin(a + t) * r * 0.7, 1.6, cols[i % len(cols)])

def leg_layers(img, n, t, acc):
    """pata em corte, grande: osso, músculo e nervo, uma camada por vez"""
    x0, x1, y = 62, 214, 206
    line(img, x0, y, x1, y + 8, K['ink'], 30); line(img, x0, y, x1, y + 8, K['sal2'], 27)
    for k in range(5): disc(img, x1 + 2 + k * 3, y + 4 + (k - 2) * 6, 4, K['sal2'], K['ink'])
    if n >= 2: line(img, x0 + 4, y + 1, x1 - 6, y + 7, K['gill'], 18)
    if n >= 1: line(img, x0 + 8, y + 1, x1 - 14, y + 7, K['white'], 6); disc(img, x0 + 8, y + 1, 5, K['white']); disc(img, x1 - 14, y + 7, 5, K['white'])
    if n >= 3:
        for i in range(60):
            u = i / 59; xx_ = lerp(x0 + 6, x1 - 8, u)
            rect(img, xx_, y - 6 + 8 * u + 2 * math.sin(u * 20 - t * 6), 2, 2, K['f2'])
    labs = [('OSSO', K['white']), ('MÚSCULO', K['gill']), ('NERVO', K['f2'])]
    x = 52
    for i, (s_, c) in enumerate(labs[:n]):
        draw_text(img, s_, x, 236, c, 2); x += tw(s_, 2) + 10
    return (x0 - 16, y - 18, x1 + 18, 252)

def calendar_flip(img, x, y, k, label, acc, t):
    """calendário que passa folhas"""
    rect(img, x - 1, y - 1, 102, 52, K['ink']); rect(img, x, y, 100, 50, K['white']); rect(img, x, y, 100, 12, acc)
    for j in (18, 68): rect(img, x + j, y - 4, 3, 8, K['ink'])
    draw_text(img, label, x + 50 - tw(label, 2) // 2, y + 24, K['ink'], 2)
    ph = (k * 3) % 1.0
    if k > 0:   # folha voando
        fx = x + 45 + ph * 40; fy = y + 10 - ph * 30 + 40 * ph * ph
        w = int(30 * (1 - ph)) + 4
        rect(img, fx - w // 2, fy, w, 18, K['st2']); rect(img, fx - w // 2, fy, w, 4, acc)
    return (x - 2, y - 6, x + 102, y + 52)

def magnifier(img, x, y):
    disc(img, x, y, 13, K['ink']); disc(img, x, y, 11, K['b4'])
    disc(img, x, y, 8, K['sal2'])
    line(img, x + 9, y + 9, x + 20, y + 20, K['ink'], 5); line(img, x + 9, y + 9, x + 20, y + 20, K['br2'], 3)
    rect(img, x - 5, y - 5, 3, 2, K['white'])
    return (x - 14, y - 14, x + 22, y + 22)

def flatworm(img, cx, cy, t, s=1.0, col=None, glow=False, cuts=0, dim_except=None):
    """verme achatado: listra marrom com dois olhinhos vesgos"""
    col = K['br2'] if col is None else col
    n = 30
    for i in range(n):
        k = i / (n - 1)
        x = cx + (-50 + 100 * k) * s; y = cy + 2 * math.sin(t * 3 + k * 6) * s
        w = (2 + 8 * math.sin(math.pi * min(1.0, k * 1.1)) ** 0.6) * s
        if k > 0.9: w = (8 - (k - 0.9) * 60) * s
        piece = int(k * 8)
        c = col
        if dim_except is not None and piece != dim_except: c = K['br0']
        rect(img, x - 2, y - w - 1, 5, 2 * w + 2, K['ink'])
        rect(img, x - 2, y - w, 5, 2 * w, c)
        rect(img, x - 2, y - 1, 5, 2, K['br1'] if c is not K['br0'] else K['ink'])
    hx_ = cx + 42 * s
    # olhinhos vesgos
    for dy in (-3, 3):
        disc(img, hx_, cy + dy * s, 2.0 * s, K['white']); rect(img, hx_ + (1 if dy < 0 else 0) * s, cy + dy * s - (0 if dy < 0 else 1) * s, max(1, s), max(1, s), K['ink'])
    if cuts:
        for j in range(1, 8):
            x = cx + (-50 + 100 * j / 8) * s
            for q in range(-12, 13, 3): rect(img, x, cy + q * s, 1, 1, K['white'])
    if glow: sparkles(img, cx, cy, t, 50 * s, 10, K['leaf'])
    return (int(cx - 54 * s), int(cy - 14 * s), int(cx + 54 * s), int(cy + 14 * s))

def liver(img, cx, cy, s, right=1.0, col=None, dotted=False, t=0.0):
    col = K['liver'] if col is None else col
    ell(img, cx - 6 * s, cy, 14 * s, 10 * s, col, K['ink'])
    if right > 0.05:
        ell(img, cx + 9 * s, cy - 1 * s, 10 * s * right, 7 * s * right, col, K['ink'])
    if dotted:   # contorno do pedaço que saiu
        for a in np.linspace(0, math.tau, 36):
            if int(a * 6 + t * 4) % 2: rect(img, cx + 9 * s + math.cos(a) * 10 * s, cy - s + math.sin(a) * 7 * s, 1, 1, K['st2'])
    rect(img, cx - 12 * s, cy - 4 * s, 6 * s, 2, K['gill'])
    return (int(cx - 22 * s), int(cy - 12 * s), int(cx + 22 * s), int(cy + 12 * s))

def body_outline(img, cx, top):
    disc(img, cx, top + 12, 10, K['b2']); disc(img, cx, top + 12, 8, K['b0'])
    for y in range(top + 24, top + 80):
        w = 32 if y < top + 64 else 26
        rect(img, cx - w, y, 2, 1, K['b2']); rect(img, cx + w - 1, y, 2, 1, K['b2'])
    rect(img, cx - 32, top + 24, 64, 2, K['b2'])
    return (cx - 34, top, cx + 34, top + 82)

def big_hand(img, cx, cy, t, missing=True, scar=False, blink=True, bandaid=False, cut=False):
    """mão aberta do Remo (luva sem dedo) com o dedo indicador que não volta"""
    rect(img, cx - 20, cy - 2, 40, 34, K['ink']); rect(img, cx - 19, cy - 1, 38, 32, K['sk1'])
    rect(img, cx - 19, cy + 18, 38, 13, K['oli2'])   # luva
    fingers = [(-16, 22), (-6, 28), (4, 26), (13, 20)]
    for i, (dx, L) in enumerate(fingers):
        if i == 1 and missing:
            L2 = 7
            rect(img, cx + dx - 1, cy - L2 - 1, 9, L2 + 2, K['ink']); rect(img, cx + dx, cy - L2, 7, L2 + 1, K['sk1'])
            if scar: rect(img, cx + dx, cy - L2, 7, 2, K['sk2'])
            if not blink or int(t * 3) % 2:
                for y in range(-L, -L2, 2):
                    rect(img, cx + dx, cy + y, 1, 1, K['st1']); rect(img, cx + dx + 6, cy + y, 1, 1, K['st1'])
                rect(img, cx + dx, cy - L, 7, 1, K['st1'])
            continue
        rect(img, cx + dx - 1, cy - L - 1, 9, L + 2, K['ink']); rect(img, cx + dx, cy - L, 7, L + 1, K['sk1'])
        rect(img, cx + dx + 1, cy - L + 1, 2, L - 4, K['sk2'])
        if i == 1 and cut: line(img, cx + dx, cy - L + 9, cx + dx + 6, cy - L + 11, K['cut'], 1)
        if i == 1 and bandaid:
            rect(img, cx + dx - 2, cy - L + 6, 11, 8, K['ink']); rect(img, cx + dx - 1, cy - L + 7, 9, 6, K['peach'])
            rect(img, cx + dx + 2, cy - L + 8, 3, 4, K['sk2'])
    rect(img, cx + 19, cy + 6, 10, 8, K['ink']); rect(img, cx + 19, cy + 7, 9, 6, K['sk1'])   # polegar
    return (cx - 22, cy - 32, cx + 30, cy + 33)

def skin_panel(img, x0, y0, w, h, kind, k, t):
    """pele em zoom: humano fecha com cicatriz; salamandra fecha com bolinhas-coringa"""
    rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['ink'])
    base = K['sk1'] if kind == 'h' else K['sal']
    rect(img, x0, y0, w, h, base)
    for j in range(0, h, 6): rect(img, x0, y0 + j, w, 1, K['sk0'] if kind == 'h' else K['sal2'])
    gx = x0 + w // 2; gap = int(12 * (1 - ease(k)))
    if kind == 'h':
        if gap > 0: rect(img, gx - gap // 2, y0, gap, h, K['cut'])
        for i in range(8):   # fibras cruzando rápido
            u = cl(k * 1.6 - i * 0.08)
            if u <= 0: continue
            y = y0 + 6 + i * (h - 12) / 7
            line(img, gx - 14, y, lerp(gx - 14, gx + 14, u), y + (4 if i % 2 else -4) * u, K['white'], 1)
        if k > 0.7: rect(img, gx - 9, y0, 18, h, K['sk2']); [rect(img, gx - 8, y0 + j, 16, 1, K['white']) for j in range(2, h, 5)]
    else:
        if gap > 0: rect(img, gx - gap // 2, y0, gap, h, K['cut'])
        cols = [K['mint'], K['f2'], K['b4'], K['leaf']]
        for i in range(18):
            a = i * 2.4; r = 26 * (1 - ease(k))
            x = gx + math.cos(a + t) * r; y = y0 + h / 2 + math.sin(a + t) * r * 1.3
            if y0 < y < y0 + h: disc(img, x, y, 2, cols[i % 4])
        if k > 0.85: sparkles(img, gx, y0 + h // 2, t, 16, 6, K['white'])
    return (x0 - 3, y0 - 3, x0 + w + 3, y0 + h + 3)

def big_switch(img, cx, cy, t, acc):
    """interruptor CICATRIZ / SALAMANDRA com a alavanca travada no meio"""
    w, h = 150, 92
    rect(img, cx - w // 2 - 1, cy - h // 2 - 1, w + 2, h + 2, K['ink']); rect(img, cx - w // 2, cy - h // 2, w, h, K['st0'])
    rect(img, cx - w // 2 + 3, cy - h // 2 + 3, w - 6, h - 6, K['st1'])
    draw_text(img, 'CICATRIZ', cx - tw('CICATRIZ', 2) // 2, cy - 40, K['white'], 2)
    draw_text(img, 'SALAMANDRA', cx - tw('SALAMANDRA', 2) // 2, cy + 27, acc, 2)
    rect(img, cx - 6, cy - 22, 12, 44, K['ink'])
    j = 2 * math.sin(t * 40) if int(t * 2) % 2 else 0   # tremida de quem força
    ang = -0.15 + 0.05 * math.sin(t * 9)
    ex, ey = cx + 30 * math.cos(ang), cy + 30 * math.sin(ang) + j
    line(img, cx, cy, ex, ey, K['ink'], 6); line(img, cx, cy, ex, ey, K['st2'], 4); disc(img, ex, ey, 5, K['cut'], K['ink'])
    disc(img, cx, cy, 4, K['st2'], K['ink'])
    return (cx - w // 2 - 2, cy - h // 2 - 2, cx + w // 2 + 2, cy + h // 2 + 2)

def flask(img, x, y, t, col):
    rect(img, x - 3, y - 26, 6, 10, K['ink']); rect(img, x - 2, y - 25, 4, 9, K['b4'])
    disc(img, x, y - 6, 11, K['ink']); disc(img, x, y - 6, 10, K['b4'])
    lv = 3 + math.sin(t * 3 + x) * 1
    m = (np.hypot(xx - x, yy - (y - 6)) < 9) & (yy > y - 6 - lv); img[m] = col
    if int(t * 4 + x) % 3 == 0: rect(img, x - 1, y - 30 - (t * 8 % 8), 2, 2, col)
    return (x - 12, y - 32, x + 12, y + 6)

def wall_clock(img, cx, cy, ang):
    disc(img, cx, cy, 14, K['ink']); disc(img, cx, cy, 12, K['white'])
    for k in range(12):
        a = k * math.tau / 12; rect(img, cx + math.cos(a) * 10, cy + math.sin(a) * 10, 1, 1, K['ink'])
    line(img, cx, cy, cx + math.cos(ang) * 9, cy + math.sin(ang) * 9, K['ink'], 1)
    line(img, cx, cy, cx + math.cos(ang / 12) * 6, cy + math.sin(ang / 12) * 6, K['cut'], 2)
    return (cx - 15, cy - 15, cx + 15, cy + 15)

def zoom_bubble(img, cx, cy, r, fn):
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['labg'])
    sub = img.copy(); fn(sub)
    m = np.hypot(xx - cx, yy - cy) < r; img[m] = sub[m]
    return (cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3)

def arm_outline(img, k, t, x0=150, y0=200):
    """silhueta pontilhada de um braço que nasce de novo"""
    pts = [(0, 0), (30, -6), (54, -4), (62, -10), (70, -6), (66, 2), (58, 6), (30, 8), (0, 10)]
    seq = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        n = int(math.hypot(bx - ax, by - ay) / 2)
        seq += [(lerp(ax, bx, i / max(1, n)), lerp(ay, by, i / max(1, n))) for i in range(n)]
    m = int(len(seq) * cl(k))
    for i, (x, y) in enumerate(seq[:m]):
        if i % 2 == 0: rect(img, x0 + x, y0 + y * 1.6, 2, 2, K['mint'] if (i + int(t * 10)) % 6 else K['white'])
    return (x0 - 2, y0 - 18, x0 + 74, y0 + 18)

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
        if u < tO:   # o regenerador: corte fecha com brilho, braço se desenha, salamandra e fígado
            tC = w('Corte'); tA = w('até'); tU = w('Um'); tE = w('E', 1)
            pose = E.keyp([(0, breathe(IDLE, t)), (1.2, breathe(IDLE, t)), (1.6, LOOKHAND), (tA - 0.2, LOOKHAND),
                           (tA + 0.3, pose_for('flex', 0.9, t)), (tU - 0.1, pose_for('flex', 1.0, t)), (tU + 0.3, breathe(IDLE, t)), (99, breathe(IDLE, t))], u)
            if u > tU + 0.3: pose = react(u, t, [tU + 0.4, tE + 0.2])
            inf, bb = put(img, regenerador, pose, 64); occ.append(bb)
            if 1.6 < u < tA:   # o corte no antebraço fecha com o brilho verde
                kc = cl((u - tC) / 0.9)
                def inner(sub):
                    rect(sub, 130, 180, 80, 40, K['sk1']); rect(sub, 130, 214, 80, 10, K['jak'])
                    for j in range(0, 40, 5): rect(sub, 130, 180 + j, 80, 1, K['sk2'])
                    if kc < 1: line(sub, 150, 196 - 2, lerp(190, 150, kc), lerp(204, 194, kc), K['cut'], 2)
                    if kc > 0: mint_glow(sub, 150, 194, 190, 204, kc, t)
                    if kc >= 1: sparkles(sub, 170, 199, t, 18, 8)
                occ.append(zoom_bubble(img, 172, 200, 34, inner))
                hx_, hy_ = J(inf, 'elL'); line(img, hx_ + 6, hy_, 138, 200, K['white'], 1)
            elif u >= tA and u < tU:   # braço que nasce de novo: contorno pontilhado
                occ.append(arm_outline(img, (u - tA - 0.2) / 1.2, t, 132, 204))
                if u > tA + 1.4: sparkles(img, 170, 204, t, 26, 8)
            elif u >= tU:   # um bicho já faz isso... e um órgão seu também
                k = ease(cl((u - tU) / 0.5))
                occ.append(salamander(img, 176, 250 - 26 * k, t, 0.8))
                if u > tE:
                    kl = eout(cl((u - tE) / 0.4))
                    occ.append(liver(img, 178, 172 + 8 * (1 - kl), 1.2 * max(0.2, kl)))
                    sparkles(img, 178, 172, t, 24, 8)
            wmood = 'wow'
        else:   # rebobina: o Remo normal, cobaia
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t) if k < 1.3 else pose_for('shrug', k, t), 90); occ.append(bb)
            occ.append(salamander(img, 182, 224, t, 0.6, smile=1.0))
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'salamandra':
        tSe = w('Se'); tAs = w('as'); tCom = w('com'); tO_ = w('osso'); tM = w('músculo'); tN = w('nervo')
        tEm = w('Em'); tSem = w('sem')
        if u < tSe:   # nadando no aquário
            x = 150 + 18 * math.sin(u * 0.8)
            occ.append(salamander(img, x, 214, t, 1.25))
        elif u < tCom:   # perde a pata (corte de câmera) e as células-coringa montam uma nova
            if u - tSe < 0.08: flash = 1
            kk = cl((u - tAs - 0.6) / (tCom - tAs - 0.6))
            front = 0.0 if u < tAs + 1.4 else 0.25 + 0.75 * ease(cl((u - tAs - 1.4) / max(0.5, tCom - tAs - 1.6)))
            occ.append(salamander(img, 150, 214, t, 1.25, front=front))
            sx = 150 + 1.25 * (-60 + 92 * 17 / 21); sy = 214 + 6 * 1.25
            if u < tAs + 0.2:   # o toco: contorno pontilhado de onde a pata estava
                for q in range(0, 16, 3): rect(img, sx + 2, sy + q, 2, 1, K['white'])
            else:
                stump_dots(img, sx, sy + 4, kk, t)
            wmood = 'wow' if u > tAs else 'ok'
        elif u < tEm:   # osso, músculo e nervo, um por vez
            n = 1 + (u >= tM) + (u >= tN)
            occ.append(leg_layers(img, n, t, acc))
        elif u < tSem:   # algumas semanas
            occ.append(salamander(img, 96, 228, t, 0.9))
            occ.append(calendar_flip(img, 130, 166, cl((u - tEm) / (tSem - tEm)), 'SEMANAS', acc, t))
        else:   # sem cicatriz: a lupa passa pela pata nova
            occ.append(salamander(img, 150, 214, t, 1.25))
            sx = 150 + 1.25 * (-60 + 92 * 17 / 21)
            k = ease(cl((u - tSem) / 1.6)); mx, my = lerp(sx - 30, sx + 6, k), 236
            occ.append(magnifier(img, mx, my))
            if k > 0.8: sparkles(img, sx + 4, 236, t, 16, 6, K['white'])
            wmood = 'wow'
    elif cena == 'verme':
        tEm = w('Em'); tC = w('cortou'); tP = w('pedacinhos'); tU = w('Um'); tR = w('refez'); tE = w('É')
        if u < tE:
            inf, bb = put(img, remo, react(u, t, [tEm + 0.3, tU + 0.2]) if u < tR else pose_for('lookup', u, t), 40); occ.append(bb)
            rect(img, 76, 222, 128, 14, K['ink']); rect(img, 78, 224, 124, 10, K['b4']); rect(img, 80, 225, 120, 2, K['white'])   # placa de vidro
            occ.append((74, 220, 206, 238))
            if u > tEm and u < tU:
                occ.append(panel(img, '1898', 98, 160, acc))
            if u < tU:
                cuts = u > tC
                occ.append(flatworm(img, 140, 214, t, 0.95, cuts=cuts))
                if cuts and u < tC + 0.3: flash = 1
            elif u < tR:   # um pedacinho brilha: 1/279
                occ.append(flatworm(img, 140, 214, t, 0.95, cuts=True, dim_except=3))
                px_ = 140 + (-50 + 100 * 3.5 / 8) * 0.95
                sparkles(img, px_, 214, t, 12, 6, K['leaf'])
                occ.append(panel(img, '1/279', 110, 176, acc))
            else:   # cresce até o verme inteiro com cabeça
                k = eout(cl((u - tR) / 1.2))
                bounce = 1 + 0.12 * math.sin(cl((u - tR - 1.2) / 0.6) * math.pi * 2) * (u > tR + 1.2) * (u < tR + 1.8)
                occ.append(flatworm(img, 140, 214, t, max(0.12, 0.95 * k * bounce), col=K['leaf'] if k < 1 else K['br2'], glow=k < 1))
        else:   # um farelo de você vira uma pessoa nova
            k = u - tE
            inf, bb = put(img, remo, react(u, t, [0.3]) if k < 2.0 else pose_for('recoil', k - 2.0, t), 50); occ.append(bb)
            rect(img, 76, 222, 128, 14, K['ink']); rect(img, 78, 224, 124, 10, K['b4']); occ.append((74, 220, 206, 238))
            if k < 1.2:
                disc(img, 150, 219, 2.5, K['sk1'], K['ink'])   # farelo
            else:
                g = eout(cl((k - 1.2) / 0.6))
                sp, bb2 = put(img, remo, pose_for('look', u, t) if k > 2.4 else pose_for('hop', 0, t), 150, ground=222, scale=max(0.06, 0.42 * g)); occ.append(bb2)
                if k < 2.4: sparkles(img, 150, 205, t, 16, 6, K['leaf'])
            wmood = 'wow' if k > 1.2 else 'ok'
    elif cena == 'figado':
        tQ = w('Quem'); tMe = w('metade'); tEm = w('em'); tMas = w('Mas'); tU = w('Um'); tB = w('braço'); tF = w('Fica')
        if u < tU:
            inf, bb = put(img, remo, react(u, t, [1.4, tMe + 0.1, w('oitenta') + 0.1]), 56); occ.append(bb)
            occ.append(body_outline(img, 170, 160))
            occ.append((106, 152, 234, 252))
            right = 1.0
            if u > tMe: right = 0.0 if u < tEm + 0.3 else 0.8 * ease(cl((u - tEm - 0.3) / 2.0))
            pulse = 1 + 0.06 * math.sin(t * 6) if u > tMas else 1
            liver(img, 172, 204, 1.5 * pulse, right, dotted=tMe < u < tEm + 2.5, t=t)
            if u < tMe + 0.25 and u > tMe: sparkles(img, 186, 202, t, 16, 6, K['white'])
            if u > tEm:
                f = 0.8 * ease(cl((u - tEm - 0.3) / 2.0))
                rect(img, 120, 232, 100, 8, K['ink']); rect(img, 121, 233, int(98 * f), 6, acc)
                rect(img, 121 + 78, 230, 1, 12, K['white'])
                if u < tMas: occ.append(panel(img, '6 SEMANAS', 122, 158, acc))
            if u > tMas:
                sparkles(img, 172, 200, t, 26, 8, acc)
                E.heart_icon(img, 160, 190, 4, K['st0'])
        else:   # dedo e braço não voltam: toco com cicatriz
            inf, bb = put(img, remo, pose_for('look', u, t) if u < tF else pose_for('shrug', u - tF, t), 60); occ.append(bb)
            occ.append(big_hand(img, 168, 212, t, missing=True, scar=u > tF, blink=u < tF))
            if u > tB and u < tF:   # contorno de braço que também não volta
                for q in range(0, 60, 3): rect(img, 140 + q, 254 - (q % 6 == 0), 1, 1, K['st1'])
            wmood = 'squint'
    elif cena == 'cicatriz':
        tF = w('fechar'); tA = w('A'); tPra = w('Pra'); tCi = w('Cientistas')
        if u < tPra:
            occ.append(skin_panel(img, 44, 176, 84, 74, 'h', cl((u - tF + 0.2) / 1.0), t))
            draw_text(img, 'H', 82, 254, K['white'], 2)
            if u > tA - 0.5:
                occ.append(skin_panel(img, 142, 176, 84, 74, 's', cl((u - tA - 0.6) / 2.0), t))
                draw_text(img, 'S', 180, 254, acc, 2)
            wmood = 'wow' if u > tA + 2.4 else 'ok'
        elif u < tCi:   # o interruptor travado no meio
            occ.append(big_switch(img, 140, 210, t, acc))
            wmood = 'squint'
        else:   # moléculas achadas, mas ninguém ligou num humano
            inf, bb = put(img, remo, react(u, t, [tCi + 0.6]), 54); occ.append(bb)
            rect(img, 120, 244, 110, 4, K['st1']); rect(img, 124, 248, 102, 14, K['st0']); occ.append((118, 242, 232, 262))
            for j, x in enumerate((150, 196)):
                kk = ease(cl((u - tCi - 0.6 - j * 0.4) / 0.4))
                if kk > 0: occ.append(flask(img, x, 244 - int(8 * (1 - kk)), t, K['mint']))
            if u > w('ninguém'): E.qmark(img, 168, 178, acc); occ.append((166, 176, 182, 194))
            wmood = 'squint' if u > w('ninguém') else 'ok'
    elif cena == 'placar':
        ts = [W('fígado', 'placar'), W('Corte', 'placar'), W('Braço', 'placar')]
        tV = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tV else 'look', u, t), 40); occ.append(bb)
        items = [('FÍGADO', 'ok'), ('CORTE RÁPIDO', 'x'), ('BRAÇO NOVO', 'x')]
        rect(img, 64, 160, 172, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 70, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 224, y + 7, K['leaf'])
                    elif who == 'meio': icon_meio(img, 224, y + 7, K['f2'])
                    else: icon_x(img, 224, y + 7, K['cut'])
        occ.append((62, 158, 238, 228))
        if t > tV: occ.append(liver(img, 150, 248, 0.7)); sparkles(img, 150, 248, t, 14, 6, K['mint'])
        wmood = 'ok' if t > tV else 'ok'
    elif cena == 'loop':
        tC = w('Cortou'); tEs = w('esperando'); tT = w('Três'); tA = w('A', 0)
        ang = 0.0
        if u > tEs: ang = (u - tEs) * (2 if u < tT else 20)
        occ.append(wall_clock(img, 214, 168, ang - math.pi / 2))
        occ.append(salamander(img, 212, 210, t, 0.42, smile=1.4 if u > tA else 0.8, flip=True) if False else (0, 0, 0, 0))
        # aquário pequeno na mesa
        rect(img, 186, 190, 46, 36, K['ink']); rect(img, 188, 192, 42, 33, K['lake'])
        rect(img, 188, 192, 42, 4, K['b4'])
        occ.append((184, 186, 234, 227))
        sal_bb = salamander(img, 208, 212, t, 0.32, smile=1.6 if u > tA else 0.6, flip=True)
        if u > tA: sparkles(img, 208, 206, t, 14, 6, K['mint'])
        if u < tC:
            pose = breathe(IDLE, t)
        elif u < tC + 1.0:
            pose = pose_for('recoil', u - tC, t)
        else:
            pose = mixp(LOOKHAND, dict(LOOKHAND, head=(0.32, 0.1 + 0.04 * math.sin(t * 2), 0)), 0.5)
            pose = breathe(pose, t)
        if u > tA: pose = dict(pose, head=(0.1, -0.5 * ease(cl((u - tA) / 0.4)), 0))
        inf, bb = put(img, remo, pose, 74); occ.append(bb)
        if u > tC:   # o dedo em zoom
            def inner(sub):
                big_hand(sub, 152, 214, t, missing=False, cut=u < tT, bandaid=u >= tT)
            occ.append(zoom_bubble(img, 150, 196, 26, inner))
            hx_, hy_ = J(inf, 'wrL'); line(img, hx_ + 4, hy_, 126, 200, K['white'], 1)
        if u > tT:   # barba crescendo
            hx_, hy_ = J(inf, 'head'); n = int(14 * cl((u - tT) / 2.0))
            rng = np.random.default_rng(2)
            for q in range(n): img[int(hy_ + 6 + rng.uniform(0, 4)), int(hx_ - 3 + rng.uniform(0, 9))] = K['ink']
            occ.append(panel(img, 'DIA 3', 104, 160, acc) if u < tA else None)
        wmood = 'squint' if u > tT else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
