"""O escolhido do deserto — motor 2D, narração edge-tts e legenda com efeito de leitura.
Nada da franquia: sem nomes, sem "especiaria", sem olhos azuis; verme e traje com design próprio.
python3 epE.py --frames 1,9.5   |   python3 epE.py A END tag"""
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
for nome, cor in (('dune', '#e8c27e'), ('dusk', '#3a1840')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
# visual da primeira versão (v4): traje justo cinza-arroxeado, capa longa roxo-escura ao vento,
# mochila com alças no peito e cinto com fivela dourada. Olhos normais (nada de olho azul).
aliens._m('traje', ['#2e1e36', '#4e3046', '#6e5a7e', '#8e98a8'])
aliens._m('traje2', ['#160c1c', '#2e1e36', '#4e3046', '#6e5a7e'])
aliens._m('capa', ['#160c1c', '#160c1c', '#2e1e36', '#4e3046'])
aliens._m('fivela', ['#6a4232', '#946244', '#e07a44', '#fbe2a0'])
import rig
from rig import V, sd_box
CAPA = [0.35]   # balanço da capa (o quadro atualiza com o vento)

def escolhido(P):
    """o Remo escolhido do deserto: traje, capa, mochila de peito e fivela"""
    P = dict(P); P['cape'] = CAPA[0]
    out, J_ = remo(P)
    L, _ = rig.parts(P)
    nsc = 0; base = []; prev = None; nsk = 0
    for m, f in L:   # mesma ordem do remo(), mas o antebraço (manga curta do Remo) vira manga do traje
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            base.append('traje'); continue
        if m in ('wool', 'inside', 'cape'): continue
        if m == 'skin':   # cada braço: antebraço (2 peças) e mão (1): só a mão fica de pele
            nsk = nsk + 1 if prev == 'skin' else 1
            base.append('traje' if nsk <= 2 else None); prev = m; continue
        prev = m
        base.append(None)
    out = [((base[i] or m) if i < len(base) else m, f) for i, (m, f) in enumerate(out)]
    out = [({'preto2': 'traje', 'preto': 'traje2'}.get(m, m), f) for m, f in out]
    capa = [('capa', f) for m, f in L if m == 'cape']
    Rch, ch = J_['Rch'], J_['chest']
    extra = [('traje2', lambda p, c=ch + Rch @ V(0, 1.0, 5.6): sd_box(p, c, (5.2, 6.0, 1.6), 1.0, Rch)),          # mochila de peito
             ('traje', lambda p, c=ch + Rch @ V(0, 1.6, 7.0): sd_box(p, c, (3.6, 3.6, 0.6), 0.6, Rch)),            # bolso
             ('traje2', lambda p, c=ch + Rch @ V(-4.6, 6.5, 4.6): sd_box(p, c, (1.0, 3.5, 1.0), 0.4, Rch)),        # alças
             ('traje2', lambda p, c=ch + Rch @ V(4.6, 6.5, 4.6): sd_box(p, c, (1.0, 3.5, 1.0), 0.4, Rch)),
             ('fivela', lambda p, c=ch + Rch @ V(0, -10.5, 5.4): sd_box(p, c, (1.8, 1.4, 0.8), 0.3, Rch))]         # fivela
    return capa + out + extra, J_

ACCS = dict(hook='#e8c27e', ch1='#5ad0ff', ch2='#ffd24a', ch3='#ff6a9a', ch4='#ff8a3a', score='#ffd24a', joke='#ff6a4a')
CH = dict(gancho='hook', agua='ch1', futuro='ch2', voz='ch3', verme='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['agua']: '1 ÁGUA', S['futuro']: '2 FUTURO', S['voz']: '3 A VOZ', S['verme']: '4 O VERME'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'O ESCOLHIDO', 'DO DESERTO?', 'white'),
       (W('O', 'gancho') - 0.1, S['agua'], 'COBAIA: REMO', None, 'acc'),
       (S['agua'] + 1.2, W('Na', 'agua'), '+1 LITRO DE SUOR', 'POR HORA', 'acc'),
       (W('Na', 'agua'), W('E', 'agua'), 'NA FICÇÃO:', 'TRAJE QUE RECICLA', 'white'),
       (W('E', 'agua'), W('Só', 'agua'), 'ESTAÇÃO ESPACIAL', 'RECUPERA 98%', 'acc'),
       (W('Só', 'agua'), S['futuro'], 'É UMA MÁQUINA', 'NÃO UMA ROUPA', 'white'),
       (S['futuro'] + 1.2, W('A', 'futuro', 1), 'PREVISÃO 7 DIAS', 'ACERTA ~80%', 'acc'),
       (W('A', 'futuro', 1), W('E', 'futuro'), '10 DIAS:', 'SÓ METADE', 'acc'),
       (W('E', 'futuro'), S['voz'], 'O CÉREBRO PREVÊ', 'MENOS DE 0,1 S', 'white'),
       (S['voz'] + 1.2, W('Sessenta', 'voz'), '1963: SÓ ORDENS', None, 'acc'),
       (W('Sessenta', 'voz'), W('Os', 'voz'), '65% FORAM', 'ATÉ O FIM', 'acc'),
       (W('Os', 'voz'), W('Ou', 'voz'), 'CHOQUE FALSO', 'OBEDIÊNCIA REAL', 'white'),
       (W('Ou', 'voz'), S['verme'], 'AUTORIDADE', 'NÃO MÁGICA', 'white'),
       (S['verme'] + 1.2, W('Pra', 'verme'), 'MINHOCA RECORDE', '6,7 M', 'acc'),
       (W('Pra', 'verme'), W('Só', 'verme'), 'PRA LEVAR GENTE', 'CENTENAS DE M', 'white'),
       (W('Só', 'verme'), S['placar'], '100X O TAMANHO', '1.000.000X O PESO', 'acc'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'IMPOSSÍVEL', 'MAS TEM PRIMOS', 'acc'),
       (S['loop'], W('A', 'loop'), 'MINHOCA NÃO OUVE', 'SENTE O CHÃO', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('E', 'agua'), 0.45), (W('Só', 'agua'), 0.25), (W('A', 'futuro', 1), 0.3), (W('E', 'futuro'), 0.15),
                        (W('Sessenta', 'voz'), 0.55), (W('Ou', 'voz'), 0.35), (W('Pra', 'verme'), 0.1), (W('Só', 'verme'), 0.02),
                        (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
SHOUT = P(armL=(1.7, 0.1, 0.1), armR=(0.6, 0.5, 0.9), chest=(-0.12, 0.1, 0), head=(-0.2, 0.1, 0), legL=(0.3, 0.1, 0.2), legR=(-0.25, 0.1, 0.3))

# ---------------- cenários ----------------
floor = E.floor; bands = E.bands
def dune_line(x, base, a, f, ph): return base + a * np.sin(x * f + ph)
def build_desert(night=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    if night: bands(img, [(0, 'ink'), (120, 'dusk'), (200, 'deep')])
    else: bands(img, [(0, 'dusk'), (90, 'purp'), (150, 'f0'), (195, 'f1')])
    if not night:   # sol baixo
        d = np.hypot(xx - 196, yy - 200); img[d < 18] = K['f2']; img[(d >= 18) & (d < 21) & ((xx + yy) % 2 == 0)] = K['f1']
    rng = np.random.default_rng(4)
    for k in range(40 if night else 15): img[int(rng.uniform(0, 110)), int(rng.uniform(0, AW))] = K['white'] if night else K['f2']
    far = yy >= dune_line(xx, 214, 8, 0.03, 1); img[far] = K['purp'] if night else K['br1']
    mid = yy >= dune_line(xx, 236, 10, 0.022, 3); img[mid] = K['deep'] if night else K['br2']
    near = yy >= dune_line(xx, GROUND - 4, 3, 0.05, 0); img[near] = K['br1'] if night else K['sk1']
    img[(yy > GROUND + 16)] = K['br0'] if night else K['br2']
    rip = (np.sin(xx * 0.14 + np.sin(yy * 0.2) * 3) > 0.97) & (yy > GROUND + 2) & (yy % 5 == 0)
    img[rip] = K['br2'] if night else K['dune']
    img[np.abs(yy - dune_line(xx, GROUND - 4, 3, 0.05, 0)) < 1] = K['br2'] if night else K['dune']
    return img
def build_space():
    img = np.zeros((AH, AW, 3), np.uint8); img[:] = K['ink']
    rng = np.random.default_rng(9)
    for k in range(80): img[int(rng.uniform(0, AH)), int(rng.uniform(0, AW))] = K['white'] if k % 4 else K['b3']
    d = np.hypot(xx - 135, yy - 760); img[d < 470] = K['b1']; img[(d < 470) & (d > 462)] = K['b3']
    return img
BG = dict(desert=build_desert(), night=build_desert(True), space=build_space())
LUGAR = dict(gancho='desert', agua='desert', futuro='desert', voz='night', verme='desert', placar='night', loop='night')

def ambient(img, place, t):
    rng = np.random.default_rng(1)
    if place in ('desert', 'night'):
        for k in range(30):   # areia ao vento
            x = (rng.uniform(0, AW) + t * rng.uniform(40, 90)) % AW; y = rng.uniform(200, GROUND + 8) + 3 * math.sin(t * 2 + k)
            rect(img, x, y, 2, 1, K['dune'] if place == 'desert' else K['br2'])
        if place == 'desert':
            for k in range(3):   # ar tremendo de calor
                y = 248 + k * 5
                for x in range(0, AW, 6): rect(img, x + 2 * math.sin(t * 6 + x * 0.3 + k), y, 3, 1, K['f2'] if (x // 6 + k) % 3 == 0 else K['sk2'])

# ---------------- objetos ----------------
def worm(img, x, t, rise=1.0, mouth=1.0, scale=1.0, sq=1.0, lit=True):
    """verme gigante original: sai da areia num arco, anéis de couro, boca redonda com dentes por dentro"""
    if rise <= 0.02: return None
    gy = GROUND - 2; R = 26 * scale
    H = 150 * rise * scale * sq
    H = min(H, (GROUND - 2) - 158 - R * 1.3 * rise)   # a cabeça nunca sobe atrás do título
    bend = 30 * scale * math.sin(t * 0.8) * 0.4
    n = 26; pts = []
    for i in range(n + 1):
        k = i / n
        px_ = x + bend * k * k + 12 * scale * math.sin(t * 1.3 + k * 3) * k
        py = gy - H * k
        pts.append((px_, py, R * (1.0 - 0.15 * k) * (1 + (1 - sq) * 0.6)))
    c0, c1, c2 = (K['br0'], K['br1'], K['br2']) if lit else (K['deep'], K['purp'], K['haze'])
    for i, (px_, py, r) in enumerate(pts):
        if py < -40: continue
        disc(img, px_, py, r + 1, K['ink'])
    for i, (px_, py, r) in enumerate(pts):
        if py < -40: continue
        disc(img, px_, py, r, c1 if i % 3 else c0)
        disc(img, px_ - r * 0.35, py, r * 0.45, c2 if i % 3 else c1)
        if i % 3 == 0: rect(img, px_ - r, py, 2 * r, 1, K['ink'])   # anel
    hx_, hy_, hr = pts[-1]
    mo = hr * (0.35 + 0.55 * mouth)
    disc(img, hx_, hy_ - hr * 0.2, hr * 1.05, K['ink']); disc(img, hx_, hy_ - hr * 0.2, hr, c0)
    disc(img, hx_, hy_ - hr * 0.3, mo, K['ink'])
    for k in range(14):   # dentes em anel
        a = k * math.tau / 14 + t * 0.4
        ax, ay = hx_ + math.cos(a) * mo, hy_ - hr * 0.3 + math.sin(a) * mo * 0.6
        line(img, ax, ay, lerp(ax, hx_, 0.3), lerp(ay, hy_ - hr * 0.3, 0.3), K['white'] if lit else K['haze'], 2)
    return (int(x - R - 6), int(max(0, hy_ - hr - 6)), int(x + R + bend + 20), gy + 2)

def sand_spray(img, x, t, k):
    """jato de areia quando o verme rompe o chão"""
    if k <= 0 or k > 1.6: return
    rng = np.random.default_rng(7)
    for i in range(50):
        a = rng.uniform(math.pi * 1.05, math.pi * 1.95); v = rng.uniform(40, 140)
        px_ = x + math.cos(a) * v * k; py = GROUND - 2 + math.sin(a) * v * k + 90 * k * k
        if py < GROUND: rect(img, px_, py, 2, 2, K['dune'] if i % 2 else K['sk1'])

def sweat(img, inf, t, n=4):
    hx_, hy_ = J(inf, 'head')
    for k in range(n):
        a = (t * 1.3 + k * 0.27) % 1.0
        rect(img, hx_ - 6 + k * 4, hy_ - 2 + a * 22, 1, 2, K['b4'])

def cup(img, x, y, fill, acc):
    rect(img, x - 1, y - 1, 26, 34, K['ink']); rect(img, x, y, 24, 32, K['st1'])
    h = int(30 * cl(fill)); rect(img, x + 2, y + 31 - h, 20, h, acc)
    for k in range(4): rect(img, x + 18, y + 4 + k * 7, 5, 1, K['ink'])
    draw_text(img, '1 L', x + 12 - tw('1 L', 2) // 2, y + 36, K['white'], 2)
    return (x - 2, y - 2, x + 26, y + 52)

def station(img, cx, cy, t):
    """estação espacial genérica: treliça, painéis solares e módulos"""
    rect(img, cx - 60, cy - 1, 120, 3, K['st1'])
    for sx in (-56, -36, 24, 44):
        rect(img, cx + sx - 1, cy - 19, 14, 40, K['ink']); rect(img, cx + sx, cy - 18, 12, 38, K['b2'])
        for k in range(4): rect(img, cx + sx, cy - 18 + k * 10, 12, 1, K['b1'])
    rect(img, cx - 14, cy - 6, 28, 13, K['ink']); rect(img, cx - 13, cy - 5, 26, 11, K['st2'])
    rect(img, cx - 5, cy - 16, 10, 32, K['ink']); rect(img, cx - 4, cy - 15, 8, 30, K['st1'])
    if int(t * 2) % 2: rect(img, cx + 13, cy - 1, 2, 2, K['f0'])
    return (cx - 62, cy - 22, cx + 62, cy + 24)

def recycle(img, cx, cy, t, acc):
    for k in range(18):
        a = k * math.tau / 18 - t * 2
        if k % 6 < 5: rect(img, cx + math.cos(a) * 16, cy + math.sin(a) * 16, 2, 2, acc)
    disc(img, cx, cy + 2, 5, K['b3'], K['ink']); rect(img, cx - 1, cy - 6, 2, 4, K['b3'])

def cabinet(img, x, t):
    """a máquina de reciclar água, do tamanho de um armário"""
    rect(img, x - 1, GROUND - 91, 46, 91, K['ink']); rect(img, x, GROUND - 90, 44, 90, K['st1'])
    rect(img, x + 4, GROUND - 84, 36, 22, K['st0']); rect(img, x + 4, GROUND - 56, 36, 50, K['st0'])
    for k in range(3): rect(img, x + 8 + k * 10, GROUND - 80, 6, 14, K['b2'])
    if int(t * 3) % 2: rect(img, x + 36, GROUND - 88, 3, 3, K['f2'])
    line(img, x + 44, GROUND - 40, x + 58, GROUND - 40, K['st2'], 2); disc(img, x + 60, GROUND - 40, 3, K['b3'])
    return (x - 2, GROUND - 92, x + 64, GROUND)

def calendar(img, t, u, acc, ten):
    """dias 1 a 10, cada um com a chance de acertar"""
    vals = [98, 96, 94, 92, 90, 85, 80, 70, 60, 50]
    x0, y0 = 66, 160
    for i, v in enumerate(vals):
        ta = 0.25 + i * 0.18
        if u < ta: continue
        x = x0 + i * 16; h = int(64 * v / 100 * ease(cl((u - ta) / 0.4)))
        on = (i == 6) if not ten else (i == 9)
        rect(img, x - 1, y0 + 64 - h - 1, 13, h + 1, K['ink']); rect(img, x, y0 + 64 - h, 11, h, acc if on else K['st1'])
        s = str(i + 1); draw_text(img, s, x + 6 - tw(s, 1) // 2, y0 + 68, K['white'], 1)
    s = '80%' if not ten else '50%'
    i = 6 if not ten else 9
    if u > 0.25 + i * 0.18 + 0.4: occ_ = panel(img, s, x0 + i * 16 - 10, y0 - 24 + (14 if ten else 0), acc)
    return (x0 - 2, y0 - 26, x0 + 10 * 16 + 4, y0 + 76)

def ball(img, x, y, r=6, col=None):
    disc(img, x, y, r, col if col is not None else K['f1'], K['ink'])

def dial(img, cx, cy, v, acc):
    """mostrador de 15 a 450 volts"""
    disc(img, cx, cy, 30, K['ink']); disc(img, cx, cy, 28, K['st0'])
    for k in range(11):
        a = math.pi + k * math.pi / 10
        line(img, cx + math.cos(a) * 22, cy + math.sin(a) * 22, cx + math.cos(a) * 27, cy + math.sin(a) * 27, K['st2'] if k < 8 else K['f0'], 1)
    a = math.pi + math.pi * cl((v - 15) / 435)
    line(img, cx, cy, cx + math.cos(a) * 24, cy + math.sin(a) * 24, acc, 2); disc(img, cx, cy, 3, K['st2'])
    rect(img, cx - 30, cy, 60, 30, K['ink'])
    s = f'{int(v)} V'; draw_text(img, s, cx - tw(s, 2) // 2, cy + 6, acc, 2)
    return (cx - 31, cy - 31, cx + 31, cy + 30)

def people(img, x0, y0, lit, acc):
    """40 voluntários; os que foram até o fim acendem"""
    for i in range(40):
        x = x0 + (i % 10) * 15; y = y0 + (i // 10) * 15
        col = acc if i < lit else K['st0']
        disc(img, x + 4, y + 2, 2.5, col); rect(img, x + 1, y + 5, 7, 6, col)
    return (x0 - 2, y0 - 2, x0 + 152, y0 + 62)

def pink_worm(img, x0, x1, y, t, th=4):
    """a minhoca de verdade, deitada e se mexendo"""
    n = int((x1 - x0) / 2)
    for i in range(n):
        x = x0 + i * 2; yy_ = y + 2 * math.sin(i * 0.25 - t * 5)
        rect(img, x, yy_ - th // 2 - 1, 3, th + 2, K['ink'])
    for i in range(n):
        x = x0 + i * 2; yy_ = y + 2 * math.sin(i * 0.25 - t * 5)
        rect(img, x, yy_ - th // 2, 3, th, K['sk2'] if (i // 4) % 2 else K['sk1'])
    return (x0 - 2, y - 8, x1 + 2, y + 8)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    CAPA[0] = 0.35 + 0.18 * math.sin(t * 2.6) + 0.06 * math.sin(t * 7.1)   # capa ao vento
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    if cena == 'gancho':
        tO = W('O', 'gancho') - t0
        if u < tO:   # o escolhido no alto da duna; o verme rompe a areia; ele ergue a mão e manda parar
            rise = ease(cl((u - 1.4) / 0.9)); mouth = seg(u, [(0, 0), (2.3, 0.2), (2.8, 1), (3.6, 1), (4.4, 0.3), (tO, 0.4)])
            sand_spray(img, 196, t, u - 1.4)
            if 1.3 < u < 2.6: shake = 2
            occ.append(worm(img, 196, t, rise, mouth))
            pose = E.keyp([(0, breathe(IDLE, t)), (1.6, breathe(IDLE, t)), (1.9, pose_for('recoil', 0.15, t)), (2.6, pose_for('recoil', 0.4, t)),
                           (3.0, mixp(SHOUT, IDLE, 0.4)), (3.25, SHOUT), (99, SHOUT)], u)
            if u > 3.3: pose = dict(pose, chest=(pose['chest'][0] - 0.03 * math.sin(t * 5), pose['chest'][1], pose['chest'][2]))
            inf, bb = put(img, escolhido, pose, 70); occ.append(bb)
            if u > 3.25:   # ondas da voz
                hx_, hy_ = J(inf, 'head')
                for k in range(3):
                    a = ((u - 3.25) * 1.5 + k / 3) % 1.0; r = 8 + a * 40
                    for j in range(-4, 5):
                        ang = j * 0.12; rect(img, hx_ + 6 + math.cos(ang) * r, hy_ + 2 + math.sin(ang) * r, 1, 1, K['f2'] if a < 0.6 else K['f1'])
            wmood = 'wow'
        else:   # rebobina: o Remo normal, sem manto, derretendo no sol
            k = u - tO
            if k < 0.07: flash = 1
            inf, bb = put(img, remo, pose_for('strain', u, t) if k < 2.2 else pose_for('look', u, t), 90); occ.append(bb)
            sweat(img, inf, t, 5)
            if u > W('testar', 'gancho') - t0: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'agua':
        tN = W('Na', 'agua') - t0; tE = W('E', 'agua') - t0; tS = W('Só', 'agua') - t0
        if u < tN:   # suor enche um copo de 1 litro
            inf, bb = put(img, remo, pose_for('strain', u, t) if u > 1.0 else pose_for('look', u, t), 60); occ.append(bb)
            sweat(img, inf, t, 6)
            occ.append(cup(img, 170, 186, ease(cl((u - 1.2) / (tN - 1.4))), acc))
        elif u < tE:   # na ficção: um traje recicla tudo
            inf, bb = put(img, escolhido, breathe(IDLE, t), 90); occ.append(bb)
            cx, cy = J(inf, 'chest')
            for k in range(10):   # gota que circula pelo traje
                a = (t * 1.6 + k * 0.1) % 1.0; ang = a * math.tau
                rect(img, cx + math.cos(ang) * 14, cy + 10 + math.sin(ang) * 26, 2, 2, acc)
            recycle(img, 190, 200, t, acc); occ.append((170, 180, 210, 222))
        elif u < tS:   # a estação espacial recupera 98%
            img[:] = BG['space']
            occ.append(station(img, 135, 196, t))
            n = int(98 * ease(cl((u - tE - 0.8) / 1.2)))
            occ.append(panel(img, f'{n}%', 112, 228, acc))
            recycle(img, 190, 238, t, acc)
        else:   # mas é um armário, não uma roupa
            occ.append(cabinet(img, 150, t))
            inf, bb = put(img, remo, react(u, t, [tS + 0.4]), 70); occ.append(bb)
            sweat(img, inf, t, 3)
            wmood = 'squint'
    elif cena == 'futuro':
        tA = W('A', 'futuro', 1) - t0; tE = W('E', 'futuro') - t0
        if u < tE:
            occ.append(calendar(img, t, u - 1.0 if u < tA else 99, acc, u >= tA))
            inf, bb = put(img, remo, react(u, t, [2.4, tA + 0.2]), 40); occ.append(bb)
        else:   # o cérebro adianta a bola que vem
            k = u - tE; cyc = (k % 2.2) / 2.2
            bx = lerp(250, 80, cyc); by = 200 - 30 * math.sin(math.pi * cyc)
            gx = lerp(250, 80, cl(cyc + 0.08)); gy_ = 200 - 30 * math.sin(math.pi * cl(cyc + 0.08))
            disc(img, gx, gy_, 7, K['st0']); disc(img, gx, gy_, 6, K['ink'])   # onde o cérebro "vê"
            rect(img, gx - 2, gy_ - 1, 4, 2, acc)
            ball(img, bx, by)
            occ.append((70, 160, 256, 212))
            pose = pose_for('look', u, t)
            if cyc > 0.85: pose = POINT
            inf, bb = put(img, remo, pose, 58); occ.append(bb)
            occ.append(panel(img, '0,08 S', 150, 226, acc))
    elif cena == 'voz':
        tS = W('Sessenta', 'voz') - t0; tE = W('Ou', 'voz') - t0
        if u < tS:   # o mostrador sobe até 450 V
            v = 15 + 435 * ease(cl((u - 1.6) / 4.0))
            occ.append(dial(img, 176, 196, v, acc))
            inf, bb = put(img, remo, react(u, t, [1.8]), 60); occ.append(bb)
        elif u < tE:   # 26 de 40 acendem
            lit = int(26 * ease(cl((u - tS) / 2.0)))
            occ.append(people(img, 80, 164, lit, acc))
            n = int(65 * lit / 26); occ.append(panel(img, f'{n}%', 132, 232, acc))
            inf, bb = put(img, remo, pose_for('look', u, t), 46); occ.append(bb)
        else:   # o Remo tenta mandar: ninguém obedece
            k = u - tE
            pose = E.keyp([(0, breathe(IDLE, t)), (0.4, SHOUT), (1.6, SHOUT), (2.0, pose_for('shrug', k, t)), (9, pose_for('shrug', k, t))], k)
            inf, bb = put(img, remo, pose, 70); occ.append(bb)
            if 0.4 < k < 1.8:
                hx_, hy_ = J(inf, 'head'); s = 'SENTA!'
                rect(img, hx_ + 12, hy_ - 26, tw(s, 2) + 8, 18, K['white']); draw_text(img, s, hx_ + 16, hy_ - 23, K['ink'], 2)
                occ.append((hx_ + 11, hy_ - 27, hx_ + 20 + tw(s, 2), hy_ - 7))
            for j, cx_ in enumerate((180, 210)):   # dois voluntários que nem ligam
                disc(img, cx_, GROUND - 30, 5, K['st0']); rect(img, cx_ - 5, GROUND - 25, 10, 25, K['st0'])
                if int(t * 1.2 + j) % 3 == 0: rect(img, cx_ - 2, GROUND - 31, 4, 1, K['ink'])
            occ.append((174, GROUND - 36, 216, GROUND))
            wmood = 'squint'
    elif cena == 'verme':
        tP = W('Pra', 'verme') - t0; tS = W('Só', 'verme') - t0
        if u < tP:   # a minhoca recorde ao lado do Remo (escala: Remo 1,75 m)
            inf, bb = put(img, remo, react(u, t, [1.6]), 44, scale=0.45); occ.append(bb)
            L = 176 * ease(cl((u - 1.2) / 1.2))
            if L > 4: occ.append(pink_worm(img, 64, 64 + L, GROUND - 4, t))
            rect(img, 64, GROUND + 6, 176, 1, K['white']); rect(img, 64, GROUND + 3, 1, 7, K['white']); rect(img, 240, GROUND + 3, 1, 7, K['white'])
            draw_text(img, '6,7 M', 152 - tw('6,7 M', 2) // 2, 224, acc, 2); occ.append((120, 222, 184, 238))
        elif u < tS:   # pra carregar gente: centenas de metros (sai da tela)
            inf, bb = put(img, remo, pose_for('lookup', u, t), 44, scale=0.45); occ.append(bb)
            rise = ease(cl((u - tP) / 1.2))
            occ.append(worm(img, 186, t, rise * 1.6, 0.3, scale=1.5))
            shake = 1 if u - tP < 1.2 else 0
        else:   # o próprio peso esmaga o corpo mole
            k = u - tS; sq = 1.0 - 0.6 * ease(cl((k - 1.0) / 2.0))
            inf, bb = put(img, remo, pose_for('look', u, t), 44, scale=0.45); occ.append(bb)
            occ.append(worm(img, 186, t, 1.0, 0.2, scale=1.2, sq=sq))
            if k > 1.0: occ.append(panel(img, 'PLOFT', 160, 168, acc))
            wmood = 'squint'
    elif cena == 'placar':
        ts = [W('traje', 'placar'), W('Ver', 'placar'), W('Voz', 'placar'), W('Verme', 'placar')]
        inf, bb = put(img, remo, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('ÁGUA', 'meio'), ('FUTURO', 'meio'), ('VOZ', 'meio'), ('VERME', 'x')]
        rect(img, 70, 156, 162, 84, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 162 + i * 19; ep.text(img, nm, 80, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'meio': icon_meio(img, 214, y + 7, K['f2'])
                    else: icon_x(img, 214, y + 7, K['f0'])
        occ.append((68, 154, 234, 242))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tG = W('Gritou', 'loop') - t0; tSe = W('sente', 'loop') - t0; tC = W('chamou', 'loop') - t0
        pose = E.keyp([(0, breathe(IDLE, t)), (tG, breathe(IDLE, t)), (tG + 0.3, SHOUT), (tSe, SHOUT), (tSe + 0.4, pose_for('look', u, t))], u)
        if u > tC: pose = pose_for('recoil', u - tC, t)
        inf, bb = put(img, remo, pose, 60); occ.append(bb)
        if tG + 0.3 < u < tSe:   # o grito
            hx_, hy_ = J(inf, 'head')
            for k in range(3):
                a = ((u - tG) * 1.5 + k / 3) % 1.0; r = 8 + a * 50
                for j in range(-4, 5):
                    ang = j * 0.12; rect(img, hx_ + 6 + math.cos(ang) * r, hy_ + 2 + math.sin(ang) * r, 1, 1, K['f2'])
        if tSe < u < tC + 0.6: shake = 1 + int(2 * cl((u - tSe) / 2.0))   # o chão treme
        if u > tSe:   # rachaduras e ondas na areia vindo
            k = cl((u - tSe) / 2.5); wx = lerp(260, 150, k)
            for j in range(4): rect(img, wx + j * 10, GROUND + 2 + (j % 2), 6, 1, K['haze'])
        if u > tC:
            rise = ease(cl((u - tC) / 0.6)); sand_spray(img, 170, t, u - tC)
            occ.append(worm(img, 170, t, rise, seg(u, [(tC, 0.2), (tC + 0.6, 1.0)]), lit=False))
            wmood = 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
