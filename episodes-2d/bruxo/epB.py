"""E se você pudesse virar um bruxo mutante? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Caçador original: cabelo branco, olhos amarelos, espada nas costas (nada da franquia).
python3 epB.py --frames 1,9.5   |   python3 epB.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo

E.COLS = list(E.COLS)
for nome, cor in (('g0', '#2f5a34'), ('g1', '#5e9a3e')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('cabeloB', ['#525a6a', '#8e98a8', '#d4dce6', '#d4dce6'])
aliens._m('olhoY', ['#fff8e7', '#fff8e7', '#fff8e7', '#fff8e7'])   # branco puro: só os olhos usam, pra achar e acender

def mutante(P):
    """o Remo mutado: cabelo branco e olhos amarelos"""
    out, J = remo(P)
    ic = [i for i, (m, f) in enumerate(out) if m == 'cabelo'][-3:]   # sem a franja: cabelo penteado pra trás, olhos à mostra
    out = [o for i, o in enumerate(out) if i not in ic]
    return [({'cabelo': 'cabeloB', 'eyeD': 'olhoY'}.get(m, m), f) for m, f in out], J

def find_eyes(img, bb):
    """posição dos olhos do caçador no quadro: os únicos pixels branco puro na cabeça"""
    x0, y0, x1, y1 = [int(v) for v in bb]
    sub = img[y0:y0 + 26, x0:x1]
    ys, xs = np.nonzero((sub == K['white']).all(-1))
    if len(ys): return [(x0 + x, y0 + y) for x, y in zip(xs, ys)]
    # olhos escondidos pela pose: acha o rosto (pele) no topo da cabeça e põe os olhos ali
    skin = np.zeros(sub.shape[:2], bool)
    for c in ('#bf8c5c', '#e0a47c', '#fbe2a0'): skin |= (sub == hx(c)).all(-1)
    ys, xs = np.nonzero(skin)
    if not len(ys): return None
    ty = ys.min(); row = xs[ys <= ty + 1]
    ex = x0 + int(row.max()) - 1; ey = y0 + int(ty) + 2
    return [(ex, ey), (ex - 1, ey), (ex - 4, ey)]

def light_eyes(img, pts, k=1.0, halo=False):
    if not pts or k <= 0.05: return
    cx = int(round(np.mean([p[0] for p in pts]))); cy = int(round(np.mean([p[1] for p in pts])))
    if not halo:   # com luz: olho de gato âmbar, pupila em fenda
        xs_ = sorted(set(p[0] for p in pts))
        for ex in (xs_[-1], xs_[0] if xs_[-1] - xs_[0] >= 3 else None):
            if ex is None: continue
            img[cy - 1:cy + 1, ex - 1:ex + 1] = K['f1']; img[cy - 1:cy + 1, ex] = K['ink']
        return
    for x, y in pts: img[y, x] = K['f2']
    img[cy, cx] = K['white']
    if halo:
        for x, y in pts:
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                if (img[y + dy, x + dx] != K['f2']).any(): img[y + dy, x + dx] = K['f1']

ACCS = dict(hook='#fbe2a0', fab='#7fe05a', ch1='#ffd24a', ch2='#ff6a4a', ch3='#ff5a8a', ch4='#5ad0ff', cost='#ffb040',
            score='#ffd24a', joke='#ffd24a')
CH = dict(gancho='hook', fabrica='fab', olhos='ch1', musculo='ch2', coracao='ch3', reflexo='ch4', preco='cost', placar='score', loop='joke')
S = ST
SEALS = {S['olhos']: '1 OLHOS', S['musculo']: '2 MÚSCULO', S['coracao']: '3 CORAÇÃO', S['reflexo']: '4 REFLEXO'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'BRUXO MUTANTE?', None, 'white'),
       (W('O', 'gancho') - 0.1, S['fabrica'], 'COBAIA: REMO', None, 'acc'),
       (S['fabrica'], W('Na', 'fabrica', 1), 'NA FICÇÃO', 'SÓ 3 EM 10 SOBREVIVEM', 'acc'),
       (W('Na', 'fabrica', 1), S['olhos'], 'TERAPIA GÊNICA', 'O VÍRUS ENTREGADOR', 'acc'),
       (S['olhos'] + 1.2, W('espelho', 'olhos'), 'GATO: 1/6 DA LUZ', None, 'acc'),
       (W('espelho', 'olhos'), W('E', 'olhos'), 'ESPELHO NO OLHO', 'SEGUNDA CHANCE', 'acc'),
       (W('E', 'olhos'), W('Teste', 'olhos'), '2015: COLÍRIO', '50 M NO ESCURO', 'white'),
       (W('Teste', 'olhos'), S['musculo'], 'TESTE CASEIRO', 'ARRISCADO E PASSAGEIRO', 'acc'),
       (S['musculo'] + 1.2, W('E', 'musculo'), 'MIOSTATINA', 'O FREIO DO MÚSCULO', 'acc'),
       (W('E', 'musculo'), S['coracao'], '2004: MUTAÇÃO', 'MÚSCULOS 2X MAIORES', 'white'),
       (S['coracao'] + 1.2, W('Atleta', 'coracao'), 'NORMAL: 60 A 100', 'BATIDAS POR MINUTO', 'acc'),
       (W('Atleta', 'coracao'), W('Esse', 'coracao'), 'ATLETA: ~40', 'RECORDE: 27', 'acc'),
       (W('Esse', 'coracao'), S['reflexo'], 'O TREINO ENTREGA', None, 'white'),
       (S['reflexo'] + 1.2, W('E', 'reflexo', 1), 'MENOS DE 0,1 S', 'QUEIMOU A LARGADA', 'acc'),
       (W('E', 'reflexo', 1), S['preco'], 'NENHUM GENE', 'ACELERA ISSO', 'white'),
       (S['preco'], W('Três', 'preco'), '4,25 MILHÕES', 'DE DÓLARES', 'acc'),
       (W('Três', 'preco'), W('E', 'preco', 1), '3 MUTAÇÕES', '~10 MILHÕES', 'acc'),
       (W('E', 'preco', 1), S['placar'], 'EDITAR BEBÊ', '3 ANOS DE PRISÃO', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'OS PEDAÇOS JÁ EXISTEM', 'acc'),
       (S['loop'], DURATION, 'PELO MENOS', 'TEM LANTERNA...', 'white')]
needle = N.needle_from([(0, 0.5), (W('Na', 'fabrica', 1), 0.55), (W('Teste', 'olhos'), 0.3), (W('E', 'musculo'), 0.45),
                        (W('Esse', 'coracao'), 0.8), (W('E', 'reflexo', 1), 0.05), (W('E', 'preco', 1), 0.1),
                        (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
GUARD = P(armL=(1.5, 0.2, 0.5), armR=(1.2, 0.4, 0.6), chest=(0.15, 0.1, 0), legL=(0.35, 0.1, 0.3), legR=(-0.3, 0.1, 0.3), head=(0.05, 0.1, 0))
PHONE = P(armL=(1.35, 0.15, 0.3), chest=(0.05, 0, 0), head=(0.05, 0.1, 0))
eout = ep.eout

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_forest(lit=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    if lit: bands(img, [(0, 'g0'), (150, 'g1'), (230, 'g0')])
    else: bands(img, [(0, 'ink'), (150, 'deep'), (230, 'ink')])
    rng = np.random.default_rng(8)
    for k in range(10):   # troncos
        x = int(rng.uniform(0, AW)); w = int(rng.uniform(7, 15))
        rect(img, x, 0, w, GROUND, K['br0'] if lit else K['deep'])
        rect(img, x, 0, 2, GROUND, K['br1'] if lit else K['purp'])
    for k in range(50):   # copas
        x, y = rng.uniform(0, AW), rng.uniform(0, 130)
        disc(img, x, y, rng.uniform(6, 12), (K['g1'] if k % 3 else K['g0']) if lit else (K['deep'] if k % 3 else K['ink']))
    floor(img, GROUND, 'g0' if lit else 'deep', 'ink', 'ink')
    for x in range(0, AW, 9):   # raízes e capim
        rect(img, x + (x * 7) % 5, GROUND - 3, 1, 3, K['g1'] if lit else K['purp'])
    return img
def build_track():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (120, 'b1'), (190, 'purp')])
    for r in range(4): rect(img, 0, 190 + r * 8, AW, 7, K['deep'] if r % 2 else K['purp'])
    floor(img, GROUND, 'f0', 'br0', 'ink')
    for y in (GROUND + 7, GROUND + 15): rect(img, 0, y, AW, 1, K['white'])
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b1']
    img[(yy % 40 == 0)] = K['b0']
    for x in range(0, AW, 54): rect(img, x, 0, 2, GROUND, K['b0'])
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
BG = dict(forest=build_forest(), forest_lit=build_forest(True), lab=build_lab(), track=build_track())
LUGAR = dict(gancho='forest', fabrica='lab', olhos='lab', musculo='lab', coracao='track', reflexo='track', preco='lab', placar='forest', loop='forest')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place.startswith('forest'):
        for k in range(14):   # vaga-lumes
            x = (rng.uniform(0, AW) + 10 * math.sin(t * 0.7 + k)) % AW; y = rng.uniform(140, 250) + 6 * math.sin(t * 1.3 + k * 2)
            if int(t * 3 + k) % 4: rect(img, x, y, 1, 1, K['f2'])

# ---------------- objetos ----------------
JOFF = 15   # as articulações do rig vêm ~15 px acima do desenho (calibrado com marcador nos olhos e na mão)
def J(inf, k):
    x, y = inf[k]; return (x, y + JOFF)
def eye_pos(inf):
    hx_, hy_ = J(inf, 'head'); return (hx_ + 4, hy_ + 3)

def seg(u, keys):
    """valor por quadros-chave com ease entre eles (12 fps, como a animação)"""
    u = math.floor(u * 12) / 12
    if u <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if u < b: return lerp(va, vb, ease((u - a) / (b - a)))
    return keys[-1][1]

def glow_eyes(img, ex, ey, k=1.0, halo=False, other=-5, big=False):
    """olhos de gato acesos: a pálpebra abre com k (0 a 1)"""
    if k <= 0.05: return
    h = 1 if k < 0.5 else 2
    if halo:
        for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3), (-2, -2), (2, -2), (-2, 2), (2, 2)):
            rect(img, ex + dx, ey + dy, 1, 1, K['f1'])
    w = 4 if big else 3
    rect(img, ex - 1, ey - h // 2, w, h, K['f2']); rect(img, ex, ey - h // 2, 1, 1, K['white'])
    rect(img, ex + other, ey - h // 2, w - 1, h, K['f2'] if big else K['f1'])   # o outro olho
    if big: rect(img, ex + other + 1, ey - h // 2, 1, 1, K['white'])

def sword(img, hx_, hy_, ang, t, L=36):
    """espada presa na mão (hx_, hy_); ang: 0 = pra frente, negativo = pra cima"""
    dx, dy = math.cos(ang), math.sin(ang); px_, py_ = -dy, dx
    bx, by = hx_ + dx * 4, hy_ + dy * 4; tx, ty = hx_ + dx * L, hy_ + dy * L
    line(img, bx, by, tx, ty, K['ink'], 4); line(img, bx, by, tx, ty, K['st1'], 2)
    line(img, bx + dx * 2, by + dy * 2, lerp(bx, tx, 0.75), lerp(by, ty, 0.75), K['white'], 1)
    line(img, bx + px_ * 5, by + py_ * 5, bx - px_ * 5, by - py_ * 5, K['ink'], 3)   # guarda
    line(img, bx + px_ * 4, by + py_ * 4, bx - px_ * 4, by - py_ * 4, K['br1'], 1)
    line(img, hx_, hy_, hx_ - dx * 5, hy_ - dy * 5, K['br0'], 3)   # cabo
    disc(img, hx_ - dx * 6, hy_ - dy * 6, 1.6, K['f2'])
    if int(t * 6) % 4 == 0: rect(img, tx - 1, ty - 1, 2, 2, K['white'])
    return (min(hx_, tx) - 6, min(hy_, ty) - 6, max(hx_, tx) + 6, max(hy_, ty) + 6)

def sheath(img, inf):
    """espada nas costas: só o cabo aparece por cima do ombro de trás"""
    nx, ny = J(inf, 'neck')
    a = math.radians(-120); dx, dy = math.cos(a), math.sin(a)
    bx, by = nx - 5, ny + 2
    line(img, bx, by, bx + dx * 12, by + dy * 12, K['ink'], 4); line(img, bx, by, bx + dx * 12, by + dy * 12, K['br0'], 2)
    line(img, bx - dy * 5 + dx * 2, by + dx * 5 + dy * 2, bx + dy * 5 + dx * 2, by - dx * 5 + dy * 2, K['br1'], 2)
    disc(img, bx + dx * 13, by + dy * 13, 1.6, K['f2'])

TROLL_EYE = [0, 0]
def troll(img, x, t, lit=True, eyes=1.0, roar=0.0, hit=0.0, reach=0.0):
    """monstro de musgo original, curvado e maior que o Remo, de frente pra esquerda.
    roar: boca aberta e braços pra cima; hit: recua do golpe; reach: estica o braço da frente"""
    gy = GROUND; br = math.sin(t * 2.2); x = x + 2 * math.sin(t * 0.9) + 8 * hit
    sy = 1.0 + 0.03 * br
    cx, cy = x + 4, gy - 50 * sy
    ol = K['ink']; c0, c1, c2 = (K['br0'], K['br1'], K['g1']) if lit else (K['deep'], K['purp'], K['purp'])
    def ell(x0, y0, rx, ry, col, out=True):
        m = (((xx - x0) / rx) ** 2 + ((yy - y0) / ry) ** 2) <= 1
        if out: img[((((xx - x0) / (rx + 1.2)) ** 2 + ((yy - y0) / (ry + 1.2)) ** 2) <= 1) & (yy < gy)] = ol
        img[m & (yy < gy)] = col
        return m
    # braço de trás
    sh2 = (cx + 14, cy - 18); h2 = (cx + 26, gy - 10 - 20 * roar)
    line(img, *sh2, *h2, ol, 9); line(img, *sh2, *h2, c0, 7)
    # pernas
    for lx in (-14, 6):
        rect(img, cx + lx - 1, gy - 16, 12, 16, ol); rect(img, cx + lx, gy - 15, 10, 15, c0)
    # corpo curvado
    ell(cx, cy + 4, 28, 34 * sy, c0)
    ell(cx - 8, cy - 20, 22, 16, c0)   # corcunda dos ombros
    ell(cx - 4, cy + 10, 18, 20, c1, out=False)   # barriga
    rng = np.random.default_rng(3)
    for k in range(26):   # musgo nas costas e ombros
        a = rng.uniform(math.pi * 1.05, math.pi * 1.95); r = rng.uniform(0.55, 1.0)
        disc(img, cx + math.cos(a) * 28 * r, cy + math.sin(a) * 34 * r, rng.uniform(2, 4), c2 if k % 3 else c1)
    for k in range(5):   # fios de musgo pendurados
        mx = cx - 20 + k * 10; line(img, mx, cy - 20, mx + 2 * math.sin(t * 2 + k), cy - 6 + (k % 2) * 4, c2, 1)
    # cabeça baixa, à frente
    hx_, hy_ = cx - 26, cy - 16 - 4 * roar
    ell(hx_, hy_, 15, 13, c0)
    ell(hx_ + 2, hy_ - 6, 11, 6, c2 if lit else c1, out=False)   # musgo na cabeça
    rect(img, hx_ - 14, hy_ - 4, 22, 2, ol)   # sobrancelha pesada
    mo = 2 + int(8 * roar)
    rect(img, hx_ - 11, hy_ + 3, 14, mo, K['ink'])
    if roar > 0.2:
        for k in range(4): rect(img, hx_ - 10 + k * 4, hy_ + 3, 2, 2, K['white']); rect(img, hx_ - 9 + k * 4, hy_ + 2 + mo - 2, 2, 2, K['white'])
    # braço da frente, comprido, com garras
    sh1 = (cx - 16, cy - 12); h1 = (cx - 40 - 26 * reach, gy - 8 - 34 * roar - 10 * reach)
    line(img, *sh1, *h1, ol, 10); line(img, *sh1, *h1, c0, 8)
    disc(img, *h1, 6, c1, ol)
    for k in range(3): line(img, h1[0] - 4, h1[1] - 3 + k * 3, h1[0] - 9, h1[1] - 4 + k * 3, K['st2'] if lit else K['purp'], 1)
    TROLL_EYE[:] = [int(hx_ - 7), int(hy_ - 1)]
    if eyes > 0: glow_eyes(img, int(hx_ - 7), int(hy_ - 1), eyes, halo=not lit, other=6, big=True)
    return (int(h1[0] - 10), int(hy_ - 16), int(cx + 34), gy)

def darken(img, mask=None, f=0.28):
    d = (img.astype(np.float32) * f).astype(np.uint8)
    if mask is None: img[:] = d
    else: img[~mask] = d[~mask]

def cauldron(img, x, y, t):
    disc(img, x, y, 22, K['ink']); rect(img, x - 26, y - 22, 52, 6, K['ink'])
    rect(img, x - 24, y - 20, 48, 3, K['st0'])
    for k in range(5):   # bolhas
        a = (t * 0.9 + k * 0.23) % 1.0
        disc(img, x - 16 + k * 8, y - 22 - a * 20, 2 + 2 * (1 - a), ep.ACC)
    rect(img, x - 18, y + 20, 6, 6, K['ink']); rect(img, x + 12, y + 20, 6, 6, K['ink'])
    return (x - 28, y - 46, x + 28, y + 26)

def virus(img, x, y, t, r=12, col=None, cargo=None, sick=True):
    col = col or K['f1']
    for k in range(10):   # espinhos
        a = k * math.tau / 10 + t * 0.6
        line(img, x + math.cos(a) * r, y + math.sin(a) * r, x + math.cos(a) * (r + 5), y + math.sin(a) * (r + 5), K['ink'], 2)
        disc(img, x + math.cos(a) * (r + 5), y + math.sin(a) * (r + 5), 1.5, col)
    disc(img, x, y, r, col, K['ink'])
    if sick: disc(img, x, y, r * 0.45, K['f0'], K['ink'])
    if cargo: rect(img, x - 6, y - 5, 12, 10, K['ink']); rect(img, x - 5, y - 4, 10, 8, K['g1'])
    return (x - r - 7, y - r - 7, x + r + 7, y + r + 7)

def gene_box(img, x, y):
    rect(img, x - 15, y - 8, 30, 15, K['ink']); rect(img, x - 14, y - 7, 28, 13, K['g1'])
    draw_text(img, 'GENE', x - tw('GENE', 1) // 2, y - 3, K['ink'], 1)

def cell(img, x, y, r, t):
    disc(img, x, y, r + 2, K['ink']); disc(img, x, y, r, K['purp']); disc(img, x + 2, y - 2, r * 0.82, K['haze'])
    disc(img, x + 4, y + 2, r * 0.38, K['deep'], K['ink'])
    return (x - r - 2, y - r - 2, x + r + 2, y + r + 2)

def cards(img, x0, y0, t, alive):
    for i in range(10):
        cx = x0 + (i % 5) * 26; cy = y0 + (i // 5) * 30
        on = i < alive or i in (1, 4, 8)
        rect(img, cx - 1, cy - 1, 20, 24, K['ink']); rect(img, cx, cy, 18, 22, K['st1'] if on else K['deep'])
        disc(img, cx + 9, cy + 8, 4, K['sk1'] if on else K['purp']); rect(img, cx + 4, cy + 14, 10, 6, K['b2'] if on else K['purp'])
    return (x0 - 2, y0 - 2, x0 + 4 * 26 + 20, y0 + 54)

def panel(img, s, x, y, col, sc=2):
    w = tw(s, sc) + 10; h = 7 * sc + 6
    rect(img, x - 1, y - 1, w + 2, h + 2, K['white']); rect(img, x, y, w, h, K['ink'])
    draw_text(img, s, x + 5, y + 3, col, sc)
    return (x - 1, y - 1, x + w + 1, y + h + 1)

def hbar(img, x, y, w, col, lbl):
    rect(img, x - 1, y - 1, w + 2, 12, K['ink']); rect(img, x, y, max(1, int(w)), 10, col)
    draw_text(img, lbl, x, y + 14, K['white'], 2)
    return (x - 1, y - 1, x + max(1, int(w)) + 1, y + 30)

def eye_section(img, cx, cy, t, acc):
    """corte do olho do gato: a luz entra, bate no espelho do fundo e volta"""
    disc(img, cx, cy, 30, K['ink']); disc(img, cx, cy, 28, K['st2']); disc(img, cx, cy, 24, K['haze'])
    for a in np.linspace(-1.0, 1.0, 30):   # espelho (tapete) no fundo
        rect(img, cx + math.cos(a) * 25, cy + math.sin(a) * 25, 2, 2, acc)
    rect(img, cx - 30, cy - 8, 5, 16, K['b3'])   # cristalino
    ph = (t * 0.8) % 1.0
    x_in = lerp(cx - 70, cx + 24, cl(ph / 0.5))
    line(img, cx - 70, cy, x_in, cy, K['f2'], 2)
    if ph > 0.5:   # volta
        line(img, cx + 24, cy, lerp(cx + 24, cx - 20, cl((ph - 0.5) / 0.4)), lerp(cy, cy - 10, cl((ph - 0.5) / 0.4)), K['white'], 2)
    return (cx - 72, cy - 32, cx + 32, cy + 32)

def dropper(img, x, y):
    rect(img, x - 5, y, 10, 16, K['ink']); rect(img, x - 4, y + 1, 8, 14, K['b3']); rect(img, x - 2, y - 7, 4, 7, K['f0'])
    return (x - 6, y - 8, x + 6, y + 17)

def silhouette(img, x, gy, h=16):
    disc(img, x, gy - h, 3, K['purp']); rect(img, x - 3, gy - h + 3, 6, h - 3, K['purp'])

def brake(img, x, y, press):
    rect(img, x - 1, y - 1, 46, 30, K['ink']); rect(img, x, y, 44, 28, K['st0'])
    py = y + 6 + int(10 * press)
    rect(img, x + 8, py, 28, 7, K['f0']); rect(img, x + 20, py + 7, 4, y + 28 - py - 7, K['st1'])
    s = 'MIOSTATINA'; draw_text(img, s, x + 22 - tw(s, 1) // 2, y + 31, K['white'], 1)
    return (x - 2, y - 2, x + 46, y + 40)

def ecg(img, x0, y0, w, h, t, bpm, acc):
    rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['st1']); rect(img, x0, y0, w, h, K['ink'])
    per = 60.0 / bpm; mid = y0 + h // 2
    prev = None
    for i in range(w):
        tt = t - (w - i) / 60.0
        ph = (tt % per) / per
        v = 0
        if 0.1 < ph < 0.13: v = -h * 0.38
        elif 0.13 < ph < 0.16: v = h * 0.25
        pt = (x0 + i, mid + v)
        if prev: line(img, prev[0], prev[1], pt[0], pt[1], K['g1'], 1)
        prev = pt
    s = f'{int(round(bpm))} BPM'; draw_text(img, s, x0 + w - tw(s, 2) - 4, y0 + 4, acc, 2)
    return (x0 - 3, y0 - 3, x0 + w + 3, y0 + h + 3)

def heart(img, x, y, t, bpm, acc):
    per = 60.0 / bpm; beat = 1.0 + 0.25 * math.exp(-((t % per) / per) * 10)
    E.heart_icon(img, x, y, 8 * beat, acc, K['ink'])

def tag(img, x, y, s, col):
    w = tw(s, 2) + 8
    rect(img, x - 1, y - 1, w + 2, 18, K['ink']); rect(img, x, y, w, 16, col); draw_text(img, s, x + 4, y + 2, K['ink'], 2)
    return (x - 1, y - 1, x + w + 1, y + 17)

def flask(img, x, y, col):
    rect(img, x - 3, y - 18, 6, 8, K['ink']); rect(img, x - 2, y - 17, 4, 7, K['st1'])
    disc(img, x, y, 10, K['ink']); disc(img, x, y, 9, col); disc(img, x - 3, y - 3, 2, K['white'])

def icon_ok(img, x, y, col):
    line(img, x - 5, y, x - 1, y + 4, col, 3); line(img, x - 1, y + 4, x + 6, y - 5, col, 3)
def icon_x(img, x, y, col):
    line(img, x - 5, y - 5, x + 5, y + 5, col, 3); line(img, x + 5, y - 5, x - 5, y + 5, col, 3)
def icon_meio(img, x, y, col):
    rect(img, x - 6, y - 1, 13, 3, col)

POINT = P(armL=(1.6, 0.15, 0.15), armR=(0.3, 0.3, 0.6), chest=(0.08, 0.15, 0), head=(0.0, 0.15, 0))
def react(u, t, beats, hold=1.1):
    """o Remo olha e aponta pra cada número novo (antecipa, aponta, segura e volta)"""
    base = pose_for('look', u, t)
    for b in beats:
        k = u - b
        if -0.2 < k < hold + 0.4:
            return E.keyp([(-0.2, base), (0.0, mixp(base, POINT, 0.3)), (0.2, POINT), (hold, POINT), (hold + 0.4, base)], k)
    return base

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    if cena == 'gancho' and 1.2 < u < W('O', 'gancho') - t0: place = 'forest_lit'
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'
    if cena == 'gancho':
        tO = W('O', 'gancho') - t0
        if u < tO:   # o caçador mutante: olhos acendem, a visão liga, ele saca a espada e enfrenta o monstro
            REV = 1.3                                   # começa a "ligar" a visão
            roar = seg(u, [(0, 0), (3.6, 0), (4.0, 1), (4.7, 1), (5.0, 0.2), (6.4, 0.2), (6.8, 0)])
            hit = seg(u, [(0, 0), (5.55, 0), (5.7, 1), (6.3, 0.4), (7.5, 0)])
            reach = seg(u, [(0, 0), (4.9, 0), (5.3, 1), (5.55, 1), (5.75, 0)])
            occ.append(troll(img, 206 - 8 * ease(cl((u - 2) / 3)), t, lit=True, eyes=1.0 if u > 0.2 else 0.0, roar=roar, hit=hit, reach=reach))
            RB = P(armL=(2.9, 0.2, 1.9), chest=(-0.1, 0.2, 0), head=(0.05, 0.2, 0), legL=(0.1, 0.1, 0.2))
            HIGH = P(armL=(2.6, 0.2, 0.4), armR=(1.1, 0.4, 0.8), chest=(-0.2, 0, 0), legL=(0.35, 0.1, 0.3), legR=(-0.3, 0.1, 0.3), head=(0.05, 0.1, 0))
            LOW = P(armL=(0.9, 0.2, 0.2), armR=(0.5, 0.5, 0.6), chest=(0.35, 0, 0), legL=(0.45, 0.1, 0.5), legR=(-0.35, 0.1, 0.4), head=(0.15, 0.1, 0))
            GLOW = mixp(GUARD, LOW, 0.35)
            alive = mixp(GUARD, GLOW, 0.5 + 0.5 * math.sin(t * 2.6))
            pose = E.keyp([(0, breathe(IDLE, t)), (1.9, breathe(IDLE, t)), (2.3, RB), (2.5, RB), (2.85, HIGH), (3.2, mixp(GUARD, LOW, 0.15)),
                           (3.45, GUARD), (5.2, alive), (5.45, HIGH), (5.62, LOW), (5.95, LOW), (6.5, GUARD), (tO, alive)], u)
            if 3.45 < u < 5.2 or u > 6.5: pose = mixp(pose, alive, 0.6)
            x = 66 + 14 * ease(cl((u - 3.3) / 1.6))
            inf, bb = put(img, mutante, pose, x); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            if u < 2.5: sheath(img, inf)
            else:
                ang = seg(u, [(2.5, 1.75), (2.85, 4.4), (3.2, 5.75), (3.45, 5.55), (5.2, 5.55), (5.45, 4.5), (5.62, 6.9), (5.95, 6.9), (6.5, 5.55)])
                if 3.45 < u < 5.2 or u > 6.5: ang += 0.07 * math.sin(t * 2.6)
                occ.append(sword(img, hx_, hy_, ang, t))
                if 5.6 < u < 5.75:   # faísca do golpe
                    for k in range(8):
                        a_ = k * math.tau / 8; rr = 4 + 10 * (u - 5.6) / 0.15
                        line(img, hx_ + 40, hy_ + 10, hx_ + 40 + math.cos(a_) * rr, hy_ + 10 + math.sin(a_) * rr, K['white'], 1)
                    flash = 1
            ex, ey = eye_pos(inf); eyes_px = find_eyes(img, bb)
            if u < REV + 0.7:   # escuro; a visão liga num círculo que cresce a partir dos olhos
                r = 320 * ease(cl((u - REV) / 0.7)) if u > REV else 0
                mask = ((xx - ex) ** 2 + (yy - ey) ** 2) <= r * r
                darken(img, mask)
            lid = seg(u, [(0, 0), (0.35, 0), (0.5, 1), (0.9, 1), (0.95, 0.3), (1.05, 1)])
            light_eyes(img, eyes_px, lid, halo=u < REV + 0.4)
            if u < REV + 0.7: glow_eyes(img, *TROLL_EYE, seg(u, [(0, 0), (0.7, 0), (0.85, 1)]), halo=True, other=6, big=True)
            wmood = 'wow'
        else:   # rebobina: o Remo normal, no escuro, tropeça numa raiz
            k = u - tO
            if k < 0.07: flash = 1
            blink = 0.0 if int(t * 1.7) % 4 == 0 else 1.0
            occ.append(troll(img, 236, t, lit=False, eyes=blink))
            trip = P(chest=(0.5, 0, 0.1), head=(0.2, 0, 0), armL=(1.3, 0.6, 0.3), armR=(1.0, 0.7, 0.4), legL=(0.7, 0.1, 0.6), legR=(-0.6, 0.1, 0.3))
            pose = E.keyp([(0, pose_for('walk', u, t)), (0.6, pose_for('walk', u, t)), (0.85, trip), (1.2, trip), (1.7, breathe(IDLE, t)), (9, breathe(IDLE, t))], k)
            if k > 1.7: pose = pose_for('look', u, t)
            xr = 60 + 30 * ease(cl(k / 0.9))
            inf, bb = put(img, remo, pose, xr); occ.append(bb)
            rect(img, 96, GROUND - 3, 16, 3, K['br0'])   # a raiz
            if u > W('testar', 'gancho') - t0: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'fabrica':
        tN = W('Na', 'fabrica', 1) - t0; tT = W('três', 'fabrica') - t0
        if u < tN:   # caldeirão com ervas, vírus e poções; 10 fichas, 3 ficam
            occ.append(cauldron(img, 70, 228, t))
            for i, (s, col) in enumerate((('ERVAS', K['g1']), ('VÍRUS', K['f1']), ('POÇÕES', K['b3']))):
                ta = 0.6 + i * 0.7
                if u > ta:
                    k = cl((u - ta) / 0.6); y = lerp(150, 200, ease(k))
                    if k < 1: occ.append(tag(img, 40 + i * 6, y, s, col))
            if u > 2.8:
                alive = 10 if u < tT else 0
                occ.append(cards(img, 120, 170, t, alive))
        else:   # o vírus entregador
            k = u - tN; tTi = W('tira', 'fabrica') - t0; tCo = W('coloca', 'fabrica') - t0; tEn = W('entrega', 'fabrica') - t0
            vx = 70 if u < tEn else lerp(70, 176, ease(cl((u - tEn) / 1.2)))
            vy = 200 + 4 * math.sin(t * 3)
            occ.append(cell(img, 200, 205, 34, t))
            sick = u < tTi + 0.3
            if not sick and u < tCo + 0.6:   # a peça da doença sai voando
                d = cl((u - tTi - 0.3) / 0.8); disc(img, 70 - 40 * d, vy - 30 * d, 5, K['f0'], K['ink'])
            occ.append(virus(img, vx, vy, t, 14, sick=sick, cargo=u > tCo + 0.5 and u < tEn + 1.3))
            if tCo - 0.2 < u < tCo + 0.5: gene_box(img, lerp(70, 70, 1), lerp(150, vy, cl((u - tCo + 0.2) / 0.7)))
            if u > tEn + 1.3: gene_box(img, 204, 207)
    elif cena == 'olhos':
        tEs = W('espelho', 'olhos') - t0; tE = W('E', 'olhos') - t0
        if u < tEs:   # luz que precisa: humano x gato
            occ.append(hbar(img, 70, 170, 150 * ease(cl((u - 1.2) / 0.8)), K['b3'], 'HUMANO'))
            occ.append(hbar(img, 70, 210, 25 * ease(cl((u - 2.0) / 0.6)), acc, 'GATO: 1/6'))
            inf, bb = put(img, remo, react(u, t, [1.2, 2.0]), 36); occ.append(bb)
        elif u < tE:
            occ.append(eye_section(img, 160, 205, t, acc))
            inf, bb = put(img, remo, react(u, t, [tEs + 0.2]), 36); occ.append(bb)
        else:   # colírio caseiro: arriscado
            img[:] = BG['forest']
            ambient(img, 'forest', t)
            for j, sx in enumerate((170, 196, 222)): silhouette(img, sx, GROUND - 2, 14 + j % 2 * 2)
            rect(img, 120, GROUND - 26, 1, 8, K['f2']); rect(img, 232, GROUND - 26, 1, 8, K['f2']); rect(img, 120, GROUND - 22, 113, 1, K['f2']); draw_text(img, '50 M', 176 - tw('50 M', 2) // 2, GROUND - 40, K['f2'], 2)
            inf, bb = put(img, remo, PHONE if u < tE + 2 else pose_for('look', u, t), 60); occ.append(bb)
            if u < tE + 2.5: occ.append(dropper(img, J(inf, 'wrL')[0] + 2, J(inf, 'wrL')[1] - 18))
            if u > W('Teste', 'olhos') - t0:
                rect(img, 118, 166, 116, 22, K['ink']); draw_text(img, 'ARRISCADO', 176 - tw('ARRISCADO', 2) // 2, 170, K['f0'], 2)
                occ.append((118, 166, 234, 188)); wmood = 'squint'
    elif cena == 'musculo':
        tC = W('camundongos', 'musculo') - t0; tE = W('E', 'musculo') - t0
        if u < tE:
            press = 1.0 if u < tC else 1.0 - ease(cl((u - tC) / 0.5))
            occ.append(brake(img, 170, 160, press))
            grow = 1 - press
            inf, bb = put(img, remo, pose_for('flex', (u % 2.2), t), 60, scale=0.8 + 0.08 * grow); occ.append(bb)
            if u > tC + 0.6:
                E.mouse(img, 176, 240, t, K['ink']); draw_text(img, '1X', 168, 246, K['white'], 2)
                m = 1.6
                rect(img, 206, 232, 22, 8, K['ink']); rect(img, 207, 233, 20, 7, K['st1'])
                rect(img, 200, 233, 8, 6, K['st1']); rect(img, 199, 235, 2, 2, K['sk2']); rect(img, 203, 230, 3, 3, K['sk2'])
                draw_text(img, '2X', 208, 246, acc, 2)
                occ.append((160, 226, 236, 262))
        else:
            k = u - tE
            occ.append(panel(img, '2004', 150, 160, acc))
            occ.append(hbar(img, 120, 196, 50, K['b3'], 'NORMAL'))
            occ.append(hbar(img, 120, 232, 100 * ease(cl((k - 1.5) / 1.0)) + 1, acc, '2X'))
            inf, bb = put(img, remo, react(u, t, [tE + 0.3, tE + 1.5]), 50); occ.append(bb)
    elif cena == 'coracao':
        tA = W('Atleta', 'coracao') - t0; tR = W('recorde', 'coracao') - t0
        bpm = 80 if u < tA else (lerp(80, 40, ease(cl((u - tA) / 1.0))) if u < tR else lerp(40, 27, ease(cl((u - tR) / 0.8))))
        occ.append(ecg(img, 110, 160, 130, 44, t, bpm, acc))
        heart(img, 175, 232, t, bpm, acc)
        inf, bb = put(img, remo, pose_for('walk', u * (bpm / 60.0), t), 60); occ.append(bb)
        occ.append((160, 220, 190, 246))
    elif cena == 'reflexo':
        tE = W('E', 'reflexo', 1) - t0
        if u < tE:   # o cronômetro: quem sai antes de 0,1 s queimou
            cyc = (u - 1.0) % 3.0
            ms = int(min(cyc, 0.2) * 1000) if u > 1.0 else 0
            s = f'0,{ms:03d} S'; occ.append(panel(img, s, 140, 168, acc if ms < 100 else K['white']))
            line_x = 140 + 40
            early = u > 1.0 and 0.06 < cyc < 1.0
            inf, bb = put(img, remo, pose_for('walk', cyc, t) if early else pose_for('look', u, t), 60 + (12 * cl((cyc - 0.06) / 0.4) if early else 0)); occ.append(bb)
            if u > 1.0 and 0.1 < cyc < 1.6:   # cartão vermelho e preto
                rect(img, 200, 200, 22, 30, K['ink']); rect(img, 201, 201, 20, 28, K['f0'])
                line(img, 201, 228, 220, 202, K['ink'], 4); occ.append((198, 198, 224, 232))
            if u > 1.0 and cyc < 0.15: disc(img, 30, 150, 6, K['white'])   # tiro de largada
        else:   # bate num muro de 0,1 s
            k = u - tE; cyc = k % 2.4
            rect(img, 180, 150, 40, GROUND - 150, K['ink']); rect(img, 182, 152, 36, GROUND - 152, K['st0'])
            for yb in range(152, GROUND, 10): rect(img, 182, yb, 36, 1, K['deep'])
            draw_text(img, '0,1 S', 200 - tw('0,1 S', 2) // 2, 200, acc, 2); occ.append((178, 148, 222, GROUND))
            xr = lerp(60, 158, cl(cyc / 1.0))
            inf, bb = put(img, remo, pose_for('walk', k * 1.6, t) if cyc < 1.0 else pose_for('recoil', cyc - 1.0, t), xr); occ.append(bb)
            wmood = 'squint'
    elif cena == 'preco':
        tT = W('Três', 'preco') - t0; tE = W('E', 'preco', 1) - t0
        for i, col in enumerate((K['g1'], K['f1'], K['b3'])):
            fx = 124 + i * 46; flask(img, fx, 236, col)
            ta = 0.4 + (0 if u < tT else 0.3 * i) + (0 if u < tT else tT)
            if (i == 0 or u > tT) and u > ta:
                y = lerp(150, 206, ease(cl((u - ta) / 0.4)))
                occ.append(tag(img, fx - 16, y, '4,25' if u < tT else '~3,3', K['f2']))
        occ.append((104, 150, 246, 250))
        inf, bb = put(img, remo, pose_for('shrug', u, t) if u > tE else react(u, t, [0.4, tT + 0.4]), 54); occ.append(bb)
        if u > tE:
            k = cl((u - tE) / 0.3); s = 'PRISÃO'
            rect(img, 110, 150, 130, 30, K['ink']); rect(img, 112, 152, 126, 26, K['f0'])
            draw_text(img, s, 175 - tw(s, 2) // 2, 158, K['white'], 2)
            if k < 1: flash = 1
            wmood = 'squint'
    elif cena == 'placar':
        ts = [W('coração', 'placar'), W('Músculo', 'placar'), W('Olhos', 'placar'), W('Reflexo', 'placar')]
        peek = 46 * ease(cl((u - 2.0) / 1.0)) * (1 - ease(cl((u - 12.0) / 1.0)))
        inf, bb = put(img, remo, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('CORAÇÃO', 'ok'), ('MÚSCULO', 'meio'), ('OLHOS', 'meio'), ('REFLEXO', 'x')]
        rect(img, 70, 156, 162, 84, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 162 + i * 19; ep.text(img, nm, 80, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 214, y + 7, K['g1'])
                    elif who == 'meio': icon_meio(img, 214, y + 7, K['f2'])
                    else: icon_x(img, 214, y + 7, K['f0'])
        troll(img, 308 - peek, t, lit=False, eyes=0.0 if int(t * 1.5) % 5 == 0 else 1.0, reach=-1.0)   # espia por trás do placar
        occ.append((68, 154, 234, 242))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tL = W('ligou', 'loop') - t0; tA = W('achou', 'loop') - t0
        pose = E.keyp([(0, breathe(IDLE, t)), (tL - 0.4, breathe(IDLE, t)), (tL, PHONE), (99, PHONE)], u)
        if u > tL + 0.3: pose = dict(pose, head=(0.05, 0.1 + 0.25 * math.sin((u - tL) * 1.8), 0))   # procura com o feixe
        if u > tA + 0.3: pose = pose_for('recoil', u - tA - 0.3, t) if u < tA + 1.5 else pose
        occ.append(troll(img, 212, t, lit=True, eyes=1.0, roar=seg(u, [(0, 0), (tA + 0.5, 0), (tA + 0.9, 1)])))
        inf, bb = put(img, remo, pose, 60); occ.append(bb)
        wx, wy = J(inf, 'wrL')
        if u > tL:   # só o feixe da lanterna ilumina
            sw = seg(u, [(tL, 0.45), (tA - 0.35, 0.45), (tA, 0.0)]) + (0.08 * math.sin((u - tL) * 2.2) if u < tA - 0.35 else 0.0)
            mask = (xx > wx) & (np.abs(yy - (wy + (xx - wx) * sw)) < 4 + (xx - wx) * 0.3)
            mask |= ((xx - bb[0] - 14) ** 2 + (yy - bb[1] - 30) ** 2) < 22 ** 2   # luz que volta no rosto do Remo
            darken(img, mask, 0.22)
            beam = img[mask].astype(np.uint16); img[mask] = np.minimum(beam + 22, 255).astype(np.uint8)
            rect(img, wx - 2, wy - 3, 4, 6, K['ink']); rect(img, wx + 2, wy - 1, 2, 2, K['white'])
        else:
            darken(img, None, 0.3)
        if u < tA: glow_eyes(img, *TROLL_EYE, 1.0 if int(t * 1.7) % 4 else 0.0, halo=True, other=6, big=True)
        if u > tA: wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
