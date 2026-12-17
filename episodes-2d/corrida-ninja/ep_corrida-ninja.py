"""Correr de braços pra trás feito ninja — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: faixa de pano verde-musgo na testa (sem placa, sem símbolo), cachecol laranja comprido e sandálias de corda.
python3 ep_corrida-ninja.py --frames 1,9.5   |   python3 ep_corrida-ninja.py A END tag"""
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
for nome, cor in (('forest', '#2d6a4f'), ('dirt', '#a98467'), ('track', '#bc4b51'), ('skyc', '#cde4f0'), ('moss', '#6a994e')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('faixa', ['#2d6a4f', '#2d6a4f', '#6a994e', '#a8c686'])
aliens._m('corda', ['#6a4232', '#946244', '#a98467', '#e8c27e'])
aliens._m('regata', ['#946244', '#e07a44', '#ffd166', '#fbe2a0'])
aliens._m('short', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])

def ninja(P):
    """o Remo ninja: faixa de pano na testa e sandálias de corda (o cachecol é desenhado ao vento, em 2D)"""
    out, J_ = remo(P)
    hc, Rh = J_['head'], J_['Rhd']
    band = lambda p, c=hc + Rh @ V(0, 3.2, 0.4): np.maximum(sd_ell(p, c, V(7.7, 1.3, 7.9), Rh), -sd_ell(p, c, V(6.9, 4.0, 7.1), Rh))
    ex = [('faixa', band)]
    for s in 'LR':
        ex.append(('corda', lambda p, c=J_['ft' + s] + V(0, -1.6, 0): sd_ell(p, c, V(3.0, 0.9, 5.0))))
    return out + ex, J_

def atleta(P):
    """corredor genérico: regata amarela sem número nem marca, short azul"""
    out, J_ = remo(P)
    return [({'preto2': 'regata', 'preto': 'short'}.get(m, m), f) for m, f in out], J_

