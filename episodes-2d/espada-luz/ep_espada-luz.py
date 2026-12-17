"""Espada de luz — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: cabo cor de cobre com faixa de couro verde e botão quadrado amarelo, lâmina laranja-âmbar serrilhada;
Remo com capa curta cinza-grafite e cinto de bolsinhos, postura de esgrima de ginásio (nada de manto com capuz).
python3 ep_espada-luz.py --frames 1,9.5   |   python3 ep_espada-luz.py A END tag"""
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
for nome, cor in (('amber', '#ff8a3d'), ('laser', '#ff4d6d'), ('plasma', '#7ae0ff'), ('magnet', '#9b7cff'), ('ice', '#b8f2e6'),
                  ('copper', '#b8733a'), ('leather', '#3f6b3a'), ('brick', '#7a3b2e')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('grafite', ['#160c1c', '#2e1e36', '#525a6a', '#6e5a7e'])
aliens._m('bolso', ['#46282e', '#6a4232', '#946244', '#bf8c5c'])
CAPA = [0.3]

def esgrimista(P):
    """o Remo da espada: capa curta cinza-grafite e cinto com bolsinhos"""
    P = dict(P); P['cape'] = CAPA[0]
    out, J_ = remo(P)
    L, _ = rig.parts(P)
    capa = [('grafite', f) for m, f in L if m == 'cape']
    Rch, ch = J_['Rch'], J_['chest']
    ex = [('bolso', lambda p, c=ch + Rch @ V(0, -10.4, 0): np.maximum(sd_ell(p, c, V(7.2, 1.6, 5.4), Rch), -sd_ell(p, c, V(6.3, 4.0, 4.5), Rch)))]
    for xo in (-4.5, 4.5):
        ex.append(('bolso', lambda p, c=ch + Rch @ V(xo, -11.5, 4.6): sd_box(p, c, (1.6, 1.8, 1.0), 0.4, Rch)))
    return capa + out + ex, J_

ACCS = dict(hook='#ff8a3d', ch1='#ff4d6d', ch2='#7ae0ff', ch3='#9b7cff', ch4='#b8f2e6', score='#ff8a3d', joke='#ff8a3d')
CH = dict(gancho='hook', laser='ch1', plasma='ch2', segurar='ch3', fotons='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['laser']: '1 LASER', S['plasma']: '2 PLASMA', S['segurar']: '3 SEGURAR', S['fotons']: '4 FÓTONS', S['placar']: 'PLACAR'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'ESPADA DE LUZ?', 'PARA EM 1 METRO', 'white'),
       (W('O', 'gancho') - 0.1, S['laser'], 'COBAIA: REMO', None, 'acc'),
       (S['laser'] + 1.2, W('Só', 'laser'), 'IDEIA 1: LASER', None, 'acc'),
       (W('Só', 'laser'), W('quase', 'laser'), 'LUZ NÃO PARA', 'SOZINHA', 'acc'),
       (W('quase', 'laser'), W('Ou', 'laser'), 'NO AR: QUASE', 'INVISÍVEL', 'white'),
       (W('Ou', 'laser'), S['plasma'], 'SEM PONTA:', 'CORTA A PAREDE', 'acc'),
       (S['plasma'] + 1.2, W('A', 'plasma'), 'PLASMA:', 'GÁS QUE BRILHA', 'acc'),
       (W('A', 'plasma'), W('três', 'plasma'), 'TOCHA: MAIS DE', '20 MIL GRAUS', 'acc'),
       (W('três', 'plasma'), W('E', 'plasma'), 'SOL: 5.500', 'GRAUS', 'white'),
       (W('E', 'plasma'), S['segurar'], 'CORTA ATÉ', '5 CM DE AÇO', 'acc'),
       (S['segurar'] + 1.2, W('Pra', 'segurar'), 'NO AR LIVRE:', 'ESFRIA E SOME', 'acc'),
       (W('Pra', 'segurar'), W('E', 'segurar'), 'PRECISA DE', 'CAMPO MAGNÉTICO', 'acc'),
       (W('E', 'segurar'), W('E', 'segurar', 1), 'SÓ EM CÂMARA', 'DE VÁCUO', 'white'),
       (W('E', 'segurar', 1), W('oitocentos', 'segurar'), '63 MEGAWATTS', None, 'acc'),
       (W('oitocentos', 'segurar'), S['fotons'], '= 800 CARROS', None, 'acc'),
       (S['fotons'] + 1.2, W('Eles', 'fotons'), '2013: LUZ', 'QUE GRUDA', 'acc'),
       (W('Eles', 'fotons'), W('Só', 'fotons'), 'LEMBRA ESPADA', 'DISSERAM ELES', 'white'),
       (W('Só', 'fotons'), W('dentro', 'fotons'), 'ÁTOMOS QUASE', 'NO ZERO ABSOLUTO', 'acc'),
       (W('dentro', 'fotons'), S['placar'], 'SÓ EM', 'LABORATÓRIO', 'white'),
       (S['placar'] + 1.2, W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'VEREDITO', 'POR ENQUANTO', 'acc'),
       (S['loop'] + 0.3, W('E', 'loop', 1), 'ERA UMA', 'LANTERNA', 'acc'),
       (W('E', 'loop', 1), W('A', 'loop'), 'PAROU NA', 'PAREDE', 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('sozinha', 'laser'), 0.3), (W('sala', 'laser'), 0.15), (W('existe', 'plasma'), 0.5),
                        (W('espessura', 'plasma'), 0.6), (W('some', 'segurar'), 0.3), (W('carros', 'segurar'), 0.1),
                        (W('molécula', 'fotons'), 0.3), (W('laboratório', 'fotons'), 0.15), (W('Veredito', 'placar'), 0.05)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
GUARD = P(armL=(1.0, 0.15, 0.5), armR=(0.4, 0.5, 1.2), chest=(0.05, 0.25, 0), head=(0.0, -0.1, 0),
          legL=(0.45, 0.1, 0.35), legR=(-0.4, 0.12, 0.35), footR=0.3)
RAISE = P(armL=(2.2, 0.15, 0.3), armR=(0.4, 0.5, 1.2), chest=(-0.1, 0.25, 0), head=(-0.2, -0.1, 0), legL=(0.45, 0.1, 0.35), legR=(-0.4, 0.12, 0.35))
SLASH = P(armL=(0.4, 0.1, 0.2), armR=(0.2, 0.5, 1.0), chest=(0.35, -0.2, 0), head=(0.2, -0.1, 0), legL=(0.7, 0.1, 0.7), legR=(-0.5, 0.12, 0.3), footR=0.3)
AIM = P(armL=(1.5, 0.1, 0.15), armR=(0.3, 0.4, 0.8), chest=(0.02, 0.15, 0), head=(0.05, 0.05, 0), legL=(0.3, 0.1, 0.25), legR=(-0.25, 0.12, 0.3))
TORCH = P(armL=(1.1, 0.1, 0.6), armR=(1.0, 0.2, 0.9), chest=(0.3, 0.1, 0), head=(0.35, 0, 0), legL=(0.3, 0.1, 0.4), legR=(-0.2, 0.1, 0.4))

# ---------------- cenários ----------------
bands = E.bands
def build_hangar():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'deep'), (150, 'deep')])
    for x in range(0, AW, 54): rect(img, x, 150, 4, GROUND - 150, K['st0'])   # colunas
    for x in range(20, AW, 54): rect(img, x, 156, 14, 3, K['f2'])             # luzes de serviço
    img[yy >= GROUND - 2] = K['st0']; img[yy >= GROUND] = K['st1']; img[yy >= GROUND + 6] = K['st0']; img[yy >= GROUND + 30] = K['deep']
    img[(yy >= GROUND + 6) & (xx % 20 == 0)] = K['st1']
    return img
