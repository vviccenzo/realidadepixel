"""Encolher até o tamanho de uma formiga — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: cinto largo cinza com botão verde-limão e tiara com duas antenas curtas (nada de capacete com viseira, nada de pílula).
python3 ep_encolher.py --frames 1,9.5   |   python3 ep_encolher.py A END tag"""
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
for nome, cor in (('tile', '#e9d8a6'), ('grout', '#bfa77a'), ('wood', '#9c6644'), ('sugar', '#fdfcf7'), ('ant', '#7f2f1d'), ('lime', '#b5e48c'), ('night', '#0b1d2e'), ('leaf', '#4f7f3a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

aliens._m('cinto', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('botao', ['#3a7a3a', '#6aa84f', '#b5e48c', '#fff8e7'])
aliens._m('frio', ['#1e2e5e', '#3456a0', '#6e98d8', '#a8dcff'])

def mini(P):
    """o Remo do encolhimento: cinto largo cinza com botão verde-limão e tiara com duas antenas curtas"""
    out, J_ = remo(P)
    Rch, ch, hc, Rh = J_['Rch'], J_['chest'], J_['head'], J_['Rhd']
    ex = [('cinto', lambda p, c=ch + Rch @ V(0, -10.2, 0): np.maximum(sd_ell(p, c, V(7.4, 2.0, 5.6), Rch), -sd_ell(p, c, V(6.4, 4.0, 4.6), Rch))),
          ('botao', lambda p, c=ch + Rch @ V(0, -10.2, 5.4): sd_ell(p, c, V(1.8, 1.8, 1.0), Rch)),
          ('cinto', lambda p, c=hc + Rh @ V(0, 5.6, 0): np.maximum(sd_ell(p, c, V(7.3, 1.0, 7.5), Rh), -sd_ell(p, c, V(6.6, 3.0, 6.8), Rh)))]
    for s in (-1, 1):
        ex.append(('cinto', lambda p, a=hc + Rh @ V(3.6 * s, 6.5, 0), b=hc + Rh @ V(5.0 * s, 12.0, 0): sd_capsule(p, a, b, 0.5, 0.5)))
        ex.append(('botao', lambda p, c=hc + Rh @ V(5.0 * s, 12.4, 0): sd_ell(p, c, V(1.1, 1.1, 1.1))))
    return out + ex, J_

def mini_frio(P):
    """o Remo-formiga com frio: bordas azuladas"""
    out, J_ = mini(P)
    return [({'pele': 'frio'}.get(m, m), f) for m, f in out], J_

ACCS = dict(hook='#b5e48c', ch1='#adb5bd', ch2='#b07ae0', ch3='#e85d04', ch4='#48cae4', score='#8ecae6', joke='#e85d04')
CH = dict(gancho='hook', massa='ch1', atomos='ch2', formiga='ch3', frio='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['massa']: '1 MASSA', S['atomos']: '2 ÁTOMOS', S['formiga']: '3 FORMIGA', S['frio']: '4 FRIO', S['placar']: 'PLACAR'}
LAB = [(0.0, W('Meio', 'gancho'), 'TAMANHO DE', 'FORMIGA?', 'white'),
       (W('Meio', 'gancho'), W('Só', 'gancho'), 'MEIO CENTÍMETRO', None, 'acc'),
       (W('Só', 'gancho'), W('O', 'gancho') - 0.1, 'DOIS PREÇOS', 'PESO E CÉREBRO', 'white'),
       (W('O', 'gancho') - 0.1, S['massa'], 'COBAIA: REMO', None, 'acc'),
       (S['massa'] + 1.2, W('E', 'massa'), '350 VEZES', 'MENOR', 'acc'),
       (W('E', 'massa'), W('Se', 'massa'), 'VOLUME', 'CAI 43 MILHÕES X', 'acc'),
       (W('Se', 'massa'), S['atomos'], '1,9 MILHÃO X', 'MAIS DENSO', 'acc'),
       (S['atomos'] + 1.2, W('Pra', 'atomos'), 'ÁTOMO NÃO', 'ENCOLHE', 'acc'),
       (W('Pra', 'atomos'), W('cérebro', 'atomos'), 'JOGAR FORA', 'QUASE TUDO', 'white'),
       (W('cérebro', 'atomos'), W('Sobraria', 'atomos'), 'CÉREBRO', 'QUASE NADA', 'acc'),
       (W('Sobraria', 'atomos'), S['formiga'], 'SOBRA 1,6 MG', 'UM GRÃO DE AREIA', 'acc'),
       (S['formiga'] + 1.2, W('Não', 'formiga'), 'PESCOÇO AGUENTA', '5.000X O PESO', 'acc'),
       (W('Não', 'formiga'), W('Quanto', 'formiga'), 'FORÇA: GROSSURA', 'PESO: VOLUME', 'white'),
       (W('Quanto', 'formiga'), W('Só', 'formiga'), 'MENOR = MAIS', 'FORTE', 'acc'),
       (W('Só', 'formiga'), S['frio'], 'TORRÃO: 1.000X', 'O PESO DO REMO', 'acc'),
       (S['frio'] + 1.2, W('mil', 'frio'), 'MAMÍFERO: 1,8 G', None, 'acc'),
       (W('mil', 'frio'), W('O', 'frio', 1), '1.500 BATIDAS', 'POR MINUTO', 'acc'),
       (W('O', 'frio', 1), S['placar'], 'REMO: 1.000X', 'MAIS LEVE', 'white'),
       (S['placar'] + 1.2, W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'VEREDITO', None, 'acc'),
       (S['loop'] + 0.3, W('Achou', 'loop'), 'NO AÇUCAREIRO', None, 'white'),
       (W('Achou', 'loop'), W('A', 'loop'), 'ACHOU QUE', 'ERA FARELO', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('preços', 'gancho'), 0.4), (W('menor', 'massa'), 0.35), (W('existe', 'massa'), 0.05),
                        (W('encolhe', 'atomos'), 0.1), (W('pensar', 'atomos'), 0.05), (W('romper', 'formiga'), 0.4),
                        (W('mexe', 'formiga'), 0.25), (W('quente', 'frio'), 0.15), (W('rápido', 'frio'), 0.05), (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
PRESS = P(armL=(0.5, 0.1, 1.5), armR=(0.1, 0.2, 0.3), chest=(0.15, 0, 0), head=(0.35, 0.1, 0))
LIFT = P(armL=(2.7, 0.25, 0.4), armR=(2.7, 0.25, 0.4), chest=(-0.05, 0, 0), head=(-0.3, 0, 0), legL=(0.25, 0.2, 0.5), legR=(-0.1, 0.2, 0.5))
SIT = P(legL=(1.5, 0.15, 1.5), legR=(1.4, 0.2, 1.6), armL=(0.3, 0.3, 0.6), armR=(0.3, 0.3, 0.6), ground=False)
SHIVER = P(armL=(0.9, 0.5, 2.2), armR=(0.9, 0.5, 2.2), chest=(0.15, 0, 0), head=(0.1, 0, 0))

# ---------------- cenários ----------------
bands = E.bands
def build_kitchen():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'br0'), (150, 'wood')])
    rect(img, 0, 150, AW, 6, K['br1'])
    for x in range(0, AW, 45): rect(img, x, 156, 2, 80, K['br1'])   # armário
    for x in range(20, AW, 45): rect(img, x, 190, 8, 3, K['st2'])   # puxadores
    img[yy >= 236] = K['tile']
    img[(yy >= 236) & (((xx - (yy - 236) * 0.5) % 24 < 1) | ((yy - 236) % 12 == 0))] = K['grout']   # azulejo em perspectiva
    return img
def build_floor():
    """o chão visto do tamanho de uma formiga: azulejo gigante"""
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'br0'), (150, 'br1')])
    img[yy >= 214] = K['tile']
    img[(yy >= 214) & ((yy - 214) % 40 == 0)] = K['grout']
    img[(yy >= 214) & (xx % 90 < 3)] = K['grout']
    img[(yy >= 214) & ((xx * 3 + yy * 7) % 29 == 0)] = K['grout']
    return img