ACCS = dict(hook='#ffd166', ch1='#ffd166', ch2='#ef476f', ch3='#90e0ef', ch4='#06d6a0', score='#8ecae6', joke='#ef476f')
CH = dict(gancho='hook', recorde='ch1', bracos='ch2', vento='ch3', vacuo='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['recorde']: '1 RECORDE', S['bracos']: '2 BRAÇOS', S['vento']: '3 VENTO', S['vacuo']: '4 VÁCUO', S['placar']: 'PLACAR'}
LAB = [(0.0, W('A', 'gancho'), 'BRAÇO PRA TRÁS', 'MAIS RÁPIDO?', 'white'),
       (W('A', 'gancho'), W('O', 'gancho') - 0.1, 'A CIÊNCIA TESTOU', 'É O CONTRÁRIO', 'acc'),
       (W('O', 'gancho') - 0.1, S['recorde'], 'COBAIA: REMO', None, 'acc'),
       (S['recorde'] + 1.2, W('quarenta', 'recorde'), '100 METROS', 'EM 2009', 'white'),
       (W('quarenta', 'recorde'), W('E', 'recorde'), '44,7 KM/H', 'NO TRECHO MAIS VELOZ', 'acc'),
       (W('E', 'recorde'), S['bracos'], 'BRAÇOS', 'BALANÇANDO', 'acc'),
       (S['bracos'] + 1.2, W('Pesquisadores', 'bracos'), 'BRAÇO SEGURA', 'O TRONCO', 'acc'),
       (W('Pesquisadores', 'bracos'), W('Com', 'bracos'), 'MÃOS NAS', 'COSTAS: +3%', 'acc'),
       (W('Com', 'bracos'), S['vento'], 'NA CABEÇA', '+13%', 'acc'),
       (S['vento'] + 1.2, W('Só', 'vento'), 'AR: 13%', 'DA ENERGIA', 'acc'),
       (W('Só', 'vento'), S['vacuo'], 'BRAÇO ESCONDIDO', 'QUASE NADA', 'white'),
       (S['vacuo'] + 1.2, W('Num', 'vacuo'), '1 METRO ATRÁS', None, 'acc'),
       (W('Num', 'vacuo'), W('O', 'vacuo'), '-6,5%', 'DE OXIGÊNIO', 'acc'),
       (W('O', 'vacuo'), S['placar'], 'SE ESCONDER', 'FUNCIONA', 'white'),
       (S['placar'] + 1.2, W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'VEREDITO', 'POSSÍVEL', 'acc'),
       (S['loop'] + 0.3, W('Sem', 'loop'), 'NINJA NA TRILHA', None, 'white'),
       (W('Sem', 'loop'), W('A', 'loop'), 'SEM A MÃO', 'FREOU A CARA', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('contrário', 'gancho'), 0.35), (W('quarenta', 'recorde'), 0.6), (W('três', 'bracos'), 0.4),
                        (W('treze', 'bracos', 1), 0.25), (W('nada', 'vento'), 0.2), (W('seis', 'vacuo'), 0.55),
                        (W('Veredito', 'placar'), 0.45)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout

# ---------------- poses de corrida ----------------
def _run(lean, armsL, armsR, k):
    """quadro k (0..1) do ciclo de corrida; armsL/R = função da fase -> (balanço, abertura, cotovelo)"""
    s = math.sin(k * math.tau); c = math.cos(k * math.tau)
    return P(pel=(0.1 + lean * 0.5, 0.08 * s, 0), chest=(0.05 + lean * 0.6, -0.12 * s, 0), head=(-0.15 - lean * 0.8, 0.08 * s, 0),
             legL=(0.25 + 0.75 * s, 0.05, 0.35 + 0.9 * max(0, -c) + 0.4 * max(0, s)), legR=(0.25 - 0.75 * s, 0.05, 0.35 + 0.9 * max(0, c) + 0.4 * max(0, -s)),
             footL=0.3 * s, footR=-0.3 * s, armL=armsL(s), armR=armsR(s), hips_y=-1.5 + 1.2 * abs(c))
def run_ninja(u, per=0.42):
    k = (math.floor(u * 12) / 12 % per) / per
    return _run(0.6, lambda s: (-0.75 + 0.06 * s, 0.22, 0.15), lambda s: (-0.75 - 0.06 * s, 0.22, 0.15), k)
def run_normal(u, per=0.42):
    k = (math.floor(u * 12) / 12 % per) / per
    return _run(0.12, lambda s: (-0.9 * s, 0.12, 1.5), lambda s: (0.9 * s, 0.12, 1.5), k)
def run_back(u, wob=1.0, per=0.5):   # mãos atrás das costas: ombro e quadril giram mais
    k = (math.floor(u * 12) / 12 % per) / per
    p = _run(0.12, lambda s: (-0.75, 0.35, 1.4), lambda s: (-0.75, 0.35, 1.4), k)
    s = math.sin(k * math.tau)
    p['chest'] = (p['chest'][0], -0.3 * s * wob, 0.05 * s * wob); p['pel'] = (p['pel'][0], 0.2 * s * wob, 0)
    return p
def run_head(u, wob=1.0, per=0.5):   # mãos na cabeça
    k = (math.floor(u * 12) / 12 % per) / per
    p = _run(0.08, lambda s: (2.4, 0.9, 2.3), lambda s: (2.4, 0.9, 2.3), k)
    s = math.sin(k * math.tau)
    p['chest'] = (p['chest'][0], -0.35 * s * wob, 0.06 * s * wob); p['pel'] = (p['pel'][0], 0.22 * s * wob, 0)
    return p
FALL = P(pel=(0.7, 0, 0), chest=(0.5, 0, 0), head=(-0.6, 0, 0), armL=(-0.5, 0.25, 0.15), armR=(-0.5, 0.25, 0.15),
         legL=(-0.6, 0.05, 0.6), legR=(0.3, 0.05, 0.3), ground=False)
LIE = P(armL=(-0.2, 0.25, 0.3), armR=(-0.2, 0.25, 0.3), head=(0.2, 0, 0))

# ---------------- cenários ----------------
bands = E.bands
def build_forest():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'forest')])
    rng = np.random.default_rng(4)
    for k in range(30):   # copas lá atrás
        disc(img, rng.uniform(0, AW), rng.uniform(150, 200), rng.uniform(10, 20), K['moss'] if k % 3 else K['forest'])
    img[yy >= 238] = K['forest']; img[yy >= GROUND - 4] = K['dirt']; img[yy >= GROUND + 18] = K['br1']
    img[(yy >= GROUND - 4) & ((xx * 3 + yy * 7) % 17 == 0)] = K['br1']
    return img
