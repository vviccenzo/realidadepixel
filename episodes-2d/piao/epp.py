"""Dá pra um pião girar tão forte que vira arma? — episódio sem voz, legenda com efeito de leitura.
python3 epp.py --frames 1,9.5   |   python3 epp.py 0 80.2 full"""
import math, os, sys, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep, rig, remo, top
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
ACCS = dict(hook='#ff7a3a', ch1='#46d4ff', ch2='#c27aff', score='#ffd24a', joke='#ff7a3a')

SC = [(0.0, 7.71, 'roof', 'hook'), (7.71, 21.98, 'lab', 'ch1'), (21.98, 35.0, 'shop', 'ch1'), (35.0, 49.33, 'rink', 'ch2'),
      (49.33, 61.82, 'clinic', 'ch2'), (61.82, 74.15, 'arenan', 'score'), (74.15, 80.2, 'roof', 'joke')]
DURATION = 80.2
SEALS = {7.71: '1 O GIRO', 35.0: '2 O CORPO'}
LAB = [(0.0, 7.71, 'DÁ PRA UM PIÃO VIRAR ARMA?', None, 'white'),
       (8.91, 14.6, 'O GIRO MAIS RÁPIDO', 'UM GRÃO DE VIDRO', 'white'), (14.6, 17.7, '60 BILHÕES RPM', None, 'acc'),
       (17.7, 21.98, 'SÓ NO VÁCUO', 'PRESO POR LASER', 'white'),
       (22.0, 27.5, 'E PRA VIRAR ARMA?', 'ENERGIA = GIRO²', 'white'), (27.5, 31.2, '2X GIRO = 4X PANCADA', None, 'acc'),
       (31.2, 35.0, 'MAS PESA POUCOS GRAMAS', None, 'white'),
       (36.2, 40.2, 'E NO HUMANO?', None, 'white'), (40.2, 46.3, 'RECORDE: 342 RPM', 'PATINADORA DE 12 ANOS', 'acc'),
       (46.3, 49.33, 'REMO: BEM MENOS', None, 'white'),
       (49.4, 53.7, 'FERA NO PIÃO?', 'NÃO EXISTE', 'white'), (53.7, 58.8, '3 CANAIS NO OUVIDO', None, 'acc'),
       (58.8, 61.82, 'POR ISSO: TONTURA', None, 'white'),
       (61.82, 71.75, 'PLACAR DO WATT', None, 'white'), (71.75, 74.15, 'PIÃO 2 X REMO 0', None, 'acc'),
       (74.15, 80.2, 'MAIS UMA VEZ?', None, 'white')]
