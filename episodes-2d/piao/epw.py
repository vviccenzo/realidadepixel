"""E se um relógio te virasse alienígena? — episódio com voz, legenda com efeito de leitura e tentativas de transformação.
python3 epw.py --frames 1,9.5   |   python3 epw.py A B tag"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep, rig, rigsm, poses, aliens, aliens2, aliens3
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, keyp, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
ACCS = dict(hook='#ffb040', ch1='#5ad0a0', ch2='#e0503a', score='#ffd24a', joke='#ffb040')

SC = [(0.0, 7.4, 'yard', 'hook'), (7.4, 19.6, 'canyon', 'ch1'), (19.6, 32.85, 'savanna', 'ch1'), (32.85, 46.8, 'shop', 'ch1'),
      (46.8, 59.25, 'city', 'ch2'), (59.25, 72.35, 'garden', 'ch2'), (72.35, 82.95, 'yardn', 'score'), (82.95, 90.8, 'garden', 'joke')]
DURATION = 90.8
SEALS = {7.4: '1 OS PODERES', 46.8: '2 O PREÇO'}
LAB = [(0.0, 7.4, 'DÁ PRA VIRAR ALIENÍGENA?', None, 'white'),
       (8.6, 15.3, 'JATO A 100 °C', None, 'acc'), (15.3, 19.6, 'E NO HUMANO?', 'A PELE NÃO AGUENTA', 'white'),
       (19.6, 25.2, '93 KM/H', 'GUEPARDO NA NATUREZA', 'acc'), (25.2, 28.8, 'HUMANO: METADE', None, 'white'), (28.8, 32.85, 'OUTRAS PERNAS', 'OUTROS MÚSCULOS', 'white'),
       (32.85, 36.3, '4 BRAÇOS?', None, 'white'), (36.3, 41.0, 'POLEGAR DE ROBÔ', 'COMANDADO PELO PÉ', 'acc'), (41.0, 44.7, 'DE 3 A 96 ANOS', None, 'acc'), (44.7, 46.8, 'FUNCIONA', None, 'acc'),
       (48.0, 56.5, '10 M = 2 ELEFANTES', None, 'acc'), (56.5, 59.25, 'DE ONDE VEM A MASSA?', None, 'white'),
       (60.4, 64.7, 'CRISÁLIDA: ~2 SEMANAS', None, 'acc'), (64.7, 69.2, 'VOCÊ: 80 G POR DIA', None, 'acc'), (69.2, 72.35, 'EM 1 SEGUNDO?', 'NEM PERTO', 'white'),
       (72.35, 81.8, 'PLACAR DO WATT', None, 'white'), (81.8, 82.95, '1 DE 5', None, 'acc')]
# agulha do Watt: muda a cada poder
NEEDLE = [(0, 0.5), (13.0, 0.36), (28.4, 0.22), (45.3, 0.62), (57.0, 0.38), (71.4, 0.18)]
def needle_at(t):
    v = NEEDLE[0][1]; prev = v
    for a, n in NEEDLE:
        if t >= a: prev, v = v, n; ta = a
    u = cl((t - ta) / 0.4) if t >= NEEDLE[1][0] else 1
    return lerp(prev, v, ease(u)) if t >= NEEDLE[1][0] else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- sprites (canvas por personagem) ----------------
SIZES = {'corisco': (150, 130), 'stone_full': (130, 150), 'quadrimano': (130, 120), 'multiarm': (110, 110)}
_SP = {}
def sprite(build, pose, scale, yaw, flip=False):
    W, H = SIZES.get(build.__name__, (100, 110))
    W, H = int(W * max(1, scale / 0.8)), int(H * max(1, scale / 0.8))
    key = (build.__name__, E._pkey(pose), scale, yaw, flip)
    if key not in _SP:
        im, info = rig.render(pose, yaw, size=(W, H), origin=(W // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SP[key] = (im, info, bot)
    return _SP[key]
E.sprite = sprite
RS = 0.8
def put(img, build, pose, x, ground=GROUND, flip=False, scale=RS, rot=0, shadow=True, sq=1.0, yaw=None):
    if yaw is not None:
        old = E.YAW; E.YAW = yaw
        r = E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq); E.YAW = old; return r
    return E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq)
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
WATCHUP = P(armL=(1.3, 0.25, 1.9), head=(0.25, -0.25, 0), chest=(0.05, -0.1, 0), armR=(0.9, 0.2, 1.6))

# ---------------- tentativa de transformação ----------------
FULL = dict(ember=(aliens2.ember_full, poses.KEY['AÇÃO'], 1.0), swift=(aliens3.corisco, None, 0.9), quad=(aliens3.quadrimano, aliens3.QUAD_POSE, 0.85),
            stone=(aliens2.stone_full, poses.KEY['PARADO'], 0.82))
MID = dict(ember=(aliens2.mid('ember'), poses.KEY['ANTECIPAÇÃO']), swift=(aliens3.corisco_mid, aliens3.CORISCO_RUN), quad=(aliens3.quad_mid, aliens3.QUAD_POSE),
           stone=(aliens2.mid('stone'), IDLE))
def transform(img, kind, x, u, t, acc, hold=1.5):
    """u = tempo desde o toque. 0-0.35 levanta o pulso; flash; meio; alienígena; falha. Devolve (info, bbox, flash)"""
    flash = 0
    if u < 0.35:
        inf, bb = put(img, aliens.recruit_w, mixp(breathe(IDLE, t), WATCHUP, ease(u / 0.25)), x)
        if u > 0.2:
            wx, wy = inf['wrL']; disc(img, wx, wy, 3 + (u - 0.2) * 40, acc)
        return inf, bb, 0
    if u < 0.45: flash = 1
    if u < 0.85:
        b, p = MID[kind]
        inf, bb = put(img, b, dict(p, ph=t * 8) if kind == 'swift' else p, x)
    elif u < 0.85 + hold:
        b, p, sc = FULL[kind]
        if kind == 'swift': p = dict(ph=q12(t) * 9)
        sc2 = sc * RS / 0.8 * (1 if kind != 'stone' else 1.0 + 0.22 * round(ease((u - 0.85) / 1.2) * 6) / 6)
        inf, bb = put(img, b, p if kind != 'swift' else p, x, scale=sc2, yaw=0.45 if kind in ('quad', 'stone') else None)
        rng = np.random.default_rng(int(t * 15))
        for j in range(10):   # brilhos
            rect(img, rng.uniform(bb[0] - 6, bb[2] + 6), rng.uniform(bb[1] - 6, bb[3]), 2, 2, acc if j % 2 else K['white'])
    elif u < 0.85 + hold + 0.45:   # falha: pisca entre alien, meio e humano
        f = int(u * 20) % 3
        if f == 0:
            b, p, sc = FULL[kind]; inf, bb = put(img, b, dict(ph=0) if kind == 'swift' else p, x, scale=sc * RS / 0.8 * (1.22 if kind == 'stone' else 1), yaw=0.45 if kind in ('quad', 'stone') else None)
        elif f == 1:
            b, p = MID[kind]; inf, bb = put(img, b, p, x)
        else:
            inf, bb = put(img, aliens.recruit_w, IDLE, x)
        for j in range(4): rect(img, bb[0] - 4, bb[1] + (j * 23 + int(t * 90)) % max(1, bb[3] - bb[1]), bb[2] - bb[0] + 8, 2, acc)
    else:
        return None
    return inf, bb, flash

def smoke(img, x, y, t, k=1.0):
    for j in range(6):
        ph = (t * 0.9 + j / 6) % 1
        disc(img, x + math.sin(t * 3 + j) * 4 + ph * 6, y - ph * 40, (2 + ph * 6) * k, K['st1'] if ph < 0.6 else K['haze'])

# ---------------- cenários ----------------
def floor(img, top, c1, c2, c3): E.floor(img, top, c1, c2, c3)
def build_yard(night):
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (120, 'b1'), (200, 'purp')] if night else [(0, 'deep'), (100, 'purp'), (160, 'f0'), (205, 'f1')])
    if night: disc(img, 60, 120, 11, K['f2']); disc(img, 64, 117, 10, K['b0'])
    rng = np.random.default_rng(5)
    for k in range(9):   # pilhas de sucata
        cx = int(rng.uniform(-10, AW + 10)); h = int(rng.uniform(30, 70)); w = int(rng.uniform(40, 80))
        pile = ((xx - cx) / w) ** 2 + ((yy - (GROUND + 4)) / h) ** 2 <= 1
        img[pile] = K['deep' if not night else 'b0']
        for j in range(8):
            px_, py_ = cx + rng.uniform(-w * 0.6, w * 0.6), GROUND - rng.uniform(4, h * 0.8)
            rect(img, px_, py_, rng.uniform(5, 14), rng.uniform(3, 8), K[['purp', 'st0', 'br0'][j % 3]] if not night else K[['b1', 'st0', 'deep'][j % 3]])
    # carcaça de carro e pneus
    rect(img, 170, GROUND - 26, 60, 18, K['st0']); rect(img, 180, GROUND - 38, 34, 14, K['st0']); rect(img, 184, GROUND - 35, 12, 8, K['b1'])
    for wx in (180, 218): disc(img, wx, GROUND - 6, 7, K['ink']); disc(img, wx, GROUND - 6, 3, K['st0'])
    floor(img, GROUND, 'br1' if not night else 'deep', 'br0' if not night else 'b0', 'deep' if not night else 'ink')
    for k in range(50):
        rect(img, rng.uniform(0, AW), rng.uniform(GROUND + 3, AH - 4), rng.integers(2, 6), 2, K['br2' if not night else 'purp'])
    return img
def build_canyon():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'f1'), (90, 'f2'), (150, 'sk2')])
    for k, (c, base, amp, fr) in enumerate((('sk0', 190, 30, 0.03), ('f0', 215, 22, 0.05), ('br1', 240, 14, 0.07))):
        top = base + amp * np.sin(xx * fr + k) + 8 * np.sign(np.sin(xx * fr * 3 + k))
        img[yy >= top] = K[c]
    for x0 in (20, 210):   # paredões
        w = 50
        wall = (xx > x0) & (xx < x0 + w) & (yy > 110 + 10 * np.sin(yy * 0.1))
        img[wall] = K['f0']; img[wall & ((yy // 12) % 2 == 0)] = K['sk0']
    floor(img, GROUND, 'sk0', 'br1', 'br0')
    return img
def build_savanna():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b2'), (100, 'b3'), (170, 'f2')])
    disc(img, 200, 150, 16, K['white'])
    img[yy >= 222 + 4 * np.sin(xx * 0.04)] = K['sk1']
    for tx in (40, 150, 240):   # acácias
        rect(img, tx, 200, 3, 26, K['br0']); rect(img, tx - 16, 194, 34, 6, K['br0']); rect(img, tx - 12, 190, 26, 4, K['br1'])
    floor(img, GROUND, 'sk1', 'br2', 'br1')
    img[(yy > GROUND) & (yy < GROUND + 18) & ((xx * 7 + yy * 3) % 11 == 0)] = K['br2']
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['b0']
    rect(img, 176, 120, 70, 40, K['ink']); rect(img, 178, 122, 66, 36, K['st0'])   # painel de ferramentas
    for k in range(6): rect(img, 182 + k * 10, 126, 3, 22, K['st2'])
    rect(img, 150, 214, 90, 6, K['br1']); rect(img, 156, 220, 4, 42, K['br0']); rect(img, 230, 220, 4, 42, K['br0'])   # bancada
    rect(img, 170, 200, 16, 14, K['f1']); rect(img, 196, 204, 12, 10, K['b3'])
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_city():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'deep'), (110, 'purp'), (190, 'f0')])
    rng = np.random.default_rng(9); x = 0
    while x < AW:
        w = int(rng.integers(24, 46)); h = int(rng.integers(60, 150)); top = GROUND - h
        img[top:GROUND, x:x + w] = K['b0']
        for wy in range(top + 6, GROUND - 8, 10):
            for wx in range(x + 4, x + w - 4, 8):
                if rng.random() < 0.5: img[wy:wy + 4, wx:wx + 3] = K['f2']
        x += w + int(rng.integers(2, 8))
    floor(img, GROUND, 'st0', 'deep', 'ink')
    for k in range(0, AW, 30): rect(img, k, GROUND + 10, 14, 2, K['f2'])
    return img
def build_garden():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b3'), (120, 'b4')])
    for k, c in enumerate(('b2', 'b1')):
        img[yy >= 200 + k * 20 + 6 * np.sin(xx * 0.05 + k)] = K[c]
    # galho
    for k in range(120): rect(img, 140 + k * 1.1, 128 - k * 0.12, 3, 5, K['br0'])
    rect(img, 136, 120, 8, 142, K['br0']); rect(img, 138, 120, 2, 142, K['br1'])
    for (fx, fy) in ((40, 240), (70, 250), (236, 244)):   # flores
        rect(img, fx, fy, 2, GROUND - fy, K['b1']); disc(img, fx + 1, fy, 4, K['f1']); disc(img, fx + 1, fy, 1.5, K['f2'])
    floor(img, GROUND, 'br2', 'br1', 'br0')
    return img
BG = dict(yard=build_yard(False), yardn=build_yard(True), canyon=build_canyon(), savanna=build_savanna(), shop=build_shop(), city=build_city(), garden=build_garden())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('yard', 'canyon'):
        for k in range(30):
            x = (rng.uniform(0, AW) + t * rng.uniform(10, 30)) % AW; y = rng.uniform(150, GROUND)
            rect(img, x, y, 2, 1, K['f2'] if place == 'yard' else K['sk2'])
    elif place in ('yardn',):
        for i in range(30):
            if int(t * 4 + i * 3) % 9 == 0: img[int(rng.uniform(0, 110)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'savanna':
        for k in range(30):
            x = (rng.uniform(0, AW) + t * rng.uniform(30, 60)) % AW; rect(img, x, rng.uniform(GROUND - 4, GROUND + 6), 3, 1, K['f2'])
        for k in range(3):
            x = (k * 100 + t * 6) % (AW + 60) - 30; rect(img, x, 80 + k * 18, 36, 6, K['b4'])
    elif place == 'city':
        for k in range(20):
            if int(t * 3 + k) % 5: img[int(rng.uniform(120, 250)), int(rng.uniform(0, AW))] = K['f2']
    elif place == 'garden':
        for k in range(3):   # borboletas
            bx = (k * 90 + t * 20) % (AW + 20) - 10; by = 170 + 20 * math.sin(t * 2 + k)
            w_ = 2 + 2 * abs(math.sin(t * 12 + k)); rect(img, bx - w_, by - 2, w_, 4, K['f1']); rect(img, bx + 1, by - 2, w_, 4, K['f1'])
    elif place == 'shop':
        for k in range(10):
            x = (rng.uniform(0, AW) + math.sin(t + k) * 6) % AW; img[int((rng.uniform(80, GROUND) + t * 4) % (GROUND - 80) + 80), int(x)] = K['b3']

# ---------------- objetos ----------------
def elephant(img, x, y, s=1.0):
    bw, bh = 20 * s, 12 * s; cy = y - 10 * s - bh
    for lx in (-bw + 4 * s, -bw + 11 * s, bw - 11 * s, bw - 4 * s): rect(img, x + lx - 3 * s, y - 12 * s, 6 * s, 12 * s, K['st0'])
    body = ((xx - x) / bw) ** 2 + ((yy - cy) / bh) ** 2 <= 1
    img[body] = K['st1']; img[body & (yy < cy - bh * 0.3)] = K['st2']
    disc(img, x - bw - 2 * s, cy - 2 * s, 9 * s, K['st1']); disc(img, x - bw + 4 * s, cy - 2 * s, 7 * s, K['st0'])
    line(img, x - bw - 8 * s, cy, x - bw - 10 * s, cy + 14 * s, K['st1'], max(2, int(3 * s)))
    rect(img, x - bw - 6 * s, cy - 5 * s, 2, 2, K['ink'])
def scale_beam(img, cx, y, tilt, left, right):
    """balança: tilt>0 desce o lado esquerdo"""
    rect(img, cx - 2, y, 4, GROUND - y, K['st0']); rect(img, cx - 10, GROUND - 4, 20, 4, K['st0'])
    lx, ly, rx, ry = cx - 50, y + tilt * 10, cx + 50, y - tilt * 10
    line(img, lx, ly, rx, ry, K['st2'], 2)
    for (px_, py_, draw) in ((lx, ly, left), (rx, ry, right)):
        line(img, px_, py_, px_ - 16, py_ + 18, K['st1']); line(img, px_, py_, px_ + 16, py_ + 18, K['st1'])
        rect(img, px_ - 20, py_ + 18, 40, 3, K['st2'])
        if draw: draw(px_, py_ + 18)
def people_row(img, x0, y, acc, n):
    hs = [10, 14, 18, 20, 21, 21, 20, 19, 17]
    for i in range(min(n, len(hs))):
        h = hs[i]; x = x0 + i * 12
        disc(img, x, y - h, 2.5, acc); rect(img, x - 2, y - h + 2, 5, h - 6, acc); rect(img, x - 2, y - 4, 2, 4, acc); rect(img, x + 1, y - 4, 2, 4, acc)
    return (x0 - 4, y - 26, x0 + len(hs) * 12, y)
def calendar(img, x, y, n, acc):
    rect(img, x - 1, y - 1, 46, 36, K['ink']); rect(img, x, y, 44, 34, K['white']); rect(img, x, y, 44, 6, acc)
    s = str(n); draw_text(img, s, x + 22 - tw(s, 2) // 2, y + 12, K['ink'], 2)
    return (x - 1, y - 1, x + 45, y + 35)
def ruler(img, y, frac, acc, n=93):
    x0, x1 = 34, 220
    rect(img, x0, y, x1 - x0, 2, K['white'])
    for k in range(0, 101, 20):
        xk = x0 + (x1 - x0) * k / 100; rect(img, xk, y - 3, 1, 7, K['white'])
    rect(img, x0, y - 1, (x1 - x0) * frac, 4, acc)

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
    occ = []; shake = 0; flash = 0; wmood = 'ok'
    def R(r):
        nonlocal flash
        if r is None: return None
        inf, bb, fl = r; occ.append(bb); flash = max(flash, fl); return inf
    X = 70
    if place == 'yard':
        p = mixp(breathe(IDLE, t), WATCHUP, 1.0 if t < 3.0 else max(0, 1 - (t - 3.0) / 0.4))
        inf, bb = put(img, aliens.recruit_w, p, X); occ.append(bb)
        wx, wy = inf['wrL']
        if t < 3.0:   # holograma âmbar com as silhuetas trocando
            k = int(t * 2.5) % 4
            b = [aliens2.ember_full, aliens3.corisco, aliens3.quadrimano, aliens2.stone_full][k]
            pp = [poses.KEY['AÇÃO'], dict(ph=0), aliens3.QUAD_POSE, IDLE][k]
            im, _, bot = sprite(b, pp, 0.6, 0.45)
            a = im[..., 3] > 0; ys, xs_ = np.nonzero(a)
            ox_, oy_ = 150 - im.shape[1] // 2, 236 - bot
            sel = (ys % 2 == 0)
            img[np.clip(oy_ + ys[sel], 0, AH - 1), np.clip(ox_ + xs_[sel], 0, AW - 1)] = acc
            line(img, wx, wy, 120, 230, acc); line(img, wx, wy, 120, 160, acc)
            occ.append((ox_, oy_ + ys.min(), ox_ + im.shape[1], 240))
            disc(img, wx, wy, 3 + (int(t * 10) % 2), K['f2'])
        else:
            for j in range(4): disc(img, 150 + j * 18, 220, 6, K['deep']); qmark(img, 146 + j * 18, 212, acc) if j == 1 else None
        wmood = 'wow' if t < 3 else 'ok'
    elif place == 'canyon':
        r = transform(img, 'ember', X, u - 0.3, t, acc)
        if r is None:
            act = 'recoil' if 9.0 < u < 10.4 else 'idle'
            inf, bb = put(img, aliens.recruit_w, pose_for(act, u - 9.0, t), X); occ.append(bb)
            if u < 9.0: smoke(img, inf['wrL'][0], inf['wrL'][1], t)
            if 8.5 < u < 12.2:   # jato toca a mão
                for j in range(14): disc(img, 160 - j * 5, 236 + math.sin(t * 20 + j) * 2, 2 + j % 3, K['white'] if j % 2 else K['f2'])
        else: R(r)
        # besouro com jato em rajadas
        if u >= 3.4:
            jet = 1.0 if (int(t * 12) % 3 != 0 and u > 3.8) else 0.0
            im, _, bot = sprite(aliens.beetle, {'jet': jet}, 2.2, math.pi / 2 * 0.85, True)
            blit(img, im, 190 - im.shape[1] // 2, GROUND - bot); occ.append((150, GROUND - 40, 225, GROUND))
            if jet:
                for j in range(8): disc(img, 150 - j * 6, 246 - j * 1.5, 3 + j * 0.6, K['white'] if j % 2 else K['st2'])
        wmood = 'wow' if 0.6 < u < 2.6 else ('squint' if u > 8 else 'ok')
    elif place == 'savanna':
        r = transform(img, 'swift', X, u - 0.1, t, acc)
        if r is not None: R(r)
        elif u < 5.6:
            inf, bb = put(img, aliens.recruit_w, breathe(IDLE, t), X); occ.append(bb); smoke(img, inf['wrL'][0], inf['wrL'][1], t, 0.7)
        if 2.6 < u < 6.0:   # guepardo cruza
            v = (u - 2.6) / 1.6
            cx_ = lerp(300, -60, v % 1.0) if v < 2 else -60
            im, _, bot = sprite(aliens.cheetah, {'t': q12(t) * 2}, 1.3, math.pi / 2 * 0.8, True)
            blit(img, im, cx_ - im.shape[1] // 2, GROUND - bot)
            for j in range(5): rect(img, cx_ + 40 + j * 8, 224 + j * 5, 14, 1, K['white'])
            occ.append((cx_ - 50, GROUND - 46, cx_ + 50, GROUND))
        if u >= 2.6: ruler(img, 256, 1.0 if u < 5.6 else 1.0, K['st2'])
        if u >= 5.6:   # recruta corre e para na metade
            run = cl((u - 5.6) / 3.0)
            frac = 0.48 * ease(run)
            ruler(img, 256, frac, acc)
            x = 34 + 186 * frac
            act = 'walk' if run < 1 else 'strain'
            inf, bb = put(img, aliens.recruit_w, pose_for(act, u * (2.0 if act == 'walk' else 1), t), x); occ.append(bb)
            wmood = 'squint' if run >= 1 else 'ok'
    elif place == 'shop':
        r = transform(img, 'quad', X, u - 0.15, t, acc)
        if r is not None: R(r)
        else:
            k = cl((u - 3.4) / 0.6)
            inf, bb = put(img, aliens.multiarm, breathe(IDLE, t), X); occ.append(bb)
            for sg, a_ in ((-1, 0), (1, 1)):   # sensores nos dedões
                fx, fy = inf['anL' if sg < 0 else 'anR']
                disc(img, fx + 6, GROUND + 2, 3, acc if int(t * 4 + a_) % 2 else K['b3'])
            if u > 8.2: occ.append(people_row(img, 120, 250, acc, int((u - 8.2) * 4) + 1))
            if u > 11.9:
                wmood = 'wow'
                for j in range(8): rect(img, 120 + j * 12, 200 - (t * 30 + j * 7) % 30, 2, 2, K['f2'])
    elif place == 'city':
        r = transform(img, 'stone', 100, u - 0.2, t, acc, hold=6.3)
        if r is not None: R(r)
        else:
            inf, bb = put(img, aliens.recruit_w, pose_for('shrug', u, t), 60); occ.append(bb)
            if u < 9.8:
                rng = np.random.default_rng(int(t * 20))
                for j in range(14): rect(img, rng.uniform(40, 160), lerp(160, GROUND, (u - 9.0) * 1.3) - rng.uniform(0, 40), 4, 4, K['st1'])
            wmood = 'squint'
        if 7.6 < u < 9.5:   # balança: colosso x 2 elefantes
            def L_(px_, py_): rect(img, px_ - 10, py_ - 16, 20, 16, K['st1']); draw_text(img, '13 T', px_ - 22, py_ - 34, K['white'], 2)
            def R_(px_, py_): elephant(img, px_ - 8, py_, 0.55); elephant(img, px_ + 12, py_, 0.55)
            scale_beam(img, 170, 196, 0.0, L_, R_); occ.append((110, 170, 232, GROUND))
    elif place == 'garden':
        if ch == 'ch2':
            # crisálida pendurada e calendário
            im, _, bot = sprite(aliens.chrysalis, {}, 1.6, 0.3)
            top = np.nonzero((im[..., 3] > 0).any(1))[0].min()
            blit(img, im, 200 - im.shape[1] // 2, 124 - top)
            if 1.1 <= u < 5.4: occ.append(calendar(img, 176, 196, max(1, min(14, int((u - 1.1) / 3.9 * 14) + 1)), acc))
            act = 'idle' if u < 9.9 else 'strain'
            p = pose_for(act, u, t) if u < 9.9 else mixp(breathe(IDLE, t), WATCHUP, 1.0)
            inf, bb = put(img, aliens.recruit_w, p, 70); occ.append(bb)
            occ.append((180, 110, 222, 200))
            if 5.4 <= u < 9.9:   # prato com 80 g
                rect(img, 110, 250, 40, 3, K['st2']); rect(img, 126, 236, 8, 14, K['st0'])
                rect(img, 116, 240, 26, 10, K['f0']); draw_text(img, '80 G', 106, 220, K['white'], 2); occ.append((104, 218, 156, 254))
            if u >= 9.9:
                wx, wy = inf['wrL']; disc(img, wx, wy, 2, K['deep']); qmark(img, wx + 6, wy - 20, K['white']); wmood = 'squint'
        else:   # piada: vira crisálida e o loop volta pro gancho
            if u < 0.3:
                inf, bb = put(img, aliens.recruit_w, mixp(breathe(IDLE, t), WATCHUP, ease(u / 0.25)), 110); occ.append(bb)
            elif u < 0.4: flash = 1
            else:
                sh_ = int(2 * math.sin(t * 40)) if u > 5.8 else 0
                im, _, bot = sprite(aliens.chrysalis, {}, 3.0, 0.3)
                a_ = im[..., 3] > 0; top = np.nonzero(a_.any(1))[0].min(); ys_, xs_ = np.nonzero(a_)
                X0, Y0 = 196 - im.shape[1] // 2 + sh_, 124 - top
                blit(img, im, X0, Y0)
                cy_ = Y0 + int(np.percentile(ys_, 30)); rect(img, 186 + sh_, cy_, 20, 5, K['br1'])   # topete do recruta
                occ.append((X0 + xs_.min(), Y0 + ys_.min(), X0 + xs_.max(), Y0 + ys_.max()))
                # placa
                rect(img, 32, 190, 122, 44, K['ink']); rect(img, 34, 192, 118, 40, K['br2']); rect(img, 90, 234, 4, GROUND - 234, K['br0'])
                draw_text(img, 'VOLTO EM', 93 - tw('VOLTO EM', 2) // 2, 196, K['ink'], 2); draw_text(img, '2 SEMANAS', 93 - tw('2 SEMANAS', 2) // 2, 214, K['ink'], 2)
                occ.append((32, 190, 154, GROUND))
                if u > 6.9: flash = 1   # "a não ser que..." -> volta pro começo
            wmood = 'wow'
    elif place == 'yardn':
        inf, bb = put(img, aliens.recruit_w, pose_for('look', u, t), 48); occ.append(bb)
        items = [('FOGO', 74.3, False), ('VELOCIDADE', 75.8, False), ('GIGANTE', 77.2, False), ('1 SEGUNDO', 79.4, False), ('BRAÇO EXTRA', 81.2, True)]
        y0 = 170
        for i, (nm, ta, ok) in enumerate(items):
            if t >= ta - 0.6:
                y = y0 + i * 19
                ep.text(img, nm, 74, y, K['white'], 2, record=False)
                if t >= ta:
                    c = K['b4'] if ok else K['f0']
                    if ok: line(img, 206, y + 7, 210, y + 12, c, 3); line(img, 210, y + 12, 218, y + 1, c, 3)
                    else: line(img, 206, y + 1, 218, y + 12, c, 3); line(img, 218, y + 1, 206, y + 12, c, 3)
        occ.append((72, 168, 222, 262))
    # ======== Watt ========
    if t >= 1.6:
        if place == 'yardn':
            box = ep.watt(img, 30, 146, t, 'squint' if t < 81.2 else 'wow', s=1, needle=needle_at(t))
        else:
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
        img = (img.astype(np.uint16) * 3 // 4 + np.array(K['white'], np.uint16) // 4 * 1).astype(np.uint8)
        img = np.maximum(img, (img.astype(np.uint16) // 2 + 120).clip(0, 255).astype(np.uint8))
    if shake: img = np.roll(img, shake, 0)
    img = ep.quantize(img, ACCS[ch])
    if check is not None: check.append(dict(t=t, boxes=list(ep.BOXES), occ=[o for o in occ if o]))
    return img

def qmark(img, x, y, col): E.qmark(img, x, y, col)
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