def build_track():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (100, 'b2'), (150, 'f0'), (180, 'f1')])
    rect(img, 0, 196, AW, 40, K['st0'])   # arquibancada
    for r in range(4):
        for c in range(0, AW, 6): rect(img, c + (r % 2) * 3, 200 + r * 9, 3, 4, [K['b3'], K['f2'], K['br2'], K['st2']][(c // 6 + r) % 4])
    rect(img, 0, 236, AW, 4, K['white'])
    img[yy >= 240] = K['moss']; img[yy >= 248] = K['track']
    for y in (254, 270, 290): img[yy == y] = K['white']
    img[(yy >= 248) & ((xx + yy) % 19 == 0)] = K['f0']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'st0')])
    img[(yy > 100) & (yy < GROUND) & ((xx % 30 == 0) | (yy % 30 == 10))] = K['deep']
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 6] = K['st0']; img[yy >= GROUND + 30] = K['deep']
    return img
def build_tunnel():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'deep'), (150, 'st0')])
    for x in range(0, AW, 34): rect(img, x, 150, 2, GROUND - 150, K['st1'])   # nervuras do túnel
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 4] = K['st0']; img[yy >= GROUND + 30] = K['deep']
    return img
BG = dict(forest=build_forest(), track=build_track(), lab=build_lab(), tunnel=build_tunnel())
LUGAR = dict(gancho='forest', recorde='track', bracos='lab', vento='tunnel', vacuo='track', placar='lab', loop='forest')

def trees(img, t, speed, depth=0):
    """troncos passando em paralaxe (perto = rápido e escuro)"""
    for layer, (v, w, col, y0) in enumerate(((0.5, 8, K['br0'], 150), (1.0, 14, K['ink'], 140))):
        rng = np.random.default_rng(10 + layer)
        xs = rng.uniform(0, AW + 80, 6)
        for x in xs:
            X = (x - t * speed * v) % (AW + 80) - 40
            rect(img, X, y0, w, GROUND - 4 - y0 + 4, col)
            rect(img, X + 2, y0, 2, GROUND - y0, K['br1'] if layer == 0 else K['deep'])

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'forest':
        for k in range(14):   # folhas caindo
            x = (rng.uniform(0, AW) - t * 30 + 6 * math.sin(t * 2 + k)) % AW; y = (rng.uniform(150, GROUND) + t * 12) % (GROUND - 150) + 150
            rect(img, x, y, 2, 1, K['moss'])
    elif place == 'track':
        for k in range(24):   # torcida mexendo
            if (int(t * 6) + k) % 4 == 0: rect(img, k * 11 + 3, 198 + (k % 4) * 9, 3, 3, K['white'])
    elif place == 'tunnel':
        pass
    elif place == 'lab':
        for k in range(12):
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(150, GROUND) + t * 3) % (GROUND - 150) + 150
            img[int(y), int(x)] = K['st2']

# ---------------- objetos ----------------
def scarf(img, inf, t, strong=1.0):
    """cachecol laranja-queimado comprido que tremula atrás (o corredor vai pra direita)"""
    nx, ny = J(inf, 'neck')
    pts = []
    for i in range(14):
        k = i / 13
        pts.append((nx - 3 - k * 34 * (0.6 + 0.4 * strong), ny + 2 + k * 6 * (1.4 - strong) + (2 + 5 * strong) * k * math.sin(t * 16 * (0.5 + strong) - k * 6)))
    for a, b in zip(pts, pts[1:]): line(img, a[0], a[1], b[0], b[1], K['ink'], 4)
    for i, (a, b) in enumerate(zip(pts, pts[1:])): line(img, a[0], a[1], b[0], b[1], K['f1'] if i % 3 else K['br2'], 2)
    hx_, hy_ = J(inf, 'head')
    for k in range(2):   # pontas da faixa da testa
        line(img, hx_ - 5, hy_ - 4, hx_ - 14 - k * 3, hy_ - 4 + k * 4 + 2 * math.sin(t * 20 + k), K['moss'], 2)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (int(min(xs)) - 3, int(min(ys)) - 3, int(nx), int(max(ys)) + 3)

