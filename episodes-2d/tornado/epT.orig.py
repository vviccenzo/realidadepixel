"""Dá pra girar tão rápido que você vira um tornado? — sem voz, legenda com efeito de leitura.
python3 epT.py --frames 1,9.5   |   python3 epT.py 0 71.6 tag"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep, rig, poses, remo
from rig import V, sd_box, sd_ell, sd_capsule
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, keyp, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
ACCS = dict(hook='#ffb040', ch1='#5ad0a0', ch2='#a8dcff', ch3='#e0503a', score='#ffd24a', joke='#ffb040')
SC = [(0.0, 7.4, 'roof', 'hook'), (7.4, 20.7, 'rink', 'ch1'), (20.7, 26.7, 'ear', 'ch1'), (26.7, 32.9, 'plains', 'ch2'),
      (32.9, 43.3, 'shop', 'ch2'), (43.3, 54.9, 'centri', 'ch3'), (54.9, 63.4, 'roofn', 'score'), (63.4, 71.6, 'roof', 'joke')]
DURATION = 71.6
SEALS = {7.4: '1 O GIRO', 26.7: '2 O VENTO', 43.3: '3 O PREÇO'}
LAB = [(0.0, 7.4, 'DÁ PRA VIRAR TORNADO?', None, 'white'),
       (8.6, 14.1, '342 VOLTAS POR MINUTO', 'RECORDE NO GELO', 'acc'), (14.1, 20.7, 'E NO HUMANO COMUM?', 'TONTURA RÁPIDA', 'white'),
       (20.7, 26.7, 'O LÍQUIDO DO OUVIDO', 'CONTINUA GIRANDO', 'acc'),
       (27.9, 32.9, '486 KM/H', 'O TORNADO MAIS RÁPIDO', 'acc'), (32.9, 40.8, 'PRECISARIA DE', '1.300 VOLTAS POR MINUTO', 'white'),
       (40.8, 43.3, 'QUASE 4X O RECORDE', None, 'acc'),
       (44.5, 49.2, 'NA MÃO: ~1.900 G', None, 'acc'), (49.2, 54.9, 'E NO HUMANO?', '4,7 G JÁ PODE APAGAR', 'white'),
       (54.9, 61.7, 'PLACAR DO WATT', None, 'white'), (61.7, 63.4, '1 DE 3', None, 'acc'),
       (66.8, 71.6, 'TORNADO SÓ NA CABEÇA', None, 'acc')]
NEEDLE = [(0, 0.5), (11.0, 0.68), (17.5, 0.5), (23.0, 0.42), (30.0, 0.32), (38.5, 0.2), (47.0, 0.12), (53.0, 0.05)]
def needle_at(t):
    prev = v = NEEDLE[0][1]; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v, ta = v, n, a
    return lerp(prev, v, ease(cl((t - ta) / 0.5))) if ta > 0 else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- personagens ----------------
import aliens
aliens._m('faixa', ['#46282e', '#a8403e', '#e0503a', '#e07a44'])
aliens._m('vestido', ['#1e2e5e', '#3456a0', '#6e98d8', '#a8dcff'])
aliens._m('meia', ['#8a4e44', '#bf8c5c', '#e0a47c', '#fbe2a0'])
def ninja(P):
    """Remo de ninja: a roupa preta dele + faixa vermelha na testa com pontas voando"""
    L, J = remo.remo(P); hc, Rh = J['head'], J['Rhd']
    c = hc + Rh @ V(0, 3.0, 0)
    L.append(('faixa', lambda p, c=c: np.maximum(np.maximum(sd_ell(p, c, V(7.6, 1.6, 7.8), Rh), -sd_ell(p, c, V(6.9, 3.0, 7.1), Rh)), 0 * p[:, 0] - 0.0)))
    fl = P.get('flow') or 0.0
    for k, sg in ((0, 1), (1, -1)):
        a = hc + Rh @ V(sg * 1.5, 3.0, -7.5)
        L.append(('faixa', lambda p, a=a, sg=sg: sd_capsule(p, a, a + Rh @ V(sg * 2.5, -3 + 3 * fl, -6 - 3 * fl), 1.0, 0.6)))
    return L, J
def skater(P):
    """patinadora: vestido azul, meia-calça, coque"""
    L, J = rig.parts(P); out = []; nsc = 0
    for m, f in L:
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = 'pele'
        if m in ('wool', 'inside', 'cape'): continue
        out.append(({'robe': 'vestido', 'face': 'pele', 'skin': 'pele', 'leath': 'st', 'pants': 'meia', 'eye': 'eyeD'}.get(m, m), f))
    out = [(('wbone' if m == 'st' else m), f) for m, f in out]
    hc, Rh = J['head'], J['Rhd']
    out.append(('hairB', lambda p, c=hc + Rh @ V(0, 3.0, -1.4): sd_ell(p, c, V(6.6, 5.6, 6.8), Rh)))
    out.append(('hairB', lambda p, c=hc + Rh @ V(0, 7.6, -3.5): sd_ell(p, c, V(3.0, 3.0, 3.0), Rh)))
    return out, J
import aliens3   # registra materiais neon/wbone etc.
if 'wbone' not in rig.MAT: aliens._m('wbone', ['#46282e', '#946244', '#d4dce6', '#fff8e7'])

SIZES = {}
_SP = {}
def sprite(build, pose, scale, yaw, flip=False):
    W, H = (100, 112)
    key = (build.__name__, E._pkey(pose), scale, round(yaw, 3), flip)
    if key not in _SP:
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
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
ARMS_OUT = P(armL=(0.1, 1.45, 0.15), armR=(0.1, 1.45, 0.15), flow=1.0)
SKATE = P(armL=(1.2, 0.15, 2.3), armR=(1.2, 0.15, 2.3), legR=(0.35, -0.1, 1.3), legL=(0.0, 0.05, 0.0), head=(-0.1, 0, 0))
def spin_yaw(t, rps):
    return round((t * rps * 16) % 16) / 16 * 2 * math.pi
def dizzy(img, cx, cy, t, acc, n=3):
    for k in range(n):
        a = t * 5 + k * 2 * math.pi / n
        x = cx + math.cos(a) * 10; y = cy + math.sin(a) * 3
        rect(img, x - 1, y - 1, 3, 3, K['f2']); img[int(y), int(x)] = K['white']
def speedlines(img, cx, cy, h, t, col, n=8, r=22):
    for k in range(n):
        a = t * 14 + k * 2 * math.pi / n
        x = cx + math.cos(a) * r; y = cy - (k / n) * h
        w = 10 * abs(math.sin(a))
        rect(img, x - w / 2, y, w, 1, col)
def funnel(img, cx, ybot, h, wtop, t, col1, col2, wbot=6):
    for k in range(int(h)):
        u = k / h; y = ybot - k
        w = lerp(wbot, wtop, u ** 1.6) + 2 * math.sin(t * 6 + k * 0.2)
        x0 = cx + 4 * math.sin(u * 3 + t * 2)
        rect(img, x0 - w, y, 2 * w, 1, col1)
        ph = (k * 0.5 + t * 30) % 8
        if ph < 2: rect(img, x0 - w + (t * 60 + k * 7) % (2 * w + 1), y, 3, 1, col2)

# ---------------- cenários ----------------
def floor(img, top, c1, c2, c3): E.floor(img, top, c1, c2, c3)
def build_roof(night):
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (110, 'b1'), (190, 'purp')] if night else [(0, 'deep'), (100, 'purp'), (160, 'f0'), (205, 'f1')])
    if night: disc(img, 205, 118, 11, K['f2']); disc(img, 209, 115, 10, K['b0'])
    # montanhas e pagode distante
    mt = yy >= 215 + 18 * np.abs(np.sin(xx * 0.022 + 1)) - 10 * np.sin(xx * 0.05)
    img[mt] = K['deep' if not night else 'b0']
    for k in range(4):
        w = 26 - k * 5; y = 150 + k * 16
        rect(img, 200 - w, y, 2 * w, 3, K['ink']); rect(img, 200 - w + 6, y + 3, 2 * w - 12, 13, K['deep' if not night else 'b0'])
    # telhado do dojo onde ficam os personagens
    roof = (yy >= GROUND) & (yy < GROUND + 14)
    img[yy >= GROUND] = K['ink']
    img[roof & (((xx // 6) % 2) == 0)] = K['br0']; img[roof & (((xx // 6) % 2) == 1)] = K['br1']
    img[(yy >= GROUND) & (yy < GROUND + 2)] = K['f0' if not night else 'b2']
    img[(yy > GROUND + 14) & (yy < GROUND + 18)] = K['br0']
    for lx in (34, 236):   # lanternas
        rect(img, lx, GROUND - 22, 2, 22, K['ink']); disc(img, lx + 1, GROUND - 26, 5, K['f1' if not night else 'f2'])
    img[yy > GROUND + 18] = K['deep' if not night else 'ink']
    return img
def build_rink():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (130, 'b1')])
    rng = np.random.default_rng(3)
    for k in range(400):   # público
        x, y = int(rng.uniform(0, AW)), int(rng.uniform(140, 222))
        img[y:y + 2, x:x + 2] = K[['b2', 'purp', 'f0', 'sk1', 'st1'][k % 5]]
    for k in range(5): rect(img, 30 + k * 50, 96, 4, 40, K['ink']); disc(img, 32 + k * 50, 100, 5, K['f2'])   # refletores
    rect(img, 0, 224, AW, 16, K['white']); rect(img, 0, 224, AW, 3, K['b2']); rect(img, 0, 236, AW, 2, K['f0'])   # placas do rinque
    img[yy >= 240] = K['b4']
    img[(yy >= 240) & ((xx + yy * 3) % 37 < 2)] = K['white']
    img[yy > GROUND + 20] = K['b3']; img[yy > GROUND + 60] = K['b2']
    return img
def build_ear():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b0']
    img[(yy % 24 == 0)] = K['b1']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_plains():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'ink'), (90, 'deep'), (150, 'purp'), (200, 'haze')])
    for k in range(5):   # nuvem de tempestade
        disc(img, 40 + k * 50, 96 + (k % 2) * 8, 34, K['deep'])
    img[yy >= 232 + 3 * np.sin(xx * 0.05)] = K['br1']
    floor(img, GROUND, 'br2', 'br1', 'br0')
    for fx in range(4, AW, 22):   # cerca
        rect(img, fx, GROUND - 14, 2, 14, K['br0'])
    rect(img, 0, GROUND - 10, AW, 1, K['br0'])
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['b0']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_centri():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['st0']
    for x_ in range(0, AW, 40): img[:, x_:x_ + 4] = K['deep']
    img[:84] = K['deep']
    floor(img, GROUND, 'st1', 'st0', 'deep')
    rect(img, 113, 186, 14, GROUND - 186, K['ink']); rect(img, 115, 186, 10, GROUND - 186, K['st1'])   # pilar central
    rect(img, 95, GROUND - 8, 50, 8, K['ink'])
    return img
BG = dict(roof=build_roof(False), roofn=build_roof(True), rink=build_rink(), ear=build_ear(), plains=build_plains(), shop=build_shop(), centri=build_centri())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'roof':
        for k in range(16):   # pétalas
            x = (rng.uniform(0, AW) + t * rng.uniform(8, 20)) % AW; y = (rng.uniform(80, GROUND) + t * 10 + math.sin(t + k) * 4) % (GROUND - 80) + 80
            rect(img, x, y, 2, 1, K['f2'])
    elif place == 'roofn':
        for i in range(30):
            if int(t * 4 + i * 3) % 9 == 0: img[int(rng.uniform(0, 110)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'rink':
        for k in range(12):   # flashes do público
            if int(t * 6 + k * 5) % 23 == 0: rect(img, rng.uniform(0, AW), rng.uniform(140, 220), 2, 2, K['white'])
    elif place == 'plains':
        for k in range(40):   # chuva
            x = (rng.uniform(0, AW) - t * 40) % AW; y = (rng.uniform(80, GROUND) + t * 160) % (GROUND - 80) + 80
            line(img, x, y, x - 2, y + 5, K['st1'])
        if int(t * 3) % 11 == 0: img[:90] = K['haze']   # relâmpago
    elif place in ('shop', 'centri', 'ear'):
        for k in range(10):
            x = (rng.uniform(0, AW) + math.sin(t + k) * 6) % AW; img[int((rng.uniform(80, GROUND) + t * 4) % (GROUND - 80) + 80), int(x)] = K['b3']

def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c
DIZZY = None
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; shake = 0; flash = 0; wmood = 'ok'; vign = 0.0
    sway = math.sin(t * 7) * 0.25
    DZ = P(chest=(0.1, sway, 0.25 * sway), head=(0.2, -sway, 0.3), armL=(0.4, 1.0, 0.5), armR=(0.3, 0.9, 0.6), legL=(0.2, 0.25, 0.3), legR=(-0.2, 0.25, 0.3))
    if place == 'roof' and ch == 'hook':
        # quadro 0: o Remo já girando, com um redemoinho de pétalas em volta
        if t < 4.6:
            if t < 2.6: funnel(img, 135, GROUND, 100, 36, t, K['purp'], K['f2'], wbot=14)
            inf, bb = put(img, ninja, ARMS_OUT, 135, yaw=spin_yaw(t, 2.2)); occ.append(bb)
            speedlines(img, 135, GROUND - 10, 80, t, K['f2'])
            wmood = 'wow'
        else:
            k = cl((t - 4.6) / 0.6)
            p = mixp(ARMS_OUT, breathe(IDLE, t), ease(k))
            if t > 5.4: p = dict(pose_for('look', t, t)); p['armR'] = (0.9, 0.6, 1.8)   # acena
            inf, bb = put(img, ninja, p, 135, yaw=math.pi / 2 * 0.62 * k); occ.append(bb)
    elif place == 'rink':
        if u < 6.9:   # patinadora girando no recorde
            yaw = spin_yaw(t, 5.7 if u > 1.0 else 2 + u * 3.7)
            inf, bb = put(img, skater, SKATE, 150, yaw=yaw); occ.append(bb)
            speedlines(img, 150, GROUND - 8, 80, t, K['white'], n=10, r=16)
            if u > 1.2:   # contador de rpm
                n = min(342, int((u - 1.2) / 1.5 * 342)); s = f'{n} RPM'
                rect(img, 104, 246, 92, 18, K['ink']); draw_text(img, s, 150 - tw(s, 2) // 2, 249, acc, 2); occ.append((104, 246, 196, 264))
            wmood = 'wow' if u > 1.5 else 'ok'
        else:
            v = u - 6.9   # tentativa do Remo: humano -> girando -> falha (tontura)
            if v < 0.6:
                inf, bb = put(img, ninja, mixp(breathe(IDLE, t), ARMS_OUT, ease(v / 0.6)), 120)
            elif v < 3.2:
                inf, bb = put(img, ninja, ARMS_OUT, 120, yaw=spin_yaw(t, 1.0 + (v - 0.6) * 0.9)); speedlines(img, 120, GROUND - 10, 70, t, K['white'], n=6)
            elif v < 5.6:
                inf, bb = put(img, ninja, DZ, 120 + 8 * math.sin(t * 3.5)); dizzy(img, (bb[0] + bb[2]) // 2, bb[1] - 4, t, acc)
                wmood = 'squint'
            else:
                inf, bb = put(img, ninja, IDLE, 118, rot=1, shadow=False); dizzy(img, bb[0] + 8, bb[1] - 6, t, acc)
                if v < 5.8: shake = 2 if int(t * 30) % 2 else -2
                wmood = 'wow'
            occ.append(bb)
    elif place == 'ear':
        inf, bb = put(img, ninja, IDLE if u > 1 else DZ, 56); occ.append(bb)
        dizzy(img, (bb[0] + bb[2]) // 2, bb[1] - 4, t, acc, 2)
        box = (100, 146, 226, 252)
        ep.holo_panel(img, t, ease(u / 0.3), box=box, src=((bb[0] + bb[2]) // 2 + 6, bb[1] + 6))
        if u > 0.4:
            cx, cy = 176, 200
            for r_, (ox_, oy_) in ((16, (-14, -14)), (14, (8, -22)), (12, (14, 2))):   # três canais
                for k in range(48):
                    a = k / 48 * 2 * math.pi
                    img[int(cy + oy_ + math.sin(a) * r_ * 0.8), int(cx + ox_ + math.cos(a) * r_)] = K['b4']
                for j in range(3):   # o líquido continua girando
                    a = t * 4.5 + j * 2.1 + r_
                    rect(img, cx + ox_ + math.cos(a) * r_ - 1, cy + oy_ + math.sin(a) * r_ * 0.8 - 1, 3, 3, acc)
            for k in range(70):   # cóclea em espiral
                a = k * 0.25; r_ = 2 + k * 0.17
                img[int(cy + 28 + math.sin(a) * r_ * 0.7), int(cx - 30 + math.cos(a) * r_)] = K['b3']
        occ.append(box)
    elif place == 'plains':
        k = cl((u - 0.3) / 1.0)
        funnel(img, 186, GROUND, 108 * k + 1, 40, t, K['haze'], K['st2'], wbot=6)
        for j in range(18):   # destroços girando
            a = t * 6 + j; r_ = 10 + j * 1.6
            rect(img, 186 + math.cos(a) * r_, GROUND - 10 - j * 5, 2, 2, K['br0'])
        occ.append((140, GROUND - 112, 225, GROUND))
        inf, bb = put(img, ninja, pose_for('recoil', u - 1.0, t) if u < 2.2 else breathe(IDLE, t), 56); occ.append(bb)
        if u > 1.2:   # velocímetro do vento
            rect(img, 34, 246, 92, 18, K['ink']); s = f'{min(486, int((u - 1.2) / 1.4 * 486))} KM/H'
            draw_text(img, s, 80 - tw(s, 2) // 2, 249, acc, 2); occ.append((34, 246, 126, 264))
        wmood = 'wow'
    elif place == 'shop':
        cx = 100   # plataforma giratória + tacômetro
        rect(img, cx - 34, GROUND - 4, 68, 5, K['st1']); rect(img, cx - 30, GROUND - 6, 60, 2, K['st2'])
        if u < 4.2:
            rps = 1 + u * 1.5
            inf, bb = put(img, ninja, ARMS_OUT, cx, yaw=spin_yaw(t, rps)); speedlines(img, cx, GROUND - 10, 70, t, K['b4'], n=8)
            rpm = int(60 * rps * 3.4)
        elif u < 7.0:   # estágio "tornado" imaginado
            funnel(img, cx, GROUND - 2, 120, 40, t, K['b2'], K['b4'], wbot=18)
            inf, bb = put(img, ninja, ARMS_OUT, cx, yaw=spin_yaw(t, 7))
            for j in range(10): rect(img, cx + math.cos(t * 9 + j) * 30, GROUND - 20 - j * 10, 3, 1, K['white'])
            rpm = 1300; wmood = 'wow'
        elif u < 7.9:   # falha: o tornado some, sobra a tontura
            if int(u * 20) % 2: funnel(img, cx, GROUND - 2, 120 * (7.9 - u), 40, t, K['b2'], K['b4'], wbot=18)
            inf, bb = put(img, ninja, DZ, cx + 6 * math.sin(t * 9))
            rpm = int(1300 * (7.9 - u) / 0.9)
        else:
            inf, bb = put(img, ninja, DZ, cx); dizzy(img, (bb[0] + bb[2]) // 2, bb[1] - 4, t, acc)
            rpm = None; wmood = 'squint'
            k = ease(cl((u - 8.0) / 0.6))   # barras: recorde x necessário
            for i, (lbl, val, col) in enumerate((('342', 342, K['b3']), ('1.300', 1300, acc))):
                bx = 150 + i * 46; h = int(80 * val / 1300 * k)
                rect(img, bx, GROUND - 4 - h, 22, h, col)
                draw_text(img, lbl, bx + 11 - tw(lbl, 2) // 2, GROUND - 20 - h, K['white'], 2)
            occ.append((136, GROUND - 104, 222, GROUND))
        occ.append(bb)
        if rpm is not None:   # tacômetro
            dx, dy, R = 196, 176, 24
            disc(img, dx, dy, R + 2, K['ink']); disc(img, dx, dy, R, K['st2'])
            for k in range(9):
                a = math.pi * (0.85 + 1.3 * k / 8); rect(img, dx - math.cos(a) * (R - 3), dy - math.sin(a) * (R - 3), 2, 2, K['ink'])
            a = math.pi * (0.85 + 1.3 * min(1, rpm / 1400))
            line(img, dx, dy, dx - math.cos(a) * (R - 4), dy - math.sin(a) * (R - 4), K['f0'], 2)
            occ.append((dx - R - 2, dy - R - 2, dx + R + 2, dy + R + 2))
    elif place == 'centri':
        ang = t * 3.2   # braço da centrífuga girando, visto de lado
        gx = 120 + 62 * math.cos(ang); gy = 186
        line(img, 120, gy, gx, gy, K['ink'], 4); line(img, 120, gy - 1, gx, gy - 1, K['st2'], 1)
        disc(img, gx, gy + 6, 12, K['ink']); disc(img, gx, gy + 6, 10, K['st1']); disc(img, gx + (2 if math.sin(ang) > 0 else -2), gy + 4, 4, K['b2'])
        occ.append((min(120, gx) - 14, gy - 10, max(120, gx) + 14, gy + 20))
        if u < 5.9:
            g = min(1900, int((u - 0.6) / 3.0 * 1900)) if u > 0.6 else 0
            rect(img, 34, 236, 92, 18, K['ink']); s = f'{g} G'
            draw_text(img, s, 80 - tw(s, 2) // 2, 239, acc, 2); occ.append((34, 236, 126, 254))
            inf, bb = put(img, ninja, breathe(IDLE, t), 210, flip=True); occ.append(bb)
            wmood = 'wow' if u > 2 else 'ok'
        else:   # visão em túnel até apagar
            v = u - 5.9
            inf, bb = put(img, ninja, pose_for('strain', u, t) if v < 3.8 else IDLE, 205, flip=True, rot=0 if v < 3.8 else 1, shadow=v < 3.8); occ.append(bb)
            vign = min(1.0, v / 3.8)
            wmood = 'squint'
    elif place == 'roofn':
        inf, bb = put(img, ninja, IDLE, 140, rot=1, shadow=False); occ.append(bb)   # deitado, ainda tonto
        if bb: dizzy(img, bb[0] + 6, bb[1] - 5, t, acc)
        items = [('GIRAR RÁPIDO', 56.8, True), ('VIRAR VENTO', 58.6, False), ('AGUENTAR FORÇA', 60.4, False)]
        y0 = 180
        for i, (nm, ta, ok) in enumerate(items):
            if t >= ta - 0.6:
                y = y0 + i * 18
                ep.text(img, nm, 52, y, K['white'], 2, record=False)
                if t >= ta:
                    c = K['b4'] if ok else K['f0']
                    if ok: line(img, 32, y + 7, 36, y + 12, c, 3); line(img, 36, y + 12, 44, y + 1, c, 3)
                    else: line(img, 32, y + 1, 44, y + 12, c, 3); line(img, 44, y + 1, 32, y + 12, c, 3)
        occ.append((30, 178, 216, 230))
    elif place == 'roof':   # piada e loop
        if u < 2.4:
            inf, bb = put(img, ninja, ARMS_OUT, 135, yaw=spin_yaw(t, 2.5)); speedlines(img, 135, GROUND - 10, 70, t, K['f2'])
        else:
            v = u - 2.4
            # ele para, mas o mundo continua girando (cenário balança)
            img = np.roll(img, int(10 * math.sin(t * 4) * max(0, 1 - v / 6)), 1)
            sway = math.sin(t * 6) * 0.25
            p = P(chest=(0.1, sway, 0.25 * sway), head=(0.25, -sway, 0.3), armL=(0.4, 1.0, 0.5), armR=(0.3, 0.9, 0.6), legL=(0.2, 0.25, 0.3), legR=(-0.2, 0.25, 0.3))
            inf, bb = put(img, ninja, p, 135 + 6 * math.sin(t * 3)); hx_, hy_ = (bb[0] + bb[2]) // 2, bb[1] + 12
            funnel(img, hx_, hy_ - 12, 36, 18, t, K['b3'], K['white'], wbot=3); occ.append((hx_ - 22, hy_ - 50, hx_ + 22, hy_ - 12))   # o "tornado" na cabeça
            dizzy(img, hx_, hy_ - 16, t, acc)
            if v > 5.6: flash = 1   # "a não ser que..." -> volta pro começo
        occ.append(bb); wmood = 'wow'
    # ======== Watt ========
    if t >= 1.6:
        box = ep.watt(img, 30, 146, t, wmood, 1, needle_at(t) + 0.03 * math.sin(t * 3)); occ.append(box)
    if vign > 0:   # visão em túnel (perda de cor e de visão periférica)
        cx, cy = 206, 220
        r = (1 - vign) * 260 + 20
        mask = ((xx - cx) ** 2 + ((yy - cy) * 0.8) ** 2) > r * r
        img[mask & (yy < 312)] = K['ink']
        if vign > 0.5:
            g = img.mean(2, keepdims=True).astype(np.uint8); img = np.where((~mask)[..., None], (img * 0.5 + g * 0.5).astype(np.uint8), img)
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
    if flash: img = np.maximum(img, (img.astype(np.uint16) // 2 + 120).clip(0, 255).astype(np.uint8))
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