def build_lablaser():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'deep'), (150, 'st0')])
    x0 = 222
    img[(yy >= 150) & (yy < GROUND) & (xx >= x0)] = K['brick']
    img[(yy >= 150) & (yy < GROUND) & (xx >= x0) & (((yy - 150) % 8 == 0) | (((xx + ((yy - 150) // 8 % 2) * 6) % 12) == 0))] = K['br0']
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 4] = K['st0']; img[yy >= GROUND + 30] = K['deep']
    return img
def build_shop():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'br0'), (150, 'br1')])
    for x in range(10, AW, 40):   # ferramentas na parede
        rect(img, x, 164, 2, 20, K['st1']); rect(img, x - 3, 162, 8, 3, K['st2'])
    img[yy >= GROUND - 2] = K['st0']; img[yy >= GROUND + 4] = K['deep']
    return img
def build_reactor():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (150, 'deep')])
    img[(yy > 150) & (yy < GROUND) & (yy % 12 == 0)] = K['b0']
    img[yy >= GROUND - 2] = K['st0']; img[yy >= GROUND + 4] = K['b0']
    return img
def build_cold():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (150, 'b1')])
    for y in (164, 176): rect(img, 0, y, AW, 4, K['st1']); rect(img, 0, y, AW, 1, K['ice'])   # canos com geada
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 4] = K['b0']
    return img
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (150, 'deep')])
    rect(img, 100, 160, 40, 36, K['b1']); rect(img, 119, 160, 2, 36, K['ink']); rect(img, 100, 177, 40, 2, K['ink'])   # janela
    rect(img, 104, 164, 2, 2, K['white']); rect(img, 130, 168, 1, 1, K['white'])
    rect(img, 170, 226, 70, 26, K['purp']); rect(img, 170, 222, 70, 6, K['haze'])   # cama
    img[yy >= GROUND - 2] = K['br0']; img[yy >= GROUND + 4] = K['ink']
    return img
