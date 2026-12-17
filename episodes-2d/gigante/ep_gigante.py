"""Virar um gigante de 15 metros — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: o próprio Remo escalado (camiseta rasgando no ombro, tênis estourado), sem nada de gigante de anime.
python3 ep_gigante.py --frames 1,9.5   |   python3 ep_gigante.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens, rig
from rig import V, sd_box, sd_ell
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('sky', '#9fb3c8'), ('stone', '#7d6e5d'), ('grass', '#588157'), ('cold', '#1b263b'), ('sea', '#2a6f8f')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# sprites maiores que o canvas padrão (o gigante passa de escala 1)
_sprite0 = E.sprite
_SPB = {}
def sprite_big(build, pose, scale, yaw, flip=False):
    if scale <= 0.82: return _sprite0(build, pose, scale, yaw, flip)
    Wd, H = int(84 * scale / 0.8) + 4, int(104 * scale / 0.8) + 4
    key = (build.__name__, E._pkey(pose), scale, yaw, flip)
    if key not in _SPB:
        im, info = rig.render(pose, yaw, size=(Wd, H), origin=(Wd // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SPB[key] = (im, info, bot)
    return _SPB[key]
E.sprite = sprite_big

aliens._m('tenis', ['#525a6a', '#8e98a8', '#d4dce6', '#fff8e7'])
aliens._m('cinza', ['#2e1e36', '#525a6a', '#6e5a7e', '#8e98a8'])
aliens._m('osso', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])

def gigante(P):
    """o Remo crescido: camiseta rasgando na costura do ombro e tênis estourado (dedão pra fora)"""
    out, J_ = remo(P)
    Rch = J_['Rch']
    ex = [('pele', lambda p, c=J_['shL'] + Rch @ V(0, 1.0, 1.5): sd_ell(p, c, V(2.6, 2.2, 2.4), Rch)),     # rasgo no ombro
          ('pele', lambda p, c=J_['shR'] + Rch @ V(0, 1.6, 1.0): sd_ell(p, c, V(2.0, 1.6, 2.0), Rch)),
          ('tenis', lambda p, c=J_['ftL']: sd_ell(p, c, V(3.0, 2.4, 5.4))),
          ('tenis', lambda p, c=J_['ftR']: sd_ell(p, c, V(3.0, 2.4, 5.4))),
          ('pele', lambda p, c=J_['ftL'] + V(0, 0.2, 5.0): sd_ell(p, c, V(1.4, 1.2, 1.4))),                 # dedão furando o tênis
          ('pele', lambda p, c=J_['ftR'] + V(0, 0.2, 5.0): sd_ell(p, c, V(1.4, 1.2, 1.4)))]
    return out + ex, J_

def sombra(P):
    """silhueta neutra (o homem mais alto): nada de retrato, só um boneco cinza"""
    out, J_ = remo(P)
    return [('cinza', f) for m, f in out], J_

ACCS = dict(hook='#ffd24a', ch1='#f4a261', ch2='#e9ecef', ch3='#c1121f', ch4='#2a9d8f', score='#8ecae6', joke='#f4a261')
CH = dict(gancho='hook', peso='ch1', osso='ch2', recorde='ch3', colunas='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['peso']: '1 PESO', S['osso']: '2 OSSO', S['recorde']: '3 RECORDE', S['colunas']: '4 COLUNAS', S['placar']: 'PLACAR'}
LAB = [(0.0, W('O', 'gancho') - 0.1, '15 METROS?', 'MAIS QUE 5 ANDARES', 'white'),
       (W('O', 'gancho') - 0.1, S['peso'], 'COBAIA: REMO', None, 'acc'),
       (S['peso'] + 1.2, W('Pra', 'peso'), '1,75 M', '70 QUILOS', 'acc'),
       (W('Pra', 'peso'), W('Só', 'peso'), '8,6 VEZES', 'MAIS ALTO', 'acc'),
       (W('Só', 'peso'), W('O', 'peso', 1), 'PESO X 630', None, 'acc'),
       (W('O', 'peso', 1), S['osso'], '44 TONELADAS', 'UNS 30 CARROS', 'acc'),
       (S['osso'] + 1.2, W('Mas', 'osso'), 'OSSO X 74', 'MAIS LARGO', 'acc'),
       (W('Mas', 'osso'), W('Ou', 'osso'), 'PESO X 630', None, 'acc'),
       (W('Ou', 'osso'), W('É', 'osso'), 'PRESSÃO X 8,6', None, 'acc'),
       (W('É', 'osso'), S['recorde'], '+7 REMOS', 'NAS COSTAS', 'white'),
       (S['recorde'] + 1.2, W('Andava', 'recorde'), '2,72 METROS', 'O MAIS ALTO', 'acc'),
       (W('Andava', 'recorde'), W('morreu', 'recorde'), 'APARELHO', 'NAS PERNAS', 'white'),
       (W('morreu', 'recorde'), W('Com', 'recorde'), 'MORREU AOS 22', None, 'acc'),
       (W('Com', 'recorde'), S['colunas'], 'SÓ 1 METRO', 'A MAIS', 'white'),
       (S['colunas'] + 1.2, W('mas', 'colunas'), 'BALEIA', '190 TONELADAS', 'acc'),
       (W('mas', 'colunas'), W('Em', 'colunas'), 'A ÁGUA SEGURA', None, 'white'),
       (W('Em', 'colunas'), W('com', 'colunas'), 'DINOSSAURO', '+60 TONELADAS', 'acc'),
       (W('com', 'colunas'), W('Pra', 'colunas'), 'PERNA DE', 'COLUNA', 'white'),
       (W('Pra', 'colunas'), S['placar'], 'OUTRO ESQUELETO', None, 'acc'),
       (S['placar'] + 1.2, W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'VEREDITO', None, 'acc'),
       (S['loop'] + 0.3, W('Agora', 'loop'), 'PRIMEIRO PASSO', None, 'white'),
       (W('Agora', 'loop'), W('A', 'loop'), 'MAIOR PACIENTE', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('peso', 'peso'), 0.3), (W('toneladas', 'peso'), 0.2), (W('pressão', 'osso'), 0.1),
                        (W('morreu', 'recorde'), 0.05), (W('baleia-azul', 'colunas'), 0.25), (W('colunas', 'colunas'), 0.3),
                        (W('esqueleto', 'colunas'), 0.08), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
LIE = P(armL=(0.2, 0.25, 0.3), armR=(0.2, 0.25, 0.3))
CARRY = P(armL=(2.6, 0.4, 1.7), armR=(2.6, 0.4, 1.7), chest=(0.12, 0, 0), head=(0.15, 0, 0), legL=(0.25, 0.15, 0.45), legR=(-0.1, 0.15, 0.45))

# ---------------- cenários ----------------
bands = E.bands
def build_city():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (110, 'b3'), (170, 'sky')])
    rng = np.random.default_rng(3)
    for k in range(9):   # casinhas e telhados lá longe
        x = int(rng.uniform(0, AW)); w = int(rng.uniform(16, 30)); h = int(rng.uniform(14, 26))
        rect(img, x, 236 - h, w, h, K['st0']); rect(img, x - 2, 236 - h - 4, w + 4, 4, K['br0'])
        for j in range(w // 7): rect(img, x + 3 + j * 7, 236 - h + 5, 3, 3, K['cold'])
    rect(img, 0, 236, AW, 10, K['stone'])   # muro baixo de pedra
    for x in range(0, AW, 9):
        rect(img, x, 236, 1, 10, K['br0']); rect(img, x + 4, 241, 1, 5, K['br0'])
    rect(img, 0, 236, AW, 1, K['st1'])
    img[yy >= 246] = K['grass']; img[yy >= GROUND - 2] = K['stone']; img[yy >= GROUND + 18] = K['br0']
    img[(yy >= 246) & (yy < GROUND - 2) & ((xx * 7 + yy * 3) % 11 == 0)] = K['b0']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'cold'), (100, 'st0')])
    img[(yy > 100) & (yy < GROUND) & ((xx % 30 == 0) | (yy % 30 == 10))] = K['cold']
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 6] = K['st0']; img[yy >= GROUND + 30] = K['cold']
    img[(yy >= GROUND + 6) & ((xx + yy) % 16 == 0)] = K['st1']
    return img
def build_xray():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (150, 'cold')])
    img[((xx % 20 == 0) | (yy % 20 == 0)) & (yy > 60)] = K['b1']
    img[yy >= GROUND - 2] = K['b1']; img[yy >= GROUND + 4] = K['b0']
    return img
def build_museum():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'br0'), (90, 'br1')])
    img[(yy > 90) & (yy < GROUND) & (xx % 40 < 2)] = K['br0']
    rect(img, 0, GROUND - 12, AW, 10, K['br0'])   # rodapé
    img[yy >= GROUND - 2] = K['br2']; img[yy >= GROUND + 8] = K['br1']; img[yy >= GROUND + 30] = K['br0']
    img[(yy >= GROUND + 8) & (xx % 24 == 0)] = K['br0']
    return img
def build_sea():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'sea'), (200, 'b2'), (240, 'b1'), (290, 'b0')])
    img[(np.abs(yy - 150) < 1)] = K['b4']
    return img
def build_plain():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'b3'), (190, 'sky'), (220, 'f2')])
    for k, (x, h) in enumerate(((40, 30), (120, 22), (210, 36))):   # morros
        d = np.hypot((xx - x) / 2.2, yy - 236); img[(d < h) & (yy < 236)] = K['b3' if k % 2 else 'st1']
    img[yy >= 236] = K['grass']; img[yy >= GROUND - 2] = K['br2']; img[yy >= GROUND + 20] = K['br1']
    img[(yy >= 236) & (yy < GROUND - 2) & ((xx * 5 + yy * 3) % 13 == 0)] = K['b0']
    return img
def build_street():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (120, 'b3'), (180, 'sky')])
    rect(img, 120, 152, 140, 88, K['st1']); rect(img, 120, 152, 140, 4, K['st0'])   # hospital
    for r in range(4):
        for c in range(8): rect(img, 128 + c * 16, 162 + r * 18, 9, 10, K['b3'] if (r + c) % 3 else K['f2'])
    rect(img, 176, 124, 28, 26, K['white']); rect(img, 184, 130, 3, 14, K['cold']); rect(img, 194, 130, 3, 14, K['cold']); rect(img, 184, 136, 13, 3, K['cold'])
    img[yy >= 240] = K['st0']; img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 20] = K['st0']
    for x in range(10, AW, 34): rect(img, x, GROUND + 8, 16, 2, K['white'])   # vagas
    return img
BG = dict(city=build_city(), lab=build_lab(), xray=build_xray(), museum=build_museum(), sea=build_sea(), plain=build_plain(), street=build_street())
LUGAR = dict(gancho='city', peso='lab', osso='xray', recorde='museum', colunas='sea', placar='lab', loop='street')

def cloud(img, x, y, s=1.0, col=None):
    col = K['white'] if col is None else col
    for dx, dy, r in ((0, 0, 7), (8, -3, 8), (17, 0, 7), (9, 3, 6)):
        disc(img, x + dx * s, y + dy * s, r * s, col)

def ambient(img, place, t):
    rng = np.random.default_rng(2)
    if place in ('city', 'street', 'plain'):
        for k in range(3):
            x = (rng.uniform(0, AW) + t * (4 + k * 2)) % (AW + 60) - 30
            cloud(img, x, 158 + k * 12, 1.0, K['white'] if k % 2 else K['st2'])
    elif place == 'sea':
        for k in range(16):   # bolhas
            ph = (t * 0.4 + k * 0.13) % 1
            x = rng.uniform(10, 260) + 3 * math.sin(t * 2 + k); y = 300 - ph * 140
            if y > 156: rect(img, x, y, 2, 2, K['b4'])
        for k in range(6):   # raios de luz
            x0 = 20 + k * 45 + 10 * math.sin(t * 0.5 + k)
            for y in range(152, 250, 3): rect(img, x0 + (y - 152) * 0.3, y, 1, 1, K['b3'])
    elif place in ('museum', 'lab', 'xray'):
        for k in range(14):   # poeira no ar
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(150, GROUND) + t * 3) % (GROUND - 150) + 150
            img[int(y), int(x)] = K['st2'] if place != 'xray' else K['b3']

# ---------------- objetos ----------------
def building(img, x, h, floors=5, t=0):
    w = 40; y0 = GROUND - h
    rect(img, x - 1, y0 - 1, w + 2, h + 1, K['ink']); rect(img, x, y0, w, h, K['stone'])
    fh = h / floors
    for f in range(floors):
        yf = y0 + f * fh
        rect(img, x, yf, w, 1, K['br0'])
        for c in range(3):
            lit = (int(t * 0.7) + f + c) % 4 == 0
            rect(img, x + 5 + c * 12, yf + fh * 0.3, 7, max(2, fh * 0.4), K['f2'] if lit else K['cold'])
    draw_text(img, '5', x + w + 4, y0 + 2, K['white'], 2)
    return (x - 2, y0 - 2, x + w + 14, GROUND)

def dust(img, x, k, n=12):
    if k < 0 or k > 0.7: return
    for i in range(n):
        a = math.pi + (i + 0.5) * math.pi / n
        r = 6 + 26 * k
        rect(img, x + math.cos(a) * r, GROUND - 2 + math.sin(a) * r * 0.35, 3, 2, K['st2'] if i % 2 else K['f2'])

def car(img, x, y, col):
    rect(img, x - 1, y + 2, 16, 6, K['ink']); rect(img, x, y + 3, 14, 4, col); rect(img, x + 3, y, 7, 4, col)
    rect(img, x + 4, y + 1, 2, 2, K['b4']); rect(img, x + 7, y + 1, 2, 2, K['b4'])
    rect(img, x + 2, y + 7, 3, 2, K['ink']); rect(img, x + 9, y + 7, 3, 2, K['ink'])

def scale_dial(img, cx, cy, v, acc, vmax=50):
    """balança: mostrador de 0 a 50 toneladas"""
    rect(img, cx - 34, cy + 26, 68, 8, K['ink']); rect(img, cx - 33, cy + 27, 66, 6, K['st1'])   # prato
    rect(img, cx - 3, cy + 12, 6, 14, K['st0'])
    disc(img, cx, cy, 24, K['ink']); disc(img, cx, cy, 22, K['white'])
    for k in range(11):
        a = math.pi * 0.75 + k * math.pi * 1.5 / 10
        line(img, cx + math.cos(a) * 16, cy + math.sin(a) * 16, cx + math.cos(a) * 20, cy + math.sin(a) * 20, K['cold'] if k < 9 else K['f0'], 1)
    a = math.pi * 0.75 + math.pi * 1.5 * cl(v / vmax)
    line(img, cx, cy, cx + math.cos(a) * 18, cy + math.sin(a) * 18, K['f0'], 2); disc(img, cx, cy, 2, K['ink'])
    return (cx - 35, cy - 25, cx + 35, cy + 35)

def cube(img, cx, cy, sx, sy, sz, col):
    """cubinho em perspectiva que estica em x (lados), y (cima) e z (frente)"""
    w, h, d = 16 * sx, 16 * sy, 9 * sz
    x0, y0 = cx - w / 2, cy - h / 2
    pts_top = [(x0, y0), (x0 + w, y0), (x0 + w + d, y0 - d), (x0 + d, y0 - d)]
    for i in range(int(d) + 1):   # lado de cima e lateral em fatias
        rect(img, x0 + i, y0 - i, w, 1, K['st2']); rect(img, x0 + w + i, y0 - i, 1, h, K['st0'])
    rect(img, x0, y0, w, h, col)
    for (a, b) in zip(pts_top, pts_top[1:] + pts_top[:1]): line(img, a[0], a[1], b[0], b[1], K['ink'], 1)
    line(img, x0, y0, x0, y0 + h, K['ink']); line(img, x0, y0 + h, x0 + w, y0 + h, K['ink']); line(img, x0 + w, y0 + h, x0 + w, y0, K['ink'])
    line(img, x0 + w, y0 + h, x0 + w + d, y0 + h - d, K['ink']); line(img, x0 + w + d, y0 + h - d, x0 + w + d, y0 - d, K['ink'])
    return (int(x0 - 2), int(y0 - d - 2), int(x0 + w + d + 2), int(y0 + h + 2))

def arrow(img, x0, y0, x1, y1, col, w=2):
    line(img, x0, y0, x1, y1, col, w)
    a = math.atan2(y1 - y0, x1 - x0)
    for s in (-1, 1):
        line(img, x1, y1, x1 - 6 * math.cos(a + s * 0.5), y1 - 6 * math.sin(a + s * 0.5), col, w)

def bone_cut(img, cx, cy, r, acc):
    """corte do osso visto de cima: casca branca e miolo esponjoso"""
    disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['white']); disc(img, cx, cy, r * 0.62, K['st2'])
    rng = np.random.default_rng(5)
    for k in range(int(r * 1.5)):
        a = rng.uniform(0, math.tau); d = rng.uniform(0, r * 0.55)
        rect(img, cx + math.cos(a) * d, cy + math.sin(a) * d, 1, 1, K['st0'])
    return (int(cx - r - 2), int(cy - r - 2), int(cx + r + 2), int(cy + r + 2))

def gauge(img, cx, cy, v, acc):
    """ponteiro de pressão: verde, amarelo, vermelho"""
    disc(img, cx, cy, 26, K['ink']); disc(img, cx, cy, 24, K['cold'])
    for k in range(30):
        a = math.pi + k * math.pi / 29; col = K['grass'] if k < 12 else K['f1'] if k < 20 else K['f0']
        for rr in (18, 19, 20, 21): rect(img, cx + math.cos(a) * rr, cy + math.sin(a) * rr, 1, 1, col)
    a = math.pi + math.pi * cl(v)
    line(img, cx, cy, cx + math.cos(a) * 20, cy + math.sin(a) * 20, K['white'], 2); disc(img, cx, cy, 3, K['st2'])
    rect(img, cx - 26, cy + 2, 52, 24, K['ink'])
    return (cx - 27, cy - 27, cx + 27, cy + 26)

def tape(img, x, y_top, ppm, acc, marks=3):
    """fita métrica na parede: um traço por 10 cm, número a cada metro"""
    rect(img, x - 1, y_top - 1, 10, GROUND - y_top + 1, K['ink']); rect(img, x, y_top, 8, GROUND - y_top, K['f2'])
    for k in range(int((GROUND - y_top) / ppm * 10) + 1):
        y = GROUND - k * ppm / 10
        rect(img, x, y, 4 if k % 10 else 8, 1, K['ink'])
        if k % 10 == 0 and k: draw_text(img, str(k // 10), x + 11, y - 6, K['white'], 2)
    return (x - 2, y_top - 2, x + 22, GROUND)

def brace(img, inf, t):
    """aparelho nas pernas: duas hastes de metal por perna, com cintas"""
    for s in 'LR':
        k = J(inf, 'kn' + s); a = J(inf, 'an' + s); h = J(inf, 'hp' + s)
        for dx in (-3, 3):
            line(img, h[0] + dx, h[1] + 6, a[0] + dx, a[1] - 1, K['st2'], 1)
        for p in (k, ((h[0] + k[0]) / 2, (h[1] + k[1]) / 2 + 4), ((k[0] + a[0]) / 2, (k[1] + a[1]) / 2)):
            rect(img, p[0] - 4, p[1], 9, 2, K['br1'])

def whale(img, cx, cy, t, s=1.0):
    """baleia-azul original: corpo comprido cinza-azulado com manchas claras"""
    n = 28; pts = []
    for i in range(n):
        k = i / (n - 1)
        x = cx + (k - 0.5) * 170 * s; y = cy + 4 * math.sin(t * 1.6 - k * 4) * k
        r = (15 * (1 - abs(k - 0.32) * 1.35) + 3) * s
        pts.append((x, y, max(3, r)))
    tx, ty, _ = pts[-1]; fl = 10 * math.sin(t * 1.6 - 4)
    for sgn in (-1, 1):
        line(img, tx, ty, tx + 14 * s, ty + sgn * 12 * s + fl, K['ink'], 6); line(img, tx, ty, tx + 13 * s, ty + sgn * 11 * s + fl, K['b2'], 4)
    for x, y, r in pts: disc(img, x, y, r + 1, K['ink'])
    rng = np.random.default_rng(8)
    for i, (x, y, r) in enumerate(pts):
        disc(img, x, y, r, K['b2']); rect(img, x - 2, y + r * 0.35, 5, r * 0.6, K['st1'])
    for i, (x, y, r) in enumerate(pts[3:-4]):
        if i % 3 == 0: rect(img, x + rng.uniform(-2, 2), y - r * 0.5, 2, 2, K['b3'])
    hx_, hy_, hr = pts[0]
    rect(img, hx_ + 8 * s, hy_ - 2, 2, 2, K['ink'])   # olho
    line(img, hx_ - 6, hy_ + 5, hx_ + 26 * s, hy_ + 7, K['ink'], 1)   # boca
    line(img, pts[9][0], pts[9][1] + 6, pts[9][0] - 6, pts[9][1] + 16, K['ink'], 4)   # nadadeira
    return (int(pts[0][0] - 20), int(cy - 24 * s), int(tx + 18 * s), int(cy + 24 * s))

def dino(img, x, t, s=1.0, walk=True, cols=False, col=None, toy=False):
    """titanossauro original: bege com listras marrons, pernas grossas feito colunas"""
    gy = GROUND - 1
    body_y = gy - 44 * s; bx = x
    c1 = K['f2'] if col is None else col; c0 = K['sk1']
    ph = t * 2.2 if walk else 0
    legs = [(-26, 0), (-12, 1), (14, 0), (26, 1)]
    for i, (lx, alt) in enumerate(legs):   # pernas: colunas que alternam
        lift = 3 * s * max(0, math.sin(ph + alt * math.pi)) if walk else 0
        X = bx + lx * s; w = 11 * s; h = 40 * s - lift
        rect(img, X - w / 2 - 1, gy - h - 1, w + 2, h + 1, K['ink'])
        rect(img, X - w / 2, gy - h, w, h, (K['sk1'] if i % 2 else c1) if not cols else K['white'])
        rect(img, X - w / 2, gy - h, 2, h, K['br1'] if not cols else K['st2'])
    for k in range(10):   # cauda
        q = k / 9; disc(img, bx + 40 * s + q * 46 * s, body_y + q * 10 * s + 2 * math.sin(t * 2 + q * 3), (11 - 8 * q) * s, K['ink'])
    for k in range(10):
        q = k / 9; disc(img, bx + 40 * s + q * 46 * s, body_y + q * 10 * s + 2 * math.sin(t * 2 + q * 3), (10 - 8 * q) * s, c0)
    m = ((xx - bx) / (40 * s)) ** 2 + ((yy - body_y) / (20 * s)) ** 2
    img[m < 1.12] = K['ink']; img[m < 1.0] = c1; img[(m < 1.0) & (yy > body_y + 8 * s)] = c0
    for k in range(-3, 4):   # listras nas costas
        line(img, bx + k * 9 * s, body_y - 19 * s, bx + k * 9 * s + 2, body_y - 10 * s, K['br1'], 2)
    nk = []
    sway = 3 * math.sin(t * 1.1)
    for k in range(12):   # pescoço comprido
        q = k / 11; nk.append((bx - 22 * s - q * 34 * s + sway * q, body_y - 6 * s - q * 62 * s * (1 - 0.25 * q), (8 - 3.5 * q) * s))
    for X, Y, r in nk: disc(img, X, Y, r + 1, K['ink'])
    for X, Y, r in nk: disc(img, X, Y, r, c1)
    hx_, hy_, _ = nk[-1]
    disc(img, hx_ - 6 * s, hy_ + 1, 6 * s + 1, K['ink']); disc(img, hx_ - 6 * s, hy_ + 1, 6 * s, c1)
    rect(img, hx_ - 8 * s, hy_ - 1, 2, 2, K['ink'])
    top = min(hy_ - 8 * s, body_y - 22 * s)
    return (int(hx_ - 14 * s), int(top), int(bx + 88 * s), gy + 1)

def skeleton_h(img, x, gy, h, col):
    """esqueleto humano de traço"""
    u = h / 100
    disc(img, x, gy - 92 * u, 7 * u, col); disc(img, x, gy - 92 * u, 5 * u, K['cold'])
    line(img, x, gy - 85 * u, x, gy - 48 * u, col, 2)
    for k in range(4): line(img, x - 9 * u, gy - (80 - k * 7) * u, x + 9 * u, gy - (80 - k * 7) * u, col, 1)
    line(img, x - 10 * u, gy - 48 * u, x + 10 * u, gy - 48 * u, col, 2)
    for s in (-1, 1):
        line(img, x + s * 6 * u, gy - 48 * u, x + s * 7 * u, gy, col, 2)
        line(img, x + s * 11 * u, gy - 82 * u, x + s * 14 * u, gy - 52 * u, col, 1)

def skeleton_d(img, x, gy, s, col):
    """esqueleto de titanossauro de traço: pernas grossas"""
    by = gy - 44 * s
    for lx in (-24, -10, 14, 26):
        rect(img, x + lx * s - 4 * s, by + 4 * s, 8 * s, gy - by - 4 * s, col); rect(img, x + lx * s - 2 * s, by + 6 * s, 4 * s, gy - by - 10 * s, K['cold'])
    line(img, x - 34 * s, by, x + 36 * s, by + 2 * s, col, 3)
    for k in range(9): line(img, x - 28 * s + k * 8 * s, by, x - 28 * s + k * 8 * s, by + 14 * s, col, 1)
    pts = [(x - 34 * s - q * 30 * s, by - q * 54 * s) for q in np.linspace(0, 1, 7)]
    for a, b in zip(pts, pts[1:]): line(img, a[0], a[1], b[0], b[1], col, 2)
    disc(img, pts[-1][0] - 4 * s, pts[-1][1], 4 * s, col)
    line(img, x + 36 * s, by + 2 * s, x + 80 * s, by + 14 * s, col, 2)

def nurse(img, x, y, t, k):
    bob = int((t * 6 + k) % 2)
    disc(img, x, y - 14 - bob, 3, K['sk2']); rect(img, x - 3, y - 11 - bob, 7, 9, K['white']); rect(img, x - 3, y - 2, 2, 3, K['st0']); rect(img, x + 2, y - 2, 2, 3, K['st0'])

def ladder(img, x, y0, y1):
    line(img, x, y1, x + 6, y0, K['br2'], 1); line(img, x + 7, y1, x + 13, y0, K['br2'], 1)
    for k in range(int((y1 - y0) / 5)):
        yk = y1 - k * 5; f = (y1 - yk) / (y1 - y0); rect(img, x + 6 * f, yk, 8, 1, K['br2'])

def crack(img, cx, cy, k, col):
    pts = [(cx - 14, cy - 2), (cx - 6, cy + 3), (cx, cy - 4), (cx + 6, cy + 4), (cx + 14, cy - 1)]
    n = int(len(pts) * cl(k)) + 1
    for a, b in zip(pts[:n], pts[1:n]): line(img, a[0], a[1], b[0], b[1], col, 2)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def walkx(u, ph=0.8): return pose_for('walk', u, 0)

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    w = lambda p, k=0: W(p, cena, k) - t0
    if cena == 'gancho':
        tC = w('crescesse'); tP = w('prédio'); tT = w('tremendo'); tS = w('Só'); tO = w('O')
        if u < tO:
            s = seg(u, [(0, 0.34), (tC, 0.34), (tC + 0.25, 0.62), (tC + 0.45, 0.55), (tC + 0.7, 0.86), (tC + 0.9, 0.8), (tC + 1.15, 1.06), (tC + 1.4, 0.96), (tC + 1.6, 1.0)])
            s = round(s * 24) / 24
            if u > tP - 0.3:
                hb = ease(cl((u - tP + 0.3) / 0.5))
                occ.append(building(img, 176, int(102 * hb) + 2, 5, t))
            x = 100
            if u < tT: pose = breathe(IDLE, t) if u < tC else pose_for('lookup', u, t) if u < tC + 1.6 else pose_for('look', u, t)
            elif u < tS:
                pose = pose_for('walk', u - tT, t); x = 100 + 10 * (u - tT)
                st = ((u - tT) % 0.4)
                shake = 2 if st < 0.12 else 0
                dust(img, x - 6 + 12 * (int((u - tT) / 0.4) % 2), st)
            else:
                x = 100 + 10 * (tS - tT); k = u - tS
                pose = E.keyp([(0, pose_for('walk', tS - tT, t)), (0.2, pose_for('recoil', 0.2, t)), (0.6, pose_for('strain', k, t)), (9, pose_for('strain', k, t))], k)
            if tC + 1.6 < u and u < tT:   # nuvem passando na altura do peito
                cloud(img, 260 - (u - tC - 1.6) * 40, 196, 0.8)
            inf, bb = put(img, gigante, pose, x, scale=s); occ.append(bb)
            if u > tS:
                kx, ky = J(inf, 'knL'); ax, ay = J(inf, 'anL')
                if int(t * 6) % 2: crack(img, (kx + ax) / 2, (ky + ay) / 2, 1, acc)
                wmood = 'squint'
            else: wmood = 'wow'
        else:   # rebobina: o Remo normal
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t), 100); occ.append(bb)
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'peso':
        tP = w('Pra'); tS = w('Só'); tO = w('O', 1); tc = (w('cima'), w('lados'), w('frente')); tpe = w('peso')
        if u < tP:   # o Remo e a régua de 1,75 m
            inf, bb = put(img, remo, react(u, t, [1.3]), 90, scale=0.6); occ.append(bb)
            top = bb[1]
            rect(img, 120, top, 2, GROUND - top, K['white']); rect(img, 116, top, 10, 2, K['white']); rect(img, 116, GROUND - 2, 10, 2, K['white'])
            occ.append(panel(img, '1,75 M', 132, top + 20, acc)); occ.append((114, top - 1, 128, GROUND))
            occ.append(panel(img, '70 KG', 132, top + 46, K['white']))
        elif u < tS:   # contorno cresce até 15 m
            k = ease(cl((u - tP - 0.3) / 2.2))
            s = 0.18 + (1.04 - 0.18) * k; s = round(s * 24) / 24
            im, info, bot = E.sprite(gigante, IDLE, s, E.YAW)
            a = im[..., 3] > 0; edge = a & ~(np.roll(a, 1, 0) & np.roll(a, -1, 0) & np.roll(a, 1, 1) & np.roll(a, -1, 1))
            X = int(150 - im.shape[1] / 2); Y = GROUND - bot
            ys, xs = np.nonzero(edge)
            for y_, x_ in zip(ys, xs):
                if 0 <= Y + y_ < AH and 0 <= X + x_ < AW and (y_ + x_ + int(t * 8)) % 3: img[Y + y_, X + x_] = acc
            ys, xs = np.nonzero(a); occ.append((X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1))
            inf, bb = put(img, remo, pose_for('lookup', u, t), 70, scale=0.26); occ.append(bb)
            v = 1 + 7.6 * k; s_ = f'X{v:.1f}'.replace('.', ',')
            occ.append(panel(img, s_, 196, 180, acc))
            wmood = 'wow'
        elif u < tO:   # o cubinho estica nas 3 direções e o peso sobe
            sx = 1 + ease(cl((u - tc[1]) / 0.4)); sy = 1 + ease(cl((u - tc[0]) / 0.4)); sz = 1 + ease(cl((u - tc[2]) / 0.4))
            occ.append(cube(img, 150, 214, 1 + 1.4 * (sx - 1), 1 + 1.4 * (sy - 1), 1 + 1.4 * (sz - 1), acc))
            if u > tc[0]: arrow(img, 128, 236, 128, 186, K['white'])
            if u > tc[1]: arrow(img, 160, 248, 210, 248, K['white'])
            if u > tc[2]: arrow(img, 186, 226, 214, 198, K['white'])
            occ.append((120, 180, 220, 252))
            inf, bb = put(img, remo, react(u, t, [tc[0] + 0.1, tpe + 0.2]), 64, scale=0.6); occ.append(bb)
            if u > tpe: occ.append(panel(img, 'X 630', 150, 160, acc))
        else:   # balança: 44 toneladas, uns 30 carros
            v = 44 * eout(cl((u - tO - 0.3) / 1.4)) + (0.6 * math.sin(t * 20) if u - tO < 1.8 else 0)
            occ.append(scale_dial(img, 76, 196, v, acc))
            occ.append(panel(img, f'{int(round(min(44, v)))} T', 54, 236, acc))
            tc_ = w('trinta')
            n = int(30 * cl((u - tc_ + 0.4) / 1.4))
            for i in range(n):
                c, r = i % 6, i // 6
                car(img, 130 + c * 17, 246 - r * 11, [K['f0'], K['b3'], K['f1'], K['st2'], K['grass']][(i * 7) % 5])
            if n: occ.append((128, 244 - 5 * 11 + 8, 130 + 6 * 17, GROUND))
            if n == 0:
                inf, bb = put(img, gigante, pose_for('shrug', u, t), 170, scale=0.6); occ.append(bb)
    elif cena == 'osso':
        tM = w('Mas'); tO = w('Ou'); tE = w('É')
        if u < tM:   # o corte do osso engrossa x74 (área), só em duas direções
            k = ease(cl((u - 1.6) / 2.4)); r = 5 + 26 * k
            occ.append(bone_cut(img, 170, 206, r, acc))
            if u > 1.6: arrow(img, 170 - r - 14, 206, 170 - r - 2, 206, acc); arrow(img, 170 + r + 14, 206, 170 + r + 2, 206, acc)
            if u > 1.6: arrow(img, 170, 206 - r - 14, 170, 206 - r - 2, acc); arrow(img, 170, 206 + r + 14, 170, 206 + r + 2, acc)
            occ.append((130, 160, 212, 252))
            inf, bb = put(img, remo, react(u, t, [w('setenta') - 0.2]), 64, scale=0.6); occ.append(bb)
        elif u < tO:   # mas carrega x630: barra muito maior
            k = ease(cl((u - tM) / 1.4))
            for i, (lbl, v, col) in enumerate((('OSSO', 74, K['white']), ('PESO', 630, acc))):
                h = int(96 * v / 630 * k) + 2; x = 128 + i * 52
                rect(img, x - 1, GROUND - h - 1, 30, h + 1, K['ink']); rect(img, x, GROUND - h, 28, h, col)
                draw_text(img, f'X{v}', x + 14 - tw(f'X{v}', 2) // 2, GROUND - h - 16, K['white'], 2) if h > 10 else None
                occ.append((x - 2, GROUND - h - 18, x + 30, GROUND))
            inf, bb = put(img, remo, react(u, t, [0.3]), 64, scale=0.6); occ.append(bb)
        elif u < tE:   # pressão x8,6: ponteiro no vermelho
            v = 0.15 + 0.8 * ease(cl((u - tO - 1.8) / 1.0)) + (0.03 * math.sin(t * 30) if u - tO > 2.8 else 0)
            occ.append(gauge(img, 168, 208, v, acc))
            s = 'X1' if u - tO < 2.2 else 'X8,6'
            draw_text(img, s, 168 - tw(s, 2) // 2, 214, K['f0'] if v > 0.7 else K['white'], 2)
            inf, bb = put(img, remo, react(u, t, [w('oito') + 0.1]), 64, scale=0.6); occ.append(bb)
            if v > 0.7: wmood = 'squint'
        else:   # mais 7 Remos nas costas
            k = u - tE; n = int(cl((u - w('sete') + 0.3) / 1.6) * 7.99)
            pose = pose_for('strain', u, t) if n > 2 else CARRY
            pose = dict(pose, armL=CARRY['armL'], armR=CARRY['armR'])
            inf, bb = put(img, remo, pose, 120 + (1 if n > 3 and int(t * 20) % 2 else 0), scale=0.6); occ.append(bb)
            py = bb[1] + 3
            rect(img, 62, py - 2, 118, 5, K['ink']); rect(img, 63, py - 1, 116, 3, K['br2'])   # tábua nos ombros
            for i in range(n):
                ti = w('sete') - 0.3 + i * 1.6 / 8
                hop = 10 * max(0, math.sin(math.pi * cl((u - ti) / 0.35)))
                inf2, bb2 = put(img, remo, breathe(IDLE, t + i), 72 + i * 16, ground=py - 2 - hop, scale=0.28, shadow=False); occ.append(bb2)
            occ.append((60, py - 4, 182, py + 4))
            wmood = 'squint'
    elif cena == 'recorde':
        tA = w('Andava'); tM = w('morreu'); tB = w('bolha'); tC = w('Com')
        ppm = 35
        occ.append(tape(img, 64, GROUND - int(3 * ppm) - 2, ppm, acc))
        pose_s = breathe(IDLE, t + 0.7)
        inf2, bb2 = put(img, sombra, pose_s, 172, scale=0.62, sq=2.72 / 1.75 * 0.97)
        occ.append(bb2)
        inf, bb = put(img, remo, react(u, t, [1.4, tC + 0.3]), 124, scale=0.6); occ.append(bb)
        h1 = GROUND - int(1.75 * ppm); h2 = GROUND - int(2.72 * ppm)
        if u > 1.0:
            for x in range(76, 200, 4): rect(img, x, h2, 2, 1, K['white'])
        if u > tA:
            brace(img, inf2, t)
        if tM < u:
            img = (img.astype(np.uint16) * 3 // 4).astype(np.uint8) if u < tC else img
        if tB < u < tC:
            ax, ay = J(inf2, 'anR')
            if int(t * 4) % 2: disc(img, ax + 2, ay - 2, 2, acc)
        if u > tC:   # só 1 metro a mais
            for x in range(76, 200, 4): rect(img, x, h1, 2, 1, K['white'])
            rect(img, 210, h2, 2, h1 - h2, acc); rect(img, 206, h2, 10, 2, acc); rect(img, 206, h1 - 1, 10, 2, acc)
            occ.append(panel(img, '+1 M', 186, h2 - 16 if False else (h1 + h2) // 2 - 9, acc) if False else (204, h2 - 1, 218, h1 + 1))
        if u > tM: wmood = 'squint'
    elif cena == 'colunas':
        tm = w('mas'); tE = w('Em'); tc = w('com'); tP = w('Pra')
        if u < tE:   # a baleia nada; a água empurra pra cima
            occ.append(whale(img, 140 + 6 * math.sin(t * 0.5), 214, t))
            if u > tm:
                for k in range(6):
                    ph = ((u - tm) * 1.2 + k / 6) % 1
                    x = 70 + k * 26; y = 262 - ph * 20
                    arrow(img, x, y + 14, x, y, K['b4'])
            wmood = 'wow' if u < tm else 'ok'
        elif u < tP:   # o dinossauro anda: pernas-coluna
            img[:] = BG['plain']; ambient(img, 'plain', t)
            dx = 176 - 6 * (u - tE)
            occ.append(dino(img, dx, t, 1.0, cols=(u > tc + 0.4) and int(t * 3) % 2 == 0))
            if (u - tE) % (math.pi / 2.2) < 0.1: shake = 1
            if u > tc:   # canela fina do Remo gigante ao lado da perna-coluna
                rect(img, 44, GROUND - 40, 4, 40, K['ink']); rect(img, 45, GROUND - 40, 2, 40, K['sk1'])
                occ.append(panel(img, 'X', 52, GROUND - 30, acc) if False else (42, GROUND - 42, 50, GROUND))
        else:   # outro esqueleto: comparação com varredura
            img[:] = BG['xray'][:]
            sk = ease(cl((u - tP) / 0.6))
            skeleton_h(img, 80, GROUND, 96 * sk + 4, K['white'])
            skeleton_d(img, 168, GROUND, 0.95, acc if sk > 0.5 else K['b3'])
            scy = 156 + ((u - tP) * 60) % 106
            rect(img, 40, scy, 200, 1, K['b4'])
            occ.append((66, 156, 92, GROUND)); occ.append((110, 150, 250, GROUND))
    elif cena == 'placar':
        ts = [W('quarenta', 'placar'), W('Andar', 'placar')]
        tv = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tv else 'look', u, t), 46, scale=0.6); occ.append(bb)
        items = [('44 T EM TERRA', 'meio'), ('OSSO HUMANO', 'x')]
        rect(img, 70, 166, 168, 52, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 172 + i * 22; ep.text(img, nm, 76, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'meio': icon_meio(img, 228, y + 7, K['f2'])
                    else: icon_x(img, 228, y + 7, K['f0'])
        occ.append((68, 164, 240, 220))
        if t > tv:
            k = ease(cl((t - tv) / 0.3)); occ.append(panel(img, 'IMPOSSÍVEL', 98 + int(6 * (1 - k)), 228, K['f0']))
        wmood = 'squint' if t > tv else 'ok'
    elif cena == 'loop':
        tCa = w('canela'); tCr = w('crec'); tAg = w('Agora'); tA = w('A')
        if u < tCa:   # o gigante dá o primeiro passo
            k = u
            pose = pose_for('walk', u * 0.8, t) if u > 1.2 else breathe(IDLE, t)
            inf, bb = put(img, gigante, pose, 96 + 6 * max(0, u - 1.2), scale=1.0); occ.append(bb)
            if u > 1.2 and (u - 1.2) % 0.5 < 0.12: shake = 2
        elif u < tAg:   # close na canela: rachadura piscando
            k = u - tCa
            img[:] = K['b2']; img[150:] = K['sky']; rect(img, 0, 240, AW, 60, K['st0'])
            sw = int(2 * math.sin(t * 3))
            rect(img, 103 + sw, 150, 66, 48, K['ink']); rect(img, 105 + sw, 150, 62, 46, K['deep']); rect(img, 110 + sw, 150, 8, 46, K['purp'])   # calça
            rect(img, 109 + sw, 196, 54, 34, K['ink']); rect(img, 111 + sw, 196, 50, 32, K['sk1']); rect(img, 114 + sw, 196, 8, 32, K['sk2'])  # canela
            rect(img, 107 + sw, 226, 58, 8, K['white'])   # meia
            rect(img, 95 + sw, 232, 92, 24, K['ink']); rect(img, 97 + sw, 234, 88, 20, K['st2']); rect(img, 97 + sw, 248, 88, 6, K['st1'])   # tênis
            disc(img, 186 + sw, 244, 7, K['sk2'], K['ink'])   # dedão furando o tênis
            if u > tCr - 0.1:
                cr = cl((u - tCr + 0.1) / 0.2)
                crack(img, 136 + sw, 212, cr, K['white'] if int(t * 10) % 2 else acc)
                if u - tCr < 0.25: shake = 2
                if u - tCr < 0.07: flash = 1
            occ.append((94, 150, 196, 258)); wmood = 'wow'
        else:   # deitado no estacionamento do hospital, gesso do tamanho de um ônibus
            pose = pose_for('look', u, t) if u > tA else breathe(LIE, t)
            if u > tA: pose = dict(LIE, head=(0.05, 0.4 + 0.3 * math.sin(t * 1.5), 0.0))
            inf, bb = put(img, gigante, pose, 116, scale=1.04, rot=1, shadow=False); occ.append(bb)
            x0, y0, x1, y1 = bb; wd = x1 - x0; ht = y1 - y0
            gx0 = int(x0 + wd * 0.6)
            rect(img, gx0 - 1, y0 + ht * 0.3 - 1, x1 - gx0 + 5, y1 - y0 - ht * 0.3 + 1, K['ink']); rect(img, gx0, y0 + ht * 0.3, x1 - gx0 + 3, y1 - y0 - ht * 0.3 - 1, K['white'])
            for k in range(5): rect(img, gx0 + 4 + k * 8, y0 + ht * 0.3 + 2, 1, ht * 0.6, K['st2'])
            ladder(img, gx0 + 14, y0 - 4, GROUND)
            nurse(img, gx0 + 20, y0 + 2 - 6 * abs(math.sin(t * 2)), t, 0)
            nurse(img, x1 + 10, GROUND, t, 1); nurse(img, x0 - 10, GROUND, t, 2)
            occ.append((x0 - 16, y0 - 22, x1 + 16, GROUND))
            if u > tA:   # dinossauro de brinquedo
                occ.append(dino(img, 226, t * 0.3, 0.28, walk=False))
                if int(t * 3) % 2: E.qmark(img, (x0 + x1) // 2 + 30, y0 - 20, acc)
                wmood = 'squint'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
