"""Treinar com 100 vezes a gravidade — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: sem quimono, sem cabelo espetado, sem símbolo; a cápsula de treino é original.
python3 ep_gravidade.py --frames 1,9.5   |   python3 ep_gravidade.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT
import rig
from rig import V, sd_box, sd_ell, sd_capsule

E.COLS = list(E.COLS)
for nome, cor in (('met0', '#2a3446'), ('met1', '#46566e'), ('oliva', '#5a6a3a'), ('oliva2', '#8a9a5a'), ('red', '#d8343a'), ('lamp', '#ffb040')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# ---------------- figurinos ----------------
aliens._m('regata', ['#160c1c', '#2a3446', '#46566e', '#6e5a7e'])
aliens._m('faixa', ['#a8403e', '#e07a44', '#ffb040', '#fbe2a0'])
aliens._m('toalha', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('macacao', ['#525a6a', '#8e98a8', '#d4dce6', '#fff8e7'])
aliens._m('capacete', ['#525a6a', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('oliva', ['#2e1e36', '#5a6a3a', '#8a9a5a', '#d4dce6'])

def _tags(P):
    """marca, na lista do remo(), as peças do braço (vêm depois do cachecol no rig.parts)"""
    L, _ = rig.parts(P); tags = []; nsc = 0; arm = False
    for m, f in L:
        if m == 'scarf':
            nsc += 1; arm = True
            if nsc <= 2: continue
            tags.append('arm'); continue
        if m in ('wool', 'inside', 'cape'): continue
        tags.append('arm' if arm and m in ('robe', 'leath') else m)
    return tags

def lutador(P):
    """regata grafite, calça de treino escura, faixa laranja nos pulsos e toalha no pescoço"""
    out, J_ = remo(P); tg = _tags(P)
    out = [(('pele' if (i < len(tg) and tg[i] == 'arm') else {'preto2': 'regata'}.get(m, m)), f) for i, (m, f) in enumerate(out)]
    Rch, nk = J_['Rch'], J_['neck']
    for s in 'LR':
        a, b = J_['el' + s], J_['wr' + s]
        out.append(('faixa', lambda p, a=a + (b - a) * 0.72, b=b: sd_capsule(p, a, b, 3.3, 3.0)))
    out += [('toalha', lambda p, c=nk + Rch @ V(0, -1.5, 0.5): np.maximum(sd_ell(p, c, V(9.5, 3.2, 8.0), Rch), -sd_ell(p, c, V(6.0, 5.0, 5.0), Rch))),
            ('toalha', lambda p, a=nk + Rch @ V(-5.2, -2, 6.2), b=nk + Rch @ V(-5.6, -12, 7.4): sd_capsule(p, a, b, 2.0, 1.8)),
            ('toalha', lambda p, a=nk + Rch @ V(5.2, -2, 6.2), b=nk + Rch @ V(5.6, -10, 7.4): sd_capsule(p, a, b, 2.0, 1.8))]
    return out, J_

def medico(P):
    """o médico do trenó: macacão branco e capacete (figura genérica, não é o Remo)"""
    out, J_ = remo(P)
    out = [(('macacao' if m in ('preto', 'preto2') else m), f) for m, f in out if m not in ('cabelo', 'barba')]
    hc, Rh = J_['head'], J_['Rhd']
    out.append(('capacete', lambda p, c=hc + Rh @ V(0, 1.2, -0.6): np.maximum(sd_ell(p, c, V(8.6, 9.6, 9.0), Rh), -sd_box(p, c + Rh @ V(0, -1.5, 8.0), (5.5, 3.8, 4.0), 1.0, Rh))))
    return out, J_

def piloto(P):
    """macacão verde-oliva de piloto com calça inflável"""
    out, J_ = remo(P)
    out = [(('oliva' if m in ('preto', 'preto2') else m), f) for m, f in out]
    for s in 'LR':
        out.append(('oliva', lambda p, a=J_['hp' + s], b=J_['kn' + s]: sd_capsule(p, a, b, 5.6, 4.8)))
    return out, J_

ACCS = dict(hook='#f2a83b', ch1='#5fd068', ch2='#e85a9b', ch3='#4cc9e8', ch4='#a77be8', score='#f2a83b', joke='#f2a83b')
CH = dict(gancho='hook', peso='ch1', recorde='ch2', desmaio='ch3', piloto='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['peso']: '1 PESO', S['recorde']: '2 RECORDE', S['desmaio']: '3 DESMAIO', S['piloto']: '4 PILOTO'}
LAB = [(0.0, W('Na', 'gancho', 1), '100 VEZES', 'A GRAVIDADE?', 'white'),
       (W('Na', 'gancho', 1), W('O', 'gancho'), 'RECORDE: 46 G', 'POR 1 SEGUNDO', 'acc'),
       (W('O', 'gancho'), S['peso'], 'COBAIA: REMO', None, 'acc'),
       (S['peso'] + 1.2, W('o', 'peso'), '70 KG VIRA', '7 TONELADAS', 'acc'),
       (W('o', 'peso'), S['recorde'], 'PESO DE UM', 'CAMINHÃO', 'white'),
       (S['recorde'] + 1.2, W('quarenta', 'recorde'), '1954:', 'TRENÓ-FOGUETE', 'white'),
       (W('quarenta', 'recorde'), S['desmaio'], '46,2 G', 'POR 1 SEGUNDO', 'acc'),
       (S['desmaio'] + 1.2, W('E', 'desmaio'), '4,7 G:', 'JÁ PODE APAGAR', 'acc'),
       (W('E', 'desmaio'), S['piloto'], '100 G =', '+20 VEZES ISSO', 'white'),
       (S['piloto'] + 1.2, W('Cem', 'piloto'), 'TREINO VAI', 'ATÉ 9 G', 'acc'),
       (W('Pra', 'piloto'), S['placar'], 'MAIS PESO,', 'AOS POUCOS', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', '100 G ESMAGA', 'acc'),
       (S['loop'], W('A', 'loop'), 'GRAVIDADE 10', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['peso'], 0.3), (S['recorde'], 0.2), (W('quatro', 'desmaio'), 0.05), (W('Pilotos', 'piloto'), 0.15),
                        (W('Pra', 'piloto'), 0.25), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
STR1 = P(armL=(2.9, 0.15, 0.15), armR=(0.2, 0.3, 0.3), chest=(0, 0, 0.22), head=(0, 0.1, 0.1))
STR2 = P(armR=(2.9, 0.15, 0.15), armL=(0.2, 0.3, 0.3), chest=(0, 0, -0.22), head=(0, 0.1, -0.1))
PUNCH0 = P(armL=(0.5, 0.2, 1.9), armR=(0.4, 0.3, 1.6), chest=(0.1, 0.35, 0), legL=(0.35, 0.1, 0.5), legR=(-0.35, 0.1, 0.4))
PUNCH = P(armL=(1.55, 0.05, 0.12), armR=(0.3, 0.3, 1.7), chest=(0.12, -0.35, 0), head=(0.05, -0.1, 0), legL=(0.5, 0.1, 0.4), legR=(-0.45, 0.1, 0.3))
SIT = P(legL=(1.45, 0.1, 1.45), legR=(1.45, 0.1, 1.45), armL=(0.8, 0.2, 0.5), armR=(0.8, 0.2, 0.5), chest=(-0.15, 0, 0), head=(-0.1, 0, 0))
LIFT0 = P(armL=(0.9, 0.35, 1.9), armR=(0.9, 0.35, 1.9), legL=(0.3, 0.15, 0.6), legR=(-0.1, 0.15, 0.6), chest=(0.1, 0, 0), hips_y=-2.0)
LIFT1 = P(armL=(2.75, 0.3, 0.2), armR=(2.75, 0.3, 0.2), legL=(0.1, 0.15, 0.2), legR=(-0.1, 0.15, 0.2), chest=(-0.08, 0, 0), head=(-0.15, 0, 0))
TWIST = P(armL=(1.35, 0.15, 0.3), armR=(0.3, 0.3, 0.6), chest=(0.05, 0.25, 0), head=(0.05, 0.3, 0))
PROUD = P(armL=(0.4, 0.5, 1.6), armR=(0.4, 0.5, 1.6), chest=(-0.08, 0, 0), head=(-0.12, 0.1, 0))

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
WIN = (204, 196, 26)   # janela redonda da cápsula
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'met0'), (150, 'met1')])
    for k in range(6):   # costelas da cápsula
        x0 = 20 + k * 48
        m = (np.abs(xx - x0 - (yy - 150) * 0.05 * (k - 2.5)) < 3) & (yy > 150) & (yy < GROUND)
        img[m] = K['met0']
        for ry in range(158, GROUND, 14): img[ry, x0 - 1:x0 + 2] = K['st1']   # rebites
    img[(np.abs(yy - 154) < 2)] = K['met0']
    cx, cy, r = WIN
    d = np.hypot(xx - cx, yy - cy)
    img[d < r + 4] = K['ink']; img[d < r + 3] = K['st0']; img[d < r] = K['ink']
    rng = np.random.default_rng(2)
    for k in range(22):
        a, rr = rng.uniform(0, math.tau), rng.uniform(0, r - 2)
        img[int(cy + math.sin(a) * rr), int(cx + math.cos(a) * rr)] = K['white']
    img[(d < r) & (yy > cy + 4 - 10 * np.abs(np.sin((xx - cx) * 0.12)) - 4 * np.abs(xx - cx) * 0 )] = K['purp']   # montanhas
    img[(d < r) & (yy > cy + 12)] = K['deep']
    img[yy >= GROUND] = K['met0']; img[yy >= GROUND + 2] = K['met1']
    img[(yy >= GROUND + 2) & ((xx // 14 + yy // 7) % 2 == 0)] = K['met0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_desert():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (130, 'b3'), (200, 'b4')])
    far = yy >= 226 + 4 * np.sin(xx * 0.04); img[far] = K['sk1']
    img[yy >= GROUND - 14] = K['sk2']; img[yy >= GROUND + 6] = K['sk1']; img[yy >= GROUND + 40] = K['br1']
    for x0 in range(0, AW, 10):   # dormentes do trilho
        img[GROUND - 4:GROUND, x0:x0 + 4] = K['br1']
    img[GROUND - 6:GROUND - 4] = K['st1']
    return img
def build_dark():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (160, 'b0')])
    img[(yy > 160) & ((xx + yy) % 8 == 0)] = K['b1']
    img[yy >= GROUND] = K['ink']
    return img
def build_hangar():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (150, 'st0')])
    for x0 in range(0, AW, 30): img[(yy > 150) & (yy < GROUND) & (xx >= x0) & (xx < x0 + 2)] = K['purp']
    for k in range(10): img[(yy >= 152) & (yy < 158) & ((xx // 10) % 2 == k % 2)] = K['lamp'] if k % 2 else K['ink']
    img[yy >= GROUND] = K['st1']; img[(yy >= GROUND) & (xx % 24 == 0)] = K['st0']; img[yy >= GROUND + 40] = K['st0']
    return img
def build_gym():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'br0'), (150, 'br1')])
    img[(yy > 150) & (yy < GROUND) & ((yy // 12) % 2 == 0)] = K['br0']
    rect(img, 30, 166, 50, 34, K['ink']); rect(img, 32, 168, 46, 30, K['st2'])   # espelho
    img[yy >= GROUND] = K['ink']; img[(yy >= GROUND + 2)] = K['deep']; img[yy >= GROUND + 40] = K['ink']
    return img
BG = dict(room=build_room(), desert=build_desert(), dark=build_dark(), hangar=build_hangar(), gym=build_gym())
LUGAR = dict(gancho='room', peso='room', recorde='desert', desmaio='dark', piloto='hangar', placar='dark', loop='room')

def ambient(img, place, t):
    if place == 'room':
        for k in range(3):   # luzes do painel
            if int(t * 3 + k) % 3: rect(img, 40 + k * 6, 236, 3, 2, K['lamp'] if k else K['b4'])
    if place == 'desert':
        for k in range(3):
            y = 236 + k * 5
            for x in range(0, AW, 7): rect(img, x + 2 * math.sin(t * 6 + x * 0.3 + k), y, 3, 1, K['white'] if (x // 7 + k) % 4 == 0 else K['sk2'])
    if place == 'hangar':
        if int(t * 2) % 2: rect(img, 250, 166, 3, 3, K['red'])

# ---------------- objetos ----------------
def gdial(img, cx, cy, v, acc, red=False, r=20):
    """mostrador de gravidade de 1 a 100"""
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['st2'] if not red else K['f2'])
    for k in range(11):
        a = math.pi * 0.75 + k * math.pi * 1.5 / 10
        line(img, cx + math.cos(a) * (r - 5), cy + math.sin(a) * (r - 5), cx + math.cos(a) * (r - 1), cy + math.sin(a) * (r - 1), K['ink'], 1)
    a = math.pi * 0.75 + math.pi * 1.5 * cl((v - 1) / 99)
    line(img, cx, cy, cx + math.cos(a) * (r - 4), cy + math.sin(a) * (r - 4), K['red'], 2); disc(img, cx, cy, 2, K['ink'])
    s = f'{int(round(v))}'; draw_text(img, s, cx - tw(s, 2) // 2, cy + r - 13, K['ink'], 2)
    return (cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3)

def lamp(img, x, y, red):
    disc(img, x, y, 5, K['ink']); disc(img, x, y, 4, K['red'] if red else K['lamp'])
    if red:
        for k in range(8):
            a = k * math.pi / 4; rect(img, x + math.cos(a) * 8, y + math.sin(a) * 8, 1, 1, K['red'])

def window_fx(img, crack, t):
    """montanha da janela racha e solta pedaços"""
    cx, cy, r = WIN
    if crack <= 0: return
    pts = [(cx - 14, cy - 2), (cx - 6, cy + 4), (cx - 1, cy - 3), (cx + 4, cy + 6), (cx + 10, cy + 1), (cx + 16, cy + 9)]
    n = int(len(pts) * cl(crack * 3))
    for (a, b) in zip(pts[:n], pts[1:n]): line(img, a[0], a[1], b[0], b[1], K['white'], 1)
    for k in range(6):
        fall = cl(crack - 0.3) * 30
        px_, py_ = cx - 10 + k * 5, cy + 2 + fall * (0.6 + k * 0.1)
        if math.hypot(px_ - cx, py_ - cy) < r - 2: rect(img, px_, py_, 2, 2, K['purp'])

def scale_beam(img, cx, cy, tilt, t):
    """balança de pratos gigante: pivô (cx, cy); devolve a altura dos pratos esquerdo e direito"""
    L_ = 62; a = tilt
    xl, yl = cx - L_ * math.cos(a), cy + L_ * math.sin(a)
    xr, yr = cx + L_ * math.cos(a), cy - L_ * math.sin(a)
    rect(img, cx - 4, cy, 9, GROUND - cy, K['ink']); rect(img, cx - 3, cy, 7, GROUND - cy, K['st1'])
    rect(img, cx - 14, GROUND - 6, 29, 6, K['ink']); rect(img, cx - 13, GROUND - 5, 27, 4, K['st1'])
    line(img, xl, yl, xr, yr, K['ink'], 5); line(img, xl, yl, xr, yr, K['st2'], 3)
    disc(img, cx, cy, 5, K['lamp'], K['ink'])
    pans = []
    for (x, y) in ((xl, yl), (xr, yr)):
        py_ = y + 46
        line(img, x, y, x - 18, py_, K['st0'], 1); line(img, x, y, x + 18, py_, K['st0'], 1)
        rect(img, x - 24, py_, 49, 4, K['ink']); rect(img, x - 23, py_ + 1, 47, 2, K['st2'])
        pans.append((x, py_))
    return pans, (int(xl - 26), int(min(yl, yr) - 4), int(xr + 26), GROUND)

def truck(img, x, y, s=1.0):
    """caminhão pequeno de perfil, (x, y) = centro da base"""
    w, h = int(44 * s), int(20 * s)
    rect(img, x - w // 2 - 1, y - h - 1, int(w * 0.65) + 2, h + 2, K['ink']); rect(img, x - w // 2, y - h, int(w * 0.65), h - 4, K['st2'])
    cx0 = x - w // 2 + int(w * 0.65) + 1
    rect(img, cx0 - 1, y - int(h * 0.75) - 1, int(w * 0.35) + 2, int(h * 0.75) + 2, K['ink']); rect(img, cx0, y - int(h * 0.75), int(w * 0.35), int(h * 0.75) - 4, K['red'])
    rect(img, cx0 + 3, y - int(h * 0.7), int(w * 0.2), int(h * 0.3), K['b4'])
    for wx in (x - w // 3, x + w // 3): disc(img, wx, y - 3, 4 * s, K['ink']); disc(img, wx, y - 3, 2 * s, K['st1'])
    return (x - w // 2 - 2, y - h - 2, x + w // 2 + 2, y + 2)

def body_xray(img, cx, top, t, fill_head=1.0, drain=0.0, beat=0.0, grey=0.0):
    """corpo em corte (raio X): coração, coluna de sangue até a cabeça; drain = sangue escorre pras pernas"""
    H = 100
    hc = (cx, top + 12)
    col_o = K['b3']; col_i = K['b1']
    disc(img, hc[0], hc[1], 13, col_o); disc(img, hc[0], hc[1], 11, col_i)
    rect(img, cx - 4, top + 24, 9, 6, col_i)
    rect(img, cx - 16, top + 30, 33, 38, col_o); rect(img, cx - 14, top + 32, 29, 34, col_i)
    for s in (-1, 1):
        rect(img, cx + s * 10 - 5, top + 68, 10, 34, col_o); rect(img, cx + s * 10 - 3, top + 68, 6, 32, col_i)
        line(img, cx + s * 16, top + 34, cx + s * 24, top + 60, col_o, 4)
    # cérebro
    bcol = K['f0'] if grey < 0.5 else K['st0']
    disc(img, hc[0], hc[1] - 2, 7, bcol if fill_head > 0.5 else K['st0'])
    # vaso do coração até a cabeça
    hy = top + 40; vtop = top + 16
    rect(img, cx - 1, vtop, 3, hy - vtop, K['ink'])
    fh = int((hy - vtop) * cl(fill_head)); rect(img, cx - 1, hy - fh, 3, fh, K['red'])
    # pernas: sangue acumulado
    for s in (-1, 1):
        h_ = int(8 + 22 * drain)
        rect(img, cx + s * 10 - 2, top + 100 - h_, 5, h_, K['red'])
    r = 5 + 1.5 * beat
    disc(img, cx - 2, hy, r, K['ink']); disc(img, cx - 2, hy, r - 1, K['red'])
    return (cx - 26, top - 2, cx + 26, top + H + 3)

def drops(img, cx, top, t, k):
    """gotas de sangue pesadas caindo para os pés"""
    for i in range(6):
        a = (t * 1.4 + i / 6) % 1.0
        y = top + 34 + a * a * 64
        x = cx + (-10 if i % 2 else 10)
        rect(img, x - 1, y, 3, 4, K['red']); rect(img, x, y - 2, 1, 2, K['red'])

def sled(img, x, t, fire):
    """trenó-foguete prata sobre o trilho com bico laranja"""
    y = GROUND - 6
    rect(img, x - 30, y - 14, 50, 12, K['ink']); rect(img, x - 29, y - 13, 48, 10, K['st2'])
    rect(img, x - 29, y - 13, 48, 3, K['white'])
    for k in range(6): rect(img, x + 20 + k * 2, y - 12 + k, 2, 10 - 2 * k, K['f1'])
    rect(img, x - 34, y - 12, 5, 8, K['st0'])
    if fire > 0:
        for k in range(14):
            fl = (k * 7 + int(t * 30)) % 9
            rect(img, x - 36 - k * 3 - fl, y - 10 + (k % 3), 4, 3, K['f1'] if k % 2 else K['f0'])
    return (x - 36 - (50 if fire else 0), y - 16, x + 32, y)

def dust(img, x, k, t):
    if k <= 0 or k > 1.5: return
    rng = np.random.default_rng(3)
    for i in range(40):
        a = rng.uniform(math.pi * 1.0, math.pi * 1.9); v = rng.uniform(20, 70)
        px_ = x + math.cos(a) * v * k; py_ = GROUND - 6 + math.sin(a) * v * k * 0.6
        rect(img, px_, py_, 3, 3, K['white'] if i % 3 else K['sk1'])

def gbox(img, x, y, v, acc, red=False):
    s = (f'{v:.1f}'.replace('.', ',') if isinstance(v, float) else str(v)) + ' G'
    return panel(img, s, x, y, K['red'] if red else acc)

def centrifuge(img, cx, cy, th, t, acc, back_only=None):
    """centrífuga de braço longo vista de cima-lado: devolve a posição da cabine"""
    rx, ry = 92, 20
    bx, by = cx + rx * math.cos(th), cy + ry * math.sin(th)
    def cab():
        disc(img, bx, by, 13, K['ink']); disc(img, bx, by, 12, K['white']); disc(img, bx + 3, by - 2, 6, K['b2'])
        disc(img, bx + 3, by - 1, 3, K['sk1']); rect(img, bx + 1, by - 5, 5, 2, K['ink'])
    if math.sin(th) < 0: line(img, cx, cy, bx, by, K['ink'], 5); line(img, cx, cy, bx, by, K['white'], 3); cab()
    rect(img, cx - 6, cy, 13, GROUND - cy, K['ink']); rect(img, cx - 5, cy, 11, GROUND - cy, K['st2'])
    rect(img, cx - 16, GROUND - 8, 33, 8, K['ink']); rect(img, cx - 15, GROUND - 7, 31, 6, K['st1'])
    disc(img, cx, cy, 7, K['lamp'], K['ink'])
    if math.sin(th) >= 0: line(img, cx, cy, bx, by, K['ink'], 5); line(img, cx, cy, bx, by, K['white'], 3); cab()
    return (cx - rx - 14, cy - ry - 14, cx + rx + 14, GROUND)

def mini_gauge(img, x, y, s, col):
    disc(img, x, y, 8, K['ink']); disc(img, x, y, 7, K['st2'])
    line(img, x, y, x + 5, y - 3, K['red'], 1)
    draw_text(img, s, x - tw(s, 2) // 2, y + 10, col, 2)

def barbell(img, a, b, n, acc):
    """barra presa às duas mãos com n anilhas de cada lado"""
    (x0, y0), (x1, y1) = a, b
    if x0 > x1: (x0, y0), (x1, y1) = (x1, y1), (x0, y0)
    xa, xb = x0 - 18, x1 + 18; y = (y0 + y1) / 2
    rect(img, xa, y - 1, xb - xa, 3, K['ink']); rect(img, xa, y, xb - xa, 1, K['st2'])
    for k in range(n):
        for side in (-1, 1):
            px_ = (xa + 4 + k * 4) if side < 0 else (xb - 7 - k * 4)
            rect(img, px_, y - 9, 4, 19, K['ink']); rect(img, px_ + 1, y - 8, 2, 17, K['red'] if k % 2 else K['st0'])
    return (int(xa - 1), int(y - 10), int(xb + 1), int(y + 11))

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
    if cena == 'gancho':
        tC = W('cem', 'gancho') - t0; tDe = W('derrubar', 'gancho') - t0; tNa = W('Na', 'gancho', 1) - t0; tO = W('O', 'gancho') - t0
        tT = W('testar', 'gancho') - t0
        v = 1 + 99 * ease(cl((u - tC) / 1.4)) if u < tO else 100
        v = int(v // 9) * 9 + 1 if v < 100 else 100
        red = u > tC + 1.4
        occ.append(gdial(img, 60, 196, v, acc, red)); lamp(img, 60, 166, red)
        window_fx(img, cl((u - tDe - 0.2) / 1.2) if u > tDe else 0, t)
        occ.append((WIN[0] - WIN[2] - 4, WIN[1] - WIN[2] - 4, WIN[0] + WIN[2] + 4, WIN[1] + WIN[2] + 4))
        if u < tDe - 0.4:   # alongando
            ph = (u % 2.4) / 2.4
            pose = E.keyp([(0, breathe(IDLE, t)), (0.5, STR1), (1.1, STR1), (1.4, IDLE), (1.8, STR2), (2.3, STR2), (2.4, IDLE)], ph * 2.4)
        elif u < tNa:   # soco imaginário
            k = u - (tDe - 0.4)
            pose = E.keyp([(0, IDLE), (0.3, PUNCH0), (0.45, PUNCH), (1.3, PUNCH), (1.8, breathe(IDLE, t))], k)
            if 0.45 < k < 0.7: shake = 2
        elif u < tO:
            pose = react(u, t, [tNa + 0.3])
        else:
            k = u - tO
            pose = E.keyp([(0, breathe(IDLE, t)), (1.4, breathe(IDLE, t)), (1.8, PROUD), (99, PROUD)], k)
            pose = breathe(pose, t) if k > 1.8 else pose
        inf, bb = put(img, lutador, pose, 128); occ.append(bb)
        if tNa <= u < tO:   # barra: recorde 46 G e a meta de 100 G
            occ.append(hbar(img, 150, 232, 80 * 0.46 * ease(cl((u - tNa) / 0.8)), acc, '46 G'))
            rect(img, 150, 226, 80, 1, K['white']); rect(img, 229, 222, 1, 8, K['white'])
            occ.append((148, 220, 232, 262))
        if u > tT:
            if u - tT < 0.08: flash = 1
            if u - tT < 1.0: shake = 1
        if u > tC + 1.4: wmood = 'wow'
    elif cena == 'peso':
        tSe = W('setenta', 'peso') - t0; tSt = W('sete', 'peso') - t0; tCam = W('caminhão', 'peso') - t0
        tCa = W('Cada', 'peso') - t0; tCo = W('coração', 'peso') - t0
        if u < tCa:
            ktruck = ease(cl((u - tSt - 0.3) / 1.2))
            tilt = lerp(0.28, 0.0, ktruck)
            if u < tSe - 0.4: tilt = lerp(0.0, 0.28, ease(cl((u - 0.2) / 1.0)))
            if u > tCam: tilt += 0.03 * math.sin(t * 25) * max(0, 1 - (u - tCam))
            pans, box = scale_beam(img, 135, 176, tilt, t); occ.append(box)
            (lx, ly), (rx_, ry_) = pans
            inf, bb = put(img, lutador, pose_for('look', u, t) if u < tSt else pose_for('recoil', u - tSt, t), lx, ground=ly, scale=0.55, shadow=False)
            occ.append(bb)
            if ktruck > 0:
                ty = lerp(ry_ - 60, ry_, ktruck)
                occ.append(truck(img, rx_, ty, 0.9))
            if u > tSe:   # visor
                if u < tSt: s = '70 KG'
                else:
                    n = int(ease(cl((u - tSt) / 1.0)) * 3)
                    s = ['700 KG', '7.000 KG', '7.000 KG', '7.000 KG'][n] if u > tSt + 0.15 else '70 KG'
                occ.append(panel(img, s, 135 - (tw(s, 2) + 10) // 2, 236, acc))
            if u > tCam: wmood = 'wow'
        else:   # raio X: gotas pesadas e o coração esforçado
            darken(img, None, 0.45)
            inf, bb = put(img, lutador, pose_for('strain', u, t), 66, scale=0.7); occ.append(bb)
            beat = 1.0 if (u > tCo and int(t * 6) % 2) else 0.0
            occ.append(body_xray(img, 170, 158, t, 1.0 if u < tCo else 0.6 + 0.4 * math.sin(t * 3) ** 2, 0.3, beat))
            drops(img, 170, 158, t, 1)
            if u > tCo:
                occ.append(panel(img, 'X100', 196, 236, K['red']))
                wmood = 'squint'
    elif cena == 'recorde':
        tM = W('mil', 'recorde') - t0; tTr = W('trenó-foguete', 'recorde') - t0; tFr = W('freou', 'recorde') - t0
        tQ = W('quarenta', 'recorde') - t0; tSa = W('saiu', 'recorde') - t0; tCe = W('cego', 'recorde') - t0
        inf, bb = put(img, lutador, react(u, t, [tM + 0.2, tQ + 0.2]) if u < tTr or u > tQ else pose_for('look', u, t), 40, scale=0.7); occ.append(bb)
        if u > tM and u < tTr:   # carimbo de época
            k = cl((u - tM) / 0.25); sc_ = 3 if k >= 1 else 4
            s = '1954'; w_ = tw(s, sc_) + 12
            rect(img, 150 - w_ // 2 - 2, 184, w_ + 4, 7 * sc_ + 12, K['f0']); rect(img, 150 - w_ // 2, 186, w_, 7 * sc_ + 8, K['sk2'])
            draw_text(img, s, 150 - tw(s, sc_) // 2, 190, K['f0'], sc_)
            occ.append((150 - w_ // 2 - 3, 183, 150 + w_ // 2 + 3, 196 + 7 * sc_))
        # trenó: parado, dispara, freia
        if u < tTr: sx = 110
        elif u < tFr: sx = lerp(110, 200, ease(cl((u - tTr) / (tFr - tTr))))
        else: sx = 200 + 6 * eout(cl((u - tFr) / 0.3))
        fire = tTr <= u < tFr
        occ.append(sled(img, sx, t, fire))
        inf2, bb2 = put(img, medico, breathe(SIT, t) if u < tFr else dict(SIT, chest=(-0.45, 0, 0), head=(-0.4, 0, 0)) if u < tFr + 0.4 else breathe(SIT, t),
                        sx - 6, ground=GROUND - 14, scale=0.42, shadow=False)
        occ.append(bb2)
        if u > tFr: dust(img, sx + 30, (u - tFr) * 1.2, t)
        if tQ - 0.1 < u:   # contador de G
            v = 46.2 * ease(cl((u - tQ + 0.1) / 0.8))
            occ.append(gbox(img, 150, 166, round(v, 1), acc, red=u > tQ + 0.7))
        if tQ < u < tQ + 0.6: shake = 2
        if u > tSa: occ.append(panel(img, 'HEMATOMAS', 120, 200, acc))
        if u > tCe:   # escurece e volta embaçado
            k = u - tCe
            if k < 0.9: darken(img, None, 0.15 + 0.6 * k)
            elif k < 2.0:
                img = ((img.astype(np.uint16) + np.roll(img, 2, 1) + np.roll(img, -2, 1) + np.roll(img, 2, 0)) // 4).astype(np.uint8)
            wmood = 'squint'
    elif cena == 'desmaio':
        tQ = W('quatro', 'desmaio') - t0; tDs = W('desmaiar', 'desmaio') - t0; tNs = W('não', 'desmaio') - t0
        tH = W('herói', 'desmaio') - t0; tPp = W('primeiro', 'desmaio') - t0; tE = W('E', 'desmaio') - t0; tV = W('vinte', 'desmaio') - t0
        if u < tH:
            drain = ease(cl((u - tQ) / 1.6))
            occ.append(body_xray(img, 92, 156, t, 1 - drain, drain, 1.0 if int(t * 4) % 2 else 0.0, grey=drain))
            g = 1 + 3.7 * drain
            occ.append(gbox(img, 140, 176, round(g, 1), acc, red=drain > 0.95))
            gdial(img, 196, 232, 100, acc, r=16)   # o 100 em fantasma
            occ.append((176, 212, 216, 252))
            if u > tNs:   # setinhas tentam subir e caem
                for i in range(3):
                    ph = ((u - tNs) * 1.2 + i / 3) % 1.0
                    y = 220 - 40 * math.sin(ph * math.pi); x = 120 + i * 8
                    line(img, x, y, x, y + 6, K['red'], 1); line(img, x - 2, y + 2, x, y, K['red'], 1); line(img, x + 2, y + 2, x, y, K['red'], 1)
                occ.append((116, 176, 140, 230))
            if tDs < u < tDs + 0.7:   # a tela vira cinza e volta
                gry = img.mean(2, keepdims=True).astype(np.uint8); img = np.repeat(gry, 3, 2) // 2 + 40
            if u > tQ: wmood = 'squint'
        elif u < tE:   # o herói da ficção cai de cara
            k = u - tH
            if k < tPp - tH: inf, bb = put(img, lutador, pose_for('walk', u, t), 80 + 10 * k)
            else:
                kf = u - tPp
                ang = ease(cl(kf / 0.4))
                if ang < 1: inf, bb = put(img, lutador, mixp(pose_for('walk', u, t), P(chest=(0.6, 0, 0), armL=(1.6, 0.2, 0.2), armR=(1.6, 0.2, 0.2)), ang), 80 + 10 * (tPp - tH) + 10 * ang)
                else:
                    bounce = abs(math.sin(cl((kf - 0.4) / 0.5) * math.pi)) * 6 * (1 - cl((kf - 0.4) / 0.5))
                    inf, bb = put(img, lutador, P(armL=(2.8, 0.3, 0.2), armR=(2.8, 0.3, 0.2), blink=True), 130, rot=1, ground=GROUND - bounce)
                    for j in range(3): E.qmark(img, 150 + j * 10, 216 - j * 4 + 2 * math.sin(t * 5 + j), K['white']) if j == 1 else None
            occ.append(bb)
            wmood = 'squint'
        else:   # 20 vezes 4,7 até 100
            k = u - tV
            n = int(cl(k / 1.2) * 21) if k > 0 else 0
            for i in range(n):
                c, r_ = i % 7, i // 7
                rect(img, 86 + c * 20, 236 - r_ * 22, 18, 18, K['ink']); rect(img, 87 + c * 20, 237 - r_ * 22, 16, 16, acc)
            occ.append((84, 190, 228, 256))
            if n < 21: occ.append(panel(img, '4,7 G CADA', 92, 162, acc))
            else: occ.append(panel(img, '+20 X = 100 G', 76, 162, K['red']))
            inf, bb = put(img, lutador, react(u, t, [tV + 1.3]), 46, scale=0.7); occ.append(bb)
    elif cena == 'piloto':
        tAu = W('aumenta', 'piloto') - t0; tCom = W('Com', 'piloto') - t0; tAp = W('apertando', 'piloto') - t0
        tN = W('nove', 'piloto') - t0; tCem = W('Cem', 'piloto') - t0; tPr = W('Pra', 'piloto') - t0; tPe = W('peso', 'piloto') - t0
        if u < tCom:   # centrífuga girando em degraus
            spd = 1.2 + (0 if u < tAu else 1.0 * min(3, int((u - tAu) / 0.5) + 1))
            th = t * spd
            occ.append(centrifuge(img, 135, 210, th, t, acc))
            g = 1 if u < tAu else min(3, int((u - tAu) / 0.5) + 1) * 3
            if u > tAu: occ.append(gbox(img, 104, 164, g, acc))
        elif u < tCem:   # close: o Remo aperta os músculos, a roupa infla
            k = u - tCom
            pose = pose_for('strain', u, t) if u > tAp else pose_for('look', u, t)
            sq = 1.0 + (0.04 * math.sin(t * 8) if u > tAp else 0)
            inf, bb = put(img, piloto, pose, 96, scale=0.9, sq=sq); occ.append(bb)
            if u > tAp:   # ar enchendo a calça
                for j in range(5):
                    a = (t * 2 + j / 5) % 1.0; hx_, hy_ = J(inf, 'knL')
                    rect(img, hx_ + 10 + a * 14, hy_ - 4 + j * 3, 2, 1, K['white'])
            g = 3 + 6 * ease(cl((u - tCom) / (tN - tCom))) if u < tN else 9
            occ.append(gbox(img, 160, 190, int(g), acc, red=u >= tN))
            if u >= tN:
                kk = cl((u - tN) / 0.2); s = 'LIMITE DO TREINO'
                y = 216
                rect(img, 135 - (tw(s, 2) + 12) // 2, y, tw(s, 2) + 12, 20, K['red'])
                draw_text(img, s, 135 - tw(s, 2) // 2, y + 4, K['white'], 2)
                occ.append((135 - (tw(s, 2) + 12) // 2, y, 135 + (tw(s, 2) + 12) // 2, y + 20))
                wmood = 'squint'
        elif u < tPr:   # 11 medidores de 9 até 100
            n = int(cl((u - tCem) / 1.4) * 11) + (1 if u > tCem else 0)
            for i in range(min(11, n)):
                mini_gauge(img, 46 + (i % 6) * 36, 186 + (i // 6) * 38, '9', acc)
            occ.append((36, 176, 236, 252))
            if n >= 11: occ.append(panel(img, '11 X O LIMITE', 74, 156, K['red']))
        else:   # academia: anilhas de 1 em 1
            img[:] = BG['gym']
            k = u - tPr; cyc = 1.6
            n = 1 + min(5, int(k / cyc))
            ph = (k % cyc)
            pose = E.keyp([(0, LIFT0), (0.5, LIFT0), (0.9, LIFT1), (1.3, LIFT1), (1.6, LIFT0)], ph)
            inf, bb = put(img, lutador, pose, 130); occ.append(bb)
            occ.append(barbell(img, J(inf, 'wrL'), J(inf, 'wrR'), n, acc))
            if u > tPe: occ.append(panel(img, f'+{n} KG', 186, 200, acc))
            wmood = 'ok'
    elif cena == 'placar':
        ts = [W('treinar', 'placar'), W('Aguentar', 'placar'), W('Ficar', 'placar')]
        inf, bb = put(img, lutador, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 34, scale=0.75); occ.append(bb)
        items = [('MAIS GRAVIDADE', 'meio'), ('AGUENTAR 100 G', 'x'), ('PESO GRADUAL', 'ok')]
        rect(img, 56, 160, 184, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 75, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 65, y + 6, K['oliva2'])
                    elif who == 'meio': icon_meio(img, 65, y + 6, K['f2'])
                    else: icon_x(img, 65, y + 6, K['f0'])
        occ.append((54, 158, 240, 228))
        if t > W('Veredito', 'placar'): occ.append(gdial(img, 196, 244, 100, acc, red=True, r=14))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tL = W('Ligou', 'loop') - t0; tVi = W('virou', 'loop') - t0; tA = W('A', 'loop') - t0
        v = 1 + 9 * ease(cl((u - tL - 0.3) / 1.0)) if u > tL else 1
        if u > tA: v = 10 + (1 if u > tA + 0.6 else 0) + 0.3 * math.sin(t * 40) * (u - tA < 0.6)
        occ.append(gdial(img, 60, 196, v, acc, v > 9.5)); lamp(img, 60, 166, v > 9.5)
        occ.append((WIN[0] - WIN[2] - 4, WIN[1] - WIN[2] - 4, WIN[0] + WIN[2] + 4, WIN[1] + WIN[2] + 4))
        if u < tVi:
            pose = TWIST if tL < u < tL + 1.3 else (breathe(PROUD, t) if u > tL else pose_for('look', u, t))
            inf, bb = put(img, lutador, pose, 110); occ.append(bb)
        else:   # vira tapete, piscando
            k = u - tVi
            sq = max(0.14, 1 - ease(cl(k / 0.25)) * 0.86)
            pose = P(armL=(0.1, 1.2, 0.2), armR=(0.1, 1.2, 0.2), legL=(0, 0.4, 0.1), legR=(0, 0.4, 0.1), blink=(int(t * 3) % 3 == 0))
            inf, bb = put(img, lutador, pose, 110, sq=sq, scale=0.85); occ.append(bb)
            if k < 0.5: shake = 2
            if k < 1.2:
                for j in range(10):
                    a = j / 10 * math.pi; r = 10 + 40 * k
                    rect(img, 110 + math.cos(a) * r, GROUND - 2 - math.sin(a) * r * 0.25, 3, 2, K['st2'])
            wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