BG = dict(hangar=build_hangar(), lablaser=build_lablaser(), shop=build_shop(), reactor=build_reactor(), cold=build_cold(), room=build_room())
LUGAR = dict(gancho='hangar', laser='lablaser', plasma='shop', segurar='reactor', fotons='cold', placar='hangar', loop='room')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('hangar', 'shop', 'reactor'):
        for k in range(12):
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(150, GROUND) + t * 3) % (GROUND - 150) + 150
            img[int(y), int(x)] = K['st2']
        if place == 'hangar':
            for k in range(5):
                if (t * 0.7 + k * 0.37) % 1 < 0.1: rect(img, 20 + k * 54, 156, 14, 3, K['white'])
    elif place == 'cold':
        for k in range(20):   # cristais de gelo flutuando
            x = (rng.uniform(0, AW) + t * 4) % AW; y = rng.uniform(150, GROUND) + 3 * math.sin(t + k)
            if (t + k * 0.2) % 2 < 1.4: img[int(y), int(x)] = K['ice']

# ---------------- objetos ----------------
def hilt(img, hx_, hy_, ang, btn_on=False):
    """cabo cor de cobre com faixa de couro verde e botão quadrado amarelo; ang = direção da lâmina"""
    dx, dy = math.cos(ang), math.sin(ang)
    a = (hx_ - dx * 7, hy_ - dy * 7); b = (hx_ + dx * 6, hy_ + dy * 6)
    line(img, a[0], a[1], b[0], b[1], K['ink'], 6); line(img, a[0], a[1], b[0], b[1], K['copper'], 4)
    line(img, hx_ - dx * 2, hy_ - dy * 2, hx_ + dx * 1, hy_ + dy * 1, K['leather'], 4)
    rect(img, hx_ + dx * 3 - dy * 3 - 1, hy_ + dy * 3 + dx * 3 - 1, 3, 3, K['f2'] if not btn_on else K['white'])
    return b

def blade(img, base, ang, L, t, col, core=None, flick=True):
    """lâmina serrilhada que tremula a cada 2 quadros, afinando na ponta"""
    core = K['white'] if core is None else core
    dx, dy = math.cos(ang), math.sin(ang); nx_, ny_ = -dy, dx
    n = max(2, int(L))
    fr = int(t * 15)
    for i in range(n):
        k = i / max(1, n - 1)
        wd = 3.2 * (1 - 0.5 * k ** 3) + (0.8 * ((i * 7 + fr) % 3 == 0) if flick else 0)
        x = base[0] + dx * i; y = base[1] + dy * i
        line(img, x - nx_ * wd, y - ny_ * wd, x + nx_ * wd, y + ny_ * wd, col, 1)
    line(img, base[0], base[1], base[0] + dx * (L - 2), base[1] + dy * (L - 2), core, 2)
    xs = (base[0], base[0] + dx * L); ys = (base[1], base[1] + dy * L)
    return (int(min(xs)) - 5, int(min(ys)) - 5, int(max(xs)) + 5, int(max(ys)) + 5)