def build_lab():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'st0')])
    img[(yy > 100) & (yy < GROUND) & ((xx % 30 == 0) | (yy % 30 == 10))] = K['deep']
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 6] = K['st0']; img[yy >= GROUND + 30] = K['deep']
    return img
def build_atoms():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (150, 'deep')])
    for y in range(156, GROUND + 40, 14):
        for x in range(8 + (y // 14 % 2) * 7, AW, 14): disc(img, x, y, 2, K['purp'])
    img[yy >= GROUND - 2] = K['purp']; img[yy >= GROUND + 4] = K['deep']
    return img
def build_leaves():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'night'), (160, 'b0')])
    rng = np.random.default_rng(6)
    for k in range(40): img[int(rng.uniform(0, 140)), int(rng.uniform(0, AW))] = K['white']
    for k in range(18):   # folhagem
        cx, cy = rng.uniform(0, AW), rng.uniform(170, 240)
        m = ((xx - cx) / 22) ** 2 + ((yy - cy) / 9) ** 2 < 1
        img[m] = K['leaf']
        img[m & ((xx + yy) % 5 == 0)] = K['b1']
    img[yy >= GROUND - 2] = K['br0']; img[yy >= GROUND + 20] = K['ink']
    return img
def build_table():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'deep'), (100, 'br0'), (160, 'br1')])
    img[yy >= 230] = K['wood']
    img[(yy >= 230) & ((np.sin(xx * 0.08 + yy * 0.3) > 0.9))] = K['br1']
    rect(img, 0, 230, AW, 2, K['br2'])
    return img
