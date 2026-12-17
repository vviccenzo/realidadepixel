"""Dá pra um monstro digital sair da tela e evoluir? — sem voz; a narração é legenda com efeito de leitura.
python3 epd.py --frames 1,9.5   |   python3 epd.py A B tag"""
import math, os, sys, json, pickle, subprocess
import numpy as np
from PIL import Image
import epsm as E
import ep, rig, poses, aliens, remo, digi
from ep import rect, line, disc, blit, ease, cl, lerp, tw, draw_text, hx, keyp, mixp
K = E.K; AW, AH, GROUND = E.AW, E.AH, E.GROUND
yy, xx = E.yy, E.xx
HERE = os.path.dirname(os.path.abspath(__file__))
ACCS = dict(hook='#ffb040', ch1='#5ad0a0', ch2='#ff5ab0', try_='#5ad0f0', score='#ffd24a', joke='#ffb040')
ST = json.load(open(os.path.join(HERE, 'scenes.json')))
DURATION = ST['_end']; E.DURATION = DURATION
SC = [(ST['hook'], ST['usina'], 'quarto', 'hook'), (ST['usina'], ST['dna'], 'usina', 'ch1'), (ST['dna'], ST['bacteria'], 'dna', 'ch1'),
      (ST['bacteria'], ST['servidor'], 'bac', 'ch2'), (ST['servidor'], ST['telhado'], 'servidor', 'ch2'), (ST['telhado'], ST['placar'], 'telhado', 'try_'),
      (ST['placar'], ST['piada'], 'fliper', 'score'), (ST['piada'], DURATION, 'quartom', 'joke')]
SEALS = {ST['usina']: '1 SAIR DA TELA', ST['bacteria']: '2 EVOLUIR'}
LAB = [(0.0, ST['usina'], 'DÁ PRA SAIR DA TELA E EVOLUIR?', None, 'white'),
       (8.7, 16.4, '1 KG DO NADA', '16 DIAS DE LUZ DO BRASIL', 'acc'), (16.4, ST['dna'], 'E NA VIDA REAL?', 'SÓ A TELA ESQUENTA', 'white'),
       (ST['dna'], 24.3, 'ARQUIVO VIRA DNA', None, 'white'), (24.3, 26.8, '1 G = 215 PB', 'PETABYTES', 'acc'), (26.8, ST['bacteria'], 'GUARDAR NÃO É VIVER', None, 'white'),
       (30.9, 35.2, '31.500 GERAÇÕES', '~15 ANOS', 'acc'), (35.2, ST['servidor'], '1 HABILIDADE NOVA', None, 'white'),
       (ST['servidor'], 42.0, 'PROGRAMAS QUE EVOLUEM', None, 'white'), (42.0, 45.6, '23 DE 50 TESTES', 'FUNÇÃO COMPLEXA NOVA', 'acc'),
       (45.6, ST['telhado'], 'E NUM BICHO SÓ?', 'SÓ ENTRE GERAÇÕES', 'white'),
       (ST['telhado'], 52.3, 'TENTATIVA DE EVOLUÇÃO', None, 'white'), (52.3, 53.6, 'ESTÁGIO 1', None, 'acc'), (53.6, 54.9, 'ESTÁGIO 2', None, 'acc'),
       (54.9, ST['placar'], 'ERRO', 'VOLTOU A SER REMO', 'acc'),
       (ST['placar'], 66.4, 'PLACAR DO WATT', None, 'white'), (66.4, ST['piada'], '2 DE 4', 'SÓ DENTRO DO PC', 'acc'),
       (ST['piada'], 72.9, '3 DA MANHÃ', 'BIPE: FOME!', 'white')]
# agulha do Watt (0 = impossível, 1 = fácil): muda a cada descoberta
NEEDLE = [(0, 0.5), (9.0, 0.12), (16.8, 0.06), (24.5, 0.48), (27.2, 0.36), (32.6, 0.22), (44.2, 0.74), (48.0, 0.42),
          (52.4, 0.62), (53.7, 0.86), (55.0, 0.1), (66.4, 0.5)]
