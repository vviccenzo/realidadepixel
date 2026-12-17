"""Viver sem cabeça — motor 2D, narração edge-tts e legenda com efeito de leitura.
Lenda popular (mula), sem franquia. Nada de sangue nem corte à mostra: tocos com curativo, tom de humor.
python3 ep_sem-cabeca.py --frames 1,9.5   |   python3 ep_sem-cabeca.py A END tag"""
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

E.COLS = list(E.COLS)
for nome, cor in (('fire', '#ff7b25'), ('fire2', '#ffc040'), ('mule0', '#4a3e36'), ('mule1', '#6e5e52'), ('mule2', '#948474'),
                  ('mane', '#c87533'), ('silver', '#d8e0e8'), ('sep0', '#3a3020'), ('sep1', '#6a5a40'), ('sep2', '#a08860'),
                  ('sep3', '#c8b088'), ('sep4', '#e8d8b0'), ('straw', '#e9c46a'), ('xray', '#0c2440'), ('xray2', '#14385e'),
                  ('cyan', '#4cc9f0'), ('vein', '#3a6ad8'), ('roach', '#a86a3a'), ('roach2', '#d0945a'), ('olive', '#8ab17d'),
                  ('tile1', '#e8e4d8'), ('tile2', '#9aa8a0'), ('comb', '#e03030'), ('moon', '#f4ecc8'), ('field', '#1c3a2a'),
                  ('field2', '#2a5038'), ('smoke', '#8890a0')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
import rig

ACCS = dict(hook='#ff7b25', ch1='#e9c46a', ch2='#4cc9f0', ch3='#8ab17d', ch4='#ff7b25', score='#ff7b25', joke='#ff7b25')
CH = dict(gancho='hook', galo='ch1', como='ch2', barata='ch3', fogo='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['galo']: '1 GALO', S['como']: '2 COMO', S['barata']: '3 BARATA', S['fogo']: '4 FOGO'}
tO = W('O', 'gancho')
LAB = [(0.0, tO - 0.1, 'VIVER SEM', 'CABEÇA?', 'white'),
       (tO - 0.1, S['galo'], 'COBAIA: REMO', None, 'acc'),
       (W('Mas', 'galo'), W('Ele', 'galo'), '1945: GALO', 'SEM CABEÇA', 'acc'),
       (W('Ele', 'galo'), W('viajou', 'galo'), 'VIVEU MAIS', '18 MESES', 'acc'),
       (W('viajou', 'galo'), S['como'], 'VIROU RECORDE', None, 'white'),
       (S['como'] + 1.2, W('É', 'como'), 'SOBROU A BASE', 'DO CÉREBRO', 'acc'),
       (W('É', 'como'), W('O', 'como', 1), 'ELA MANDA', 'RESPIRAR', 'white'),
       (W('O', 'como', 1), W('Ele', 'como'), 'COMIA POR', 'CONTA-GOTAS', 'acc'),
       (W('Ele', 'como'), S['barata'], 'DE 1 KG PRA', '3,5 KG', 'acc'),
       (W('Sem', 'barata'), W('Ela', 'barata'), 'BARATA SEM', 'CABEÇA: SEMANAS', 'acc'),
       (W('Ela', 'barata'), W('cada', 'barata'), 'RESPIRA PELO', 'CORPO', 'white'),
       (W('cada', 'barata'), W('No', 'barata'), 'NERVOS EM', 'CADA PARTE', 'acc'),
       (W('No', 'barata'), S['fogo'], 'MORRE DE FOME', 'OU INFECÇÃO', 'white'),
       (S['fogo'] + 1.2, W('E', 'fogo', 1), 'FOGO?', 'NENHUM BICHO', 'acc'),
       (W('E', 'fogo', 1), W('morreu', 'fogo'), 'VIVER SEM CABEÇA', 'TEM PREÇO', 'white'),
       (W('morreu', 'fogo'), W('Pra', 'fogo'), 'MORREU', 'ENGASGADO', 'white'),
       (W('Pra', 'fogo'), S['placar'], 'PRECISA DE', 'CUIDADO DIÁRIO', 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'EM PARTE', 'O GALO FOI REAL', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.3), (W('morreu', 'galo'), 0.55), (W('dezoito', 'galo'), 0.65), (W('barata', 'barata'), 0.7),
                        (W('Nenhum', 'fogo'), 0.4), (W('morreu', 'fogo'), 0.35), (W('Veredito', 'placar'), 0.45)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
LANTERN = P(armL=(0.9, 0.25, 0.9), armR=(0.2, 0.2, 0.7), chest=(-0.05, 0.1, 0), head=(0.0, 0.25, 0.05), legL=(0.1, 0.1, 0.4), legR=(-0.05, 0.12, 0.5))
FISTS = P(armL=(0.8, 0.5, 1.9), armR=(0.8, 0.5, 1.9), chest=(0.15, 0, 0), head=(0.1, 0.1, 0), legL=(0.2, 0.15, 0.4), legR=(-0.1, 0.15, 0.4))
DROPPER = P(armL=(1.3, 0.2, 0.5), armR=(0.9, 0.3, 0.9), chest=(0.05, 0.1, 0), head=(0.15, 0.2, 0))

# ---------------- desenho básico ----------------
def ell(img, cx, cy, a, b, col, ol=None):
    if ol is not None:
        m = ((xx - cx) / (a + 1)) ** 2 + ((yy - cy) / (b + 1)) ** 2 < 1; img[m] = ol
    m = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1; img[m] = col

def sparkles(img, cx, cy, t, r=20, n=8, col=None):
    col = K['fire2'] if col is None else col
    for k in range(n):
        a = k * math.tau / n + t * 2.2; ph = (t * 1.7 + k * 0.37) % 1.0
        x = cx + math.cos(a) * r * (0.5 + 0.5 * ph); y = cy + math.sin(a) * r * (0.5 + 0.5 * ph)
        s = 2 if ph < 0.5 else 1
        rect(img, x - s, y, 2 * s + 1, 1, col); rect(img, x, y - s, 1, 2 * s + 1, col)

def flame(img, x, y, t, s=1.0):
    """chama laranja e amarela com miolo branco, tremulando a cada 2 quadros"""
    if s <= 0.05: return
    f = int(t * 15) % 2
    for k in range(7):   # línguas subindo
        ph = (t * 2.2 + k * 0.31) % 1.0
        disc(img, x + (k - 3) * 3 * s + 2 * math.sin(t * 9 + k), y - ph * 26 * s, (6 - 5 * ph) * s, K['fire'] if k % 2 else K['f0'])
    disc(img, x, y, (12 + f) * s, K['f0']); disc(img, x, y - 2 * s, (10 + f) * s, K['fire'])
    disc(img, x, y - 4 * s, 7 * s, K['fire2']); disc(img, x, y - 4 * s, 3.5 * s, K['white'])

def smoke(img, x, y, t, n=6, col=None):
    col = K['smoke'] if col is None else col
    for k in range(n):
        ph = (t * 0.7 + k / n) % 1.0
        disc(img, x + 4 * math.sin(t * 2 + k), y - ph * 30, 2 + 4 * ph, col)

def mule(img, cx, t, gallop=True, fl=1.0, stump=False, d=-1, speed=1.0):
    """mula marrom-acinzentada de crina cobre; no lugar da cabeça, chama (ou toco com curativo)"""
    ph = t * 9 * speed if gallop else 0.0
    bob = 3 * abs(math.sin(ph)) if gallop else math.sin(t * 2) * 0.6
    hipy = GROUND - 30 - bob; by = hipy - 8
    # rabo
    tx = cx - d * 34
    for k in range(6): disc(img, tx - d * k * 1.5, by - 4 + k * 3 + math.sin(t * 6 + k) * 1.5, 2.5, K['mane'])
    def leg(hx_, off, far):
        a = 0.55 * math.sin(ph + off) if gallop else 0.08 * math.sin(off)
        kx, ky = hx_ + math.sin(a) * 15 * -d, hipy + math.cos(a) * 15
        a2 = a - (0.6 * max(0.0, math.cos(ph + off)) if gallop else 0)
        fx, fy = kx + math.sin(a2) * 14 * -d, ky + math.cos(a2) * 14
        c = K['mule0'] if far else K['mule1']
        line(img, hx_, hipy, kx, ky, K['ink'], 7); line(img, kx, ky, fx, fy, K['ink'], 5)
        line(img, hx_, hipy, kx, ky, c, 5); line(img, kx, ky, fx, fy, c, 3)
        rect(img, fx - 3, fy - 1, 6, 3, K['silver'])
        if gallop and fy > GROUND - 3 and int(t * 12) % 2: sparkles(img, fx, GROUND - 2, t, 6, 4, K['fire2'])
    leg(cx + d * 20, 1.2, True); leg(cx - d * 20, 0.0, True)
    # corpo
    ell(img, cx, by, 34, 15, K['mule1'], K['ink'])
    ell(img, cx - 4, by - 5, 24, 7, K['mule2'])
    ell(img, cx, by + 8, 28, 5, K['mule0'])
    leg(cx + d * 22, 2.8, False); leg(cx - d * 18, 1.6, False)
    # pescoço até a chama
    nx0, ny0 = cx + d * 26, by - 6; nx1, ny1 = cx + d * 38, by - 26
    line(img, nx0, ny0, nx1, ny1, K['ink'], 14); line(img, nx0, ny0, nx1, ny1, K['mule1'], 11)
    for k in range(5): disc(img, lerp(nx0, nx1, k / 4) - d * 5, lerp(ny0, ny1, k / 4) - 3, 3, K['mane'])
    if stump:
        disc(img, nx1, ny1 - 2, 7, K['ink']); disc(img, nx1, ny1 - 2, 6, K['white'])
        rect(img, nx1 - 6, ny1 - 3, 12, 2, K['st2'])
    else:
        flame(img, nx1 + d * 2, ny1 - 6, t, fl)
    top = ny1 - 6 - 40 * fl if not stump else ny1 - 10
    return (int(cx - 42), int(top), int(cx + 46), GROUND)

def galo(img, cx, gy, t, s=1.0, head=False, walk=True, d=1, bandage=True, dark=False):
    """galo de penas brancas e cauda preta; sem cabeça: toco arredondado com curativo branco"""
    ph = t * 8 if walk else 0
    bob = abs(math.sin(ph)) * 2 * s if walk else 0
    by = gy - 20 * s - bob
    wh = K['sep4'] if not dark else K['deep']; gr = K['st1'] if not dark else K['purp']
    # cauda preta
    for k in range(4):
        a = -2.3 - k * 0.25
        line(img, cx - d * 10 * s, by - 2 * s, cx - d * 10 * s + math.cos(a) * -d * 14 * s, by + math.sin(a) * 14 * s, K['ink'], max(2, int(3 * s)))
    # pernas
    for k, off in ((0, 0), (1, math.pi)):
        a = 0.4 * math.sin(ph + off) if walk else 0
        fx = cx + (k * 4 - 2) * s + math.sin(a) * 9 * s * d
        line(img, cx + (k * 4 - 2) * s, by + 8 * s, fx, gy, K['straw'] if not dark else K['ink'], max(1, int(2 * s)))
        rect(img, fx - 3 * s, gy - 1, 6 * s, 2, K['straw'] if not dark else K['ink'])
    ell(img, cx, by, 14 * s, 11 * s, wh, K['ink'])
    ell(img, cx - d * 2 * s, by + 1 * s, 8 * s, 5 * s, gr)   # asa
    # pescoço
    nx, ny = cx + d * 9 * s, by - 14 * s
    line(img, cx + d * 6 * s, by - 6 * s, nx, ny, K['ink'], int(9 * s) + 2); line(img, cx + d * 6 * s, by - 6 * s, nx, ny, wh, int(9 * s))
    if head:
        disc(img, nx + d * 2 * s, ny - 4 * s, 6 * s, wh, K['ink'])
        for k in range(3): disc(img, nx + (k - 1) * 3 * s, ny - 10 * s, 2.2 * s, K['comb'])
        rect(img, nx + d * 7 * s, ny - 4 * s, 4 * s * d if d > 0 else 4 * s, 2 * s, K['straw'])
        rect(img, nx + d * 3 * s, ny - 6 * s, max(1, s), max(1, s), K['ink'])
        disc(img, nx + d * 4 * s, ny + 2 * s, 2 * s, K['comb'])
    else:
        disc(img, nx, ny - 2 * s, 5 * s, K['ink']); disc(img, nx, ny - 2 * s, 4 * s, wh)
        if bandage:
            rect(img, nx - 5 * s, ny - 4 * s, 10 * s, 3 * s, K['white']); rect(img, nx - 1 * s, ny - 6 * s, 2 * s, 6 * s, K['white'])
    return (int(cx - 26 * s), int(ny - (14 if head else 8) * s), int(cx + 22 * s), int(gy + 1))

def cockroach(img, cx, gy, t, walk=True, bandage=False, holes=0.0, nerves=0, belly_up=False, d=1, s=2.0):
    """barata estilizada marrom-caramelo, sem cabeça (toco ou curativo na frente)"""
    ph = t * 14 if walk else 0
    by = gy - 12 * s
    if belly_up:
        ell(img, cx, gy - 8 * s, 26 * s, 9 * s, K['roach'], K['ink'])
        for k in range(6):
            x = cx - 15 * s + k * 6 * s; a = math.sin(t * 6 + k) * 2 * s
            line(img, x, gy - 16 * s, x + a, gy - 26 * s, K['ink'], 3)
        return (int(cx - 28 * s), int(gy - 28 * s), int(cx + 28 * s), gy)
    for k in range(6):   # 6 patas alternadas
        x = cx - 14 * s + (k // 2) * 14 * s
        a = math.sin(ph + (k % 2) * math.pi + (k // 2)) * 4 * s
        line(img, x, by + 4 * s, x + a + (k // 2 - 1) * 4 * s, gy, K['ink'], 3)
    ell(img, cx, by, 26 * s, 9 * s, K['roach'], K['ink'])
    ell(img, cx - 4 * s, by - 3 * s, 18 * s, 4 * s, K['roach2'])
    for k in range(4): rect(img, cx - 18 * s + k * 9 * s, by - 8 * s, 1, 16 * s, K['ink'])   # segmentos
    fx = cx + d * 26 * s
    if bandage:
        rect(img, fx - 4, by - 6 * s, 8, 12 * s, K['ink']); rect(img, fx - 3, by - 5 * s, 6, 10 * s, K['white']); rect(img, fx - 4, by - 1, 8, 3, K['st2'])
    else:
        ell(img, fx - d * 1, by, 3 * s, 6 * s, K['roach2'], K['ink'])
    if holes > 0:   # furinhos que puxam ar
        for k in range(5):
            x = cx - 18 * s + k * 9 * s; disc(img, x, by + 3 * s, 1.5 * s, K['ink'])
            ph2 = (t * 1.5 + k * 0.2) % 1
            ay = by + 22 * s - ph2 * 14 * s
            rect(img, x, ay, 1, 6, K['white']); rect(img, x - 2, ay, 5, 1, K['white']); rect(img, x - 1, ay + 1, 3, 1, K['white'])
    for k in range(nerves):
        disc(img, cx - 14 * s + k * 14 * s, by - 1, 3 * s, K['olive'], K['white'])
    if nerves >= 2:
        line(img, cx - 14 * s, by - 1, cx - 14 * s + (nerves - 1) * 14 * s, by - 1, K['olive'], 2)
    return (int(cx - 30 * s), int(by - 12 * s), int(cx + 32 * s), gy + 1)

def calendar_flip(img, x, y, k, label, acc, t):
    rect(img, x - 1, y - 1, 102, 52, K['ink']); rect(img, x, y, 100, 50, K['white']); rect(img, x, y, 100, 12, acc)
    for j in (20, 76): rect(img, x + j, y - 4, 3, 8, K['ink'])
    draw_text(img, label, x + 50 - tw(label, 2) // 2, y + 24, K['ink'], 2)
    ph = (k * 6) % 1.0
    if 0 < k < 1:
        fx = x + 104 + ph * 24; fy = y + 4 + ph * 30
        w = int(20 * (1 - ph)) + 4
        rect(img, fx - w // 2, fy, w, 18, K['st2']); rect(img, fx - w // 2, fy, w, 4, acc)
    return (x - 2, y - 6, x + 130, y + 52)

def lungs_heart(img, cx, cy, t, acc, on):
    b = 1 + 0.15 * math.sin(t * 5) if on else 1
    ell(img, cx - 9, cy, 6 * b, 10 * b, K['comb'] if on else K['st0'], K['ink']); ell(img, cx + 9, cy, 6 * b, 10 * b, K['comb'] if on else K['st0'], K['ink'])
    hb = 1 + 0.25 * max(0, math.sin(t * 8)) if on else 1
    E.heart_icon(img, cx + 34, cy + 2, 5 * hb, K['comb'] if on else K['st0'], K['ink'])
    return (cx - 17, cy - 12, cx + 42, cy + 12)

def dropper(img, x, y, t, s=1.0, drip=True):
    """conta-gotas de vidro com bulbo vermelho"""
    disc(img, x, y - 20 * s, 6 * s, K['ink']); disc(img, x, y - 20 * s, 5 * s, K['comb'])
    rect(img, x - 3 * s, y - 16 * s, 6 * s, 18 * s, K['ink']); rect(img, x - 2 * s, y - 15 * s, 4 * s, 16 * s, K['b4'])
    rect(img, x - 1, y + 2 * s, 2, 4 * s, K['b4'])
    if drip:
        ph = (t * 1.5) % 1
        disc(img, x, y + 6 * s + ph * 12 * s, 1.5 * s, K['b4'])
    return (int(x - 7 * s), int(y - 27 * s), int(x + 7 * s), int(y + 20 * s))

def scale_box(img, cx, gy, kg, acc):
    rect(img, cx - 28, gy - 10, 56, 10, K['ink']); rect(img, cx - 27, gy - 9, 54, 8, K['st1'])
    s = (f'{kg:.1f}'.replace('.', ',') if kg % 1 else f'{int(kg)}') + ' KG'
    rect(img, cx - 26, gy + 2, 52, 18, K['ink']); draw_text(img, s, cx - tw(s, 2) // 2, gy + 5, acc, 2)
    return (cx - 29, gy - 11, cx + 29, gy + 21)

def book(img, x, y, t, acc, stamped):
    rect(img, x - 1, y - 1, 52, 40, K['ink']); rect(img, x, y, 50, 38, K['comb']); rect(img, x + 46, y, 4, 38, K['sep4'])
    rect(img, x + 6, y + 6, 34, 3, K['straw']); rect(img, x + 6, y + 28, 34, 3, K['straw'])
    if stamped:
        disc(img, x + 24, y + 19, 8, K['straw'], K['ink'])
        for k in range(5):
            a = -math.pi / 2 + k * math.tau / 5; rect(img, x + 24 + math.cos(a) * 4, y + 19 + math.sin(a) * 4, 2, 2, K['ink'])
    return (x - 2, y - 2, x + 52, y + 40)

def usa_map(img, x, y, k, t, acc):
    """mapa genérico do país (mancha) com pontinhos que acendem"""
    m = (((xx - x) / 54) ** 2 + ((yy - y) / 26) ** 2 < 1) & ~((((xx - x - 40) / 18) ** 2 + ((yy - y + 22) / 12) ** 2) < 1)
    img[m] = K['sep3']
    img[m & ~np.roll(m, 1, 0)] = K['sep1']
    pts = [(-40, -6), (-26, 8), (-10, -10), (4, 6), (18, -4), (30, 10), (40, -8)]
    n = int(len(pts) * cl(k))
    for i, (dx, dy) in enumerate(pts):
        if i < n: disc(img, x + dx, y + dy, 2.5, acc, K['ink'])
        if 0 < i < n: line(img, x + pts[i - 1][0], y + pts[i - 1][1], x + dx, y + dy, K['sep1'], 1)
    return (x - 56, y - 28, x + 56, y + 28)

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_field():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (140, 'b1'), (200, 'deep')])
    rng = np.random.default_rng(4)
    for k in range(40): img[int(rng.uniform(0, 200)), int(rng.uniform(0, AW))] = K['white']
    disc(img, 196, 178, 14, K['moon']); disc(img, 192, 175, 3, K['sep3'])
    hill = yy >= 232 + 8 * np.sin(xx * 0.03); img[hill] = K['field']
    floor(img, GROUND, 'field2', 'field', 'ink')
    # cerca
    for x in range(0, AW, 26): rect(img, x, GROUND - 26, 4, 26, K['br1'])
    rect(img, 0, GROUND - 20, AW, 3, K['br1']); rect(img, 0, GROUND - 10, AW, 3, K['br1'])
    return img
def build_farm():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'sep2'), (140, 'sep3')])
    # celeiro
    rect(img, 150, 186, 80, 76, K['sep1']); rect(img, 150, 186, 80, 3, K['sep0'])
    for k in range(20): rect(img, 150 + 40 - k * 2, 166 + k, k * 4, 1, K['sep1'])
    rect(img, 176, 220, 28, 42, K['sep0']); line(img, 176, 220, 204, 262, K['sep2'], 1); line(img, 204, 220, 176, 262, K['sep2'], 1)
    floor(img, GROUND, 'sep2', 'sep1', 'sep0')
    rng = np.random.default_rng(5)
    for k in range(60): img[int(rng.uniform(GROUND + 2, AH)), int(rng.uniform(0, AW))] = K['sep3']
    # moldura de foto antiga (fora da zona de texto)
    return img
def build_xray():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['xray']
    img[(yy % 16 == 0) | (xx % 16 == 0)] = K['xray2']
    floor(img, GROUND, 'xray2', 'xray', 'ink')
    return img
def build_kitchen():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (150, 'st0')])
    rect(img, 0, 168, AW, 60, K['br1'])   # armário visto de baixo
    for x in range(0, AW, 45): rect(img, x, 168, 2, 60, K['br0']); rect(img, x + 30, 196, 8, 3, K['st2'])
    rect(img, 0, 228, AW, 6, K['st2'])
    img[yy >= 234] = K['tile1']
    chk = ((xx // 22 + (yy - 234) // 10) % 2 == 0) & (yy >= 234)
    img[chk] = K['tile2']
    return img
def build_hotel():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (150, 'deep')])
    img[(xx % 18 == 0) & (yy < 236)] = K['ink']
    rect(img, 150, 170, 50, 40, K['ink']); rect(img, 152, 172, 46, 36, K['b0'])
    disc(img, 186, 182, 5, K['st2'])
    rect(img, 30, 228, 110, 20, K['purp']); rect(img, 30, 222, 22, 10, K['haze'])
    floor(img, GROUND, 'deep', 'ink', 'ink')
    return img
def build_office():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b1'), (230, 'b0')])
    img[(xx % 22 == 0) & (yy < 230)] = K['b0']
    rect(img, 120, 226, 120, 5, K['br2']); rect(img, 126, 231, 6, 31, K['br0']); rect(img, 230, 231, 6, 31, K['br0'])
    floor(img, GROUND, 'br1', 'br0', 'ink')
    return img
BG = dict(field=build_field(), farm=build_farm(), xray=build_xray(), kitchen=build_kitchen(), hotel=build_hotel(), office=build_office())
LUGAR = dict(gancho='field', galo='farm', como='xray', barata='kitchen', fogo='field', placar='field', loop='office')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'field':
        for k in range(10):   # vaga-lumes e brasas
            x = rng.uniform(0, AW) + 6 * math.sin(t * 0.8 + k); y = rng.uniform(180, 250) + 4 * math.cos(t + k)
            if (t * 1.3 + k * 0.3) % 1 < 0.5: rect(img, x, y, 1, 1, K['fire2'])
        for k in range(3):
            x = (k * 100 + t * 6) % (AW + 60) - 30; rect(img, x, 160 + k * 10, 34, 3, K['b2'])
    elif place == 'farm':
        for k in range(14):   # grão de filme antigo
            if int(t * 12 + k * 7) % 3 == 0: img[int(rng.uniform(150, AH)), int((rng.uniform(0, AW) + t * 50) % AW)] = K['sep4']
        if int(t * 12) % 9 == 0: rect(img, int(rng.uniform(40, 230) + t * 30) % AW, 150, 1, 120, K['sep1'])
    elif place in ('xray', 'office', 'hotel'):
        for k in range(10):
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(160, GROUND) + t * 4) % (GROUND - 160) + 160
            img[int(y), int(x)] = K['b2']
    elif place == 'kitchen':
        for k in range(8):
            x = (rng.uniform(0, AW) + t * 3) % AW; y = rng.uniform(236, 262)
            img[int(y), int(x)] = K['st0']

def gate(img, x, t, open_=0.0):
    rect(img, x - 4, GROUND - 40, 5, 40, K['br0']); rect(img, x + 46, GROUND - 40, 5, 40, K['br0'])
    w = int(44 * (1 - open_))
    for y in (GROUND - 34, GROUND - 22, GROUND - 10): rect(img, x + 1, y, w, 4, K['br2'])
    for k in range(3): rect(img, x + 4 + k * 16, GROUND - 34, 3, 28, K['br1']) if k * 16 < w else None
    line(img, x + 1, GROUND - 32, x + w, GROUND - 10, K['br1'], 2)

def photo_frame(img):
    for (x0, y0, x1, y1) in ((30, 152, 240, 156), (30, 152, 34, 268), (236, 152, 240, 268), (30, 264, 240, 268)):
        rect(img, x0, y0, x1 - x0, y1 - y0, K['sep4'])

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def redden(img, bb, inf):
    """o rosto do Remo fica vermelho de raiva"""
    hx_, hy_ = J(inf, 'head')
    x0, x1, y0, y1 = int(hx_ - 10), int(hx_ + 10), int(hy_ - 10), int(hy_ + 10)
    reg = img[max(0, y0):y1, max(0, x0):x1]
    sk = [hx('#bf8c5c'), hx('#e0a47c'), hx('#fbe2a0'), hx('#8a4e44')]
    to = [K['f0'], K['f1'], K['f1'], K['f0']]
    for a, b in zip(sk, to):
        m = np.all(reg == a, axis=-1); reg[m] = b

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    w = lambda word, k=0: W(word, cena, k) - t0
    if cena == 'fogo' and w('E', 1) <= u < w('Pra'): place = 'hotel'
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    if cena == 'gancho':
        tF = w('fogo')
        if u < tO:   # a mula galopa da direita pra esquerda; Remo treme atrás da porteira
            tr = (math.sin(t * 40) * 0.04) if u > 1.0 else 0
            pose = dict(LANTERN, chest=(LANTERN['chest'][0] + tr, LANTERN['chest'][1], LANTERN['chest'][2] + tr))
            inf, bb = put(img, remo, breathe(pose, t), 50); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            rect(img, hx_ - 3, hy_ - 2, 7, 9, K['ink']); rect(img, hx_ - 2, hy_ - 1, 5, 7, K['fire2'])
            gate(img, 38, t)
            fl = 0.8 + 0.6 * ease(cl((u - tF) / 0.6))
            x = 300 - ((u * 70) % 420) if u < tF - 0.4 else lerp(230, 168, ease(cl((u - tF + 0.4) / 1.2)))
            occ.append(mule(img, x, t, gallop=u < tF + 0.8, fl=fl))
            if u > tF: sparkles(img, x - 38, 196, t, 20, 8, K['fire2'])
            wmood = 'wow'
        else:   # rebobina: o Remo cobaia
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t) if k < 1.3 else pose_for('shrug', k, t), 70); occ.append(bb)
            if u > w('testar'): occ.append(panel(img, 'SEM CABEÇA', 108, 188, acc))
            else: occ.append(mule(img, 190, t, gallop=False, fl=0.7))
    elif cena == 'galo':
        tM = w('Mas'); tC = w('cortou'); tN = w('não'); tE = w('Ele'); tV = w('viajou'); tL = w('livro')
        if u < tM:   # parece impossível
            inf, bb = put(img, remo, pose_for('shrug', u, t), 90); occ.append(bb)
        else:
            photo_frame(img)
            if u < tE:
                rect(img, 96, 246, 26, 16, K['sep0']); rect(img, 96, 244, 26, 3, K['sep1'])   # cepo
                if u < tC:
                    occ.append(galo(img, 70 + 10 * math.sin(u), GROUND, t, 1.8, head=True, walk=True))
                elif u < tC + 1.0:   # nuvem de poeira cobre o corte (nada à mostra)
                    k = u - tC
                    if k < 0.3: line(img, 140, 190, 112, 240, K['sep0'], 4)
                    for q in range(9): disc(img, 108 + math.cos(q) * 16 * (0.5 + k), 230 + math.sin(q) * 10 * (0.5 + k), 9, K['white'], K['sep1'])
                    occ.append((80, 180, 150, 262))
                else:   # o galo anda sem cabeça (curativo)
                    x = lerp(70, 160, cl((u - tC - 1.0) / (tE - tC - 1.0)))
                    occ.append(galo(img, x, GROUND, t, 1.8, head=False, walk=True))
                    if u > tN: sparkles(img, x + 12, 196, t, 12, 5, K['white'])
            elif u < tV:   # 18 meses
                n = 1 + int(17 * ease(cl((u - tE - 0.4) / (tV - tE - 0.8))))
                occ.append(calendar_flip(img, 120, 172, cl((u - tE) / (tV - tE)), f'{n} MESES', acc, t))
                occ.append(galo(img, 72, GROUND, t, 1.6))
            else:   # viajou o país e virou recorde
                if u < tL:
                    occ.append(usa_map(img, 136, 206, (u - tV) / 1.6, t, acc))
                    occ.append(galo(img, 136 + 30 * math.sin(u * 1.5), GROUND - 2, t, 0.8))
                else:
                    occ.append(book(img, 150, 200, t, acc, u > tL + 0.4))
                    occ.append(galo(img, 92, GROUND, t, 1.7, walk=False))
                    if u > tL + 0.4: sparkles(img, 174, 218, t, 26, 8, K['straw'])
                wmood = 'wow'
    elif cena == 'como':
        tMa = w('machado'); tVe = w('veia'); tT = w('tronco'); tR = w('respirar'); tO1 = w('O', 1); tCo = w('comia'); tEl = w('Ele')
        if u < tO1:   # corte estilizado do pescoço
            cx = 96
            # contorno do galo grande, de raio X
            ell(img, cx, 232, 40, 26, K['xray2'], K['b3'])
            line(img, cx + 14, 214, cx + 24, 166, K['b3'], 18); line(img, cx + 14, 214, cx + 24, 166, K['xray2'], 14)
            disc(img, cx + 24, 166, 12, K['b3']); disc(img, cx + 24, 166, 10, K['xray2'])
            # veia grossa
            vc = K['vein'] if u > tVe else K['b2']
            line(img, cx + 20, 228, cx + 28, 168, vc, 4)
            if u > tVe and int(t * 4) % 2: line(img, cx + 20, 228, cx + 28, 168, K['b4'], 1)
            # tronco cerebral
            pulse = 1 + 0.2 * math.sin(t * 6) if u > tT else 1
            disc(img, cx + 20, 168, 6 * pulse, K['cyan'] if u > tT else K['b2'])
            # linha tracejada do machado, passando por cima
            if u > tMa:
                k = cl((u - tMa) / 0.6)
                for q in range(0, int(60 * k), 4): rect(img, cx - 6 + q, 152 + q * 0.12, 3, 2, K['white'])
            occ.append((54, 152, 168, 260))
            if u > tVe: draw_text(img, 'VEIA', 134, 200, K['vein'], 2); occ.append((132, 198, 168, 214))
            if u > tT and u < tR: draw_text(img, 'BASE DO', 134, 158, K['cyan'], 2); draw_text(img, 'CÉREBRO', 134, 174, K['cyan'], 2); occ.append((132, 156, 214, 190))
            if u > tR:
                occ.append(lungs_heart(img, 186, 216, t, acc, True))
                for q in range(6):
                    ph = (t * 1.5 + q / 6) % 1
                    rect(img, lerp(cx + 26, 172, ph), lerp(168, 208, ph), 2, 2, K['cyan'])
            wmood = 'wow' if u > tT else 'ok'
        elif u < tEl:   # anda no poleiro e come por conta-gotas
            rect(img, 60, 236, 150, 4, K['br1']); rect(img, 70, 240, 4, 22, K['br0']); rect(img, 196, 240, 4, 22, K['br0'])
            gx = 110 + 6 * math.sin(u * 2)
            occ.append(galo(img, gx, 236, t, 1.4, walk=True))
            if u > tCo - 0.2:
                nx, ny = gx + 9 * 1.4, 236 - 20 * 1.4 - 14 * 1.4
                occ.append(dropper(img, nx + 2, ny - 22, t, 1.3))
            occ.append((40, 160, 212, 262))
        else:   # engordou: de 1 kg pra 3,5
            k = ease(cl((u - tEl - 0.6) / 1.6))
            kg = 1 + 2.5 * k
            s = 1.0 + 0.7 * k
            bnc = 1 + 0.08 * math.sin(cl((u - tEl - 2.2) / 0.5) * math.pi * 3) * (u > tEl + 2.2) * (u < tEl + 2.7)
            occ.append(scale_box(img, 140, 238, kg if k < 1 else 3.5, acc))
            occ.append(galo(img, 140, 228, t, s * bnc, walk=False))
            inf, bb = put(img, remo, react(u, t, [tEl + 0.6]), 52); occ.append(bb)
            wmood = 'wow'
    elif cena == 'barata':
        tT = w('Tem'); tS = w('Sem'); tR = w('respira'); tF = w('fecha'); tC = w('cada'); tNo = w('No')
        if u < tT:   # Remo em dúvida
            inf, bb = put(img, remo, pose_for('look', u, t), 70); occ.append(bb)
            E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
        else:
            k = u - tT
            if u < tNo:
                x = 150 + 30 * math.sin(k * 0.7)
                walk = not (tR < u < tC + 1.5)
                occ.append(cockroach(img, int(x) if walk else 150, GROUND - 2, t, walk=walk, bandage=u > tF, holes=1.0 if tR < u < tC else 0.0,
                                     nerves=0 if u < tC else min(3, 1 + int((u - tC) / 0.45))))
                inf, bb = put(img, remo, pose_for('recoil', k, t) if k < 1.2 else pose_for('look', u, t), 48); occ.append(bb)
                if tS < u < tR:
                    occ.append(calendar_flip(img, 130, 160, cl((u - tS) / 1.4), 'SEMANAS', acc, t))
                if tF < u < tF + 0.6: sparkles(img, 176, GROUND - 14, t, 10, 6, K['white'])
            else:   # morre de fome ou infecção (barriga pra cima, cômico)
                occ.append(cockroach(img, 150, GROUND - 2, t, belly_up=True))
                inf, bb = put(img, remo, pose_for('shrug', u - tNo, t), 48); occ.append(bb)
                wmood = 'squint'
    elif cena == 'fogo':
        tN = w('Nenhum'); tE = w('E', 1); tM = w('morreu'); tPra = w('Pra'); tA = w('alguém', 1)
        if u < tE:   # mula de fogo; X vermelho; a chama apaga
            fl = 1.0 if u < tN + 0.8 else max(0.0, 1 - (u - tN - 0.8) / 0.4)
            occ.append(mule(img, 150, t, gallop=False, fl=fl, stump=fl <= 0.0))
            if u > tN:
                k = ease(cl((u - tN) / 0.3))
                line(img, 168, 166, lerp(168, 210, k), lerp(166, 208, k), K['comb'], 4)
                if k >= 1: line(img, 210, 166, 168, 208, K['comb'], 4)
                occ.append((164, 162, 214, 212))
            if u > tN + 0.8: smoke(img, 188, 200, t, 8)
            inf, bb = put(img, remo, pose_for('look', u, t), 48); occ.append(bb)
            wmood = 'squint' if u > tN else 'ok'
        elif u < tPra:   # quarto de hotel: o galo no escuro; tosse; abajur apaga
            lamp_on = u < tM + 1.2
            rect(img, 196, 208, 4, 30, K['ink']); rect(img, 186, 196, 24, 14, K['f1'] if lamp_on else K['purp'])
            if lamp_on:
                for yv in range(212, GROUND, 2):
                    wv = (yv - 210) * 0.6
                    rect(img, 198 - wv, yv, 1, 1, K['f1']); rect(img, 198 + wv, yv, 1, 1, K['f1'])
            rect(img, 176, 238, 44, 24, K['br0'])
            occ.append((176, 194, 222, 262))
            occ.append(galo(img, 110, GROUND - 14, t, 1.2, walk=False, dark=not lamp_on))
            if tM < u < tM + 1.6:   # tosse
                for q in range(3):
                    ph = ((u - tM) * 2 + q * 0.3) % 1
                    rect(img, 126 + ph * 14, 196 - q * 6, 4, 2, K['white'])
                shake = 1 if (u - tM) < 0.6 else 0
            wmood = 'squint' if u > tM else 'ok'
        else:   # a mula precisaria de cuidado: Remo com conta-gotas gigante
            occ.append(mule(img, 172, t, gallop=False, stump=True, d=-1))
            inf, bb = put(img, remo, breathe(DROPPER, t), 60); occ.append(bb)
            hx_, hy_ = J(inf, 'wrL')
            k = ease(cl((u - tPra - 0.4) / 0.6))
            occ.append(dropper(img, hx_ + 10, hy_ - 10 + 6 * (1 - k), t, 2.0, drip=u > tA))
    elif cena == 'placar':
        ts = [W('viver', 'placar'), W('Barata', 'placar'), W('Fogo', 'placar')]
        tV = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tV else 'look', u, t), 40); occ.append(bb)
        items = [('SEM CABEÇA', 'meio'), ('BARATA', 'ok'), ('FOGO', 'x')]
        rect(img, 64, 160, 172, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 70, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 224, y + 7, K['olive'])
                    elif who == 'meio': icon_meio(img, 224, y + 7, K['f2'])
                    else: icon_x(img, 224, y + 7, K['comb'])
        occ.append((62, 158, 238, 228))
        if t > tV: occ.append(galo(img, 160, GROUND, t, 1.0, walk=True))
        wmood = 'ok'
    elif cena == 'loop':
        tP = w('Perdeu'); tR = w('raiva'); tF = w('ficou'); tA = w('A')
        # computador travado
        rect(img, 176, 186, 52, 40, K['ink']); rect(img, 179, 189, 46, 32, K['b2'])
        a = t * 3; cx_, cy_ = 202, 205
        line(img, cx_ - 5, cy_ - 7, cx_ + 5, cy_ - 7, K['white'], 1); line(img, cx_ - 5, cy_ + 7, cx_ + 5, cy_ + 7, K['white'], 1)
        line(img, cx_ - 5, cy_ - 7, cx_ + 5, cy_ + 7, K['white'], 1); line(img, cx_ + 5, cy_ - 7, cx_ - 5, cy_ + 7, K['white'], 1)
        rect(img, 196, 226, 12, 4, K['ink'])
        occ.append((174, 184, 230, 230))
        if u < tP: pose = pose_for('look', u, t)
        else:
            f = int(t * 12) % 4
            pose = dict(FISTS, armL=(0.8 + 0.15 * (f % 2), 0.5, 1.9), armR=(0.8 + 0.15 * ((f + 1) % 2), 0.5, 1.9))
        inf, bb = put(img, remo, pose, 120); occ.append(bb)
        if u > tR: redden(img, bb, inf)
        if u > tF - 0.3:   # fumaça pelas orelhas
            hx_, hy_ = J(inf, 'head')
            if u < tA:
                smoke(img, hx_ - 8, hy_ - 2, t, 5); smoke(img, hx_ + 8, hy_ - 2, t + 0.5, 5)
            else:   # a fumaça vira chaminha
                flame(img, hx_, hy_ - 14, t, 0.55 * ease(cl((u - tA) / 0.5)))
            occ.append((int(hx_ - 16), int(hy_ - 34), int(hx_ + 16), int(hy_)))
        wmood = 'squint' if u > tR else 'ok'
        if u > tA: wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    occ = [o for o in occ if o]
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
