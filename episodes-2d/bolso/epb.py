"""Dá pra guardar um monstro dentro de uma bola de bolso? — episódio sem voz, legenda com efeito de leitura.
python3 epb.py --frames 1,9.5   |   python3 epb.py A B tag"""
import math, os, sys, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep, rig, aliens, remo, bichos
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
ACCS = dict(hook='#ffb040', shrink='#5ad0a0', freeze='#7ee0f0', shock='#ffd24a', beam='#c08cff', score='#ffd24a', joke='#ffb040')

SC = [(0.0, 7.51, 'yard', 'hook'), (7.51, 23.14, 'lab', 'shrink'), (23.14, 35.86, 'ice', 'freeze'), (35.86, 47.5, 'river', 'shock'),
      (47.5, 61.02, 'obs', 'beam'), (61.02, 72.25, 'yardn', 'score'), (72.25, 79.74, 'yard', 'joke')]
DURATION = 79.74
SEALS = {7.51: '1 ENCOLHER', 23.14: '2 PAUSAR', 35.86: '3 O MONSTRO', 47.5: '4 A VOLTA'}
LAB = [(0.0, 4.6, 'MONSTRO NUMA BOLA DE BOLSO?', None, 'white'), (4.6, 7.51, 'O REMO VAI TESTAR', None, 'acc'),
       (8.75, 13.1, 'BICHO DE 100 KG', 'NUMA BOLINHA', 'white'), (13.1, 19.0, '39X MAIS DENSO', 'QUE O ÓSMIO', 'acc'),
       (19.0, 20.8, 'E NA VIDA REAL?', None, 'white'), (20.8, 23.14, 'ENTALOU NO OMBRO', None, 'white'),
       (24.4, 26.4, 'PAUSAR O BICHO', None, 'white'), (26.4, 28.1, 'TARDÍGRADO', None, 'white'), (28.1, 30.9, '30 ANOS CONGELADO', None, 'acc'),
       (30.9, 32.5, 'E NUM BICHO GRANDE?', None, 'white'), (32.5, 35.86, 'NÃO VOLTA', 'DO CONGELAMENTO', 'white'),
       (37.1, 38.8, 'MONSTRO ELÉTRICO?', None, 'white'), (38.8, 42.2, '860 VOLTS', 'ENGUIA DA AMAZÔNIA', 'acc'),
       (42.2, 44.6, 'E O REMO?', None, 'white'), (44.6, 47.5, 'SÓ ESTÁTICA', None, 'white'),
       (48.7, 51.0, 'VOLTAR NUM RAIO?', None, 'white'), (51.0, 57.6, '1.400 KM', 'SÓ A INFORMAÇÃO DE 1 FÓTON', 'acc'),
       (57.6, 61.02, 'O REMO TEM', 'BILHÕES DE BILHÕES...', 'white'),
       (61.02, 69.6, 'PLACAR DO WATT', None, 'white'), (69.6, 72.25, '2,5 DE 4', None, 'acc'),
       (73.6, 77.0, 'ENTALADO', None, 'white'), (77.0, 79.74, 'A NÃO SER QUE...', None, 'acc')]
NEEDLE = [(0, 0.5), (16.1, 0.15), (30.2, 0.7), (41.5, 0.88), (55.4, 0.48), (69.7, 0.62)]
def needle_at(t):
    v = NEEDLE[0][1]; prev = v; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v = v, n; ta = a
    u = cl((t - ta) / 0.4) if t >= NEEDLE[1][0] else 1
    return lerp(prev, v, ease(u)) if t >= NEEDLE[1][0] else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- sprites ----------------