def glow(img, x, y, r, col):
    m = (np.hypot(xx - x, yy - y) < r) & ((xx + yy) % 2 == 0)
    img[m] = (img[m].astype(np.uint16) + col.astype(np.uint16)) // 2

def sparks(img, x, y, t, n=14, col=None, spread=1.0):
    rng = np.random.default_rng(int(t * 15))
    for i in range(n):
        a = rng.uniform(-math.pi, 0) * spread + (-math.pi / 2) * (1 - spread); v = rng.uniform(4, 22)
        rect(img, x + math.cos(a) * v, y + math.sin(a) * v + rng.uniform(0, 6), 2, 1, col if col is not None else K['f1'])

def beam_ibeam(img, x0, x1, y, col=None):
    col = K['st1'] if col is None else col
    rect(img, x0 - 1, y - 1, x1 - x0 + 2, 12, K['ink']); rect(img, x0, y, x1 - x0, 10, col)
    rect(img, x0, y, x1 - x0, 2, K['st2']); rect(img, x0, y + 4, x1 - x0, 2, K['st0'])

def torch_tool(img, hx_, hy_, tx, ty, t, on=True):
    """tocha de plasma: corpo cinza e bico; jato ciano"""
    line(img, hx_, hy_, tx, ty, K['ink'], 6); line(img, hx_, hy_, tx, ty, K['st1'], 4)
    disc(img, tx, ty, 3, K['st2'], K['ink'])
    if on:
        L = 14 + 2 * math.sin(t * 40)
        line(img, tx, ty + 2, tx + 1, ty + L, K['plasma'], 3); line(img, tx, ty + 2, tx, ty + L - 3, K['white'], 1)

