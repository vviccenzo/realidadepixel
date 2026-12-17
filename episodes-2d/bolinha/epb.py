"""Dá pra uma bolinha se abrir e virar um monstro gigante? — sem voz, legenda com efeito de leitura.
python3 epb.py --frames 1,9.5   |   python3 epb.py 0 68.2 video"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epw as W
import epsm as E
import ep, rig, poses, remo, monstro
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
here = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(here, 'timing.json')))
S = TM['starts']; DURATION = round(TM['end'] + 0.4, 2)
ACCS = dict(hook='#ffb040', ch1='#5ad0a0', ch2='#e0503a', score='#ffd24a', joke='#ffb040')
SC = [(S[0], S[1], 'arena', 'hook'), (S[1], S[2], 'launch', 'ch1'), (S[2], S[3], 'shop', 'ch1'),
      (S[3], S[4], 'stadium', 'ch2'), (S[4], S[5], 'arenan', 'score'), (S[5], DURATION, 'arena', 'joke')]
SEALS = {S[1]: '1 A BOLINHA', S[3]: '2 O MONSTRO'}
LAB = [(0.0, S[1], 'BOLINHA VIRA MONSTRO?', None, 'white'),
       (S[1] + 1.2, 18.6, 'QUADRA DE TÊNIS', 'CABE NO FOGUETE', 'acc'), (18.6, S[2], 'E NO HUMANO?', 'ÁGUA NÃO ESPREME', 'white'),
       (S[2], 33.2, 'SE MONTA EM 4 MIN', 'ROBÔ DE PAPEL', 'acc'), (33.2, S[3], 'E NO HUMANO?', 'SÓ UM ESPREGUIÇAR', 'white'),
       (S[3] + 1.2, 47.5, '37 MILHÕES DE VEZES', 'MAIS VOLUME', 'acc'), (47.5, S[4], 'DE ONDE VEM?', 'A BOLINHA NÃO TEM', 'white'),
       (S[4], 60.3, 'PLACAR DO WATT', None, 'white'), (60.3, S[5], 'ROBÔS 2 X 0 REMO', None, 'acc')]
NEEDLE = [(0, 0.5), (23.3, 0.34), (30.4, 0.58), (37.0, 0.42), (46.9, 0.2), (58.5, 0.12)]
def needle_at(t):
    v = NEEDLE[0][1]; prev = v; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v, ta = v, n, a
    return lerp(prev, v, ease(cl((t - ta) / 0.4))) if ta > 0 else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]
put = W.put; sprite = W.sprite; P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
REMO = remo.remo

# ---------------- objetos ----------------
def ball(img, x, y, r, open_=0.0, t=0.0, eye=True):
    """esfera própria: metade de cima azul, de baixo laranja, faixa escura e uma fenda turquesa"""
    lift = open_ * r * 1.2
    for half, col, hi, dy in (('bot', 'f0', 'f1', 0), ('top', 'b2', 'b3', -lift)):
        m = ((xx - x) ** 2 + (yy - (y + dy)) ** 2 <= r * r) & ((yy <= y + dy) if half == 'top' else (yy > y + dy))
        mo = ((xx - x) ** 2 + (yy - (y + dy)) ** 2 <= (r + 1) ** 2) & ((yy <= y + dy) if half == 'top' else (yy > y + dy - 1))
        img[mo] = K['ink']; img[m] = K[col]
        img[m & ((xx - x + r * 0.35) ** 2 + (yy - (y + dy - r * 0.4)) ** 2 <= (r * 0.35) ** 2)] = K[hi]
        rect(img, x - r, y + dy - (1 if half == 'top' else 0), 2 * r + 1, 2, K['ink'])
    if eye and open_ < 0.1: rect(img, x - r * 0.4, y - 1, r * 0.8, 2, K['b4'])
    return (x - r - 1, y - r - lift - 1, x + r + 2, y + r + 2)
def remo_ball(img, x, y, r, t, wob=0.0):
    """o Remo enrolado como bolinha: corpo preto, franja emo e olho aparecendo"""
    x = x + wob * math.sin(t * 40)
    disc(img, x, y, r + 1, K['ink']); disc(img, x, y, r, K['deep'])
    disc(img, x - r * 0.3, y - r * 0.4, r * 0.3, K['purp'])
    disc(img, x + r * 0.35, y - r * 0.35, r * 0.45, K['sk1'])   # rosto espiando
    rect(img, x + r * 0.1, y - r * 0.95, r * 0.9, r * 0.45, K['ink'])   # franja
    rect(img, x + r * 0.5, y - r * 0.4, 2, 2, K['ink'])
    return (x - r - 1, y - r - 1, x + r + 2, y + r + 2)
def holo_sprite(img, build, pose, scale, cx, gy, acc, yaw=0.45):
    im, _, bot = sprite(build, pose, scale, yaw)
    a = im[..., 3] > 0; ys, xs_ = np.nonzero(a)
    ox, oy = int(cx - im.shape[1] / 2), int(gy - bot)
    sel = ys % 2 == 0
    Y = np.clip(oy + ys[sel], 0, AH - 1); X = np.clip(ox + xs_[sel], 0, AW - 1)
    img[Y, X] = acc
    return (ox + xs_.min(), oy + ys.min(), ox + xs_.max(), oy + ys.max())
def rocket(img, x, open_k):
    rect(img, x - 14, 168, 28, GROUND - 168, K['st2']); rect(img, x - 14, 168, 6, GROUND - 168, K['st1'])
    for k in range(14): rect(img, x - 14 + k, 168 - k * 1.5, 28 - 2 * k, 2, K['st2'])
    rect(img, x - 20, GROUND - 30, 40, 30, K['st0']); rect(img, x - 3, 190, 6, 10, K['f0'])
    rect(img, x + 14, 160, 3, 50, K['st0'])   # torre
    for k in range(3): rect(img, x + 14, 160 + k * 16, 12, 2, K['st0'])
def shield(img, k, acc):
    """escudo do tamanho de uma quadra se dobrando em sanfona até caber no foguete"""
    W_ = int(lerp(130, 12, ease(k))); x0, y0 = int(lerp(50, 186, ease(k))), 160; H_ = int(lerp(52, 30, ease(k)))
    n = 10
    for i in range(n):
        xa = x0 + W_ * i / n; xb = x0 + W_ * (i + 1) / n
        col = K['purp'] if i % 2 else K['haze']
        if k > 0.02:
            off = int(6 * ease(k)) * (1 if i % 2 else 0)
            rect(img, xa, y0 + off, max(1, xb - xa), H_ - 2 * off, col)
        else:
            rect(img, xa, y0, max(1, xb - xa), H_, col)
    rect(img, x0, y0 - 1, W_, 1, K['ink']); rect(img, x0, y0 + H_, W_, 1, K['ink'])
    if k < 0.05:   # linhas da quadra
        rect(img, x0 + W_ // 2, y0, 1, H_, K['white']); rect(img, x0 + 4, y0 + 4, W_ - 8, 1, K['white']); rect(img, x0 + 4, y0 + H_ - 5, W_ - 8, 1, K['white'])
    return (x0, y0 - 2, x0 + max(W_, 14), y0 + H_ + 2)
def paper_robot(img, x, y, k, t, acc):
    """folha plana que se dobra sozinha num robô de 4 patas e sai andando"""
    if k <= 0:
        rect(img, x - 30, y - 3, 60, 3, K['st2']); rect(img, x - 30, y - 3, 60, 1, K['white'])
        for j in range(5): rect(img, x - 24 + j * 12, y - 3, 1, 3, acc)
        return (x - 31, y - 5, x + 31, y + 1)
    h = int(14 * ease(min(1, k)))
    wx = x + (max(0, k - 1) * 12) % 40
    rect(img, wx - 18, y - 6 - h, 36, 6, K['st2']); rect(img, wx - 18, y - 6 - h, 36, 1, K['white'])
    rect(img, wx - 6, y - 10 - h, 12, 4, K['st1']); rect(img, wx - 4, y - 9 - h, 3, 2, K['f0'])   # motor e bateria
    ph = t * 10 if k >= 1 else 0
    for j, lx in enumerate((-15, -6, 6, 15)):
        sw = 2 * math.sin(ph + j * 1.6)
        line(img, wx + lx, y - 6 - h, wx + lx + sw, y, K['st2'], 2)
    return (wx - 20, y - 16 - h, wx + 20, y + 1)
def clock(img, x, y, frac, acc):
    disc(img, x, y, 13, K['ink']); disc(img, x, y, 12, K['white'])
    a = frac * 2 * math.pi
    line(img, x, y, x + 9 * math.sin(a), y - 9 * math.cos(a), acc, 2); rect(img, x - 1, y - 11, 2, 3, K['ink'])
    return (x - 14, y - 14, x + 14, y + 14)

# ---------------- cenários ----------------
def build_arena(night):
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (130, 'b1')] if night else [(0, 'deep'), (100, 'purp'), (170, 'f0')])
    for k in range(5):   # arquibancada
        y = 178 + k * 12
        img[(yy >= y) & (yy < y + 10)] = K['deep' if k % 2 else ('purp' if not night else 'b0')]
        for x in range(4 + (k % 2) * 6, AW, 12): disc(img, x, y + 1, 2.5, K['haze'] if not night else K['b2'])
    img[yy >= 238] = K['st0']
    E.floor(img, GROUND, 'br1' if not night else 'deep', 'br0' if not night else 'b0', 'deep' if not night else 'ink')
    ring = (((xx - 135) / 110.0) ** 2 + ((yy - (GROUND + 30)) / 22.0) ** 2 <= 1) & (yy > GROUND)
    img[ring] = K['br2'] if not night else K['purp']
    img[ring & (((xx - 135) / 100.0) ** 2 + ((yy - (GROUND + 30)) / 18.0) ** 2 <= 1)] = K['br1'] if not night else K['deep']
    for x in (20, 250): rect(img, x - 2, 120, 4, 118, K['st0']); rect(img, x - 8, 116, 16, 6, K['f2'])   # torres de luz
    return img
def build_launch():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b1'), (110, 'b2'), (190, 'b3')])
    for k in range(30): img[int((k * 37) % 120 + 10), int((k * 71) % AW)] = K['white']
    img[yy >= 226 + 3 * np.sin(xx * 0.05)] = K['st1']
    E.floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['b0']
    rect(img, 176, 160, 60, 34, K['ink']); rect(img, 178, 162, 56, 30, K['st0'])
    for k in range(5): rect(img, 182 + k * 10, 166, 3, 20, K['st2'])
    rect(img, 96, 226, 140, 6, K['br1']); rect(img, 102, 232, 4, GROUND - 232, K['br0']); rect(img, 226, 232, 4, GROUND - 232, K['br0'])
    E.floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_stadium():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'deep'), (110, 'purp'), (190, 'f0')])
    for k in range(7):
        y = 160 + k * 11
        img[(yy >= y) & (yy < y + 9)] = K['deep' if k % 2 else 'purp']
    img[yy >= 238] = K['st0']
    E.floor(img, GROUND, 'br2', 'br1', 'br0')
    for x in range(0, AW, 24): rect(img, x, GROUND + 14, 12, 2, K['f2'])
    return img
BG = dict(arena=build_arena(False), arenan=build_arena(True), launch=build_launch(), shop=build_shop(), stadium=build_stadium())
def ambient(img, place, t):
    rng = np.random.default_rng(2)
    if place in ('arena', 'stadium'):
        for k in range(24):   # flashes na torcida
            if int(t * 5 + k * 3) % 11 == 0: rect(img, rng.uniform(0, AW), rng.uniform(176, 234), 2, 2, K['white'])
        for k in range(20):
            x = (rng.uniform(0, AW) + t * rng.uniform(8, 20)) % AW; rect(img, x, rng.uniform(100, 170), 1, 1, K['f2'])
    elif place == 'arenan':
        for i in range(30):
            if int(t * 4 + i * 3) % 9 == 0: img[int(rng.uniform(0, 120)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'launch':
        for k in range(6):   # vapor na base
            ph = (t * 0.6 + k / 6) % 1
            disc(img, 196 + math.sin(k + t) * 14 + ph * 20, GROUND - 6 - ph * 30, 3 + ph * 6, K['st2'])
    elif place == 'shop':
        for k in range(10):
            x = (rng.uniform(0, AW) + math.sin(t + k) * 6) % AW; img[int((rng.uniform(80, GROUND) + t * 4) % (GROUND - 80) + 80), int(x)] = K['b3']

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
    if place == 'arena' and ch == 'hook':
        # quadro 0: a bolinha já está no ar estourando e o monstro sobe em holograma
        if t < 3.4:
            k = cl(t / 0.6)
            occ.append(ball(img, 172, 236, 9, open_=min(1, t / 0.25), t=t))
            if True:
                sc = 0.5 + 0.4 * round(ease(cl(t / 0.8)) * 4) / 4
                occ.append(holo_sprite(img, monstro.monstro, monstro.MON_POSE, sc, 172, 230, acc, 0.3))
                for j in range(14):
                    a = j / 14 * 2 * math.pi; r = 12 + (t * 60) % 30
                    rect(img, 172 + math.cos(a) * r, 236 + math.sin(a) * r * 0.5, 2, 2, K['f2'])
            if t < 0.4: shake = 2 if int(t * 30) % 2 else -2
            p = pose_for('recoil', t, t) if t < 1.2 else pose_for('lookup', t, t)
        else:
            occ.append(ball(img, 172, GROUND - 9, 9, 0, t))
            p = pose_for('shrug', t - 4.8, t) if 4.8 <= t < 6.4 else breathe(IDLE, t)
        inf, bb = put(img, REMO, p, 62); occ.append(bb)
        wmood = 'wow' if t < 3 else 'ok'
    elif place == 'launch':
        rocket(img, 200, 0); occ.append((180, 147, 222, GROUND))
        k = cl((t - 11.0) / 6.0)
        if t < 18.6:
            if k < 1: occ.append(shield(img, k, acc))
            if k >= 1: rect(img, 193, 205, 14, 30, K['purp'])   # sanfona guardada no foguete
            inf, bb = put(img, REMO, pose_for('lookup', u, t), 60, flip=False); occ.append(bb)
        else:
            rect(img, 193, 205, 14, 30, K['purp'])
            # Remo tenta se dobrar: agacha, treme e volta
            v = t - 18.6
            if v < 2.6: p = mixp(breathe(IDLE, t), poses.KEY['ANTECIPAÇÃO'], ease(cl(v / 0.5)))
            elif v < 3.4: p = pose_for('recoil', v - 2.6, t)
            else: p = pose_for('shrug', v - 3.4, t)
            inf, bb = put(img, REMO, p, 80, sq=1.0 if v > 2.6 else 0.92); occ.append(bb)
            if 1.0 < v < 2.6:
                for j in range(5): disc(img, 104 + j * 9, 200 + (j % 2) * 6 - (t * 20 % 6), 2.5, K['b3'])   # gotas: água
            if v > 2.6: wmood = 'squint'
    elif place == 'shop':
        k = cl((u - 3.5) / 2.2) + max(0, u - 5.7) * 0.25
        occ.append(paper_robot(img, 150, 226, k if u >= 3.5 else 0, t, acc))
        if 3.5 <= u < 8.8: occ.append(clock(img, 120, 186, cl((u - 3.5) / 2.2), acc))
        if u < 8.8:
            inf, bb = put(img, REMO, pose_for('look', u, t), 56); occ.append(bb)
        else:   # Remo tenta abrir sozinho: espreguiça
            v = u - 8.8
            up = P(armL=(2.6, 0.3, 0.2), armR=(2.6, 0.3, 0.2), chest=(-0.15, 0, 0), head=(-0.3, 0, 0))
            p = mixp(breathe(IDLE, t), up, ease(cl(v / 0.6))) if v < 2.8 else mixp(up, breathe(IDLE, t), ease(cl((v - 2.8) / 0.5)))
            inf, bb = put(img, REMO, p, 56); occ.append(bb)
            if v > 1.0:
                hx_, hy_ = inf['head']
                draw_text(img, 'Z', hx_ + 8, hy_ - 22 - (t * 8 % 8), K['st2'], 2)
            wmood = 'squint' if v > 2.4 else 'ok'
        wmood = 'wow' if 5.0 < u < 7.0 else wmood
    elif place == 'stadium':
        # tentativa de transformação: Remo -> meio -> monstro (imaginado) -> falha
        if u < 3.4:
            if u < 0.5: p = mixp(breathe(IDLE, t), poses.KEY['ANTECIPAÇÃO'], ease(u / 0.4)); inf, bb = put(img, REMO, p, 80)
            elif u < 0.6: flash = 1; inf, bb = put(img, REMO, poses.KEY['ANTECIPAÇÃO'], 80)
            elif u < 1.2: inf, bb = put(img, monstro.remo_mid, poses.KEY['AÇÃO'], 80)
            elif u < 2.8:
                sc = 0.9 + 0.25 * round(ease(cl((u - 1.2) / 1.0)) * 4) / 4
                inf, bb = put(img, monstro.monstro, monstro.MON_POSE, 90, scale=sc, yaw=0.4)
                rng = np.random.default_rng(int(t * 15))
                for j in range(10): rect(img, rng.uniform(bb[0] - 6, bb[2] + 6), rng.uniform(bb[1], bb[3]), 2, 2, acc if j % 2 else K['white'])
            else:
                f = int(u * 20) % 3
                if f == 0: inf, bb = put(img, monstro.monstro, monstro.MON_POSE, 90, scale=1.15, yaw=0.4)
                elif f == 1: inf, bb = put(img, monstro.remo_mid, poses.KEY['AÇÃO'], 80)
                else: inf, bb = put(img, REMO, IDLE, 80)
                for j in range(4): rect(img, bb[0] - 4, bb[1] + (j * 23 + int(t * 90)) % max(1, bb[3] - bb[1]), bb[2] - bb[0] + 8, 2, acc)
            occ.append(bb)
            wmood = 'wow'
        elif u < 9.3:
            # bolinha pequena x monstro grande: cubinhos de volume
            v = u - 3.4
            inf, bb = put(img, REMO, pose_for('look', u, t), 50); occ.append(bb)
            occ.append(ball(img, 104, GROUND - 4, 4, 0, t))
            n = int(cl(v / 3.0) * 40)
            for i in range(n):
                cx_, cy_ = 130 + (i % 8) * 11, GROUND - 6 - (i // 8) * 11
                rect(img, cx_, cy_, 9, 9, acc); rect(img, cx_, cy_, 9, 2, K['f2'])
            if n: occ.append((128, GROUND - 6 - ((n - 1) // 8) * 11, 220, GROUND))
            wmood = 'wow' if v > 2.0 else 'ok'
        else:
            # Remo vira bolinha e tenta abrir: nada
            v = u - 9.3
            if v < 0.5: inf, bb = put(img, REMO, mixp(breathe(IDLE, t), poses.KEY['ANTECIPAÇÃO'], ease(v / 0.5)), 100); occ.append(bb)
            else:
                occ.append(remo_ball(img, 100, GROUND - 13, 13, t, wob=1.5 if v > 1.4 else 0))
                if v > 2.2: E.qmark(img, 120, 206, K['white'])
            wmood = 'squint'
    elif place == 'arenan':
        inf, bb = put(img, REMO, pose_for('look' if t < 58.4 else 'shrug', u, t), 200); occ.append(bb)
        items = [('DOBRAR', 53.7, 'R'), ('ABRIR', 56.1, 'R'), ('CRESCER', 58.4, 'X')]
        for i, (nm, ta, res) in enumerate(items):
            if t >= ta - 1.4:
                y = 156 + i * 22
                ep.text(img, nm, 62, y, K['white'], 2)
                if t >= ta:
                    if res == 'R':   # robô consegue
                        rect(img, 158, y - 1, 16, 14, K['st2']); rect(img, 169, y + 2, 3, 3, K['f0']); rect(img, 168, y + 2, 3, 3, K['f0']); rect(img, 160, y + 13, 3, 3, K['st1']); rect(img, 169, y + 13, 3, 3, K['st1'])
                    else:
                        line(img, 160, y, 172, y + 12, K['f0'], 3); line(img, 172, y, 160, y + 12, K['f0'], 3)
                    occ.append((156, y - 2, 176, y + 17))
        wmood = 'squint'
    elif place == 'arena':   # piada e loop
        if u < 0.8:
            inf, bb = put(img, REMO, mixp(breathe(IDLE, t), poses.KEY['ANTECIPAÇÃO'], ease(cl(u / 0.6))), 120); occ.append(bb)
        else:
            roll_x = 120 + min(40, (u - 0.8) * 12)
            occ.append(remo_ball(img, roll_x, GROUND - 13, 13, t, wob=2.0 if u > 4.6 else 0))
            if u > 2.6: E.qmark(img, roll_x + 16, 206, K['white'])
        if u > DURATION - t0 - 0.35: flash = 1
        wmood = 'wow' if u > 4.6 else 'ok'
    # Watt
    if t >= 1.6:
        box = ep.watt(img, 30, 146, t, wmood, 1, needle_at(t) + 0.03 * math.sin(t * 3)); occ.append(box)
    # texto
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