SIZES = {'esfera': (80, 80), 'faisca': (110, 110), 'tardigrado': (150, 100), 'eel': (110, 60)}
_SP = {}
def sprite(build, pose, scale, yaw, flip=False):
    W, H = SIZES.get(build.__name__, (100, 110))
    k = max(1, scale / 0.8) if build.__name__ in ('remo', 'remo_w') else max(1, scale / 2.0)
    W, H = int(W * k), int(H * k)
    key = (build.__name__, E._pkey(pose), scale, yaw, flip)
    if key not in _SP:
        if len(_SP) > 900: _SP.clear()
        im, info = rig.render(pose, yaw, size=(W, H), origin=(W // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SP[key] = (im, info, bot)
    return _SP[key]
E.sprite = sprite
RS = 0.8
def put(img, build, pose, x, ground=GROUND, flip=False, scale=RS, rot=0, shadow=True, sq=1.0, yaw=None):
    old = E.YAW
    if yaw is not None: E.YAW = yaw
    r = E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq); E.YAW = old; return r
def obj(img, build, pose, scale, yaw, cx, bottom, flip=False):
    """desenha um objeto/bicho com o pé em (cx, bottom); devolve bbox"""
    im, _, bot = sprite(build, pose, scale, yaw, flip)
    X, Y = int(cx - im.shape[1] // 2), int(bottom - bot)
    blit(img, im, X, Y)
    a = im[..., 3] > 0; ys, xs = np.nonzero(a)
    return (X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1) if len(ys) else None
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
REACH = P(armL=(1.4, 0.2, 0.3), armR=(0.3, 0.3, 0.4), head=(0.2, 0.2, 0), chest=(0.1, 0.1, 0))
KICK = lambda t: P(legL=(0.5 + 0.4 * math.sin(q12(t) * 18), 0.1, 0.4), legR=(0.1 - 0.4 * math.sin(q12(t) * 18), 0.1, 0.5),
                   armL=(2.6, 0.3, 0.2), armR=(2.6, 0.3, 0.2), chest=(0.05, 0, 0))

def ball_on_head(img, inf, bb, t, acc, shake=0):
    """esfera encaixada até o ombro do Remo"""
    hx_, hy_ = inf.get('head', ((bb[0] + bb[2]) // 2, bb[1] + 10))
    c = obj(img, bichos.esfera, {'open': 0.0}, 2.1, 0.4, hx_ + shake, hy_ + 18)
    for j in range(3):   # anel piscando
        if int(t * 6 + j) % 2: rect(img, c[0] - 3 + j * 2, c[1] + 2 + j * 5, 2, 2, acc)
    return c

def shrink_attempt(img, x, u, t, acc, ball_x):
    """tentativa do Remo: humano -> meio (encolhendo) -> completo (dentro da bola) -> falha (entalado no ombro)"""
    occ = []; flash = 0
    if u < 0.5:
        inf, bb = put(img, remo.remo, mixp(breathe(IDLE, t), REACH, ease(u / 0.3)), x); occ.append(bb)
        if u > 0.3: line(img, inf['wrL'][0], inf['wrL'][1], ball_x, GROUND - 12, acc)
        occ.append(obj(img, bichos.esfera, {'open': 1.0}, 1.4, 0.5, ball_x, GROUND))
    elif u < 1.2:
        if u < 0.6: flash = 1
        k = ease((u - 0.5) / 0.7)
        s = lerp(0.8, 0.28, k)
        xx_ = lerp(x, ball_x, k)
        inf, bb = put(img, remo.remo, breathe(IDLE, t), xx_, scale=round(s * 20) / 20); occ.append(bb)
        occ.append(obj(img, bichos.esfera, {'open': 1.0}, 1.4, 0.5, ball_x, GROUND))
        for j in range(6):
            a_ = t * 9 + j
            rect(img, xx_ + 14 * math.cos(a_), bb[1] + 10 + 10 * math.sin(a_), 2, 2, acc)
    elif u < 1.9:   # completo: bola fechada, tremendo, com brilho
        sh = int(2 * math.sin(t * 50))
        occ.append(obj(img, bichos.esfera, {'open': 0.0}, 1.4, 0.5, ball_x + sh, GROUND))
        for j in range(8):
            a_ = j * 0.8 + t * 3; rect(img, ball_x + 20 * math.cos(a_), GROUND - 12 + 16 * math.sin(a_), 2, 2, acc if j % 2 else K['white'])
    else:   # falha: estoura e o Remo fica entalado no ombro, chutando
        if u < 2.0: flash = 1
        inf, bb = put(img, remo.remo, KICK(t), ball_x); occ.append(bb)
        occ.append(ball_on_head(img, inf, bb, t, acc, int(math.sin(t * 20))))
    return occ, flash

# ---------------- cenários ----------------
def floor(img, top, c1, c2, c3): E.floor(img, top, c1, c2, c3)
def build_yard(night):
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (120, 'b1'), (200, 'purp')] if night else [(0, 'deep'), (100, 'purp'), (160, 'f0'), (205, 'f1')])
    if night: disc(img, 60, 120, 11, K['f2']); disc(img, 64, 117, 10, K['b0'])
    else: disc(img, 190, 196, 18, K['f2'])
    for k, c in enumerate(('purp' if not night else 'b0', 'deep' if not night else 'ink')):   # morros
        img[yy >= 214 + k * 18 + 10 * np.sin(xx * 0.03 + k * 2)] = K[c]
    for tx in (36, 120, 204):   # cercas
        rect(img, tx, 236, 3, 26, K['br0']); rect(img, tx - 30, 242, 60, 2, K['br0'])
    floor(img, GROUND, 'br1' if not night else 'deep', 'br0' if not night else 'b0', 'deep' if not night else 'ink')
    rng = np.random.default_rng(3)
    for k in range(40): rect(img, rng.uniform(0, AW), rng.uniform(GROUND + 3, AH - 4), rng.integers(2, 5), 2, K['br2' if not night else 'purp'])
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 36 == 0) & (yy < GROUND)] = K['b0']; img[(xx % 54 == 0) & (yy < GROUND)] = K['b0']
    rect(img, 150, 120, 72, 46, K['ink']); rect(img, 152, 122, 68, 42, K['b0'])   # monitor
    for k in range(5): rect(img, 158, 128 + k * 7, 20 + (k * 13) % 40, 2, K['b3'])
    rect(img, 30, 214, 80, 5, K['st1']); rect(img, 36, 219, 4, 43, K['st0']); rect(img, 100, 219, 4, 43, K['st0'])   # bancada
    for k, c in enumerate(('b4', 'f1', 'sk2')): rect(img, 46 + k * 18, 200, 8, 14, K[c]); rect(img, 48 + k * 18, 196, 4, 4, K['st2'])
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_ice():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (110, 'b1'), (190, 'b2')])
    for k, c in enumerate(('b1', 'b2', 'b3')):   # paredes da caverna
        r = 160 - k * 18
        wall = ((xx - 135) / (r * 0.95)) ** 2 + ((yy - 300) / (r * 1.5)) ** 2 > 1
        img[wall & (yy > 60)] = K[['b0', 'b1', 'b2'][k]] if k else K['b0']
    rng = np.random.default_rng(4)
    for k in range(16):   # estalactites
        x0 = rng.uniform(0, AW); L = rng.uniform(8, 16); w = rng.uniform(4, 8)
        ic = (yy >= 56) & (yy < 60 + L) & (np.abs(xx - x0) < w * (1 - (yy - 56) / L))
        img[ic] = K['b2']; img[ic & (xx < x0 - w * 0.2)] = K['b3']
    for k in range(8):   # cristais no chão
        x0 = rng.uniform(0, AW); h = rng.uniform(10, 26)
        cr = (yy <= GROUND) & (yy > GROUND - h) & (np.abs(xx - x0) < 5 * (yy - (GROUND - h)) / h)
        img[cr] = K['b4']; img[cr & (xx > x0)] = K['b3']
    floor(img, GROUND, 'b3', 'b2', 'b1')
    return img