def needle_at(t):
    prev = v = NEEDLE[0][1]; ta = 0
    for a, n in NEEDLE:
        if t >= a: prev, v, ta = v, n, a
    return lerp(prev, v, ease((t - ta) / 0.4)) if ta > 0 else v
def sc_at(t):
    for s in SC:
        if s[0] <= t < s[1]: return s
    return SC[-1]

# ---------------- sprites ----------------
SIZES = {'remo_st1': (130, 120), 'remo_st2': (170, 150), 'bitto': (90, 80)}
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
    old = E.YAW
    if yaw is not None: E.YAW = yaw
    r = E.put(img, build, pose, x, ground, flip, scale, rot, shadow, sq); E.YAW = old; return r
P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; q12 = E.q12
UP = P(armL=(1.3, 0.25, 1.9), head=(0.25, -0.25, 0), chest=(0.05, -0.1, 0), armR=(0.9, 0.2, 1.6))
HOLD = P(armL=(0.9, 0.2, 1.4), head=(0.3, -0.15, 0), armR=(0.1, 0.12, 0.3))
REMO = digi.remo_b

def smoke(img, x, y, t, k=1.0):
    for j in range(6):
        ph = (t * 0.9 + j / 6) % 1
        disc(img, x + math.sin(t * 3 + j) * 4 + ph * 6, y - ph * 40, (2 + ph * 6) * k, K['st1'] if ph < 0.6 else K['haze'])
def sparkles(img, bb, t, acc, n=10):
    rng = np.random.default_rng(int(t * 15))
    for j in range(n): rect(img, rng.uniform(bb[0] - 6, bb[2] + 6), rng.uniform(bb[1] - 6, bb[3]), 2, 2, acc if j % 2 else K['white'])
def glitch_rows(img, bb, t, acc):
    rng = np.random.default_rng(int(t * 30))
    x0, y0, x1, y1 = [int(v) for v in bb]; x0 = max(0, x0 - 8); x1 = min(AW, x1 + 8)
    for k in range(6):
        ya = int(rng.uniform(y0, y1)); h = int(rng.integers(2, 7)); s = int(rng.integers(-8, 9))
        img[ya:ya + h, x0:x1] = np.roll(img[ya:ya + h, x0:x1], s, 1)
        if k % 2: rect(img, x0, ya, x1 - x0, 1, acc)

# ---------------- 2D: Bitto e BIPE em pixel ----------------
def bitto2d(img, cx, by, s, t, col=None, squash=0.0, eyes=True):
    """Bitto em pixel-art: by = base. s = tamanho do pixel"""
    body = col if col is not None else K['b3']
    h = 7 * s * (1 - squash); w = 8 * s * (1 + squash * 0.6)
    m = ((xx - cx) / w) ** 2 + ((yy - (by - h)) / h) ** 2 <= 1
    img[m] = body
    if col is None: img[m & (((xx - cx + w * 0.4) / (w * 0.3)) ** 2 + ((yy - (by - h * 1.5)) / (h * 0.25)) ** 2 <= 1)] = K['b4']; rect(img, cx - s, by - h * 0.7, 2 * s, s, K['b1'])
    rect(img, cx - w - s * 1.5, by - h * 1.2, s * 2, s, body); rect(img, cx + w - s * 0.5, by - h * 1.2, s * 2, s, body)
    if eyes:
        for sg in (-1, 1): rect(img, cx + sg * 3 * s - s / 2, by - h * 1.25, s, s * 2, K['ink'])
    ax = cx + s * math.sin(t * 6); rect(img, ax, by - 2 * h - 3 * s, s, 3 * s, K['b1']); rect(img, ax - s / 2, by - 2 * h - 4.5 * s, s * 2, s * 2, K['f1'])
    return (cx - w - 2 * s, by - 2 * h - 5 * s, cx + w + 2 * s, by)
