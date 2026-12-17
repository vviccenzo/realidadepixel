"""O pulo do herói do videogame — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: boné sem letra, sem macacão, sem bigode, sem luvas brancas; caixote de metal rebitado, céu de entardecer e mesas angulosas (nada de
interrogação, moeda, estrela, cano ou cogumelo).
python3 ep_pulo.py --frames 1,9.5   |   python3 ep_pulo.py A END tag"""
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
for nome, cor in (('turq', '#3cc4c8'), ('hill', '#3f9a4a'), ('hill2', '#2a6a3a'), ('terra', '#c0583a'), ('musgo', '#4e6a2e'), ('caqui', '#b8a070'),
                  ('mostarda', '#d8a828'), ('pulga', '#8a2e22'), ('mola', '#b57edc'), ('lua', '#9a9aa6')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('bone', ['#6a4232', '#a8403e', '#e07a44', '#fbe2a0'])
aliens._m('musgo', ['#2e1e36', '#2a3a1e', '#4e6a2e', '#7e9a4e'])
aliens._m('caqui', ['#6a4232', '#946244', '#b8a070', '#e8d8a8'])
aliens._m('mostarda', ['#6a4232', '#a87a20', '#d8a828', '#fbe2a0'])
aliens._m('sombraA', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
aliens._m('vidro', ['#6e98d8', '#a8dcff', '#fff8e7', '#fff8e7'])

def _tags(P):
    L, _ = rig.parts(P); tags = []; nsc = 0; arm = False; legs = True; np_ = 0; nl = 0
    for m, f in L:
        if m == 'robe': legs = False
        if m == 'scarf':
            nsc += 1; arm = True
            if nsc <= 2: continue
            tags.append('fore'); continue
        if m in ('wool', 'inside', 'cape'): continue
        if legs and m == 'pants':
            np_ += 1; tags.append('thigh' if np_ % 2 == 1 else 'knee'); continue
        if legs and m == 'leath':
            nl += 1; tags.append('shoe'); continue
        if arm and m == 'leath': tags.append('fore'); continue
        if arm and m == 'robe': tags.append('sleeve'); continue
        tags.append(m)
    return tags

def heroi(P, helmet=False):
    """boné laranja-queimado virado pra trás, camiseta verde-musgo, bermuda cáqui e tênis de cano alto mostarda"""
    out, J_ = remo(P); tg = _tags(P); new = []
    for i, (m, f) in enumerate(out):
        tag = tg[i] if i < len(tg) else None
        if tag in ('fore', 'knee'): m = 'pele'
        elif tag == 'sleeve': m = 'musgo'
        elif tag == 'thigh': m = 'caqui'
        elif tag == 'shoe': m = 'mostarda'
        else: m = {'preto2': 'musgo', 'preto': 'caqui'}.get(m, m)
        new.append((m, f))
    hc, Rh = J_['head'], J_['Rhd']
    new += [('bone', lambda p, c=hc + Rh @ V(0, 4.6, -0.6): np.maximum(sd_ell(p, c, V(7.6, 5.2, 8.0), Rh), -sd_box(p, c + Rh @ V(0, -5.0, 0), (9, 3.4, 9), 0, Rh))),
            ('bone', lambda p, c=hc + Rh @ V(0, 3.4, -8.6): sd_box(p, c, (4.6, 0.7, 3.4), 0.5, Rh))]   # aba pra trás
    if helmet:
        new.append(('vidro', lambda p, c=hc + Rh @ V(0, 1.0, 0): np.maximum(sd_ell(p, c, V(11.5, 12.5, 11.5), Rh), -sd_ell(p, c, V(10.5, 11.5, 10.5), Rh))))
    return new, J_
def heroi_lua(P): return heroi(P, True)
def atleta(P):
    out, J_ = remo(P)
    return [('sombraA', f) for m, f in out], J_

ACCS = dict(hook='#f2b33d', ch1='#e0603a', ch2='#7fc8a9', ch3='#b57edc', ch4='#5da9e9', score='#f2b33d', joke='#f2b33d')
CH = dict(gancho='hook', recorde='ch1', pulga='ch2', mola='ch3', humano='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['recorde']: '1 RECORDE', S['pulga']: '2 PULGA', S['mola']: '3 MOLA', S['humano']: '4 HUMANO'}
LAB = [(0.0, W('O', 'gancho'), 'O PULO DO HERÓI', 'DO VIDEOGAME', 'white'),
       (W('O', 'gancho'), S['recorde'], 'COBAIA: REMO', None, 'acc'),
       (S['recorde'] + 1.2, W('Mas', 'recorde'), 'RECORDE: 2,45 M', 'DESDE 1993', 'acc'),
       (W('Mas', 'recorde'), S['pulga'], 'DE COSTAS', 'NÃO DE PÉ', 'white'),
       (S['pulga'] + 1.2, W('A', 'pulga'), 'PULGA: 1,8 MM', 'SOBE 18 CM', 'acc'),
       (W('A', 'pulga'), S['mola'], 'MAIS DE 100 G', 'EM 1 MILÉSIMO', 'white'),
       (S['mola'] + 1.2, W('E', 'mola'), 'TRAVA, CARREGA', 'E SOLTA', 'acc'),
       (W('Um', 'mola'), S['humano'], 'ESTUDO 2019:', 'GRANDE = MÚSCULO', 'white'),
       (S['humano'] + 1.2, W('Pra', 'humano', 1), '5 M = 3 REMOS', 'SOBE A 36 KM/H', 'acc'),
       (W('Pra', 'humano', 1), S['placar'], 'LUA: GRAVIDADE', '6X MENOR', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'SÓ NO JOGO', 'acc'),
       (S['loop'], W('A', 'loop'), 'TETO BAIXO', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['recorde'], 0.35), (W('Mas', 'recorde'), 0.25), (S['pulga'], 0.4), (W('E', 'mola'), 0.15),
                        (W('trinta', 'humano'), 0.08), (W('Lua', 'humano'), 0.3), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
CROUCH = P(legL=(0.9, 0.12, 1.6), legR=(0.7, 0.12, 1.5), chest=(0.4, 0, 0), armL=(-0.3, 0.3, 0.4), armR=(-0.3, 0.3, 0.4), head=(-0.2, 0, 0), hips_y=-6)
JUMP = P(armL=(2.9, 0.15, 0.2), armR=(0.3, 0.4, 0.8), legL=(0.9, 0.1, 1.4), legR=(0.1, 0.1, 0.3), chest=(-0.05, 0, 0), head=(-0.2, 0, 0))
THUMB = P(armL=(1.3, 0.3, 1.9), armR=(0.2, 0.3, 0.4), chest=(-0.05, 0.1, 0), head=(-0.05, 0.15, 0))
LAYOUT = P(chest=(-0.9, 0, 0), head=(-0.6, 0, 0), legL=(0.3, 0.1, 1.6), legR=(0.3, 0.1, 1.6), armL=(0.2, 0.4, 0.3), armR=(0.2, 0.4, 0.3))
SLING0 = P(armL=(1.5, 0.1, 0.15), armR=(1.4, 0.2, 2.2), chest=(-0.05, 0.3, 0), head=(0, 0.2, 0))
SLING1 = P(armL=(1.5, 0.1, 0.15), armR=(1.0, 0.4, 0.4), chest=(0.05, 0.1, 0), head=(0, 0.2, 0))
DIZZY = P(head=(0.15, 0.2, 0.2), chest=(0.05, 0, 0.12), armL=(0.1, 0.35, 0.3), armR=(0.1, 0.35, 0.3))

def jump_y(u, t0_, up, hang, down, h):
    """altura do pulo: sobe (eout), segura, desce (ein)"""
    k = u - t0_
    if k < 0: return 0
    if k < up: return h * eout(k / up)
    if k < up + hang: return h
    if k < up + hang + down: q = (k - up - hang) / down; return h * (1 - q * q)
    return 0

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_level(room=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'purp'), (150, 'f0'), (205, 'f1')])
    if room: bands(img, [(0, 'deep'), (150, 'purp')])
    for (cx, w_, h_, c) in ((40, 46, 70, 'deep'), (150, 34, 48, 'purp'), (236, 52, 82, 'deep')):   # mesas angulosas
        m = (yy < GROUND) & (yy > GROUND - h_) & (np.abs(xx - cx) < w_ - (GROUND - yy) * 0.35)
        img[m] = K[c] if not room else K['deep']
        img[m & (yy < GROUND - h_ + 3)] = K['mola'] if not room else K['deep']
    for k in range(2):   # faixas de poeira no céu
        if not room: rect(img, 20 + k * 130, 176 + k * 12, 70, 2, K['f1'])
    img[yy >= GROUND] = K['br1']; img[(yy >= GROUND) & (yy < GROUND + 3)] = K['mostarda']
    for y0 in range(GROUND + 9, GROUND + 40, 9): img[(yy == y0)] = K['br0']
    img[yy >= GROUND + 40] = K['br0']
    if room:
        rect(img, 30, 162, 40, 30, K['ink']); rect(img, 32, 164, 36, 26, K['b0'])
        img[np.hypot(xx - 56, yy - 174) < 6] = K['lua']
    return img
def build_track():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'purp'), (150, 'f0'), (200, 'f1')])
    img[(yy > 214) & (yy < 240)] = K['hill2']
    img[yy >= GROUND - 14] = K['terra']
    for y0 in (GROUND - 9, GROUND - 3): img[y0] = K['white']
    img[yy >= GROUND] = K['br1']; img[yy >= GROUND + 40] = K['br0']
    return img