def build_river():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'ink'), (110, 'b0'), (190, 'deep')])
    rng = np.random.default_rng(6)
    for k in range(40): img[int(rng.uniform(62, 180)), int(rng.uniform(0, AW))] = K['st2']
    for tx in range(-10, AW + 20, 26):   # mata
        h = int(rng.uniform(40, 80)); disc(img, tx, 214 - h * 0.4, h * 0.45, K['ink'])
        rect(img, tx - 2, 214 - h * 0.3, 4, 30, K['ink'])
    img[(yy >= 214) & (yy < 236)] = K['b1']   # rio
    img[(yy >= 214) & (yy < 236) & ((xx * 3 + yy * 11) % 37 == 0)] = K['b2']
    floor(img, 236, 'br0', 'deep', 'ink')
    return img
def build_obs():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'ink'), (100, 'deep'), (180, 'b0')])
    rng = np.random.default_rng(8)
    for k in range(70): img[int(rng.uniform(62, 220)), int(rng.uniform(0, AW))] = K['white' if k % 4 else 'b4']
    img[yy >= 238 + 8 * np.sin(xx * 0.02)] = K['ink']   # morro
    # observatório (cúpula com fenda)
    dome = ((xx - 176) / 30) ** 2 + ((yy - 220) / 26) ** 2 <= 1
    img[dome & (yy <= 220)] = K['st1']; img[dome & (yy <= 220) & (xx < 166)] = K['st2']
    rect(img, 146, 220, 60, 42, K['st0']); rect(img, 170, 236, 12, 26, K['ink'])
    slit = (np.abs(xx - 182) < 4) & dome & (yy <= 220); img[slit] = K['ink']
    floor(img, GROUND, 'b0', 'ink', 'ink')
    return img
