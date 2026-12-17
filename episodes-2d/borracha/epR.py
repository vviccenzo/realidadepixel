"""E se você virasse borracha? — narração edge-tts + legenda com efeito de leitura.
python3 epR.py --frames 1,9.5   |   python3 epR.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
from remo import remo

# paleta: base de 22 cores + 2 verdes da selva (24 com o destaque)
E.COLS = list(E.COLS)
for nome, cor in (('g0', '#2f5a34'), ('g1', '#7fb84a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
ACCS = dict(hook='#ffb040', ch4='#c890ff', ch1='#ff6a9a', ch2='#7fe05a', ch3='#ffe04a', score='#ffd24a', joke='#ff6a4a')
CH = dict(gancho='hook', fruta='ch4', esticar='ch1', soco='ch2', choque='ch3', placar='score', loop='joke')
LUGAR = dict(gancho='roof', fruta='lab', esticar='lab', soco='jungle', choque='storm', placar='roofn', loop='roof')

S = ST
SEALS = {S['fruta']: '1 A FRUTA', S['esticar']: '2 ESTICAR', S['soco']: '3 O SOCO', S['choque']: '4 O CHOQUE'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'E SE VOCÊ VIRASSE', 'BORRACHA?', 'white'),
       (W('O', 'gancho') - 0.1, S['fruta'], 'COBAIA: REMO', None, 'acc'),
       (S['fruta'] + 1.2, W('Pra', 'fruta'), 'COMER DNA', 'NÃO MUDA NADA', 'acc'),
       (W('Pra', 'fruta'), W('Já', 'fruta'), 'VÍRUS ESVAZIADO', 'LEVA UM GENE', 'white'),
       (W('Já', 'fruta'), W('Mas', 'fruta'), 'JÁ EXISTE', 'REMÉDIO DE 2019', 'acc'),
       (W('Mas', 'fruta'), W('E', 'fruta'), '1 TIPO DE CÉLULA', 'DE ~30 TRILHÕES', 'acc'),
       (W('E', 'fruta'), W('Então', 'fruta'), 'BORRACHA: GENES', 'DE ÁRVORE', 'white'),
       (W('Então', 'fruta'), S['esticar'], 'A FRUTA SERIA', 'UM VÍRUS GIGANTE', 'acc'),
       (S['esticar'] + 1.2, W('E', 'esticar'), 'PELE MAIS ELÁSTICA', '15,8 CM', 'acc'),
       (W('E', 'esticar'), W('Só', 'esticar'), 'BRAÇO ATÉ 10 M?', '~17 VEZES MAIOR', 'white'),
       (W('Só', 'esticar'), W('Com', 'esticar'), 'NERVO FALHA', 'COM 6% A MAIS', 'acc'),
       (W('Com', 'esticar'), W('Pra', 'esticar'), 'COM ~15%', 'O SANGUE PARA', 'acc'),
       (W('Pra', 'esticar'), S['soco'], 'OSSO NÃO ESTICA', None, 'white'),
       (S['soco'] + 1.2, W('E', 'soco'), 'CAMALEÃO', 'LÍNGUA A 264 G', 'acc'),
       (W('E', 'soco'), W('Pra', 'soco'), 'E NO HUMANO?', 'TENDÃO: MOLA CURTA', 'white'),
       (W('Pra', 'soco'), S['choque'], 'PRECISARIA DE', 'TENDÕES DE METROS', 'acc'),
       (S['choque'] + 1.2, W('Mas', 'choque'), 'LUVA MAIS FORTE', '36.000 VOLTS', 'acc'),
       (W('Mas', 'choque'), W('E', 'choque', 1), 'RAIO: ~300 MILHÕES', 'DE VOLTS', 'acc'),
       (W('E', 'choque', 1), S['placar'], 'ÁGUA COM SAL', 'CONDUZ', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'NADA EM VOCÊ É BORRACHA', 'acc'),
       (S['loop'], W('A', 'loop'), 'SÓ UM ALONGAMENTO', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('Comer', 'fruta'), 0.2), (W('Já', 'fruta'), 0.5), (W('Mas', 'fruta'), 0.25), (W('Então', 'fruta'), 0.1), (S['esticar'], 0.5), (W('Só', 'esticar'), 0.2), (W('osso', 'esticar'), 0.08), (W('camaleão', 'soco'), 0.45),
                        (W('Pra', 'soco'), 0.15), (W('Mas', 'choque'), 0.05), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
BITE = P(armR=(1.2, 0.15, 2.5), head=(-0.4, 0, 0), chest=(-0.1, 0, 0))
REACH = P(armL=(1.45, 0.1, 0.2), chest=(0.1, 0.25, 0))
STRETCH_UP = P(armL=(3.0, 0.15, 0.2), armR=(3.0, 0.15, 0.2), head=(-0.3, 0, 0))

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def skyline(img, seed, col, wcol, base, hmin, hmax):
    rng = np.random.default_rng(seed); x = -4
    while x < AW:
        w = int(rng.integers(20, 44)); h = int(rng.integers(hmin, hmax)); top = base - h
        img[top:base, max(0, x):x + w] = K[col]
        for wy in range(top + 5, base - 6, 9):
            for wx in range(x + 4, x + w - 4, 7):
                if rng.random() < 0.35 and wx >= 0: img[wy:wy + 3, wx:wx + 2] = K[wcol]
        x += w + int(rng.integers(1, 6))
def build_roof():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (90, 'b0'), (170, 'b1')])
    disc(img, 214, 40, 13, K['f2']); disc(img, 220, 36, 12, K['ink'])
    rng = np.random.default_rng(2)
    for k in range(40): img[int(rng.uniform(0, 160)), int(rng.uniform(0, AW))] = K['white']
    skyline(img, 5, 'deep', 'f1', 236, 40, 120)
    skyline(img, 9, 'ink', 'f2', 250, 20, 60)
    floor(img, GROUND, 'st0', 'deep', 'ink'); rect(img, 0, GROUND, AW, 3, K['st1'])
    for x in range(0, AW, 22): rect(img, x, GROUND + 3, 1, 19, K['deep'])
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['purp']
    img[(yy % 26 == 0) & (yy < GROUND)] = K['deep']
    rect(img, 20, 52, 230, 4, K['br1'])   # prateleira com frascos (acima da zona de texto)
    for i, x in enumerate(range(30, 240, 26)):
        h = 10 + (i * 7) % 14; rect(img, x, 52 - h, 10, h, K['b3']); rect(img, x + 2, 52 - h + 4, 6, h - 5, K['haze'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    for k in range(11):   # fita métrica no chão: 0 a 10 m
        x = 40 + k * 20; rect(img, x, GROUND + 2, 1, 6 if k % 5 else 10, K['f2'])
    rect(img, 40, GROUND + 1, 200, 1, K['f2'])
    return img
def build_jungle():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'g0'), (120, 'deep'), (200, 'g0')])
    rng = np.random.default_rng(6)
    for k in range(9):   # troncos
        x = int(rng.uniform(0, AW)); w = int(rng.uniform(6, 14)); rect(img, x, 0, w, GROUND, K['br0']); rect(img, x, 0, 2, GROUND, K['br1'])
    for k in range(60):   # folhas
        x, y = rng.uniform(0, AW), rng.uniform(0, 200); disc(img, x, y, rng.uniform(4, 9), K['g1'] if k % 3 else K['g0'])
    rect(img, 150, 176, 120, 5, K['br1']); rect(img, 150, 181, 120, 2, K['br0'])   # galho do camaleão
    floor(img, GROUND, 'br0', 'g0', 'ink')
    return img
def build_storm():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (60, 'deep'), (150, 'purp'), (210, 'deep')])
    rng = np.random.default_rng(3)
    for k in range(14):   # nuvens pesadas
        disc(img, rng.uniform(-10, AW + 10), rng.uniform(10, 70), rng.uniform(16, 30), K['haze'] if k % 3 == 0 else K['purp'])
    img[(yy >= 230) & (yy < GROUND)] = K['g0']
    floor(img, GROUND, 'g0', 'deep', 'ink')
    return img
BG = dict(roof=build_roof(), roofn=build_roof(), lab=build_lab(), jungle=build_jungle(), storm=build_storm())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('roof', 'roofn'):
        for i in range(20):
            if int(t * 4 + i * 3) % 7 == 0: img[int(rng.uniform(0, 160)), int(rng.uniform(0, AW))] = K['f2']
    elif place == 'jungle':
        for k in range(10):   # folhas caindo
            x = (rng.uniform(0, AW) + 8 * math.sin(t + k)) % AW; y = (rng.uniform(0, AH) + t * rng.uniform(10, 24)) % GROUND
            rect(img, x, y, 2, 1, K['g1'])
    elif place == 'storm':
        for k in range(70):   # chuva
            x = (rng.uniform(0, AW) - t * 40) % AW; y = (rng.uniform(0, AH) + t * 260) % AH
            rect(img, x, y, 1, 4, K['b3'])
    elif place == 'lab':
        if int(t * 2) % 2: rect(img, 30, 51, 10, 1, K['b4'])

# ---------------- objetos e efeitos ----------------
def fruit(img, x, y, left=1.0):
    r = 5 * left + 1
    disc(img, x, y, r, K['purp'], K['ink'])
    for a in range(0, 360, 90):   # espirais
        ang = math.radians(a + 20); rect(img, x + math.cos(ang) * r * 0.5, y + math.sin(ang) * r * 0.5, 1, 1, K['f2'])
    rect(img, x, y - r - 3, 1, 3, K['br1']); rect(img, x + 1, y - r - 3, 3, 1, K['g1'])

def rubber_arm(img, a, b, t, wob=3.0, pale=0.0, nerve=None, bone=None):
    """braço esticado de a até b: manga preta ondulando, mão na ponta"""
    ax, ay = a; bx, by = b
    n = max(2, int(math.hypot(bx - ax, by - ay) / 4))
    pts = []
    for i in range(n + 1):
        k = i / n; nx, ny = -(by - ay), (bx - ax); L = max(1e-3, math.hypot(nx, ny))
        off = wob * math.sin(k * math.pi) * math.sin(k * 9 - t * 14)
        pts.append((lerp(ax, bx, k) + nx / L * off, lerp(ay, by, k) + ny / L * off))
    sleeve = K['st1'] if pale > 0.5 else K['deep']
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): line(img, x0, y0, x1, y1, K['ink'], 5)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): line(img, x0, y0, x1, y1, sleeve, 3)
    if nerve is not None:   # nervo amarelo; vermelho piscando quando passa do limite
        col = K['f0'] if (nerve and int(t * 8) % 2) else K['f2']
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]): line(img, x0, y0, x1, y1, col, 1)
    if bone is not None:   # osso que não acompanha: fica no começo e racha
        k = min(1.0, 26 / max(1, math.hypot(bx - ax, by - ay)))
        ex, ey = lerp(ax, bx, k), lerp(ay, by, k)
        line(img, ax, ay, ex, ey, K['white'], 3)
        if bone: line(img, ex - 3, ey - 4, ex + 2, ey + 4, K['f0'], 1)
    disc(img, bx, by, 4, K['sk1'], K['ink'])
    return (min(ax, bx) - 6, min(ay, by) - 8, max(ax, bx) + 6, max(ay, by) + 8)

def chameleon(img, x, y, t, tongue=0.0, tx=None):
    """camaleão 2D no galho; tongue de 0 a 1 = língua esticada até tx"""
    body = (((xx - x) / 16.0) ** 2 + ((yy - y) / 9.0) ** 2) <= 1
    img[body] = K['g1']
    img[body & (yy > y + 3)] = K['g0']
    for k in range(8):   # rabo enrolado
        a = k * 0.8; r = 8 - k * 0.8
        disc(img, x + 16 + 6 + math.cos(a) * r, y + 2 + math.sin(a) * r, 1.6, K['g0'])
    disc(img, x - 11, y - 3, 4, K['g1'], K['ink']); disc(img, x - 12, y - 3, 1.5, K['ink'])   # olho
    for lx in (x - 8, x + 6): rect(img, lx, y + 7, 2, 6, K['g0'])
    if tongue > 0 and tx is not None:
        ex = lerp(x - 14, tx, tongue)
        line(img, x - 14, y + 1, ex, y + 1, K['f0'], 2); disc(img, ex, y + 1, 2.5, K['f0'])
    return (x - 18, y - 10, x + 30, y + 14)

def glove(img, x, y):
    rect(img, x - 8, y - 4, 16, 18, K['f1']); rect(img, x - 8, y - 4, 16, 2, K['f2'])
    for i in range(4): rect(img, x - 8 + i * 4, y - 12, 3, 9, K['f1'])
    rect(img, x + 8, y + 2, 5, 3, K['f1']); rect(img, x - 9, y + 14, 18, 4, K['ink'])
    return (x - 10, y - 13, x + 14, y + 18)

def bolt(img, x, y0, y1, t, col):
    rng = np.random.default_rng(int(t * 15)); px_, py = x, y0
    while py < y1:
        nx, ny = px_ + rng.uniform(-10, 10), py + rng.uniform(10, 22)
        line(img, px_, py, nx, min(ny, y1), K['white'], 3); line(img, px_, py, nx, min(ny, y1), col, 1)
        px_, py = nx, ny

def vbar(img, x, y_base, h, w, col, lbl, val):
    rect(img, x - 1, y_base - h - 1, w + 2, h + 2, K['ink']); rect(img, x, y_base - h, w, h, col)
    draw_text(img, lbl, x + w // 2 - tw(lbl, 2) // 2, y_base + 4, K['white'], 2)

def icon_cham(img, x, y):
    disc(img, x, y, 6, K['g1'], K['ink']); disc(img, x - 4, y - 2, 2, K['white']); rect(img, x - 5, y - 2, 1, 1, K['ink'])
def icon_x(img, x, y, col):
    line(img, x - 5, y - 5, x + 5, y + 5, col, 3); line(img, x + 5, y - 5, x - 5, y + 5, col, 3)

# ---------------- quadro ----------------
def dna(img, x, y, t, L=60, broken=0.0, col=None):
    """dupla hélice deitada; broken>0 quebra em pedaços que se espalham"""
    col = col if col is not None else K['f1']
    rng = np.random.default_rng(3)
    for i in range(0, L, 2):
        piece = i // 8; off = rng.uniform(-1, 1, 2) * 26 * broken; gap = piece * 3 * broken
        ph = i * 0.25 + t * 3; a = math.sin(ph) * 6
        px_ = x + i + gap + off[0]; py = y + off[1] + 4 * broken * math.sin(t * 2 + piece)
        if abs(a) < 5 and i % 4 == 0: rect(img, px_, py - abs(a), 1, 2 * abs(a), K['st2'])
        rect(img, px_, py + a - 1, 2, 2, col); rect(img, px_, py - a - 1, 2, 2, K['b3'])
    return (x - 30, y - 34, x + L + 40, y + 34)

def virus(img, x, y, t, r=10, gene=True):
    """cápsula de vírus genérica: hexágono com espinhos, gene colorido dentro"""
    for k in range(6):
        a = k * math.tau / 6 + t * 0.6
        line(img, x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 5), y + math.sin(a) * (r + 5), K['st2'], 1)
        disc(img, x + math.cos(a) * (r + 5), y + math.sin(a) * (r + 5), 1.5, K['st2'])
    disc(img, x, y, r + 1, K['ink']); disc(img, x, y, r, K['purp'])
    if gene:
        for i in range(-5, 6, 2): rect(img, x + i, y + 2 * math.sin(i + t * 6), 2, 2, ep.ACC)
    return (x - r - 7, y - r - 7, x + r + 7, y + r + 7)

def cell(img, x, y, r, lit=0.0):
    disc(img, x, y, r + 1, K['ink']); disc(img, x, y, r, K['sk2'])
    disc(img, x + r * 0.15, y - r * 0.1, r * 0.4, ep.ACC if lit > 0.5 else K['sk0'])

def latex_tree(img, x, t):
    """seringueira: tronco com corte em espiral pingando látex branco num copinho"""
    rect(img, x - 1, 160, 22, GROUND - 160, K['ink']); rect(img, x, 160, 20, GROUND - 160, K['br1'])
    rect(img, x + 3, 160, 4, GROUND - 160, K['br2'])
    for k in range(4): line(img, x, 190 + k * 6, x + 20, 184 + k * 6, K['white'], 1)
    for k in range(3): disc(img, x + lerp(-26, 46, k / 2), 170 - 5 * (k % 2), 16, K['g0'])
    for k in range(3): disc(img, x + lerp(-22, 42, k / 2), 166 - 5 * (k % 2), 10, K['g1'])
    a = (t * 1.2) % 1.0; rect(img, x + 20, 210 + a * 12, 2, 2, K['white'])
    rect(img, x + 16, 224, 10, 8, K['st1']); rect(img, x + 17, 226, 8, 5, K['white'])
    return (x - 44, 150, x + 64, GROUND)

def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    place = LUGAR[cena]; ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'
    if cena == 'gancho':
        x = 70
        if u < 1.2:   # come a fruta
            k = ease(cl(u / 0.4)); inf, bb = put(img, remo, mixp(breathe(IDLE, t), BITE, k), x); occ.append(bb)
            fruit(img, (bb[0] + bb[2]) / 2 + 5, bb[1] + 22, 1 - cl((u - 0.5) / 0.6))
        else:
            if u < 1.35: flash = 1
            tl = W('levar', 'gancho') - t0
            if u < tl:   # braço estica até a borda e volta
                k = cl((u - 1.3) / 0.7); back = cl((u - 3.0) / 0.4)
                inf, bb = put(img, remo, REACH, x); occ.append(bb)
                ax, ay = inf['wrL']; ay += 15; reach = lerp(0, 160, ease(k)) * (1 - eout(back))
                if reach > 4: occ.append(rubber_arm(img, (ax, ay), (ax + reach, ay - 6 * math.sin(k * 3)), t))
                wmood = 'wow'
            else:   # leva um soco e amassa como borracha
                k = u - tl; sq = 1.0 - 0.35 * math.exp(-k * 3) * abs(math.cos(k * 14)) if k > 0.4 else 1.0
                p = pose_for('look', u, t) if u > W('O', 'gancho') - t0 + 0.6 else breathe(IDLE, t)
                inf, bb = put(img, remo, p, x, sq=sq); occ.append(bb)
                fx = lerp(250, bb[2] + 6, ease(cl(k / 0.4)))
                if k < 1.0: disc(img, fx, bb[1] + 30, 7, K['sk1'], K['ink'])
                if u > W('testar', 'gancho') - t0: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
        if u < 1.6: wmood = 'wow'
    elif cena == 'fruta':
        x = 40; tP = W('Pra', 'fruta') - t0; tJ = W('Já', 'fruta') - t0; tM = W('Mas', 'fruta') - t0
        tE = W('E', 'fruta') - t0; tN = W('Então', 'fruta') - t0
        if u < tP:   # a fruta cai no estômago e o DNA dela se quebra
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
            disc(img, 180, 204, 40, K['ink']); disc(img, 180, 204, 38, K['sk0']); disc(img, 180, 204, 33, K['b0'])
            rect(img, 168, 160, 10, 10, K['ink']); rect(img, 170, 160, 6, 12, K['sk0'])   # esôfago
            fy = lerp(150, 204, ease(cl((u - 0.8) / 1.0))); fr = 12 * (1 - cl((u - 3.0) / 0.5))
            if fr > 1:
                disc(img, 180, fy, fr, K['purp'], K['ink'])
                for a in range(0, 360, 60): rect(img, 180 + math.cos(math.radians(a + t * 90)) * fr * 0.55, fy + math.sin(math.radians(a + t * 90)) * fr * 0.55, 2, 2, K['f2'])
                rect(img, 179, fy - fr - 4, 2, 4, K['br1']); rect(img, 181, fy - fr - 4, 4, 2, K['g1'])
            k = cl((u - 3.4) / 2.2)
            if u > 3.0: dna(img, 152, 204, t, 56, ease(k), acc)
            occ.append((138, 158, 222, 242))
        elif u < tM:   # o vírus esvaziado leva um gene até a célula
            k = u - tP
            inf, bb = put(img, remo, pose_for('look', u, t) if k < 3.5 else react(u, t, tJ + 0.3), x); occ.append(bb)
            cell(img, 196, 206, 26, lit=ease(cl((k - 2.4) / 0.8)))
            f = ease(cl(k / 2.4)); vx = lerp(110, 190, f); vy = 200 - 20 * math.sin(math.pi * f)
            if k < 2.6: occ.append(virus(img, vx, vy, t, 8))
            else:
                rng = np.random.default_rng(int(t * 8))
                for j in range(6): rect(img, 196 + rng.uniform(-24, 24), 206 + rng.uniform(-24, 24), 1, 1, acc)
            if u > tJ: occ.append(panel(img, '2019', 172, 244, acc))
            occ.append((166, 176, 226, 236))
        elif u < tE:   # o corpo tem ~30 trilhões de células; o remédio chega a um tipo
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
            n = int(1 + 90 * ease(cl((u - tM) / 2.5)))
            for i in range(n):
                cx_, cy_ = 120 + (i % 10) * 12, 168 + (i // 10) * 9
                lit = i in (13, 14, 23, 24)
                disc(img, cx_, cy_, 3, acc if lit else K['sk1'])
            occ.append((116, 162, 242, 252))
        elif u < tN:   # a borracha vem de genes de árvore
            inf, bb = put(img, remo, pose_for('shrug', u, t) if u > tE + 2.5 else pose_for('look', u, t), x); occ.append(bb)
            occ.append(latex_tree(img, 160, t))
        else:   # a fruta teria que ser um vírus que reescreve o corpo todo
            k = u - tN
            inf, bb = put(img, remo, pose_for('recoil', k, t) if k > 1.4 else pose_for('look', u, t), 60); occ.append(bb)
            vx = lerp(240, bb[2] + 30, ease(cl(k / 1.4)))
            occ.append(virus(img, vx, 180, t, 18))
            if k > 1.4:   # o corpo inteiro acende, célula por célula
                rng = np.random.default_rng(int(t * 10))
                for j in range(int(30 * cl((k - 1.4) / 1.5))):
                    rect(img, rng.uniform(bb[0], bb[2]), rng.uniform(bb[1], bb[3]), 2, 2, acc)
                wmood = 'wow'
    elif cena == 'esticar':
        x = 40; tE = W('E', 'esticar') - t0; tS = W('Só', 'esticar') - t0; tC = W('Com', 'esticar') - t0; tP = W('Pra', 'esticar') - t0
        if u < tE:   # a pele mais elástica: placa de pele esticada com régua
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
            k = ease(cl((u - 1.4) / 1.6)); w = int(20 + 60 * k)
            rect(img, 150, 170, w, 26, K['sk2']); rect(img, 150, 170, w, 2, K['sk1']); rect(img, 150, 194, w, 2, K['sk0'])
            for j in range(w // 10 + 1): rect(img, 150 + j * 10, 200, 1, 4, K['white'])
            s = '15,8 CM'; draw_text(img, s, 150 + w // 2 - tw(s, 2) // 2, 208, acc, 2); occ.append((148, 168, 232, 222))
        else:
            inf, bb = put(img, remo, REACH if u < tP + 1.2 else pose_for('recoil', u - tP - 1.2, t), x); occ.append(bb)
            ax, ay = inf['wrL']; ay += 15
            k = ease(cl((u - tE - 0.8) / 2.5)); snap = cl((u - tP - 0.9) / 0.35)
            reach = lerp(4, 200, k) * (1 - eout(snap))
            if reach > 5:
                occ.append(rubber_arm(img, (ax, ay), (min(AW - 12, ax + reach), ay), t, wob=2.0,
                                      pale=1.0 if u > tC else 0.0,
                                      nerve=(u > tS + 0.8) if u > tS else None,
                                      bone=(u > tP + 0.4) if u > tP else None))
            n = 1 + 16 * k * (1 - snap)
            if u > tE + 0.8 and snap < 1:
                s = f'X{int(round(n))}'; rect(img, 150, 226, 60, 18, K['ink']); draw_text(img, s, 180 - tw(s, 2) // 2, 229, acc, 2)
                occ.append((150, 226, 210, 244))
            wmood = 'squint' if u > tS else 'wow'
    elif cena == 'soco':
        tE = W('E', 'soco') - t0; tP = W('Pra', 'soco') - t0
        cy = 168; cx = 210
        cyc = (u % 2.2) / 2.2   # língua: dispara rápido, volta devagar
        tg = (1 - (cyc - 0.08) / 0.3) if 0.08 < cyc < 0.38 else (cyc / 0.08 if cyc <= 0.08 else 0.0)
        if u < tE + 0.5:
            occ.append(chameleon(img, cx, cy, t, cl(tg), 120))
            if cyc > 0.3 or cyc < 0.02: disc(img, 120 + 2 * math.sin(t * 20), cy + 1 + 2 * math.cos(t * 17), 1.5, K['ink'])   # mosca
            inf, bb = put(img, remo, pose_for('look', u, t), 56); occ.append(bb)
            n = int(264 * cl((u - 1.6) / 1.4)); s = f'{n} G'
            if u > 1.6: rect(img, 150, 226, 70, 18, K['ink']); draw_text(img, s, 185 - tw(s, 2) // 2, 229, acc, 2); occ.append((150, 226, 220, 244))
            wmood = 'wow'
        elif u < tP:   # corre no lugar: mola no calcanhar
            inf, bb = put(img, remo, pose_for('walk', u * 1.4, t), 110); occ.append(bb)
            for side in ('anL', 'anR'):
                hx_, hy = inf[side]; comp = 0.5 + 0.5 * math.sin(t * 16 + (0 if side == 'anL' else math.pi))
                for j in range(4):
                    y0 = hy - 2 - j * (2 + 2 * comp); line(img, hx_ - 4, y0, hx_ + 1, y0 - 1 - comp, acc, 1)
            occ.append(chameleon(img, cx + 30, cy, t, 0.0))
        else:   # tenta o soco elástico: o braço vai e volta, sem força
            k = u - tP; fase = (k % 1.6) / 1.6
            inf, bb = put(img, remo, REACH if fase < 0.6 else pose_for('strain', k, t), 56); occ.append(bb)
            ax, ay = inf['wrL']; ay += 15; reach = 90 * math.sin(math.pi * cl(fase / 0.6))
            if reach > 4: occ.append(rubber_arm(img, (ax, ay), (ax + reach, ay + 4 * math.sin(t * 9)), t, wob=5))
            occ.append(chameleon(img, cx + 30, cy, t, 0.0))
            wmood = 'squint'
    elif cena == 'choque':
        tM = W('Mas', 'choque') - t0; tE = W('E', 'choque', 1) - t0
        if u < tM:
            occ.append(glove(img, 182, 200))
            h = int(50 * ease(cl((u - 1.4) / 1.5)))
            vbar(img, 214, 236, max(1, h), 14, acc, 'LUVA', '36 MIL V')
            occ.append((205, 170, 240, 254))
            inf, bb = put(img, remo, pose_for('look', u, t), 70); occ.append(bb)
        elif u < tE:
            k = u - tM; strike = (k % 1.6) < 0.25
            occ.append(glove(img, 182, 200))
            if strike:
                bolt(img, 184, 0, 188, t, acc); flash = 1 if (k % 1.6) < 0.06 else 0
            vbar(img, 214, 236, 50, 14, K['b3'], 'LUVA', '36 MIL V')
            line(img, 200, 236, 200, 236 - int(130 * ease(cl(k / 1.0))), acc, 6)   # barra do raio sai da tela
            inf, bb = put(img, remo, pose_for('recoil', k, t) if strike else breathe(IDLE, t), 70); occ.append(bb)
            occ.append((176, 100, 240, 254)); wmood = 'squint'
        else:   # o corpo conduz: gotas de água salgada acendem
            inf, bb = put(img, remo, pose_for('strain', u, t), 110); occ.append(bb)
            rng = np.random.default_rng(int(t * 6))
            for j in range(12):
                gx, gy = rng.uniform(bb[0] + 4, bb[2] - 4), rng.uniform(bb[1] + 20, bb[3] - 10); disc(img, gx, gy, 1.5, K['b4'])
            for j in range(3):
                zx = bb[0] - 10 + rng.uniform(0, bb[2] - bb[0] + 20); line(img, zx, bb[1] + 10, zx + rng.uniform(-6, 6), bb[1] + 30, acc, 1)
            wmood = 'squint'
    elif cena == 'placar':
        ts = [W('fruta', 'placar'), W('Esticar', 'placar'), W('Soco', 'placar'), W('Aguentar', 'placar')]
        inf, bb = put(img, remo, pose_for('shrug' if t > W('Remo', 'placar') else 'look', u, t), 46); occ.append(bb)
        items = [('FRUTA', 'x'), ('ESTICAR', 'x'), ('SOCO', 'c'), ('RAIO', 'x')]
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 74, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'c': icon_cham(img, 212, y + 7)
                    else: icon_x(img, 212, y + 7, K['f0'])
        occ.append((72, 162, 222, 242))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        ph = 0.5 + 0.5 * math.sin(u * 2.4)
        p = mixp(breathe(IDLE, t), STRETCH_UP, ph)
        inf, bb = put(img, remo, p, 120, sq=1.0 + 0.04 * ph); occ.append(bb)
        if t > DURATION - 0.6: flash = 1
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

eout = ep.eout if hasattr(ep, 'eout') else (lambda x: 1 - (1 - x) ** 2)

def panel(img, s, x, y, col, sc=2):
    w = tw(s, sc) + 10; h = 7 * sc + 6
    rect(img, x - 1, y - 1, w + 2, h + 2, K['white']); rect(img, x, y, w, h, K['ink'])
    draw_text(img, s, x + 5, y + 3, col, sc)
    return (x - 1, y - 1, x + w + 1, y + h + 1)

def react(u, t, ta):
    """olha e aponta quando aparece o número"""
    if 0 <= u - ta < 1.2: return mixp(pose_for('look', u, t), REACH, ease(cl((u - ta) / 0.3)) * (1 - ease(cl((u - ta - 0.9) / 0.3))))
    return pose_for('look', u, t)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
