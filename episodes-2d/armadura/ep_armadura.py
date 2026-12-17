"""Armadura voadora — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: verde-petróleo e grafite fosco com cobre, ombreiras de capacete de mergulho, visor horizontal único,
placa rebitada no peito (sem disco brilhando), jatos curtos nos antebraços e mochila com bocal.
python3 ep_armadura.py --frames 1,9.5   |   python3 ep_armadura.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens, rig
from rig import V, sd_box, sd_ell, sd_capsule
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('petrol', '#2ec4b6'), ('flame', '#ffb703'), ('lake', '#3a86ff'), ('alert', '#fb5607'), ('steel', '#8d99ae'),
                  ('grass', '#5a8f3a'), ('dusk', '#6a3d5a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('petroleo', ['#10142e', '#1f5f5a', '#2a8f86', '#2ec4b6'])
aliens._m('grafite', ['#160c1c', '#2e1e36', '#525a6a', '#6e5a7e'])
aliens._m('cobre', ['#46282e', '#6a4232', '#b8733a', '#e8a066'])
aliens._m('visor', ['#10142e', '#10142e', '#1e2e5e', '#6e98d8'])
aliens._m('branco', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('turbina', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])

def _jets(J_, mat):
    ex = []
    for s in 'LR':
        e, w = J_['el' + s], J_['wr' + s]
        ex.append((mat, lambda p, a=e * 0.35 + w * 0.65, b=e * 0.95 + w * 0.05: sd_capsule(p, a, b, 2.3, 2.3)))
    return ex

def armadura(P, inside=True):
    """o Remo de armadura (inside=False: a armadura vazia, sem o Remo dentro)"""
    out, J_ = remo(P)
    hc, Rh, Rch, ch = J_['head'], J_['Rhd'], J_['Rch'], J_['chest']
    m = {'preto2': 'petroleo', 'preto': 'grafite', 'pele': 'grafite', 'barba': 'grafite', 'cabelo': 'grafite', 'eyeD': 'grafite'}
    out = [(m.get(a, a), f) for a, f in out]
    ex = [('petroleo', lambda p, c=hc + Rh @ V(0, 1.2, 0): sd_ell(p, c, V(8.4, 9.0, 8.6), Rh)),                    # capacete
          ('visor', lambda p, c=hc + Rh @ V(0, 1.6, 6.6): sd_box(p, c, (5.6, 1.3, 2.4), 1.2, Rh)),                 # visor horizontal único
          ('grafite', lambda p, c=ch + Rch @ V(0, -1.0, 4.6): sd_box(p, c, (5.0, 5.0, 1.2), 0.8, Rch))]           # placa do peito
    for x, y in ((-3.5, 2.0), (3.5, 2.0), (-3.5, -4.0), (3.5, -4.0)):
        ex.append(('cobre', lambda p, c=ch + Rch @ V(x, y - 1.0, 5.9): sd_ell(p, c, V(0.7, 0.7, 0.6), Rch)))     # rebites
    for s in 'LR':
        ex.append(('petroleo', lambda p, c=J_['sh' + s] + Rch @ V(0, 1.2, 0): sd_ell(p, c, V(4.8, 4.4, 4.8), Rch)))   # ombreiras redondas
    ex.append(('grafite', lambda p, c=ch + Rch @ V(0, 0.0, -5.6): sd_box(p, c, (4.6, 6.4, 2.2), 1.0, Rch)))       # mochila
    ex.append(('cobre', lambda p, a=ch + Rch @ V(0, -6.0, -6.0), b=ch + Rch @ V(0, -9.5, -6.4): sd_capsule(p, a, b, 1.6, 2.0)))   # bocal
    ex += _jets(J_, 'cobre')
    return out + ex, J_

def piloto(P):
    """piloto genérico do traje real: capacete branco, macacão preto, turbinas cinza nos braços e nas costas"""
    out, J_ = remo(P)
    hc, Rh, Rch, ch = J_['head'], J_['Rhd'], J_['Rch'], J_['chest']
    out = [({'preto2': 'preto'}.get(a, a), f) for a, f in out]
    ex = [('branco', lambda p, c=hc + Rh @ V(0, 1.2, -0.4): sd_ell(p, c, V(7.8, 8.4, 8.0), Rh)),
          ('visor', lambda p, c=hc + Rh @ V(0, 0.4, 6.0): sd_box(p, c, (4.6, 2.4, 2.0), 1.4, Rh)),
          ('turbina', lambda p, c=ch + Rch @ V(0, 0.0, -6.0): sd_box(p, c, (3.6, 6.0, 2.6), 1.4, Rch))]
    for s in 'LR':
        e, w = J_['el' + s], J_['wr' + s]
        for off in (-1.8, 1.8):
            ex.append(('turbina', lambda p, a=e * 0.3 + w * 0.7 + V(0, 0, off), b=e * 0.9 + w * 0.1 + V(0, 0, off): sd_capsule(p, a, b, 1.7, 1.7)))
    return out + ex, J_

def armadura_vazia(P): return armadura(P, False)

ACCS = dict(hook='#2ec4b6', ch1='#ffb703', ch2='#3a86ff', ch3='#fb5607', ch4='#8d99ae', score='#2ec4b6', joke='#2ec4b6')
CH = dict(gancho='hook', existe='ch1', recorde='ch2', tanque='ch3', blindagem='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['existe']: '1 EXISTE', S['recorde']: '2 RECORDE', S['tanque']: '3 TANQUE', S['blindagem']: '4 CASCA', S['placar']: 'PLACAR'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'ARMADURA', 'QUE VOA?', 'white'),
       (W('O', 'gancho') - 0.1, S['existe'], 'COBAIA: REMO', None, 'acc'),
       (S['existe'] + 1.2, W('Um', 'existe'), 'ISSO EXISTE', None, 'acc'),
       (W('Um', 'existe'), W('Juntas', 'existe'), '5 TURBINAS', None, 'acc'),
       (W('Juntas', 'existe'), W('mais', 'existe'), '1.050 CAVALOS', None, 'acc'),
       (W('mais', 'existe'), W('E', 'existe'), '= 10 CARROS', 'DE 100 CAVALOS', 'white'),
       (W('E', 'existe'), S['recorde'], 'ASA? NENHUMA', 'SÓ EMPURRÃO', 'acc'),
       (S['recorde'] + 1.2, W('Em', 'recorde', 1), '2017: 51 KM/H', None, 'acc'),
       (W('Em', 'recorde', 1), W('Mais', 'recorde'), '2019: 136 KM/H', None, 'acc'),
       (W('Mais', 'recorde'), S['tanque'], 'MAIS QUE DOBROU', 'EM 2 ANOS', 'white'),
       (S['tanque'] + 1.2, W('mais', 'tanque'), 'VOO: CERCA DE', '4 MINUTOS', 'acc'),
       (W('mais', 'tanque'), W('Pra', 'tanque'), '= 1 MÚSICA', None, 'white'),
       (W('Pra', 'tanque'), W('Só', 'tanque'), 'MAIS COMBUSTÍVEL', None, 'acc'),
       (W('Só', 'tanque'), S['blindagem'], 'MAIS TANQUE =', 'MAIS PESO', 'acc'),
       (S['blindagem'] + 1.2, W('Uma', 'blindagem'), 'EMPURRÃO:', '144 KG', 'acc'),
       (W('Uma', 'blindagem'), W('A', 'blindagem'), '1 CM DE AÇO', 'NO CORPO: 133 KG', 'acc'),
       (W('A', 'blindagem'), W('Pra', 'blindagem'), 'SOBRA:', 'QUASE NADA', 'white'),
       (W('Pra', 'blindagem'), S['placar'], 'CASCA LEVE', 'COMO ROUPA', 'acc'),
       (S['placar'] + 1.2, W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'VEREDITO', 'SÓ SE FOR LEVE', 'acc'),
       (S['loop'] + 0.3, W('e', 'loop', 0) if False else W('armadura', 'loop'), 'COM TUDO', None, 'white'),
       (W('armadura', 'loop'), W('A', 'loop'), 'VOOU SEM ELE', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('existe', 'existe'), 0.75), (W('jatos', 'existe'), 0.8), (W('estrada', 'recorde'), 0.85),
                        (W('minutos', 'tanque'), 0.5), (W('carregar', 'tanque'), 0.35), (W('piloto', 'blindagem'), 0.2),
                        (W('roupa', 'blindagem'), 0.4), (W('Veredito', 'placar'), 0.55)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
CROUCH = P(legL=(0.6, 0.12, 1.2), legR=(0.45, 0.14, 1.2), chest=(0.3, 0, 0), armL=(0.1, 0.4, 0.2), armR=(0.1, 0.4, 0.2), head=(-0.2, 0, 0))
FLY = P(armL=(0.15, 0.32, 0.15), armR=(0.15, 0.32, 0.15), legL=(0.05, 0.06, 0.15), legR=(-0.1, 0.06, 0.25), chest=(0.05, 0, 0), head=(-0.15, 0, 0), footL=0.4, footR=0.4)
KNOCK = P(armL=(1.0, 0.0, 2.2), armR=(0.15, 0.32, 0.15), legL=(0.05, 0.06, 0.15), legR=(-0.1, 0.06, 0.25), chest=(-0.05, 0, 0), head=(0.1, 0, 0))
HOLD = P(armL=(0.9, 0.2, 1.3), armR=(0.2, 0.3, 0.4), head=(-0.45, 0.1, 0), chest=(-0.1, 0, 0))

# ---------------- cenários ----------------
bands = E.bands
def build_roofs():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'dusk'), (160, 'f0'), (190, 'f1')])
    rng = np.random.default_rng(2)
    for k in range(10):   # prédios lá longe
        x = int(rng.uniform(-10, AW)); w = int(rng.uniform(18, 34)); h = int(rng.uniform(20, 60))
        rect(img, x, 236 - h, w, h, K['deep'])
        for j in range(h // 8):
            for i in range(w // 7):
                if rng.uniform() < 0.3: rect(img, x + 3 + i * 7, 236 - h + 4 + j * 8, 3, 3, K['f2'])
    rect(img, 150, 196, 10, 12, K['br0']); rect(img, 152, 208, 2, 28, K['br0']); rect(img, 156, 208, 2, 28, K['br0'])   # caixa d'água
    rect(img, 210, 186, 1, 50, K['ink']); rect(img, 204, 190, 13, 1, K['ink'])   # antena
    img[yy >= 236] = K['st0']; img[(yy >= 236) & ((xx // 10 + yy // 6) % 2 == 0)] = K['grafite' if False else 'deep']   # telhado
    img[yy >= GROUND + 14] = K['ink']
    return img
def build_field():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (110, 'b3'), (180, 'b4')])
    for k, (x, h) in enumerate(((50, 26), (150, 20), (230, 30))):
        d = np.hypot((xx - x) / 2.5, yy - 240); img[(d < h) & (yy < 240)] = K['b3' if k % 2 else 'st1']
    img[yy >= 240] = K['grass']; img[(yy >= 240) & ((xx * 5 + yy * 3) % 11 == 0)] = K['b0']
    img[yy >= GROUND + 20] = K['br1']
    return img
def build_lake():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (110, 'b2'), (170, 'b3')])
    img[yy >= 214] = K['lake']; img[(yy >= 214) & ((xx + yy * 3) % 17 == 0)] = K['b4']
    img[yy >= GROUND] = K['grass']; img[yy >= GROUND + 20] = K['br1']
    return img
def build_hangar():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'deep'), (150, 'st0')])
    for x in range(0, AW, 40): rect(img, x, 150, 3, GROUND - 150, K['deep'])
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 4] = K['st0']; img[(yy >= GROUND + 4) & ((xx + yy) % 14 == 0)] = K['f1']
    img[yy >= GROUND + 30] = K['deep']
    return img
def build_forge():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'br0'), (150, 'br1')])
    rect(img, 226, 158, 44, 30, K['ink']); rect(img, 230, 164, 40, 20, K['f0'])   # forja acesa
    img[yy >= GROUND - 2] = K['br0']; img[yy >= GROUND + 4] = K['ink']
    return img
def build_yard():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (160, 'b3')])
    for x in range(0, AW, 8): rect(img, x, 214, 5, 26, K['br2']); rect(img, x, 212, 5, 3, K['br1'])   # cerca
    rect(img, 0, 222, AW, 2, K['br1'])
    img[yy >= 240] = K['grass']; img[yy >= GROUND + 20] = K['br1']
    return img
BG = dict(roofs=build_roofs(), field=build_field(), lake=build_lake(), hangar=build_hangar(), forge=build_forge(), yard=build_yard())
LUGAR = dict(gancho='roofs', existe='field', recorde='lake', tanque='hangar', blindagem='forge', placar='hangar', loop='yard')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('field', 'lake', 'yard'):
        for k in range(3):
            x = (rng.uniform(0, AW) + t * (4 + 2 * k)) % (AW + 60) - 30; y = 158 + k * 10
            for dx, r in ((0, 6), (7, 7), (14, 5)): disc(img, x + dx, y, r, K['white'] if k % 2 else K['st2'])
    if place == 'lake':
        for k in range(14):
            x = (rng.uniform(0, AW) + t * 6) % AW; y = rng.uniform(218, GROUND - 2)
            if (t * 2 + k * 0.3) % 1 < 0.5: rect(img, x, y, 4, 1, K['b4'])
    if place == 'forge':
        for k in range(8):   # brasas subindo
            ph = (t * 0.6 + k * 0.13) % 1; rect(img, 234 + rng.uniform(0, 24) + 3 * math.sin(t * 3 + k), 164 - ph * 14, 1, 2, K['f1'])
    if place == 'roofs':
        for k in range(6):
            if (t * 0.4 + k * 0.29) % 1 < 0.5: rect(img, 10 + k * 44, 214 - (k % 3) * 12, 3, 3, K['f2'])

# ---------------- objetos ----------------
def flame(img, x, y, t, L=12, ang=math.pi / 2, col=None):
    col = K['flame'] if col is None else col
    L = L * (0.85 + 0.25 * ((int(t * 24) % 3) / 2))
    dx, dy = math.cos(ang), math.sin(ang)
    for i in range(int(L)):
        k = i / max(1, L); w = 2.6 * (1 - k)
        cx_, cy_ = x + dx * i, y + dy * i
        line(img, cx_ - dy * w, cy_ + dx * w, cx_ + dy * w, cy_ - dx * w, col if k > 0.25 else K['white'], 1)

def jets(img, inf, t, L=12, back=True):
    for s in 'LR':
        x, y = J(inf, 'wr' + s); flame(img, x, y + 1, t, L)
    if back:
        x, y = J(inf, 'chest'); flame(img, x - 6, y + 10, t, L + 2)

def car_icon(img, x, y, col, part=1.0):
    w = int(16 * part)
    if w < 2: return
    rect(img, x - 1, y + 2, w + 2, 7, K['ink']); rect(img, x, y + 3, w, 5, col)
    if part > 0.6: rect(img, x + 3, y, 8, 4, col)
    rect(img, x + 2, y + 8, 3, 2, K['ink'])
    if part > 0.8: rect(img, x + 11, y + 8, 3, 2, K['ink'])

def buoy(img, x, y, t):
    b = int(2 * math.sin(t * 2 + x))
    disc(img, x, y + b, 3, K['f0'], K['ink']); rect(img, x - 1, y - 6 + b, 2, 4, K['white'])

def stopwatch(img, cx, cy, secs, acc):
    disc(img, cx, cy, 30, K['ink']); disc(img, cx, cy, 28, K['white']); rect(img, cx - 4, cy - 36, 8, 6, K['ink'])
    a = -math.pi / 2 + math.tau * (secs % 60) / 60
    line(img, cx, cy, cx + math.cos(a) * 22, cy + math.sin(a) * 22, acc, 2); disc(img, cx, cy, 2, K['ink'])
    m, s = int(secs // 60), int(secs % 60); txt = f'{m}:{s:02d}'
    rect(img, cx - 22, cy + 8, 44, 16, K['ink']); draw_text(img, txt, cx - tw(txt, 2) // 2, cy + 10, K['white'], 2)
    return (cx - 31, cy - 37, cx + 31, cy + 31)

def headphones(img, x, y, t):
    line(img, x - 10, y, x - 10, y - 8, K['ink'], 3); line(img, x + 10, y, x + 10, y - 8, K['ink'], 3)
    for k in range(9): rect(img, x - 9 + k * 2, y - 12 - abs(4 - k) * -0 - int(5 * math.sin(k * 0.4)), 2, 2, K['ink'])
    rect(img, x - 14, y - 2, 7, 10, K['ink']); rect(img, x + 7, y - 2, 7, 10, K['ink'])
    rect(img, x - 13, y - 1, 5, 8, K['petrol']); rect(img, x + 8, y - 1, 5, 8, K['petrol'])
    for k in range(5):   # barrinhas da música
        h = 3 + int(6 * abs(math.sin(t * 5 + k)))
        rect(img, x + 22 + k * 5, y + 8 - h, 3, h, K['white'])
    return (x - 15, y - 18, x + 48, y + 9)

def jerrycan(img, x, y, col=None):
    col = K['f0'] if col is None else col
    rect(img, x - 1, y - 1, 12, 15, K['ink']); rect(img, x, y, 10, 13, col); rect(img, x + 2, y - 3, 6, 3, K['ink'])
    line(img, x + 2, y + 3, x + 7, y + 9, K['ink'], 1)

def balance(img, cx, tilt, left, right):
    """balança grande de dois pratos; tilt > 0 desce o da esquerda"""
    rect(img, cx - 3, 186, 6, GROUND - 186, K['st0']); rect(img, cx - 22, GROUND - 6, 44, 6, K['st1'])
    a = 0.3 * tilt; L = 66
    lx, ly = cx - L * math.cos(a), 186 + L * math.sin(a); rx, ry = cx + L * math.cos(a), 186 - L * math.sin(a)
    line(img, lx, ly, rx, ry, K['st2'], 3); disc(img, cx, 186, 4, K['st1'], K['ink'])
    for (px_, py_, fn) in ((lx, ly, left), (rx, ry, right)):
        line(img, px_, py_, px_ - 14, py_ + 24, K['st1'], 1); line(img, px_, py_, px_ + 14, py_ + 24, K['st1'], 1)
        rect(img, px_ - 20, py_ + 24, 40, 3, K['st2'])
        fn(px_, py_ + 24)
    return (int(cx - L - 22), 176, int(cx + L + 22), GROUND)

def shell(img, x, y, k_cloth=0.0, t=0):
    """a casca de aço do tamanho do Remo (vira tecido flutuando)"""
    if k_cloth <= 0:
        m = (((xx - x) / 9) ** 2 + ((yy - (y - 18)) / 16) ** 2 < 1) | (((xx - x) / 5) ** 2 + ((yy - (y - 38)) / 5) ** 2 < 1)
        img[m] = K['steel']; img[m & (xx > x + 3)] = K['st0']; img[m & (xx < x - 5)] = K['st2']
        e = m & ~np.roll(m, 1, 0); img[e] = K['ink']
        return (x - 10, y - 44, x + 10, y)
    off = 14 * k_cloth
    for i in range(14):
        yy_ = y - 30 - off + i * 2 + int(2 * math.sin(t * 3 + i * 0.5))
        rect(img, x - 9 + int(2 * math.sin(t * 2 + i)), yy_, 18, 2, K['petrol'] if i % 3 else K['b4'])
    return (x - 12, int(y - 34 - off), x + 12, int(y - 2 - off))

def arrows_up(img, x, y, t, n=3, col=None):
    col = K['flame'] if col is None else col
    for k in range(n):
        ph = (t * 1.5 + k / n) % 1; X = x - 12 + k * 12; Y = y - ph * 10
        line(img, X, Y + 10, X, Y, col, 2); line(img, X, Y, X - 3, Y + 3, col, 2); line(img, X, Y, X + 3, Y + 3, col, 2)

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
    w = lambda p, k=0: W(p, cena, k) - t0
    if cena == 'gancho':
        tJ = w('Jatos'); tC = w('casca'); tV = w('voo'); tO = w('O')
        if u < tO:
            roof = 240
            if u < tJ: pose = breathe(IDLE, t); gy = roof; x = 70
            elif u < tC: pose = E.keyp([(0, IDLE), (0.3, CROUCH), (0.6, FLY), (9, FLY)], u - tJ); gy = roof - 10 * ease(cl((u - tJ - 0.5) / 0.6)); x = 70
            elif u < tV: pose = E.keyp([(0, FLY), (0.15, KNOCK), (0.5, KNOCK), (0.7, FLY)], u - tC); gy = roof - 10; x = 70
            else:
                k = ease(cl((u - tV) / 2.0)); pose = FLY
                x = lerp(70, 190, k); gy = roof - 10 - 32 * math.sin(math.pi * k * 0.9)
            gy = gy + (2 * math.sin(t * 6) if u > tJ + 0.6 else 0)
            inf, bb = put(img, armadura, pose, x, ground=int(gy), scale=0.48, shadow=u < tJ + 0.5); occ.append(bb)
            if u > tJ + 0.3: jets(img, inf, t, 10 if u < tV else 14)
            if tC < u < tC + 0.3:
                cx, cy = J(inf, 'chest'); disc(img, cx + 8, cy, 5, K['white'])
            if tC < u < tC + 0.15: shake = 2
            occ.append((bb[0], bb[1], bb[2], bb[3] + 16))
            wmood = 'wow'
        else:
            if u - tO < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t), 110, ground=240); occ.append(bb)
            if u > w('testar'):
                E.qmark(img, bb[2] + 2, bb[1] - 4, acc); occ.append(panel(img, 'ARMADURA', 140, 190, acc))
    elif cena == 'existe':
        tU = w('Um'); td = w('duas'); tc = w('cada'); tcs = w('costas'); tv = w('voa'); tm = w('mil'); tE = w('E')
        lit = [td, td + 0.25, tc, tc + 0.25, tcs]
        n = sum(1 for a in lit if u > a)
        flying = u > tv
        gy = GROUND - (24 * ease(cl((u - tv) / 1.0)) if flying else 0) + (2 * math.sin(t * 5) if flying else 0)
        inf, bb = put(img, piloto, breathe(FLY if n else IDLE, t), 76, ground=int(gy), scale=0.7, shadow=not flying); occ.append(bb)
        if n:   # turbinas acesas, uma por vez
            pts = [J(inf, 'wrL'), J(inf, 'wrL'), J(inf, 'wrR'), J(inf, 'wrR'), J(inf, 'chest')]
            for i in range(n):
                x, y = pts[i]; x += (-2 if i % 2 == 0 else 2) if i < 4 else -6; y += 1 if i < 4 else 12
                flame(img, x, y, t + i * 0.1, 10 if flying else 6)
            occ.append(panel(img, f'{n}/5', 46, 236 - 60 if False else 150 + 8, acc) if False else panel(img, f'{n} DE 5', 126, 160, acc))
        if u > tm - 0.1:
            k = cl((u - tm + 0.1) / 1.6) * 10.5
            for i in range(11):
                part = cl(k - i)
                if part > 0: car_icon(img, 124 + (i % 4) * 26, 192 + (i // 4) * 16, [K['f0'], K['b3'], K['f1'], K['st2']][i % 4], part if i < 10 else min(part, 0.5))
            occ.append((122, 190, 228, 244))
        if u > tE:
            for s in 'LR':
                x, y = J(inf, 'wr' + s)
                for k in range(2):
                    ph = (t * 2 + k / 2) % 1; Y = y + 16 + ph * 12
                    line(img, x, Y - 6, x, Y, K['white'], 1); line(img, x, Y, x - 2, Y - 2, K['white'], 1); line(img, x, Y, x + 2, Y - 2, K['white'], 1)
        occ.append((bb[0], bb[1], bb[2], min(GROUND, bb[3] + 26)))
        wmood = 'wow' if flying else 'ok'
    elif cena == 'recorde':
        tE1 = w('Em', 1); tc = w('cento'); tM = w('Mais'); tca = w('carro')
        k1 = ease(cl((u - 1.6) / 1.6)); k2 = ease(cl((u - tE1 - 0.3) / 1.8))
        for i, (bx_, yy_) in enumerate(((60, 222), (110, 230), (200, 226), (240, 232))): buoy(img, bx_, yy_, t)
        base = 254
        for i, (yr, v, k) in enumerate((('2017', 51, k1), ('2019', 136, k2))):
            x = 128 + i * 52; h = int(84 * v / 136 * k)
            rect(img, x - 1, base - h - 1, 32, h + 1, K['ink']); rect(img, x, base - h, 30, h, acc if i else K['b4'])
            if k > 0: draw_text(img, yr, x + 15 - tw(yr, 2) // 2, base + 2 - 18 if False else base - h - 16, K['white'], 2)
            occ.append((x - 2, base - h - 18, x + 32, base))
        if u > tca - 0.5:   # carro de estrada passando
            cx = lerp(-40, 300, cl((u - tca + 0.5) / 1.6))
            rect(img, cx, 246, 34, 8, K['f0']); rect(img, cx + 6, 240, 18, 7, K['f0']); rect(img, cx + 8, 241, 6, 4, K['b4'])
            disc(img, cx + 7, 254, 3, K['ink']); disc(img, cx + 27, 254, 3, K['ink'])
        if u > tM and int(t * 4) % 2: occ.append(panel(img, 'X2', 190, 156, acc))
        # o piloto voando ao fundo
        px_ = 40 + ((u * 30) % 60)
        inf, bb = put(img, piloto, FLY, px_ + 20, ground=200 + int(2 * math.sin(t * 5)), scale=0.32, shadow=False); occ.append(bb)
        jets(img, inf, t, 6)
    elif cena == 'tanque':
        tm = w('mais'); tP = w('Pra'); tS = w('Só'); tpe = w('pesa')
        if u < tP:   # o cronômetro corre: 4 minutos = 1 música
            secs = max(0, 240 - (u - 1.2) * 40) if u > 1.2 else 240
            occ.append(stopwatch(img, 170, 204, secs, acc))
            if u > tm - 0.2: occ.append(headphones(img, 116, 170, t))
            inf, bb = put(img, armadura, breathe(FLY, t), 70, ground=GROUND - 14 + int(2 * math.sin(t * 5)), scale=0.6, shadow=False); occ.append(bb)
            jets(img, inf, t, 8); occ.append((bb[0], bb[1], bb[2], GROUND))
        else:   # mais combustível pesa: o voo afunda; turbina, galão... ciclo
            k = u - tP
            ncan = min(4, int(k / 1.3) + 1)
            step = int(max(0, u - tS) / 0.9)   # depois do "Só que": ciclo galão, turbina, galão
            sink = 0
            if u > tpe - 0.2: sink = ease(cl((u - tpe + 0.2) / 0.5))
            if u > tS + 2.2: sink = 0.5 + 0.5 * math.sin((u - tS) * 3) ** 2
            gy = GROUND - 30 + 26 * sink + 2 * math.sin(t * 5)
            inf, bb = put(img, armadura, breathe(FLY, t), 120, ground=int(gy), scale=0.6, shadow=False); occ.append(bb)
            jets(img, inf, t, 10)
            cx, cy = J(inf, 'chest')
            for i in range(ncan + (1 if u > tS + 1.0 else 0)):
                jerrycan(img, cx - 26 - (i % 2) * 12, cy - 8 + (i // 2) * 16)
            if u > tS + 1.6:   # mais turbina
                for s in (-1, 1): rect(img, cx + s * 18 - 3, cy + 4, 6, 10, K['steel']); flame(img, cx + s * 18, cy + 15, t, 8)
            occ.append((bb[0] - 30, bb[1], bb[2] + 12, GROUND))
            if u > tpe - 0.2 and u < tpe + 0.25: shake = 1
            occ.append(panel(img, 'PESO', 176, 236, acc) if u > tpe else (0, 0, 0, 0))
            wmood = 'squint' if u > tpe else 'ok'
    elif cena == 'blindagem':
        tU = w('Uma'); t133 = w('cento', 1); tA = w('A'); ts = w('sobra'); tP = w('Pra'); tl = w('leve')
        drop = ease(cl((u - t133 + 0.3) / 0.4)) if u > t133 - 0.3 else 0
        tilt = -0.9 * ease(cl((u - 1.0) / 0.6)) + 0.82 * drop
        remo_on = u > ts
        if remo_on: tilt = min(1.0, tilt + 1.2 * ease(cl((u - ts) / 0.5)))
        if u > tl: tilt = lerp(tilt, -0.9, ease(cl((u - tl) / 0.8)))
        def L_(x, y):
            arrows_up(img, x, y - 2, t, 3)
            draw_text(img, '144', x - tw('144', 2) // 2, y + 6, K['white'], 2)
        def R_(x, y):
            if drop > 0 or u > t133:
                sy = lerp(150, y, drop)
                shell(img, x, int(sy), ease(cl((u - tl) / 0.8)) if u > tl else 0, t)
                if drop >= 1 and u < tl: draw_text(img, '133', x - tw('133', 2) // 2, y + 6, K['white'], 2)
            if remo_on and u < tl:
                put(img, remo, pose_for('strain', u, t), x + 12, ground=int(y), scale=0.35, shadow=False)
        occ.append(balance(img, 128, tilt, L_, R_))
        if t133 < u < t133 + 0.4: shake = 2
        if ts < u < ts + 0.3: shake = 1
        wmood = 'squint' if ts < u < tl else 'ok'
    elif cena == 'placar':
        ts = [W('voar', 'placar'), W('Velocidade', 'placar'), W('Casca', 'placar')]
        tv = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tv + 2 else 'look', u, t), 46); occ.append(bb)
        items = [('JATOS 4 MIN', 'ok'), ('VELOCIDADE', 'ok'), ('CASCA DE AÇO', 'x')]
        rect(img, 76, 160, 162, 70, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 21; ep.text(img, nm, 82, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'x': icon_x(img, 228, y + 7, K['f0'])
                    else: icon_ok(img, 228, y + 7, K['petrol'])
        occ.append((74, 158, 240, 232))
        if t > tv + 0.6: occ.append(panel(img, 'EM PARTE', 108, 238, acc))
        wmood = 'ok' if t > tv else 'ok'
    elif cena == 'loop':
        tL = w('Ligou'); tt = w('tudo'); tv = w('armadura'); tA = w('A')
        if u < tv:
            pose = breathe(IDLE, t) if u < tL else E.keyp([(0, IDLE), (0.3, CROUCH), (0.6, FLY), (9, FLY)], u - tL)
            inf, bb = put(img, armadura, pose, 110, scale=0.7); occ.append(bb)
            if u > tL + 0.3: jets(img, inf, t, 8 if u < tt else 16)
            if u > tt: shake = 1
            occ.append((bb[0], bb[1], bb[2], GROUND))
        else:   # a armadura dispara vazia; o Remo fica com o capacete na mão
            k = u - tv
            inf, bb = put(img, remo, breathe(HOLD, t), 110, scale=0.7); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            disc(img, hx_ + 4, hy_ - 2, 7, K['ink']); disc(img, hx_ + 4, hy_ - 2, 6, K['petrol']); rect(img, hx_ + 1, hy_ - 3, 9, 2, K['b0'])
            occ.append((int(hx_ - 4), int(hy_ - 10), int(hx_ + 12), int(hy_ + 6)))
            if u < tA:   # sobe e vira pontinho
                sc = max(0.08, 0.7 * (1 - ease(cl(k / 1.4))))
                gy = lerp(GROUND - 4, 196, ease(cl(k / 1.4)))
                xa = lerp(110, 170, ease(cl(k / 1.4)))
            else:   # o pontinho começa a voltar
                kk = ease(cl((u - tA) / 2.0)); sc = 0.08 + 0.22 * kk; gy = lerp(196, 232, kk); xa = lerp(170, 150, kk)
            sc = round(sc * 30) / 30
            if sc > 0.12:
                infa, bba = put(img, armadura, FLY, xa, ground=int(gy), scale=sc, shadow=False); occ.append(bba); jets(img, infa, t, max(3, int(10 * sc / 0.7)))
            else:
                disc(img, xa, gy - 4, 2, K['petrol']); rect(img, xa - 1, gy - 2, 2, 3, K['flame']); occ.append((int(xa) - 3, int(gy) - 7, int(xa) + 3, int(gy)))
            wmood = 'wow' if u < tA else 'squint'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