def bipe2d(img, x, y, t, acc, shake=0, glow=False):
    """o BIPE grandão desenhado em pixel (criado para a série; nenhum aparelho de franquia)"""
    x += shake
    rect(img, x - 1, y - 1, 34, 42, K['ink']); rect(img, x, y, 32, 40, K['st2']); rect(img, x + 2, y + 2, 28, 2, K['white'])
    rect(img, x + 4, y + 6, 24, 18, K['ink']); rect(img, x + 5, y + 7, 22, 16, K['f1'] if not glow else acc)
    for k in range(3): rect(img, x + 6 + k * 8, y + 29, 5, 5, K['b2'])
    rect(img, x + 24, y - 6, 3, 6, K['st1'])
    return (x - 1, y - 6, x + 33, y + 41)

# ---------------- cenários ----------------
def floor(img, top, c1, c2, c3): E.floor(img, top, c1, c2, c3)
def build_quarto(late):
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b0'] if late else K['b1']
    img[(xx % 24 == 0) & (yy < GROUND)] = K['b0'] if not late else K['ink']
    rect(img, 34, 150, 50, 46, K['ink']); rect(img, 36, 152, 46, 42, K['deep'] if late else K['purp'])   # janela
    disc(img, 70, 164, 7, K['f2']); disc(img, 73, 162, 6, K['deep'] if late else K['purp'])
    rect(img, 58, 152, 2, 42, K['ink']); rect(img, 36, 172, 46, 2, K['ink'])
    if late:
        rect(img, 150, 150, 40, 54, K['deep']); rect(img, 153, 153, 34, 48, K['purp'])   # pôster
        for k in range(4): rect(img, 158 + k * 7, 190 - k * 8, 5, 8 + k * 8, K['haze'])
    rect(img, 120, 232, 120, 10, K['st1'] if not late else K['haze']); rect(img, 120, 242, 120, 20, K['deep'])   # cama
    rect(img, 214, 222, 24, 12, K['st2'] if not late else K['st0']); rect(img, 118, 216, 6, 46, K['br0'])
    floor(img, GROUND, 'br1' if not late else 'br0', 'br0' if not late else 'deep', 'deep' if not late else 'ink')
    return img
def tower(img, x, top, col):
    for k in range(0, GROUND - top, 2):
        w = 4 + k * 0.12; y = top + k
        img[int(y), int(x - w)] = col; img[int(y), int(min(AW - 1, x + w))] = col
    for k in range(0, GROUND - top - 10, 14):
        w0 = 4 + k * 0.12; w1 = 4 + (k + 14) * 0.12
        line(img, x - w0, top + k, x + w1, top + k + 14, col); line(img, x + w0, top + k, x - w1, top + k + 14, col)
    for dy in (14, 30): rect(img, x - 20, top + dy, 40, 2, col)
def build_usina():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'deep'), (90, 'purp'), (150, 'f0'), (205, 'f1')])
    disc(img, 120, 214, 22, K['f2'])
    img[yy >= 226 + 3 * np.sin(xx * 0.05)] = K['br1']
    tower(img, 44, 158, K['ink']); tower(img, 236, 166, K['ink'])
    for k in range(3):
        for x in range(44, 237):
            u = (x - 44) / 192; y = 172 + k * 16 - 6 * k + 22 * (u * (1 - u)) * 4 / 4 + 4 * k * u
            img[int(y), x] = K['ink']
    floor(img, GROUND, 'br1', 'br0', 'deep')
    return img
def build_dna():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['st1']
    img[((xx % 20 == 0) | (yy % 20 == 0)) & (yy < GROUND)] = K['st0']
    rect(img, 30, 214, 200, 8, K['st2']); rect(img, 30, 222, 200, 2, K['st0'])   # bancada
    rect(img, 36, 150, 34, 64, K['st0']); rect(img, 38, 152, 30, 60, K['st2']); rect(img, 62, 176, 3, 12, K['st0'])   # freezer
    floor(img, GROUND, 'st2', 'st1', 'st0')
    return img
