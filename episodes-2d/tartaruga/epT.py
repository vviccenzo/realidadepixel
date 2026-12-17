"""Dá pra virar uma tartaruga ninja de verdade? — episódio sem voz: a narração é legenda com efeito de leitura.
python3 epT.py --frames 1,9.5   |   python3 epT.py 0 END tag"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
import epsm as E
import ep, rig, poses, turtles
from remo import remo
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, keyp, mixp, wrap

# ---------------- paleta do episódio: 2 cores trocadas por verdes + 1 verde claro (23 + acento = 24) ----------------
COLS = list(E.COLS)
COLS[E.NAMES.index('sk0')] = '#2f5a34'
COLS[E.NAMES.index('haze')] = '#5e9a3e'
COLS.append('#a6d05a')
ep.BASE = COLS
for n, c in zip(E.NAMES + ['g2'], COLS): E.K[n] = hx(c)
E.K.update(g0=E.K['sk0'], g1=E.K['haze'])
ep.K.clear(); ep.K.update(E.K)
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
ACCS = dict(hook='#ffb040', ch1='#7fe05a', ch2='#ffb040', ch3='#5ad0ff', score='#ffd24a', joke='#ff6a4a')

# ---------------- tempo: tudo amarrado às palavras da legenda ----------------
WORDS = json.load(open(os.path.join(HERE, 'words.json')))
BOUNDS = json.load(open(os.path.join(HERE, 'bounds.json')))
DURATION = round(BOUNDS[-1][1] + 0.25, 2)
E.DURATION = DURATION
def W(word, k=0, after=0.0):
    """início da k-ésima palavra (a partir de `after`) igual a `word`, diferenciando
    maiúsculas: 'E' acha "E no humano?" e não o "e" de "costelas e coluna"."""
    n = 0
    for w in WORDS:
        if w['t0'] >= after and w['w'].strip('.,?:') == word:
            if n == k: return w['t0']
            n += 1
    raise KeyError(word)
CH = dict(roof='hook', sewer='ch1', bones='ch1', sea='ch3', roofn='score', beach='joke')
SC = [(a, b, p, CH[p]) for a, b, p in BOUNDS]
SC[-1] = (SC[-1][0], DURATION, SC[-1][2], SC[-1][3])
T = {p: a for a, b, p in BOUNDS}
SEALS = {T['sewer']: '1 A GOSMA', T['bones']: '2 O CASCO', T['sea']: '3 O MERGULHO'}

# legendas: blocos de até 5 palavras
def _chunks():
    out, cur = [], []
    def flush():
        if cur: out.append(list(cur)); cur.clear()
    for w in WORDS:
        txt = w['w'].upper()
        trial = ' '.join(x['txt'] for x in cur + [dict(txt=txt)])
        if cur and (len(wrap(trial, 2, E.SUBW)) > 2 or len(cur) >= 5): flush()
        cur.append(dict(txt=txt, t0=w['t0'], t1=w['t1']))
        if txt.endswith(('.', '?', ':')) or (txt.endswith('...') and len(cur) >= 2): flush()
    flush()
    res = []
    for k, c in enumerate(out):
        a = c[0]['t0'] - 0.05
        nxt = out[k + 1][0]['t0'] - 0.05 if k + 1 < len(out) else DURATION
        res.append((a, min(nxt, c[-1]['t1'] + 0.7), c))
    return res
E.CHUNKS = _chunks()

S_SEW, S_BON, S_SEA, S_SCO, S_BEA = T['sewer'], T['bones'], T['sea'], T['roofn'], T['beach']
LAB = [(0.0, W('O', 0, 3.0) - 0.1, 'DÁ PRA VIRAR TARTARUGA?', None, 'white'),
       (W('O', 0, 3.0) - 0.1, S_SEW, 'COBAIA: REMO', None, 'acc'),
       (S_SEW + 1.2, W('Você', 0, S_SEW) - 0.1, 'GOSMA MUTANTE', None, 'white'),
       (W('Você', 0, S_SEW) - 0.1, W('E', 0, S_SEW + 6), '~70 MUTAÇÕES', 'EM CADA PESSOA', 'acc'),
       (W('E', 0, S_SEW + 6), W('Mutação', 0, S_SEW), 'E NO HUMANO?', 'ZERO CASCOS', 'white'),
       (W('Mutação', 0, S_SEW), W('E', 1, S_SEW), 'SORTEIO, NÃO PODER', None, 'acc'),
       (W('E', 1, S_SEW), S_BON, 'CASCO SÓ NO EMBRIÃO', 'ADULTO NÃO REFAZ', 'white'),
       (S_BON + 1.2, W('E', 0, S_BON), '~50 OSSOS GRUDADOS', None, 'acc'),
       (W('E', 0, S_BON), W('Grudadas', 0, S_BON), 'E NO HUMANO?', 'COSTELAS SE MEXEM', 'white'),
       (W('Grudadas', 0, S_BON), W('Pra', 0, S_BON), 'PEITO TRAVADO', None, 'acc'),
       (W('Pra', 0, S_BON), S_SEA, 'RESPIRAR PELA BARRIGA', 'SENÃO SUFOCA', 'white'),
       (S_SEA + 1.2, W('A', 0, S_SEA + 1.0) - 0.1, 'LENTA NA TERRA...', None, 'white'),
       (W('A', 0, S_SEA + 1.0) - 0.1, W('E', 0, S_SEA + 3), '1.280 METROS', 'TARTARUGA DE COURO', 'acc'),
       (W('E', 0, S_SEA + 3), W('segredo', 0, S_SEA), 'E NO HUMANO?', 'RECORDE: ~332 M', 'white'),
       (W('segredo', 0, S_SEA), S_SCO, 'OXIGÊNIO NO SANGUE', 'NÃO NO PULMÃO', 'acc'),
       (S_SCO, W('Tartaruga', 0, S_SCO + 6), 'PLACAR DO WATT', None, 'white'),
       (W('Tartaruga', 0, S_SCO + 6), W('Veredito', 0, S_SCO), 'TARTARUGA 2 X 1 REMO', None, 'acc'),
       (W('Veredito', 0, S_SCO), S_BEA, 'IMPOSSÍVEL', 'SÓ NASCENDO TARTARUGA', 'acc'),
       (S_BEA, W('Tartaruga', 0, S_BEA), 'E SE DESSE CERTO?', None, 'white'),
       (W('Tartaruga', 0, S_BEA), W('ou', 0, S_BEA), 'VIRADA = PERIGO', None, 'acc'),
       (W('ou', 0, S_BEA), W('A', 0, S_BEA + 3), 'PRECISA DESVIRAR', None, 'acc'),
       (W('A', 0, S_BEA + 3), DURATION, 'A NÃO SER QUE...', None, 'white')]
# agulha do Watt ("dá pra?"): muda a cada passo
NEEDLE = [(0, 0.5), (W('Nenhuma'), 0.22), (W('Grudadas'), 0.08), (W('mergulhou'), 0.5), (W('trezentos'), 0.26),
          (W('Tartaruga', 0, S_SCO + 6), 0.33), (S_BEA + 1.5, 0.14)]
def needle_at(t):
    v = NEEDLE[0][1]; prev = v; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v, ta = v, n, a
    return lerp(prev, v, ease(cl((t - ta) / 0.4))) if ta > 0 else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]
def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c

# ---------------- sprites ----------------
SIZES = {'casco_ninja': (130, 120), 'remo_tarta': (130, 120), 'remo_meio': (110, 112), 'couro': (120, 80), 'jabuti': (90, 60), 'remo_scuba': (100, 112)}
_SP = {}
def sprite(build, pose, scale, yaw, flip=False):
    W_, H_ = SIZES.get(build.__name__, (100, 112))
    W_, H_ = int(W_ * max(1, scale / 0.8)), int(H_ * max(1, scale / 0.8))
    key = (build.__name__, E._pkey(pose), scale, yaw, flip)
    if key not in _SP:
        im, info = rig.render(pose, yaw, size=(W_, H_), origin=(W_ // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H_ - 1
        _SP[key] = (im, info, bot)
    return _SP[key]
E.sprite = sprite
RS = 0.8
def put(img, build, pose, x, ground=GROUND, flip=False, scale=RS, rot=0, shadow=True, sq=1.0, yaw=None):
    old = E.YAW
    if yaw is not None: E.YAW = yaw
    r = E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq); E.YAW = old
    return r
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
DRINK = P(armR=(1.2, 0.15, 2.5), head=(-0.4, 0, 0), chest=(-0.1, 0, 0))
PROF = math.pi / 2 * 0.8
BACK = math.pi - E.YAW
NINJA = P(armR=(1.2, 0.5, 1.7), armL=(0.6, 0.4, 1.9), legL=(0.45, 0.25, 0.6), legR=(-0.2, 0.25, 0.5), chest=(0.12, 0.2, 0), hips_y=-3)

def vial(img, x, y, full=1.0):
    rect(img, x - 3, y - 12, 7, 14, K['ink']); rect(img, x - 2, y - 11, 5, 12, K['st2'])
    h = int(10 * full); rect(img, x - 2, y + 1 - h, 5, h, K['g2']); rect(img, x - 2, y + 1 - h, 2, h, K['g1'])
    rect(img, x - 2, y - 14, 5, 3, K['br1'])

# ---------------- tentativa de transformação: humano -> meio caminho -> tartaruga -> falha ----------------
def transform(img, x, u, t, acc, hold=1.5):
    flash = 0
    if u < 0.6:   # bebe a gosma
        inf, bb = put(img, remo, mixp(breathe(IDLE, t), DRINK, ease(cl(u / 0.3))), x)
        wx, wy = (bb[0] + bb[2]) / 2 + 3, bb[1] + 21; vial(img, wx, wy, 1 - cl((u - 0.3) / 0.3))
        if u > 0.35:
            for j in range(3): disc(img, wx + 4 + j * 3, wy - 10 - ((t * 30 + j * 5) % 12), 1.5, K['g2'])
        return inf, bb, 0
    if u < 0.7: flash = 1
    if u < 1.3:
        inf, bb = put(img, turtles.remo_meio, pose_for('strain', u, t), x)
    elif u < 1.3 + hold:
        k = u - 1.3
        p = NINJA if k > 0.5 else pose_for('flex', k * 2, t)
        inf, bb = put(img, turtles.remo_tarta, p, x)
        rng = np.random.default_rng(int(t * 15))
        for j in range(10):
            rect(img, rng.uniform(bb[0] - 6, bb[2] + 6), rng.uniform(bb[1] - 2, bb[3]), 2, 2, acc if j % 2 else K['white'])
    elif u < 1.3 + hold + 0.5:   # falha: pisca entre as três formas
        f = int(u * 20) % 3
        b = [turtles.remo_tarta, turtles.remo_meio, remo][f]
        inf, bb = put(img, b, IDLE, x)
        for j in range(4): rect(img, bb[0] - 4, bb[1] + (j * 23 + int(t * 90)) % max(1, bb[3] - bb[1]), bb[2] - bb[0] + 8, 2, acc)
    else:
        return None
    return inf, bb, flash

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
    disc(img, 214, 40, 13, K['f2']); disc(img, 220, 36, 12, K['ink'])   # lua
    rng = np.random.default_rng(2)
    for k in range(40): img[int(rng.uniform(0, 160)), int(rng.uniform(0, AW))] = K['white']
    skyline(img, 7, 'deep', 'f1', 236, 40, 120)
    skyline(img, 11, 'ink', 'f2', 250, 20, 60)
    # caixa d'água à direita (cenário) e antena
    rect(img, 232, 168, 30, 44, K['br0']); rect(img, 232, 168, 30, 4, K['br1'])
    for k in range(4): rect(img, 234 + k * 8, 212, 2, 50, K['ink'])
    rect(img, 40, 196, 2, 66, K['st0']); rect(img, 34, 200, 14, 2, K['st0'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    rect(img, 0, GROUND, AW, 3, K['st1'])
    for x in range(0, AW, 22): rect(img, x, GROUND + 3, 1, 19, K['deep'])
    return img
def build_sewer():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['b0']
    arch = ((xx - 135) / 150.0) ** 2 + ((yy - 300) / 210.0) ** 2 <= 1
    img[arch] = K['deep']
    for y in range(100, GROUND, 12):   # tijolos
        off = 0 if (y // 12) % 2 else 10
        for x in range(-10 + off, AW, 20): rect(img, x, y, 1, 12, K['b0'])
        rect(img, 0, y, AW, 1, K['b0'])
    img[~arch] = K['ink']
    for px_ in (60, 200):   # canos com gosma pingando
        rect(img, px_ - 6, 96, 12, 30, K['st0']); rect(img, px_ - 8, 122, 16, 5, K['st1'])
    floor(img, GROUND, 'st0', 'g0', 'b0')
    img[(yy >= GROUND + 22) & (yy < GROUND + 90) & ((xx + yy * 3) % 17 == 0)] = K['g1']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 26 == 0) & (yy < GROUND)] = K['b0']
    for (x, h) in ((36, 30), (52, 22)):   # potes na prateleira
        rect(img, x, 140 - h, 12, h, K['b3']); rect(img, x + 2, 140 - h + 6, 8, h - 8, K['g1'])
    rect(img, 30, 140, 40, 3, K['br1'])
    rect(img, 116, 148, 108, 104, K['ink']); rect(img, 112, 252, 116, 4, K['st0'])   # negatoscópio
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_sea():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b3'), (70, 'b2'), (150, 'b1'), (230, 'b0'), (330, 'ink')])
    for k in range(5):   # raios de luz
        x0 = 20 + k * 55
        m = (np.abs(xx - (x0 + (yy * 0.35))) < 5) & (yy < 220) & (((yy // 4) % 2) == 0)
        img[m] = K['b3'] if k % 2 else K['b2']
    img[yy >= 312 + 4 * np.sin(xx * 0.08)] = K['deep']
    return img
def build_beach():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (90, 'b3'), (160, 'b4')])
    disc(img, 205, 108, 16, K['f2']); disc(img, 205, 108, 11, K['white'])
    img[yy >= 205] = K['b2']; img[(yy >= 205) & (yy < 208)] = K['b4']
    img[yy >= 232 + 3 * np.sin(xx * 0.05)] = K['sk2']
    floor(img, GROUND, 'sk1', 'br2', 'br1')
    rng = np.random.default_rng(4)
    for k in range(40): rect(img, rng.uniform(0, AW), rng.uniform(GROUND + 4, AH - 4), 2, 1, K['f2'])
    return img
BG = dict(roof=build_roof(), sewer=build_sewer(), bones=build_lab(), sea=build_sea(), roofn=build_roof(), beach=build_beach())

def ambient(img, place, t, u):
    rng = np.random.default_rng(1)
    if place in ('roof', 'roofn'):
        for i in range(20):
            if int(t * 4 + i * 3) % 7 == 0: img[int(rng.uniform(0, 160)), int(rng.uniform(0, AW))] = K['f2']
    elif place == 'sewer':
        for k, px_ in enumerate((60, 200)):   # gotas verdes
            ph = (t * 1.1 + k * 0.5) % 1
            rect(img, px_ - 1, 128 + ph * 130, 2, 3, K['g2'])
        for k in range(14):   # brilho da água
            x = (rng.uniform(0, AW) + t * 12) % AW; rect(img, x, GROUND + 26 + rng.uniform(0, 40), 6, 1, K['g2'] if k % 2 else K['g1'])
    elif place == 'sea':
        for k in range(26):   # bolhas sobem
            x = rng.uniform(10, AW - 10) + 3 * math.sin(t * 2 + k); y = (rng.uniform(0, AH) - t * rng.uniform(30, 60)) % AH
            disc(img, x, y, 1 + (k % 3) * 0.5, K['b4'] if k % 2 else K['b3'])
    elif place == 'beach':
        for k in range(8):
            x = (k * 40 + t * 10) % (AW + 40) - 20; rect(img, x, 214 + (k % 3) * 6, 14, 1, K['b4'])
        for k in range(3):   # gaivotas
            bx = (k * 100 + t * 18) % (AW + 30) - 15; by = 150 + k * 14 + 3 * math.sin(t * 3 + k)
            f = int(t * 6 + k) % 2; line(img, bx - 5, by - 2 * f, bx, by, K['white']); line(img, bx, by, bx + 5, by - 2 * f, K['white'])
    elif place == 'bones':
        if int(t * 3) % 2: rect(img, 118, 150, 104, 1, K['b4'])

# ---------------- objetos ----------------
def helix(img, x0, y0, x1, y1, t, lit, acc):
    cx = (x0 + x1) / 2; n = 0
    for y in range(y0, y1, 2):
        a = y * 0.11 + t * 2.4
        xa, xb = cx + 26 * math.sin(a), cx - 26 * math.sin(a)
        front = math.cos(a) > 0
        if (y - y0) % 8 == 0:
            line(img, xa, y, xb, y, acc if n < lit else K['b2'], 2 if n < lit else 1); n += 1
        rect(img, xa - 1, y, 3, 2, K['white'] if front else K['b3']); rect(img, xb - 1, y, 3, 2, K['b3'] if front else K['white'])
    return n
def xray(img, x0, y0, x1, y1, t, mode, k, acc):
    """mode 'turtle': costelas fundidas no casco; 'human': caixa torácica que abre e fecha; k = destaque"""
    rect(img, x0, y0, x1 - x0, y1 - y0, K['b0'])
    img[y0:y1:3, x0:x1] = K['deep']
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 6
    if mode == 'turtle':
        dome = (((xx - cx) / 44.0) ** 2 + ((yy - (cy + 18)) / 54.0) ** 2 <= 1) & (yy <= cy + 18) & (xx >= x0) & (xx < x1)
        img[dome] = K['b1']
        rim = dome & ~((((xx - cx) / 41.0) ** 2 + ((yy - (cy + 18)) / 51.0) ** 2) <= 1)
        img[rim] = K['b4']
        for j in range(-4, 5):   # costelas fundidas: viram placas
            a = math.pi / 2 + j * 0.3
            line(img, cx, cy - 26, cx + 42 * math.cos(a) * -1 * 0 + 42 * math.sin(j * 0.3), cy + 18 - 51 * math.cos(j * 0.3), K['b4'] if abs(j) != int(k * 5) % 5 else acc, 1)
        for i in range(-4, 5): rect(img, cx + i * 9 - 2, cy - 30 - int(3 * math.cos(i * 0.3)), 4, 4, K['white'])   # coluna
        n = int(50 * cl(k))
        draw_text(img, str(n), cx - tw(str(n), 3) // 2, cy + 22, acc, 3)
    else:
        breath = 0.5 + 0.5 * math.sin(t * 5) if k < 1 else 0.0
        rect(img, cx - 1, cy - 38, 3, 70, K['white'])   # coluna/esterno
        for j in range(6):
            yj = cy - 30 + j * 10; w = 24 + j * 2 + breath * 6
            col = acc if k >= 1 else K['white']
            line(img, cx, yj, cx - w, yj + 6 + breath * -3, col, 2); line(img, cx, yj, cx + w, yj + 6 + breath * -3, col, 2)
        if k >= 1:   # trava
            for j in range(3):
                bx, by = cx - 30 + j * 30, cy + 26; rect(img, bx - 4, by - 4, 9, 9, K['f0']); rect(img, bx - 1, by - 1, 3, 3, K['ink'])
    return (x0, y0, x1, y1)
def depth_bar(img, x, y0, y1, frac, col, frac2=None, col2=None):
    rect(img, x - 1, y0 - 1, 8, y1 - y0 + 2, K['ink']); rect(img, x, y0, 6, y1 - y0, K['b1'])
    for k in range(5): rect(img, x - 3, y0 + (y1 - y0) * k / 4, 12, 1, K['b4'])
    rect(img, x + 1, y0, 4, (y1 - y0) * frac, col)
    if frac2 is not None:
        yh = y0 + (y1 - y0) * frac2; rect(img, x - 5, yh - 1, 16, 3, col2)
    return (x - 5, y0 - 1, x + 11, y1 + 1)
def icon_turtle(img, x, y):
    disc(img, x, y, 6, K['br1'], K['ink']); disc(img, x, y - 1, 3, K['br2']); disc(img, x + 8, y + 1, 3, K['haze'], K['ink'])
def icon_remo(img, x, y):
    disc(img, x, y, 6, K['sk1'], K['ink']); rect(img, x - 6, y - 7, 12, 5, K['b1']); rect(img, x - 6, y - 4, 6, 5, K['b1'])
    rect(img, x + 1, y, 2, 2, K['ink'])

# ---------------- quadro ----------------
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t, u)
    occ = []; flash = 0; wmood = 'ok'
    def R(r):
        nonlocal flash
        if r is None: return None
        inf, bb, fl = r; occ.append(bb); flash = max(flash, fl); return inf
    if place == 'roof':
        # a tartaruga ninja salta entre os prédios logo no quadro 0
        if u < 1.4:
            k = u / 1.4; x = lerp(196, 170, k); gy = GROUND - 26 * math.sin(math.pi * k)
            inf, bb = put(img, turtles.casco_ninja, pose_for('hop', u, t) if k < 0.85 else NINJA, x, gy, flip=True)
            for j in range(4): rect(img, x + 18 + j * 7, gy - 50 + j * 9, 10, 1, K['white'])
        else:
            act = NINJA if u < W('O', 0, 3.0) else pose_for('flex', u - W('O', 0, 3.0), t)
            inf, bb = put(img, turtles.casco_ninja, act if isinstance(act, dict) else act, 170, flip=True)
        occ.append(bb)
        tr = W('Remo') - 0.6
        if u >= tr:
            k = cl((u - tr) / 1.4); x = lerp(10, 82, ease(k))
            inf, bb = put(img, remo, pose_for('walk', u * 1.6, t) if k < 1 else pose_for('look', u, t), x); occ.append(bb)
            if k >= 1 and u > W('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
        wmood = 'wow' if u < 1.6 else 'ok'
    elif place == 'sewer':
        r = transform(img, 92, u - 0.9, t, acc, hold=1.3)
        if r is not None: R(r)
        else:
            act = 'shrug' if u > W('Nenhuma') - t0 else 'look'
            inf, bb = put(img, remo, pose_for(act, u, t), 72); occ.append(bb)
        th = W('Você', 0, S_SEW) - t0 - 0.2
        if u > th:   # DNA com as ~70 marcas
            k = cl((u - th) / 2.5)
            helix(img, 150, 156, 212, 226, t, int(9 * k), acc)
            n = int(70 * k)
            rect(img, 156, 229, 46, 25, K['ink']); draw_text(img, str(n), 172 - tw(str(n), 3) // 2, 232, acc, 3)
            occ.append((148, 154, 218, 254))
            if u > W('Mutação', 0, S_SEW) - t0:   # dado do sorteio
                f = int(t * 8) % 6 + 1; dx, dy = 208, 241
                rect(img, dx - 9, dy - 9, 18, 18, K['ink']); rect(img, dx - 8, dy - 8, 16, 16, K['white'])
                for (a, b) in [(0, 0), (-4, -4), (4, 4), (-4, 4), (4, -4), (-4, 0)][:f]: rect(img, dx + a - 1, dy + b - 1, 3, 3, K['ink'])
        else:
            rect(img, 196, GROUND - 22, 18, 22, K['st0']); rect(img, 192, GROUND - 26, 26, 5, K['st1'])   # barril de gosma
            for j in range(3): disc(img, 200 + j * 5, GROUND - 27 - (t * 20 + j * 4) % 8, 2, K['g2'])
            occ.append((190, GROUND - 36, 220, GROUND))
        wmood = 'wow' if 1.6 < u < 4.0 else ('squint' if u > W('Nenhuma') - t0 else 'ok')
    elif place == 'bones':
        tb = W('E', 0, S_BON) - t0; tg = W('Grudadas', 0, S_BON) - t0
        if u < tb:
            occ.append(xray(img, 118, 150, 222, 250, t, 'turtle', u / max(0.1, tb - 1.0), acc))
            inf, bb = put(img, turtles.remo_meio, pose_for('look', u, t), 70, yaw=BACK); occ.append(bb)
        else:
            occ.append(xray(img, 118, 150, 222, 250, t, 'human', 1.0 if u > tg else 0.0, acc))
            if u < tg:
                p = breathe(IDLE, t); p['chest'] = (-0.1 * (0.5 + 0.5 * math.sin(t * 5)), 0, 0)
                inf, bb = put(img, turtles.remo_meio, p, 70, yaw=BACK)
            else:
                inf, bb = put(img, turtles.remo_meio, pose_for('strain', u, t), 70, yaw=BACK); wmood = 'squint'
            occ.append(bb)
        if u < 1.4: wmood = 'wow'
    elif place == 'sea':
        th = W('E', 0, S_SEA + 3) - t0; td = W('A', 0, S_SEA + 1.0) - t0
        k1 = cl((u - td + 0.3) / 3.2)
        if u < th + 0.4:   # tartaruga-de-couro desce
            gy = lerp(196, 256, ease(k1))
            fl = math.sin(t * 3.0) * 1.2
            inf, bb = put(img, turtles.couro, {'flap': round(fl * 4) / 4}, 140, gy, scale=1.5, shadow=False, yaw=PROF); occ.append(bb)
        occ.append(depth_bar(img, 212, 152, 256, ease(k1) if u < th else 1.0, K['b4'], 332 / 1280 * ease(cl((u - th - 0.6) / 2.4)) if u >= th else None, acc))
        if u >= th:   # Remo com cilindro trava em ~26% da barra
            k2 = cl((u - th - 0.6) / 2.4)
            gy = lerp(200, 238, ease(cl((u - th) / 1.0)))
            act = pose_for('strain', u, t) if k2 >= 1 else breathe(IDLE, t)
            inf, bb = put(img, turtles.remo_scuba, act, 100, gy, scale=0.72, shadow=False); occ.append(bb)
            if k2 >= 1: wmood = 'squint'
        else:
            wmood = 'wow' if k1 > 0.5 else 'ok'
    elif place == 'roofn':
        ts = [W('gosma', 0, S_SCO), W('Casco', 0, S_SCO), W('Mergulho', 0, S_SCO), W('Ficar', 0, S_SCO)]
        win_r = ts[3] + 1.2
        act = 'flex' if t >= win_r else 'look'
        inf, bb = put(img, remo, pose_for(act, t - win_r, t), 46); occ.append(bb)
        items = [('GOSMA', None), ('CASCO', 't'), ('MERGULHO', 't'), ('LUTAR DE PÉ', 'r')]
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19
                ep.text(img, nm, 74, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 't': icon_turtle(img, 208, y + 7)
                    elif who == 'r': icon_remo(img, 214, y + 7)
                    else: rect(img, 206, y + 6, 14, 3, K['st1'])
        occ.append((72, 162, 222, 240))
        jx = lerp(214, 160, cl(u / 9.0))
        inf, bb = put(img, turtles.jabuti, {'t': t}, jx, scale=0.9, yaw=-PROF, shadow=True); occ.append(bb)
        wmood = 'wow' if t >= win_r else 'ok'
    elif place == 'beach':
        if u < 0.5:
            inf, bb = put(img, remo, mixp(breathe(IDLE, t), DRINK, ease(cl(u / 0.3))), 120); occ.append(bb)
            vial(img, (bb[0] + bb[2]) / 2 + 3, bb[1] + 21, 1 - cl(u / 0.5))
        elif u < 0.6: flash = 1
        else:   # Remo-tartaruga de costas, pernas abanando
            ph = int(t * 8) % 2
            p = P(legL=(1.5 if ph else 1.0, 0.2, 0.9), legR=(1.0 if ph else 1.5, 0.2, 0.9), armL=(1.6 if ph else 1.1, 0.3, 0.5), armR=(1.1 if ph else 1.6, 0.3, 0.5), head=(0.5, 0.2 * (1 - 2 * ph), 0), ground=False)
            inf, bb = put(img, turtles.remo_tarta, p, 136 + (1 if ph else -1), rot=1, shadow=False, yaw=PROF); occ.append(bb)
            for j in range(3):   # suor de sol
                sx = bb[0] + 10 + j * 22; rect(img, sx, bb[1] - 6 - (t * 20 + j * 5) % 8, 2, 3, K['b4'])
            wmood = 'squint'
        jx = lerp(-20, 64, cl((u - 3.0) / 5.0))
        if u > 3.0:
            inf, bb = put(img, turtles.jabuti, {'t': t}, jx, scale=0.8, yaw=PROF); occ.append(bb)
        if t > DURATION - 0.6: flash = 1   # "a não ser que..." -> volta pro começo
    # ======== Watt ========
    if t >= 1.0:
        occ.append(ep.watt(img, 30, 146, t, wmood, 1, needle_at(t) + 0.03 * math.sin(t * 3)))
    # ======== texto ========
    sealt = [a for a in SEALS if a <= t < a + 1.2]
    if sealt:
        st_ = SEALS[sealt[0]]; w = tw(st_, 2) + 12; x = (30 + 225 - w) // 2; y = 96
        rect(img, x - 1, y - 1, w + 2, 22, K['ink']); rect(img, x, y, w, 20, acc)
        draw_text(img, st_, x + 6, y + 3, K['ink'], 2); ep.BOXES.append((x - 1, y - 1, x + w + 1, y + 21, st_))
    else:
        lb = label_at(t)
        if lb: E.title(img, lb[0], acc if lb[2] == 'acc' else K['white'], lb[1])
    E.subtitles(img, t, acc)
    draw_text(img, '@realidadepixel', 31, 69, K['f2'], 1)
    if flash:
        img = np.maximum(img, (img.astype(np.uint16) // 2 + 120).clip(0, 255).astype(np.uint8))
    img = ep.quantize(img, ACCS[ch])
    if check is not None: check.append(dict(t=t, boxes=list(ep.BOXES), occ=[o for o in occ if o]))
    return img

def upscale(img): return np.repeat(np.repeat(img, 4, 0), 4, 1)

if __name__ == '__main__':
    if '--frames' in sys.argv:
        os.makedirs(os.path.join(HERE, 'stills'), exist_ok=True)
        for ts in sys.argv[sys.argv.index('--frames') + 1].split(','):
            Image.fromarray(upscale(frame(float(ts)))).save(os.path.join(HERE, 'stills', f'f{float(ts):06.2f}.png'))
        sys.exit()
    a = float(sys.argv[1]); b = DURATION if sys.argv[2] == 'END' else float(sys.argv[2]); tag = sys.argv[3]
    out = os.path.join(HERE, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M', '-maxrate', '12M', '-bufsize', '12M',
                          '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(frame(f / 30, chk).tobytes())
        if f % 300 == 0: print('f', f, flush=True)
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(HERE, f'{tag}.pkl'), 'wb'))
    print('ok', p.returncode, DURATION)