BG = dict(kitchen=build_kitchen(), floor=build_floor(), lab=build_lab(), atoms=build_atoms(), leaves=build_leaves(), table=build_table())
LUGAR = dict(gancho='kitchen', massa='lab', atomos='atoms', formiga='floor', frio='leaves', placar='lab', loop='table')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('kitchen', 'floor', 'table', 'lab'):
        for k in range(12):   # poeira no ar
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(150, GROUND) + t * 3) % (GROUND - 150) + 150
            img[int(y), int(x)] = K['st2']
    elif place == 'leaves':
        for k in range(10):   # vaga-lumes
            x = rng.uniform(20, 250) + 10 * math.sin(t * 0.6 + k); y = rng.uniform(160, 240) + 6 * math.sin(t * 0.9 + k * 2)
            if (t * 1.5 + k * 0.3) % 1 < 0.6: rect(img, x, y, 2, 2, K['lime'])
    elif place == 'atoms':
        for k in range(8):
            x = rng.uniform(10, 260); y = rng.uniform(160, 250)
            if (t + k * 0.4) % 1.5 < 0.2: disc(img, x, y, 3, K['b3'])

# ---------------- objetos ----------------
def ant(img, x, gy, s, t, face=1, walk=True, glow=0.0, acc=None, sniff=False):
    """formiga original em 3 partes, marrom-avermelhada, olhos pretos grandes (face=1 olha pra direita)"""
    c1, c0 = K['ant'], K['br0']
    by = gy - 14 * s
    parts = [(-16, 0, 10, 8), (0, -2, 7, 6), (13, -5, 8, 7)]   # gáster, tórax, cabeça
    ph = t * 10 if walk else 0
    for i, lx in enumerate((-4, 1, 6)):   # pernas
        for side in (-1, 1):
            k = math.sin(ph + i * 2 + (side > 0) * math.pi)
            X0 = x + face * lx * s; Y0 = by
            kx = X0 + face * (lx - 2) * s * 0.6 + 5 * s * k * face; ky = by - 6 * s
            fx = X0 + face * (lx * 1.6 + 3 * k) * s; fy = gy
            line(img, X0, Y0, kx, ky, K['ink'], max(1, int(1.5 * s))); line(img, kx, ky, fx, fy, K['ink'], max(1, int(1.5 * s)))
    for (dx, dy, rx, ry) in parts:
        m = ((xx - (x + face * dx * s)) / (rx * s + 1)) ** 2 + ((yy - (by + dy * s)) / (ry * s + 1)) ** 2 < 1
        img[m] = K['ink']
    for i, (dx, dy, rx, ry) in enumerate(parts):
        cx, cy = x + face * dx * s, by + dy * s
        m = ((xx - cx) / (rx * s)) ** 2 + ((yy - cy) / (ry * s)) ** 2 < 1
        img[m] = c1
        img[m & (yy > cy + ry * s * 0.3)] = c0
        disc(img, cx - rx * s * 0.3, cy - ry * s * 0.4, max(1, rx * s * 0.25), K['f0'])
    if glow > 0 and acc is not None:   # o pescoço brilha
        nx_, ny_ = x + face * 7 * s, by - 4 * s
        disc(img, nx_, ny_, (3 + 2 * math.sin(t * 8)) * s * glow, acc)
    hx_, hy_ = x + face * 13 * s, by - 5 * s
    disc(img, hx_ + face * 3 * s, hy_ - 1 * s, 3 * s, K['ink']); rect(img, hx_ + face * 3 * s - 1, hy_ - 2 * s, max(1, s), max(1, s), K['white'])
    for k in (0, 1):   # antenas
        a = (0.9 + 0.25 * k + (0.3 * math.sin(t * 9 + k) if sniff else 0.08 * math.sin(t * 3 + k)))
        ex_ = hx_ + face * math.cos(a) * 14 * s; ey_ = hy_ - math.sin(a) * 14 * s
        line(img, hx_ + face * 2 * s, hy_ - 5 * s, ex_, ey_, K['ink'], max(1, int(s)))
    return (int(x - 28 * s), int(hy_ - 18 * s), int(x + 30 * s), gy)