def build_bac():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'haze'), (190, 'purp')])
    rect(img, 30, 150, 60, 50, K['deep']); rect(img, 33, 153, 54, 44, K['b1'])   # incubadora
    for k in range(3): rect(img, 36, 160 + k * 12, 48, 2, K['b2'])
    rect(img, 100, 228, 140, 8, K['st2']); rect(img, 100, 236, 140, 26, K['st0'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_servidor():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['ink']
    for x0 in (0, 52, 104, 156, 208, 260):
        rect(img, x0 + 4, 150, 42, GROUND - 150, K['deep'])
        for y in range(156, GROUND - 6, 8): rect(img, x0 + 7, y, 36, 5, K['b0'])
    floor(img, GROUND, 'b0', 'deep', 'ink')
    for k in range(0, AW, 16): rect(img, k, GROUND + 6, 8, 1, K['b1'])
    return img
def build_telhado():
    img = np.zeros((AH, AW, 3), np.uint8)
    E.bands(img, [(0, 'b0'), (140, 'b1'), (210, 'deep')])
    rng = np.random.default_rng(3); x = 0
    while x < AW:
        w = int(rng.integers(14, 30)); h = int(rng.integers(20, 70)); img[226 - h:226, x:x + w] = K['b0']
        for wy in range(226 - h + 4, 222, 7):
            for wx in range(x + 3, x + w - 3, 6):
                if rng.random() < 0.35: img[wy:wy + 2, wx:wx + 2] = K['f2']
        x += w + 2
    rect(img, 200, 190, 4, 72, K['st0']); line(img, 202, 190, 186, 160, K['st0'], 2); line(img, 202, 190, 222, 168, K['st0'], 2)   # antena
    rect(img, 26, 226, 220, 4, K['st0'])
    floor(img, 230, 'st0', 'deep', 'ink')
    return img
def build_fliper():
    img = np.zeros((AH, AW, 3), np.uint8); E.bands(img, [(0, 'deep'), (150, 'purp')])
    for x0, c in ((-6, 'b2'), (226, 'f0')):
        rect(img, x0, 160, 44, 102, K['ink']); rect(img, x0 + 4, 170, 36, 28, K[c]); rect(img, x0 + 6, 208, 32, 6, K['haze'])
    for k in range(0, AW, 8): rect(img, k, 150, 4, 2, K['f1'] if (k // 8) % 2 else K['b3'])
    floor(img, GROUND, 'purp', 'deep', 'ink')
    img[(yy > GROUND) & (((xx // 10) + (yy // 6)) % 2 == 0)] = K['ink']
    return img
BG = dict(quarto=build_quarto(False), quartom=build_quarto(True), usina=build_usina(), dna=build_dna(), bac=build_bac(),
          servidor=build_servidor(), telhado=build_telhado(), fliper=build_fliper())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'servidor':
        for k in range(60):
            x = int(rng.uniform(0, AW)); y = int(rng.uniform(156, GROUND - 6)) // 8 * 8 + 158
            if int(t * 6 + k * 5) % 7 < 4 and (x % 52) > 10: img[y, x] = K['b4'] if k % 3 else K['f1']
    elif place in ('telhado', 'quartom'):
        for i in range(25):
            if int(t * 4 + i * 3) % 9: img[int(rng.uniform(0, 140)), int(rng.uniform(0, AW))] = K['white']
    elif place == 'usina':
        for k in range(16):
            x = (rng.uniform(0, AW) + t * rng.uniform(5, 15)) % AW; rect(img, x, rng.uniform(150, 220), 2, 1, K['f2'])
    elif place == 'fliper':
        for k in range(0, AW, 8):
            if int(t * 8 + k / 8) % 3 == 0: rect(img, k, 150, 4, 2, K['white'])
    elif place in ('dna', 'bac'):
        for k in range(10):
            img[int((rng.uniform(150, GROUND) - t * 6) % 110 + 150), int(rng.uniform(0, AW))] = K['white'] if place == 'dna' else K['st2']

# ---------------- objetos ----------------
def calendar(img, x, y, n, acc, unit=None):
    rect(img, x - 1, y - 1, 46, 36, K['ink']); rect(img, x, y, 44, 34, K['white']); rect(img, x, y, 44, 6, acc)
    s = str(n); draw_text(img, s, x + 22 - tw(s, 2) // 2, y + 12, K['ink'], 2)
    return (x - 1, y - 1, x + 45, y + 35)
def helix(img, cx, y0, y1, t, acc):
    for y in range(y0, y1, 2):
        ph = y * 0.09 + t * 2.5; a = math.sin(ph) * 16
        if y % 8 == 0: line(img, cx - a, y, cx + a, y, K['st0'])
        f = math.cos(ph) > 0
        rect(img, cx + a - 1, y, 3, 2, acc if f else K['b2']); rect(img, cx - a - 1, y, 3, 2, K['b2'] if f else acc)
    return (cx - 18, y0, cx + 18, y1)
def people_row(img, x0, y, acc, n):
    hs = [12, 15, 18, 20, 21]
    for i in range(min(n, len(hs))):
        h = hs[i]; x = x0 + i * 16; lean = (len(hs) - 1 - i) * 1.2
        disc(img, x + lean, y - h, 2.5, acc); line(img, x + lean, y - h + 2, x, y - 5, acc, 3)
        rect(img, x - 2, y - 5, 2, 5, acc); rect(img, x + 1, y - 5, 2, 5, acc)
    return (x0 - 4, y - 26, x0 + len(hs) * 16, y)
def qmark(img, x, y, col): E.qmark(img, x, y, col)

def label_at(t):
    for a, b, m, s, c in LAB:
        if a <= t < b: return m, s, c

# ---------------- quadro ----------------
def frame(t, check=None):
    ep.BOXES.clear()
    t0, t1, place, ch = sc_at(t); u = t - t0
    acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'
    def O(r): occ.append(r[1]); return r[0]
    if place == 'quarto':          # gancho: o Remo e o Bitto no holograma
        inf = O(put(img, REMO, breathe(HOLD, t) if u < 4.0 else mixp(breathe(HOLD, t), pose_for('look', u, t), cl((u - 4.0) / 0.3)), 66))
        wx, wy = inf['wrL']
        fx0, fy0, fx1, fy1 = 128, 160, 222, 238
        for k in range(fy0, fy1, 3): rect(img, fx0, k, fx1 - fx0, 1, K['b1'])
        rect(img, fx0, fy0, fx1 - fx0, 2, acc); rect(img, fx0, fy1, fx1 - fx0, 2, acc); rect(img, fx0, fy0, 2, fy1 - fy0, acc); rect(img, fx1 - 2, fy0, 2, fy1 + 2 - fy0, acc)
        line(img, wx + 2, wy - 6, fx0, fy0, acc); line(img, wx + 2, wy - 6, fx0, fy1, acc)
        if u < 2.0:
            bx = 175 + 20 * math.sin(u * 3); bb_ = bitto2d(img, bx, fy1 - 4 - abs(math.sin(u * 7)) * 18, 2, t)
        else:   # empurra a borda da tela
            push = abs(math.sin(u * 5)); bx = fx1 - 20 + push * 4
            bitto2d(img, bx, fy1 - 4, 2, t, squash=0.25 * push)
            if push > 0.8: rect(img, fx1 - 2, fy0 + 30, 6, 30, K['white'])
        occ.append((fx0, fy0, fx1, fy1 + 2))
        wmood = 'wow' if u < 4 else 'ok'
    elif place == 'usina':         # energia pra fazer 1 kg do nada
        hot = u >= 9.0
        inf = O(put(img, REMO, pose_for('recoil', u - 9.1, t) if hot and u < 10.5 else breathe(HOLD if u < 3.2 else IDLE, t), 60))
        if hot: smoke(img, inf['wrL'][0], max(inf['wrL'][1] - 4, 196), t, 0.6)
        if 2.4 <= u < 9.0:
            mat = cl((u - 2.4) / 4.0)
            im, _, bot = sprite(digi.bitto, {'t': q12(t)}, 1.2, E.YAW, False)
            a = im[..., 3] > 0
            rng = np.random.default_rng(7); keep = rng.random(a.shape) < mat
            if u > 8.6: keep &= (int(t * 20) % 2 == 0)
            im2 = im.copy(); im2[..., 3] = np.where(a & keep, 255, 0)
            X0 = 192 - im.shape[1] // 2; Y0 = 254 - bot
            blit(img, im2, X0, Y0)
            ys, xs = np.nonzero(a); occ.append((X0 + xs.min(), Y0 + ys.min(), X0 + xs.max(), Y0 + ys.max()))
            rect(img, 172, 254, 40, 8, K['st0']); rect(img, 170, 252, 44, 3, K['st2'])
            if int(t * 10) % 3:
                xs_ = [236, 228, 220, 212, 204, 196]; ys_ = [176, 186, 196, 206, 214, 222]
                for k in range(5): line(img, xs_[k], ys_[k], xs_[k + 1] + (6 if k % 2 else -6), ys_[k + 1], K['white'] if k % 2 else acc, 2)
        if 7.8 <= u < 9.0:
            occ.append(calendar(img, 108, 176, max(1, min(16, int((u - 7.8) / 0.8 * 16) + 1)), acc))
        wmood = 'squint' if u > 8 else ('wow' if u > 3 else 'ok')
    elif place == 'dna':           # arquivos guardados em DNA
        act = 'shrug' if u >= 7.6 else ('lookup' if u > 4 else 'idle')
        inf = O(put(img, REMO, pose_for(act, u - 7.6, t) if act == 'shrug' else (breathe(HOLD, t) if u < 4 else pose_for(act, u, t)), 64))
        occ.append(helix(img, 196, 150, 212, t, acc))
        rect(img, 141, 176, 18, 38, K['ink']); rect(img, 143, 178, 14, 34, K['white']); rect(img, 143, 196, 14, 16, acc)   # tubo
        occ.append((141, 176, 159, 214))
        if 1.6 <= u < 4.6:
            wx, wy = inf['wrL']
            for k in range(5):
                ph = ((u - 1.6) * 1.2 + k / 5) % 1
                fx = lerp(wx, 150, ph); fy = lerp(wy, 196, ph) - math.sin(ph * math.pi) * 24
                rect(img, fx - 3, fy - 4, 7, 8, K['white']); rect(img, fx - 1, fy - 2, 3, 1, K['st0']); rect(img, fx - 1, fy, 3, 1, K['st0'])
        if u >= 6.8: bitto2d(img, 150, 210, 1, 0, col=K['st0'], eyes=True)
        wmood = 'wow' if 4.3 < u < 6.8 else 'ok'
    elif place == 'bac':           # bactérias, 31 mil gerações
        inf = O(put(img, REMO, pose_for('look' if u < 5 else ('strain' if u < 6.4 else 'lookup'), u, t), 62))
        gen = int(31500 * cl((u - 2.6) / 1.6))
        for k, dx in enumerate((128, 168, 208)):
            m = ((xx - dx) / 17) ** 2 + ((yy - 224) / 5) ** 2 <= 1
            img[m] = K['st2']; img[m & (((xx - dx) / 15) ** 2 + ((yy - 224) / 4) ** 2 <= 1)] = K['white']
            rng = np.random.default_rng(k + 3); n = int(4 + 26 * cl((u - 1.0) / 4))
            col = acc if (k == 2 and u >= 6.5) else K['haze']
            for j in range(n): img[int(224 + rng.uniform(-3, 3)), int(dx + rng.uniform(-13, 13))] = col
        occ.append((110, 218, 226, 230))
        if k == 2 and u >= 6.5: sparkles(img, (196, 214, 220, 228), t, acc, 6)
        if u >= 2.6:
            s = 'GER. ' + f'{gen:,}'.replace(',', '.'); ep.text(img, s, 166 - tw(s, 2) // 2, 168, K['white'], 2)
        if 4.4 <= u < 6.4: occ.append(calendar(img, 144, 186, max(1, min(15, int((u - 4.4) / 1.2 * 15) + 1)), acc))
        wmood = 'squint' if u > 3 and u < 6.5 else 'ok'
    elif place == 'servidor':      # programas digitais que evoluem
        if u < 7.9:
            inf = O(put(img, REMO, pose_for('look', u, t), 62))
            px0, py0 = 116, 172
            rect(img, px0 - 4, py0 - 4, 108, 58, K['ink']); rect(img, px0 - 3, py0 - 3, 106, 56, K['b0'])
            n = 0 if u < 2.6 else min(50, 2 ** int((u - 2.6) / 0.3))
            for i in range(50):
                cx_, cy_ = px0 + (i % 10) * 10 + 4, py0 + (i // 10) * 10 + 4
                if i < n:
                    on = u >= 6.2 and (i * 37) % 50 < 23
                    c = acc if on else K['b3']
                    rect(img, cx_ - 3, cy_ - 2, 7, 5, c); rect(img, cx_ - 2 + int(t * 6 + i) % 2, cy_ + 3, 2, 1, c)
                    img[int(cy_ - 1), int(cx_ - 1)] = K['ink']; img[int(cy_ - 1), int(cx_ + 2)] = K['ink']
            occ.append((px0 - 4, py0 - 4, px0 + 104, py0 + 54))
            wmood = 'wow' if u >= 6.2 else 'ok'
        else:
            act = 'shrug' if u >= 10.9 else 'idle'
            O(put(img, REMO, pose_for(act, u - 10.9, t), 62))
            occ.append(people_row(img, 130, 240, acc, int((u - 7.9) * 4) + 1))
            if u >= 10.9: qmark(img, 92, 168, K['white'])
            wmood = 'squint' if u >= 10.9 else 'ok'
    elif place == 'telhado':       # tentativa de evolução
        X = 118; G = 258
        if u < 1.6:
            O(put(img, REMO, breathe(HOLD, t), X, G))
        elif u < 2.45:
            inf = O(put(img, REMO, mixp(breathe(HOLD, t), UP, ease((u - 1.6) / 0.3)), X, G))
            wx, wy = inf['wrL']; disc(img, wx, wy - 4, 3 + (u - 1.6) * 16, acc)
            if u > 2.35: flash = 1
        elif u < 3.65:
            bb = O(put(img, digi.remo_st1, pose_for('flex', u - 2.45, t), X, G, scale=0.8)) and occ[-1]
            sparkles(img, occ[-1], t, acc, 8)
            if u > 3.55: flash = 1
        elif u < 4.95:
            O(put(img, digi.remo_st2, {'arm': 0.6 + 0.4 * math.sin(u * 6), 't': q12(t)}, X, G, scale=0.72))
            sparkles(img, occ[-1], t, acc, 12)
        elif u < 5.8:
            f = int(u * 20) % 3
            if f == 0: O(put(img, digi.remo_st2, {'arm': 0.0}, X, G, scale=0.72))
            elif f == 1: O(put(img, digi.remo_st1, IDLE, X, G))
            else: O(put(img, REMO, IDLE, X, G))
            glitch_rows(img, occ[-1], t, acc)
        else:
            inf = O(put(img, REMO, pose_for('shrug', u - 5.8, t), X, G))
            smoke(img, inf['wrL'][0], inf['wrL'][1] - 4, t, 0.8)
        wmood = 'wow' if 2.45 <= u < 4.95 else ('squint' if u >= 4.95 else 'ok')
    elif place == 'fliper':        # placar
        O(put(img, REMO, pose_for('look', u, t), 48))
        rect(img, 70, 164, 154, 86, K['ink']); rect(img, 72, 166, 150, 82, K['b0'])
        items = [('SAI DA TELA', 59.8, False), ('DNA', 61.0, True), ('PC EVOLUI', 63.0, True), ('REMO EVOLUI', 65.0, False)]
        for i, (nm, ta, ok) in enumerate(items):
            if t >= ta - 0.9:
                y = 172 + i * 19
                ep.text(img, nm, 78, y, K['white'], 2, record=False)
                if t >= ta:
                    c = K['b4'] if ok else K['f0']
                    if ok: line(img, 209, y + 7, 213, y + 12, c, 3); line(img, 213, y + 12, 220, y + 1, c, 3)
                    else: line(img, 209, y + 1, 220, y + 12, c, 3); line(img, 220, y + 1, 209, y + 12, c, 3)
        occ.append((70, 164, 224, 250))
        wmood = 'wow' if t >= 66.4 else 'squint'
    elif place == 'quartom':       # piada: 3 da manhã, BIPE com fome
        O(put(img, REMO, IDLE, 178, 238, rot=1, shadow=False))
        rect(img, 120, 228, 120, 6, K['haze'])   # coberta
        rect(img, 40, 226, 46, 6, K['br1']); rect(img, 44, 232, 4, 30, K['br0']); rect(img, 78, 232, 4, 30, K['br0'])   # criado-mudo
        sh = int(2 * math.sin(t * 50)) if (u % 1.2) < 0.5 else 0
        occ.append(bipe2d(img, 47, 184, t, acc, sh, glow=u >= 5.5))
        bitto2d(img, 63 + sh, 205, 1, t)
        if (u % 1.2) < 0.5:
            for k in range(3): line(img, 40 - k * 4, 178 - k * 5, 34 - k * 4, 172 - k * 5, acc, 2); line(img, 86 + k * 4, 178 - k * 5, 92 + k * 4, 172 - k * 5, acc, 2)
        if 1.8 <= u < 5.5: draw_text(img, 'Z', 214, 200 - (u * 8) % 16, K['st1'], 2)
        if u >= 5.5:   # a patinha sai da tela
            k = cl((u - 5.5) / 1.2)
            top = 190 - 26 * ease(k)
            rect(img, 59, top, 10, 190 - top + 6, K['b3']); rect(img, 61, top, 2, 190 - top, K['b4']); disc(img, 64, top - 3, 6, K['b3'])
            for fx in (58, 63, 68): rect(img, fx, top - 11, 3, 5, K['b4'])
            occ.append((56, top - 6, 72, 196))
            wmood = 'wow'
        if u >= 7.9: flash = 1
    # ======== Watt ========
    if t >= 1.6:
        occ.append(ep.watt(img, 30, 146, t, wmood, 1, needle_at(t) + 0.02 * math.sin(t * 3)))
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
    a = float(sys.argv[1]); b = float(sys.argv[2]); tag = sys.argv[3]
    out = os.path.join(HERE, f'{tag}.mp4'); chk = []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{AW}x{AH}', '-r', '30', '-i', '-',
                          '-vf', 'scale=1080:1920:flags=neighbor', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '12M', '-minrate', '12M', '-maxrate', '12M', '-bufsize', '12M',
                          '-x264-params', 'nal-hrd=cbr:force-cfr=1', '-pix_fmt', 'yuv420p', '-r', '30', out + '.tmp.mp4'], stdin=subprocess.PIPE)
    for f in range(int(round(a * 30)), int(round(b * 30))):
        p.stdin.write(frame(f / 30, chk).tobytes())
    p.stdin.close(); p.wait()
    if p.returncode == 0: os.replace(out + '.tmp.mp4', out)
    pickle.dump(chk, open(os.path.join(HERE, f'{tag}.pkl'), 'wb'))
    print('ok', p.returncode)