NEEDLE = [(0, 0.5), (14.8, 0.82), (18.0, 0.62), (29.2, 0.7), (33.1, 0.28), (46.8, 0.12), (56.8, 0.45), (71.8, 0.2)]
def needle_at(t):
    v = NEEDLE[0][1]; prev = v; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v = v, n; ta = a
    if ta == 0: return v
    return lerp(prev, v, ease(cl((t - ta) / 0.4)))
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- sprites ----------------
SIZES = {'top': (40, 30), 'launcher': (70, 26)}
_SP = {}
def sprite(build, pose, scale, yaw, flip=False):
    W, H = SIZES.get(build.__name__, (100, 110))
    W, H = int(W * max(1, scale)), int(H * max(1, scale))
    key = (build.__name__, E._pkey(pose), scale, round(yaw, 3), flip)
    if key not in _SP:
        im, info = rig.render(pose, yaw, size=(W, H), origin=(W // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SP[key] = (im, info, bot)
    return _SP[key]
E.sprite = sprite
RS = 0.8
def put(img, pose, x, ground=GROUND, flip=False, rot=0, shadow=True, sq=1.0, yaw=None, build=remo.remo):
    if yaw is not None:
        old = E.YAW; E.YAW = yaw
        r = E.put(img, build, pose, x, ground, flip, RS, rot, shadow, sq); E.YAW = old; return r
    return E.put(img, build, pose, x, ground, flip, RS, rot, shadow, sq)
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
HOLD = P(armR=(1.2, 0.2, 1.4), armL=(0.9, -0.2, 1.2), head=(0.15, 0, 0))

def spin_top(img, cx, ground, t, rate=1.0, scale=1.4, tilt=0.12, wob=0.0):
    """pião girando: ângulo quantizado em 6 passos dentro da simetria de 120°"""
    a = (int(t * 30 * rate) % 6) / 6 * (2 * math.pi / 3)
    tl = round((tilt + wob * math.sin(t * 9)) * 10) / 10
    im, _, bot = sprite(top.top, {'a': a, 'tilt': tl}, scale, 0.35)
    X = int(cx - im.shape[1] // 2); Y = int(ground - bot)
    ys, xs = np.nonzero(im[..., 3] > 0)
    rect(img, X + xs.min() + 2, ground - 1, xs.max() - xs.min() - 2, 2, K['ink'])
    blit(img, im, X, Y)
    if rate > 0.5:   # riscos de giro
        for j in range(3):
            ph = (t * 7 + j / 3) % 1
            line(img, cx - 14 * scale + ph * 28 * scale, Y + 8, cx - 10 * scale + ph * 28 * scale, Y + 9, K['white'])
    return (X + xs.min(), Y + ys.min(), X + xs.max(), Y + ys.max())
def launcher(img, x, y, pull):
    im, _, bot = sprite(top.launcher, {'pull': round(pull * 4) / 4}, 1.0, 0.5)
    blit(img, im, int(x - 20), int(y - bot + 6))
    ys, xs = np.nonzero(im[..., 3] > 0)
    return (int(x - 20) + xs.min(), int(y - bot + 6) + ys.min(), int(x - 20) + xs.max(), int(y - bot + 6) + ys.max())
def dish(img, cx, y, w, c1, c2, c3):
    """arena própria: bacia rasa octogonal com faixa de perigo"""
    m = (((xx - cx) / w) ** 2 + ((yy - y) / (w * 0.22)) ** 2) <= 1
    img[m & (yy >= y - 2)] = K[c1]
    img[(((xx - cx) / (w - 4)) ** 2 + ((yy - y + 1) / (w * 0.22 - 2)) ** 2 <= 1) & (yy >= y - 1)] = K[c2]
    inner = (((xx - cx) / (w * 0.75)) ** 2 + ((yy - y + 1) / (w * 0.15)) ** 2) <= 1
    img[inner] = K[c3]
    for k in range(8):
        a = k / 8 * 2 * math.pi
        rect(img, cx + math.cos(a) * (w - 3) - 1, y + math.sin(a) * w * 0.2 - 1, 3, 2, K['f1'])
    return (cx - w, y - int(w * 0.22), cx + w, y + int(w * 0.22))
def stars(img, x, y, t, n=3):
    for j in range(n):
        a = t * 5 + j * 2 * math.pi / n
        sx, sy = x + math.cos(a) * 12, y + math.sin(a) * 4
        rect(img, sx - 1, sy - 3, 3, 7, K['f2']); rect(img, sx - 3, sy - 1, 7, 3, K['f2'])

# ---------------- cenários ----------------
def build_roof(night=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'deep'), (90, 'purp'), (150, 'f0'), (190, 'f1')])
    disc(img, 200, 196, 16, K['f2'])
    rng = np.random.default_rng(3)
    x = -10
    while x < AW:   # prédios ao fundo
        w = int(rng.uniform(18, 40)); h = int(rng.uniform(40, 110))
        rect(img, x, 236 - h, w, h, K['purp'] if rng.random() < 0.5 else K['deep'])
        for wy in range(236 - h + 6, 230, 10):
            for wx in range(x + 4, x + w - 4, 8):
                if rng.random() < 0.3: rect(img, wx, wy, 3, 4, K['f2'])
        x += w + 2
    rect(img, 0, 236, AW, GROUND - 236, K['st0'])   # mureta
    for k in range(0, AW, 24): rect(img, k, 236, 2, GROUND - 236, K['deep'])
    rect(img, 18, 150, 3, 86, K['st0']); rect(img, 10, 150, 20, 10, K['st1'])   # caixa d'água
    E.floor(img, GROUND, 'st1', 'st0', 'deep')
    dish(img, 172, GROUND - 2, 46, 'st2', 'st1', 'b1')
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'ink'), (120, 'b0'), (200, 'deep')])
    for k in range(0, AW, 30): rect(img, k, 150, 2, GROUND - 150, K['b1'])   # painéis
    for k in range(6):
        rect(img, 8 + k * 44, 168, 24, 14, K['b1']); rect(img, 10 + k * 44, 170, 20, 3, K['b3'] if k % 2 else K['b2'])
    # mesa óptica e câmara de vácuo
    rect(img, 96, 232, 130, 30, K['st0']); rect(img, 96, 232, 130, 3, K['st2'])
    for k in range(100, 224, 8): img[240:258:6, k] = K['st1']
    m = ((xx - 162) / 30) ** 2 + ((yy - 212) / 24) ** 2 <= 1
    img[m & (yy < 232)] = (img[m & (yy < 232)] // 2 + np.array(K['b2']) // 2).astype(np.uint8)
    ring = (((xx - 162) / 30) ** 2 + ((yy - 212) / 24) ** 2 <= 1) & (((xx - 162) / 28) ** 2 + ((yy - 212) / 22) ** 2 > 1) & (yy < 232)
    img[ring] = K['b3']
    rect(img, 128, 228, 68, 5, K['st1'])
    E.floor(img, GROUND, 'b1', 'b0', 'ink')
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'br0'), (160, 'br1')])
    for y in range(150, 230, 8):   # pegboard
        for x in range(110, AW, 8): img[y, x] = K['br0']
    for k, (x, w) in enumerate([(120, 8), (140, 20), (176, 6), (200, 14)]):
        rect(img, x, 160, w, 3, K['st1']); rect(img, x + w // 2 - 1, 163, 3, 18 + k * 4, K['st2'])
    rect(img, 100, 232, 170, 8, K['br2']); rect(img, 104, 240, 6, GROUND - 240, K['br0']); rect(img, 256, 240, 6, GROUND - 240, K['br0'])
    rect(img, 0, 120, 60, 3, K['br2'])
    E.floor(img, GROUND, 'st1', 'st0', 'deep')
    return img
def build_rink():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (110, 'b1'), (180, 'b2')])
    for k in range(5):
        cx = 30 + k * 55; rect(img, cx - 8, 70, 16, 4, K['st1']); disc(img, cx, 78, 4, K['white'])
    rng = np.random.default_rng(8)
    for k in range(60): disc(img, rng.uniform(0, AW), rng.uniform(196, 222), 3, K[['b1', 'purp', 'deep'][k % 3]])   # arquibancada
    rect(img, 0, 224, AW, 14, K['white']); rect(img, 0, 236, AW, 2, K['b3'])   # muro da pista
    for k in range(0, AW, 40): rect(img, k, 226, 20, 4, K['f1'])
    E.floor(img, GROUND, 'b4', 'b3', 'b2')
    img[238:GROUND] = K['b4']
    for k in range(6): line(img, 10 + k * 50, 250, 40 + k * 50, 246, K['white'])
    return img