def thermo(img, x, y0, y1, v, col, lbl):
    """termômetro vertical: v de 0 a 1"""
    rect(img, x - 4, y0 - 1, 9, y1 - y0 + 2, K['ink']); rect(img, x - 3, y0, 7, y1 - y0, K['white'])
    h = int((y1 - y0 - 2) * cl(v)); rect(img, x - 2, y1 - 1 - h, 5, h, col)
    disc(img, x, y1 + 4, 6, col, K['ink'])
    draw_text(img, lbl, x - tw(lbl, 2) // 2, y1 + 12, K['white'], 2)
    return (x - max(10, tw(lbl, 2) // 2 + 1), y0 - 2, x + max(10, tw(lbl, 2) // 2 + 1), y1 + 27)

def sun(img, x, y, r, t):
    for k in range(10):
        a = k * math.tau / 10 + t * 0.5
        line(img, x + math.cos(a) * (r + 2), y + math.sin(a) * (r + 2), x + math.cos(a) * (r + 6), y + math.sin(a) * (r + 6), K['f1'], 2)
    disc(img, x, y, r, K['f1'], K['ink']); disc(img, x - 1, y - 1, r - 3, K['f2'])

def car(img, x, y, col):
    rect(img, x, y + 2, 7, 3, col); rect(img, x + 2, y, 3, 2, col)

def coils(img, cx, y0, y1, t, k):
    """bobinas violetas formando um tubo, com linhas de campo ondulando"""
    n = 5
    for i in range(n):
        y = lerp(y0, y1, i / (n - 1))
        if i / (n - 1) > k: continue
        m = (((xx - cx) / 14) ** 2 + ((yy - y) / 4) ** 2 < 1) & (((xx - cx) / 10) ** 2 + ((yy - y) / 2.5) ** 2 >= 1)
        img[m] = K['magnet']
    if k > 0.5:
        for s in (-1, 1):
            for j in range(int(y0), int(y1), 2):
                x = cx + s * (8 + 2 * math.sin(j * 0.3 - t * 8))
                img[j, int(x)] = K['magnet'] if (j // 2) % 2 else K['white']

def chamber(img, cx, cy, r, t):
    """câmara de vácuo redonda e grande, com bobinas em volta"""
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['st1']); disc(img, cx, cy, r * 0.55, K['ink'])
    disc(img, cx, cy, r * 0.5, K['b0'])
    for k in range(12):
        a = k * math.tau / 12
        rect(img, cx + math.cos(a) * r * 0.78 - 4, cy + math.sin(a) * r * 0.78 - 4, 8, 8, K['magnet'])
    m = (np.abs(np.hypot(xx - cx, yy - cy) - r * 0.4) < 2) & ((np.arctan2(yy - cy, xx - cx) + t * 3) % 1.0 < 0.5)
    img[m] = K['magnet']
    rect(img, cx - 6, cy + r, 12, GROUND - cy - r, K['st0'])
    return (cx - r - 3, cy - r - 3, cx + r + 3, GROUND)

def photon(img, x, y, col, r=4):
    disc(img, x, y, r + 2, K['b2']); disc(img, x, y, r, col); disc(img, x - 1, y - 1, max(1, r - 2), K['white'])

def frost(img, k):
    """geada crescendo nas bordas"""
    d = int(30 * k)
    if d <= 0: return
    m = (yy > 150) & (yy < GROUND) & (((xx < d) | (xx > AW - d)) & ((xx * 7 + yy * 3) % 5 < 3))
    img[m] = K['ice']

def flashlight_cone(img, x, y, ang, L, col):
    for i in range(int(L)):
        k = i / L; w = 2 + 18 * k
        cx_ = x + math.cos(ang) * i; cy_ = y + math.sin(ang) * i
        for j in range(-int(w), int(w) + 1, 2):
            px_ = int(cx_ - math.sin(ang) * j); py_ = int(cy_ + math.cos(ang) * j)
            if 0 <= px_ < AW and 150 <= py_ < GROUND and (px_ + py_) % 2 == 0: img[py_, px_] = col

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    CAPA[0] = 0.3 + 0.12 * math.sin(t * 2.2)
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    w = lambda p, k=0: W(p, cena, k) - t0
    if cena == 'gancho':
        tE = w('espada'); tC = w('corta'); tO = w('O')
        if u < tO:
            pose = E.keyp([(0, breathe(GUARD, t)), (tE, GUARD), (tE + 0.3, RAISE), (tC - 0.4, RAISE), (tC - 0.1, SLASH), (tC + 0.6, SLASH), (tC + 1.1, breathe(GUARD, t))], u)
            if u > tC + 1.1: pose = breathe(GUARD, t)
            inf, bb = put(img, esgrimista, pose, 84); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            ang = seg(u, [(0, -1.1), (tE + 0.3, -1.5), (tC - 0.4, -1.75), (tC - 0.1, -0.5), (tC + 0.4, 0.4), (tC + 1.1, -1.0)])
            base = hilt(img, hx_, hy_, ang, u > tE)
            L = 52 * cl((u - tE) / 0.5)
            if L > 1:
                L = round(L / 9) * 9 if u < tE + 0.5 else L
                glow(img, base[0] + math.cos(ang) * L / 2, base[1] + math.sin(ang) * L / 2, 26, K['amber'])
                occ.append(blade(img, base, ang, L, t, K['amber']))
            # a viga cortada
            cut = u > tC + 0.1
            if not cut: beam_ibeam(img, 140, 232, 214)
            else:
                beam_ibeam(img, 140, 180, 214)
                k = u - tC - 0.1; fy = 214 + min(GROUND - 224, 0.5 * 400 * k * k); rot = min(1, k * 2)
                beam_ibeam(img, 184 + int(6 * rot), 232, int(fy))
                if k < 0.6: sparks(img, 182, 218, t, 18, K['f1'])
            for x in (150, 222): rect(img, x, 224, 6, GROUND - 224, K['st0'])
            occ.append((138, 212, 234, GROUND))
            wmood = 'wow'
        else:   # rebobina: só o cabo, sem lâmina nenhuma
            if u - tO < 0.07: flash = 1
            inf, bb = put(img, esgrimista, pose_for('look', u, t), 110); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL'); hilt(img, hx_, hy_, 1.4)
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc); occ.append(panel(img, 'ESPADA?', 150, 196, acc))
    elif cena == 'laser':
        tS = w('Só'); tq = w('quase'); tOu = w('Ou'); tp = w('parede')
        inf, bb = put(img, esgrimista, breathe(AIM, t), 56); occ.append(bb)
        hx_, hy_ = J(inf, 'wrL')
        base = hilt(img, hx_, hy_, 0.0, True)
        bx1 = 222
        dust_k = ease(cl((u - tq + 0.6) / 1.4))
        for x in range(int(base[0]), bx1):   # feixe: fantasma tracejado; só aparece no pó
            in_dust = dust_k > 0 and x < 60 + 160 * dust_k and abs(math.sin(x * 0.05 + t)) > -1
            if in_dust: rect(img, x, base[1] - 1, 1, 2, acc)
            elif (x // 3) % 3 == 0 and u > 1.0: img[int(base[1]), x] = K['purp']
        if dust_k > 0:   # nuvem de pó entrando da esquerda
            rng = np.random.default_rng(3)
            for i in range(70):
                x = rng.uniform(40, 60 + 160 * dust_k); y = base[1] + rng.normal(0, 10) + 2 * math.sin(t * 2 + i)
                rect(img, x + 4 * math.sin(t + i), y, 1, 1, K['st2'])
        if u > tOu + 0.5:   # ponto queimando na parede do fundo
            disc(img, bx1 + 2, base[1], 3 + int(t * 6) % 2, K['f1']); disc(img, bx1 + 2, base[1], 1.5, K['white'])
            for k in range(4):
                a = (t * 0.8 + k / 4) % 1; rect(img, bx1 + 2 - a * 6 + 2 * math.sin(t * 3 + k), base[1] - 4 - a * 26, 2, 2, K['st1'])
        occ.append((int(base[0]), int(base[1]) - 3, 236, int(base[1]) + 3))
        if tS < u < tq: occ.append(panel(img, 'NÃO PARA', 100, 160, acc))
        wmood = 'squint' if u > tOu else 'ok'
    elif cena == 'plasma':
        tA = w('A'); t3 = w('três'); tE = w('E'); tc = w('cinco'); te = w('espessura')
        if u < tA:   # um gás tão quente que vira brilho
            k = ease(cl((u - 1.0) / 1.5))
            for i in range(26):
                a = i * 2.39 + t * (0.5 + 2 * k); r = 6 + (i % 7) * 4
                col = [K['st1'], K['b3'], K['plasma'], K['white']][min(3, int(k * 3.99))]
                disc(img, 170 + math.cos(a) * r, 206 + math.sin(a) * r * 0.8, 2, col)
            if k > 0.5: glow(img, 170, 206, 34, K['plasma'])
            occ.append((134, 172, 206, 240))
            inf, bb = put(img, remo, react(u, t, [w('vira') - 0.1]), 70); occ.append(bb)
        elif u < tE:   # termômetro 20 mil graus x Sol 5.500
            v = 20000 * ease(cl((u - tA - 0.3) / 2.0))
            occ.append(thermo(img, 128, 158, 234, v / 22000, K['plasma'], f'{int(v / 1000)} MIL'))
            if u > t3 - 0.2:
                sun(img, 228, 196, 9, t)
                occ.append(thermo(img, 206, 158 + 51, 234, 5500 / 22000 * ease(cl((u - t3) / 0.6)), K['f1'], '5.500') if False else thermo(img, 206, 210, 234, ease(cl((u - t3) / 0.6)), K['f1'], '5.500'))
                occ.append((216, 184, 240, 208))
            inf, bb = put(img, remo, react(u, t, [tA + 1.6, t3]), 62); occ.append(bb)
        else:   # a tocha corta a chapa de 5 cm
            k = u - tE
            rect(img, 120, 232, 110, 6, K['br1']); rect(img, 126, 238, 6, GROUND - 238, K['br0']); rect(img, 218, 238, 6, GROUND - 238, K['br0'])   # bancada
            cut = cl((u - tE - 0.4) / (te - tE + 0.2))
            split = u > te + 0.2
            px0 = 130; pw = 90; cx = px0 + pw * 0.55
            off = 6 * ease(cl((u - te - 0.2) / 0.4)) if split else 0
            rect(img, px0 - 1, 214, cx - px0 + 1, 18, K['ink']); rect(img, px0, 215, cx - px0, 16, K['st1'])
            rect(img, cx + off, 214 + off * 0.3, px0 + pw - cx, 18, K['ink']); rect(img, cx + off + 1, 215 + off * 0.3, px0 + pw - cx - 2, 16, K['st1'])
            rect(img, cx - 1, 215, 2, int(16 * cut), K['f1'])
            occ.append((118, 212, 232, GROUND))
            pose = breathe(TORCH, t)
            inf, bb = put(img, remo, pose, 96); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            ty = 200
            torch_tool(img, hx_, hy_, cx, ty, t, not split)
            if not split: sparks(img, cx, 230, t, 16, K['f1'])
            if u > tc - 0.2:
                rect(img, px0 - 8, 214, 2, 18, K['white']); rect(img, px0 - 11, 214, 8, 1, K['white']); rect(img, px0 - 11, 231, 8, 1, K['white'])
                occ.append(panel(img, '5 CM', 40, 196, acc))
            wmood = 'wow'
    elif cena == 'segurar':
        tP = w('Pra'); tEn = w('E'); tEc = w('E', 1); tes = w('esfria'); t8 = w('oitocentos')
        if u < tP:   # a lâmina de plasma esfria e some
            inf, bb = put(img, esgrimista, E.keyp([(0, breathe(GUARD, t)), (0.6, RAISE), (9, RAISE)], u) if u < tes + 0.3 else pose_for('shrug', u - tes, t), 84); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL'); ang = -1.6 if u < tes + 0.3 else 1.3
            base = hilt(img, hx_, hy_, ang)
            if u < tes:
                occ.append(blade(img, base, ang, 34, t, K['plasma']))
            elif u < tes + 1.6:
                k = (u - tes) / 1.6
                rng = np.random.default_rng(5)
                for i in range(40):
                    y = base[1] - rng.uniform(0, 34) - k * 6; x = base[0] + rng.normal(0, 2 + 14 * k)
                    if rng.uniform() > k: rect(img, x, y, 2, 2, K['plasma'] if k < 0.5 else K['st1'])
                occ.append((int(base[0]) - 30, int(base[1]) - 42, int(base[0]) + 30, int(base[1])))
            wmood = 'squint' if u > tes else 'ok'
        elif u < tEn:   # bobinas formando um tubo
            inf, bb = put(img, esgrimista, breathe(RAISE, t), 84); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL'); ang = -1.6
            base = hilt(img, hx_, hy_, ang)
            k = ease(cl((u - tP - 0.2) / 1.5))
            occ.append(blade(img, base, ang, 34, t, K['plasma']))
            coils(img, base[0], base[1] - 36, base[1] - 4, t, k)
            occ.append((int(base[0]) - 16, int(base[1]) - 40, int(base[0]) + 16, int(base[1])))
        elif u < tEc:   # a câmara de vácuo enorme, o Remo pequenininho
            occ.append(chamber(img, 160, 204, 50, t))
            inf, bb = put(img, esgrimista, pose_for('lookup', u, t), 62, scale=0.35); occ.append(bb)
            wmood = 'wow'
        else:   # 63 MW = 800 carros
            n = int(800 * ease(cl((u - t8 + 0.2) / 1.6))) if u > t8 - 0.2 else 0
            for i in range(n):
                c, r = i % 40, i // 40
                car(img, 40 + c * 4.6, 242 - r * 4, [K['f0'], K['b3'], K['f1'], K['st2'], K['magnet']][(i * 7) % 5])
            if n: occ.append((38, 242 - 20 * 4, 226, 248))
            inf, bb = put(img, remo, pose_for('lookup' if n else 'look', u, t), 40 if n else 120, scale=0.4 if n else 0.8, shadow=True); occ.append(bb)
            if n == 0:
                occ.append(panel(img, '63 MW', 150, 196, acc))
            else:
                s = str(n); draw_text(img, s, 226 - tw(s, 2), 154, K['white'], 2); occ.append((222 - tw(s, 2), 152, 228, 168))
            wmood = 'squint' if n > 400 else 'ok'
    elif cena == 'fotons':
        tEl = w('Eles'); tS = w('Só'); tm = w('molécula'); td = w('dentro')
        # câmara com nuvem de átomos
        rect(img, 92, 164, 136, 84, K['ink']); rect(img, 94, 166, 132, 80, K['b0'])
        rng = np.random.default_rng(2)
        for i in range(120):
            x = 160 + rng.normal(0, 22) + 2 * math.sin(t * 2 + i); y = 206 + rng.normal(0, 12) + 2 * math.cos(t * 1.7 + i)
            if 95 < x < 225 and 167 < y < 245: img[int(y), int(x)] = K['b3'] if i % 3 else K['ice']
        occ.append((90, 162, 230, 250))
        if u < tS:
            k = cl((u - 1.5) / (tm - 1.5 - 0.0 + 0.6))
            if k < 0.5:   # entram separadas
                photon(img, lerp(96, 150, k * 2), 196, K['ice']); photon(img, lerp(96, 150, k * 2 - 0.15) if k > 0.08 else 96, 216, K['ice'])
            else:   # saem grudadas, girando juntas
                cx = lerp(150, 214, (k - 0.5) * 2) if u < tm + 0.6 else 160 + 30 * math.sin((u - tm) * 1.4); cy = 206
                a = t * 6
                photon(img, cx + math.cos(a) * 6, cy + math.sin(a) * 6, K['ice']); photon(img, cx - math.cos(a) * 6, cy - math.sin(a) * 6, K['ice'])
                line(img, cx + math.cos(a) * 6, cy + math.sin(a) * 6, cx - math.cos(a) * 6, cy - math.sin(a) * 6, K['white'], 1)
            inf, bb = put(img, remo, react(u, t, [1.4, tm - 0.2]), 52); occ.append(bb)
        else:
            k = ease(cl((u - tS - 0.6) / 1.4))
            frost(img, k)
            occ.append(thermo(img, 74, 160, 230, 1 - k, K['ice'], '0 K' if k > 0.95 else f'{int(300 * (1 - k))} K'))
            a = t * 3; cx = 160 + 20 * math.sin(t); cy = 206
            photon(img, cx + math.cos(a) * 6, cy + math.sin(a) * 6, K['ice']); photon(img, cx - math.cos(a) * 6, cy - math.sin(a) * 6, K['ice'])
            wmood = 'squint' if u > td else 'ok'
    elif cena == 'placar':
        ts = [W('lâmina', 'placar'), W('Plasma', 'placar'), W('Lâmina', 'placar')]
        tv = W('Veredito', 'placar')
        inf, bb = put(img, esgrimista, pose_for('shrug' if t > tv else 'look', u, t), 46); occ.append(bb)
        items = [('LASER', 'x'), ('PLASMA', 'ok'), ('LÂMINA FIXA', 'x')]
        rect(img, 76, 160, 162, 70, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 21; ep.text(img, nm, 82, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'x': icon_x(img, 228, y + 7, K['f0'])
                    else: icon_ok(img, 228, y + 7, K['plasma'])
        occ.append((74, 158, 240, 232))
        if t > tv + 0.6: occ.append(panel(img, 'IMPOSSÍVEL', 100, 238, K['f0']))
        wmood = 'squint' if t > tv else 'ok'
    elif cena == 'loop':
        tL = w('Ligou'); tla = w('lanterna'); tE1 = w('E', 1); tA = w('A')
        pose = E.keyp([(0, breathe(GUARD, t)), (tL, GUARD), (tL + 0.3, AIM), (tE1, AIM), (tE1 + 0.3, SLASH), (tE1 + 0.8, AIM), (tE1 + 1.3, SLASH), (tE1 + 1.8, AIM)], u)
        if u > tE1 + 1.8: pose = breathe(AIM, t)
        inf, bb = put(img, esgrimista, pose, 70); occ.append(bb)
        hx_, hy_ = J(inf, 'wrL')
        ang = 0.0 if u < tE1 else seg(u, [(tE1, 0.0), (tE1 + 0.3, 0.5), (tE1 + 0.8, 0.0), (tE1 + 1.3, 0.5), (tE1 + 1.8, -0.1)])
        base = hilt(img, hx_, hy_, ang, u > tL)
        if u > tL + 0.3:
            col = K['amber'] if (u > tA and (u - tA) % 1.2 < 0.15) else K['f2']
            flashlight_cone(img, base[0], base[1], ang, 236 - base[0], col)
            ex, ey = 238, base[1] + math.tan(ang) * (238 - base[0])
            if ey < GROUND - 8: disc(img, 238, ey, 12, col)
            ey = min(ey, GROUND)
            occ.append((int(base[0]), int(min(base[1], ey)) - 18, 252, min(GROUND, int(max(base[1], ey)) + 18)))
        wmood = 'squint' if u > tla else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