def speed_lines(img, t, y0, y1, n=10, col=None, v=300):
    rng = np.random.default_rng(3)
    for k in range(n):
        y = rng.uniform(y0, y1); L = rng.uniform(10, 26)
        x = (rng.uniform(0, AW) - t * v) % (AW + 40) - 20
        rect(img, x, y, L, 1, K['white'] if col is None else col)

def dust(img, x, k, n=12):
    if k < 0 or k > 0.7: return
    for i in range(n):
        a = math.pi + (i + 0.5) * math.pi / n; r = 6 + 26 * k
        rect(img, x + math.cos(a) * r, GROUND - 2 + math.sin(a) * r * 0.35, 3, 2, K['dirt'] if i % 2 else K['f2'])

def speedo(img, cx, cy, v, acc, vmax=50):
    disc(img, cx, cy, 26, K['ink']); disc(img, cx, cy, 24, K['deep'])
    for k in range(11):
        a = math.pi * 0.8 + k * math.pi * 1.4 / 10
        line(img, cx + math.cos(a) * 17, cy + math.sin(a) * 17, cx + math.cos(a) * 22, cy + math.sin(a) * 22, K['st2'], 1)
    a = math.pi * 0.8 + math.pi * 1.4 * cl(v / vmax)
    line(img, cx, cy, cx + math.cos(a) * 19, cy + math.sin(a) * 19, acc, 2); disc(img, cx, cy, 2, K['st2'])
    s = f'{v:.1f}'.replace('.', ','); draw_text(img, s, cx - tw(s, 2) // 2, cy + 6, K['white'], 2)
    return (cx - 27, cy - 27, cx + 27, cy + 27)

def car(img, x, y, t):
    b = int(t * 12) % 2
    rect(img, x - 1, y + 5 - b, 40, 12, K['ink']); rect(img, x, y + 6 - b, 38, 10, K['b3']); rect(img, x + 8, y - b, 20, 8, K['b3'])
    rect(img, x + 10, y + 1 - b, 7, 5, K['b4']); rect(img, x + 19, y + 1 - b, 7, 5, K['b4']); rect(img, x + 34, y + 8 - b, 4, 3, K['f2'])
    for wx in (x + 8, x + 30):
        disc(img, wx, y + 17, 4, K['ink']); rect(img, wx - 1 + (int(t * 20) % 2), y + 16, 2, 2, K['st2'])
    return (x - 2, y - 2, x + 40, y + 22)

def sign40(img, x, y):
    rect(img, x, y + 10, 2, 30, K['st1'])
    disc(img, x + 1, y, 12, K['white'], K['ink']); disc(img, x + 1, y, 10, K['f0']); disc(img, x + 1, y, 8, K['white'])
    draw_text(img, '40', x + 1 - tw('40', 1) // 2 - 1, y - 3, K['ink'], 1) if False else draw_text(img, '40', x - 6, y - 6, K['ink'], 2)
    return (x - 12, y - 13, x + 14, y + 40)

def top_view(img, cx, cy, ang, acc, show_arrows, cancel):
    """corredor visto de cima: quadril gira pra um lado, ombros pro outro"""
    def bar(a, L, col, w):
        L = L * 1.5; w = w + 2
        dx, dy = math.cos(a) * L, math.sin(a) * L * 0.55
        line(img, cx - dx, cy - dy, cx + dx, cy + dy, K['ink'], w + 2); line(img, cx - dx, cy - dy, cx + dx, cy + dy, col, w)
        return dx, dy
    hd = bar(ang, 22, K['st2'], 5)                      # quadril
    sd = bar(-ang, 28, K['b3'], 5)                      # ombros
    disc(img, cx + sd[0], cy + sd[1], 4, K['sk1'], K['ink']); disc(img, cx - sd[0], cy - sd[1], 4, K['sk1'], K['ink'])
    disc(img, cx, cy, 8, K['ink']); disc(img, cx, cy, 7, K['ink']); disc(img, cx + 1, cy - 1, 5, K['deep'])   # cabeça (cabelo)
    draw_text(img, 'QUADRIL', cx - tw('QUADRIL', 2) // 2, cy + 26, K['st2'], 2)
    draw_text(img, 'OMBRO', cx - tw('OMBRO', 2) // 2, cy - 40, K['b3'], 2)
    if show_arrows:
        s = 1 if ang > 0 else -1
        for (L, col, sgn, yo) in ((34, K['f0'], s, 16), (34, K['b3'], -s, -18)):
            x0 = cx - L * 0.5 * sgn; x1 = cx + L * 0.5 * sgn
            line(img, x0, cy + yo, x1, cy + yo, col, 2); line(img, x1, cy + yo, x1 - 4 * sgn, cy + yo - 3, col, 2); line(img, x1, cy + yo, x1 - 4 * sgn, cy + yo + 3, col, 2)
    if cancel:
        draw_text(img, '= 0', cx + 36, cy - 4, acc, 2)
    return (cx - 62, cy - 42, cx + 72, cy + 42)

def treadmill(img, x, t, v=1.0):
    rect(img, x - 34, GROUND - 6, 70, 8, K['ink']); rect(img, x - 33, GROUND - 5, 68, 6, K['st1'])
    for k in range(9): rect(img, x - 33 + ((k * 8 - t * 60 * v) % 68), GROUND - 5, 2, 6, K['st0'])
    rect(img, x + 30, GROUND - 50, 3, 46, K['st1']); rect(img, x + 26, GROUND - 54, 12, 6, K['ink']); rect(img, x + 27, GROUND - 53, 10, 4, K['b3'])
    return (x - 35, GROUND - 56, x + 40, GROUND + 2)

def pie(img, cx, cy, r, frac, acc, k=1.0):
    disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['st1'])
    m = (np.hypot(xx - cx, yy - cy) < r) & (((np.arctan2(yy - cy, xx - cx) + math.pi / 2) % math.tau) < math.tau * frac * k)
    img[m] = acc
    s = f'{int(round(frac * 100 * k))}%'
    draw_text(img, s, cx - tw(s, 2) // 2, cy + r + 4, K['white'], 2)
    return (cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 20)

def smoke(img, t, x0, x1, y0, y1, body, n=9, col=None):
    """linhas de fumaça vindo da direita e desviando do corpo (caixa body)"""
    col = K['st2'] if col is None else col
    bx0, by0, bx1, by1 = body; cy = (by0 + by1) / 2; hh = (by1 - by0) / 2 + 6
    for k in range(n):
        y = y0 + (y1 - y0) * k / (n - 1)
        for x in range(int(x0), int(x1), 2):
            if (x + int(t * 120)) % 14 < 6: continue
            d = 0
            if bx0 - 26 < x < bx1 + 6:
                f = math.exp(-((x - (bx0 + bx1) / 2) / 26) ** 2)
                if by0 - 6 < y < by1 + 6: d = (hh - abs(y - cy)) * f * (1 if y > cy else -1) if abs(y - cy) < hh else 0
            yy_ = y + d
            if not (bx0 - 2 < x < bx1 + 2 and by0 - 2 < yy_ < by1 + 2): rect(img, x, yy_, 2, 1, col)

def o2_meter(img, x, y, v, acc):
    rect(img, x - 1, y - 1, 22, 58, K['ink']); rect(img, x, y, 20, 56, K['deep'])
    h = int(54 * v); rect(img, x + 2, y + 55 - h, 16, h, acc)
    draw_text(img, 'O2', x + 10 - tw('O2', 2) // 2, y + 60, K['white'], 2)
    return (x - 2, y - 2, x + 22, y + 76)

def root(img, x, t):
    line(img, x - 12, GROUND - 2, x, GROUND - 7, K['br0'], 3); line(img, x, GROUND - 7, x + 10, GROUND - 2, K['br0'], 3)
    return (x - 14, GROUND - 10, x + 12, GROUND)

def fan(img, cx, cy, t, on):
    disc(img, cx, cy, 24, K['ink']); disc(img, cx, cy, 22, K['st0'])
    a0 = t * (14 if on else 0.5)
    for k in range(3):
        a = a0 + k * math.tau / 3
        line(img, cx, cy, cx + math.cos(a) * 18, cy + math.sin(a) * 18, K['st2'], 5)
    disc(img, cx, cy, 4, K['st1'], K['ink'])
    rect(img, cx - 3, cy + 22, 6, GROUND - cy - 22, K['st0']); rect(img, cx - 12, GROUND - 3, 24, 3, K['ink'])
    if on:
        for k in range(5):
            x = cx - 30 - ((t * 120 + k * 17) % 60); rect(img, x, cy - 12 + k * 6, 10, 1, K['white'])
    return (cx - 25, cy - 25, cx + 25, GROUND)

def front_sil(build, pose, s):
    im, info, bot = E.sprite(build, pose, s, 0.0)
    return im[..., 3] > 0, bot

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
        tF = w('feito'); tA = w('A'); tc = w('contrário'); tO = w('O')
        if u < tO:
            slow = 1.0 if u < tc else 0.55
            trees(img, t, 180 * slow)
            speed_lines(img, t, 160, 250, 8, v=300 * slow)
            pose = run_ninja(u, 0.42 / slow)
            inf, bb = put(img, ninja, pose, 130); occ.append(bb)
            occ.append(scarf(img, inf, t, 1.6 if u > tF else 1.0))
            if u > tA:   # o teste: cronômetro
                v = 1.0 if u < tc else 1.0 - 0.3 * ease(cl((u - tc) / 0.8))
                occ.append(hbar(img, 168, 176, 60 * v, acc, 'VELOC.'))
                if u > tc and int(t * 4) % 2: rect(img, 168 + 60 * v + 4, 180, 6, 2, K['f0'])
            wmood = 'wow' if u < tc else 'squint'
        else:
            k = u - tO
            if k < 0.07: flash = 1
            trees(img, t, 0)
            inf, bb = put(img, remo, pose_for('look', u, t), 120); occ.append(bb)
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'recorde':
        tq = w('quarenta'); tE = w('E'); tb = w('balançando')
        frozen = u > tb
        uu = u if not frozen else tb
        v = 44.7 * eout(cl((u - 1.5) / (tq - 1.5))) if u < tq + 1.2 else 44.7
        for k in range(4):   # faixas da pista correndo
            X = (k * 80 - uu * v * 4) % (AW + 40) - 20; rect(img, X, 262, 2, 8, K['white'])
        pose = run_normal(uu, 0.36)
        inf, bb = put(img, atleta, pose, 86); occ.append(bb)
        if not frozen: speed_lines(img, t, 170, 250, 6, v=v * 8)
        if frozen:   # congela e destaca os braços
            for s in 'LR':
                ex, ey = J(inf, 'el' + s); wx, wy = J(inf, 'wr' + s)
                if int(t * 6) % 2: disc(img, (ex + wx) / 2, (ey + wy) / 2, 9, acc);
                line(img, ex, ey, wx, wy, K['ink'], 3)
            img[150:152, :] = acc if int(t * 4) % 2 else img[150:152, :]
        occ.append(speedo(img, 188, 186, v, acc))
        if u > tq - 0.2:
            occ.append(sign40(img, 228, 214) if False else sign40(img, 150, 218))
            cx = 150 + 40 * ease(cl((u - tq) / 1.0)) - (0 if not frozen else 0)
            occ.append(car(img, min(cx, 188), 238, uu))
    elif cena == 'bracos':
        tP = w('Pesquisadores'); tt = w('torcer'); tC = w('Com'); t3 = w('três'); t13 = w('treze', 1)
        if u < tP:   # vista de cima
            ang = 0.45 * math.sin(math.floor(u * 12) / 12 * 5)
            occ.append(top_view(img, 136, 206, ang, acc, u > w('quadril') - 0.2, u > tt - 0.4))
            wmood = 'ok'
        else:
            on_head = u > tC
            wob = 1.0 + 0.8 * ease(cl((u - tP - 1.5) / 1.5))
            pose = run_head(u, wob) if on_head else run_back(u, wob)
            occ.append(treadmill(img, 66, t))
            inf, bb = put(img, remo, pose, 62, ground=GROUND - 6); occ.append(bb)
            if u > w('treze') - 0.1 and u < tC: occ.append(panel(img, '13 PESSOAS', 100, 150, K['white']))
            rows = [('NORMAL', 100, 0), ('COSTAS', 103, t3), ('CABEÇA', 113, t13)]
            for i, (lbl, val, ta) in enumerate(rows):
                if ta and u < ta - 0.05: continue
                if i == 0 and u < tP + 1.0: continue
                y = 174 + i * 30
                k = ease(cl((u - (ta or tP + 1.0)) / 0.5))
                wd = int(0.6 * val * k)
                rect(img, 112, y - 1, wd + 2, 10, K['ink']); rect(img, 113, y, wd, 8, acc if i else K['st2'])
                draw_text(img, str(int(round(val * k))), 118 + wd, y - 3, K['white'], 2)
                draw_text(img, lbl, 113, y + 11, K['white'] if i == 0 else acc, 2)
                occ.append((111, y - 4, 222, y + 25))
            wmood = 'squint' if u > t13 else 'ok'
    elif cena == 'vento':
        tS = w('Só'); tT = w('treze')
        if u < tS:
            pose = run_ninja(u, 0.42)
            inf, bb = put(img, ninja, pose, 96, ground=GROUND); occ.append(bb)
            smoke(img, t, 30, 250, 160, 250, bb)
            occ.append(scarf(img, inf, t, 1.8))
            if u > tT - 0.3: occ.append(pie(img, 196, 178, 18, 0.13, acc, ease(cl((u - tT + 0.3) / 0.8))))
        else:   # vista de frente: o braço escondido tira só uma faixa fina
            k = u - tS
            a_open, bot = front_sil(remo, P(armL=(0.05, 0.25, 0.2), armR=(0.05, 0.25, 0.2)), 0.8)
            a_hide, _ = front_sil(remo, P(armL=(-0.7, 0.08, 0.15), armR=(-0.7, 0.08, 0.15)), 0.8)
            X = int(135 - a_open.shape[1] / 2); Y = GROUND - bot
            ys, xs = np.nonzero(a_open | a_hide)
            reg = img[Y:Y + a_open.shape[0], X:X + a_open.shape[1]]
            reg[a_hide] = K['ink']
            diff = a_open & ~a_hide
            if int(t * 4) % 2: reg[diff] = acc
            else: reg[diff & ((np.indices(diff.shape).sum(0)) % 2 == 0)] = acc
            occ.append((X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1))
            smoke(img, t, 30, 250, 160, 250, (X + xs.min(), Y + ys.min(), X + xs.max(), Y + ys.max()), 7, K['b3'])
            if u > w('nada') - 0.2: occ.append(panel(img, '-3% DA ÁREA', 140, 168, acc) if False else panel(img, 'QUASE NADA', 92, 236, acc))
            wmood = 'squint' if u > w('nada') else 'ok'
    elif cena == 'vacuo':
        tN = w('Num'); tO = w('O'); ts = w('seis')
        for k in range(4):
            X = (k * 80 - u * 160) % (AW + 40) - 20; rect(img, X, 262, 2, 8, K['white'])
        front_b = atleta
        inf1, bb1 = put(img, front_b, run_normal(u + 0.2, 0.42), 170); occ.append(bb1)
        back_b = ninja if u > tO else remo
        pb = run_ninja(u, 0.42) if u > tO else run_normal(u, 0.42)
        inf2, bb2 = put(img, back_b, pb, 112); occ.append(bb2)
        if u > tO: occ.append(scarf(img, inf2, t, 0.5))
        for k in range(7):   # vento batendo no da frente
            y = 170 + k * 12
            for x in range(bb1[2] + 4, 250, 3):
                if (x + int(t * 150)) % 16 < 8: rect(img, x, y, 2, 1, K['white'])
        cx = (bb2[0] + bb2[2]) / 2; cy = (bb2[1] + bb2[3]) / 2
        m = ((xx - cx) / 28) ** 2 + ((yy - cy) / 52) ** 2
        ring = (m < 1.0) & (m > 0.85) & ((xx + yy + int(t * 10)) % 3 == 0)
        img[ring] = acc
        if u < tN:
            y = GROUND + 4; rect(img, bb2[2], y, bb1[0] - bb2[2], 1, K['white'])
            draw_text(img, '1 M', (bb2[2] + bb1[0]) // 2 - 8, y + 3, K['white'], 1) if False else None
        if tN <= u < tO + 1.5:
            v = 1.0 - 0.065 * ease(cl((u - ts) / 1.0))
            occ.append(o2_meter(img, 214, 156, v, acc) if False else o2_meter(img, 40, 184, v, acc))
            if u > ts: occ.append(panel(img, '-6,5%', 68, 154, acc))
        if u > tO + 0.6: wmood = 'ok'
    elif cena == 'placar':
        ts = [W('correr', 'placar'), W('Cortar', 'placar'), W('Correr', 'placar')]
        tv = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tv else 'look', u, t), 46); occ.append(bb)
        items = [('BRAÇO ATRÁS', 'meio'), ('CORTAR VENTO', 'x'), ('IR NO VÁCUO', 'ok')]
        rect(img, 76, 160, 162, 70, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 21; ep.text(img, nm, 82, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'meio': icon_meio(img, 228, y + 7, K['f2'])
                    elif who == 'x': icon_x(img, 228, y + 7, K['f0'])
                    else: icon_ok(img, 228, y + 7, K['moss'])
        occ.append((74, 158, 240, 232))
        if t > tv + 0.6: occ.append(panel(img, 'MAIS LENTO', 100, 238, acc))
        wmood = 'squint' if t > tv else 'ok'
    elif cena == 'loop':
        tT = w('tropeçou'); tS = w('Sem'); tA = w('A')
        if u < tT:
            trees(img, t, 160)
            inf, bb = put(img, ninja, run_ninja(u), 110); occ.append(bb)
            occ.append(scarf(img, inf, t, 1.4))
            rx = 260 - (u - (tT - 1.0)) * 150 if u > tT - 1.0 else 300
            occ.append(root(img, rx, t))
        elif u < tT + 0.6:   # congelado no ar, braços ainda pra trás
            trees(img, tT + t0, 0)
            k = (u - tT) / 0.6
            inf, bb = put(img, ninja, FALL, 120 + 20 * k, ground=GROUND - 22 + 18 * k * k); occ.append(bb)
            occ.append(scarf(img, inf, t, 0.8)); occ.append(root(img, 110, t))
            wmood = 'wow'
        else:   # de cara no chão
            trees(img, 0, 0)
            k = u - tT - 0.6
            if k < 0.3: shake = 2
            if k < 0.05: flash = 1
            dust(img, 196, k); dust(img, 150, k - 0.1)
            pose = breathe(LIE, t)
            inf, bb = put(img, ninja, pose, 160, rot=3, shadow=False); occ.append(bb)
            occ.append(root(img, 96, t))
            if u > tA:
                occ.append(fan(img, 222 if False else 60, 206, t, True) if False else fan(img, 212, 214, t, True))
                if int(t * 3) % 2: E.qmark(img, bb[2] - 10, bb[1] - 18, acc)
                wmood = 'squint'
            else: wmood = 'squint'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
