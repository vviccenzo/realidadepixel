"""O fungo que transforma em zumbi — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: o infectado é só silhueta com fios finos, sem cabeça em pétalas.
python3 ep_fungo.py --frames 1,9.5   |   python3 ep_fungo.py A END tag"""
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
for nome, cor in (('g0', '#12261e'), ('g1', '#1f4630'), ('g2', '#3f7a3e'), ('g3', '#9fd86b'), ('dusk', '#3a1840'), ('cream', '#e8d8a8')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# ---------------- Remo fantasiado: jaqueta escura, mochila, máscara de filtro cinza ----------------
aliens._m('jaq', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])
aliens._m('mochila', ['#12261e', '#1f4630', '#3f7a3e', '#8e98a8'])
aliens._m('filtro', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('sombra', ['#160c1c', '#160c1c', '#2e1e36', '#2e1e36'])
aliens._m('cobertor', ['#2e1e36', '#4e3046', '#6e5a7e', '#a77be8'])

def _jaqueta(P, rosto):
    out, J_ = remo(P)
    out = [({'preto2': 'jaq'}.get(m, m), f) for m, f in out]
    Rch, ch, hc, Rh, nk = J_['Rch'], J_['chest'], J_['head'], J_['Rhd'], J_['neck']
    out += [('mochila', lambda p, c=ch + Rch @ V(0, 1.0, -9.5): sd_box(p, c, (9.0, 10.0, 4.0), 2.5, Rch)),            # mochila nas costas
            ('mochila', lambda p, c=ch + Rch @ V(-6.5, 5.0, 4.2): sd_box(p, c, (1.2, 5.0, 3.6), 0.5, Rch)),            # alças
            ('mochila', lambda p, c=ch + Rch @ V(6.5, 5.0, 4.2): sd_box(p, c, (1.2, 5.0, 3.6), 0.5, Rch))]
    if rosto:   # máscara puxada pro rosto: cobre boca e nariz, com dois filtros redondos
        out += [('filtro', lambda p, c=hc + Rh @ V(0, -3.2, 5.6): sd_ell(p, c, V(5.2, 3.6, 2.6), Rh)),
                ('filtro', lambda p, c=hc + Rh @ V(-4.2, -4.0, 6.2): sd_ell(p, c, V(2.0, 2.0, 1.4), Rh)),
                ('filtro', lambda p, c=hc + Rh @ V(4.2, -4.0, 6.2): sd_ell(p, c, V(2.0, 2.0, 1.4), Rh))]
    else:       # máscara pendurada no pescoço
        out += [('filtro', lambda p, c=nk + Rch @ V(0, -2.0, 6.2): sd_ell(p, c, V(4.8, 2.6, 2.2), Rch)),
                ('filtro', lambda p, c=nk + Rch @ V(-3.8, -2.6, 7.4): sd_ell(p, c, V(1.6, 1.6, 1.2), Rch)),
                ('filtro', lambda p, c=nk + Rch @ V(3.8, -2.6, 7.4): sd_ell(p, c, V(1.6, 1.6, 1.2), Rch))]
    return out, J_
def explorador(P): return _jaqueta(P, False)
def explorador_mask(P): return _jaqueta(P, True)
def infectado(P):   # silhueta escura da ficção (vira sombra)
    out, J_ = remo(P)
    return [('sombra', f) for m, f in out], J_
COB = [0.2]
def cobertor(P):   # o Remo enrolado no cobertor (a capa do rig vira cobertor nas costas e nos ombros)
    P = dict(P); P['cape'] = COB[0]
    out, J_ = remo(P)
    L, _ = rig.parts(P)
    capa = [('cobertor', f) for m, f in L if m == 'cape']
    capa += [('cobertor', lambda p, c=J_['neck'] + J_['Rch'] @ V(0, -3.0, -1.0): sd_ell(p, c, V(14.0, 6.5, 9.5), J_['Rch']))]
    return capa + out, J_

ACCS = dict(hook='#f2a83b', ch1='#5fd068', ch2='#e85a9b', ch3='#4cc9e8', ch4='#a77be8', score='#f2a83b', joke='#f2a83b')
CH = dict(gancho='hook', formiga='ch1', precisao='ch2', calor='ch3', febre='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['formiga']: '1 FORMIGA', S['precisao']: '2 MIRA', S['calor']: '3 CALOR', S['febre']: '4 FEBRE'}
LAB = [(0.0, W('E', 'gancho', 1), 'FUNGO ZUMBI', 'EXISTE?', 'white'),
       (W('E', 'gancho', 1), W('O', 'gancho'), 'NEM ENTRA', 'NO CÉREBRO', 'acc'),
       (W('O', 'gancho'), S['formiga'], 'COBAIA: REMO', None, 'acc'),
       (S['formiga'] + 1.2, W('morde', 'formiga'), 'SÓ EXISTE', 'EM FORMIGA', 'acc'),
       (W('morde', 'formiga'), S['precisao'], 'MORDE A FOLHA', 'E MORRE', 'white'),
       (S['precisao'] + 1.2, W('E', 'precisao', 1), 'LADO NORTE', 'A 25 CM', 'acc'),
       (W('E', 'precisao', 1), S['calor'], 'MORDIDA PERTO', 'DO MEIO-DIA', 'white'),
       (S['calor'] + 1.2, W('Pesquisadores', 'calor'), 'CORPO A', '37 GRAUS', 'acc'),
       (W('Pesquisadores', 'calor'), S['febre'], 'QUASE 5 MIL', 'FUNGOS TESTADOS', 'white'),
       (S['febre'] + 1.2, W('E', 'febre', 1), 'FEBRE:', 'ARMA DO CORPO', 'acc'),
       (W('E', 'febre', 1), S['placar'], 'TOMA OS MÚSCULOS', 'NÃO O CÉREBRO', 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'EM FORMIGA: REAL', 'acc'),
       (S['loop'], W('Era', 'loop'), 'MODO ZUMBI?', None, 'white'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (S['formiga'], 0.35), (S['precisao'], 0.4), (W('O', 'calor'), 0.2), (W('param', 'calor'), 0.15),
                        (W('febre', 'febre'), 0.1), (W('complexo', 'febre'), 0.05), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
LANT = P(armL=(1.05, 0.15, 0.35), armR=(0.2, 0.25, 0.4), head=(0.05, 0.1, 0))          # lanterna à frente
MASKUP = P(armL=(1.2, 0.3, 2.3), armR=(1.2, 0.3, 2.3), head=(-0.05, 0, 0), chest=(0.05, 0, 0))   # mãos no rosto
TORTO = P(chest=(0.25, 0.1, 0.18), head=(0.35, 0.1, 0.3), armL=(0.05, 0.05, 0.2), armR=(0.0, 0.05, 0.2), pel=(0.05, 0, 0.05))
YAWN = P(chest=(-0.15, 0, 0), head=(-0.35, 0, 0), armL=(1.3, 0.6, 1.6), armR=(1.3, 0.6, 1.6))

def walk_x(u, x0, v): return x0 + v * u

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_city(night=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    if night: bands(img, [(0, 'ink'), (130, 'deep'), (200, 'dusk')])
    else: bands(img, [(0, 'dusk'), (110, 'purp'), (170, 'br0'), (205, 'f0')])
    if not night:
        d = np.hypot(xx - 70, yy - 214); img[d < 15] = K['f1']; img[(d >= 15) & (d < 18) & ((xx + yy) % 2 == 0)] = K['f0']
    rng = np.random.default_rng(3)
    x = -5
    while x < AW:   # prédios abandonados
        w = int(rng.uniform(22, 40)); top = int(rng.uniform(150, 200))
        img[(yy >= top) & (yy < GROUND) & (xx >= x) & (xx < x + w)] = K['ink'] if not night else K['deep']
        for wy in range(top + 6, GROUND - 14, 9):
            for wx in range(x + 4, x + w - 4, 7):
                c = rng.uniform()
                if c < 0.25: img[wy:wy + 4, wx:wx + 3] = K['deep'] if not night else K['purp']
                elif c < 0.3 and night: img[wy:wy + 4, wx:wx + 3] = K['f1']
        if rng.uniform() < 0.5:   # topo quebrado
            for k in range(6): img[top - int(rng.uniform(0, 5)):top, x + int(rng.uniform(0, w))] = K['ink'] if not night else K['deep']
        x += w + int(rng.uniform(2, 8))
    for k in range(18):   # trepadeiras descendo dos prédios
        x0 = int(rng.uniform(0, AW)); y0 = int(rng.uniform(170, 215)); L_ = int(rng.uniform(10, 40))
        for j in range(L_):
            xx_ = x0 + int(2 * math.sin(j * 0.4 + k))
            if 0 <= xx_ < AW and y0 + j < GROUND: img[y0 + j, xx_] = K['g1'] if j % 3 else K['g2']
    img[yy >= GROUND - 2] = K['st0']; img[yy >= GROUND + 8] = K['purp']; img[yy >= GROUND + 40] = K['deep']
    img[(np.abs(yy - (GROUND + 8)) < 1)] = K['st1']
    for k in range(40):   # mato nas rachaduras da calçada
        x0 = int(rng.uniform(0, AW)); h = int(rng.uniform(3, 9))
        for j in range(h): img[GROUND - 2 - j, min(AW - 1, x0 + (j % 2))] = K['g2'] if j < h - 2 else K['g3']
    return img
def build_forest():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'g0'), (150, 'g1'), (215, 'g0')])
    for k in range(5):   # raios de luz filtrada
        x0 = 30 + k * 55
        m = (np.abs(xx - (x0 + (yy - 150) * 0.35)) < 5 + (yy - 150) * 0.03) & (yy > 150) & (yy < GROUND) & ((xx + yy) % 2 == 0)
        img[m] = K['g2']
    rng = np.random.default_rng(5)
    for k in range(9):   # troncos ao fundo
        x0 = int(rng.uniform(0, AW)); w = int(rng.uniform(6, 14))
        img[(xx >= x0) & (xx < x0 + w) & (yy > 150) & (yy < GROUND)] = K['ink']
    for k in range(26):   # folhas grandes
        cx, cy = rng.uniform(0, AW), rng.uniform(160, 250); r = rng.uniform(8, 18)
        m = ((xx - cx) / r) ** 2 + ((yy - cy) / (r * 0.45)) ** 2 < 1
        img[m] = K['g1'] if k % 2 else K['g2']
        img[m & (np.abs(yy - cy) < 1)] = K['g0']
    img[yy >= GROUND] = K['br0']; img[yy >= GROUND + 10] = K['ink']
    for k in range(60):   # folhas secas no chão
        x0 = int(rng.uniform(0, AW)); y0 = int(rng.uniform(GROUND, GROUND + 30))
        img[y0:y0 + 2, x0:x0 + 4] = K['br1'] if k % 2 else K['br2']
    return img
def build_sky():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (140, 'b2'), (200, 'b3')])
    img[yy >= GROUND] = K['br1']; img[yy >= GROUND + 6] = K['br0']; img[yy >= GROUND + 40] = K['ink']
    for k in range(30):
        x0 = (k * 37) % AW; img[GROUND - 3:GROUND, x0:x0 + 1] = K['g2']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (150, 'b1')])
    img[(yy > 150) & (yy < GROUND) & (xx % 30 == 0)] = K['b0']
    img[yy >= GROUND] = K['st0']; img[yy >= GROUND + 4] = K['st1']
    img[(yy >= GROUND + 4) & ((xx // 16 + yy // 8) % 2 == 0)] = K['st0']
    img[yy >= GROUND + 40] = K['ink']
    return img
def build_room():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (150, 'purp')])
    img[(yy > 150) & (yy < GROUND) & ((xx // 10) % 2 == 0)] = K['dusk']
    rect(img, 190, 160, 40, 40, K['ink']); rect(img, 192, 162, 36, 36, K['b0'])   # janela à noite
    rect(img, 209, 162, 2, 36, K['ink']); rect(img, 192, 179, 36, 2, K['ink'])
    for (sx, sy) in ((198, 168), (220, 186), (203, 190)): img[sy, sx] = K['white']
    img[yy >= GROUND] = K['br0']; img[yy >= GROUND + 3] = K['br1']
    img[(yy >= GROUND + 3) & (xx % 18 == 0)] = K['br0']; img[yy >= GROUND + 40] = K['ink']
    return img
def build_kitchen():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'sk1'), (150, 'sk2')])
    img[(yy > 150) & (yy < 222) & ((xx // 8 + yy // 8) % 2 == 0)] = K['cream']   # azulejo
    rect(img, 30, 160, 56, 44, K['ink']); rect(img, 32, 162, 52, 40, K['b4']); rect(img, 32, 186, 52, 16, K['white'])   # janela clara
    rect(img, 57, 162, 2, 40, K['ink']); rect(img, 32, 181, 52, 2, K['ink'])
    rect(img, 150, 222, 120, 40, K['ink']); rect(img, 151, 223, 119, 4, K['st2']); rect(img, 151, 227, 119, 35, K['br1'])   # balcão
    for k in range(3): rect(img, 160 + k * 36, 234, 28, 24, K['br2']); rect(img, 172 + k * 36, 244, 4, 2, K['ink'])
    img[yy >= GROUND] = K['st1']; img[(yy >= GROUND) & ((xx // 12 + yy // 6) % 2 == 0)] = K['st2']; img[yy >= GROUND + 40] = K['st0']
    return img
BG = dict(city=build_city(), night=build_city(True), forest=build_forest(), sky=build_sky(), lab=build_lab(), room=build_room(), kitchen=build_kitchen())
LUGAR = dict(gancho='city', formiga='forest', precisao='sky', calor='lab', febre='room', placar='night', loop='kitchen')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('city', 'night', 'forest'):
        for k in range(26):   # esporos boiando
            x = (rng.uniform(0, AW) + t * rng.uniform(4, 12)) % AW; y = rng.uniform(158, GROUND) + 6 * math.sin(t * 0.8 + k)
            if (t * 2 + k) % 3 < 2.4: rect(img, x, y, 1, 1, K['f2'] if place != 'forest' else K['g3'])
    if place == 'lab':
        if int(t * 2) % 2: rect(img, 40, 200, 2, 2, K['g3'])

# ---------------- objetos ----------------
def ant(img, x, y, s, ang, t, walk=True, inf=0.0, dead=False, stalk=0.0, bite=0.0, col=None):
    """formiga carpinteira de lado; (x, y) = tórax; ang = direção da cabeça; inf = manchas creme; stalk = talo saindo da nuca"""
    ca, sa = math.cos(ang), math.sin(ang); nx_, ny_ = -sa, ca   # n aponta pra 'baixo' da formiga
    def at(a, b): return (x + ca * a * s + nx_ * b * s, y + sa * a * s + ny_ * b * s)
    c0, c1 = (K['ink'], K['br1']) if col is None else col
    ph = (t * 10) % 2 if (walk and not dead) else 0
    for i, a in enumerate((-0.35, 0.0, 0.35)):   # pernas
        sw = 0.35 * math.sin(ph * math.pi + i * 2.1) if walk and not dead else 0
        kx, ky = at(a + sw * 0.5, 0.65)
        fx, fy = at(a + sw + (-0.25 if dead else 0.2) * (i - 1), 1.35 if not dead else 0.9)
        px_, py_ = at(a, 0.1)
        line(img, px_, py_, kx, ky - s * 0.2, c0, max(1, int(s * 0.12))); line(img, kx, ky - s * 0.2, fx, fy, c0, max(1, int(s * 0.1)))
    gx, gy = at(-1.15, 0.1); disc(img, gx, gy, s * 0.62, c0); disc(img, gx, gy, s * 0.55, c1)   # gáster
    disc(img, gx - ca * s * 0.15 - nx_ * s * 0.2, gy - sa * s * 0.15 - ny_ * s * 0.2, s * 0.2, K['br2'] if col is None else c1)
    tx, ty = at(0, 0); disc(img, tx, ty, s * 0.36, c0); disc(img, tx, ty, s * 0.3, c1)   # tórax
    hx_, hy_ = at(0.78, -0.05); disc(img, hx_, hy_, s * 0.46, c0); disc(img, hx_, hy_, s * 0.4, c1)   # cabeça
    ex, ey = at(0.92, -0.2); rect(img, ex - 1, ey - 1, 2, 2, K['white'] if not dead else K['ink'])
    for d in (0, 1):   # antenas
        bx, by = at(1.0, -0.38); ax_, ay_ = at(1.35 + 0.1 * d, -0.95 + 0.12 * math.sin(t * 6 + d) * (0 if dead else 1))
        line(img, bx, by, ax_, ay_, c0, 1)
    mo = 0.22 * (1 - bite)   # mandíbulas (bite = 1 trava fechada)
    m1x, m1y = at(1.22, 0.15 - mo); m2x, m2y = at(1.22, 0.15 + mo)
    bx, by = at(1.05, 0.12)
    line(img, bx, by, m1x, m1y, c0, max(1, int(s * 0.12))); line(img, bx, by, m2x, m2y, c0, max(1, int(s * 0.12)))
    if inf > 0:   # manchas creme nas juntas
        for (a, b) in ((-0.5, 0.25), (0.35, 0.25), (-1.4, -0.3), (0.55, -0.35)):
            if inf > 0.3 + a * 0.1:
                mx, my = at(a, b); rect(img, mx - 1, my - 1, max(2, int(s * 0.18)), max(2, int(s * 0.18)), K['cream'])
    if stalk > 0:   # talo creme da nuca com bolinha na ponta, com mola
        k = stalk; L_ = s * 2.4 * k * (1 + 0.15 * math.sin(k * 14) * (1 - k))
        bx, by = at(0.6, -0.4)
        dx, dy = -ca * 0.25 - nx_ * 1.0, -sa * 0.25 - ny_ * 1.0
        n_ = math.hypot(dx, dy); dx, dy = dx / n_, dy / n_
        ex_, ey_ = bx + dx * L_, by + dy * L_
        line(img, bx, by, ex_, ey_, K['ink'], max(3, int(s * 0.22))); line(img, bx, by, ex_, ey_, K['cream'], max(1, int(s * 0.13)))
        if k > 0.6: disc(img, ex_, ey_, s * 0.22 * (k - 0.6) / 0.4 + 1, K['cream'], K['ink'])
    xs_ = [gx, hx_, x]; ys_ = [gy, hy_, y]
    return (int(min(xs_) - s * 1.3), int(min(ys_) - s * 1.4 - (s * 2.6 if stalk else 0)), int(max(xs_) + s * 1.5), int(min(max(ys_) + s * 1.5, GROUND + 4)))

def stem(img, x, y0, y1, t, lean=0.0):
    """caule da planta com folhas, de y0 (chão) a y1 (topo)"""
    for y in range(int(y1), int(y0)):
        k = (y0 - y) / (y0 - y1); xx_ = x + lean * k * k * 10 + math.sin(t * 1.2) * k * 1.5
        rect(img, xx_ - 2, y, 5, 1, K['ink']); rect(img, xx_ - 1, y, 3, 1, K['g2'])
    return (x - 4, int(y1), x + 4, int(y0))

def leaf(img, cx, cy, w, h, col=None, t=0):
    m = ((xx - cx) / w) ** 2 + ((yy - cy - 1.5 * math.sin(t * 1.5)) / h) ** 2 < 1
    mo = ((xx - cx) / (w + 1)) ** 2 + ((yy - cy - 1.5 * math.sin(t * 1.5)) / (h + 1)) ** 2 < 1
    img[mo] = K['ink']; img[m] = K['g2'] if col is None else col
    img[m & (np.abs(yy - cy - 1.5 * math.sin(t * 1.5)) < 1)] = K['g1']
    return (int(cx - w - 1), int(cy - h - 3), int(cx + w + 1), int(cy + h + 3))

def xray_head(img, cx, cy, k, t, acc, threads=True):
    """contorno de cabeça em raio X (holo) com fios verdes crescendo"""
    rect(img, cx - 36, cy - 38, 72, 78, K['ink']); rect(img, cx - 35, cy - 37, 70, 76, K['b0'])
    img[cy - 37:cy + 39, cx - 35:cx + 35][::2] = K['b1']
    rect(img, cx - 36, cy - 38, 72, 1, acc); rect(img, cx - 36, cy + 39, 72, 1, acc)
    for a in np.linspace(0, math.tau, 80):   # cabeça e pescoço
        rect(img, cx + math.cos(a) * 22, cy - 6 + math.sin(a) * 26, 1, 1, K['b4'])
    rect(img, cx - 9, cy + 18, 1, 20, K['b4']); rect(img, cx + 9, cy + 18, 1, 20, K['b4'])
    disc(img, cx, cy - 12, 13, K['b2'])   # cérebro
    for j in range(5): rect(img, cx - 10 + j * 4, cy - 18 + (j % 2) * 4, 3, 1, K['b4'])
    if threads:
        rng = np.random.default_rng(11)
        for f in range(9):
            px_, py_ = cx + rng.uniform(-4, 4), cy + 30
            a = -math.pi / 2 + rng.uniform(-0.6, 0.6)
            n = int(26 * k)
            for i in range(n):
                a += rng.uniform(-0.45, 0.45); px_ += math.cos(a) * 1.6; py_ += math.sin(a) * 1.6
                rect(img, px_, py_, 1, 1, K['g3'])
    return (cx - 37, cy - 39, cx + 37, cy + 41)

def thermo(img, x, y, h, v, vmin, vmax, acc, lbl=True):
    """termômetro vertical (x, y = topo); v em graus"""
    rect(img, x - 6, y - 1, 13, h + 2, K['ink']); rect(img, x - 5, y, 11, h, K['white'])
    disc(img, x, y + h + 6, 9, K['ink']); disc(img, x, y + h + 6, 8, K['f0'])
    f = cl((v - vmin) / (vmax - vmin)); hh = int((h - 4) * f)
    rect(img, x - 2, y + h - hh, 5, hh + 2, K['f0'])
    for k in range(8): rect(img, x + 3, y + 4 + k * (h - 8) // 7, 3, 1, K['ink'])
    if lbl:
        s = f'{int(round(v))} GRAUS'; occ_ = panel(img, s, x + 12, y + h - hh - 8, acc)
        return (x - 9, y - 2, max(x + 10, occ_[2]), y + h + 16)
    return (x - 9, y - 2, x + 10, y + h + 16)

def plate(img, cx, cy, on, col):
    disc(img, cx, cy, 6, K['ink']); disc(img, cx, cy, 5, K['b3'] if on else K['st0'])
    if on > 0:
        disc(img, cx - 1, cy, 3 * on, col); rect(img, cx + 1, cy - 3, 2, 2, K['white'])
    else:
        rect(img, cx - 2, cy, 4, 1, K['st1'])

def compass(img, cx, cy, a, acc):
    disc(img, cx, cy, 16, K['ink']); disc(img, cx, cy, 14, K['cream'])
    line(img, cx, cy, cx + math.sin(a) * 11, cy - math.cos(a) * 11, K['f0'], 2)
    line(img, cx, cy, cx - math.sin(a) * 9, cy + math.cos(a) * 9, K['st0'], 2)
    draw_text(img, 'N', cx + math.sin(a) * 6 - 2 + (6 if math.sin(a) >= 0 else -8), cy - math.cos(a) * 9 - 6, K['ink'], 1)
    return (cx - 17, cy - 17, cx + 17, cy + 17)

def hand(img, x, y, h):
    """mão aberta em pixel, de y (pulso) subindo h px (um palmo)"""
    w = 16
    rect(img, x - 1, y - h * 0.55 - 1, w + 2, h * 0.55 + 2, K['ink']); rect(img, x, y - h * 0.55, w, h * 0.55, K['sk1'])
    for i in range(4):
        fx = x + 1 + i * 4; fh = h * (0.42 + 0.06 * (i in (1, 2)))
        rect(img, fx - 1, y - h * 0.55 - fh, 4, fh + 1, K['ink']); rect(img, fx, y - h * 0.55 - fh + 1, 2, fh, K['sk2'])
    rect(img, x - 7, y - h * 0.45, 8, 4, K['ink']); rect(img, x - 6, y - h * 0.45 + 1, 7, 2, K['sk2'])
    return (x - 8, int(y - h), x + w + 2, y + 1)

def fungus_drop(img, x, y, s, t, shades=True):
    """fungo resistente: gota laranja com óculos escuros"""
    if s <= 0.05: return None
    r = 12 * s
    disc(img, x, y, r + 1, K['ink']); disc(img, x, y, r, K['f1'])
    for k in range(int(r * 1.2)): rect(img, x - (r * 1.2 - k) * 0.5, y - r - k * 0.9 + r * 0.1, (r * 1.2 - k), 1, K['f1'])
    disc(img, x - r * 0.35, y - r * 0.3, r * 0.25, K['f2'])
    if shades:
        rect(img, x - r * 0.8, y - r * 0.15, r * 0.7, r * 0.35, K['ink']); rect(img, x + r * 0.1, y - r * 0.15, r * 0.7, r * 0.35, K['ink'])
        rect(img, x - r * 0.1, y - r * 0.1, r * 0.2, 1, K['ink'])
    rect(img, x - r * 0.3, y + r * 0.35, r * 0.6, 1, K['ink'])
    return (int(x - r - 2), int(y - r * 2.2), int(x + r + 2), int(y + r + 2))

def big_brain(img, cx, cy, r, col, ol):
    """cérebro enrugado visto de lado"""
    disc(img, cx, cy, r + 1, ol); disc(img, cx, cy, r, col)
    disc(img, cx + r * 0.5, cy + r * 0.45, r * 0.45, col, ol)
    rng = np.random.default_rng(3)
    for k in range(int(r * 0.9)):
        a = rng.uniform(0, math.tau); d = rng.uniform(0, r * 0.8)
        x0, y0 = cx + math.cos(a) * d, cy + math.sin(a) * d
        line(img, x0, y0, x0 + rng.uniform(-4, 4), y0 + rng.uniform(-3, 3), ol, 1)
    return (int(cx - r - 2), int(cy - r - 2), int(cx + r * 1.0 + 2), int(cy + r + 2))

def xray_ant(img, cx, cy, s, t, k, acc):
    """formiga por dentro: cérebro intacto (claro), músculos tomados (verde)"""
    ant(img, cx, cy, s, 0, t, walk=False, col=(K['b4'], K['b0']))
    hx_, hy_ = cx + 0.78 * s, cy - 0.05 * s
    disc(img, hx_, hy_, s * 0.16, K['white'])   # cérebro
    rng = np.random.default_rng(4)
    for f in range(int(40 * k)):   # fios verdes nos músculos (tórax, pernas, cabeça em volta do cérebro)
        a = rng.uniform(0, math.tau); d = rng.uniform(0.05, 0.3)
        px_, py_ = cx + math.cos(a) * d * s, cy + math.sin(a) * d * s
        rect(img, px_, py_, 2, 1, K['g3'])
    for f in range(int(16 * k)):
        a = rng.uniform(0, math.tau); d = rng.uniform(0.22, 0.38)
        rect(img, hx_ + math.cos(a) * d * s, hy_ + math.sin(a) * d * s, 1, 1, K['g3'])
    return (int(cx - 1.9 * s), int(cy - 1.4 * s), int(cx + 1.8 * s), int(cy + 1.5 * s))

def calendar_page(img, x, y, s, k, acc):
    if k <= 0: return None
    sc_ = 0.6 + 0.4 * ease(cl(k * 3)) if k < 0.34 else 1.0
    w, h = int(92 * sc_), int(44 * sc_)
    rect(img, x - w // 2 - 1, y - 1, w + 2, h + 2, K['ink']); rect(img, x - w // 2, y, w, h, K['white'])
    rect(img, x - w // 2, y, w, int(12 * sc_), K['f0'])
    for i in range(2): rect(img, x - 16 + i * 30, y - 4, 3, 8, K['ink'])
    if sc_ > 0.95: draw_text(img, s, x - tw(s, 2) // 2, y + 20, K['ink'], 2)
    return (x - w // 2 - 2, y - 5, x + w // 2 + 2, y + h + 2)

def kettle(img, x, t):
    rect(img, x - 15, GROUND - 62, 30, 22, K['ink']); rect(img, x - 14, GROUND - 61, 28, 20, K['st2'])
    rect(img, x - 10, GROUND - 58, 6, 12, K['white']); rect(img, x - 8, GROUND - 66, 16, 5, K['ink'])
    line(img, x + 14, GROUND - 54, x + 22, GROUND - 62, K['ink'], 3)
    for k in range(3):   # vapor
        a = (t * 0.8 + k / 3) % 1.0; rect(img, x + 22 + 2 * math.sin(t * 3 + k), GROUND - 64 - a * 18, 2, 2, K['white'])
    return (x - 16, GROUND - 84, x + 26, GROUND - 40)

def coffee(img, x, t):
    rect(img, x - 13, GROUND - 76, 26, 36, K['ink']); rect(img, x - 12, GROUND - 75, 24, 34, K['st0'])
    rect(img, x - 8, GROUND - 60, 16, 16, K['b4']); rect(img, x - 6, GROUND - 52, 12, 7, K['br0'])
    if int(t * 2) % 2: rect(img, x + 7, GROUND - 72, 2, 2, K['f0'])
    return (x - 14, GROUND - 77, x + 14, GROUND - 40)

def lantern_beam(img, inf, t, on=True):
    hx_, hy_ = J(inf, 'wrL')
    rect(img, hx_ - 2, hy_ - 3, 6, 5, K['ink']); rect(img, hx_ - 1, hy_ - 2, 4, 3, K['st1'])
    if on:
        for k in range(26):
            a = (k / 25 - 0.5) * 0.5
            for d in range(6, 60, 3):
                if (d + k + int(t * 12)) % 3 == 0: rect(img, hx_ + 4 + math.cos(a) * d, hy_ + 3 + math.sin(a) * d, 1, 1, K['f2'])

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
        tNa = W('Na', 'gancho') - t0; tCr = W('cresce', 'gancho') - t0; tAt = W('atacar', 'gancho') - t0
        tNa2 = W('Na', 'gancho', 1) - t0; tF = W('formigas', 'gancho') - t0; tE = W('E', 'gancho', 1) - t0; tO = W('O', 'gancho') - t0
        tT = W('testar', 'gancho') - t0
        if u < tNa2:   # cidade abandonada: o Remo de lanterna anda devagar; o infectado ao longe
            x = 46 + 9 * min(u, tNa2)
            pose = pose_for('walk', u * 0.6, t) if u < tCr - 0.3 else E.keyp([(0, pose_for('walk', u * 0.6, t)), (0.4, mixp(IDLE, LANT, 0.8)), (99, LANT)], u - (tCr - 0.3))
            if u >= tCr: pose = breathe(dict(pose), t)
            inf, bb = put(img, explorador, pose, x); occ.append(bb)
            lantern_beam(img, inf, t, u > tCr - 0.2)
            if tCr <= u < tAt + 0.2:   # raio X: fios crescendo no cérebro
                occ.append(xray_head(img, 178, 200, ease(cl((u - tCr) / 1.4)), t, acc))
            if u >= tAt - 0.1:   # silhueta ao longe que vira a cabeça de repente e some na sombra
                k = u - tAt
                head = (0.05, -0.9, 0.1) if k < 0.4 else (0.05, 0.9, 0.1)
                spose = P(head=head, chest=(0.2, 0, 0.15), armL=(0.1, 0.1, 0.2), armR=(0.05, 0.1, 0.2))
                if k < 1.9 or int(t * 20) % 2:
                    if k < 2.3:
                        inf2, bb2 = put(img, infectado, spose, 200, scale=0.5, flip=True, shadow=False); occ.append(bb2)
                        cx, cy = J(inf2, 'chest')
                        for j in range(6):   # fios finos dos ombros
                            a = -math.pi / 2 + (j - 2.5) * 0.35 + 0.1 * math.sin(t * 3 + j)
                            line(img, cx, cy - 6, cx + math.cos(a) * 12, cy - 6 + math.sin(a) * 10, K['g3'], 1)
                if k < 0.3: shake = 1
                wmood = 'wow'
        elif u < tE:   # na vida real... em formigas
            inf, bb = put(img, explorador, react(u, t, [tF - t0 * 0 - 0.1 if False else tF]), 56); occ.append(bb)
            k = cl((u - tNa2) / 1.6)
            occ.append(ant(img, lerp(290, 180, ease(k)), 236, 20, 0, t, walk=k < 1))
        elif u < tO:   # e o fungo nem entra no cérebro
            inf, bb = put(img, explorador, pose_for('look', u, t), 56); occ.append(bb)
            occ.append(xray_ant(img, 170, 220, 22, t, ease(cl((u - tE) / 1.2)), acc))
            hx_, hy_ = 170 + 0.78 * 22, 220 - 1
            if u - tE > 0.8: occ.append(panel(img, 'CÉREBRO OK', 128, 166, acc))
        else:   # o Remo puxa a máscara pro rosto: flash
            k = u - tO
            build = explorador if k < tT - tO + 0.15 else explorador_mask
            pose = E.keyp([(0, breathe(IDLE, t)), (0.6, breathe(IDLE, t)), (tT - tO - 0.2, MASKUP), (tT - tO + 0.15, MASKUP), (tT - tO + 0.6, LANT), (99, LANT)], k)
            if k > tT - tO + 0.6: pose = breathe(LANT, t)
            inf, bb = put(img, build, pose, 96); occ.append(bb)
            if abs(u - tT - 0.15) < 0.05: flash = 1
            if k > tT - tO + 0.6: lantern_beam(img, inf, t)
    elif cena == 'formiga':
        tMu = W('muda', 'formiga') - t0; tSo = W('sobe', 'formiga') - t0; tMo = W('morde', 'formiga') - t0
        tAl = W('morre', 'formiga') - t0; tTa = W('talo', 'formiga') - t0
        SX = 196; LEAFY = 178
        occ.append(stem(img, SX, GROUND, LEAFY - 6, t))
        occ.append(leaf(img, SX + 16, LEAFY, 16, 6, t=t * 0.3))
        occ.append(leaf(img, SX - 14, 214, 13, 5, t=t * 0.3 + 1))
        for i in range(5):   # trilha de formigas
            px_ = (40 + i * 34 + u * 22) % 200 + 20
            if i == 2 and u > tMu: continue
            occ.append(ant(img, px_, GROUND - 6, 8, 0, t + i * 0.3))
        inf, bb = put(img, explorador, pose_for('look', u, t) if u < tMo else react(u, t, [tMo + 0.3]), 44, scale=0.7); occ.append(bb)
        lantern_beam(img, inf, t, False)
        if u > tMu:   # a infectada sai da fila em zigue-zague, sobe o caule e morde a folha
            ax0 = (40 + 2 * 34 + tMu * 22) % 200 + 20
            if u < tSo:
                k = cl((u - tMu) / (tSo - tMu)); ax = lerp(ax0, SX - 2, k); ay = GROUND - 5 - 10 * abs(math.sin(k * 7)); ang = 0.5 * math.sin(k * 14)
            elif u < tMo:
                k = cl((u - tSo) / (tMo - tSo)); ax = SX - 1; ay = lerp(GROUND - 8, LEAFY + 6, ease(k)); ang = -math.pi / 2
            else:
                k = cl((u - tMo) / 0.5); ax = lerp(SX - 1, SX + 10, k); ay = LEAFY + 9; ang = lerp(-math.pi / 2, 0.15, k)
            dead = u > tAl; s = 10 if u < tMo else 11
            occ.append(ant(img, ax, ay, s, ang, t, walk=not dead and u < tMo + 0.5, inf=cl((u - tMu) / 3), dead=dead,
                           bite=cl((u - tMo - 0.4) / 0.3), stalk=eout(cl((u - tTa - 0.3) / 1.0))))
            if tMo + 0.4 < u < tAl:   # close na mandíbula travando
                cx, cy = 116, 196
                disc(img, cx, cy, 25, K['ink']); disc(img, cx, cy, 23, K['g1'])
                rect(img, cx - 23, cy - 12, 46, 5, K['g2'])
                b = cl((u - tMo - 0.5) / 0.35)
                ant(img, cx - 8, cy + 8, 13, -0.3, t, walk=False, bite=b, inf=1)
                line(img, cx + 18, cy - 4, SX + 6, LEAFY + 8, K['white'], 1)
                occ.append((cx - 26, cy - 26, cx + 26, cy + 26))
                if 0.98 < b < 1.0 or abs(u - tMo - 0.85) < 0.04: shake = 1
            if u > tAl: wmood = 'squint'
    elif cena == 'precisao':
        tN = W('norte', 'precisao') - t0; tV = W('vinte', 'precisao') - t0; tPa = W('palmo', 'precisao') - t0
        tMd = W('meio-dia', 'precisao') - t0; tPo = W('ponto', 'precisao') - t0
        k_sun = ease(cl((u - tMd + 0.6) / 1.4))
        sx_, sy_ = lerp(238, 214, k_sun), lerp(236, 164, k_sun)
        disc(img, sx_, sy_, 10, K['f1']); disc(img, sx_, sy_, 8, K['f2'])
        for j in range(8):
            a = j * math.pi / 4 + t * 0.5; rect(img, sx_ + math.cos(a) * 13, sy_ + math.sin(a) * 13, 2, 2, K['f2'])
        occ.append((int(sx_ - 15), int(sy_ - 15), int(sx_ + 15), int(sy_ + 15)))
        PX = 150; TOP = 162
        sh = int(lerp(60, 10, k_sun))   # sombra que encurta
        rect(img, PX, GROUND, -sh if False else 1, 1, K['ink'])
        img[GROUND:GROUND + 3, max(0, PX - sh):PX] = K['br0']
        occ.append(stem(img, PX, GROUND, TOP, t))
        for (ly, side) in ((176, 1), (196, -1), (222, 1), (240, -1)): occ.append(leaf(img, PX + side * 14, ly, 13, 5, t=t * 0.2 + ly))
        # régua vertical: 25 cm = 80 px
        RX = 108; cm = 3.2
        rect(img, RX - 1, GROUND - 92, 12, 92, K['ink']); rect(img, RX, GROUND - 91, 10, 91, K['f2'])
        for c in range(0, 29, 5): rect(img, RX, GROUND - int(c * cm), 6 if c % 10 == 0 else 4, 1, K['ink'])
        occ.append((RX - 2, GROUND - 93, RX + 12, GROUND))
        kN = ease(cl((u - tN) / 0.8))
        occ.append(compass(img, 64, 186, lerp(2.4, 0, kN) + 0.08 * math.sin(t * 5) * (1 - kN), acc))
        ay = GROUND - int(25 * cm) + 3
        ax = lerp(PX + 12, PX - 6, kN)   # desliza pro lado norte (esquerda = norte na bússola)
        occ.append(ant(img, ax - 4, ay, 8, math.pi if kN > 0.5 else 0, t, walk=False, dead=True, stalk=1.0))
        if u > tV:   # régua mede e trava
            kv = ease(cl((u - tV) / 0.9)); yv = GROUND - int(25 * cm * kv)
            rect(img, RX + 11, yv, 26, 2, acc); rect(img, RX + 10, yv, 2, GROUND - yv, acc)
            if kv >= 1:
                occ.append(panel(img, '25 CM', RX + 14, yv - 24, acc))
        if u > tPa:   # um palmo (20 cm) do lado da régua
            kp = ease(cl((u - tPa) / 0.5))
            if u < tMd: occ.append(hand(img, 82, GROUND, int(20 * cm * kp)))
        if u > tPo:   # alvo de mira sobre a formiga
            r = 12 + 3 * math.sin(t * 6)
            for a in np.linspace(0, math.tau, 40): rect(img, ax - 4 + math.cos(a) * r, ay + math.sin(a) * r, 1, 1, acc)
            for d in (-1, 1):
                rect(img, ax - 4 + d * (r - 4), ay, 8 * d if d > 0 else -8, 1, acc) if False else None
                line(img, ax - 4 + d * (r - 5), ay, ax - 4 + d * (r + 5), ay, acc, 1)
                line(img, ax - 4, ay + d * (r - 5), ax - 4, ay + d * (r + 5), acc, 1)
            occ.append((int(ax - 4 - r - 6), int(ay - r - 6), int(ax - 4 + r + 6), int(ay + r + 6)))
            wmood = 'wow'
    elif cena == 'calor':
        tTr = W('trinta', 'calor') - t0; tPe = W('Pesquisadores', 'calor') - t0; tCa = W('cada', 'calor') - t0; tPar = W('param', 'calor') - t0
        # termômetro: 20 -> 37 em "trinta e sete"; depois 30 -> 37 em 7 degraus
        if u < tCa: v = lerp(24, 37, ease(cl((u - tTr + 0.3) / 1.2)))
        else:
            kk = (u - tCa) / max(0.5, (tPar - tCa)); v = 30 + min(7, int(kk * 7 + 1e-6) + (1 if kk > 0 else 0)) if kk < 1 else 37
        occ.append(thermo(img, 208, 160, 76, v, 20, 40, acc, lbl=False))
        rect(img, 214, 196, 1, 1, acc)
        s_ = f'{int(round(v))}'; occ.append(panel(img, s_, 222 - tw(s_, 2) // 2 - 5, 240, acc))
        # prateleira de placas (6 x 4)
        for r_ in range(4): rect(img, 92, 178 + r_ * 20 + 7, 100, 3, K['st1'])
        off = 0.0
        if u > tCa:
            steps = min(7, int((u - tCa) / max(0.3, (tPar - tCa)) * 7) + 1)
            off = min(0.42, steps * 0.06)
        rng = np.random.default_rng(8); order = rng.permutation(24)
        cascade = cl((u - tPar) / 1.0) if u > tPar else 0
        for i in range(24):
            c, r_ = i % 6, i // 6
            on = 1.0
            if order[i] < off * 24: on = 0
            if r_ == 3 and cascade * 6 > c: on = 0
            if u < tTr and order[i] < 0: on = 0
            col = [K['g3'], K['f1'], K['b4'], K['f0']][i % 4]
            plate(img, 100 + c * 17, 180 + r_ * 20, on * (0.8 + 0.2 * math.sin(t * 3 + i)), col)
        occ.append((92, 172, 194, 262))
        inf, bb = put(img, remo, pose_for('strain', u, t) if u < tPe else react(u, t, [tCa + 0.2]), 52, scale=0.75); occ.append(bb)
        if u > tCa:
            occ.append(panel(img, '-6% POR GRAU', 82, 150 + 10, acc))
        if u > tPar: wmood = 'squint'
        if tPar < u < tPar + 0.3: shake = 1
    elif cena == 'febre':
        tFe = W('febre', 'febre') - t0; tPr = W('Pra', 'febre') - t0; tAg = W('aguentar', 'febre') - t0
        tCo = W('comandar', 'febre') - t0; tCx = W('complexo', 'febre') - t0; tE = W('E', 'febre', 1) - t0
        COB[0] = 0.25 + 0.05 * math.sin(t * 1.5)
        if u < tE:
            pose = breathe(P(armL=(0.5, 0.25, 1.4), armR=(0.5, 0.25, 1.4), head=(0.05, 0.15, 0)), t)
            if u > tCx: pose = pose_for('shrug', u, t)
            inf, bb = put(img, cobertor, pose, 64, scale=0.75); occ.append(bb)
            hx_, hy_ = J(inf, 'head')
            disc(img, hx_ - 1, hy_ - 13, 6, K['b3'], K['ink']); rect(img, hx_ - 4, hy_ - 15, 3, 1, K['white'])   # bolsa de gelo
            line(img, hx_ + 6, hy_ + 4, hx_ + 16, hy_ + 6, K['ink'], 3); line(img, hx_ + 6, hy_ + 4, hx_ + 15, hy_ + 6, K['white'], 1)   # termômetro na boca
            vT = 37 + 2 * ease(cl((u - tFe) / 1.2))
            rect(img, hx_ + 13, hy_ + 5, 2, 2, K['f0'])
            if u > tFe - 0.2 and u < tAg:
                occ.append(panel(img, f'{vT:.1f}'.replace('.', ',') + ' GRAUS', hx_ - 4, hy_ - 44 + 6, acc))
            # colônias em volta que somem com a febre
            if u < tAg:
                for i in range(8):
                    a = i * math.tau / 8 + t * 0.3; cx_, cy_ = 150 + math.cos(a) * 46, 214 + math.sin(a) * 30
                    gone = u > tFe + 0.15 * i
                    if not gone: plate(img, cx_, cy_, 0.9, [K['g3'], K['f1'], K['b4']][i % 3])
                    elif u < tFe + 0.15 * i + 0.2: disc(img, cx_, cy_, 7, K['white'])
                occ.append((98, 178, 202, 250))
            else:
                # o fungo resistente de óculos... encolhe quando aparece o cérebro humano
                s = 1.0 if u < tCo + 0.4 else lerp(1.0, 0.35, ease(cl((u - tCo - 0.4) / 0.8)))
                bob = 2 * math.sin(t * 5) if u < tCo else 0
                occ.append(fungus_drop(img, 130, 236 + bob, s, t))
                if u > tCo:
                    kb = eout(cl((u - tCo) / 0.8))
                    occ.append(big_brain(img, 196, 206, 30 * kb + 1, K['sk2'], K['sk0']))
                    disc(img, 150, 176, 2, K['br1'], K['ink'])
                    if kb > 0.9:
                        draw_text(img, 'FORMIGA', 120, 162, K['white'], 1); draw_text(img, 'HUMANO', 180, 244, K['white'], 1)
                        occ.append((118, 160, 160, 180)); occ.append((178, 242, 214, 252))
                if u > tCx + 0.7:   # X grande
                    E.stamp_x(img, 106, 196, 154, 248, K['f0']); occ.append((104, 194, 156, 250))
                    wmood = 'squint'
        else:   # nem na formiga: toma os músculos, cérebro intacto
            k = u - tE
            occ.append(xray_ant(img, 160, 212, 30, t, ease(cl((k - 0.8) / 1.6)), acc))
            hx_, hy_ = 160 + 0.78 * 30, 212 - 1.5
            if k > W('cérebro', 'febre', 1) - t0 - tE:
                r = 8 + 2 * math.sin(t * 6)
                for a in np.linspace(0, math.tau, 30): rect(img, hx_ + math.cos(a) * r, hy_ + math.sin(a) * r, 1, 1, K['white'])
                occ.append(panel(img, 'INTACTO', 176, 240, acc))
            if k > W('músculos', 'febre') - t0 - tE:
                occ.append(panel(img, 'MÚSCULOS', 76, 240, K['g3']))
            inf, bb = put(img, cobertor, pose_for('look', u, t), 46, scale=0.6); occ.append(bb)
    elif cena == 'placar':
        ts = [W('controla', 'placar'), W('aguenta', 'placar'), W('Zumbi', 'placar')]
        inf, bb = put(img, explorador, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('FORMIGA ZUMBI', 'ok'), ('CALOR HUMANO', 'meio'), ('GENTE ZUMBI', 'x')]
        rect(img, 62, 160, 176, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 84, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 72, y + 6, K['g3'])
                    elif who == 'meio': icon_meio(img, 72, y + 6, K['f2'])
                    else: icon_x(img, 72, y + 6, K['f0'])
        occ.append((60, 158, 240, 228))
        if t > W('Veredito', 'placar'):
            occ.append(ant(img, 196, 248, 8, 0, t, walk=False, inf=1))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tAc = W('Acordou', 'loop') - t0; tAch = W('achou', 'loop') - t0; tEr = W('Era', 'loop') - t0; tSe = W('segunda', 'loop') - t0
        tA = W('A', 'loop') - t0
        occ.append(coffee(img, 196, t)); occ.append(kettle(img, 236, t))
        if u < tAch:   # anda torto até a cafeteira, braços caídos
            k = cl((u - tAc + 0.5) / (tAch - tAc + 0.5))
            x = lerp(70, 150, k)
            wk = pose_for('walk', u * 0.5, t)
            pose = mixp(wk, dict(TORTO, legL=wk['legL'], legR=wk['legR']), 0.75)
            if int(u * 12) % 12 < 6: pose['blink'] = True
        elif u < tEr:   # se olha no reflexo da chaleira e leva um susto
            x = 150; pose = pose_for('recoil', u - tAch - 0.4, t) if u > tAch + 0.4 else breathe(TORTO, t)
        else:
            x = 150; kk = u - tSe
            pose = E.keyp([(0, breathe(IDLE, t)), (0.3, YAWN), (1.3, YAWN), (1.7, pose_for('look', u, t))], kk) if kk > 0 else breathe(TORTO, t)
            if 0.3 < kk < 1.3: pose['blink'] = True
        inf, bb = put(img, remo, pose, x); occ.append(bb)
        if u > tSe:
            occ.append(calendar_page(img, 98, 210, 'SEGUNDA', u - tSe, acc))
            if abs(u - tSe) < 0.08: shake = 2
        if u > tA:   # um esporo amarelo passa pela janela
            k = (u - tA) / 2.5; sx_, sy_ = lerp(36, 82, k), 178 + 6 * math.sin(k * 9)
            disc(img, sx_, sy_, 2, K['f1'], K['ink'])
            for j in range(3): rect(img, sx_ - 4 - j * 3, sy_ + math.sin(t * 8 + j), 1, 1, K['f2'])
            occ.append((int(sx_ - 4), int(sy_ - 4), int(sx_ + 4), int(sy_ + 4)))
            wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