def sugar(img, x, y, sz, tilt=0):
    rect(img, x - 1, y - 1, sz + 2, sz + 2, K['ink']); rect(img, x, y, sz, sz, K['sugar'])
    d = sz // 4
    for i in range(d): rect(img, x + i, y - i - 1, sz, 1, K['white']); rect(img, x + sz + i, y - i, 1, sz, K['st2'])
    rng = np.random.default_rng(int(x))
    for k in range(sz // 2): rect(img, x + rng.uniform(1, sz - 2), y + rng.uniform(1, sz - 2), 1, 1, K['st2'])
    return (x - 2, y - d - 2, x + sz + d + 2, y + sz + 2)

def door(img, gap_y, t):
    """a porta gigante vista do chão, com a fresta embaixo"""
    rect(img, 0, 150, AW, gap_y - 150, K['br1'])
    for x in range(0, AW, 40): rect(img, x, 150, 2, gap_y - 150, K['br0'])
    rect(img, 0, gap_y - 4, AW, 4, K['br0'])
    rect(img, 0, gap_y, AW, 236 - gap_y, K['ink'])   # escuro do outro lado
    rect(img, 0, gap_y + 6, AW, 2, K['f2'] if int(t * 2) % 2 else K['f1'])   # luz do outro lado
    return (0, 150, AW, gap_y)

def weight_icon(img, x, y, col, s=1):
    rect(img, x - 12 * s, y, 24 * s, 18 * s, K['ink']); rect(img, x - 11 * s, y + 1, 22 * s - 2, 18 * s - 2, col); rect(img, x - 4 * s, y - 5 * s, 8 * s, 6 * s, K['ink'])
    draw_text(img, 'KG', x - tw('KG', 2 * s) // 2, y + 3 * s, K['ink'], 2 * s)
    return (x - 13 * s, y - 6 * s, x + 13 * s, y + 19 * s)

def brain(img, x, y, col, r=10):
    disc(img, x - r * 0.45, y, r * 0.75, K['ink']); disc(img, x + r * 0.45, y, r * 0.75, K['ink'])
    disc(img, x - r * 0.45, y, r * 0.65, col); disc(img, x + r * 0.45, y, r * 0.65, col)
    line(img, x, y - r * 0.6, x, y + r * 0.5, K['ink'], 1)
    for k in (-1, 1): line(img, x + k * r * 0.5, y - r * 0.3, x + k * r * 0.2, y + r * 0.1, K['ink'], 1)
    return (int(x - r - 2), int(y - r), int(x + r + 2), int(y + r))

def lens(img, cx, cy, r, inner):
    """lupa: círculo com o conteúdo ampliado (inner desenha dentro de uma cópia)"""
    sub = img.copy(); inner(sub)
    m = np.hypot(xx - cx, yy - cy) < r
    img[m] = sub[m]
    ring = (np.hypot(xx - cx, yy - cy) < r + 3) & ~m
    img[ring] = K['st2']
    line(img, cx + r * 0.7, cy + r * 0.7, cx + r * 1.3, cy + r * 1.3, K['br1'], 4)
    return (cx - r - 4, cy - r - 4, int(cx + r * 1.35), int(cy + r * 1.35))

def cube_split(img, cx, cy, sz, n, acc):
    """um cubo que se divide em n x n cubinhos (a face mostra a grade)"""
    x0, y0 = cx - sz // 2, cy - sz // 2; d = sz // 4
    for i in range(d): rect(img, x0 + i, y0 - i - 1, sz, 1, K['st2']); rect(img, x0 + sz + i, y0 - i, 1, sz, K['st0'])
    rect(img, x0, y0, sz, sz, acc)
    if n > 1:
        for k in range(1, n):
            p = int(sz * k / n); rect(img, x0 + p, y0, 1, sz, K['ink']); rect(img, x0, y0 + p, sz, 1, K['ink'])
    rect(img, x0 - 1, y0 - 1, sz + 2, 1, K['ink']); rect(img, x0 - 1, y0 + sz, sz + 2, 1, K['ink'])
    rect(img, x0 - 1, y0, 1, sz, K['ink']); rect(img, x0 + sz, y0, 1, sz, K['ink'])
    return (x0 - 2, y0 - d - 2, x0 + sz + d + 2, y0 + sz + 2)

def scale_plate(img, cx, sink, acc):
    """balança de chão: o prato afunda até o chão"""
    py = GROUND - 40 + 34 * sink
    rect(img, cx - 4, py, 8, GROUND - py, K['st0'])
    rect(img, cx - 34, py - 4, 68, 6, K['ink']); rect(img, cx - 33, py - 3, 66, 4, K['st2'])
    rect(img, cx - 26, GROUND - 8, 52, 8, K['ink']); rect(img, cx - 25, GROUND - 7, 50, 6, K['st1'])
    return (cx - 35, int(py - 5), cx + 35, GROUND), py

def arrow_dn(img, x, y, col):
    line(img, x, y, x + 20, y + 14, col, 2); line(img, x + 20, y + 14, x + 13, y + 13, col, 2); line(img, x + 20, y + 14, x + 18, y + 7, col, 2)

def osmium(img, x, y):
    rect(img, x - 1, y - 1, 34, 16, K['ink']); rect(img, x, y, 32, 14, K['b2'])
    rect(img, x + 2, y + 2, 28, 3, K['b3'])
    draw_text(img, 'METAL', x + 16 - tw('METAL', 1) // 2, y + 6, K['white'], 1) if False else None
    return (x - 2, y - 2, x + 34, y + 16)

def precision(img, cx, y, val, acc):
    rect(img, cx - 40, y, 80, 30, K['ink']); rect(img, cx - 39, y + 1, 78, 28, K['st1'])
    rect(img, cx - 30, y + 6, 60, 16, K['ink']); draw_text(img, val, cx - tw(val, 2) // 2, y + 8, acc, 2)
    rect(img, cx - 30, y - 6, 60, 4, K['st2']); rect(img, cx - 2, y - 2, 4, 2, K['st0'])
    return (cx - 41, y - 7, cx + 41, y + 31)

def shrew(img, x, gy, t, heart_rate=25.0, acc=None, s=1.0):
    """musaranho original: bolinha cinza-marrom, focinho comprido e rosado, rabo fino e coração pulsando"""
    by = gy - 10 * s
    line(img, x - 12 * s, by + 4 * s, x - 30 * s, by + 2 * s + 2 * math.sin(t * 6), K['sk1'], 1)
    for k in (-1, 1): rect(img, x + k * 6 * s - 1, gy - 3 * s, 3 * s, 3 * s, K['sk2'])
    disc(img, x, by, 13 * s, K['ink']); disc(img, x, by, 12 * s, K['br1']); disc(img, x - 3 * s, by - 3 * s, 7 * s, K['st0'])
    line(img, x + 10 * s, by + 1, x + 20 * s, by + 4 * s + math.sin(t * 12), K['sk2'], max(2, int(3 * s)))
    disc(img, x + 20 * s, by + 4 * s, 2 * s, K['f0'])
    disc(img, x + 7 * s, by - 4 * s, 2 * s, K['ink']); disc(img, x - 1 * s, by - 9 * s, 3 * s, K['sk1'])
    beat = (t * heart_rate / 60 * 4) % 1 < 0.5
    E.heart_icon(img, x - 2 * s, by + 3 * s, (4 if beat else 3) * s, K['f0'], K['ink'])
    return (int(x - 32 * s), int(by - 14 * s), int(x + 24 * s), gy)

def balance(img, cx, tilt, left, right):
    """balança de dois pratos: tilt > 0 desce o da esquerda"""
    rect(img, cx - 3, 190, 6, GROUND - 190, K['st0']); rect(img, cx - 20, GROUND - 6, 40, 6, K['st1'])
    a = 0.35 * tilt; L = 60
    lx, ly = cx - L * math.cos(a), 190 + L * math.sin(a); rx, ry = cx + L * math.cos(a), 190 - L * math.sin(a)
    line(img, lx, ly, rx, ry, K['st2'], 3); disc(img, cx, 190, 4, K['st1'], K['ink'])
    for (px_, py_, fn) in ((lx, ly, left), (rx, ry, right)):
        line(img, px_, py_, px_ - 12, py_ + 22, K['st1'], 1); line(img, px_, py_, px_ + 12, py_ + 22, K['st1'], 1)
        rect(img, px_ - 16, py_ + 22, 32, 3, K['st2'])
        fn(px_, py_ + 22)
    return (int(cx - L - 18), 180, int(cx + L + 18), GROUND)

def heat_waves(img, x, y, t, col):
    for k in range(3):
        a = (t * 1.2 + k / 3) % 1
        for j in range(5):
            yy_ = y - a * 26 - j * 2; xx_ = x - 8 + k * 8 + 2 * math.sin(t * 8 + j + k)
            rect(img, xx_, yy_, 1, 1, col)

def anthill(img, x):
    m = (((xx - x) / 40) ** 2 + ((yy - 230) / 18) ** 2 < 1) & (yy < 231)
    img[m] = K['br1']; img[m & ((xx + yy) % 4 == 0)] = K['br0']
    disc(img, x, 218, 5, K['ink'])
    return (x - 40, 212, x + 40, 231)

def bowl(img, x, y, s=1):
    """açucareiro de vidro com cubos dentro (y = borda de cima, assenta em y + 62)"""
    w, h = 76, 62
    rect(img, x - 1, y - 1, w + 2, h + 2, K['ink']); rect(img, x, y, w, h, K['st2'])
    for i in range(4):
        for j in range(3): rect(img, x + 4 + i * 18, y + 10 + j * 17, 15, 15, K['sugar']); rect(img, x + 4 + i * 18, y + 24 + j * 17, 15, 1, K['st1'])
    rect(img, x + 3, y + 3, 3, h - 8, K['white']); rect(img, x - 3, y - 3, w + 6, 4, K['st1'])
    return (x - 4, y - 4, x + w + 2, y + h + 2)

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
        tM = w('Meio'); tS = w('Só'); tO = w('O')
        if u < tM:   # aperta o botão do cinto e encolhe em 3 pulos
            tp = 0.45
            s = seg(u, [(0, 0.8), (tp + 0.4, 0.8), (tp + 0.6, 0.45), (tp + 0.75, 0.55), (tp + 1.0, 0.24), (tp + 1.15, 0.3), (tp + 1.4, 0.1), (tp + 1.55, 0.13), (tp + 1.7, 0.12)])
            s = max(0.1, round(s * 40) / 40)
            pose = E.keyp([(0, breathe(IDLE, t)), (tp, PRESS), (tp + 0.4, PRESS), (tp + 0.6, breathe(IDLE, t))], u) if u < tp + 1.0 else pose_for('lookup', u, t)
            inf, bb = put(img, mini, pose, 120, scale=s); occ.append(bb)
            if tp + 0.3 < u < tp + 1.8:
                cx = (bb[0] + bb[2]) / 2; cy = (bb[1] + bb[3]) / 2
                for k in range(10):
                    a = k * math.tau / 10 + u * 6; r = 10 + 30 * ((u * 2 + k * 0.1) % 1)
                    rect(img, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8, 2, 2, acc)
            if tp + 0.4 < u < tp + 0.47: flash = 1
            wmood = 'wow'
        elif u < tS:   # do chão: passa por baixo da porta
            img[:] = BG['floor']; ambient(img, 'floor', t)
            gap = 196
            k = u - tM
            x = 230 - 46 * k
            occ.append(door(img, gap, t))
            inf, bb = put(img, mini, pose_for('walk', k, t), x, ground=GROUND - 6, flip=True, scale=0.5); occ.append(bb)
            occ.append(panel(img, '0,5 CM', 40, 238, acc))
        elif u < tO:   # dois preços: peso e cérebro
            img[:] = BG['floor']
            inf, bb = put(img, mini, react(u, t, [0.4, w('cérebro') + 0.1 - tS + tS]), 90, ground=GROUND - 6, scale=0.6); occ.append(bb)
            if u > w('peso') - 0.2: occ.append(weight_icon(img, 146, 184 + int(2 * math.sin(t * 4)), acc, 2))
            if u > w('cérebro') - 0.2:
                occ.append(brain(img, 210, 204, K['sk2'] if int(t * 3) % 2 else K['f2'], r=18))
                E.qmark(img, 200, 168, acc); occ.append((198, 166, 212, 182))
            wmood = 'squint'
        else:
            if u - tO < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('look', u, t), 120); occ.append(bb)
            if u > w('testar'): E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'massa':
        tE = w('E'); tSe = w('Se'); tq = w('quase')
        if u < tE:   # Remo de 1,75 m ao lado do Remo de 5 mm, com lupa
            inf, bb = put(img, remo, react(u, t, [w('trezentas') - 0.2]), 76, scale=0.8); occ.append(bb)
            inf2, bb2 = put(img, mini, breathe(IDLE, t), 150, scale=0.1, shadow=False)
            def inner(sub):
                put(sub, mini, pose_for('look', u, t), 170, ground=226, scale=0.45, shadow=False)
            occ.append(lens(img, 170, 200, 26, inner))
            line(img, 150, GROUND - 4, 160, 220, K['st2'], 1)
            if u > w('trezentas') - 0.2: occ.append(panel(img, 'X350', 104, 160, acc))
        elif u < tSe:   # o cubo se divide
            k = cl((u - tE - 0.3) / 2.2)
            n = [1, 2, 4, 8, 16, 32][min(5, int(k * 6))]
            occ.append(cube_split(img, 160, 208, 64, n, acc))
            inf, bb = put(img, remo, react(u, t, [w('quarenta') - 0.1]), 60, scale=0.6); occ.append(bb)
            if n >= 16:
                for i in range(14):   # cubinhos voando pra fora
                    a = i * 0.45; r = 40 + ((u * 50 + i * 9) % 50)
                    rect(img, 160 + math.cos(a) * r, 208 + math.sin(a) * r * 0.6, 2, 2, acc)
        else:   # se os 70 kg ficassem: afunda a balança
            k = u - tSe
            drop = ease(cl((k - 0.4) / 0.5))
            sink = ease(cl((k - 0.9) / 0.4))
            ob, py = scale_plate(img, 140, sink, acc); occ.append(ob)
            my = lerp(160, py - 4, drop)
            inf, bb = put(img, mini, pose_for('recoil', k - 0.9, t) if k > 0.9 else pose_for('lookup', k, t), 140, ground=int(my), scale=0.2, shadow=False)
            arrow_dn(img, 108, int(my) - 22, acc)
            if 0.9 < k < 1.2: shake = 2
            if 0.9 < k < 0.97: flash = 1
            occ.append((98, int(my) - 24, 152, int(my) + 1))
            if k > 0.9: occ.append(panel(img, '70 KG', 116, 168, K['white']))
            if u > tq - 0.3:
                occ.append(osmium(img, 196, GROUND - 16)); draw_text(img, 'METAL', 212 - tw('METAL', 2) // 2 - 4, GROUND - 34, K['b3'], 2); occ.append((186, GROUND - 36, 232, GROUND - 18))
            if u > w('denso') - 0.2: occ.append(panel(img, '1,9 MI X', 40, 230, acc))
            wmood = 'squint' if k > 1 else 'wow'
    elif cena == 'atomos':
        tP = w('Pra'); tc = w('cérebro'); tSo = w('Sobraria'); tp = w('pensar')
        if u < tP:   # zoom no braço: os átomos não encolhem
            inf, bb = put(img, mini, pose_for('look', u, t), 70, scale=0.7); occ.append(bb)
            ex, ey = J(inf, 'elL')
            def inner(sub):
                sub[(np.hypot(xx - 176, yy - 200) < 40)] = K['sk1']
                for y in range(166, 236, 10):
                    for x in range(140, 214, 10):
                        disc(sub, x + (y // 10 % 2) * 5 + math.sin(t * 9 + x) * 0.8, y, 3.5, K['b3'], K['ink'])
            occ.append(lens(img, 176, 200, 36, inner))
            line(img, ex, ey, 148, 214, K['st2'], 1)
            if u > w('encolhe') - 0.2:
                draw_text(img, 'MESMO', 176 - tw('MESMO', 2) // 2, 244, K['white'], 2) if False else None
        elif u < tSo:   # joga fora os átomos, inclusive os do cérebro
            k = u - tP
            inf, bb = put(img, mini, pose_for('strain', u, t), 110, scale=0.7); occ.append(bb)
            rng = np.random.default_rng(int(t * 12))
            cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
            for i in range(26):
                ph = (k * 0.9 + i / 26) % 1
                a = i * 2.39; r = 8 + ph * 90
                disc(img, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.6, 2.5, K['b3'], K['ink'])
            if u > tc - 0.3:
                hx_, hy_ = J(inf, 'head')
                if int(t * 5) % 2: disc(img, hx_, hy_ - 4, 3, acc)
                occ.append(brain(img, 196, 176, K['sk2'], r=11 * max(0.15, 1 - ease(cl((u - tc) / 1.0)))))
            wmood = 'squint'
        else:   # sobra 1,6 mg: um grão de areia tentando pensar
            k = u - tSo
            occ.append(precision(img, 130, 226, '1,6 MG' if k > 1.0 else f'{max(1.6, 70 - k * 70):.1f}'.replace('.', ',') + ' KG' if k <= 1.0 else '', acc))
            gx = 112
            rect(img, gx - 1, 213, 9, 8, K['ink']); rect(img, gx, 214, 7, 6, K['tile']); rect(img, gx + 1, 215, 2, 2, K['white'])
            inf, bb = put(img, mini, pose_for('look', u, t), 146, ground=220, scale=0.16, shadow=False); occ.append((106, 204, 156, 222))
            if u > w('Um') - 0.1: draw_text(img, 'AREIA', gx - 14, 200, K['tile'], 2); occ.append((gx - 16, 198, gx + 18, 214))
            if u > tp - 0.2:
                for j in range(3):
                    if (t * 2 + j * 0.3) % 1.5 < 1: disc(img, 154 + j * 6, 196 - j * 6, 1 + j, K['white'])
            wmood = 'squint'
    elif cena == 'formiga':
        tN = w('Não'); tQ = w('Quanto'); tSo = w('Só'); tO = w('O', 1)
        if u < tN:   # a formiga levanta uma folha; pescoço brilha; medidor 5.000X
            k = ease(cl((u - 1.2) / 1.0))
            ax = 120
            occ.append(ant(img, ax, GROUND - 4, 2.6, t, walk=False, glow=k, acc=acc))
            lx, ly = ax + 40, GROUND - 4 - 40 - 30 * k
            m = (((xx - lx) / 34) ** 2 + ((yy - ly) / 9) ** 2) < 1
            img[m] = K['leaf']
            img[m & (np.abs(yy - ly) < 1)] = K['ink']
            occ.append((int(lx - 34), int(ly - 9), int(lx + 34), int(ly + 9)))
            v = int(5000 * ease(cl((u - w('cinco') + 0.3) / 1.0)))
            if u > w('cinco') - 0.4: occ.append(panel(img, f'{v:,}X'.replace(',', '.'), 40, 232, acc))
            wmood = 'wow'
        elif u < tSo:   # seção (força) x volume (peso): o cubo cai mais rápido
            f = 1.0 - 0.75 * ease(cl((u - tN - 1.0) / 3.0))
            r = 24 * f; sz = int(52 * f ** 1.5)
            disc(img, 100, 206, r + 1, K['ink']); disc(img, 100, 206, r, K['f0']); disc(img, 100, 206, r * 0.6, K['sk1'])
            draw_text(img, 'FORÇA', 100 - tw('FORÇA', 2) // 2, 238, K['white'], 2)
            occ.append(cube_split(img, 190, 206, max(4, sz), 1, K['st2']))
            draw_text(img, 'PESO', 190 - tw('PESO', 2) // 2, 238, K['white'], 2)
            occ.append((60, 176, 132, 254)); occ.append((158, 174, 230, 254))
        else:   # o Remo-formiga não levanta o torrão
            k = u - tSo
            occ.append(sugar(img, 150, 168, 70))
            pose = LIFT if k < 0.6 else pose_for('strain', u, t) if u < tO else pose_for('shrug', u - tO, t)
            inf, bb = put(img, mini, pose, 136, ground=GROUND - 6, scale=0.5); occ.append(bb)
            if u < tO and int(t * 8) % 2: rect(img, bb[2] + 2, bb[1] + 4, 2, 2, K['b4'])
            if u > w('mil', 1) - 0.2: occ.append(panel(img, '1.000X', 40, 232, acc))
            wmood = 'squint' if u > tO else 'ok'
    elif cena == 'frio':
        tO = w('O', 1); tp = w('perderia')
        if u < tO:   # o musaranho e o coração a mil
            rate = 300 + 1200 * ease(cl((u - w('coração') + 0.3) / 2.0))
            occ.append(shrew(img, 140, GROUND - 2, t, rate, acc, s=2.0))
            v = int(rate)
            if u > w('coração') - 0.3: occ.append(panel(img, f'{v:,} BPM'.replace(',', '.'), 120, 160, acc))
            occ.append(panel(img, '1,8 G', 40, 236, K['white']))
            # termômetro
            rect(img, 226, 176, 6, 60, K['ink']); rect(img, 227, 177, 4, 58, K['white']); disc(img, 229, 238, 5, K['f0'], K['ink'])
            rect(img, 228, 214 - 4 * math.sin(t), 2, 24, K['f0'])
            occ.append((222, 174, 236, 244))
        else:   # balança: musaranho x Remo-formiga; o Remo esfria
            def L_(x, y): shrew(img, x, y, t, 1500, acc, s=0.8)
            def R_(x, y):
                b = mini_frio if u > tp else mini
                pose = SHIVER if u > tp else breathe(IDLE, t)
                put(img, b, pose, x + (1 if (u > tp and int(t * 20) % 2) else 0), ground=y, scale=0.18, shadow=False)
            occ.append(balance(img, 136, 1.0 * ease(cl((u - tO - 0.3) / 0.6)), L_, R_))
            if u > tp:
                heat_waves(img, 196, 176, t, K['f1'])
                wmood = 'squint'
            occ.append(panel(img, '1.000X', 108, 244 - 6, acc) if False else (0, 0, 0, 0))
    elif cena == 'placar':
        ts = [W('encolher', 'placar'), W('Força', 'placar'), W('Ficar', 'placar')]
        tv = W('Veredito', 'placar')
        inf, bb = put(img, remo, pose_for('shrug' if t > tv else 'look', u, t), 46); occ.append(bb)
        items = [('MESMO PESO', 'x'), ('FORÇA', 'ok'), ('MAMÍFERO', 'x')]
        rect(img, 76, 160, 162, 70, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 21; ep.text(img, nm, 82, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'meio': icon_meio(img, 228, y + 7, K['f2'])
                    elif who == 'x': icon_x(img, 228, y + 7, K['f0'])
                    else: icon_ok(img, 228, y + 7, K['lime'])
        occ.append((74, 158, 240, 232))
        if t > tv + 0.6: occ.append(panel(img, 'IMPOSSÍVEL', 100, 238, K['f0']))
        wmood = 'squint' if t > tv else 'ok'
    elif cena == 'loop':
        tS = w('subiu'); tF = w('formiga'); tAc = w('Achou'); tA = w('A')
        occ.append(anthill(img, 40))
        occ.append(bowl(img, 150, 168, 2))
        cube_xy = (176, 168)
        if u < tF:   # sobe no açucareiro e senta num cubo
            k = ease(cl((u - tS + 0.3) / 1.2))
            x = lerp(100, cube_xy[0] + 8, k); g = lerp(230, cube_xy[1] - 16, k)
            pose = pose_for('walk', u, t) if u < tS + 0.9 else breathe(SIT, t)
            occ.append(sugar(img, cube_xy[0], cube_xy[1] - 16, 16))
            inf, bb = put(img, mini, pose, x, ground=int(g) if u >= tS + 0.9 else int(g), scale=0.3, shadow=False); occ.append(bb)
        else:   # a formiga carrega o Remo + cubo pro formigueiro
            k = u - tF
            sn = 1.2 < k < 2.2
            ax = lerp(290, 232, ease(cl(k / 1.2))) if k < 2.2 else lerp(232, 84, ease(cl((k - 2.2) / (tA - tF - 2.6))))
            occ.append(ant(img, ax, 230, 1.6, t, face=-1, walk=not sn, sniff=sn))
            if k < 2.2:
                occ.append(sugar(img, cube_xy[0], cube_xy[1] - 16, 16))
                inf, bb = put(img, mini, breathe(SIT, t), cube_xy[0] + 8, ground=cube_xy[1] - 16, scale=0.3, shadow=False); occ.append(bb)
            else:
                cx = ax + 4; cy = 230 - 28 + int(math.sin(t * 10))
                occ.append(sugar(img, cx - 8, cy - 14, 16))
                pose = POINT if u > tA else breathe(SIT, t)
                inf, bb = put(img, mini, pose, cx, ground=cy - 14, scale=0.3, shadow=False); occ.append(bb)
                if u > tA and int(t * 3) % 2: disc(img, bb[2] + 2, (bb[1] + bb[3]) / 2, 2, K['lime'])
                if tAc < u < tA:
                    for j in range(3):   # migalhas de "farelo"
                        rect(img, ax + 30 + j * 9, 228 - (j % 2) * 2, 2, 2, K['sugar'])
            wmood = 'wow' if u < tA else 'squint'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
