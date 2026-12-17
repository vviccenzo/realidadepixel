"""Ficar invisível — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada de franquia: sem capa de tecido, sem óculos escuros, sem ataduras. O "invisível" é o Remo só em contorno pontilhado.
python3 ep_invisivel.py --frames 1,9.5   |   python3 ep_invisivel.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp, blit
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('cyan', '#7fe3ff'), ('cyan2', '#3fb0d0'), ('cyan3', '#1e6e8a'), ('retina', '#ff5a5a'), ('copper', '#c87533'),
                  ('copper2', '#8a4a22'), ('trace', '#3a9a4a'), ('frog', '#b8f060'), ('frog2', '#7cc040'), ('silver', '#e8eef4'),
                  ('gold', '#ffc830'), ('night', '#0a1a2a'), ('fol0', '#0e2a1a'), ('fol1', '#1c4a2a'), ('fol2', '#2e7a3a'),
                  ('lamp', '#ffe8a0'), ('wave', '#ffb347')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('maca', ['#525a6a', '#8e98a8', '#d4dce6', '#fff8e7'])
aliens._m('maca2', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('luvab', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
aliens._m('faixa', ['#1e6e8a', '#3fb0d0', '#7fe3ff', '#7fe3ff'])
import rig
from rig import V, sd_box, rotz

MANGA = {15, 16, 20, 21, 22, 26}
LUV = {17, 18, 19, 23, 24, 25}

def invisivel_traje(P):
    """macacão cinza-claro com faixas diagonais ciano e luvas brancas"""
    out, J_ = remo(P)
    out = [(('maca' if i in MANGA else 'luvab' if i in LUV else {'preto2': 'maca', 'preto': 'maca2'}.get(m, m)), f)
           for i, (m, f) in enumerate(out)]
    Rch, ch = J_['Rch'], J_['chest']; Rp, pv = J_['Rpel'], J_['pelvis']
    R1 = Rch @ rotz(0.7); R2 = Rp @ rotz(0.7)
    extra = [('faixa', lambda p, c=ch + Rch @ V(-3.0, 0, 6.6): sd_box(p, c, (1.3, 12.5, 0.9), 0.4, R1)),
             ('faixa', lambda p, c=ch + Rch @ V(4.0, 0, 6.6): sd_box(p, c, (1.3, 12.5, 0.9), 0.4, R1)),
             ('faixa', lambda p, c=pv + Rp @ V(0, -3, 8.0): sd_box(p, c, (1.2, 8.0, 0.8), 0.4, R2))]
    return out + extra, J_

ACCS = dict(hook='#7fe3ff', ch1='#ff5a5a', ch2='#ffb347', ch3='#7cff8a', ch4='#7fe3ff', score='#ffd34d', joke='#7fe3ff')
CH = dict(gancho='hook', olho='ch1', capa='ch2', ra='ch3', precisaria='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['olho']: '1 OLHO', S['capa']: '2 CAPA', S['ra']: '3 RÃ', S['precisaria']: '4 PRECISA'}
tO = W('O', 'gancho')
LAB = [(0.0, W('Mas', 'gancho'), 'INVISÍVEL', 'NINGUÉM TE VÊ', 'white'),
       (W('Mas', 'gancho'), tO - 0.1, 'PEGADINHA:', 'FICA CEGO', 'acc'),
       (tO - 0.1, S['olho'], 'COBAIA: REMO', None, 'acc'),
       (S['olho'] + 1.2, W('Pra', 'olho'), 'LUZ PASSA', 'DIRETO', 'white'),
       (W('Pra', 'olho'), W('Se', 'olho'), 'RETINA', 'SEGURA A LUZ', 'acc'),
       (W('Se', 'olho'), S['capa'], 'LUZ ATRAVESSA', '= CEGO', 'acc'),
       (S['capa'] + 1.2, W('doze', 'capa'), '2006', 'CAPA DE COBRE', 'acc'),
       (W('doze', 'capa'), W('Só', 'capa'), '12 CENTÍMETROS', None, 'white'),
       (W('Só', 'capa'), S['ra'], 'SÓ MICRO-ONDAS', 'E NO PLANO', 'acc'),
       (S['ra'] + 1.2, W('esconde', 'ra'), 'RÃ DE VIDRO', None, 'white'),
       (W('esconde', 'ra'), W('Assim', 'ra'), '90% DO SANGUE', 'NO FÍGADO', 'acc'),
       (W('Assim', 'ra'), W('Mas', 'ra'), 'TRANSPARÊNCIA', '2 A 3 VEZES', 'acc'),
       (W('Mas', 'ra'), S['precisaria'], 'O FÍGADO', 'CONTINUA LÁ', 'white'),
       (S['precisaria'] + 1.2, W('menos', 'precisaria'), 'CORPO', 'TRANSPARENTE...', 'white'),
       (W('menos', 'precisaria'), W('Ou', 'precisaria'), 'SÓ A RETINA', 'FICA ESCURA', 'acc'),
       (W('Ou', 'precisaria'), S['placar'], '2 PONTINHOS', 'NO AR', 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'O OLHO APARECE', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('cego', 'gancho'), 0.35), (W('Se', 'olho'), 0.15), (W('desviaram', 'capa'), 0.35),
                        (W('Só', 'capa'), 0.2), (W('Assim', 'ra'), 0.3), (W('invisível', 'ra'), 0.15), (W('perceber', 'precisaria'), 0.05),
                        (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
WAVE = P(armL=(0.4, 1.3, 1.4), armR=(0.1, 0.15, 0.4), chest=(0.0, 0.1, 0.05), head=(0.0, 0.2, 0.05))
WAVE2 = P(armL=(0.4, 1.1, 1.0), armR=(0.1, 0.15, 0.4), chest=(0.0, 0.1, -0.03), head=(0.0, 0.2, 0.0))

# ---------------- o "fantasma de pontilhado" ----------------
def put_ghost(img, build, pose, x, gone=1.0, scale=0.8, yaw=None, col=None, ground=GROUND, show=True, fill=False):
    """gone=0: corpo inteiro; gone=1: só o contorno pontilhado. Some de baixo pra cima."""
    col = K['cyan'] if col is None else col
    im, info, bot = E.sprite(build, pose, scale, E.YAW if yaw is None else yaw)
    X = int(round(x - im.shape[1] / 2)); Y = int(round(ground - bot))
    a = im[..., 3] > 0
    ys, xs = np.nonzero(a)
    if not len(ys): return {}, None
    top, yb = ys.min(), ys.max()
    thr = yb - gone * (yb - top + 1)   # linhas acima de thr ainda sólidas
    rows = np.arange(im.shape[0])[:, None]
    solid = a & (rows <= thr)
    sp = im.copy(); sp[..., 3] = np.where(solid, 255, 0)
    blit(img, sp, X, Y)
    inner = a & np.roll(a, 1, 0) & np.roll(a, -1, 0) & np.roll(a, 1, 1) & np.roll(a, -1, 1)
    edge = a & ~inner & ~solid
    if show and fill:   # corpo transparente: pontilhado ralo por dentro
        fy, fx = np.nonzero(inner & ~solid & ((np.arange(im.shape[0])[:, None] + np.arange(im.shape[1])[None, :]) % 3 == 0))
        Ys, Xs = Y + fy, X + fx; m = (Ys >= 0) & (Ys < AH) & (Xs >= 0) & (Xs < AW)
        img[Ys[m], Xs[m]] = K['cyan3']
    if show:
        ey, ex = np.nonzero(edge)
        ok = ((ey + ex) % 2 == 0)
        Ys, Xs = Y + ey[ok], X + ex[ok]
        m = (Ys >= 0) & (Ys < AH) & (Xs >= 0) & (Xs < AW)
        img[Ys[m], Xs[m]] = col
        if 0 < gone < 1:   # linha da varredura
            r = int(thr) + 1
            cs = np.nonzero(a[min(r, im.shape[0] - 1)])[0]
            for c in cs:
                if 0 <= Y + r < AH and 0 <= X + c < AW: img[Y + r, X + c] = K['white']
    tb = (X + xs.min(), Y + top, X + xs.max() + 1, Y + yb + 1)
    return {k: (X + v[0], Y + v[1]) for k, v in info.items()}, tb

# ---------------- desenho básico ----------------
def ell(img, cx, cy, a, b, col, ol=None):
    if ol is not None:
        m = ((xx - cx) / (a + 1)) ** 2 + ((yy - cy) / (b + 1)) ** 2 < 1; img[m] = ol
    m = ((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1; img[m] = col

def sparkles(img, cx, cy, t, r=20, n=8, col=None):
    col = K['cyan'] if col is None else col
    for k in range(n):
        a = k * math.tau / n + t * 2.2; ph = (t * 1.7 + k * 0.37) % 1.0
        x = cx + math.cos(a) * r * (0.5 + 0.5 * ph); y = cy + math.sin(a) * r * (0.5 + 0.5 * ph)
        s = 2 if ph < 0.5 else 1
        rect(img, x - s, y, 2 * s + 1, 1, col); rect(img, x, y - s, 1, 2 * s + 1, col)

def person(img, x, t, walking=True, col=None, d=-1, point=False, jump=0.0):
    """silhueta simples de passante"""
    col = K['purp'] if col is None else col
    y = GROUND - jump
    ph = math.sin(t * 7) if walking else 0
    for s in (-1, 1):
        line(img, x, y - 22, x + s * 5 * ph, y, col, 4)
    rect(img, x - 6, y - 46, 12, 26, col)
    disc(img, x, y - 52, 6, col)
    if point: line(img, x + d * 4, y - 42, x + d * 18, y - 48, col, 3)
    else:
        line(img, x - 5, y - 44, x - 5 - 3 * ph, y - 26, col, 3); line(img, x + 5, y - 44, x + 5 + 3 * ph, y - 26, col, 3)
    return (x - 9, int(y - 60), x + 20 if point else x + 9, GROUND)

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def build_street():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'night'), (130, 'b0'), (200, 'b1')])
    rng = np.random.default_rng(2)
    for k in range(30): img[int(rng.uniform(0, 140)), int(rng.uniform(0, AW))] = K['st2']
    for bx, bw, bh in ((0, 40, 120), (38, 50, 90), (86, 36, 130), (120, 60, 80), (178, 44, 110), (220, 50, 140)):
        rect(img, bx, GROUND - bh, bw, bh, K['b0'])
        for wy in range(GROUND - bh + 8, GROUND - 40, 12):
            for wx in range(bx + 5, bx + bw - 6, 10):
                if rng.uniform() < 0.4: rect(img, wx, wy, 4, 5, K['lamp'] if rng.uniform() < 0.5 else K['f1'])
    # vitrine e porta da loja
    rect(img, 120, 196, 110, 66, K['ink']); rect(img, 122, 198, 70, 40, K['b2']); rect(img, 124, 200, 66, 3, K['b4'])
    rect(img, 122, 240, 70, 22, K['b1'])
    rect(img, 196, 200, 32, 62, K['deep'])
    floor(img, GROUND, 'st0', 'b0', 'ink')
    img[(yy == GROUND + 10)] = K['st1']
    return img
def build_darklab():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['b0']
    img[(yy % 30 == 0) & (yy < GROUND)] = K['b1']
    floor(img, GROUND, 'st0', 'b0', 'ink')
    return img
def build_bench():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (160, 'b1')])
    img[(xx % 40 == 0) & (yy < 240)] = K['b0']
    rect(img, 0, 246, AW, 4, K['st1']); rect(img, 0, 250, AW, AH - 250, K['st0'])
    return img
def build_forest():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'night'), (120, 'fol0'), (220, 'fol1')])
    for x in (14, 70, 246):
        rect(img, x, 140, 12, GROUND - 140, K['ink'])
    rng = np.random.default_rng(6)
    for k in range(40):
        ell(img, rng.uniform(0, AW), rng.uniform(120, 170), rng.uniform(10, 22), rng.uniform(5, 9), K['fol1'] if k % 2 else K['fol0'])
    floor(img, GROUND, 'fol1', 'fol0', 'ink')
    return img
BG = dict(street=build_street(), dark=build_darklab(), bench=build_bench(), forest=build_forest())
LUGAR = dict(gancho='street', olho='dark', capa='bench', ra='forest', precisaria='street', placar='dark', loop='street')

def lamp_post(img, x, t, sway=0.0, lit=True):
    top = 160
    ox = sway * math.sin(t * 14) * 3
    rect(img, x - 2, top, 4, GROUND - top, K['ink']); rect(img, x - 1, top, 2, GROUND - top, K['st0'])
    line(img, x, top, x + 14 + ox, top - 2, K['ink'], 3)
    rect(img, x + 10 + ox, top - 2, 10, 5, K['ink']); rect(img, x + 11 + ox, top + 1, 8, 2, K['lamp'] if lit else K['st0'])
    if lit:
        for yv in range(top + 4, GROUND, 2):
            w = (yv - top) * 0.4
            if (yv // 2) % 2 == 0: rect(img, x + 15 + ox - w, yv, 1, 1, K['lamp']); rect(img, x + 15 + ox + w, yv, 1, 1, K['lamp'])
    return (x - 3, top - 3, x + 22, GROUND)

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place == 'forest':
        for k in range(14):   # vaga-lumes
            x = rng.uniform(0, AW) + 8 * math.sin(t * 0.8 + k); y = rng.uniform(160, 250) + 5 * math.cos(t + k)
            if (t * 1.5 + k * 0.3) % 1 < 0.6: rect(img, x, y, 1, 1, K['frog'])
        for k in range(10):   # garoa
            x = (rng.uniform(0, AW) - t * 10) % AW; y = (rng.uniform(150, 260) + t * 90) % 110 + 150
            rect(img, x, y, 1, 3, K['fol2'])
    elif place == 'street':
        for k in range(6):   # carro passando ao fundo
            x = (k * 70 + t * 30) % (AW + 40) - 20
            if k % 3 == 0: rect(img, x, GROUND - 3, 3, 1, K['f1'])
        for k in range(10):
            if int(t * 2 + k * 7) % 5 == 0: img[int(rng.uniform(60, 140)), int(rng.uniform(0, AW))] = K['white']
    else:
        for k in range(12):
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(160, GROUND) + t * 4) % (GROUND - 160) + 160
            img[int(y), int(x)] = K['b2']

# ---------------- objetos ----------------
def eye_section(img, cx, cy, t, mode, k, acc):
    """corte do olho: luz entra pela pupila; mode 'hold' segura na retina, 'pass' atravessa"""
    R = 44
    trans = mode == 'pass'
    if not trans:
        disc(img, cx, cy, R + 2, K['ink']); disc(img, cx, cy, R, K['white']); disc(img, cx + 6, cy, R - 6, K['st2'])
    else:
        for a in np.linspace(0, math.tau, 140):
            if int(a * 22) % 2: rect(img, cx + math.cos(a) * R, cy + math.sin(a) * R, 1, 1, K['white'])
    # retina: arco vermelho no fundo (lado direito)
    for a in np.linspace(-1.1, 1.1, 40):
        for r in (R - 4, R - 3, R - 2):
            rect(img, cx + math.cos(a) * r, cy + math.sin(a) * r, 1, 1, K['retina'] if not trans else K['purp'])
    # íris e cristalino (lado esquerdo)
    rect(img, cx - R - 1, cy - 16, 4, 11, K['b2']); rect(img, cx - R - 1, cy + 5, 4, 11, K['b2'])
    ell(img, cx - R + 9, cy, 5, 10, K['b4'] if not trans else K['b1'])
    # nervo óptico até o cérebro
    line(img, cx + R, cy, cx + R + 14, cy - 18, K['sk1'] if not trans else K['purp'], 4)
    bx, by = cx + R + 18, cy - 28
    disc(img, bx, by, 10, K['ink']); disc(img, bx, by, 9, K['sk2'] if not trans else K['purp'])
    line(img, bx - 5, by - 2, bx + 4, by + 3, K['sk1'], 1)
    # raio de luz
    x0 = 30; xe = cx + R - 4 if not trans else AW
    xr = lerp(x0, xe, cl(k * 1.5))
    line(img, x0, cy - 1, xr, cy - 1, K['lamp'], 3)
    if not trans and k > 0.66:   # células acendem em cascata e mandam faísca pro cérebro
        n = int(12 * cl((k - 0.66) / 0.34 * 1.2))
        for i in range(n):
            a = -1.0 + 2.0 * i / 11
            disc(img, cx + math.cos(a) * (R - 6), cy + math.sin(a) * (R - 6), 2, acc)
        ph = (t * 2) % 1
        sx, sy = lerp(cx + R, bx, ph), lerp(cy, by, ph)
        sparkles(img, sx, sy, t, 4, 4, K['lamp'])
        if n >= 12: sparkles(img, bx, by, t, 12, 6, K['lamp'])
    return (cx - R - 4, cy - R - 4, min(cx + R + 30, 246), cy + R + 4)

def vignette(img, k):
    if k <= 0: return
    d = np.hypot((xx - 135) / 135, (yy - 210) / 150)
    m = d > 1.05 - 0.6 * k
    img[m] = (img[m] * 0.25).astype(np.uint8)

def cloak_device(img, cx, cy, t, acc, eye_dark=False):
    """anel de placas de cobre em pé em volta de um cilindro (visto de cima)"""
    for r, n in ((34, 26), (26, 20), (18, 14)):
        for i in range(n):
            a = i * math.tau / n
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r * 0.9
            rect(img, x - 2, y - 2, 4, 4, K['ink']); rect(img, x - 1, y - 1, 3, 3, K['copper'] if (i + r) % 3 else K['trace'])
    disc(img, cx, cy, 10, K['ink']); disc(img, cx, cy, 9, K['copper2']); disc(img, cx - 2, cy - 2, 4, K['copper'])
    if eye_dark is not None and eye_dark is not False:
        disc(img, cx, cy, 6, K['white'] if eye_dark < 0.5 else K['ink']); disc(img, cx, cy, 2, K['ink'])
        if eye_dark >= 0.5:
            line(img, cx - 5, cy - 5, cx + 5, cy + 5, K['retina'], 2); line(img, cx + 5, cy - 5, cx - 5, cy + 5, K['retina'], 2)
    return (cx - 38, cy - 34, cx + 38, cy + 34)

def wave_lines(img, cx, cy, R, t, k, cols, bend_mask, x0=70, x1=246):
    """linhas de onda vindo da esquerda; as marcadas em bend_mask contornam o anel, as outras batem e espalham"""
    offs = [-28, -18, -9, 0, 9, 18, 28]
    for j, dy in enumerate(offs[:len(cols)]):
        bend = bend_mask[j]
        hit = False
        for x in range(x0, x1, 1):
            if (x - x0) > (x1 - x0) * cl(k * 1.3): break
            yv = cy + dy + 2 * math.sin(x * 0.35 - t * 10)
            if abs(x - cx) < R:
                q = math.sqrt(max(0.0, 1 - ((x - cx) / R) ** 2))
                if bend:
                    s = 1 if dy >= 0 else -1
                    target = s * max(abs(dy), R * 0.95 * q + 4)
                    yv = cy + target + 2 * math.sin(x * 0.35 - t * 10)
                elif abs(dy) < R * q:
                    hit = True
                    break
            rect(img, x, yv, 1, 2, cols[j])
        if hit and k > 0.5:   # espalha
            for q in range(6):
                a = q * 1.1 + t * 3
                rect(img, cx - R + math.cos(a) * 10 * ((t * 2 + q * 0.2) % 1), cy + dy + math.sin(a) * 8 * ((t * 2 + q * 0.2) % 1), 2, 2, cols[j])

def ruler(img, x0, x1, y, acc):
    rect(img, x0, y, x1 - x0, 7, K['f2']); rect(img, x0, y + 7, x1 - x0, 1, K['ink'])
    for x in range(x0, x1, 4): rect(img, x, y, 1, 3 if (x - x0) % 12 else 5, K['ink'])
    draw_text(img, '12 CM', (x0 + x1) // 2 - tw('12 CM', 2) // 2, y + 11, acc, 2)
    return (x0 - 1, y - 1, x1 + 1, y + 26)

def glass_frog(img, cx, cy, t, blood=1.0, asleep=False, clear=0.0, glow=0.0):
    """rã de vidro vista por baixo da folha: corpo verde-limão translúcido, olhos dourados, fígado prata no meio"""
    step = 2 if clear < 0.5 else 3
    # patas
    for sx in (-1, 1):
        for (ax, ay, bx, by) in ((14, -10, 30, -24), (16, 12, 30, 30)):
            line(img, cx + sx * ax, cy + ay, cx + sx * bx, cy + by, K['frog2'], 4)
            for q in range(3): disc(img, cx + sx * bx + (q - 1) * 3, cy + by + (q - 1) * sx, 2, K['frog'])
    # corpo translúcido (pontilhado)
    m = ((xx - cx) / 20) ** 2 + ((yy - cy) / 26) ** 2 < 1
    edge = m & ~(((xx - cx) / 18.5) ** 2 + ((yy - cy) / 24.5) ** 2 < 1)
    dots = m & ((xx + yy) % step == 0)
    img[dots] = K['frog']; img[edge] = K['frog2']
    # fígado espelhado e coração
    gl = 1 + 0.25 * glow
    ell(img, cx, cy + 4, 9 * gl, 6 * gl, K['silver'], K['st1'])
    if glow > 0: sparkles(img, cx, cy + 4, t, 18 * glow, 8, K['white'])
    disc(img, cx - 2, cy - 8, 3, K['retina'] if blood > 0.2 else K['sk2'])
    # hemácias: correm pelas patas e escorrem para o fígado
    rng = np.random.default_rng(8)
    for i in range(26):
        sx = 1 if i % 2 else -1; leg = i % 4 < 2
        ph = (t * 0.8 + rng.uniform()) % 1
        if leg: px_, py_ = cx + sx * lerp(14, 30, ph), cy + lerp(-10, -24, ph)
        else: px_, py_ = cx + sx * lerp(16, 30, ph), cy + lerp(12, 30, ph)
        hid = i < int(26 * 0.9 * (1 - blood))
        if hid:
            a = i * 0.7 + t; px_, py_ = cx + math.cos(a) * 5, cy + 4 + math.sin(a) * 3
        rect(img, px_, py_, 2, 2, K['retina'])
    # olhos dourados grandes
    for sx in (-1, 1):
        disc(img, cx + sx * 9, cy - 22, 6, K['ink']); disc(img, cx + sx * 9, cy - 22, 5, K['gold'])
        if asleep: rect(img, cx + sx * 9 - 4, cy - 22, 9, 2, K['ink'])
        else: rect(img, cx + sx * 9 - 1, cy - 24, 2, 4, K['ink'])
    if asleep:
        for q in range(3):
            ph = (t * 0.7 + q / 3) % 1
            draw_text(img, 'Z', cx + 26 + ph * 12, cy - 30 - ph * 16, K['white'], 1 if q < 2 else 2)
    return (cx - 36, cy - 48, cx + 40, cy + 36)

def leaf(img, cx, cy):
    ell(img, cx, cy, 80, 38, K['fol1'], K['ink'])
    m = (((xx - cx) / 78) ** 2 + ((yy - cy) / 36) ** 2 < 1) & ((xx + 2 * yy) % 3 == 0)
    img[m] = K['fol2']
    line(img, cx - 78, cy, cx + 78, cy, K['fol0'], 2)
    for k in range(-3, 4):
        line(img, cx + k * 20, cy, cx + k * 20 + 12, cy - 30, K['fol0'], 1); line(img, cx + k * 20, cy, cx + k * 20 + 12, cy + 30, K['fol0'], 1)

def meter(img, x, y, v, acc):
    """medidor de transparência 1X a 3X"""
    rect(img, x - 1, y - 1, 102, 12, K['ink']); rect(img, x, y, int(100 * cl((v - 1) / 2)), 10, acc)
    for q, s in ((0, '1X'), (50, '2X'), (100, '3X')):
        rect(img, x + q, y + 10, 1, 4, K['white']); draw_text(img, s, x + q - tw(s, 2) // 2, y + 16, K['white'], 2)
    return (x - 10, y - 2, x + 112, y + 32)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def eyes_dots(img, inf, s=1):
    hx_, hy_ = J(inf, 'head')
    for dx in (-3, 3):
        rect(img, hx_ + dx - s - 1, hy_ - s, 2 * s + 3, 2 * s + 3, K['white'])
        rect(img, hx_ + dx - s, hy_ + 1 - s, 2 * s + 1, 2 * s + 1, K['ink'])
    return (hx_ - 6, hy_ - 5, hx_ + 6, hy_ + 4)

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    w = lambda word, k=0: W(word, cena, k) - t0
    if cena in ('gancho', 'loop'):
        occ.append(lamp_post(img, 92 if cena != 'loop' else 188, t, sway=(cena == 'loop' and w('poste') < u < w('poste') + 1.2), lit=True))
    if cena == 'gancho':
        tI = w('invisível'); tP = w('Passar'); tPa = w('Parece'); tM = w('Mas'); tQ = w('quem')
        if u < tO:
            if u < tP:   # some de baixo pra cima
                g = ease(cl((u - tI) / 0.9))
                if tI - 0.5 < u < tI - 0.2 or tI - 0.1 < u < tI + 0.1: g = 0   # pisca antes
                inf, bb = put_ghost(img, invisivel_traje, pose_for('look', u, t) if u > 0.3 else breathe(IDLE, t), 60, gone=g); occ.append(bb)
                if u < 0.25: flash = 0
            elif u < tPa:   # passa entre os outros sem ninguém ver
                k = (u - tP) / (tPa - tP)
                x = lerp(50, 150, k)
                inf, bb = put_ghost(img, invisivel_traje, pose_for('walk', u, t), x); occ.append(bb)
                for j, px0 in enumerate((210, 260)):
                    px_ = px0 - 28 * (u - tP) - j * 4
                    occ.append(person(img, px_, t + j, True, K['purp'] if j else K['haze']))
                if u > w('ver') - 0.2:   # a porta abre sozinha
                    kk = ease(cl((u - w('ver') + 0.2) / 0.5)); rect(img, 196, 200, int(32 * kk), 62, K['lamp'])
            elif u < tM:   # o poder perfeito
                inf, bb = put_ghost(img, invisivel_traje, pose_for('flex', u - tPa, t), 150); occ.append(bb)
                sparkles(img, 150, 200, t, 30, 8)
            else:   # a pegadinha: congela, interrogação, cego
                pose = pose_for('flex', 1.5, t) if u < tQ else pose_for('blind', u - tQ, t)
                inf, bb = put_ghost(img, invisivel_traje, pose, 150); occ.append(bb)
                if u < tQ:
                    darken(img, None, 0.6)
                    draw_text(img, '?', 172, 176, K['ink'], 6); draw_text(img, '?', 170, 174, acc, 6); occ.append((168, 172, 206, 222))
                else:
                    vignette(img, cl((u - tQ) / 1.0) * 0.8)
            wmood = 'wow' if u < tM else 'squint'
        else:   # rebobina: o Remo normal reaparece e acena
            k = u - tO
            if k < 0.07: flash = 1
            pose = E.keyp([(0, breathe(IDLE, t)), (0.3, WAVE), (0.6, WAVE2), (0.9, WAVE), (1.2, WAVE2), (1.6, breathe(IDLE, t)), (99, pose_for('look', u, t))], k)
            inf, bb = put(img, remo, pose, 150); occ.append(bb)
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'olho':
        tPra = w('Pra'); tSe = w('Se'); tA = w('A', 0) if False else w('pessoa') - 0.15
        if u < tPra:   # a luz passa direto pelo corpo invisível
            inf, bb = put_ghost(img, invisivel_traje, breathe(IDLE, t), 130); occ.append(bb)
            for j in range(5):
                y = 186 + j * 14; ph = (t * 1.2 + j * 0.2) % 1
                x = lerp(20, 250, ph)
                line(img, x - 26, y, x, y, K['lamp'], 2)
            if u > w('E') - 0.1: E.qmark(img, 160, 170, acc); occ.append((158, 168, 174, 186))
        elif u < tSe:   # a retina segura a luz
            k = cl((u - tPra) / (w('cérebro') - tPra + 0.4))
            occ.append(eye_section(img, 128, 212, t, 'hold', k, acc))
        elif u < tA:   # a luz atravessa: retina não recebe nada
            occ.append(eye_section(img, 128, 212, t, 'pass', cl((u - tSe) / 1.0), acc))
            wmood = 'squint'
        else:   # a pessoa invisível fica cega
            k = u - tA
            inf, bb = put_ghost(img, invisivel_traje, pose_for('blind', k, t), 120 + 8 * math.sin(k * 2)); occ.append(bb)
            vignette(img, cl(k / 0.8))
            if k < 0.3: shake = 2
            wmood = 'squint'
    elif cena == 'capa':
        tD = w('desviaram'); tDz = w('doze'); tSo = w('Só'); tPra = w('Pra'); tN = w('nenhuma')
        cx, cy = 168, 204
        inf, bb = put(img, remo, react(u, t, [1.6, tDz + 0.1]) if u < tSo else pose_for('look', u, t), 40, scale=0.72); occ.append(bb)
        rect(img, 68, 244, 176, 3, K['st2'])
        if u < tSo:
            k = cl((u - w('anéis') + 0.3) / 1.6) if u > w('anéis') - 0.3 else 0
            occ.append(cloak_device(img, cx, cy, t, acc))
            kb = ease(cl((u - tD) / 1.0))
            wave_lines(img, cx, cy, 38 * kb + 0.01, t, cl((u - 1.4) / 2.0), [K['wave']] * 7, [True] * 7)
            if u > tDz: occ.append(ruler(img, cx - 38, cx + 38, 236, acc))
            occ.append((68, 170, 246, 240))
        else:   # só uma faixa de onda: o resto bate e espalha
            cols = [K['retina'], K['wave'], K['gold'], K['frog'], K['cyan'], K['b2'], K['purp']]
            mask = [False, True, False, False, False, False, False]
            occ.append(cloak_device(img, cx, cy, t, acc, eye_dark=(1.0 if u > tN else 0.0) if u > tPra else False))
            wave_lines(img, cx, cy, 38, t, cl((u - tSo) / 1.2), cols, mask)
            occ.append((68, 170, 246, 240))
            if u > tSo + 1.0: wmood = 'squint'
            if u > tN and u < tN + 0.25: shake = 1
    elif cena == 'ra':
        tQ = w('Quando'); tEs = w('esconde'); tAs = w('Assim'); tM = w('Mas'); tT = w('Transparente')
        leaf(img, 150, 196)
        blood = 1.0 - ease(cl((u - tEs) / 1.5)) if u > tEs else 1.0
        clear = 1.0 if u > tAs + 0.6 else 0.0
        glow = (1.0 - cl((u - tM - 0.4) / 1.6)) if tM < u < tT + 2 else 0.0
        if u > tT: glow = 0.6 + 0.4 * math.sin(t * 6)
        occ.append(glass_frog(img, 160, 202, t, blood, asleep=u > tQ, clear=clear, glow=glow))
        inf, bb = put(img, remo, pose_for('lookup', u, t) if u < tT else react(u, t, [tT + 0.1]), 46, scale=0.72); occ.append(bb)
        if tEs < u < tAs:
            n = int(90 * (1 - blood) / 0.9 * 0.9 / 0.9) if blood < 1 else 0
            n = min(90, int(90 * ease(cl((u - tEs) / 1.5))))
            occ.append(panel(img, f'{n}%', 196, 240, acc))
        if tAs < u < tM:
            v = 1 + 2 * eout(cl((u - tAs - 0.6) / 0.8))
            occ.append(meter(img, 120, 232, v, acc))
        if u > tT:
            wmood = 'squint'
    elif cena == 'precisaria':
        tU = w('Um'); tMe = w('menos'); tSob = w('sobrariam'); tPe = w('qualquer')
        front = P(armL=(0.05, 0.2, 0.3), armR=(0.05, 0.2, 0.3), head=(0.0, 0.0, 0.0))
        g = 1.0 if u > tU else ease(cl(u / 1.0))
        if u < tSob:
            inf, bb = put_ghost(img, invisivel_traje, breathe(front, t), 150, gone=g, yaw=0.0, fill=True); occ.append(bb)
            if u > tMe: occ.append(eyes_dots(img, inf))
            if tMe < u < tMe + 0.8: sparkles(img, J(inf, 'head')[0], J(inf, 'head')[1], t, 12, 6, acc)
        else:   # zoom seco nos dois pontinhos flutuando
            k = u - tSob
            bob = 3 * math.sin(t * 2.4)
            disc(img, 150, 206 + bob, 46, K['ink']); disc(img, 150, 206 + bob, 44, K['b2'])
            for a in np.linspace(0, math.tau, 80):
                if int(a * 13) % 2: rect(img, 150 + math.cos(a) * 34, 206 + bob + math.sin(a) * 38, 1, 1, K['cyan'])
            for dx in (-14, 14):
                disc(img, 150 + dx, 200 + bob, 7, K['ink']); rect(img, 150 + dx - 2, 197 + bob, 2, 2, K['purp'])
            occ.append((104, 158, 196, 254))
            if k < 0.08: flash = 1
            if u > tPe:   # alguém passa, para, aponta e se assusta
                kk = u - tPe
                px_ = max(222, 262 - 50 * kk)
                pt = kk > 0.9
                occ.append(person(img, px_, t, walking=not pt, col=K['haze'], d=-1, point=pt, jump=4 * abs(math.sin(kk * 8)) if kk > 1.3 else 0))
                if pt: E.qmark(img, px_ - 6, GROUND - 82, K['white']) if False else draw_text(img, '!', px_ - 2, GROUND - 80, K['white'], 2)
                wmood = 'wow'
    elif cena == 'placar':
        ts = [W('capa', 'placar'), W('Corpo', 'placar'), W('Invisível', 'placar')]
        tV = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tV else 'look', u, t), 40); occ.append(bb)
        items = [('CAPA DE ONDA', 'meio'), ('RÃ DE VIDRO', 'meio'), ('INVISÍVEL VÊ', 'x')]
        rect(img, 64, 160, 172, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 70, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 224, y + 7, K['frog'])
                    elif who == 'meio': icon_meio(img, 224, y + 7, K['f2'])
                    else: icon_x(img, 224, y + 7, K['retina'])
        occ.append((62, 158, 238, 228))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tF = w('Ficou'); tS = w('saiu'); tP = w('poste'); tN = w('Ninguém'); tA = w('A')
        if u < tS:
            g = ease(cl((u - tF) / 0.8)) if u > tF else 0
            inf, bb = put_ghost(img, invisivel_traje, pose_for('look', u, t), 70, gone=g); occ.append(bb)
        elif u < tP:   # anda cego de braços esticados até o poste
            x = lerp(70, 166, cl((u - tS) / (tP - tS)))
            inf, bb = put_ghost(img, invisivel_traje, pose_for('blind', u, t), x); occ.append(bb)
        else:
            k = u - tP
            pose = pose_for('recoil', k, t) if k < 1.2 else pose_for('blind', k, t)
            inf, bb = put_ghost(img, invisivel_traje, pose, 166 - 8 * eout(cl(k / 0.3)), show=(u < tA or int(t * 6) % 2 == 0)); occ.append(bb)
            if k < 0.25: shake = 2
            if k < 0.6: sparkles(img, 180, 188, t, 10, 5, K['white'])
            if u > tN - 0.4:
                px_ = 250 - 40 * (u - tN + 0.4)
                occ.append(person(img, px_, t, True, K['haze']))
        wmood = 'squint' if u > tP else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
