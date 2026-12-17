"""O planeta onde uma hora vale sete anos? — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: traje branco-creme, capacete redondo com viseira âmbar e faixa laranja no braço (sem logos ou bandeiras).
Buraco negro original: disco achatado magenta e laranja, inclinado, com anel fino (sem o halo dobrado famoso);
planeta de dunas cor de areia; nave em cápsula oval com duas asinhas.
python3 ep_planeta.py --frames 1,9.5   |   python3 ep_planeta.py A END tag"""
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
for nome, cor in (('navy', '#0b1030'), ('mag', '#c03a8a'), ('cream', '#efe6cf'), ('sand', '#d8b878'), ('grn', '#3e8a4a')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
aliens._m('trajeb', ['#8e98a8', '#d4dce6', '#efe6cf', '#fff8e7'])
aliens._m('trajeb2', ['#525a6a', '#8e98a8', '#d4dce6', '#efe6cf'])
aliens._m('viseira', ['#6a4232', '#a8403e', '#e07a44', '#fbe2a0'])
aliens._m('faixa', ['#8a4e44', '#a8403e', '#e07a44', '#fbe2a0'])
import rig
from rig import V, sd_box, sd_ell, sd_capsule, frame_from

def _suit(P, helmet):
    out, J_ = remo(P)
    out = [({'preto2': 'trajeb', 'preto': 'trajeb2'}.get(m, m), f) for m, f in out]
    ex = [('trajeb', lambda p, a=J_['elR'], b=J_['wrR']: sd_capsule(p, a, b, 3.6, 3.2))]   # manga do antebraço direito
    sh, el = J_['shL'], J_['elL']
    ex.append(('faixa', lambda p, a=sh + (el - sh) * 0.4, b=sh + (el - sh) * 0.6: sd_capsule(p, a, b, 4.5, 4.3)))
    for s in 'LR':   # luvas
        d = J_['d2' + s]; Rh = frame_from(d, up=J_['Rch'] @ V(0, 0, 1))
        ex.append(('trajeb2', lambda p, c=J_['wr' + s] + d * 3.4, Rh=Rh: sd_box(p, c, (2.5, 3.6, 1.6), 1.1, Rh)))
    ex.append(('trajeb2', lambda p, c=J_['chest'] + J_['Rch'] @ V(0, 0, -7.0): sd_box(p, c, (9.0, 9.0, 3.0), 2.0, J_['Rch'])))   # mochila
    if helmet:
        hc, Rh = J_['head'], J_['Rhd']
        out = [(m, f) for m, f in out if m not in ('cabelo', 'barba')]
        ex.append(('trajeb', lambda p, c=hc + Rh @ V(0, 1.0, 0): np.maximum(sd_ell(p, c, V(10.5, 11.0, 10.5), Rh), -sd_ell(p, c + Rh @ V(0, 0, 8.0), V(7.0, 6.0, 5.0), Rh))))
        ex.append(('viseira', lambda p, c=hc + Rh @ V(0, 1.0, 4.2): sd_ell(p, c, V(7.4, 6.4, 5.6), Rh)))
        ex.append(('trajeb2', lambda p, c=hc + Rh @ V(0, -9.0, 0): sd_ell(p, c, V(9.5, 2.5, 9.0), Rh)))   # gola
    return out + ex, J_

def astronauta(P): return _suit(P, True)
def astro_sem(P): return _suit(P, False)

ACCS = dict(hook='#ff7a3d', ch1='#4dffb8', ch2='#a07cff', ch3='#ffd34d', ch4='#ff4fb0', score='#ffd34d', joke='#ff7a3d')
CH = dict(gancho='hook', gps='ch1', gravidade='ch2', cabeca='ch3', buraco='ch4', placar='score', loop='joke')
LUGAR = dict(gancho='dunes', gps='orbit', gravidade='lab', cabeca='lab2', buraco='space', placar='lab2', loop='home')
S = ST
SEALS = {S['gps']: '1 GPS', S['gravidade']: '2 EFEITOS', S['cabeca']: '3 CABEÇA', S['buraco']: '4 BURACO'}
LAB = [(0.0, W('O', 'gancho', 1) - 0.1, 'UMA HORA', '= SETE ANOS?', 'white'),
       (W('O', 'gancho', 1) - 0.1, S['gps'], 'COBAIA: REMO', None, 'acc'),
       (W('Os', 'gps'), W('Parece', 'gps', 1), '+38 MILIONÉSIMOS', 'DE SEGUNDO/DIA', 'acc'),
       (W('Parece', 'gps', 1), S['gravidade'], 'SEM CORREÇÃO:', '10 KM POR DIA', 'white'),
       (W('A', 'gravidade'), W('Ou', 'gravidade'), 'VELOCIDADE: -7', 'GRAVIDADE: +45', 'acc'),
       (W('Ou', 'gravidade'), S['cabeca'], 'MAIS GRAVIDADE', 'TEMPO MAIS LENTO', 'white'),
       (S['cabeca'] + 1.2, W('Sua', 'cabeca'), '33 CENTÍMETROS', 'O DE CIMA ADIANTA', 'acc'),
       (W('Sua', 'cabeca'), S['buraco'], '90 BILIONÉSIMOS', 'NUMA VIDA', 'white'),
       (S['buraco'] + 1.2, W('Pra', 'buraco'), '~60 MIL VEZES', 'MAIS LENTO', 'acc'),
       (W('Pra', 'buraco'), S['placar'], '1 PARTE EM', '100 TRILHÕES', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'EM PARTE', 'O TEMPO ESTICA', 'acc'),
       (S['loop'], W('A', 'loop'), '7 ANOS DE BOLETO', None, 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('Já', 'gps'), 0.6), (S['cabeca'], 0.65), (W('gira', 'buraco'), 0.2), (W('Veredito', 'placar'), 0.5)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
WAVE = P(armL=(2.6, 0.5, 0.6), armR=(0.2, 0.3, 0.5), head=(-0.05, 0.1, 0.1))
WATCH = P(armL=(1.2, 0.0, 1.9), head=(0.3, 0.1, 0), chest=(0.08, 0.05, 0))

# ---------------- desenho base ----------------
def ell(img, cx, cy, rx, ry, col, ol=None, ang=0.0):
    R = max(rx, ry) + 3
    x0, x1 = int(max(0, cx - R)), int(min(AW, cx + R)); y0, y1 = int(max(0, cy - R)), int(min(AH, cy + R))
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1]
    c, s = math.cos(ang), math.sin(ang); dx, dy = X + 0.5 - cx, Y + 0.5 - cy
    u, v = dx * c + dy * s, -dx * s + dy * c
    if ol is not None: img[y0:y1, x0:x1][(u / (rx + 1)) ** 2 + (v / (ry + 1)) ** 2 <= 1] = ol
    img[y0:y1, x0:x1][(u / max(rx, .5)) ** 2 + (v / max(ry, .5)) ** 2 <= 1] = col

def stamp(img, s, x, y, col, k):
    if k <= 0: return None
    w = tw(s, 2) + 12; h = 22; off = int(6 * (1 - eout(cl(k / 0.25))))
    rect(img, x - 2 - off, y - 2 - off, w + 4 + 2 * off, h + 4 + 2 * off, col); rect(img, x - off + 1, y - off + 1, w - 2 + 2 * off, h - 2 + 2 * off, K['ink'])
    draw_text(img, s, x + 6, y + 4, col, 2)
    return (x - 2 - off, y - 2 - off, x + w + 2 + off, y + h + 2 + off)

def blackhole(img, cx, cy, r, t, tilt=0.28):
    """buraco negro original: disco achatado magenta e laranja, anel fino; sem halo dobrado"""
    rx, ry = r * 2.7, r * 2.7 * tilt
    def disk(front):
        for i in range(260):
            a = i / 260 * math.tau + t * 0.8
            for rr, col in ((1.25, K['f2']), (1.55, K['f1']), (1.9, K['mag']), (2.3, K['purp'])):
                x = cx + math.cos(a) * rx * rr / 2.3; y = cy + math.sin(a) * ry * rr / 2.3
                if (math.sin(a) > 0) == front and (i + int(rr * 10)) % 3:
                    rect(img, x, y, 2, 1, col)
    disk(False)
    disc(img, cx, cy, r + 2, K['f1']); disc(img, cx, cy, r + 1, K['mag']); disc(img, cx, cy, r, K['ink'])
    disk(True)
    for i in range(120):   # anel fino
        a = i / 120 * math.tau
        if i % 2: rect(img, cx + math.cos(a) * (rx + 4), cy + math.sin(a) * (ry + 2), 1, 1, K['f2'])
    return (int(cx - rx - 5), int(cy - max(r, ry) - 4), int(cx + rx + 5), int(cy + max(r, ry) + 4))

def ship(img, x, y, t, flame=True):
    """cápsula oval com duas asinhas curtas"""
    if flame:
        for k in range(6): rect(img, x - 3 + (k % 3) * 2, y + 14 + k * 2 + int(t * 30) % 2, 3, 3, K['f2'] if k < 3 else K['f1'])
    line(img, x - 12, y + 6, x - 22, y + 14, K['ink'], 5); line(img, x + 12, y + 6, x + 22, y + 14, K['ink'], 5)
    line(img, x - 12, y + 6, x - 21, y + 13, K['f1'], 3); line(img, x + 12, y + 6, x + 21, y + 13, K['f1'], 3)
    ell(img, x, y, 13, 17, K['cream'], K['ink']); ell(img, x - 4, y - 4, 5, 9, K['white'])
    disc(img, x, y - 5, 5, K['ink']); disc(img, x, y - 5, 4, K['f1']); rect(img, x - 2, y - 7, 2, 2, K['f2'])
    return (x - 23, y - 18, x + 23, y + 28)

def wristwatch(img, x, y, s, acc, col=None):
    w = tw(s, 2) + 14
    rect(img, x - 4, y + 5, w + 8, 8, K['st0'])
    rect(img, x - 1, y - 1, w + 2, 20, K['ink']); rect(img, x, y, w, 18, K['st1']); rect(img, x + 2, y + 2, w - 4, 14, K['ink'])
    draw_text(img, s, x + 7, y + 3, col if col is not None else acc, 2)
    return (x - 5, y - 2, x + w + 5, y + 20)

def calendar(img, x, y, year, acc):
    rect(img, x - 1, y - 1, 66, 44, K['ink']); rect(img, x, y, 64, 42, K['white']); rect(img, x, y, 64, 10, K['f0'])
    for k in range(4): rect(img, x + 8 + k * 16, y - 3, 2, 6, K['st0'])
    s = str(year); draw_text(img, s, x + 32 - tw(s, 2) // 2, y + 18, K['ink'], 2)
    return (x - 2, y - 4, x + 66, y + 44)

def plant(img, x, gy, grow, t):
    rect(img, x - 7, gy - 10, 14, 10, K['br1']); rect(img, x - 8, gy - 12, 16, 3, K['br2'])
    h = lerp(8, 44, grow)
    line(img, x, gy - 12, x, gy - 12 - h, K['br1'], max(1, int(1 + grow * 3)))
    r = lerp(4, 16, grow)
    disc(img, x + math.sin(t) * 0.5, gy - 12 - h, r, K['grn'], K['ink'])
    if grow > 0.5: disc(img, x - r * 0.6, gy - 8 - h, r * 0.7, K['grn'], K['ink']); disc(img, x + r * 0.6, gy - 6 - h, r * 0.7, K['grn'], K['ink'])

def earth(img, cx, cy, r, t):
    m = np.hypot(xx - cx, yy - cy) < r
    img[m] = K['b2']
    rng = np.random.default_rng(5)
    for k in range(9):   # continentes
        a = rng.uniform(0, math.tau) + t * 0.05; rr = rng.uniform(0, r * 0.9)
        ccx, ccy = cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.6
        mm = m & (np.hypot((xx - ccx) * 0.8, yy - ccy) < rng.uniform(10, 26)); img[mm] = K['grn']
    img[m & (np.hypot(xx - cx, yy - cy) > r - 3)] = K['b4']

def satellite(img, x, y, t):
    rect(img, x - 20, y - 4, 14, 8, K['b2']); rect(img, x + 7, y - 4, 14, 8, K['b2'])
    for k in range(3): rect(img, x - 20 + k * 5, y - 4, 1, 8, K['b0']); rect(img, x + 7 + k * 5, y - 4, 1, 8, K['b0'])
    rect(img, x - 7, y - 6, 14, 12, K['ink']); rect(img, x - 6, y - 5, 12, 10, K['f2']); rect(img, x - 6, y - 5, 12, 2, K['white'])
    if int(t * 3) % 2: rect(img, x - 1, y - 9, 2, 3, K['f0'])
    return (x - 21, y - 10, x + 22, y + 7)

def clock(img, cx, cy, r, a, col, lbl=None, acc=None):
    disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['white'])
    for k in range(12): b = k * math.tau / 12; rect(img, cx + math.cos(b) * (r - 3), cy + math.sin(b) * (r - 3), 1, 1, K['ink'])
    line(img, cx, cy, cx + math.cos(a - math.pi / 2) * (r - 3), cy + math.sin(a - math.pi / 2) * (r - 3), col, 2); disc(img, cx, cy, 2, K['ink'])
    if lbl: draw_text(img, lbl, cx - tw(lbl, 2) // 2, cy + r + 4, acc if acc is not None else K['white'], 2)
    return (int(cx - max(r + 2, tw(lbl or '', 2) / 2 + 1)), int(cy - r - 2), int(cx + max(r + 2, tw(lbl or '', 2) / 2 + 1)), int(cy + r + (20 if lbl else 2)))

def phone_map(img, x, y, t, drift, acc):
    """celular com mapa; o alfinete escorrega pra longe"""
    w, h = 64, 100
    rect(img, x - 2, y - 2, w + 4, h + 4, K['ink']); rect(img, x, y, w, h, K['st0']); rect(img, x + 3, y + 6, w - 6, h - 14, K['grn'])
    for k in range(5): rect(img, x + 3, y + 14 + k * 16, w - 6, 3, K['st2'])
    for k in range(3): rect(img, x + 12 + k * 18, y + 6, 3, h - 14, K['st2'])
    px_, py = x + 20, y + 60
    disc(img, px_, py, 3, K['b2'], K['ink'])   # você está aqui
    tx = px_ + drift * 34; ty = py - drift * 40
    for k in range(0, int(math.hypot(tx - px_, ty - py)), 4):
        a = k / max(1, math.hypot(tx - px_, ty - py)); rect(img, lerp(px_, tx, a), lerp(py, ty, a), 2, 1, K['f0'])
    disc(img, tx, ty - 6, 5, K['f0'], K['ink']); line(img, tx, ty - 2, tx, ty + 2, K['f0'], 2); disc(img, tx, ty - 6, 2, K['white'])
    return (x - 3, y - 3, x + w + 3, y + h + 3)

def balance(img, cx, y, tilt, lv, rv, acc, t):
    """balança: velocidade -7 (esquerda) contra gravidade +45 (direita)"""
    rect(img, cx - 2, y, 4, GROUND - y, K['st1']); rect(img, cx - 16, GROUND - 4, 32, 4, K['st1'])
    a = tilt * 0.25
    lx, ly = cx - 60 * math.cos(a), y + 60 * math.sin(a)
    rx, ry = cx + 60 * math.cos(a), y - 60 * math.sin(a)
    line(img, lx, ly, rx, ry, K['st2'], 3); disc(img, cx, y, 4, K['f2'], K['ink'])
    for (px_, py, v, col, up) in ((lx, ly, lv, K['b3'], False), (rx, ry, rv, K['g1'] if 'g1' in K else K['grn'], True)):
        line(img, px_, py, px_ - 12, py + 20, K['st1'], 1); line(img, px_, py, px_ + 12, py + 20, K['st1'], 1)
        rect(img, px_ - 16, py + 20, 32, 4, K['st2'])
        if v:
            draw_text(img, v, px_ - tw(v, 2) // 2, py + 28, col, 2)
            ax = px_; ay = py + 2 + 2 * math.sin(t * 5)
            if up: line(img, ax, ay + 14, ax, ay, col, 3); line(img, ax - 4, ay + 4, ax, ay, col, 2); line(img, ax + 4, ay + 4, ax, ay, col, 2)
            else: line(img, ax, ay, ax, ay + 14, col, 3); line(img, ax - 4, ay + 10, ax, ay + 14, col, 2); line(img, ax + 4, ay + 10, ax, ay + 14, col, 2)
    return (int(lx - 30), int(min(ly, ry) - 4), int(rx + 30), GROUND)

def gravity_sheet(img, t, depth, acc):
    """lençol de gravidade: grade afunda em volta da bola pesada; relógio perto gira devagar, longe gira rápido"""
    cx, cy = 135, 214
    def py(x, y0):
        d = math.hypot((x - cx) / 1.6, (y0 - cy) * 2.2)
        return y0 + depth * 28 * math.exp(-(d / 30) ** 2)
    for j in range(8):
        y0 = 180 + j * 9; prev = None
        for x in range(40, 232, 3):
            p = (x, py(x, y0))
            if prev: line(img, prev[0], prev[1], p[0], p[1], K['b3'] if j % 2 else K['purp'], 1)
            prev = p
    for i in range(12):
        x = 44 + i * 17; prev = None
        for y0 in range(180, 245, 3):
            p = (x, py(x, y0))
            if prev: line(img, prev[0], prev[1], p[0], p[1], K['purp'], 1)
            prev = p
    disc(img, cx, cy + depth * 22, 12, K['ink']); disc(img, cx, cy + depth * 22, 11, K['deep']); disc(img, cx - 4, cy + depth * 22 - 4, 3, K['haze'])
    occ = [(38, 176, 234, 250)]
    occ.append(clock(img, cx + 30, cy + depth * 8, 9, t * 0.5, acc))       # perto: devagar
    occ.append(clock(img, 214, 176, 9, t * 4.0, acc))                       # longe: rápido
    return occ

def atomic(img, x, y, t, rate, acc):
    rect(img, x - 1, y - 1, 52, 30, K['ink']); rect(img, x, y, 50, 28, K['st1']); rect(img, x + 2, y + 2, 46, 4, K['st2'])
    on = int(t * rate) % 2
    rect(img, x + 6, y + 10, 14, 12, K['b4'] if on else K['b1']); rect(img, x + 26, y + 12, 18, 3, K['st0']); rect(img, x + 26, y + 18, 12, 3, K['st0'])
    if on: rect(img, x + 4, y + 8, 18, 16, K['b4']) if False else None
    return (x - 2, y - 2, x + 52, y + 30)

def chevrons(img, x, y, n, t, col, speed):
    for k in range(n):
        a = (t * speed + k / n) % 1.0
        xx_ = x + a * 18
        line(img, xx_, y - 4, xx_ + 4, y, col, 2); line(img, xx_ + 4, y, xx_, y + 4, col, 2)

def speedo(img, cx, cy, v, acc, t):
    disc(img, cx, cy, 34, K['ink']); disc(img, cx, cy, 32, K['st0'])
    for k in range(11):
        a = math.pi + k * math.pi / 10
        line(img, cx + math.cos(a) * 24, cy + math.sin(a) * 24, cx + math.cos(a) * 30, cy + math.sin(a) * 30, K['f0'] if k >= 9 else K['st2'], 2 if k >= 9 else 1)
    a = math.pi + math.pi * cl(v)
    line(img, cx, cy, cx + math.cos(a) * 27, cy + math.sin(a) * 27, acc, 2); disc(img, cx, cy, 3, K['st2'])
    rect(img, cx - 34, cy + 2, 68, 32, K['ink'])
    return (cx - 35, cy - 35, cx + 35, cy + 34)

def magnifier(img, x, y, t, acc):
    disc(img, x, y, 20, K['ink']); disc(img, x, y, 18, K['b0'])
    rect(img, x - 14, y - 2, 13, 4, K['f0']); rect(img, x + 1, y - 2, 13, 4, acc)   # o limite e o ponteiro quase encostando
    rect(img, x, y - 6, 1, 12, K['white'])
    line(img, x + 13, y + 13, x + 24, y + 24, K['ink'], 6); line(img, x + 13, y + 13, x + 24, y + 24, K['br2'], 4)
    return (x - 21, y - 21, x + 27, y + 27)

def mailbox(img, x, open_):
    rect(img, x - 1, 190, 40, 30, K['ink']); rect(img, x, 191, 38, 28, K['f0']); rect(img, x + 16, 220, 6, GROUND - 220, K['st0'])
    if open_ > 0: rect(img, x - 8 * open_, 191, 8 * open_, 28, K['mag'])
    rect(img, x + 4, 198, 30, 3, K['ink'])
    return (x - 10, 188, x + 40, GROUND)

def envelopes(img, x, k, t):
    rng = np.random.default_rng(4)
    for i in range(int(36 * cl(k))):
        a = rng.uniform(-0.5, 0.5); v = rng.uniform(40, 110); tk = max(0, k - i * 0.02)
        ex = x + math.cos(math.pi + a) * v * tk * 0.6 - 10; ey = 200 + 60 * tk * tk - 20 * tk + rng.uniform(-5, 5)
        ey = min(ey, GROUND - 5 - (i % 6) * 3); ex = max(70, ex)
        rect(img, ex - 1, ey - 1, 12, 9, K['ink']); rect(img, ex, ey, 10, 7, K['white']); line(img, ex, ey, ex + 5, ey + 3, K['st1'], 1); line(img, ex + 10, ey, ex + 5, ey + 3, K['st1'], 1)

def zoom(img, cx, cy, z):
    if z <= 1.001: return img
    ys = np.clip(((np.arange(AH) - cy) / z + cy).astype(int), 0, AH - 1)
    xs = np.clip(((np.arange(AW) - cx) / z + cx).astype(int), 0, AW - 1)
    return img[ys][:, xs]

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def stars(img, seed, n, ymax=AH):
    rng = np.random.default_rng(seed)
    for k in range(n): img[int(rng.uniform(0, ymax)), int(rng.uniform(0, AW))] = K['white'] if k % 4 else K['b3']
def build_dunes():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['navy']; stars(img, 2, 80, 240)
    img[yy >= 236 + 6 * np.sin(xx * 0.03 + 1)] = K['br2']
    img[yy >= GROUND - 4 + 3 * np.sin(xx * 0.05)] = K['sand']
    img[yy >= GROUND + 20] = K['br2']
    rip = (np.sin(xx * 0.14 + np.sin(yy * 0.2) * 3) > 0.96) & (yy > GROUND + 2) & (yy % 5 == 0); img[rip] = K['sk1']
    return img
def build_orbit():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['navy']; stars(img, 7, 90)
    earth(img, 135, 420, 190, 0)
    return img
def build_lab(two=False):
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['deep']
    img[(yy % 24 == 0) & (yy < GROUND)] = K['purp']
    if two:
        for y in (192, 236): rect(img, 130, y, 110, 4, K['br1'])   # prateleiras
    floor(img, GROUND, 'st0', 'deep', 'ink')
    return img
def build_space():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['navy']; stars(img, 11, 110)
    return img
def build_home():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['purp']
    img[(xx % 20 == 0) & (yy < GROUND)] = K['deep']
    rect(img, 20, 176, 56, 86, K['br0']); rect(img, 24, 180, 48, 82, K['br1']); disc(img, 64, 222, 2, K['f2'])   # porta
    floor(img, GROUND, 'br1', 'br0', 'ink')
    return img
BG = dict(dunes=build_dunes(), orbit=build_orbit(), lab=build_lab(), lab2=build_lab(True), space=build_space(), home=build_home())

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('dunes', 'orbit', 'space'):
        for k in range(20):
            if int(t * 3 + k * 1.7) % 5 == 0: img[int(rng.uniform(0, 250)), int(rng.uniform(0, AW))] = K['b4']
    if place == 'dunes':
        for k in range(16):
            x = (rng.uniform(0, AW) + t * rng.uniform(20, 50)) % AW; y = rng.uniform(240, GROUND + 6)
            rect(img, x, y, 2, 1, K['sk2'])
    elif place in ('lab', 'lab2'):
        if int(t * 2) % 2: rect(img, 20, 160, 6, 2, K['b4'])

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
        tV = W('Você', 'gancho') - t0; tEn = W('envelheceu', 'gancho') - t0; tO = W('O', 'gancho') - t0; tO1 = W('O', 'gancho', 1) - t0
        occ.append(blackhole(img, 196, 180, 9, t))
        if u < tV:   # a nave pousa nas dunas
            k = ease(cl(u / (tV - 0.3)))
            occ.append(ship(img, 120, lerp(150, GROUND - 28, k), t, k < 1))
            if k >= 1:
                for j in range(8): rect(img, 120 + (j - 4) * 6 * (1 + (u - tV + 0.3)), GROUND - 2 - j % 3, 2, 1, K['sk2'])
        elif u < tO:   # 1 hora lá, 7 anos aqui
            occ.append(ship(img, 200, GROUND - 28, t, False))
            inf, bb = put(img, astronauta, E.keyp([(0, breathe(IDLE, t)), (0.4, WATCH), (99, WATCH)], u - tV), 60); occ.append(bb)
            occ.append(wristwatch(img, 30, 236, '1 H', acc))
            yr = 2025 + min(7, int(cl((u - tV - 0.6) / 2.2) * 7))
            occ.append(calendar(img, 100, 162, yr, acc))
            if yr < 2032 and int(t * 12) % 2: rect(img, 100, 162, 64, 3, K['st1'])
            plant(img, 190, 246, cl((u - tEn + 0.4) / 1.2) if u > tEn - 0.4 else 0, t); occ.append((168, 180, 212, 246))
            wmood = 'wow' if u > tEn else 'ok'
        elif u < tO1:   # o tempo pode passar mais devagar?
            occ.append(ship(img, 200, GROUND - 28, t, False))
            inf, bb = put(img, astronauta, pose_for('look', u, t), 90); occ.append(bb)
            a = (u - tO) * 0.4
            occ.append(clock(img, 150, 200, 18, a, acc))
            E.qmark(img, 176, 176, acc); occ.append((174, 174, 190, 192))
        else:   # tchau pela viseira
            k = u - tO1
            if k < 0.07: flash = 1
            occ.append(ship(img, 200, GROUND - 28, t, False))
            p = E.keyp([(0, breathe(IDLE, t)), (0.3, WAVE), (0.6, dict(WAVE, armL=(2.6, 0.8, 0.9))), (0.9, WAVE), (1.2, dict(WAVE, armL=(2.6, 0.8, 0.9))), (1.5, WAVE), (99, WAVE)], k)
            inf, bb = put(img, astronauta, p, 110, yaw=0.15); occ.append(bb)
    elif cena == 'gps':
        tC = W('celular', 'gps') - t0; tOs = W('Os', 'gps') - t0; tT = W('trinta', 'gps') - t0; tP1 = W('Parece', 'gps', 1) - t0
        tD = W('dez', 'gps') - t0; tB = W('bairro', 'gps') - t0
        if u < tOs:   # satélite em órbita da Terra; celular aparece
            a = u * 0.5
            sx, sy = 135 + math.cos(a) * 90, 200 + math.sin(a) * 26
            occ.append(satellite(img, sx, sy, t))
            for k in range(30): b = k / 30 * math.tau; rect(img, 135 + math.cos(b) * 90, 200 + math.sin(b) * 26, 1, 1, K['b3']) if k % 2 else None
            if u > tC: occ.append(phone_map(img, 40, 156, t, 0, acc))
        elif u < tP1:   # relógio do satélite contra o do celular
            occ.append(satellite(img, 80, 168, t))
            occ.append(clock(img, 80, 206, 18, t * 2.0 + 0.6 * cl((u - tT) / 1.0), acc))
            occ.append(clock(img, 190, 206, 18, t * 2.0, K['st0']))
            rect(img, 176, 160, 28, 22, K['ink']); rect(img, 178, 162, 24, 18, K['st0']); rect(img, 182, 165, 16, 12, K['b2'])   # celular
            occ.append((174, 158, 206, 184))
            if u > tT: occ.append(stamp(img, '+38', 52, 238, acc, u - tT))
            draw_text(img, 'TERRA', 190 - tw('TERRA', 2) // 2, 238, K['white'], 2); occ.append((160, 236, 222, 252))
        else:   # sem correção, o mapa erra 10 km por dia
            drift = ease(cl((u - (tD - t0 + t0 - t0)) / 1.6)) if u > tD else 0.08 * (u - tP1)
            fall = cl((u - tB) / 0.4) if u > tB else 0
            occ.append(phone_map(img, 104, 156, t, min(1.0, drift) + fall * 0.0, acc))
            if u > tD: occ.append(panel(img, '10 KM', 38, 236, acc))
            inf, bb = put(img, astronauta, react(u, t, [tD + 0.2]) if u < tB else pose_for('recoil', u - tB, t), 210, flip=True, scale=0.62); occ.append(bb)
            if tB < u < tB + 0.3: shake = 2
            wmood = 'squint' if u > tD else 'ok'
    elif cena == 'gravidade':
        tA = W('A', 'gravidade') - t0; tS = W('sete', 'gravidade') - t0; tQ = W('quarenta', 'gravidade') - t0; tOu = W('Ou', 'gravidade') - t0
        if u < tOu:
            lv = '-7' if u > tS else None; rv = '+45' if u > tQ else None
            tilt = 0
            if u > tS: tilt = -0.4 * ease(cl((u - tS) / 0.5))
            if u > tQ:
                k = u - tQ; tilt = lerp(-0.4, 1.0, ease(cl(k / 0.4))) + 0.15 * math.exp(-k * 3) * math.sin(k * 18)
            occ.append(balance(img, 135, 196, tilt, lv, rv, acc, t))
            if u < tA: E.qmark(img, 128, 160, acc); occ.append((126, 158, 142, 176))
        else:
            occ += gravity_sheet(img, t, ease(cl((u - tOu) / 1.2)), acc)
            wmood = 'wow'
    elif cena == 'cabeca':
        tT = W('trinta', 'cabeca') - t0; tO = W('O', 'cabeca') - t0; tSu = W('Sua', 'cabeca') - t0; tN = W('noventa', 'cabeca') - t0
        if u < tSu:   # dois relógios atômicos, 33 cm de diferença
            fast = u > tO
            occ.append(atomic(img, 160, 162, t, 4.0 if fast else 2.0, acc))
            occ.append(atomic(img, 160, 206, t, 2.0, acc))
            if fast and u < tO + 0.08: flash = 1
            if u > tT:   # régua
                rect(img, 222, 176, 3, 44, K['f2']); rect(img, 218, 176, 10, 2, K['f2']); rect(img, 218, 218, 10, 2, K['f2'])
                occ.append(panel(img, '33 CM', 150, 240, acc)); occ.append((216, 174, 230, 222))
            inf, bb = put(img, remo, react(u, t, [tT + 0.2, tO + 0.2]), 60); occ.append(bb)
            wmood = 'wow' if fast else 'ok'
        else:   # a cabeça envelhece mais rápido que os pés
            pose = pose_for('look', u, t) if u < tN + 0.5 else pose_for('shrug', u - tN, t)
            inf, bb = put(img, remo, pose, 110); occ.append(bb)
            hx_, hy_ = J(inf, 'head')
            chevrons(img, hx_ + 14, hy_, 3, t, acc, 2.0); chevrons(img, hx_ + 14, GROUND - 6, 3, t, K['st1'], 0.5)
            occ.append((int(hx_) + 12, int(hy_) - 6, int(hx_) + 38, int(hy_) + 6)); occ.append((int(hx_) + 12, GROUND - 12, int(hx_) + 38, GROUND))
            if u > tN: occ.append(panel(img, '0,00000009 S', 70, 166, acc))
    elif cena == 'buraco':
        tSe = W('sessenta', 'buraco') - t0; tP = W('Pra', 'buraco') - t0; tG = W('gira', 'buraco') - t0; tU = W('uma', 'buraco', 1) - t0; tQ = W('Qualquer', 'buraco') - t0
        if u < tG:
            occ.append(blackhole(img, 135, 214, 14, t))
            orb = 48 if u < tP else lerp(48, 30, ease(cl((u - tP) / 1.2)))
            a = t * (1.0 if u < tP else 3.0)
            px_, py = 135 + math.cos(a) * orb * 1.6, 214 + math.sin(a) * orb * 0.4
            disc(img, px_, py, 5, K['sand'], K['ink']); rect(img, px_ - 2, py - 2, 2, 2, K['white'])
            if u > tSe:
                n = int(60000 * eout(cl((u - tSe) / 1.0)))
                s_ = f'X{n:,}'.replace(',', '.'); occ.append(panel(img, s_, 135 - (tw(s_, 2) + 10) // 2, 244, acc))
        else:   # gira no limite: velocímetro no talo; lupa na fresta mínima
            v = min(0.995, 0.6 + 0.4 * ease(cl((u - tG) / 0.6))) + 0.004 * math.sin(t * 40)
            if u > tQ: v -= 0.12 * ease(cl((u - tQ) / 0.6))
            occ.append(speedo(img, 110, 214, v, acc, t))
            if u > tU: occ.append(magnifier(img, 196, 196, t, acc))
            if tG < u < tU: shake = 1
            if u > tQ + 1.0: occ.append(stamp(img, 'NÃO FECHA', 150, 236, K['f0'], u - tQ - 1.0)); wmood = 'squint'
            else: wmood = 'wow'
            zm = (110, 200, 1 + 0.25 * ease(cl((u - tG) / 0.6)) * (1 - ease(cl((u - tU) / 0.6))))
    elif cena == 'placar':
        ts = [W('tempo', 'placar'), W('Uma', 'placar'), W('Planeta', 'placar')]
        inf, bb = put(img, astronauta, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('TEMPO LENTO', 'ok'), ('1 H = 7 ANOS', 'meio'), ('IR AO PLANETA', 'x')]
        rect(img, 60, 158, 184, 64, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 64, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 233, y + 7, K['grn'])
                    elif who == 'meio': icon_meio(img, 233, y + 7, K['f2'])
                    else: icon_x(img, 233, y + 7, K['f0'])
        occ.append((58, 156, 246, 224))
        tV = W('Veredito', 'placar')
        if t > tV + 0.6: occ.append(stamp(img, 'EM PARTE', 104, 228, acc, t - tV - 0.6))
        wmood = 'squint' if t > tV else 'ok'
    elif cena == 'loop':
        tV = W('voltou', 'loop') - t0; tB = W('boleto', 'loop') - t0; tA = W('A', 'loop') - t0
        op = ease(cl((u - tV) / 0.3)) if u > tV else 0
        occ.append(mailbox(img, 196, op))
        if u > tV: envelopes(img, 196, (u - tV) * 0.8, t)
        occ.append((70, 188, 240, GROUND))
        pose = pose_for('walk', u, t) if u < tV - 0.6 else (pose_for('recoil', u - tV, t) if u < tV + 1.4 else pose_for('look', u, t))
        x = lerp(70, 140, ease(cl(u / max(0.1, tV - 0.6))))
        inf, bb = put(img, astro_sem, pose, x); occ.append(bb)
        hx_, hy_ = J(inf, 'wrR')
        disc(img, hx_, hy_ + 6, 8, K['ink']); disc(img, hx_, hy_ + 6, 7, K['cream']); disc(img, hx_ + 2, hy_ + 6, 4, K['f1'])   # capacete na mão
        if u > tB:
            k = eout(cl((u - tB) / 0.3))
            ex, ey = 150, 160
            rect(img, ex - 1, ey - 1, 82 * k + 2, 50 * k + 2, K['ink']); rect(img, ex, ey, 82 * k, 50 * k, K['white'])
            if k > 0.9:
                line(img, ex, ey, ex + 41, ey + 24, K['st1'], 1); line(img, ex + 82, ey, ex + 41, ey + 24, K['st1'], 1)
                draw_text(img, '7 ANOS', ex + 41 - tw('7 ANOS', 2) // 2, ey + 30, K['f0'], 2)
            occ.append((ex - 2, ey - 2, int(ex + 84 * k), int(ey + 52 * k)))
        if u > tA:
            hh = max(0, 1 - (u - tA) / 1.5)
            occ.append(wristwatch(img, 34, 232, f'{hh:.1f} H'.replace('.', ','), acc))
        wmood = 'squint' if u > tV else 'ok'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    if zm and zm[2] > 1.001:
        img = zoom(img, *zm)
        occ = [(30, 150, 250, 262)]
    return N.finish(img, t, ch, ACCS, [o for o in occ if o], wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
