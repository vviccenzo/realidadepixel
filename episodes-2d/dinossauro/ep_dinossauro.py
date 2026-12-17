"""Dinossauro pelo DNA? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: colete cáqui de campo, chapéu verde-oliva de abas largas e lanterna de cabeça.
Dinossauro original (terópode magro, verde-musgo com listras de ferrugem e penugem); sem portão de madeira com tochas,
sem letreiro famoso, sem crânio escuro com chifres.
python3 ep_dinossauro.py --frames 1,9.5   |   python3 ep_dinossauro.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, eout, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import J, seg, darken, panel, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('moss0', '#2e4a2a'), ('moss1', '#4e7a3a'), ('moss2', '#7ea852'), ('khaki', '#a89060'), ('olive', '#5a6a34'), ('snow', '#e6eef6')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('caqui', ['#46282e', '#6a4232', '#a89060', '#e8c27e'])
aliens._m('oliva', ['#160c1c', '#2e4a2a', '#5a6a34', '#7ea852'])
aliens._m('lanterna', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
import rig
from rig import V, sd_box, sd_ell, sd_capsule

def explorador(P):
    """o Remo explorador: colete cáqui com bolsos, chapéu de abas largas e lanterna de cabeça"""
    out, J_ = remo(P)
    hc, Rh, Rch, ch = J_['head'], J_['Rhd'], J_['Rch'], J_['chest']
    ex = [('caqui', lambda p, c=ch + Rch @ V(0, -1.0, 0.2): sd_box(p, c, (13.0, 10.2, 7.5), 5.6, Rch))]
    for (x, y) in ((-6.0, 2.5), (6.0, 2.5), (-6.0, -6.0), (6.0, -6.0)):   # bolsos
        ex.append(('caqui', lambda p, c=ch + Rch @ V(x, y, 7.6): sd_box(p, c, (3.0, 2.6, 0.9), 0.6, Rch)))
    ex.append(('oliva', lambda p, c=hc + Rh @ V(0, 6.6, -0.6): sd_ell(p, c, V(12.5, 1.0, 12.0), Rh)))   # aba
    ex.append(('oliva', lambda p, c=hc + Rh @ V(0, 9.0, -1.0): sd_ell(p, c, V(7.6, 4.4, 7.8), Rh)))     # copa
    ex.append(('caqui', lambda p, c=hc + Rh @ V(0, 7.6, -1.0): sd_ell(p, c, V(7.9, 1.0, 8.1), Rh)))     # fita
    ex.append(('lanterna', lambda p, c=hc + Rh @ V(0, 7.8, 7.2): sd_box(p, c, (1.6, 1.2, 1.0), 0.4, Rh)))
    return out + ex, J_

ACCS = dict(hook='#f2a83b', ch1='#5fd068', ch2='#e85a9b', ch3='#4cc9e8', ch4='#a77be8', score='#f2a83b', joke='#f2a83b')
CH = dict(gancho='hook', dna='ch1', prazo='ch2', lobo='ch3', galinha='ch4', placar='score', loop='joke')
LUGAR = dict(gancho='jungle', dna='dig', prazo='museum', lobo='snow', galinha='lab', placar='jungled', loop='kitchen')
S = ST
SEALS = {S['dna']: '1 DNA', S['prazo']: '2 PRAZO', S['lobo']: '3 LOBO', S['galinha']: '4 GALINHA'}
LAB = [(0.0, W('O', 'gancho', 1) - 0.1, 'DINOSSAURO', 'PELO DNA?', 'white'),
       (W('O', 'gancho', 1) - 0.1, S['dna'], 'COBAIA: REMO', None, 'acc'),
       (S['dna'] + 1.2, W('É', 'dna'), 'A CADA 521 ANOS', 'METADE SOME', 'acc'),
       (W('É', 'dna'), S['prazo'], 'METADE DA', 'METADE...', 'white'),
       (S['prazo'] + 1.2, W('E', 'prazo'), 'LIMITE:', '6,8 MILHÕES', 'acc'),
       (W('E', 'prazo'), S['lobo'], 'DINOSSAUROS:', '66 MILHÕES', 'white'),
       (W('edições', 'lobo') - 0.2, W('Mas', 'lobo'), '20 EDIÇÕES', '14 GENES', 'acc'),
       (W('Mas', 'lobo'), S['galinha'], 'É LOBO-CINZENTO', 'EDITADO', 'white'),
       (S['galinha'] + 1.2, W('Em', 'galinha'), 'AVES SÃO', 'DINOSSAUROS', 'acc'),
       (W('Em', 'galinha'), S['placar'], '2015: FOCINHO', 'NO EMBRIÃO', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'PARQUE DE CÓPIAS', 'acc'),
       (S['loop'], W('A', 'loop'), 'OSSO DE DINO?', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['dna'], 0.4), (W('seis', 'prazo'), 0.05), (S['lobo'], 0.25), (S['galinha'], 0.15), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
BRUSH = P(armL=(1.0, 0.1, 0.9), armR=(0.8, 0.2, 0.6), chest=(0.4, 0.1, 0), head=(0.35, 0.1, 0), legL=(0.3, 0.15, 0.4), legR=(-0.15, 0.15, 0.35))

# ---------------- desenho base ----------------
def ell(img, cx, cy, rx, ry, col, ol=None, ang=0.0):
    x0, x1 = int(max(0, cx - max(rx, ry) - 2)), int(min(AW, cx + max(rx, ry) + 3))
    y0, y1 = int(max(0, cy - max(rx, ry) - 2)), int(min(AH, cy + max(rx, ry) + 3))
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1]
    c, s = math.cos(ang), math.sin(ang)
    dx, dy = X + 0.5 - cx, Y + 0.5 - cy
    u, v = dx * c + dy * s, -dx * s + dy * c
    if ol is not None:
        m2 = (u / (rx + 1)) ** 2 + (v / (ry + 1)) ** 2 <= 1
        img[y0:y1, x0:x1][m2] = ol
    m = (u / max(rx, 0.5)) ** 2 + (v / max(ry, 0.5)) ** 2 <= 1
    img[y0:y1, x0:x1][m] = col

def dino(img, x, gy, t, s=1.0, ph=0.0, roar=0.0, faded=False, flip=False):
    """terópode original virado pra esquerda: magro, verde-musgo, listras de ferrugem, penugem curta, olho laranja"""
    c0, c1, c2 = (K['moss0'], K['moss1'], K['moss2']) if not faded else (K['deep'], K['purp'], K['haze'])
    rs, ol = (K['br2'] if not faded else K['haze']), K['ink']
    f = -1 if flip else 1
    X = lambda dx: x + f * dx * s
    Y = lambda dy: gy - dy * s
    bob = 1.5 * math.sin(ph * math.tau * 2) * s
    # pernas (atrás e da frente)
    for k, sh in ((0, 0.5), (1, 0.0)):
        a = math.sin((ph + sh) * math.tau) * 0.5
        hip = (X(10), Y(38) + bob); knee = (X(10 + 10 * math.sin(a + 0.4)), Y(22) + bob)
        ank = (X(16 + 14 * math.sin(a)), Y(5 + 3 * max(0, math.cos((ph + sh) * math.tau))))
        col = c0 if k == 0 else c1
        line(img, *hip, *knee, ol, int(9 * s) + 2); line(img, *knee, *ank, ol, int(5 * s) + 2)
        line(img, *hip, *knee, col, int(9 * s)); line(img, *knee, *ank, col, int(5 * s))
        line(img, ank[0], ank[1], ank[0] - f * 8 * s, gy - 1, ol, 3); line(img, ank[0], ank[1], ank[0] - f * 8 * s, gy - 1, rs, 1)
    # cauda
    for i in range(14):
        k = i / 13; r = (9 - 7 * k) * s
        disc(img, X(26 + 52 * k), Y(42 + 6 * k) + bob + 4 * s * math.sin(t * 2 + k * 3) * k, r + 1, ol)
    for i in range(14):
        k = i / 13; r = (9 - 7 * k) * s
        disc(img, X(26 + 52 * k), Y(42 + 6 * k) + bob + 4 * s * math.sin(t * 2 + k * 3) * k, r, c1 if i % 3 else c0)
    # corpo
    ell(img, X(6), Y(42) + bob, 24 * s, 14 * s, c1, ol); ell(img, X(4), Y(36) + bob, 18 * s, 7 * s, c2)
    for i in range(5): line(img, X(-6 + i * 8), Y(54) + bob, X(-3 + i * 8), Y(47) + bob, rs, 2)   # listras nas costas
    # pescoço e cabeça
    hx_, hy_ = X(-30), Y(66) + bob - 2 * roar * s
    for i in range(6):
        k = i / 5; disc(img, lerp(X(-12), hx_ + f * 6 * s, k), lerp(Y(50) + bob, hy_ + 4 * s, k), (8 - 2 * k) * s + 1, ol)
    for i in range(6):
        k = i / 5; disc(img, lerp(X(-12), hx_ + f * 6 * s, k), lerp(Y(50) + bob, hy_ + 4 * s, k), (8 - 2 * k) * s, c1)
        if i % 2: rect(img, lerp(X(-12), hx_, k) + f * 3 * s, lerp(Y(50), hy_, k) - 6 * s + bob, 2, 1, c2)   # penugem
    jaw = roar * 0.5
    ell(img, hx_ - f * 6 * s, hy_ + 4 * s + 4 * jaw * s, 10 * s, 3.5 * s, c0, ol, ang=f * jaw)   # mandíbula
    ell(img, hx_ - f * 2 * s, hy_, 12 * s, 6.5 * s, c1, ol)
    ell(img, hx_ - f * 8 * s, hy_ + 1 * s, 7 * s, 4 * s, c1)
    if roar > 0.2:
        for k in range(4): rect(img, hx_ - f * (12 - k * 4) * s, hy_ + 4 * s, 1, 2, K['white'])
    rect(img, hx_ + f * 2 * s - 1, hy_ - 3 * s, 3, 3, ol); rect(img, hx_ + f * 2 * s, hy_ - 2 * s, 2, 2, K['f1'] if not faded else K['haze'])
    # braço curto com penas
    line(img, X(-12), Y(42) + bob, X(-20), Y(34) + bob, ol, 4); line(img, X(-12), Y(42) + bob, X(-20), Y(34) + bob, c2, 2)
    rect(img, X(-18), Y(38) + bob, 2, 3, c2)
    return (int(min(X(-46), X(80))), int(Y(76) + bob - 2 * roar * s), int(max(X(-46), X(80))), gy)

def helix(img, cx, y0, y1, t, n=12, keep=1.0, col=None, fall=0.0, seed=0, amp=10):
    """dupla hélice; keep = fração dos degraus que ficam, o resto cai como confete"""
    col = col if col is not None else K['f2']
    rng = np.random.default_rng(seed)
    gone = rng.permutation(n)[:int(round(n * (1 - keep)))]
    for i in range(n):
        y = lerp(y0, y1, i / max(1, n - 1)); a = t * 2 + i * 0.6
        xa, xb = cx + math.sin(a) * amp, cx - math.sin(a) * amp
        if i in gone:
            if fall > 0:
                dy = fall * 60 * (0.6 + 0.4 * ((i * 7) % 5) / 5); dx = math.sin(i * 3 + fall * 6) * 8
                if fall < 1.2: rect(img, (xa + xb) / 2 + dx, y + dy, 3, 2, K['white'] if i % 2 else col)
            continue
        line(img, xa, y, xb, y, K['b3'] if i % 2 else K['g1'] if 'g1' in K else K['b3'], 1)
        rect(img, xa - 1, y - 1, 3, 3, col); rect(img, xb - 1, y - 1, 3, 3, K['b4'])
    return (int(cx - amp - 3), int(y0 - 3), int(cx + amp + 4), int(y1 + 3))

def bone(img, x, y, L=34, ang=0.0, col=None):
    col = col if col is not None else K['white']
    dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
    line(img, x - dx, y - dy, x + dx, y + dy, K['ink'], 7); line(img, x - dx, y - dy, x + dx, y + dy, col, 5)
    for sx in (-1, 1):
        for o in (-3, 3):
            disc(img, x + sx * dx - math.sin(ang) * o, y + sx * dy + math.cos(ang) * o, 4.5, K['ink'])
    for sx in (-1, 1):
        for o in (-3, 3):
            disc(img, x + sx * dx - math.sin(ang) * o, y + sx * dy + math.cos(ang) * o, 3.5, col)
    line(img, x - dx * 0.7, y - dy * 0.7 - 1, x + dx * 0.7, y + dy * 0.7 - 1, K['st2'] if col is K['white'] else col, 1)
    return (int(x - abs(dx) - 7), int(y - abs(dy) - 7), int(x + abs(dx) + 7), int(y + abs(dy) + 7))

def gate(img, cx, op, t):
    """arco de metal verde com placa em branco e lâmpadas âmbar; op = abertura"""
    top = 168; w = 116
    for sx in (-1, 1):
        rect(img, cx + sx * w / 2 - 4, top, 8, GROUND - top, K['ink']); rect(img, cx + sx * w / 2 - 3, top, 6, GROUND - top, K['moss1'])
    rect(img, cx - w / 2 - 6, top - 2, w + 12, 8, K['ink']); rect(img, cx - w / 2 - 5, top - 1, w + 10, 6, K['moss1'])
    rect(img, cx - 28, top + 7, 56, 14, K['ink']); rect(img, cx - 27, top + 8, 54, 12, K['white'])   # placa em branco
    for k in range(7):
        on = int(t * 3 + k) % 2
        disc(img, cx - w / 2 + 4 + k * (w - 8) / 6, top + 2, 2, K['f2'] if on else K['f1'])
    leaf = (w / 2 - 6) * (1 - op)
    for sx in (-1, 1):   # folhas do portão (grade)
        xa = cx + sx * (w / 2 - 3); xb = xa - sx * leaf
        x0, x1 = min(xa, xb), max(xa, xb)
        if x1 - x0 < 2: continue
        rect(img, x0, top + 26, x1 - x0, 3, K['moss0']); rect(img, x0, GROUND - 10, x1 - x0, 3, K['moss0'])
        for gx_ in np.arange(x0, x1, 6): rect(img, gx_, top + 26, 2, GROUND - top - 26, K['moss0'])
    return (int(cx - w / 2 - 6), top - 4, int(cx + w / 2 + 6), GROUND)

def books(img, x, y_base, h, t, acc):
    """pilha de livros/páginas com altura h"""
    cols = [K['f0'], K['b2'], K['moss1'], K['f1'], K['purp']]
    n = max(1, int(h / 6)); y = y_base
    for i in range(n):
        hh = min(6, h - i * 6)
        if hh <= 0: break
        y -= hh
        rect(img, x - 1, y - 1, 52, hh + 1, K['ink']); rect(img, x, y, 50, hh - 1, cols[i % 5]); rect(img, x + 46, y, 3, hh - 1, K['white'])
    return (x - 2, int(y - 2), x + 52, y_base)

def pages_fly(img, x, y, k, seed):
    if k <= 0 or k > 1.2: return
    rng = np.random.default_rng(seed)
    for i in range(14):
        vx, vy = rng.uniform(-60, 80), rng.uniform(-90, -30)
        px_, py = x + vx * k, y + vy * k + 70 * k * k
        if py < 152: continue
        rect(img, px_, py, 4, 3, K['white']); rect(img, px_, py + 2, 4, 1, K['st1'])

def pup(img, x, gy, t, s=1.0, ph=0.0, flip=False, col=None, ghost=False):
    """filhote de lobo branco-creme"""
    f = -1 if flip else 1; c = col if col is not None else K['snow']; c2 = K['st2']; ol = K['ink'] if not ghost else None
    bob = abs(math.sin(ph * math.tau)) * 2 * s
    def E_(cx, cy, rx, ry, cc):
        if ghost:
            for a in range(0, 360, 15): rect(img, cx + math.cos(math.radians(a)) * rx, cy + math.sin(math.radians(a)) * ry, 1, 1, K['haze'])
        else: ell(img, cx, cy, rx, ry, cc, ol)
    for k in range(4):   # patas
        lx = x + f * (-9 + k * 6) * s; a = math.sin(ph * math.tau + k * 1.5) * 3 * s
        if not ghost: line(img, lx, gy - 8 * s - bob, lx + a, gy - 1, ol, int(4 * s) + 1); line(img, lx, gy - 8 * s - bob, lx + a, gy - 1, c2, int(3 * s))
        else: line(img, lx, gy - 8 * s, lx + a, gy - 1, K['haze'], 1)
    tl = math.sin(t * 8) * 4 * s
    if not ghost: line(img, x - f * 12 * s, gy - 14 * s - bob, x - f * 20 * s, gy - 18 * s - bob + tl, ol, int(5 * s)); line(img, x - f * 12 * s, gy - 14 * s - bob, x - f * 20 * s, gy - 18 * s - bob + tl, c, int(3 * s))
    E_(x, gy - 13 * s - bob, 13 * s, 7 * s, c)
    hx_, hy_ = x + f * 13 * s, gy - 20 * s - bob
    E_(hx_, hy_, 7 * s, 6 * s, c)
    E_(hx_ + f * 6 * s, hy_ + 2 * s, 4 * s, 2.5 * s, c)
    for e in (-3, 2):   # orelhas
        if ghost: rect(img, hx_ + f * e * s, hy_ - 9 * s, 1, 1, K['haze'])
        else: line(img, hx_ + f * e * s, hy_ - 4 * s, hx_ + f * (e - 1) * s, hy_ - 10 * s, ol, int(3 * s) + 1); line(img, hx_ + f * e * s, hy_ - 4 * s, hx_ + f * (e - 1) * s, hy_ - 9 * s, c, int(2 * s))
    if not ghost:
        rect(img, hx_ + f * 3 * s, hy_ - 1, 2, 2, ol); rect(img, hx_ + f * 10 * s, hy_ + 1 * s, 2, 2, ol)
    return (int(x - 22 * s), int(hy_ - 11 * s), int(x + 22 * s), gy)

def chicken(img, x, gy, t, s=1.0):
    """galinha branca: crista vermelha, bico amarelo"""
    ol = K['ink']; peck = max(0, math.sin(t * 3)) ** 8 * 4
    for k in (-3, 3): line(img, x + k * s, gy - 10 * s, x + k * s, gy - 1, K['f2'], 2)
    ell(img, x + 8 * s, gy - 22 * s, 7 * s, 9 * s, K['white'], ol, ang=0.5)   # cauda
    ell(img, x, gy - 18 * s, 13 * s, 10 * s, K['white'], ol); ell(img, x + 2 * s, gy - 18 * s, 7 * s, 5 * s, K['st2'])
    hx_, hy_ = x - 11 * s, gy - 30 * s + peck
    disc(img, hx_, hy_, 6 * s + 1, ol); disc(img, hx_, hy_, 6 * s, K['white'])
    for k in range(3): disc(img, hx_ - 2 * s + k * 2.5 * s, hy_ - 6 * s, 2 * s, K['f0'])
    line(img, hx_ - 6 * s, hy_, hx_ - 11 * s, hy_ + 1 * s, K['f2'], 3); disc(img, hx_ - 4 * s, hy_ + 5 * s, 2 * s, K['f0'])
    rect(img, hx_ - 2 * s, hy_ - 2 * s, 2, 2, ol)
    return (int(x - 24 * s), int(hy_ - 10 * s), int(x + 18 * s), gy)

def key_icon(img, x, y, locked, sc=2):
    """chave (a proteína) que leva um cadeado; desenhada pequena e ampliada sc vezes"""
    g = np.zeros((40, 40, 3), np.uint8); m0 = g.copy()
    def draw(c):
        cx, cy = 8, 22
        disc(c, cx, cy, 6, K['ink']); disc(c, cx, cy, 5, K['f2']); disc(c, cx, cy, 2, K['ink'])
        rect(c, cx + 5, cy - 1, 14, 3, K['f2']); rect(c, cx + 14, cy + 2, 2, 4, K['f2']); rect(c, cx + 18, cy + 2, 2, 4, K['f2'])
        if locked > 0:
            k = eout(cl(locked / 0.3)); py = cy - 10 * (1 - k)
            rect(c, cx + 2, py - 2, 14, 12, K['ink']); rect(c, cx + 3, py - 1, 12, 10, K['st1'])
            line(c, cx + 5, py - 2, cx + 5, py - 7, K['st1'], 2); line(c, cx + 13, py - 2, cx + 13, py - 7, K['st1'], 2); line(c, cx + 5, py - 7, cx + 13, py - 7, K['st1'], 2)
            rect(c, cx + 8, py + 2, 2, 4, K['ink'])
    g[:] = 1; draw(g)
    big = np.repeat(np.repeat(g, sc, 0), sc, 1); msk = ~(big == 1).all(2)
    X0, Y0 = int(x - 8 * sc), int(y - 22 * sc)
    h, w = big.shape[:2]
    ys, xs = np.nonzero(msk)
    ok = (ys + Y0 >= 0) & (ys + Y0 < AH) & (xs + X0 >= 0) & (xs + X0 < AW)
    img[ys[ok] + Y0, xs[ok] + X0] = big[ys[ok], xs[ok]]
    return (X0 + int(xs.min()), Y0 + int(ys.min()), X0 + int(xs.max()) + 1, Y0 + int(ys.max()) + 1)

def egg_xray(img, cx, cy, t, snout, alpha, acc):
    """ovo em raio X com o embrião: bico pontudo (snout 0) vira focinho arredondado (1)"""
    if alpha <= 0: return None
    c1, c2, c3 = (K['b0'], K['b3'], K['b4']) if alpha > 0.5 else (K['deep'], K['purp'], K['haze'])
    ell(img, cx, cy, 30, 38, c1, c2)
    ell(img, cx + 4, cy + 8, 14, 12, c3)                   # corpinho enrolado
    disc(img, cx - 6, cy - 10, 9, c3); disc(img, cx - 4, cy - 12, 2, K['ink'])   # cabeça e olho
    L = lerp(13, 6, snout); W_ = lerp(2, 5, snout)
    ell(img, cx - 14 - L / 2, cy - 7, L / 2 + 2, W_, c3)   # bico/focinho
    if snout > 0.5: disc(img, cx - 15 - L, cy - 7, W_, c3)
    sc = (t * 0.7) % 1.0
    if alpha > 0.5: rect(img, cx - 30, cy - 38 + sc * 76, 60, 1, acc)
    return (cx - 32, cy - 40, cx + 32, cy + 40)

def stamp(img, s, x, y, col, k):
    if k <= 0: return None
    w = tw(s, 2) + 12; h = 22; off = int(6 * (1 - eout(cl(k / 0.25))))
    rect(img, x - 2 - off, y - 2 - off, w + 4 + 2 * off, h + 4 + 2 * off, col); rect(img, x - off + 1, y - off + 1, w - 2 + 2 * off, h - 2 + 2 * off, K['ink'])
    draw_text(img, s, x + 6, y + 4, col, 2)
    return (x - 2 - off, y - 2 - off, x + w + 2 + off, y + h + 2 + off)

def zoom(img, cx, cy, z):
    if z <= 1.001: return img
    ys = np.clip(((np.arange(AH) - cy) / z + cy).astype(int), 0, AH - 1)
    xs = np.clip(((np.arange(AW) - cx) / z + cx).astype(int), 0, AW - 1)
    return img[ys][:, xs]

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_jungle(dim=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (90, 'purp'), (160, 'f0'), (210, 'f1')])
    d = np.hypot(xx - 70, yy - 214); img[d < 22] = K['f2']
    rng = np.random.default_rng(6)
    for k in range(10):   # palmeiras e mata em silhueta
        x = rng.uniform(0, AW); top = rng.uniform(170, 210)
        rect(img, x, top, 3, GROUND - top, K['moss0'])
        for a in range(5): line(img, x + 1, top, x + 1 + math.cos(a * 1.25 - 2.8) * 16, top + math.sin(a * 1.25 - 2.8) * 6 + 6, K['moss0'], 3)
    for k in range(40): disc(img, rng.uniform(-10, AW + 10), rng.uniform(232, 252), rng.uniform(6, 12), K['moss0'] if k % 3 else K['moss1'])
    floor(img, GROUND, 'moss0', 'br0', 'ink')
    rect(img, 0, GROUND - 18, AW, 2, K['st0'])   # cerca ao fundo
    for x in range(0, AW, 10): rect(img, x, GROUND - 26, 2, 26, K['st0'])
    if dim: img[:GROUND] = (img[:GROUND].astype(np.float32) * 0.5).astype(np.uint8)
    return img
def build_dig():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (90, 'b2'), (170, 'b3'), (215, 'f2')])
    rng = np.random.default_rng(2)
    far = yy >= 222 + 6 * np.sin(xx * 0.03); img[far] = K['br2']
    floor(img, GROUND, 'sk1', 'br2', 'br1')
    img[(yy >= GROUND - 4) & (yy < GROUND + 14) & (xx > 130) & (xx < 250)] = K['br1']   # cova
    for x in (126, 252): rect(img, x, GROUND - 30, 2, 30, K['br0'])   # estacas e fita
    line(img, 126, GROUND - 30, 252, GROUND - 28, K['f1'], 1)
    return img
TL_PX = 25.0   # px por milhão de anos na linha do tempo
def build_museum():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['purp']
    for x in range(0, AW, 54): rect(img, x + 8, 150, 12, GROUND - 150, K['haze']); rect(img, x + 6, 150, 16, 4, K['st1'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_snow():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (190, 'b1')])
    rng = np.random.default_rng(4)
    for k in range(40): img[int(rng.uniform(0, 180)), int(rng.uniform(0, AW))] = K['white']
    for k in range(12):   # pinheiros com neve
        x = rng.uniform(-10, AW); h = rng.uniform(50, 90); base = 246
        for i in range(int(h)):
            w_ = (i / h) * 18; rect(img, x - w_, base - h + i, 2 * w_, 1, K['moss0'] if (i % 9) > 2 else K['snow'])
    floor(img, GROUND, 'snow', 'st2', 'st1')
    for x in range(0, AW, 30): rect(img, x, GROUND - 22, 3, 22, K['br0'])   # cerca da reserva
    rect(img, 0, GROUND - 18, AW, 1, K['st1']); rect(img, 0, GROUND - 10, AW, 1, K['st1'])
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['deep']
    img[(yy % 26 == 0) & (yy < GROUND)] = K['purp']
    rect(img, 186, 196, 64, 46, K['st0']); rect(img, 190, 200, 56, 30, K['f1'])   # chocadeira com luz
    for k in range(4): ell(img, 198 + k * 13, 222, 5, 7, K['white'], K['ink'])
    rect(img, 0, 242, AW, 4, K['st1']); rect(img, 0, 246, AW, 16, K['st0'])
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_kitchen():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['st2']
    img[((yy % 12 == 0) | (xx % 12 == 0)) & (yy < GROUND)] = K['st1']
    rect(img, 0, 150, AW, 6, K['br1'])
    rect(img, 14, 168, 50, 40, K['b2']); rect(img, 16, 170, 46, 36, K['b3']); rect(img, 38, 170, 2, 36, K['b2'])   # janela
    rect(img, 120, 232, 140, 6, K['br2']); rect(img, 128, 238, 6, 24, K['br1']); rect(img, 246, 238, 6, 24, K['br1'])   # mesa
    floor(img, GROUND, 'br1', 'br0', 'ink')
    return img
BG = dict(jungle=build_jungle(), jungled=build_jungle(True), dig=build_dig(), museum=build_museum(), snow=build_snow(), lab=build_lab(), kitchen=build_kitchen())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('jungle', 'jungled'):
        for k in range(8):   # vaga-lumes
            x = rng.uniform(0, AW) + 6 * math.sin(t + k); y = rng.uniform(180, 240) + 4 * math.sin(t * 1.3 + k)
            if int(t * 4 + k) % 3: rect(img, x, y, 1, 1, K['f2'])
    elif place == 'dig':
        for k in range(14):
            x = (rng.uniform(0, AW) + t * rng.uniform(20, 50)) % AW; y = rng.uniform(200, GROUND)
            rect(img, x, y, 2, 1, K['sk2'])
    elif place == 'snow':
        for k in range(60):
            x = (rng.uniform(0, AW) + 6 * math.sin(t + k)) % AW; y = (rng.uniform(0, AH) + t * rng.uniform(12, 30)) % (GROUND + 20)
            rect(img, x, y, 1, 1, K['white'])
    elif place == 'lab':
        if int(t * 2) % 2: rect(img, 190, 200, 56, 2, K['f2'])
    elif place == 'kitchen':
        for k in range(3):   # vapor
            a = (t * 0.5 + k / 3) % 1.0; rect(img, 214 + 4 * math.sin(t * 2 + k), 222 - a * 40, 1, 3, K['white'])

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
    occ = []; flash = 0; wmood = 'ok'; shake = 0; zm = None
    if cena == 'gancho':
        tP = W('Pegar', 'gancho') - t0; tF = W('fóssil', 'gancho') - t0; tA = W('abrir', 'gancho') - t0; tG = W('gigantes', 'gancho') - t0
        tO = W('O', 'gancho') - t0; tO1 = W('O', 'gancho', 1) - t0
        if u < tO1:
            op = ease(cl((u - tA) / 1.0)) if u > tA else 0
            dx = lerp(250, 150, cl(u / 5.0)) if u < tG else 150
            roar = seg(u, [(tG, 0), (tG + 0.2, 1), (tG + 1.2, 1), (tG + 1.6, 0)]) if u > tG else 0
            occ.append(dino(img, dx, GROUND - 6, t, 0.95, (u * 0.8) % 1.0 if u < tG else 0.0, roar))
            occ.append(gate(img, 160, op, t))
            if tG < u < tG + 1.2: shake = 2
            if u > tP:   # osso do fóssil e a hélice saindo dele
                occ.append(bone(img, 86, GROUND - 6, 26, 0.1))
                if u > tF - 0.3:
                    k = ease(cl((u - tF + 0.3) / 0.8)); brk = cl((u - tO - 0.4) / 1.6) if u > tO else 0
                    occ.append(helix(img, 86, GROUND - 12 - 70 * k, GROUND - 14, t, 12, 1 - brk, acc, (u - tO - 0.4) if u > tO + 0.4 else 0, seed=3))
            pose = pose_for('look', u, t) if u < tG else pose_for('recoil', u - tG, t)
            inf, bb = put(img, explorador, pose, 46); occ.append(bb)
            wmood = 'wow' if u > tG else 'ok'
            if u > tO + 0.4: wmood = 'squint'
        else:
            k = u - tO1
            if k < 0.07: flash = 1
            inf, bb = put(img, explorador, breathe(IDLE, t), 120, yaw=0.15); occ.append(bb)
            hx_, hy_ = J(inf, 'head')
            if int(t * 3) % 2: disc(img, hx_ + 1, hy_ - 10, 2, K['white'])
    elif cena == 'dna':
        tA = W('A', 'dna') - t0; tM = W('metade', 'dna') - t0; tE = W('É', 'dna') - t0
        tM1 = W('metade', 'dna', 1) - t0; tM2 = W('metade', 'dna', 2) - t0; tN0 = W('novo', 'dna') - t0; tN1 = W('novo', 'dna', 1) - t0
        if u < tA:   # escovando um osso de ave extinta
            occ.append(bone(img, 190, GROUND + 2, 44, -0.15, K['f2']))
            inf, bb = put(img, explorador, BRUSH if int(u * 6) % 2 else dict(BRUSH, armL=(1.1, 0.15, 0.7)), 138, flip=False); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            rect(img, hx_, hy_, 6, 2, K['br1']); rect(img, hx_ + 5, hy_ - 1, 3, 4, K['f2'])
            rng = np.random.default_rng(int(t * 15))
            for j in range(6): rect(img, hx_ + 6 + rng.uniform(0, 14), hy_ + rng.uniform(-6, 8), 1, 1, K['sk2'])
        elif u < tE:   # metade dos degraus cai a cada 521 anos
            keep = 0.5 if u > tM else 1.0
            occ.append(helix(img, 214, 160, 244, t, 16, keep, acc, (u - tM) if u > tM else 0, seed=5, amp=14))
            occ.append(panel(img, '521 ANOS', 92, 170, acc))
            occ.append(bone(img, 150, GROUND - 4, 30, -0.15, K['f2']))
            inf, bb = put(img, explorador, react(u, t, [tM + 0.1]), 60); occ.append(bb)
        else:   # a pilha de livros que perde metade, de novo e de novo
            beats = [tM1, tM2, tN0, tN1]
            n = sum(1 for b in beats if u > b)
            h = 64 / (2 ** n)
            occ.append(books(img, 150, GROUND - 2, max(2, h), t, acc))
            for i, b in enumerate(beats): pages_fly(img, 175, GROUND - 2 - 64 / (2 ** i), u - b, i)
            s_ = ['1', '1/2', '1/4', '1/8', '1/16'][n]
            occ.append(panel(img, s_, 210 - (tw(s_, 2) + 10) // 2 + 20, 166, acc))
            inf, bb = put(img, explorador, react(u, t, beats), 70); occ.append(bb)
            wmood = 'squint' if n >= 2 else 'ok'
    elif cena == 'prazo':
        tS = W('seis', 'prazo') - t0; tO = W('O', 'prazo') - t0; tE = W('E', 'prazo') - t0; tQ = W('quase', 'prazo') - t0; tN = W('Não', 'prazo') - t0
        cam = 0.0
        if u > tE: cam = lerp(0, 66 * TL_PX - 160, ease(cl((u - tE) / 1.4)))
        def sx(mi): return 40 + mi * TL_PX - cam
        rect(img, 0, GROUND - 8, AW, 6, K['st1']); rect(img, 0, GROUND - 7, AW, 1, K['white'])   # fita da linha do tempo
        for m in range(0, 70, 2):
            x = sx(m)
            if -2 < x < AW: rect(img, x, GROUND - 12, 1, 4 if m % 10 else 8, K['white'])
        def marker(mi, lbl, col, hi):
            x = sx(mi)
            if -40 < x < AW + 40:
                rect(img, x - 1, GROUND - hi, 3, hi - 8, col); w = tw(lbl, 2) + 8
                rect(img, x - w // 2, GROUND - hi - 18, w, 18, K['ink']); draw_text(img, lbl, x - w // 2 + 4, GROUND - hi - 15, col, 2)
                return (int(x - w // 2 - 1), GROUND - hi - 19, int(x + w // 2 + 1), GROUND - 6)
        occ.append(marker(0, 'HOJE', K['white'], 40))
        occ.append(marker(6.8, '6,8 MI', acc, 76))
        if u > tO: occ.append(marker(2, '2 MI', K['f2'], 58))
        occ.append(marker(66, '66 MI', K['f0'], 76))
        x68 = sx(6.8)
        if -20 < x68 < AW + 20:   # a fita de DNA no limite vira poeira
            crumble = cl((u - tS - 0.6) / 1.2) if u > tS else 0
            occ.append(helix(img, x68 + 18, GROUND - 70, GROUND - 16, t, 10, 1 - crumble, acc, (u - tS - 0.6) if u > tS + 0.6 else 0, seed=8, amp=7))
        x2 = sx(2)
        if u > tO and -20 < x2 < AW + 20:
            occ.append(helix(img, x2 + 14, GROUND - 46, GROUND - 16, t, 6, 1.0, K['f2'], amp=5))
        x66 = sx(66)
        if x66 < AW + 80:
            occ.append(dino(img, x66 - 50, GROUND - 8, t, 0.7, 0.0, 0.0, faded=True))
        if u < tE:
            wx = lerp(76, 172, ease(cl((u - 0.4) / 2.6)))
            pose = pose_for('walk', u, t) if 0.4 < u < 3.0 else react(u, t, [tO + 0.2])
            inf, bb = put(img, explorador, pose, wx - cam, scale=0.7); occ.append(bb)
        else:
            inf, bb = put(img, explorador, pose_for('lookup', u, t) if u - tE < 2 else pose_for('shrug', u, t), max(36, 70 - (u - tE) * 30), scale=0.7)
            occ.append(bb)
            if tE < u < tE + 1.4:   # rastros de velocidade do pan
                for k in range(8): rect(img, (k * 37 + u * 400) % AW, 160 + k * 10, 20, 1, K['st1'])
            if u > tQ: occ.append(panel(img, 'QUASE 10X', 40, 178, acc))
            if u > tN:   # A, T, C e G caem e quebram
                for i, L in enumerate('ATCG'):
                    k = u - tN - i * 0.15
                    if k <= 0: continue
                    y = min(GROUND - 16, 190 + 200 * k * k)
                    if y < GROUND - 16: draw_text(img, L, 150 + i * 18, y, K['white'], 2)
                    else:
                        for j in range(4): rect(img, 150 + i * 18 + j * 3 - 2 + (k - 0.2) * 10 * (j - 1.5), GROUND - 12 - max(0, 6 - k * 20), 2, 2, K['white'])
                occ.append((140, 186, 230, GROUND))
            wmood = 'squint'
    elif cena == 'lobo':
        tEn = W('Entre', 'lobo') - t0; tV = W('edições', 'lobo') - t0; tC = W('catorze', 'lobo') - t0; tM = W('Mas', 'lobo') - t0
        tEd = W('editados', 'lobo') - t0; tN = W('Não', 'lobo') - t0
        if u > tEn:   # filhotes brincando na neve
            for i, (x0, fl) in enumerate(((130, False), (176, True), (214, False))):
                if u > tM and i != 1: continue
                hop = abs(math.sin(t * 3 + i)) * 4 if u < tM else 0
                x = x0 + 10 * math.sin(t * 0.9 + i * 2) if u < tM else 170
                occ.append(pup(img, x, GROUND - hop, t, 1.0 if u < tM else 1.3, (t * 1.5 + i * 0.3) % 1.0, flip=fl ^ (math.cos(t * 0.9 + i * 2) < 0)))
        if tV - 0.2 < u < tM:   # cromossomo com 20 cortes e 14 genes
            x0, y0 = 66, 160
            rect(img, x0 - 2, y0 - 2, 164, 14, K['ink']); rect(img, x0, y0, 160, 10, K['b2'])
            cuts = min(20, int((u - tV) / 0.06)) if u > tV else 0
            for i in range(cuts):
                cx = x0 + 6 + i * 7.7; rect(img, cx, y0 - 3, 1, 16, K['f2'])
            for i in range(14):
                on = u > tC + i * 0.05
                rect(img, x0 + i * 11.5, y0 + 16, 9, 9, K['ink']); rect(img, x0 + 1 + i * 11.5, y0 + 17, 7, 7, acc if on else K['st0'])
            occ.append((x0 - 3, y0 - 4, x0 + 163, y0 + 27))
        if u > tEd: occ.append(stamp(img, 'EDITADO', 120, 178, acc, u - tEd))
        if u > tN:   # o fantasma do lobo extinto se desfaz ao lado
            k = cl((u - tN) / 1.4)
            if k < 1:
                g = img.copy(); bb_ = pup(g, 100, GROUND, t, 1.9, 0.0, ghost=True)
                rng = np.random.default_rng(3); m = rng.random((AH, AW)) > k
                img[m] = g[m]; occ.append(bb_)
        if u < tEn or u > tM:
            inf, bb = put(img, explorador, pose_for('look', u, t), 50 if u < tEn else 40, scale=0.7); occ.append(bb)
        wmood = 'squint' if u > tM else 'ok'
    elif cena == 'galinha':
        tAv = W('aves', 'galinha') - t0; tEm = W('Em', 'galinha') - t0; tB = W('bloquearam', 'galinha') - t0; tE = W('e', 'galinha', 0) - t0
        tF = W('focinho', 'galinha') - t0; tOs = W('Os', 'galinha') - t0; tN = W('nasceram', 'galinha') - t0; tPr = W('Pra', 'galinha') - t0
        tG = W('gene', 'galinha') - t0
        tE = W('bico', 'galinha') - t0 - 0.2
        if u < tEm:   # a galinha vira dinossauro e volta
            k = u - tAv
            morph = 0 < k < 1.6
            if morph and (int(k * 10) % 3 != 0 or 0.5 < k < 1.2):
                occ.append(dino(img, 140, GROUND - 4, t, 0.55, 0.0, 0.3))
            else:
                occ.append(chicken(img, 140, GROUND, t, 1.3))
            if morph: E.sparkles(img, 140, 220, t, acc) if hasattr(E, 'sparkles') else None
            inf, bb = put(img, explorador, pose_for('look', u, t) if not morph else pose_for('recoil', k, t), 50); occ.append(bb)
            wmood = 'wow' if morph else 'ok'
        elif u < tE:   # duas proteínas bloqueadas
            occ.append(key_icon(img, 70, 214, (u - tB) if u > tB else 0))
            occ.append(key_icon(img, 136, 214, (u - tB - 0.4) if u > tB + 0.4 else 0))
            occ.append(chicken(img, 222, GROUND, t, 0.9))
        elif u < tPr:   # raio X do ovo: o bico vira focinho; os embriões nem nasceram
            sn = ease(cl((u - tF) / 1.0)) if u > tF else 0
            al = 1.0 - (cl((u - tN) / 1.0) * 0.8 if u > tN else 0)
            occ.append(egg_xray(img, 128, 204, t, sn, al, acc))
            inf, bb = put(img, explorador, react(u, t, [tF + 0.2]), 214, flip=True, scale=0.65); occ.append(bb)
            wmood = 'squint' if u > tN else 'wow' if u > tF else 'ok'
        else:   # montar o bicho gene por gene (quebra-cabeça incompleto)
            g = img.copy(); g[:] = 0; dino(g, 150, GROUND - 4, t, 0.9)
            mask = g.any(2)
            tiles = [(x, y) for y in range(160, GROUND, 18) for x in range(100, 230, 22)]
            nshow = int(cl((u - tPr - 0.6) / (tG + 1.4 - tPr)) * (len(tiles) - 3)) if u > tPr + 0.6 else 0
            ys_, xs_ = np.nonzero(mask & (((yy + xx) % 3) == 0))
            img[ys_, xs_] = K['haze']   # contorno fantasma do bicho inteiro
            for i, (x, y) in enumerate(tiles):
                if i >= nshow: continue
                sub = (slice(y, y + 18), slice(x, x + 22))
                m = mask[sub]; img[sub][m] = g[sub][m]
                rect(img, x, y, 22, 1, K['ink']) if m.any() else None
                rect(img, x, y, 1, 18, K['ink']) if m.any() else None
            draw_text(img, '?', 210, 200, acc, 2)
            occ.append((96, 156, 232, GROUND))
            inf, bb = put(img, explorador, pose_for('look', u, t), 52, scale=0.65); occ.append(bb)
    elif cena == 'placar':
        ts = [W('DNA', 'placar'), W('Bicho', 'placar'), W('Galinha', 'placar')]
        inf, bb = put(img, explorador, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('DNA DE DINO', 'x'), ('BICHO RECENTE', 'meio'), ('GALINHA-DINO', 'meio')]
        rect(img, 60, 158, 184, 64, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 64, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 233, y + 7, K['moss2'])
                    elif who == 'meio': icon_meio(img, 233, y + 7, K['f2'])
                    else: icon_x(img, 233, y + 7, K['f0'])
        occ.append((58, 156, 246, 224))
        tV = W('Veredito', 'placar')
        if t > tV + 0.6: occ.append(stamp(img, 'IMPOSSÍVEL', 94, 228, K['f0'], t - tV - 0.6))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tEr = W('era', 'loop') - t0; tF = W('frango', 'loop') - t0; tA = W('A', 'loop') - t0
        # frango assado pela metade no prato
        ell(img, 214, 230, 26, 4, K['white'], K['st1'])
        ell(img, 220, 220, 15, 9, K['br2'], K['ink']); ell(img, 216, 216, 8, 4, K['f1'])
        line(img, 232, 214, 240, 206, K['ink'], 5); line(img, 232, 214, 240, 206, K['br2'], 3); disc(img, 241, 205, 2, K['white'])
        occ.append(bone(img, 186, 226, 16, -0.3, K['f2'] if u < tA else K['white']))
        occ.append((186, 204, 246, 236))
        pose = BRUSH if int(u * 5) % 2 else dict(BRUSH, armL=(1.1, 0.15, 0.7))
        if u > tF: pose = pose_for('look', u, t)
        inf, bb = put(img, explorador, pose, 150); occ.append(bb)
        if u < tF:
            hx_, hy_ = J(inf, 'wrL'); rect(img, hx_, hy_, 6, 2, K['br1']); rect(img, hx_ + 5, hy_ - 1, 3, 4, K['f2'])
        if u > tA:
            occ.append(helix(img, 186, 196, 222, t, 6, 1.0, acc, amp=5))
        z = 1.7 - 0.7 * ease(cl((u - tEr) / 0.8)) if u < tA else 1.0 + 0.3 * ease(cl((u - tA) / 2.0))
        zm = (190, 222, z)
        wmood = 'squint' if u > tF else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    if zm and zm[2] > 1.001:
        img = zoom(img, *zm)
        occ = [(30, 150, 250, 262)]
    return N.finish(img, t, ch, ACCS, [o for o in occ if o], wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