BG = dict(yard=build_yard(False), yardn=build_yard(True), lab=build_lab(), ice=build_ice(), river=build_river(), obs=build_obs())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'yard':
        for k in range(24):   # vagalumes
            x = (rng.uniform(0, AW) + 6 * math.sin(t + k)) % AW; y = rng.uniform(170, GROUND)
            if int(t * 3 + k) % 4: rect(img, x, y, 1, 1, K['f2'])
    elif place == 'yardn':
        for i in range(30):
            if int(t * 4 + i * 3) % 9 == 0: img[int(rng.uniform(62, 110)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'ice':
        for k in range(40):   # neve
            x = (rng.uniform(0, AW) + 8 * math.sin(t * 0.7 + k)) % AW; y = (rng.uniform(60, GROUND) + t * rng.uniform(8, 20)) % (GROUND - 60) + 60
            img[int(y), int(x)] = K['white']
    elif place == 'river':
        for k in range(14):
            x = (rng.uniform(0, AW) + t * 14) % AW; rect(img, x, rng.uniform(216, 234), 6, 1, K['b3'])
        for k in range(6):   # vagalumes
            if int(t * 5 + k) % 3: img[int(150 + 30 * math.sin(k + t)), int((k * 47 + t * 8) % AW)] = K['f2']
    elif place == 'obs':
        for k in range(12):
            if int(t * 4 + k) % 5 == 0: img[int(rng.uniform(62, 200)), int(rng.uniform(0, AW))] = K['b4']
    elif place == 'lab':
        for k in range(5): rect(img, 158, 128 + k * 7, (20 + (k * 13 + int(t * 20)) % 40), 2, K['b3'])

# ---------------- objetos ----------------
def cubes(img, x, y, n, acc, cols=8):
    """n cubinhos de ósmio"""
    for i in range(n):
        cx = x + (i % cols) * 7; cy = y - (i // cols) * 7
        rect(img, cx, cy, 6, 6, K['st2']); rect(img, cx, cy, 6, 2, K['white']); rect(img, cx + 4, cy + 2, 2, 4, K['st1'])
    rows = (n - 1) // cols + 1
    return (x, y - (rows - 1) * 7, x + min(n, cols) * 7, y + 6)
def calendar(img, x, y, txt, acc):
    w = max(46, tw(txt, 2) + 10)
    rect(img, x - 1, y - 1, w + 2, 36, K['ink']); rect(img, x, y, w, 34, K['white']); rect(img, x, y, w, 6, acc)
    draw_text(img, txt, x + w // 2 - tw(txt, 2) // 2, y + 12, K['ink'], 2)
    return (x - 1, y - 1, x + w + 1, y + 35)
def ice_block(img, x0, y0, x1, y1):
    rect(img, x0, y0, x1 - x0, y1 - y0, K['b4'])
    rect(img, x0 + 2, y0 + 2, x1 - x0 - 4, y1 - y0 - 4, K['b3'])
    blk = (xx >= x0 + 2) & (xx < x1 - 2) & (yy >= y0 + 2) & (yy < y1 - 2)
    return blk
def glass(img, box):
    """deixa o retângulo azulado (gelo por cima do personagem)"""
    x0, y0, x1, y1 = [int(v) for v in box]
    reg = img[max(0, y0):y1, max(0, x0):x1].astype(np.int16)
    reg = (reg * 0.55 + np.array(K['b4']) * 0.45).astype(np.uint8)
    img[max(0, y0):y1, max(0, x0):x1] = reg
    rect(img, x0, y0, x1 - x0, 2, K['white']); rect(img, x0, y0, 2, y1 - y0, K['white'])
    rect(img, x1 - 2, y0, 2, y1 - y0, K['b3']); rect(img, x0 + 4, y0 + 6, 2, 10, K['white'])
def bolt(img, x0, y0, x1, y1, t, col, seg=6):
    rng = np.random.default_rng(int(t * 24))
    pts = [(x0, y0)]
    for k in range(1, seg):
        f = k / seg; pts.append((lerp(x0, x1, f) + rng.uniform(-6, 6), lerp(y0, y1, f) + rng.uniform(-6, 6)))
    pts.append((x1, y1))
    for a, b in zip(pts, pts[1:]): line(img, a[0], a[1], b[0], b[1], col, 2)
def satellite(img, x, y):
    rect(img, x - 4, y - 4, 8, 8, K['st2']); rect(img, x - 3, y - 3, 6, 6, K['st1'])
    for sg in (-1, 1):
        rect(img, x + sg * 6 - (10 if sg < 0 else 0), y - 3, 10, 6, K['b2'])
        for k in range(3): rect(img, x + sg * 6 - (10 if sg < 0 else 0) + k * 3 + 1, y - 3, 1, 6, K['b3'])
    return (x - 17, y - 5, x + 17, y + 5)
def hair_up(img, inf, t, col):
    hx_, hy_ = inf['head']
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.32 + 0.06 * math.sin(t * 20 + k)
        line(img, hx_ + 4 * math.cos(a), hy_ - 6 + 4 * math.sin(a), hx_ + 13 * math.cos(a), hy_ - 6 + 13 * math.sin(a), K['ink'], 2)
def mark(img, kind, x, y):
    if kind == 'ok': c = K['b4']; line(img, x, y + 6, x + 4, y + 11, c, 3); line(img, x + 4, y + 11, x + 12, y, c, 3)
    elif kind == 'no': c = K['f0']; line(img, x, y, x + 12, y + 11, c, 3); line(img, x + 12, y, x, y + 11, c, 3)
    else:
        c = K['f1']; disc(img, x + 6, y + 6, 6, c); disc(img, x + 6, y + 6, 4, K['b0'])
        img[(yy >= y) & (yy <= y + 12) & (xx >= x + 6) & (xx <= x + 12) & (((xx - x - 6) ** 2 + (yy - y - 6) ** 2) <= 36)] = c

# ---------------- quadro ----------------
def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'
    X = 74
    if ch == 'hook':
        # esfera aberta no chão soltando o monstrinho; Remo chega e olha
        op = 1.0 if t < 3.6 else max(0.0, 1 - (t - 3.6) / 0.5)
        occ.append(obj(img, bichos.esfera, {'open': round(op * 4) / 4}, 1.5, 0.5, 168, GROUND))
        if t < 3.6:
            hop = abs(math.sin(q12(t) * 5)) * 10
            occ.append(obj(img, bichos.faisca, {'t': q12(t), 'lit': 1.0 if int(t * 6) % 2 else 0.0}, 1.6, 0.6, 168, GROUND - 26 - hop))
            if int(t * 6) % 2: bolt(img, 150, 170 - hop, 132, 150, t, acc, 4)
        elif t < 4.2:   # monstrinho sugado de volta
            k = (t - 3.6) / 0.6
            for j in range(10): rect(img, lerp(168, 168 + 22 * math.cos(j), 1 - k), lerp(GROUND - 20, GROUND - 60 + 6 * j, 1 - k), 2, 2, acc)
        act = 'look' if t < 4.6 else 'lookup'
        inf, bb = put(img, remo.remo, pose_for('look', t, t) if t < 4.6 else pose_for('flex', t - 4.6, t), X); occ.append(bb)
        if t > 5.2: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
        wmood = 'wow' if t < 4.2 else 'ok'
    elif ch == 'shrink':
        if u < 11.6:
            inf, bb = put(img, remo.remo, pose_for('look', u, t), 52); occ.append(bb)
            # balança: bicho de 100 kg de um lado, bolinha do outro
            if u < 5.5:
                occ.append(obj(img, bichos.faisca, {'t': q12(t), 'lit': 0.0}, 2.0, 0.5, 158, GROUND))
                draw_text(img, '100 KG', 136, 168, K['white'], 2); occ.append((134, 166, 184, 182))
                occ.append(obj(img, bichos.esfera, {'open': 0.0}, 0.7, 0.5, 206, GROUND))
            else:
                k = ease(cl((u - 5.5) / 0.6))
                occ.append(obj(img, bichos.esfera, {'open': 0.0}, 1.6, 0.5, 120, GROUND))
                if u > 6.0:   # 39 cubos de ósmio pra ter a mesma densidade
                    n = min(39, int((u - 6.0) * 26) + 1)
                    occ.append(cubes(img, 150, GROUND - 8, n, acc, 10))
                    if n >= 39: draw_text(img, '= 1 BOLINHA', 140, 200, acc, 2); occ.append((138, 198, 222, 214))
                wmood = 'squint' if u > 8.6 else 'wow'
        else:
            o_, fl = shrink_attempt(img, 66, u - 11.6, t, acc, 156); occ += o_; flash = max(flash, fl)
            wmood = 'squint' if u > 13 else 'wow'
    elif ch == 'freeze':
        tx_ = 160
        if u < 7.6:
            # tardígrado preso no bloco de gelo, calendário corre
            bx = obj(img, aliens.eel if False else bichos.tardigrado, {'t': 0.0 if u < 7.1 else q12(t)}, 1.4, 1.2, tx_, GROUND)
            occ.append(bx)
            if u < 7.1: glass(img, (bx[0] - 6, bx[1] - 8, bx[2] + 6, GROUND)); occ.append((bx[0] - 6, bx[1] - 8, bx[2] + 6, GROUND))
            if u >= 4.9:
                yrs = min(30, int((u - 4.9) / 2.0 * 30) + 1)
                occ.append(calendar(img, 132, 150, f'{yrs} ANOS', acc))
            inf, bb = put(img, remo.remo, pose_for('look', u, t), 58); occ.append(bb)
            wmood = 'ok' if u < 7.1 else 'wow'
        else:
            # tardígrado acordado anda; Remo vira picolé e não volta
            occ.append(obj(img, bichos.tardigrado, {'t': q12(t)}, 1.0, 1.4, 196 - (u - 7.6) * 3, GROUND))
            fr = u > 8.8
            pz = pose_for('strain', u, t) if not fr else P(armL=(0.5, 0.6, 1.4), armR=(0.5, 0.6, 1.4), chest=(0.15, 0, 0), legL=(0.1, 0.05, 0.1), legR=(0.0, 0.05, 0.1))
            sh = int(math.sin(t * 60) * 1) if not fr else 0
            inf, bb = put(img, remo.remo, pz, 78 + sh); occ.append(bb)
            if fr:
                glass(img, (bb[0] - 6, bb[1] - 8, bb[2] + 6, GROUND)); occ.append((bb[0] - 6, bb[1] - 8, bb[2] + 6, GROUND))
                wmood = 'squint'
            else:
                for j in range(4): rect(img, bb[0] - 6 + j * 3, bb[1] + 20 + (j * 7 + int(t * 30)) % 30, 2, 1, K['white'])
    elif ch == 'shock':
        if u < 2.4:   # holograma do monstro elétrico inventado
            im, _, bot = sprite(bichos.faisca, {'t': q12(t), 'lit': 1.0}, 1.6, 0.6)
            a = im[..., 3] > 0; ys, xs_ = np.nonzero(a); sel = (ys % 2 == 0)
            ox_, oy_ = 160 - im.shape[1] // 2, 234 - bot
            img[np.clip(oy_ + ys[sel], 0, AH - 1), np.clip(ox_ + xs_[sel], 0, AW - 1)] = acc
            occ.append((ox_ + xs_.min(), oy_ + ys.min(), ox_ + xs_.max(), 236))
            inf, bb = put(img, remo.remo, pose_for('look', u, t), 60, ground=250); occ.append(bb)
            wmood = 'wow'
        elif u < 6.4:   # enguia de verdade no rio
            lit = u > 4.3 and int(t * 8) % 2 == 0
            occ.append(obj(img, aliens.eel, {'t': q12(t), 'lit': lit}, 2.4, math.pi / 2 * 0.85, 150, 234, True))
            if lit:
                for j in range(3): bolt(img, 150, 220, 150 + 50 * math.cos(j * 2.1 + t), 200 + 26 * math.sin(j * 2.1 + t), t + j, acc)
            inf, bb = put(img, remo.remo, pose_for('recoil' if u > 4.3 else 'look', u - 4.3, t), 60, ground=250); occ.append(bb)
            wmood = 'wow' if u > 4.3 else 'ok'
        else:   # humano: só estática, cabelo em pé
            k = u - 6.4
            inf, bb = put(img, remo.remo, mixp(breathe(IDLE, t), REACH, ease(cl(k / 0.4))), 80, ground=250)
            if k > 2.6: hair_up(img, inf, t, acc)
            occ.append((bb[0], bb[1] - (12 if k > 2.6 else 0), bb[2], bb[3]))
            rect(img, 132, 196, 6, 54, K['st0']); disc(img, 135, 196, 4, K['st2'])   # poste de metal
            occ.append((128, 190, 142, 250))
            if 2.6 < k < 4.2 and int(t * 10) % 2: bolt(img, inf['wrL'][0], inf['wrL'][1], 132, 200, t, K['white'], 3)
            wmood = 'squint'
    elif ch == 'beam':
        sx = 200 - u * 1.2; sy = 166 + 3 * math.sin(u * 0.5)
        occ.append(satellite(img, sx, sy))
        if 3.4 < u < 10.2:   # fóton único viajando
            ph = ((u - 3.4) / 1.3) % 1
            line(img, 182, 196, sx, sy + 6, K['b1'], 1)
            px_, py_ = lerp(182, sx, ph), lerp(196, sy + 6, ph)
            disc(img, px_, py_, 3, acc); disc(img, px_, py_, 1.5, K['white'])
            occ.append((min(sx, 182) - 4, sy, 186, 200))
        if u < 10.2:
            inf, bb = put(img, remo.remo, pose_for('lookup', u, t), 66); occ.append(bb)
            wmood = 'wow' if u > 3.4 else 'ok'
        else:   # Remo se desfaz em pontinhos e não chega a lugar nenhum
            k = u - 10.2
            inf, bb = put(img, remo.remo, pose_for('shrug', k, t), 66); occ.append(bb)
            rng = np.random.default_rng(int(t * 12))
            for j in range(60):
                rect(img, rng.uniform(bb[0], bb[2]), rng.uniform(bb[1], bb[3]), 1, 1, acc if j % 3 else K['white'])
            wmood = 'squint'
    elif ch == 'score':
        inf, bb = put(img, remo.remo, pose_for('look', u, t), 48); occ.append(bb)
        items = [('ENCOLHER', 62.6, 'no'), ('PAUSAR', 64.6, 'ok'), ('ELÉTRICO', 66.2, 'ok'), ('A VOLTA', 68.9, 'half')]
        y0 = 170
        for i, (nm, ta, kd) in enumerate(items):
            if t >= ta - 0.8:
                y = y0 + i * 20
                ep.text(img, nm, 78, y, K['white'], 2, record=False)
                if t >= ta: mark(img, kd, 206, y)
        occ.append((76, 168, 222, 252))
        wmood = 'ok'
    elif ch == 'joke':
        if u < 4.8:   # entalado, andando às cegas
            inf, bb = put(img, remo.remo, pose_for('blind', u, t), 80 + 20 * math.sin(u * 0.9)); occ.append(bb)
            occ.append(ball_on_head(img, inf, bb, t, acc))
            wmood = 'squint'
        else:   # "a não ser que..." -> a bola acende e solta o monstrinho: volta pro começo
            k = u - 4.8
            inf, bb = put(img, remo.remo, pose_for('look', k, t), X); occ.append(bb)
            op = cl((k - 0.6) / 0.6)
            occ.append(obj(img, bichos.esfera, {'open': round(op * 4) / 4}, 1.5, 0.5, 168, GROUND))
            if k > 1.2:
                hop = abs(math.sin(q12(t) * 5)) * 10
                occ.append(obj(img, bichos.faisca, {'t': q12(t), 'lit': 1.0}, 1.6, 0.6, 168, GROUND - 26 - hop))
            if 0.3 < k < 0.5: flash = 1
            wmood = 'wow'
    # ======== Watt ========
    if t >= 1.6:
        box = ep.watt(img, 30, 146, t, wmood, 1, needle_at(t) + 0.03 * math.sin(t * 3))
        occ.append(box)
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
    here = os.path.dirname(os.path.abspath(__file__))
    if '--frames' in sys.argv:
        os.makedirs(os.path.join(here, 'stills'), exist_ok=True)
        for ts in sys.argv[sys.argv.index('--frames') + 1].split(','):
            Image.fromarray(upscale(frame(float(ts)))).save(os.path.join(here, 'stills', f'f{float(ts):06.2f}.png'))
        sys.exit()
    a = float(sys.argv[1]); b = float(sys.argv[2]); tag = sys.argv[3]
    out = os.path.join(here, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '2', '-b:v', '12M', '-minrate', '12M', '-maxrate', '12M', '-bufsize', '12M',
                          '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(frame(f / 30, chk).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(here, f'{tag}.pkl'), 'wb'))
    print('ok', p.returncode)