def build_micro():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['ink']
    d = np.hypot(xx - 135, yy - 212)
    img[d < 58] = K['f2']; img[(d < 58) & (yy > 252)] = K['sk1']
    rng = np.random.default_rng(3)
    for k in range(6):   # pelos gigantes como troncos
        x0 = rng.uniform(85, 190); a = rng.uniform(-0.3, 0.3)
        m = (np.abs(xx - x0 - (yy - 210) * a) < 4) & (d < 58); img[m] = K['br1']
        img[m & (np.abs(xx - x0 - (yy - 210) * a + 3) < 1)] = K['br2']
    ring = (d >= 58) & (d < 62); img[ring] = K['st1']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (150, 'b1')])
    rect(img, 60, 160, 150, 50, K['ink']); rect(img, 62, 162, 146, 46, K['hill2'])   # lousa
    img[yy >= GROUND] = K['st0']; img[yy >= GROUND + 4] = K['st1']
    img[(yy >= GROUND + 4) & ((xx // 16 + yy // 8) % 2 == 0)] = K['st0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_city():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (150, 'b3'), (210, 'b4')])
    rng = np.random.default_rng(5); x = 0
    while x < AW:
        w = int(rng.uniform(20, 34)); top = int(rng.uniform(190, 225))
        img[(yy >= top) & (yy < GROUND) & (xx >= x) & (xx < x + w)] = K['st1']
        x += w + 3
    img[yy >= GROUND] = K['st0']; img[(yy >= GROUND + 12) & (yy < GROUND + 14) & ((xx // 10) % 2 == 0)] = K['f2']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_moon():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['ink']
    rng = np.random.default_rng(7)
    for k in range(60): img[int(rng.uniform(0, AH)), int(rng.uniform(0, AW))] = K['white']
    d = np.hypot(xx - 206, yy - 172); img[d < 13] = K['b2']; img[(d < 13) & ((xx - 206) * 0.6 + (yy - 172) < -3)] = K['hill']
    img[yy >= GROUND - 10 + 4 * np.sin(xx * 0.05)] = K['lua']; img[yy >= GROUND + 40] = K['st0']
    for (cx, cy, r) in ((60, GROUND + 14, 9), (190, GROUND + 22, 6), (130, GROUND + 8, 4)):
        img[(np.hypot(xx - cx, (yy - cy) * 2) < r)] = K['st1']
    return img
BG = dict(level=build_level(), room=build_level(True), track=build_track(), micro=build_micro(), lab=build_lab(), city=build_city(), moon=build_moon())
LUGAR = dict(gancho='level', recorde='track', pulga='micro', mola='lab', humano='city', placar='lab', loop='room')

def ambient(img, place, t):
    if place == 'level':
        for k in range(3):
            x = (40 + k * 90 + t * 5) % (AW + 30) - 15
            rect(img, x, 166 + k * 6, 10, 1, K['white'])
    if place == 'micro':
        for k in range(10):
            a = t * 0.3 + k; x = 135 + math.cos(a * 1.3) * 45; y = 212 + math.sin(a) * 40
            rect(img, x, y, 1, 1, K['sk2'])

# ---------------- objetos ----------------
def block(img, x, y, bump=0, w=18):
    """caixote de metal rebitado (cinza-lua com faixa mostarda)"""
    y = y - bump
    rect(img, x - 1, y - 1, w + 2, w + 2, K['ink']); rect(img, x, y, w, w, K['lua'])
    rect(img, x, y, w, 2, K['white']); rect(img, x, y + w - 2, w, 2, K['st2'] if 'st2' in K else K['ink'])
    rect(img, x, y + w // 2 - 2, w, 4, K['mostarda'])
    for (rx, ry) in ((x + 2, y + 3), (x + w - 3, y + 3), (x + 2, y + w - 4), (x + w - 3, y + w - 4)): rect(img, rx, ry, 1, 1, K['ink'])
    return (x - 2, y - 2, x + w + 2, y + w + 2)

def nut(img, x, y, t):
    """porca de parafuso girando"""
    a = t * 10
    pts = [(x + math.cos(a + k * math.pi / 3) * 4 * abs(math.cos(t * 6)) , y + math.sin(a + k * math.pi / 3) * 4) for k in range(6)]
    for p0, p1 in zip(pts, pts[1:] + pts[:1]): line(img, p0[0], p0[1], p1[0], p1[1], K['st2'], 2)
    rect(img, x - 1, y - 1, 2, 2, K['ink'])

def trail(img, pts, col):
    for i, (x, y) in enumerate(pts):
        if i % 2 == 0: rect(img, x, y, 2, 2, col)

def bar_rig(img, x, h, acc):
    """sarrafo com régua vertical: h px acima do chão"""
    for sx in (x - 26, x + 26):
        rect(img, sx - 1, GROUND - h - 6, 3, h + 6, K['ink']); rect(img, sx, GROUND - h - 6, 1, h + 6, K['st2'])
    rect(img, x - 26, GROUND - h - 1, 53, 3, K['ink']); rect(img, x - 26, GROUND - h, 53, 1, K['f2'])
    rect(img, x + 4, GROUND - 14, 46, 14, K['ink']); rect(img, x + 5, GROUND - 13, 44, 12, K['b2'])   # colchão
    return (x - 28, GROUND - h - 7, x + 51, GROUND)

def door(img, x, h):
    rect(img, x - 1, GROUND - h - 1, 30, h + 1, K['ink']); rect(img, x, GROUND - h, 28, h, K['br2'])
    rect(img, x + 3, GROUND - h + 4, 22, h * 0.4, K['br1']); rect(img, x + 3, GROUND - h * 0.5, 22, h * 0.4, K['br1'])
    disc(img, x + 22, GROUND - h * 0.5, 2, K['f2'])
    return (x - 2, GROUND - h - 2, x + 30, GROUND)

def vruler(img, x, y0, y1, acc):
    rect(img, x - 1, y1, 7, y0 - y1, K['ink']); rect(img, x, y1, 5, y0 - y1, K['f2'])
    for y in range(int(y1), int(y0), 10): rect(img, x, y, 3, 1, K['ink'])
    return (x - 2, int(y1) - 1, x + 7, int(y0))

def flea(img, x, y, s, t, crouch=1.0, blur=0):
    """pulga original: corpo em gota marrom-avermelhado, pernas traseiras dobradas em Z"""
    if blur:
        for k in range(4): rect(img, x - 8 * s, y + k * 6 * s, 16 * s, 2, K['br1'])
    disc(img, x, y, 11 * s, K['ink']); disc(img, x, y, 10 * s, K['pulga'])
    disc(img, x + 9 * s, y - 3 * s, 5 * s, K['ink']); disc(img, x + 9 * s, y - 3 * s, 4 * s, K['pulga'])
    disc(img, x - 3 * s, y - 4 * s, 3 * s, K['sk0'])
    rect(img, x + 11 * s, y - 5 * s, 2, 2, K['ink'])
    line(img, x + 12 * s, y - 1 * s, x + 17 * s, y + 6 * s, K['ink'], 1)
    for i in range(2):   # pernas da frente
        line(img, x + (4 - i * 4) * s, y + 8 * s, x + (6 - i * 4) * s, y + 16 * s, K['ink'], max(1, int(2 * s)))
    # perna traseira em Z
    ky = 14 * s * crouch + 4 * s
    a = (x - 6 * s, y + 6 * s); b = (x + 4 * s, y + 6 * s + ky * 0.5); c = (x - 10 * s, y + 6 * s + ky)
    line(img, a[0], a[1], b[0], b[1], K['ink'], max(2, int(3 * s))); line(img, b[0], b[1], c[0], c[1], K['ink'], max(2, int(3 * s)))
    line(img, a[0], a[1], b[0], b[1], K['br1'], 1); line(img, b[0], b[1], c[0], c[1], K['br1'], 1)
    return (int(x - 13 * s), int(y - 12 * s), int(x + 18 * s), int(y + 7 * s + ky))

def spring(img, x0, y0, x1, y1, n, col, w=6):
    for i in range(n * 2):
        a = i / (n * 2); b = (i + 1) / (n * 2)
        pa = (lerp(x0, x1, a) + (w if i % 2 else -w), lerp(y0, y1, a)); pb = (lerp(x0, x1, b) + (-w if i % 2 else w), lerp(y0, y1, b))
        line(img, pa[0], pa[1], pb[0], pb[1], K['ink'], 3); line(img, pa[0], pa[1], pb[0], pb[1], col, 1)

def leg_section(img, x, y, load, open_, t, acc):
    """corte da perna da pulga: trinco, músculo enchendo a mola"""
    rect(img, x - 1, y - 1, 92, 62, K['ink']); rect(img, x, y, 90, 60, K['f2'])
    rect(img, x + 6, y + 8, int(40 * load), 10, K['f0']); rect(img, x + 6, y + 8, 40, 10, K['ink']) if False else None
    rect(img, x + 5, y + 7, 42, 1, K['ink']); rect(img, x + 5, y + 18, 42, 1, K['ink'])
    sx = lerp(60, 40, load) if not open_ else 70
    spring(img, x + 50, y + 36, x + 50 + sx * 0.5, y + 36, 5, K['mola'], 5)
    lx = x + 74
    if not open_:   # trinco fechado
        rect(img, lx, y + 26, 4, 20, K['ink']); rect(img, lx + 1, y + 27, 2, 18, K['st0'])
    else:
        line(img, lx + 2, y + 26, lx + 14, y + 16, K['ink'], 3)
    draw_text(img, 'TRINCO' if not open_ else 'SOLTA!', x + 46, y + 48, K['ink'], 1) if False else None
    return (x - 2, y - 2, x + 92, y + 62)

def slingshot(img, a, b, pull):
    """estilingue de brinquedo: a = mão da frente (forquilha), b = mão de trás (elástico)"""
    fx, fy = a
    line(img, fx, fy, fx, fy - 10, K['br1'], 2); line(img, fx, fy - 8, fx - 4, fy - 14, K['br1'], 2); line(img, fx, fy - 8, fx + 4, fy - 14, K['br1'], 2)
    px_, py_ = b if pull else (fx, fy - 13)
    line(img, fx - 4, fy - 14, px_, py_, K['f0'], 1); line(img, fx + 4, fy - 14, px_, py_, K['f0'], 1)

def kangaroo(img, x, t, bend):
    """canguru estilizado verde-oliva (original) em cima de uma mola gigante que entorta"""
    by = GROUND - 30
    spring(img, x, GROUND, x + 14 * bend, by, 4, K['mola'], 8 - 3 * bend)
    cx, cy = x + 14 * bend, by - 22
    disc(img, cx, cy, 15, K['ink']); disc(img, cx, cy, 14, K['musgo'])
    disc(img, cx + 12, cy - 18, 8, K['ink']); disc(img, cx + 12, cy - 18, 7, K['musgo'])
    for d in (-3, 3): line(img, cx + 10 + d, cy - 24, cx + 8 + d * 2, cy - 36, K['musgo'], 3)
    rect(img, cx + 16, cy - 20, 2, 2, K['ink'])
    line(img, cx - 12, cy + 6, cx - 34, cy + 22, K['ink'], 5); line(img, cx - 12, cy + 6, cx - 33, cy + 21, K['musgo'], 3)   # rabo
    line(img, cx + 8, cy - 4, cx + 16, cy + 4, K['musgo'], 2)
    rect(img, cx - 8, cy + 12, 18, 5, K['ink']); rect(img, cx - 7, cy + 13, 16, 3, K['musgo'])
    return (int(cx - 36), int(cy - 38), int(cx + 22), GROUND)

def size_chart(img, x, y, k, acc):
    """mola x músculo conforme o tamanho: as linhas se cruzam"""
    w, h = 130, 70
    rect(img, x - 1, y - 1, w + 2, h + 2, K['ink']); rect(img, x, y, w, h, K['deep'])
    n = int(w * k)
    for i in range(n):
        q = i / w
        ym = y + h - 8 - (h - 16) * (0.15 + 0.7 * q)        # músculo sobe com o tamanho
        ys = y + h - 8 - (h - 16) * (0.85 - 0.75 * q)       # mola cai
        rect(img, x + i, ym, 2, 2, K['f0']); rect(img, x + i, ys, 2, 2, K['mola'])
    if k > 0.55:
        disc(img, x + w * 0.5, y + h / 2, 4, K['white'])
    draw_text(img, 'MOLA', x + 4, y + 4, K['mola'], 2); draw_text(img, 'MÚSCULO', x + 4, y + h - 18, K['f0'], 2)
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def building(img, x, h):
    rect(img, x - 1, GROUND - h - 1, 52, h + 1, K['ink']); rect(img, x, GROUND - h, 50, h, K['sk1'])
    for fy in (GROUND - h + 8, GROUND - h // 2 + 6):
        for fx in (x + 6, x + 30): rect(img, fx, fy, 14, 16, K['b3']); rect(img, fx, fy, 14, 2, K['ink'])
    rect(img, x, GROUND - h // 2, 50, 2, K['br1'])
    rect(img, x - 3, GROUND - h - 4, 56, 4, K['ink']); rect(img, x - 2, GROUND - h - 3, 54, 2, K['st1'])
    return (x - 4, GROUND - h - 5, x + 53, GROUND)

def speedo(img, cx, cy, v, vmax, acc):
    disc(img, cx, cy, 20, K['ink']); disc(img, cx, cy, 18, K['st2'])
    for k in range(9):
        a = math.pi * 0.8 + k * math.pi * 1.4 / 8
        line(img, cx + math.cos(a) * 13, cy + math.sin(a) * 13, cx + math.cos(a) * 17, cy + math.sin(a) * 17, K['ink'], 1)
    a = math.pi * 0.8 + math.pi * 1.4 * cl(v / vmax)
    line(img, cx, cy, cx + math.cos(a) * 15, cy + math.sin(a) * 15, K['f0'], 2); disc(img, cx, cy, 2, K['ink'])
    return (cx - 21, cy - 21, cx + 21, cy + 21)

def car(img, x, y):
    rect(img, x - 1, y - 11, 40, 9, K['ink']); rect(img, x, y - 10, 38, 7, K['f0'])
    rect(img, x + 8, y - 18, 20, 8, K['ink']); rect(img, x + 9, y - 17, 18, 7, K['b4'])
    for wx in (x + 8, x + 30): disc(img, wx, y - 2, 4, K['ink']); disc(img, wx, y - 2, 2, K['st1'])

def bolt_star(img, x, y, t, k):
    """estrelinhas em forma de parafuso girando em volta da cabeça"""
    for j in range(3):
        a = t * 5 + j * math.tau / 3
        px_, py_ = x + math.cos(a) * 12, y + math.sin(a) * 4
        disc(img, px_, py_, 2.5, K['st2'], K['ink']); rect(img, px_ - 1, py_, 3, 1, K['ink'])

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
        tSu = W('Subir', 'gancho') - t0; tCa = W('cabeçada', 'gancho') - t0; tCai = W('cair', 'gancho') - t0; tIn = W('inteiro', 'gancho') - t0
        tO = W('O', 'gancho') - t0; tT = W('testar', 'gancho') - t0
        BX = 150; BY = 154
        occ.append(block(img, 60, 196)); occ.append(block(img, 196, 196))
        hit = tCa
        bump = 3 if 0 < u - hit < 0.12 else 0
        occ.append(block(img, BX - 9, BY, bump))
        H = 262 - (BY + 18) - 30   # a cabeça encosta embaixo do bloco
        if u < tSu - 0.5:   # corre e para
            x = lerp(40, BX, ease(cl(u / (tSu - 0.6)))); pose = pose_for('walk', u * 1.6, t)
            h = 0
        elif u < tSu:
            x = BX; pose = E.keyp([(0, IDLE), (0.3, CROUCH), (99, CROUCH)], u - (tSu - 0.5)); h = 0
        else:
            x = BX
            h = jump_y(u, tSu, 0.45, 0.25, 0.5, H * 0.7)   # primeiro pulo: mostra a altura
            if u > tCa - 0.45: h = jump_y(u, tCa - 0.45, 0.45, tCai - tCa + 0.1, tIn - tCai - 0.15, H)
            if u > tSu + 1.2 and u < tCa - 0.45: h = 0
            pose = JUMP if h > 2 else (CROUCH if (tSu + 1.2 < u < tCa - 0.45) else IDLE)
            if u > tIn - 0.05:
                pose = E.keyp([(0, CROUCH), (0.2, IDLE), (0.5, THUMB), (99, THUMB)], u - tIn + 0.05)
                if u > tIn + 0.5: pose = breathe(THUMB, t)
        sq = 0.85 if (tIn - 0.05 < u < tIn + 0.15) else 1.0
        inf, bb = put(img, heroi, pose, x, ground=GROUND - h, scale=0.36, sq=sq); occ.append(bb)
        if u > tSu and h > 2:   # rastro pontilhado do arco
            pts = [(x + 2, GROUND - jump_y(uu, tSu, 0.45, 0.25, 0.5, H * 0.7) - 20) for uu in np.linspace(tSu, min(u, tSu + 1.2), 12)]
            trail(img, pts, K['white'])
        if hit < u < hit + 1.6:   # a porca cai girando
            k = u - hit; nut(img, BX + 14 + 10 * k, BY + 10 + 40 * k * k - 30 * k, t)
        if 0 < u - hit < 0.1: shake = 2
        if u > tT:
            s = 'O PULO'; w_ = tw(s, 3) + 14
            rect(img, 135 - w_ // 2 - 2, 214, w_ + 4, 30, K['f0']); rect(img, 135 - w_ // 2, 216, w_, 26, K['f2'])
            draw_text(img, s, 135 - tw(s, 3) // 2, 220, K['f0'], 3)
            occ.append((135 - w_ // 2 - 3, 213, 135 + w_ // 2 + 3, 245))
            if u - tT < 0.15: shake = 2
    elif cena == 'recorde':
        tN = W('noventa', 'recorde') - t0; tE = W('É', 'recorde') - t0; tPo = W('porta', 'recorde') - t0; tMa = W('Mas', 'recorde') - t0
        tDe = W('deitado', 'recorde') - t0; tCa = W('cabeça', 'recorde') - t0
        M = 40   # 1 m = 40 px
        BH = int(2.45 * M)
        occ.append(bar_rig(img, 150, BH, acc))
        occ.append(vruler(img, 112, GROUND, GROUND - 100, acc))
        if u < tE or u > tMa:   # o atleta passa de costas por cima do sarrafo
            cyc = 2.4; k = ((u - (0 if u < tE else tMa)) % cyc) / cyc
            if k < 0.75:
                q = k / 0.75
                ax = lerp(90, 210, q); ah = math.sin(q * math.pi) * (BH + 4)
                inf2, bb2 = put(img, atleta, LAYOUT, ax, ground=GROUND - ah + 30 * math.sin(q * math.pi), scale=0.55, rot=1 if 0.25 < q < 0.75 else 0, shadow=False)
                occ.append(bb2)
        else:   # porta de 2,10 m ao lado do sarrafo de 2,45 m
            k = ease(cl((u - tPo + 0.4) / 0.8))
            occ.append(door(img, 192, int(2.1 * M * k) + 1))
            if k >= 1: occ.append(panel(img, 'PORTA 2,1 M', 120, 160, acc))
        if u > tN:
            occ.append(panel(img, '2,45 M', 54, GROUND - BH - 10, acc))
            if u - tN < 0.12: shake = 1
        inf, bb = put(img, heroi, react(u, t, [tN + 0.2, tPo]) if u < tCa else pose_for('shrug', u, t), 60, scale=0.6); occ.append(bb)
    elif cena == 'pulga':
        tSa = W('sai', 'pulga') - t0; tDz = W('dezoito', 'pulga') - t0; tCe = W('cem', 'pulga') - t0; tA = W('A', 'pulga') - t0
        tCe2 = W('cem', 'pulga', 1) - t0; tMi = W('milésimo', 'pulga') - t0
        if u < tCe:   # o pulo da pulga
            k = (u - tSa) if u > tSa else -1
            if k < 0: fy = 250; cr = 1.0; blur = 0
            else:
                ph = k % 2.4
                hh = jump_y(ph, 0.0, 0.18, 0.3, 0.5, 46)
                fy = 250 - hh; cr = 0.2 if hh > 1 else (1.0 if ph > 1.6 else lerp(0.2, 1.0, cl((ph - 1.0) / 0.6))); blur = 0.02 < ph < 0.1
            occ.append(flea(img, 128, fy - 20, 1.0, t, cr, blur))
            occ.append(panel(img, '1,8 MM', 56, 246, acc))
            if u > tDz: occ.append(panel(img, '18 CM', 178, 196, acc))
        else:   # corpo: 1 bloquinho; pulo: 100
            n = int(cl((u - tCe) / 1.0) * 100)
            rect(img, 70, 240, 6, 6, K['pulga'])
            for i in range(n):
                c, r_ = i % 10, i // 10
                rect(img, 102 + c * 7, 250 - r_ * 7, 6, 6, acc)
            occ.append((66, 180, 174, 258))
            if n >= 100: occ.append(panel(img, '100 X', 180, 222, acc))
            if u > tCe2:   # medidor de G pisca vermelho
                on = int(t * 6) % 2
                occ.append(panel(img, '+100 G', 180, 196, K['f0'] if on else K['white']))
            occ.append(flea(img, 88, 236, 0.6, t, 1.0))
    elif cena == 'mola':
        tTr = W('trava', 'mola') - t0; tCar = W('carrega', 'mola') - t0; tVe = W('vez', 'mola') - t0; tEs = W('estilingue', 'mola') - t0
        tE = W('E', 'mola') - t0; tNa = W('Não', 'mola') - t0; tUm = W('Um', 'mola') - t0; tAc = W('acima', 'mola') - t0
        if u < tE:
            load = ease(cl((u - tCar) / (tVe - tCar))) if u > tCar else 0
            opened = u > tVe
            occ.append(leg_section(img, 120, 166, load if not opened else 0, opened, t, acc))
            if tVe < u < tVe + 0.07: flash = 1
            if opened:
                k = u - tVe; flea(img, 165 + 40 * k, 160 - 60 * k + 80 * k * k, 0.5, t, 0.2) if k < 0.8 else None
            sl = u > tEs - 0.8
            pose = (SLING0 if u < tEs else SLING1) if sl else pose_for('look', u, t)
            inf, bb = put(img, heroi, pose, 70, scale=0.7); occ.append(bb)
            if sl: slingshot(img, J(inf, 'wrL'), J(inf, 'wrR'), u < tEs)
        elif u < tUm:   # o canguru e a mola gigante que entorta
            bend = ease(cl((u - tNa) / 0.6)) if u > tNa else 0.15 * math.sin(t * 4)
            occ.append(kangaroo(img, 170, t, bend))
            inf, bb = put(img, heroi, pose_for('look', u, t) if u < tNa else pose_for('shrug', u, t), 64, scale=0.7); occ.append(bb)
            if u > tNa: wmood = 'squint'
        else:   # gráfico: as linhas se cruzam
            occ.append(size_chart(img, 98, 172, ease(cl((u - tAc + 0.4) / 1.4)), acc))
            inf, bb = put(img, heroi, react(u, t, [tAc + 1.0]), 54, scale=0.7); occ.append(bb)
    elif cena == 'humano':
        tSu = W('subir', 'humano') - t0; tTr = W('trinta', 'humano') - t0; tEc = W('E', 'humano', 1) - t0; tCh = W('chega', 'humano') - t0
        tCa = W('carro', 'humano') - t0; tPr = W('Pra', 'humano', 1) - t0; tLu = W('Lua', 'humano') - t0; tSe = W('seis', 'humano') - t0
        if u < tPr:
            H5 = 84
            occ.append(building(img, 160, H5))
            for k in range(3):   # 3 Remos de altura
                rect(img, 214, GROUND - (k + 1) * 28, 8, 1, K['white'])
            occ.append(panel(img, '5 M', 222 - 2, GROUND - H5 - 10, acc)) if False else None
            occ.append(vruler(img, 150, GROUND, GROUND - H5, acc))
            # sobe direto (sai a 36 km/h) e cai dos 5 m
            hh = 0
            if u > tSu: hh = H5 * eout(cl((u - tSu) / 0.9)) if u < tEc else H5 * (1 - ein_(cl((u - tEc) / 0.9)))
            pose = JUMP if hh > 3 else (CROUCH if tEc + 0.9 < u < tEc + 1.2 else pose_for('look', u, t))
            inf, bb = put(img, heroi, pose, 126, ground=GROUND - hh, scale=0.31); occ.append(bb)
            if u > tTr - 0.1:
                if u < tEc: v = 36 * ease(cl((u - tTr) / 0.8))
                else: v = 36 * ease(cl((u - tCh) / 0.6)) if u > tCh else 0
                occ.append(speedo(img, 72, 196, v, 40, acc))
                if v > 35: occ.append(panel(img, '36 KM/H', 44, 222, acc))
            if u > tCa - 0.5:   # carro passando ao fundo
                k = (u - tCa + 0.5) / 2.0; car(img, lerp(-40, 290, k), GROUND - 2)
            if u > tCh: wmood = 'squint'
        else:   # Lua: capacete de vidro, pulo lento 6x mais alto
            img[:] = np.roll(BG['moon'], int(round(2 * math.sin(t * 0.4))), 1)
            k = u - tSe
            hh = 0
            if k > -1.6:
                ph = (u - (tSe - 1.6)) % 3.4
                hh = 66 * math.sin(cl(ph / 3.0) * math.pi)
            pose = JUMP if hh > 3 else breathe(IDLE, t)
            inf, bb = put(img, heroi_lua, pose, 110, ground=GROUND - 6 - hh, scale=0.34); occ.append(bb)
            occ.append(vruler(img, 150, GROUND - 6, GROUND - 80, acc))
            if u > tSe: occ.append(panel(img, '6X', 160, 200, acc))
            wmood = 'wow'
    elif cena == 'placar':
        ts = [W('pular', 'placar'), W('Mola', 'placar'), W('Cair', 'placar')]
        inf, bb = put(img, heroi, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 34, scale=0.75); occ.append(bb)
        items = [('PULO 3X ALTURA', 'meio'), ('MOLA NA PERNA', 'meio'), ('CAIR DE 5 M', 'x')]
        rect(img, 56, 160, 184, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 75, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 65, y + 6, K['hill'])
                    elif who == 'meio': icon_meio(img, 65, y + 6, K['f2'])
                    else: icon_x(img, 65, y + 6, K['f0'])
        occ.append((54, 158, 240, 228))
        if t > W('Veredito', 'placar'): occ.append(block(img, 200, 236, int(2 * abs(math.sin(t * 3)))))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tPu = W('Pulou', 'loop') - t0; tTe = W('teto', 'loop') - t0; tA = W('A', 'loop') - t0
        CEIL = 178
        rect(img, 0, CEIL - 6, AW, 8, K['ink']); rect(img, 0, CEIL - 5, AW, 5, K['st0'])
        img[150:CEIL - 6] = (img[150:CEIL - 6] * 0.5).astype(np.uint8)
        occ.append(block(img, 150, CEIL - 26))   # o bloco, acima do teto
        occ.append((0, CEIL - 8, AW, CEIL + 2))
        H = GROUND - CEIL - 54
        hh = 0
        if u > tPu: hh = jump_y(u, tPu + 0.3, 0.35, tTe - tPu - 0.65 if tTe - tPu > 0.7 else 0.05, 0.4, H)
        if u < tPu + 0.3: pose = pose_for('look', u, t) if u < tPu else CROUCH
        elif hh > 2: pose = JUMP
        elif u < tA: pose = breathe(DIZZY, t); pose['head'] = (0.15, 0.2 + 0.25 * math.sin(t * 4), 0.2)
        else: pose = pose_for('lookup', u, t); pose['head'] = (-0.2, -0.5, 0)
        inf, bb = put(img, heroi, pose, 156, ground=GROUND - hh, scale=0.55); occ.append(bb)
        if u > tTe and u < tA + 1.0:
            hx_, hy_ = J(inf, 'head'); bolt_star(img, hx_, hy_ - 12, t, 1)
            wmood = 'squint'
        if abs(u - tTe) < 0.1: shake = 2
        if u > tA:   # olha pra Lua pela janela
            r = 8 + 2 * math.sin(t * 3)
            for a in np.linspace(0, math.tau, 30): rect(img, 56 + math.cos(a) * r, 174 + math.sin(a) * r, 1, 1, K['f2'])
            wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

def ein_(u): return u * u

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