def build_clinic():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'sk2'), (200, 'sk1')])
    rect(img, 0, 200, AW, 4, K['b2'])
    for k in range(6): rect(img, 20 + k * 40, 120, 26, 2, K['sk1'])
    rect(img, 108, 150, 118, 92, K['ink']); rect(img, 110, 152, 114, 88, K['b0'])   # tela
    rect(img, 160, 242, 14, 20, K['st1']); rect(img, 146, GROUND - 2, 42, 2, K['st0'])
    E.floor(img, GROUND, 'sk1', 'sk0', 'br0')
    return img
def build_arenan():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'ink'), (130, 'b0'), (210, 'deep')])
    for k in range(3):   # holofotes
        cx = 50 + k * 85
        cone = (np.abs(xx - cx) < (yy - 60) * 0.22) & (yy > 60) & (yy < 236)
        img[cone] = (img[cone] // 2 + np.array(K['b1']) // 2).astype(np.uint8)
        rect(img, cx - 6, 56, 12, 6, K['st2'])
    rect(img, 0, 236, AW, GROUND - 236, K['deep'])
    E.floor(img, GROUND, 'st0', 'deep', 'ink')
    dish(img, 150, GROUND - 2, 64, 'st1', 'st0', 'b1')
    return img
BG = dict(roof=build_roof(), lab=build_lab(), shop=build_shop(), rink=build_rink(), clinic=build_clinic(), arenan=build_arenan())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'roof':
        for k in range(16):
            x = (rng.uniform(0, AW) + t * rng.uniform(8, 20)) % AW; rect(img, x, rng.uniform(150, 230), 2, 1, K['f2'])
    elif place == 'lab':
        for k in range(6):
            if int(t * 3 + k) % 4: rect(img, 10 + k * 44, 176, 3, 3, K['b4'])
    elif place == 'rink':
        for k in range(20):
            if int(t * 5 + k * 3) % 7 == 0: img[int(rng.uniform(196, 222)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'arenan':
        for k in range(20):
            if int(t * 4 + k * 3) % 9 == 0: img[int(rng.uniform(0, 120)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'shop':
        for k in range(10):
            img[int((rng.uniform(80, GROUND) + t * 4) % (GROUND - 80) + 80), int(rng.uniform(0, AW))] = K['br2']

def bar(img, x, y, h, col, lab):
    rect(img, x - 1, y - h - 1, 26, h + 2, K['ink']); rect(img, x, y - h, 24, h, col)
    rect(img, x + 2, y - h + 2, 4, h - 4, K['white'])
    ep.text(img, lab, x + 12 - tw(lab, 2) // 2, y + 4, K['white'], 2, record=False)

def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; shake = 0; flash = 0; wmood = 'ok'
    X = 70
    if place == 'roof' and ch == 'hook':
        if t < 2.4: p = breathe(HOLD, t); act = None
        elif t < 3.3: p = pose_for('pull', (t - 2.4) / 0.9, t)
        else: p = breathe(IDLE, t)
        inf, bb = put(img, p, X); occ.append(bb)
        wx, wy = inf['wrR']
        if t < 3.3:
            pull = cl((t - 2.4) / 0.6)
            occ.append(launcher(img, wx, wy, pull))
            if t < 2.6: spin_top(img, wx + 2, wy + 14, t, rate=0, scale=1.0)
        if 2.7 <= t < 3.3:   # voo do pião até a arena
            v = (t - 2.7) / 0.6
            cx = lerp(wx, 172, v); cy = lerp(wy + 10, GROUND - 4, v) - 30 * math.sin(v * math.pi)
            occ.append(spin_top(img, cx, cy, t, rate=2, scale=1.4))
        if t >= 3.3:
            occ.append(spin_top(img, 172 + 10 * math.sin(t * 3), GROUND - 4, t, rate=2.0, scale=1.4, wob=0.05))
            if t < 3.6: shake = 2
            for j in range(4):   # faíscas
                ph = (t * 3 + j / 4) % 1
                rect(img, 172 + 10 * math.sin(t * 3) + (j - 1.5) * 10 * ph * 3, GROUND - 6 - 10 * ph, 2, 2, K['f2'])
        wmood = 'wow' if 3.3 < t < 5 else 'ok'
    elif place == 'lab':
        inf, bb = put(img, pose_for('lookup' if u < 9 else 'look', u, t), 58); occ.append(bb)
        # lasers convergindo no grão
        gx, gy = 162, 210
        on = u > 1.0
        if on:
            for sx, sy in ((112, 196), (212, 196), (162, 236)):
                line(img, sx, sy, gx, gy, acc); line(img, sx, sy + 1, gx, gy + 1, K['white'])
            for sx, sy in ((112, 196), (212, 196)): rect(img, sx - 6, sy - 3, 8, 6, K['st2'])
            # o grão: halteres minúsculos que piscam (rápido demais pra ver)
            a = (t * 40) % math.pi
            for s_ in (-1, 1): disc(img, gx + s_ * 3 * math.cos(a), gy + s_ * 3 * math.sin(a), 1.5, K['white'])
            disc(img, gx, gy, 6 + (int(t * 12) % 2), acc) if int(t * 12) % 3 == 0 else None
            disc(img, gx, gy, 1, K['f2'])
        if 7.0 < u < 10.0:   # lupa mostrando que é um grãozinho
            disc(img, 196, 170, 13, K['ink']); disc(img, 196, 170, 11, K['b2'])
            for s_ in (-1, 1): disc(img, 196 + s_ * 5, 170, 4, K['white'])
            rect(img, 191, 169, 10, 3, K['white'])
            line(img, 186, 180, 166, 206, K['st2'])
        occ.append((128, 186, 214, 236))
        if u > 10.0:   # bomba de vácuo: medidor em zero
            rect(img, 196, 238, 22, 14, K['ink']); ep.text(img, '0', 203, 240, K['b4'], 2, record=False)
        wmood = 'wow' if 6.9 < u < 10 else 'ok'
    elif place == 'shop':
        # barras: giro 1x / 2x -> energia 1 / 4
        if 4.8 <= u < 9.2:
            bar(img, 128, 220, 14, K['st2'], '1X')
            k = cl((u - 6.6) / 0.6) if u > 6.6 else 0
            if u >= 5.4: bar(img, 168, 220, int(14 + 42 * ease(k)), acc, '2X')
            if k >= 1:
                ep.text(img, '4X', 198, 196, K['f2'], 2, record=False)
            occ.append((126, 158, 214, 240))
        inf, bb = put(img, pose_for('pull', cl((u - 9.0) / 0.8), t) if u > 9.0 else breathe(HOLD, t), 62); occ.append(bb)
        wx, wy = inf['wrR']
        if u < 9.8: occ.append(launcher(img, wx, wy, cl((u - 9.0) / 0.6)))
        if u >= 9.4:   # pião contra a lata
            v = cl((u - 9.4) / 0.8)
            cx = lerp(wx + 20, 196, ease(v))
            if u < 9.6: cx = wx + 20
            occ.append(spin_top(img, cx, 232, t, rate=1.6 if u < 11.5 else 0.6, scale=1.0, wob=0.1 if u > 11 else 0))
            # lata
            hit = u > 10.2
            dx = (1 if int(t * 20) % 2 else -1) if 10.2 < u < 10.6 else 0
            rect(img, 206 + dx, 212, 12, 20, K['st2']); rect(img, 206 + dx, 216, 12, 6, K['f0']); rect(img, 206 + dx, 212, 12, 2, K['white'])
            if hit and u < 10.8: ep.text(img, 'tic', 200, 196, K['white'], 2, record=False)
            occ.append((180, 194, 220, 234))
            wmood = 'squint' if u > 10.6 else 'ok'
            if u > 10.6:
                rect(img, 178, 238, 44, 14, K['ink']); ep.text(img, 'LEVE', 182, 240, K['f2'], 2, record=False); occ.append((178, 238, 222, 252))
    elif place == 'rink':
        fall = u > 11.7
        if not fall:
            spin = cl((u - 1.6) / 9.0)
            rate = 0.5 + 2.5 * spin if u > 1.6 else 0
            ang = (t * rate * 2 * math.pi) if u > 1.6 else 0.0
            yaw = round((E.YAW + ang) % (2 * math.pi) / (math.pi / 6)) * (math.pi / 6)
            p = breathe(IDLE, t) if u < 1.6 else P(armL=(0.3, 0.6, 1.4), armR=(0.3, -0.6, 1.4), head=(0.1, 0, 0))
            inf, bb = put(img, p, 92 + (2 * math.sin(t * 13) if u > 9 else 0), yaw=yaw); occ.append(bb)
            if u > 1.6:   # rastro de gelo
                for j in range(6):
                    a_ = t * 6 + j; rect(img, 92 + math.cos(a_) * 20, GROUND - 1 + math.sin(a_) * 3, 3, 1, K['white'])
        else:
            inf, bb = put(img, pose_for('recoil', 1.0, t), 100, rot=1 if u > 12.0 else 0); occ.append(bb)
            stars(img, 120, GROUND - 26, t); occ.append((100, GROUND - 34, 140, GROUND))
        # mostrador de rpm
        if u > 5.2:
            rec = u > 5.2
            rect(img, 150, 170, 72, 46, K['ink']); rect(img, 152, 172, 68, 42, K['b0'])
            ep.text(img, 'RECORDE', 158, 176, K['b3'], 1, record=False)
            ep.text(img, '342', 164, 186, acc, 3, record=False)
            if u > 11.3:
                ep.text(img, 'REMO: ??', 156, 206, K['f2'], 1, record=False)
            occ.append((150, 170, 222, 216))
        wmood = 'squint' if fall else ('wow' if 5.2 < u < 9 else 'ok')
    elif place == 'clinic':
        sw = 4 * math.sin(t * 2.2)
        inf, bb = put(img, pose_for('blind' if u < 3.5 else 'idle', u, t), 60 + sw, rot=0); occ.append(bb)
        hx_, hy_ = inf['head'] if 'head' in inf else (60, 170)
        stars(img, 60 + sw, bb[1] - 4, t); occ.append((44, bb[1] - 10, 80, bb[1] + 4))
        # holograma: cabeça de perfil + ouvido interno com 3 canais
        cx, cy = 166, 196
        hd = (((xx - cx) / 36) ** 2 + ((yy - cy + 4) / 34) ** 2 <= 1) | (((xx - cx + 36) / 7) ** 2 + ((yy - cy - 4) / 6) ** 2 <= 1) \
             | ((np.abs(xx - cx - 4) < 14) & (yy > cy + 20) & (yy < cy + 44))
        inside = hd & ~(np.roll(hd, 1, 0) & np.roll(hd, -1, 0) & np.roll(hd, 1, 1) & np.roll(hd, -1, 1))
        img[hd & ((yy + xx) % 3 == 0)] = K['b1']; img[inside] = K['b3']
        disc(img, cx - 20, cy - 8, 2, K['b3'])
        if u > 4.3:
            k = cl((u - 4.3) / 1.0)
            ex, ey = cx + 6, cy + 4
            def loop(ox, oy, rx, ry, col):
                for i in range(40):
                    a = i / 40 * 2 * math.pi
                    if i / 40 <= k: rect(img, ex + ox + math.cos(a) * rx, ey + oy + math.sin(a) * ry, 2, 2, col)
            loop(-8, -10, 9, 9, acc); loop(4, -14, 4, 10, K['f2']); loop(8, -2, 10, 4, K['b4'])
            disc(img, ex + 14, ey + 10, 5, K['b2']); rect(img, ex + 14, ey + 10, 8, 3, K['b2'])
            if u > 5.8:   # fluido girando dentro
                for j in range(5):
                    a = t * 6 + j * 1.2; rect(img, ex - 8 + math.cos(a) * 8, ey - 10 + math.sin(a) * 8, 2, 2, K['white'])
            if u > 7.5:
                for j, nm in enumerate(('1', '2', '3')):
                    ep.text(img, nm, [ex - 26, ex + 2, ex + 22][j], [ey - 28, ey - 34, ey - 12][j], K['white'], 1, record=False)
        occ.append((cx - 42, cy - 40, cx + 42, cy + 46))
        wmood = 'squint' if u < 7 else 'ok'
    elif place == 'arenan':
        tcx = 150 + 30 * math.sin(t * 1.6)
        tb = spin_top(img, tcx, GROUND - 6, t, rate=1.6, scale=1.3)
        if t >= 71.75:   # coroa do vencedor
            cy_ = tb[1] - 12 - int(abs(math.sin(t * 5)) * 3)
            rect(img, tcx - 8, cy_ + 4, 16, 6, K['f2'])
            for dx_ in (-8, -2, 4): rect(img, tcx + dx_, cy_, 4, 4, K['f2'])
            rect(img, tcx - 2, cy_ + 6, 4, 2, K['f0'])
        inf, bb = put(img, pose_for('look', u, t), 48); occ.append(bb)
        items = [('GIRO', 64.9, 'SÓ LAB'), ('ARMA', 67.8, 'PESADO'), ('FERA', 71.0, 'X')]
        y0 = 162
        for i, (nm, ta, res) in enumerate(items):
            if t >= ta - 1.4:
                y = y0 + i * 22
                ep.text(img, nm, 74, y, K['white'], 2, record=False)
                if t >= ta:
                    if res == 'X':
                        c = K['f0']; line(img, 206, y + 1, 218, y + 12, c, 3); line(img, 218, y + 1, 206, y + 12, c, 3)
                    else:
                        w = tw(res, 2) + 6
                        rect(img, 222 - w, y - 1, w, 18, acc); draw_text(img, res, 225 - w, y + 1, K['ink'], 2)
        occ.append((72, 158, 224, 226))
    elif place == 'roof':   # piada: o Remo tenta virar o pião
        k = cl((u - 0.6) / 3.6)
        rate = 0.5 + 4 * k
        yaw = round((E.YAW + t * rate * 2 * math.pi) % (2 * math.pi) / (math.pi / 6)) * (math.pi / 6)
        p = P(armL=(0.3, 0.6, 1.4), armR=(0.3, -0.6, 1.4), head=(0.1, 0, 0)) if u > 0.6 else breathe(IDLE, t)
        sq_ = 1.0 - 0.25 * ease(cl((u - 3.0) / 1.6))
        inf, bb = put(img, p, 100, yaw=yaw if u > 0.6 else None, sq=sq_); occ.append(bb)
        stars(img, 100, bb[1] - 4, t, 2)
        if u > 1.6:   # vira um borrão-pião
            for j in range(6):
                ph = (t * 5 + j / 6) % 1
                line(img, 70 + 60 * ph, bb[1] + 20 + j * 10, 80 + 60 * ph, bb[1] + 21 + j * 10, K['white'])
        occ.append(spin_top(img, 172, GROUND - 4, t, rate=0.4, scale=1.4, wob=0.25))
        if u > 3.4:   # ponta de pião debaixo do Remo
            rect(img, 97, GROUND - 6, 6, 6, K['st2'])
        if u > 5.3: flash = 1
        wmood = 'wow'
    # ======== Watt ========
    if t >= 1.6:
        mood = wmood if place != 'arenan' else ('squint' if t < 71.75 else 'wow')
        box = ep.watt(img, 30, 146, t, mood, 1, needle_at(t) + 0.03 * math.sin(t * 3))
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
    if shake: img = np.roll(img, shake, 0)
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
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M', '-maxrate', '12M', '-bufsize', '12M',
                          '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(frame(f / 30, chk).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(here, f'{tag}.pkl'), 'wb'))
    print('ok', p.returncode)
