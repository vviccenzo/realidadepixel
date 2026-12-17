"""Casa voando com balões? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: sobrado estreito azul-petróleo com telhado laranja-tijolo e janela redonda (sem varanda, sem chaminé torta,
sem cores pastéis); balões em 5 cores foscas com reflexo de 2 px; Remo de colete cáqui e boné cinza; vira-lata marrom.
python3 ep_casa.py --frames 1,9.5   |   python3 ep_casa.py A END tag"""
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
for nome, cor in (('bR', '#ff5a5a'), ('bY', '#ffd34d'), ('bG', '#4dffb8'), ('bB', '#4da3ff'), ('bP', '#c77dff'), ('teal', '#1f6f78'), ('roof', '#c8502e'),
                  ('sky', '#7ec8ff'), ('dusk', '#ffb37a'), ('grass', '#4e8a4a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('caqui', ['#46282e', '#6a4232', '#a89060' if False else '#946244', '#e8c27e'])
aliens._m('bone', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
import rig
from rig import V, sd_box, sd_ell, sd_capsule
BCOL = ['bR', 'bY', 'bG', 'bB', 'bP']

def remo_bone(P):
    """o Remo de colete cáqui e boné cinza"""
    out, J_ = remo(P)
    hc, Rh, Rch, ch = J_['head'], J_['Rhd'], J_['Rch'], J_['chest']
    ex = [('caqui', lambda p, c=ch + Rch @ V(0, -1.0, 0.2): sd_box(p, c, (13.0, 10.2, 7.5), 5.6, Rch))]
    for (x, y) in ((-6.0, 2.5), (6.0, 2.5), (-6.0, -6.0), (6.0, -6.0)):
        ex.append(('caqui', lambda p, c=ch + Rch @ V(x, y, 7.6): sd_box(p, c, (3.0, 2.6, 0.9), 0.6, Rch)))
    ex.append(('bone', lambda p, c=hc + Rh @ V(0, 5.6, -0.6): np.maximum(sd_ell(p, c, V(7.6, 5.2, 7.8), Rh), -sd_ell(p, c + Rh @ V(0, -5.0, 0), V(9, 5.0, 9), Rh))))
    ex.append(('bone', lambda p, c=hc + Rh @ V(0, 5.2, 8.6): sd_box(p, c, (5.2, 0.6, 3.6), 0.5, Rh)))   # aba
    return out + ex, J_

ACCS = dict(hook='#ff5a5a', ch1='#4da3ff', ch2='#4dffb8', ch3='#ffd34d', ch4='#c77dff', score='#ffd34d', joke='#ff5a5a')
CH = dict(gancho='hook', feito='ch1', balao='ch2', helio='ch3', festa='ch4', placar='score', loop='joke')
LUGAR = dict(gancho='town', feito='desert', balao='field', helio='lab', festa='lab2', placar='lab', loop='yard')
S = ST
SEALS = {S['feito']: '1 FEITO', S['balao']: '2 BALÃO', S['helio']: '3 HÉLIO', S['festa']: '4 FESTA'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'CASA VOANDO', 'COM BALÕES?', 'white'),
       (W('O', 'gancho') - 0.1, S['feito'], 'COBAIA: REMO', None, 'acc'),
       (S['feito'] + 1.2, W('E', 'feito', 1), '2011: 300 BALÕES', 'CASINHA 5 X 5 M', 'acc'),
       (W('E', 'feito', 1), S['balao'], '3.000 METROS', '1 HORA NO AR', 'white'),
       (S['balao'] + 1.2, W('Juntos', 'balao'), 'CADA BALÃO', '2,4 METROS', 'acc'),
       (W('Juntos', 'balao'), S['helio'], 'CACHO = PRÉDIO', 'DE 10 ANDARES', 'white'),
       (W('Um', 'helio'), W('Cada', 'helio'), '1 L ERGUE 1 G', '1 T = 1 MILHÃO L', 'acc'),
       (W('Cada', 'helio'), S['festa'], '1 BALÃO GRANDE', '~7 QUILOS', 'white'),
       (S['festa'] + 1.2, W('Pra', 'festa'), 'BALÃO DE FESTA', '~14 GRAMAS', 'acc'),
       (W('Pra', 'festa'), S['placar'], '1 CARRO =', '70 MIL BALÕES', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'EM PARTE', 'SÓ CASINHA LEVE', 'acc'),
       (S['loop'], W('A', 'loop'), 'SUBIU A CASINHA', 'DO CACHORRO', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('Já', 'feito'), 0.75), (S['balao'], 0.6), (W('Uma', 'helio'), 0.25), (S['festa'], 0.15), (W('Veredito', 'placar'), 0.5)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
HOLDUP = P(armL=(2.5, 0.2, 0.3), armR=(0.3, 0.3, 0.5), head=(-0.35, 0.1, 0))
TUG = P(armL=(2.2, 0.2, 0.5), armR=(2.0, 0.3, 0.6), head=(-0.3, 0, 0), chest=(-0.1, 0, 0), legL=(0.3, 0.1, 0.3), legR=(-0.2, 0.1, 0.3))

# ---------------- objetos ----------------
def ell(img, cx, cy, rx, ry, col, ol=None):
    R = max(rx, ry) + 3
    x0, x1 = int(max(0, cx - R)), int(min(AW, cx + R)); y0, y1 = int(max(0, cy - R)), int(min(AH, cy + R))
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1]; dx, dy = X + 0.5 - cx, Y + 0.5 - cy
    if ol is not None: img[y0:y1, x0:x1][(dx / (rx + 1)) ** 2 + (dy / (ry + 1)) ** 2 <= 1] = ol
    img[y0:y1, x0:x1][(dx / max(rx, .5)) ** 2 + (dy / max(ry, .5)) ** 2 <= 1] = col

def balloon(img, x, y, r, col, sx=None, sy=None, t=0.0):
    """esfera fosca com reflexo de 2 px e barbante"""
    if sx is not None: line(img, x, y + r, sx, sy, K['st2'], 1)
    ell(img, x, y, r, r * 1.12, K[col] if isinstance(col, str) else col, K['ink'])
    if r >= 3: rect(img, x - r * 0.45, y - r * 0.5, 2, 2, K['white'])
    rect(img, x - 1, y + r * 1.12, 2, 2, K[col] if isinstance(col, str) else col)

def cluster(img, cx, cy, n, t, r=5, spread=1.0, anchor=None, popped=0, seed=1):
    """cacho de balões ao redor de (cx, cy); barbantes até o ponto de amarra"""
    rng = np.random.default_rng(seed)
    pts = []
    for i in range(n):
        a = rng.uniform(0, math.tau); d = math.sqrt(rng.uniform(0, 1)) * spread
        pts.append((cx + math.cos(a) * d * 30 + 1.5 * math.sin(t * 2 + i), cy + math.sin(a) * d * 16 + 1.2 * math.cos(t * 1.7 + i), BCOL[i % 5]))
    pts.sort(key=lambda p: p[1])
    if anchor:
        for i, (x, y, c) in enumerate(pts[::max(1, n // 8)]):
            line(img, x, y + r, anchor[0], anchor[1], K['st2'], 1)
    for i, (x, y, c) in enumerate(pts):
        if i < popped: continue
        balloon(img, x, y, r, c)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (int(min(xs) - r - 2), int(min(ys) - r - 2), int(max(xs) + r + 2), int(max(ys) + r + 3))

def house(img, x, gy, s=1.0, brick=False, cut=False):
    """sobrado estreito azul-petróleo, telhado laranja-tijolo, janela redonda, chaminé reta"""
    w, h = 44 * s, 56 * s
    x0, top = x - w / 2, gy - h
    wall = K['br2'] if brick else K['teal']
    rect(img, x0 - 1, top - 1, w + 2, h + 1, K['ink']); rect(img, x0, top, w, h, wall)
    if brick:
        for yy_ in range(int(top) + 2, int(gy), 4):
            for xx_ in range(int(x0) + ((yy_ // 4) % 2) * 3, int(x0 + w) - 2, 6): rect(img, xx_, yy_, 5, 1, K['br1'])
    if cut:   # corte: paredes finas, quase vazia
        rect(img, x0 + 2, top + 2, w - 4, h - 3, K['b0']); rect(img, x0 + 2, top + h / 2, w - 4, 1, K['st1'])
        rect(img, x0 + 6, gy - 8, 8, 7, K['br1'])
    for i in range(int(w / 2 + 6)):   # telhado
        rect(img, x0 - 4 + i, top - i * 0.8, w + 8 - 2 * i, 1, K['roof'] if i % 4 else K['f0'])
    rect(img, x0 + w * 0.7, top - 22 * s, 7 * s, 16 * s, K['br1']); rect(img, x0 + w * 0.7 - 1, top - 23 * s, 7 * s + 2, 2, K['ink'])   # chaminé reta
    if not cut:
        disc(img, x, top + 12 * s, 6 * s, K['ink']); disc(img, x, top + 12 * s, 5 * s, K['b4']); rect(img, x - 1, top + 8 * s, 2, 8 * s, K['ink'])
        rect(img, x0 + 6 * s, top + 28 * s, 10 * s, 9 * s, K['b4']); rect(img, x0 + w - 16 * s, top + 28 * s, 10 * s, 9 * s, K['b4'])
        rect(img, x - 5 * s, gy - 16 * s, 10 * s, 16 * s, K['br0'])
    return (int(x0 - 5), int(top - w / 2 - 6), int(x0 + w + 5), int(gy)), (x0 + w * 0.7 + 3 * s, top - 22 * s)

def doghouse(img, x, gy):
    rect(img, x - 15, gy - 20, 30, 20, K['br1']); rect(img, x - 16, gy - 21, 32, 1, K['ink'])
    for i in range(17): rect(img, x - 17 + i, gy - 20 - i * 0.7, 34 - 2 * i, 1, K['roof'])
    ell(img, x, gy - 7, 6, 7, K['ink'])
    return (x - 18, gy - 33, x + 18, gy), (x, gy - 32)

def dog(img, x, gy, t, bark):
    """vira-lata marrom sentado, olhando pra cima"""
    ell(img, x, gy - 8, 8, 7, K['br2'], K['ink']); ell(img, x + 6, gy - 16, 5, 5, K['br2'], K['ink'])
    rect(img, x + 3, gy - 22, 3, 4, K['br1']); rect(img, x + 8, gy - 21, 3, 4, K['br1'])
    rect(img, x + 8, gy - 17, 1, 1, K['ink']); rect(img, x + 10, gy - 14, 2, 1, K['ink'])
    line(img, x - 7, gy - 6, x - 12, gy - 10 + 2 * math.sin(t * 12), K['br2'], 2)
    if bark:
        draw_text(img, 'AU!', x + 12, gy - 34, K['white'], 2)
        return (x - 13, gy - 36, x + 12 + tw('AU!', 2) + 2, gy)
    return (x - 13, gy - 23, x + 12, gy)

def car(img, x, gy):
    rect(img, x - 1, gy - 15, 52, 10, K['ink']); rect(img, x, gy - 14, 50, 8, K['b2'])
    rect(img, x + 10, gy - 24, 28, 10, K['ink']); rect(img, x + 11, gy - 23, 26, 9, K['b2']); rect(img, x + 13, gy - 21, 10, 6, K['b4']); rect(img, x + 25, gy - 21, 10, 6, K['b4'])
    for wx in (x + 10, x + 40): disc(img, wx, gy - 4, 5, K['ink']); disc(img, wx, gy - 4, 2, K['st1'])
    return (x - 2, gy - 26, x + 52, gy)

def bottle(img, x, y):
    rect(img, x - 1, y - 1, 8, 14, K['ink']); rect(img, x, y, 6, 12, K['st2']); rect(img, x + 1, y - 3, 4, 3, K['st1']); rect(img, x + 1, y + 4, 4, 3, K['bY'])

def scale_lift(img, x, y, lifted, lbl, acc):
    """balança: o peso sobe quando o hélio ergue"""
    rect(img, x - 30, y + 30, 60, 6, K['st1']); rect(img, x - 34, y + 36, 68, 8, K['st0'])
    k = lifted
    rect(img, x - 5, y + 24 - 14 * k, 10, 6, K['st0']); rect(img, x - 4, y + 25 - 14 * k, 8, 1, K['st2'])
    line(img, x, y + 24 - 14 * k, x, y + 4 - 14 * k, K['st2'], 1)
    draw_text(img, lbl, x - tw(lbl, 2) // 2, y + 48, acc, 2)
    return (x - 36, y - 30, x + 36, y + 64)

def stamp(img, s, x, y, col, k):
    if k <= 0: return None
    w = tw(s, 2) + 12; h = 22; off = int(6 * (1 - eout(cl(k / 0.25))))
    rect(img, x - 2 - off, y - 2 - off, w + 4 + 2 * off, h + 4 + 2 * off, col); rect(img, x - off + 1, y - off + 1, w - 2 + 2 * off, h - 2 + 2 * off, K['ink'])
    draw_text(img, s, x + 6, y + 4, col, 2)
    return (x - 2 - off, y - 2 - off, x + w + 2 + off, y + h + 2 + off)

def pop(img, x, y, k):
    if 0 < k < 0.4:
        for i in range(8):
            a = i * math.tau / 8; r = 3 + k * 30
            rect(img, x + math.cos(a) * r, y + math.sin(a) * r, 2, 2, K['white'])

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def clouds(img, seed, n, y0, y1, col):
    rng = np.random.default_rng(seed)
    for k in range(n):
        x, y = rng.uniform(-20, AW + 20), rng.uniform(y0, y1)
        for j in range(4): disc(img, x + j * 8, y - (j % 2) * 3, 7, K[col])
def build_town():
    img = np.zeros((AH, AW, 3), np.uint8); bands(img, [(0, 'b1'), (150, 'sky'), (220, 'dusk')])
    clouds(img, 3, 6, 160, 200, 'white')
    rng = np.random.default_rng(5)
    for k in range(7):   # casinhas ao fundo
        x = k * 42 - 10; h = rng.uniform(20, 34); rect(img, x, 246 - h, 34, h, K['st1'])
        for i in range(19): rect(img, x - 2 + i, 246 - h - i * 0.6, 38 - 2 * i, 1, K['st0'])
    floor(img, GROUND, 'grass', 'br1', 'br0')
    return img
def build_desert():
    img = np.zeros((AH, AW, 3), np.uint8); bands(img, [(0, 'b1'), (150, 'sky'), (210, 'dusk')])
    img[yy >= 238 + 5 * np.sin(xx * 0.03)] = K['br2']
    floor(img, GROUND, 'sk1', 'br2', 'br1')
    rect(img, 0, GROUND + 4, AW, 8, K['br1'])   # pista de terra
    return img
def build_sky():
    img = np.zeros((AH, AW, 3), np.uint8); bands(img, [(0, 'b0'), (150, 'b2'), (240, 'sky')])
    return img
def build_field():
    img = np.zeros((AH, AW, 3), np.uint8); bands(img, [(0, 'b1'), (150, 'sky'), (220, 'dusk')])
    clouds(img, 7, 5, 160, 200, 'white')
    floor(img, GROUND, 'grass', 'br1', 'br0')
    return img
def build_lab(win=False):
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['deep']
    img[(yy % 26 == 0) & (yy < GROUND)] = K['purp']
    for x in (20, 34): rect(img, x, 206, 10, 56, K['st1']); rect(img, x + 2, 202, 6, 4, K['st0']); rect(img, x, 220, 10, 4, K['bY'])   # cilindros de hélio
    if win:
        rect(img, 212, 160, 56, 44, K['ink']); rect(img, 214, 162, 52, 40, K['sky'])
        rng = np.random.default_rng(2)
        for k in range(12): balloon(img, rng.uniform(218, 262), rng.uniform(166, 198), 3, BCOL[k % 5])
        rect(img, 239, 162, 2, 40, K['ink'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_yard():
    img = np.zeros((AH, AW, 3), np.uint8); bands(img, [(0, 'b1'), (150, 'sky'), (220, 'dusk')])
    clouds(img, 9, 4, 160, 190, 'white')
    for x in range(0, AW, 12): rect(img, x, 228, 8, 34, K['br2'])   # cerca do quintal
    rect(img, 0, 236, AW, 3, K['br1'])
    floor(img, GROUND, 'grass', 'br1', 'br0')
    return img
BG = dict(town=build_town(), desert=build_desert(), sky=build_sky(), field=build_field(), lab=build_lab(), lab2=build_lab(True), yard=build_yard())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('town', 'field', 'yard', 'desert'):
        for k in range(3):   # passarinhos
            x = (rng.uniform(0, AW) + t * 14) % (AW + 20) - 10; y = 160 + k * 14
            if place != 'desert': rect(img, x, y, 2, 1, K['ink']); rect(img, x + 2, y - (int(t * 6 + k) % 2), 2, 1, K['ink'])
    elif place in ('lab', 'lab2'):
        if int(t * 2) % 2: rect(img, 20, 202, 4, 2, K['bG'])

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
    if cena == 'gancho':
        tV = W('voando', 'gancho') - t0; tSe = W('Sem', 'gancho') - t0; tQ = W('Quantos', 'gancho') - t0; tO = W('O', 'gancho') - t0
        lift = 0
        if u > tV: lift = 10 * math.sin(math.pi * cl((u - tV) / 1.2))
        if tV + 1.1 < u < tV + 1.4: shake = 2
        bb_h, ch_pt = house(img, 180, GROUND - lift); occ.append(bb_h)
        n = int(30 * ease(cl(u / 1.6)))
        if n: occ.append(cluster(img, 180, 170 - lift * 0.5, n, t, 5, 1.0, anchor=ch_pt))
        if u > tQ: E.qmark(img, 222, 152, acc); occ.append((220, 150, 236, 168))
        if u < tO:
            pose = TUG if u < 1.6 or (tSe < u < tQ) else pose_for('lookup', u, t)
            inf, bb = put(img, remo_bone, pose, 70)
        else:
            if u - tO < 0.07: flash = 1
            inf, bb = put(img, remo_bone, breathe(IDLE, t), 80, yaw=0.15)
        occ.append(bb)
        wmood = 'wow' if tV < u < tV + 1.2 else 'ok'
    elif cena == 'feito':
        tT = W('trezentos', 'feito') - t0; tC = W('cinco', 'feito') - t0; tE = W('E', 'feito', 1) - t0; tTr = W('três', 'feito') - t0; tH = W('hora', 'feito') - t0
        if u < tE:   # 300 balões grandes numa casinha no deserto
            bb_h, ch_pt = house(img, 170, GROUND, 0.7); occ.append(bb_h)
            n = max(6, int(60 * ease(cl((u - tT) / 1.2)))) if u > tT else 6
            occ.append(cluster(img, 170, 178, n, t, 5, 1.2, anchor=(170, ch_pt[1] + 6), seed=2))
            cnt = int(300 * n / 60) if u > tT else 0
            if cnt: occ.append(panel(img, f'{cnt}', 214, 236, acc))
            if u > tC:   # régua 5 m x 5 m
                rect(img, 154, GROUND + 6, 32, 1, K['white']); rect(img, 154, GROUND + 3, 1, 7, K['white']); rect(img, 186, GROUND + 3, 1, 7, K['white'])
                draw_text(img, '5 M', 160, GROUND + 10, K['white'], 2) if False else None
            inf, bb = put(img, remo_bone, react(u, t, [tT + 0.2, tC + 0.2]), 64); occ.append(bb)
            wmood = 'wow' if u > tT else 'ok'
        else:   # subindo: nuvens descem, altímetro sobe
            img[:] = BG['sky']
            k = u - tE
            rng = np.random.default_rng(3)
            for i in range(7):
                y = (rng.uniform(150, 420) + k * 40) % 300 + 140; x = rng.uniform(0, AW)
                for j in range(4): disc(img, x + j * 8, y - (j % 2) * 3, 7, K['white'])
            bob = 2 * math.sin(t * 1.5)
            occ.append(cluster(img, 150, 178 + bob, 60, t, 5, 1.2, anchor=(150, 214 + bob), seed=2))
            bb_h, _ = house(img, 150, 250 + bob, 0.7); occ.append(bb_h)
            alt = int(3000 * eout(cl((u - tTr + 0.6) / 1.2))) if u > tTr - 0.6 else int(400 * cl(k / 2))
            rect(img, 40, 160, 8, 90, K['ink']); rect(img, 41, 161 + 88 * (1 - alt / 3000), 6, 88 * alt / 3000, acc)
            s_ = f'{alt:,} M'.replace(',', '.'); occ.append(panel(img, s_, 54, 238, acc)); occ.append((38, 158, 50, 252))
            if u > tH:   # ampulheta de 1 hora
                hx_, hy_ = 222, 180; f = cl((u - tH) / 1.5)
                for i in range(12): w_ = abs(6 - i); rect(img, hx_ - w_ - 1, hy_ + i * 2, 2 * w_ + 2, 2, K['ink']); rect(img, hx_ - w_, hy_ + i * 2, 2 * w_, 2, K['f2'] if (i < 6) == (f < 0.5) else K['b4'])
                draw_text(img, '1 H', hx_ - tw('1 H', 2) // 2, hy_ + 28, K['white'], 2)
                occ.append((hx_ - 20, hy_ - 2, hx_ + 20, hy_ + 44))
            if k < 0.1: flash = 1
            wmood = 'wow'
    elif cena == 'balao':
        tF = W('festa', 'balao') - t0; tJ = W('Juntos', 'balao') - t0; tD = W('dez', 'balao') - t0; tE = W('E', 'balao') - t0
        if u < tJ:   # um balão de 2,4 m ao lado de uma porta e do Remo
            rect(img, 40, GROUND - 84, 38, 84, K['ink']); rect(img, 42, GROUND - 82, 34, 82, K['br1']); disc(img, 70, GROUND - 40, 2, K['f2'])
            occ.append((38, GROUND - 86, 80, GROUND))
            inf, bb = put(img, remo_bone, react(u, t, [2.0]), 106); occ.append(bb)
            g = ease(cl((u - 1.0) / 1.2))
            r = 48 * g
            if r > 2:
                y = GROUND - 8 - r * 1.12
                balloon(img, 196, y, r, 'bB', 196, GROUND - 2)
                occ.append((int(196 - r - 2), int(y - r * 1.12 - 2), int(196 + r + 2), GROUND))
            if tF < u < tF + 1.4:   # o de festa, pequenininho
                balloon(img, 132, 214, 3, 'bR', 128, 230)
                if u > tF + 0.6: line(img, 126, 208, 138, 220, K['f0'], 2); line(img, 138, 208, 126, 220, K['f0'], 2)
                occ.append((122, 206, 140, 232))
        elif u < tE:   # o cacho tem a altura de um prédio de 10 andares
            rect(img, 168, 152, 50, GROUND - 152, K['st0'])
            for f in range(10):
                y = 154 + f * 11
                for wx in range(172, 214, 10): rect(img, wx, y + 2, 6, 6, K['b4'] if (f + wx) % 3 else K['f2'])
                rect(img, 168, y + 10, 50, 1, K['ink'])
            occ.append((166, 150, 220, GROUND))
            occ.append(cluster(img, 110, 184, 70, t, 6, 1.5, anchor=(110, GROUND - 22), seed=4))
            house(img, 110, GROUND, 0.5)
            line(img, 150, 152, 160, 152, K['white'], 1); line(img, 150, GROUND - 1, 160, GROUND - 1, K['white'], 1); line(img, 155, 152, 155, GROUND, K['white'], 1)
            if u > tD: occ.append(stamp(img, '10 ANDARES', 64, 236, acc, u - tD))
            wmood = 'wow'
        else:   # a casinha leve, em corte
            bb_h, _ = house(img, 150, GROUND, 1.3, cut=True); occ.append(bb_h)
            sc = ((u - tE) * 0.8) % 1.0; rect(img, 120, 190 + sc * 70, 60, 1, acc)
            occ.append(panel(img, 'PAREDE FINA', 72, 166 + 0, acc)) if False else None
            inf, bb = put(img, remo_bone, pose_for('look', u, t), 60); occ.append(bb)
            occ.append(cluster(img, 150, 162, 18, t, 4, 0.8, anchor=(150, 186), seed=5))
    elif cena == 'helio':
        tG = W('grama', 'helio') - t0; tP = W('Pra', 'helio') - t0; tM = W('milhão', 'helio') - t0; tC = W('Cada', 'helio') - t0
        tS7 = W('sete', 'helio', 1) - t0; tUm = W('Uma', 'helio') - t0; tMa = W('mais', 'helio') - t0; tPr = W('praticamente', 'helio') - t0
        if u < tP:   # 1 litro de hélio ergue 1 grama
            k = ease(cl((u - tG) / 0.6)) if u > tG else 0
            occ.append(scale_lift(img, 150, 196, k, '1 G', acc))
            balloon(img, 150, 172 - 14 * k, 8, 'bY', 150, 200 - 14 * k)
            inf, bb = put(img, remo_bone, pose_for('look', u, t), 70); occ.append(bb)
        elif u < tC:   # carro de 1 tonelada: 1 milhão de litros
            occ.append(car(img, 150, GROUND))
            n = int(60 * ease(cl((u - tP - 0.4) / 2.4)))
            for i in range(n): bottle(img, 64 + (i % 10) * 8, GROUND - 14 - (i // 10) * 14)
            occ.append((62, GROUND - 100, 144, GROUND))
            if u > tM: occ.append(panel(img, '1 MILHÃO L', 132, 172, acc))
        elif u < tUm:   # um balão grande ergue 7 kg
            k = ease(cl((u - tS7) / 0.8)) if u > tS7 else 0
            balloon(img, 150, 186 - 8 * k, 26, 'bG', 150, 236 - 8 * k)
            rect(img, 142, 236 - 8 * k, 16, 14, K['br1']); rect(img, 146, 232 - 8 * k, 8, 4, K['br0'])
            occ.append((122, 154, 178, 252))
            if u > tS7: occ.append(panel(img, '7 KG', 180, 228, acc))
            inf, bb = put(img, remo_bone, react(u, t, [tS7 + 0.2]), 64); occ.append(bb)
        else:   # casa de tijolo: o cacho estoura e ela nem se mexe
            bb_h, ch_pt = house(img, 150, GROUND + 3, 1.0, brick=True); occ.append(bb_h)
            popped = int(cl((u - tMa) / 1.5) * 20) if u > tMa else 0
            occ.append(cluster(img, 150, 170, 30, t, 5, 1.0, anchor=ch_pt, popped=popped, seed=6))
            if u > tMa:
                for j in range(3): pop(img, 130 + j * 20, 168 + (j % 2) * 8, ((u - tMa) * 1.2 + j * 0.33) % 1.2)
            if u > tPr: occ.append(stamp(img, 'IMPOSSÍVEL', 46, 236, K['f0'], u - tPr)); wmood = 'squint'
            inf, bb = put(img, remo_bone, pose_for('strain', u, t) if u < tPr else pose_for('shrug', u, t), 220, flip=True, scale=0.6); occ.append(bb)
    elif cena == 'festa':
        tC1 = W('catorze', 'festa', 1) - t0; tP = W('Pra', 'festa') - t0; tSe = W('setenta', 'festa') - t0; tE = W('E', 'festa', 1) - t0
        if u < tP:   # balão de festa de 30 cm ergue um clipe
            k = ease(cl((u - tC1) / 0.6)) if u > tC1 else 0
            occ.append(scale_lift(img, 130, 196, k, '14 G', acc))
            balloon(img, 130, 172 - 14 * k, 7, 'bP', 130, 200 - 14 * k)
            rect(img, 146, 162, 2, 20, K['white']); rect(img, 144, 162, 6, 1, K['white']); rect(img, 144, 181, 6, 1, K['white'])
            draw_text(img, '30 CM', 152, 166, K['white'], 2); occ.append((142, 160, 214, 184))
            inf, bb = put(img, remo_bone, pose_for('look', u, t), 60); occ.append(bb)
        elif u < tE:   # 70 mil balões de festa pra um carro
            occ.append(car(img, 110, GROUND))
            n = int(90 * ease(cl((u - tSe + 0.6) / 1.6))) if u > tSe - 0.6 else 10
            rng = np.random.default_rng(8)
            for i in range(n):
                x, y = rng.uniform(70, 170), rng.uniform(156, 226) + 1.2 * math.sin(t * 2 + i)
                balloon(img, x, y, 2.5, BCOL[i % 5])
            for i in range(0, n, 9): line(img, rng.uniform(80, 160), 228, 135, GROUND - 24, K['st2'], 1)
            occ.append((66, 152, 174, GROUND))
            cnt = int(70000 * n / 90) if u > tSe - 0.6 else 0
            occ.append(panel(img, f'{cnt:,}'.replace(',', '.'), 180, 236, acc))
            wmood = 'wow'
        else:   # casa de verdade: o contador nem para
            bb_h, _ = house(img, 190, GROUND + 3, 1.0, brick=True); occ.append(bb_h)
            occ.append(car(img, 60, GROUND))
            s_ = str(int(70000 + (t * 9137) % 900000)) if int(t * 4) % 3 else '???'
            occ.append(panel(img, s_, 60, 196, acc))
            wmood = 'squint'
    elif cena == 'placar':
        ts = [W('casa', 'placar'), W('Casa', 'placar'), W('Viagem', 'placar')]
        inf, bb = put(img, remo_bone, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('CASA LEVE', 'ok'), ('CASA TIJOLO', 'x'), ('VIAGEM LONGA', 'meio')]
        rect(img, 60, 158, 184, 64, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 64, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 233, y + 7, K['bG'])
                    elif who == 'meio': icon_meio(img, 233, y + 7, K['f2'])
                    else: icon_x(img, 233, y + 7, K['f0'])
        occ.append((58, 156, 246, 224))
        tV = W('Veredito', 'placar')
        if t > tV + 0.6: occ.append(stamp(img, 'EM PARTE', 104, 228, acc, t - tV - 0.6))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tS = W('subiu', 'loop') - t0; tVa = W('Vazia', 'loop') - t0; tA = W('A', 'loop') - t0
        bb_h, ch_pt = house(img, 120, GROUND); occ.append(bb_h)
        occ.append(cluster(img, 116, 168, 30, t, 5, 1.0, anchor=ch_pt, seed=7))
        lift = 60 * ease(cl((u - tS) / 1.6)) if u > tS else 0
        sway = 3 * math.sin(t * 2) * cl(lift / 20)
        bbd, top = doghouse(img, 214 + sway, GROUND - lift); occ.append(bbd)
        occ.append(cluster(img, 214 + sway, 170 - lift * 0.15, 8, t, 4, 0.6, anchor=top, seed=8))
        occ.append(dog(img, 196, GROUND, t, tVa < u < tVa + 0.8 or (u > tS + 0.4 and int(t * 2) % 3 == 0)))
        if u < tA: pose = pose_for('lookup', u, t) if u > tS else breathe(IDLE, t)
        else: pose = E.keyp([(0, breathe(IDLE, t)), (0.4, HOLDUP), (99, HOLDUP)], u - tA)
        inf, bb = put(img, remo_bone, pose, 46); occ.append(bb)
        if u > tA + 0.3:
            hx_, hy_ = J(inf, 'wrL'); balloon(img, hx_ + 2, hy_ - 22, 6, 'bR', hx_, hy_); occ.append((int(hx_) - 6, int(hy_) - 32, int(hx_) + 10, int(hy_)))
        wmood = 'wow' if u > tS else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, [o for o in occ if o], wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
