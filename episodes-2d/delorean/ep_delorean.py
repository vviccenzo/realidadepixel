"""O DeLorean na vida real — padrão v2. Carro igual ao do filme (pedido do usuário, exceção à regra de franquias);
sem nome do filme, personagens, música ou logo.
python3 ep_delorean.py --frames 1,9.5   |   python3 ep_delorean.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import carro as CR
E.COLS = list(E.COLS)
NOVAS = (('sky', '#2c3f78'), ('sky2', '#4a5f9e'), ('pr', '#8a78a4'), ('asf', '#3a3a44'), ('asf2', '#4c4c58'), ('wall', '#b8c4cc'), ('tile', '#d8e0e4'),
         ('esp', '#0c1024'), ('roxo', '#5a2f8a'), ('roxo2', '#c77dff'), ('mar', '#2f6fb0'), ('terra', '#3f9a5a'))
from novo import K
import novo as N
for nome, cor in NOVAS + tuple((n, v) for n, v in CR.C.items()):
    if cor not in E.COLS: E.COLS.append(cor)
    if nome not in K: K[nome] = hx(cor)
ep.BASE = E.COLS; ep.K.clear(); ep.K.update(K)
from novo import W, ST, AW, AH, GROUND, DURATION, put, yy, xx
from remo import remo
from kit import panel, icon_ok, icon_x, POINT

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; eout = ep.eout
RS = 0.7                                       # Remo na escala do carro (40 px por metro)
RX, CX = 34, 60                                # Remo e carro no 1º (e último) quadro
Y0, Y1 = 140, 346
S = ST; D = DURATION; LOOPEND = 1.0
def _w(c): return lambda p, k=0: W(p, c, k)
g, c_, e_, f_, b_, p_, l_ = [_w(k) for k in ('gancho', 'carro', 'energia', 'futuro', 'passado', 'placar', 'loop')]
WAVE = P(armL=(2.6, 0.5, 0.6), armR=(0.2, 0.3, 0.4)); WAVE2 = P(armL=(2.6, 0.9, 1.2), armR=(0.2, 0.3, 0.4))
POINTC = P(armL=(1.7, 0.1, 0.05), armR=(0.15, 0.25, 0.4), chest=(0.1, 0, 0))
HOLD = P(armL=(1.3, 0.15, 1.3), armR=(1.3, 0.15, 1.3), chest=(0.05, 0, 0), head=(0.3, 0, 0))

def putc(img, pose, x, ground=GROUND, scale=RS, yaw=None):
    yw = E.YAW if yaw is None else yaw
    _, bb = put(img, remo, pose, x, ground, scale=scale, yaw=yaw)
    im, info, bot = E.sprite(remo, pose, scale, yw); Hh, Wd = im.shape[:2]
    X = int(round(x - Wd / 2)); Y = int(round(ground - bot)); ox, oy = Wd // 2, 4
    return {k: (X + ox + (v[0] - ox) * scale, Y + Hh - oy - (Hh - oy - v[1]) * scale) for k, v in info.items()}, bb

ACCS = dict(hook='#58b8ff', ch1='#ffb040', ch2='#ffe28a', ch3='#58e070', ch4='#c77dff', score='#ffd34d', joke='#58b8ff')
CH = dict(gancho='hook', carro='ch1', energia='ch2', futuro='ch3', passado='ch4', placar='score', loop='joke')
SEALS = {S['carro']: '1 O CARRO', S['energia']: '2 ENERGIA', S['futuro']: '3 FUTURO', S['passado']: '4 PASSADO'}
SD = N.SEAL_DUR
tAc, tSum = g('Acelerar'), g('sumir'); tIno, tAbr, tCv, tEle, tVel, tPar = c_('inox'), c_('abrem'), c_('cento'), c_('Ele'), c_('O', 1), c_('parava')
tGw, tRe, tJu, tDz = e_('gigawatts'), e_('É'), e_('Pra'), e_('doze')
tQua, tCos, tVol, tPul = f_('Quanto'), f_('Um'), f_('voltou'), f_('Pra')
tMat, tMin, tSo, tPre, tNum, tHaw, tPro = b_('A'), b_('minhoca'), b_('Só'), b_('precisa'), b_('numa'), b_('E', 1), b_('proíbe')
tPt, tFu, tPa = p_('parte'), p_('futuro'), p_('passado')
tDi, tCh, tMu, tVc, tCom = l_('Dirigiu'), l_('chegou'), l_('Junto'), l_('E', 1), l_('Comenta')
LAB = [(0, tAc - .1, 'DELOREAN', 'VIAJA NO TEMPO?', 'white'), (tAc - .1, tSum, '142 KM/H', None, 'acc'), (tSum, g('O') - .1, 'SUMIU!', None, 'acc'),
       (g('O') - .1, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['carro'], 'MEDIDOR: WATT', None, 'acc'),
       (S['carro'] + SD, tCv - .1, 'ELE EXISTE', None, 'white'), (tCv - .1, tEle, '130 CAVALOS', None, 'acc'), (tEle, tVel, '142? CHEGA!', None, 'acc'),
       (tVel, S['energia'], 'PAINEL: SÓ 137', None, 'white'), (S['energia'] + SD, tRe, '1,21 GW', None, 'acc'), (tRe, tJu, '1 REATOR = 1 GW', None, 'white'),
       (tJu, S['futuro'], '12 MIL CARROS', None, 'acc'), (S['futuro'] + SD, tQua, 'JÁ EXISTE!', None, 'acc'), (tQua, tCos, 'RÁPIDO = LENTO', 'NO RELÓGIO', 'white'),
       (tCos, tVol, '879 DIAS', None, 'white'), (tVol, tPul, '+0,02 S', None, 'acc'), (tPul, S['passado'], '1 ANO = 30', None, 'acc'),
       (S['passado'] + SD, tMat, 'SEM RÉ', None, 'white'), (tMat, tSo, 'UM ATALHO', None, 'acc'), (tSo, tHaw, 'FALTA ENERGIA', None, 'white'),
       (tHaw, S['placar'], 'PROIBIDO?', None, 'acc'), (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], tCh, '1 HORA A 142', None, 'white'),
       (tCh, tMu, 'CHEGOU!', None, 'acc'), (tMu, tVc, 'MULTADO', None, 'white'), (tVc, D - LOOPEND, 'PRA ONDE?', None, 'acc'), (D - LOOPEND, D + 1, 'DELOREAN', 'VIAJA NO TEMPO?', 'white')]
needle = N.needle_from([(0, .5), (tAc, .9), (tSum, 1.), (g('dá'), .5), (tEle, .8), (tVel, .55), (tGw, 1.), (tDz, .1), (f_('Isso'), .8), (tVol, .6), (tPul, .3),
                        (tMat, .4), (tPre, .1), (tHaw, .03), (tPt, .5), (D - LOOPEND, .5)])
N.WATT_T0 = 0.
N.WATT_JUMPS = [tSum, g('Uót'), g('medidor') + .2, tAbr, tGw, tDz + .3, f_('já'), tVol, tMin, tPt, tMu, tCom]

# ---------------- cenários ----------------
def _new(top='#141a34'):
    im = np.zeros((AH, AW, 3), np.uint8); im[:] = hx(top); return im
def build_city():
    im = _new(); im[:140] = K['b1']; im[140:] = K['sky']; im[205:] = K['sky2']; r = np.random.default_rng(4)
    for _ in range(50): im[int(r.uniform(120, 200)), int(r.uniform(0, AW))] = K['white']
    x = 0
    while x < AW:                               # prédios ao fundo
        w = int(r.integers(20, 34)); w = min(w, AW - x); h = int(r.integers(90, 140)); rect(im, x, GROUND - h, w - 1, h, K['b1'])
        for wy in range(GROUND - h + 6, 262, 9):
            for wx in range(x + 4, x + w - 5, 7):
                if r.random() < .5: rect(im, wx, wy, 3, 4, K['am'])
        x += w
    rect(im, 0, 262, AW, 74, K['pr']); rect(im, 0, 260, AW, 3, K['haze'])       # lojas iluminadas (contraste com a roupa preta)
    for k in range(5):
        x = k * 54 + 4; rect(im, x, 274, 44, 58, K['purp']); rect(im, x + 2, 276, 40, 44, K['f2']); rect(im, x + 21, 276, 2, 44, K['purp'])
        for j in range(6): rect(im, x + j * 8 - 2, 266, 8, 8, K['f0'] if j % 2 else K['white'])
    im[334:GROUND] = K['asf2']; im[GROUND:] = K['asf']; im[GROUND:GROUND + 2] = K['st1']
    m = (yy > 392) & (yy < 398) & (xx % 54 < 30); im[m] = K['am2']
    return im
def scroll(im, d):
    o = im.copy(); o[205:334] = np.roll(im[205:334], -int(d * .5), 1); o[334:] = np.roll(im[334:], -int(d), 1); return o
def build_shop():
    im = _new(); im[:140] = K['b0']; im[140:] = K['tile']
    im[(yy > 140) & (yy < GROUND) & ((yy % 16 == 0) | ((xx + (yy // 16 % 2) * 12) % 24 == 0))] = K['wall']
    rect(im, 0, 262, AW, 6, K['f1']); rect(im, 0, 140, AW, 3, K['st0'])
    for x in (28, 118): rect(im, x, 143, 70, 5, K['white']); rect(im, x, 148, 70, 2, K['st1'])
    im[GROUND:] = K['purp']; im[(yy >= GROUND) & ((xx // 18 + yy // 18) % 2 == 0)] = K['deep']; return im
def build_dash():
    im = _new('#160c1c'); im[140:GROUND + 8] = K['pn']; im[(yy > 140) & (yy < GROUND + 8) & ((xx + yy) % 6 == 0)] = K['pn1']; im[GROUND + 6:] = K['ink']; return im
def build_plant():
    im = _new(); im[:140] = K['b2']; im[140:] = K['b3']; im[240:] = K['b4']; im[300:GROUND] = K['terra']; im[GROUND:] = K['ol'] if 'ol' in K else K['br1']
    return im
def build_grid():
    im = _new(); im[:140] = K['b0']; im[140:] = K['sky']; h = yy - 180
    im[180:] = K['asf2']; im[340:] = K['asf']; return im
def build_space(tint='esp'):
    im = _new('#0c1024'); r = np.random.default_rng(9)
    for _ in range(170): im[int(r.uniform(0, AH)), int(r.uniform(0, AW))] = K['white'] if r.random() < .5 else K['b3']
    return im
def build_orbit():
    im = build_space(); m = np.hypot(xx - 120, (yy - 600)) < 290; im[m] = K['mar']; r = np.random.default_rng(3)
    for _ in range(9):
        a, b, q = r.uniform(0, 270), r.uniform(330, 480), r.uniform(10, 26); im[m & (np.hypot((xx - a) / 1.7, yy - b) < q)] = K['terra']
    im[(np.hypot(xx - 120, yy - 600) >= 290) & (np.hypot(xx - 120, yy - 600) < 293)] = K['b4']; return im
def build_road():
    im = _new(); im[:140] = K['b0']; im[140:] = K['roxo']; im[230:] = K['pr']
    for k in range(6): m = (yy < GROUND) & (yy > GROUND - 60 - 12 * (k % 3) + np.abs(xx - k * 54) * 1.3); im[m] = K['purp']
    im[GROUND:] = K['asf']; im[GROUND:GROUND + 2] = K['st1']; m = (yy > 392) & (yy < 398) & (xx % 54 < 30); im[m] = K['am2']; return im
BG = dict(city=build_city(), shop=build_shop(), dash=build_dash(), plant=build_plant(), grid=build_grid(), space=build_space(), orbit=build_orbit(), road=build_road())

# ---------------- objetos ----------------
def clock(img, cx, cy, r, a, lbl, col):
    disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['white'])
    for k in range(12): b = k * math.pi / 6; rect(img, cx + math.cos(b) * (r - 3), cy + math.sin(b) * (r - 3), 2, 2, K['st0'])
    line(img, cx, cy, cx + math.sin(a) * (r - 6), cy - math.cos(a) * (r - 6), col, 2); line(img, cx, cy, cx + math.sin(a / 12) * (r - 12), cy - math.cos(a / 12) * (r - 12), K['ink'], 3)
    b = panel(img, lbl, int(cx - (tw(lbl, 2) + 10) / 2), int(cy + r + 5), K['white']); return (cx - r - 2, cy - r - 2, cx + r + 3, b[3])
def dial(img, cx, cy, r, v, t):
    disc(img, cx, cy, r + 5, K['st1']); disc(img, cx, cy, r + 2, K['ink'])
    ang = lambda x: math.pi * (1.2 - 1.4 * x / 137)
    for q in range(0, 138, 1):
        if q % 10 and q != 137: continue
        a = ang(q); big = q % 20 == 0 or q == 137
        line(img, cx + math.cos(a) * (r - 1), cy - math.sin(a) * (r - 1), cx + math.cos(a) * (r - (9 if big else 5)), cy - math.sin(a) * (r - (9 if big else 5)), K['vm2'] if q == 137 else K['white'], 2 if big else 1)
    for q in (20, 60, 100):
        a = ang(q); s = str(q); ep.text(img, s, int(cx + math.cos(a) * (r - 19) - tw(s, 1) / 2), int(cy - math.sin(a) * (r - 19) - 3), K['white'], 1, record=False)
    a = ang(min(v, 137) + (1.5 * math.sin(t * 40) if v >= 137 else 0)); line(img, cx, cy, cx + math.cos(a) * (r - 6), cy - math.sin(a) * (r - 6), K['vm2'], 3); disc(img, cx, cy, 6, K['st0'], K['ink'])
def tower(img, cx, h, w, t):
    for i in range(h):
        q = i / h; ww = int(w * (.62 + .55 * (q - .42) ** 2 * 3.0)); rect(img, cx - ww // 2 - 1, GROUND - 1 - (h - 1 - i), ww + 2, 1, K['ink']); rect(img, cx - ww // 2, GROUND - 1 - (h - 1 - i), ww, 1, K['tile']); rect(img, cx + ww // 4, GROUND - 1 - (h - 1 - i), ww // 4, 1, K['wall'])
    for k in range(7):
        q = (t * .22 + k / 7) % 1; disc(img, cx + 10 * math.sin(k * 2.1) + q * 14, GROUND - h - 2 - q * 48, 6 + q * 8, K['white'])
def mini(img, x, y, col):
    rect(img, x, y + 3, 15, 4, col); rect(img, x + 4, y, 6, 3, K['v0']); rect(img, x + 2, y + 6, 3, 3, K['ink']); rect(img, x + 10, y + 6, 3, 3, K['ink']); rect(img, x + 14, y + 4, 1, 1, K['am2'])
def station(img, cx, cy, t):
    for s in (-1, 1):
        for k in (0, 1):
            x = cx + s * (34 + k * 22) - 9; rect(img, x - 1, cy - 31, 20, 64, K['ink']); rect(img, x, cy - 30, 18, 62, K['az0']); 
            for j in range(0, 62, 8): rect(img, x, cy - 30 + j, 18, 1, K['b4'])
            rect(img, x + 8, cy - 30, 1, 62, K['b4'])
    rect(img, cx - 64, cy - 2, 128, 5, K['ink']); rect(img, cx - 63, cy - 1, 126, 3, K['st1'])
    rect(img, cx - 11, cy - 27, 22, 56, K['ink']); rect(img, cx - 10, cy - 26, 20, 54, K['a2']); rect(img, cx - 10, cy - 26, 5, 54, K['white']); rect(img, cx - 10, cy - 8, 20, 2, K['a0']); rect(img, cx - 10, cy + 10, 20, 2, K['a0'])
    disc(img, cx, cy - 16, 4, K['v2'], K['ink']); return (cx - 68, cy - 32, cx + 68, cy + 34)
def naut(img, x, y):
    x, y = int(x), int(y)
    for (a, b, w, h) in ((-5, 9, 10, 13), (-11, 9, 6, 4), (5, 6, 6, 4), (-5, 21, 4, 10), (2, 21, 4, 8)): rect(img, x + a - 1, y + b - 1, w + 2, h + 2, K['ink']); rect(img, x + a, y + b, w, h, K['white'])
    disc(img, x, y + 2, 8, K['ink']); disc(img, x, y + 2, 7, K['white']); rect(img, x - 4, y, 9, 6, K['v1']); rect(img, x - 3, y + 1, 3, 1, K['b4']); rect(img, x - 3, y + 12, 5, 3, K['vm']); return (x - 12, y - 7, x + 12, y + 32)
def hole(img, cx, cy, r, t, col='roxo2'):
    if r < 2: return None
    a = np.arctan2(yy - cy, xx - cx); q = np.hypot((xx - cx) * 1.35, yy - cy) / r
    s = (np.floor(q * 7 - a * 1.6 + t * 6).astype(int)) % 3
    for i, c in enumerate(('roxo', col, 'white')): img[(q < 1) & (s == i) & (q > .42)] = K[c]
    img[q <= .42] = K['ink']; img[(q >= 1) & (q < 1 + 2 / r)] = K[col]; return (int(cx - r / 1.35), int(cy - r), int(cx + r / 1.35), int(cy + r))
def noback(img, cx, cy):
    rect(img, cx - 2, cy, 4, GROUND - cy, K['st0']); disc(img, cx, cy, 21, K['ink']); disc(img, cx, cy, 20, K['vm']); disc(img, cx, cy, 15, K['white'])
    line(img, cx + 7, cy + 7, cx + 7, cy - 3, K['ink'], 3); line(img, cx + 7, cy - 3, cx - 5, cy - 3, K['ink'], 3); line(img, cx - 9, cy - 3, cx - 4, cy - 8, K['ink'], 3); line(img, cx - 9, cy - 3, cx - 4, cy + 2, K['ink'], 3)
    line(img, cx - 13, cy + 13, cx + 13, cy - 13, K['vm'], 4); return (cx - 22, cy - 22, cx + 22, GROUND)
def plate(img, cx, cy, k):
    w = int(56 * abs(k)); rect(img, cx - w / 2 - 1, cy - 1, w + 2, 13, K['ink']); rect(img, cx - w / 2, cy, w, 11, K['w'])
    if w > 50: ep.text(img, 'OUTATIME', int(cx - tw('OUTATIME', 1) / 2), cy + 2, K['vm'], 1, record=False)
def ticket(img, x, y):
    rect(img, x - 1, y - 1, 48, 44, K['ink']); rect(img, x, y, 46, 42, K['white']); rect(img, x, y, 46, 11, K['vm'])
    draw_text(img, 'MULTA', x + 8, y + 2, K['white'], 1); draw_text(img, '142', x + 6, y + 15, K['ink'], 2)
    for k in range(2): rect(img, x + 5, y + 33 + k * 4, 34 - k * 10, 1, K['st1'])
    return (x - 1, y - 1, x + 47, y + 43)
def big_ok(img, cx, cy): 
    for w, c in ((7, K['ink']), (4, K['vd'])): line(img, cx - 9, cy, cx - 2, cy + 7, c, w); line(img, cx - 2, cy + 7, cx + 11, cy - 9, c, w)
def big_x(img, cx, cy, r=9):
    for w, c in ((7, K['ink']), (4, K['vm'])): line(img, cx - r, cy - r, cx + r, cy + r, c, w); line(img, cx + r, cy - r, cx - r, cy + r, c, w)
def dist(t, t0): k = max(0, t - t0); return 60 * k * k + 40 * k                   # px rolados na arrancada
def sc_at(t):
    n = [k for k in N.ORDEM if ST[k] <= t][-1]; return n

def frame(t, check=None):
    ep.BOXES.clear(); cena = sc_at(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; occ = []; wmood = 'ok'; shake = 0; pun = None; flash = 0; look = lambda: pose_for('look', t, t)
    def inicio(tt):                                                              # 1º = último quadro
        occ.append(CR.lado(img, CX, GROUND, tt, 0, glow=.3, porta=1)); occ.append(putc(img, breathe(IDLE, tt), RX)[1])
    if cena == 'gancho':
        d = dist(t, tAc) if tAc <= t < tSum else 0; img = scroll(BG['city'], d)
        if t < 1.7: inicio(t)
        elif t < tAc:                                                            # entra no carro e fecha a porta
            k = cl((t - 1.7) / .7); porta = 1 - ease(cl((t - 2.45) / .4))
            occ.append(CR.lado(img, CX, GROUND, t, 0, glow=.3, porta=porta, piloto=t > 2.4))
            if t < 2.4: occ.append(putc(img, pose_for('walk', t, t), lerp(RX, 148, k))[1])
        elif t < tAc + .75:                                                      # corte: a traseira do filme arrancando
            img = BG['city'].copy(); k = cl((t - tAc) / .75); shake = 1; pun = (128, 292); wmood = 'wow'
            CR.tras(img, 128 + int(t * 12) % 2, GROUND, t, glow=1, fogo=1 if k > .3 else 0)
        elif t < tSum:
            v = int(142 * ease(cl((t - tAc) / (g('dois') - tAc)))); x = CX - 22 * ease(cl((t - tAc) / .8)) + 14 * cl((t - g('hora')) / .5)
            bob = int(t * 12) % 2 if v > 60 else 0
            for j in range(9): xx_ = (j * 67 - d * 2.2) % 330 - 30; rect(img, xx_, 176 + j * 17 % 150, 26, 1, K['b4'])
            occ.append(CR.lado(img, x, GROUND - bob, t, t * 14, glow=1. if v > 90 else .3, fogo=40 if v > 135 else 0, piloto=True))
            occ.append(panel(img, f'{v} KM/H', 84, 196, acc))
            if v > 90: wmood = 'wow'
            if v > 120: shake = 1
            if t > g('hora') - .1: pun = (165, 300); shake = 2
        else:
            k = t - tSum; wmood = 'wow' if k < 1.6 else 'ok'
            if k < .17: flash = 1; shake = 3; disc(img, 180, 300, 34, K['az2'])
            fire = cl((10.5 - t) / 2) if t > 8.5 else 1
            if fire > 0:
                T = CR._T(img, 0, GROUND + 1); CR._fogo(T, 0, 40 + 190 * fire, t); T.fim(); T = CR._T(img, 0, GROUND + 7); CR._fogo(T, 0, 30 + 170 * fire, t + 2); T.fim()
            hop = max(0, 40 * math.exp(-k * 1.3) * abs(math.sin(k * 4))) if k < 2.6 else 0
            plate(img, 176, int(GROUND - 15 - hop), math.cos(k * 11) if k < 2.6 else 1); occ.append((147, GROUND - 60, 206, GROUND))
            if t > g('O') - .7:
                k2 = cl((t - g('O') + .7) / .7); X = lerp(-20, 84, k2)
                pose = pose_for('walk', t, t) if k2 < 1 else breathe(WAVE if int(t * 4) % 2 else WAVE2, t) if t < g('testa') else E.keyp([(0, breathe(IDLE, t)), (.25, POINT), (9, POINT)], t - g('Uót') + .2)
                occ.append(putc(img, pose, X)[1])
                if t > g('Uót') - .1: wmood = 'wow'
    elif cena == 'carro' and t < tVel:
        img = BG['shop'].copy(); k = eout(cl((t - S['carro']) / .8)); x = lerp(-180, CX, k); dyno = tEle <= t
        porta = ease(cl((t - tAbr) / .35)) * (1 - ease(cl((t - tEle + .5) / .4)))
        occ.append(CR.lado(img, x, GROUND - (int(t * 12) % 2 if dyno else 0), t, t * (16 if dyno else 5 * (1 - k)), glow=.3, porta=porta))
        if tIno - .3 < t < tIno + .7:                                            # brilho passando no inox
            q = (t - tIno + .3); m = (np.abs(xx - (CX + q * 190) + (GROUND - yy) * .5) < 4) & np.isin(img, [hx(CR.C['a2']), hx(CR.C['a1']), hx(CR.C['a3'])]).all(-1); img[m] = K['white']
        if c_('o') - .1 <= t < tIno - .3:                                        # as peças do filme, com nome
            for s_, px, py, qx, qy in (('REATOR', 34, 206, 88, 288), ('BOBINAS', 128, 232, 140, 290)):
                if s_ == 'BOBINAS' and t < c_('O'): continue
                b = panel(img, s_, px, py, acc); occ.append(b); line(img, (b[0] + b[2]) // 2, b[3], qx, qy, K['ink'], 2)
        if tIno - .2 <= t < tAbr: occ.append(panel(img, 'AÇO INOX', 100, 228, K['white']))
        if tCv - .1 <= t < tEle: occ.append(panel(img, '130 CV', 34, 180, acc)); line(img, 74, 202, 80, 290, acc, 1); pun = (100, 285) if tCv <= t < tCv + .9 else None
        if dyno:
            for wx in (40, 136): disc(img, CX + wx - 9, GROUND + 4, 6, K['st1'], K['ink']); disc(img, CX + wx + 9, GROUND + 4, 6, K['st1'], K['ink'])
            v = int(142 * ease(cl((t - tEle) / 1.2))); occ.append(panel(img, f'{v} KM/H', 84, 190, acc))
            if t > c_('sim'): big_ok(img, 196, 202); occ.append((184, 190, 210, 214)); wmood = 'wow'
        if t > S['carro'] + .6: occ.append(putc(img, pose_for('lookup', t, t) if porta > .3 else (E.keyp([(0, look()), (.2, POINT), (9, POINT)], t - tEle) if dyno else look()), RX - 6)[1])
    elif cena == 'carro':
        img = BG['dash'].copy(); v = lerp(0, 137, ease(cl((t - tVel) / (tPar - tVel)))); dial(img, 126, 262, 76, v, t); occ.append((45, 181, 208, 340))
        occ.append(panel(img, 'KM/H', 104, 284, K['white']))
        if v >= 137:
            wmood = 'squint'; occ.append(panel(img, '137', 152, 206, K['vm2']))
            if t < tPar + .25: shake = 2
            if c_('cento', 2) <= t < c_('cento', 2) + 1.1: pun = (170, 250)
    elif cena == 'energia' and t < tRe:
        img = BG['dash'].copy(); on = t > e_('máquina'); k = ease(cl((t - S['energia']) / .5))
        occ.append(CR.fluxo(img, int(lerp(-70, 30, k)), 214, t, 1 if on else 0)); v = 1.21 * ease(cl((t - e_('um')) / (tGw - e_('um'))))
        
        if t >= e_('um') - .05: occ.append(CR.painel_tempo(img, 108, 226, [(f'{v:.2f} GW'.replace('.', ','), 'am', 'PEDIDO')]))
        if e_('máquina') <= t < e_('um') - .05: pun = (61, 251)
        if t > tGw: wmood = 'wow'; shake = 1 if t < tGw + .3 else 0
    elif cena == 'energia' and t < tJu:
        img = BG['plant'].copy(); tower(img, 60, 96, 60, t); tower(img, 128, 78, 48, t + 1); rect(img, 158, GROUND - 40, 42, 40, K['ink']); rect(img, 159, GROUND - 39, 40, 39, K['st1']); disc(img, 179, GROUND - 40, 14, K['st1'], K['ink']); rect(img, 159, GROUND - 38, 40, 36, K['st1'])
        occ.append((20, 170, 200, GROUND)); k = ease(cl((t - tRe - .5) / .5))
        for x, val, col, s in ((168, 1., 'white', '1 GW'), (0, 0, '', '')):
            if s: occ.append(panel(img, s, x, 262, K['white']))
        if t > e_('reator'): occ.append(panel(img, 'CARRO: 1,21 GW', 38, 196, acc))
        if t > e_('usina'): wmood = 'squint'
    elif cena == 'energia':
        img = BG['grid'].copy(); q = cl((t - tJu - .6) / (tDz + .5 - tJu)); n = int(110 * ease(q)); i = 0
        for r in range(10):
            for c in range(11):
                if i < n: mini(img, 24 + c * 19 + (r % 2) * 5 + (int(t * 12) + i) % 2 * (t > e_('acelerando')), 270 - r * 10, K['a2'] if (r + c) % 3 else K['a1'])
                i += 1
        rect(img, 0, 283, AW, 1, K['st1']); occ.append(CR.lado(img, 52, GROUND, t, t * 12 if t > e_('acelerando') else 0, glow=1 if t > tDz else .3, piloto=True)); occ.append((20, 176, 238, 282))
        val = int(12000 * ease(q) / 100) * 100; occ.append(panel(img, f'{val:,}'.replace(',', '.'), 100, 148, acc))
        if t > tDz: wmood = 'wow'; shake = 1 if t < tDz + .3 or t > e_('acelerando') and int(t * 6) % 3 == 0 else 0
    elif cena == 'futuro' and t < tCos:
        d = (t - S['futuro']) * 150; img = scroll(BG['city'], d); mov = t >= tQua
        for j in range(7): rect(img, (j * 77 - d * 2) % 330 - 30, 172 + j * 13, 26, 1, K['b4'])
        occ.append(CR.lado(img, 50, GROUND - int(t * 12) % 2, t, t * 14, glow=.3, piloto=True))
        if mov:
            occ.append(clock(img, 70, 198, 25, (t - tQua) * 5, 'PARADO', K['vm'])); occ.append(clock(img, 178, 198, 25, (t - tQua) * (5 if t < f_('devagar') - .3 else 1.6) if t < f_('devagar') - .3 else (f_('devagar') - .3 - tQua) * 5 + (t - f_('devagar') + .3) * 1.6, 'CARRO', K['vd']))
        elif t > f_('já'): big_ok(img, 134, 210); occ.append((120, 196, 150, 222)); wmood = 'wow'
    elif cena == 'futuro' and t < tPul:
        img = np.roll(BG['orbit'], 0, 1); img = img.copy(); occ.append(station(img, 104, 214 + int(2 * math.sin(t * 1.6)), t)); occ.append(naut(img, 196 + 3 * math.sin(t), 214 + 6 * math.sin(t * 1.3)))
        line(img, 184, 226, 116, 218, K['white'], 1)
        if t > f_('oitocentos') - .1: occ.append(panel(img, f"DIA {int(879 * ease(cl((t - f_('oitocentos')) / .9)))}", 34, 268, K['white']))
        if t > tVol: occ.append(panel(img, '+0,02 S', 132, 268, acc)); wmood = 'wow'
        if f_('dois') - .1 <= t < f_('dois') + .9: pun = (166, 262)
    elif cena == 'futuro':
        img = BG['space'].copy(); r = np.random.default_rng(5); sp = cl((t - tPul) / 1.2)
        for _ in range(46):
            y_, x_, v_ = r.uniform(140, 470), r.uniform(0, 330), r.uniform(300, 700); L = 4 + 46 * sp * v_ / 700; rect(img, (x_ - (t - tPul) * v_ * sp) % 360 - 60, y_, L, 1, K['b4'] if v_ > 500 else K['b3'])
        occ.append(CR.lado(img, 50, 318 + 3 * math.sin(t * 5), t, t * 16, glow=1, fogo=0, piloto=True))
        k = ease(cl((t - f_('rodar')) / (f_('luz') - f_('rodar'))))
        occ.append(panel(img, f'CARRO: {k:.1f} ANO'.replace('.', ',') if k < 1 else 'CARRO: 1 ANO', 40, 176, K['white'])); occ.append(panel(img, f'TERRA: {int(30 * k)} ANOS', 40, 208, acc))
        if t > f_('luz'): wmood = 'wow'; shake = 1 if t < f_('luz') + .3 else 0
    elif cena == 'passado':
        if t < tMat:
            d = (t - S['passado']) * -50 if t < b_('Aí') else (b_('Aí') - S['passado']) * -50; img = scroll(BG['road'], d)
            occ.append(CR.lado(img, 58, GROUND, t, -(t * 4) if t < b_('Aí') else 0, glow=.3, piloto=True))
            if t > b_('Aí'): occ.append(noback(img, 30, 270)); wmood = 'squint'; shake = 2 if t < b_('Aí') + .2 else 0
        elif t < tHaw:
            img = BG['space'].copy(); gx = xx[140:346] % 18 == 0; hy_ = yy[140:346] % 18 == 0; img[140:346][gx | hy_] = K['b1']
            k = ease(cl((t - b_('atalho')) / .6)); shut = ease(cl((t - tNum) / 1.6)); R = 54 * k * (1 - .82 * shut) + (2 * math.sin(t * 7) if k == 1 else 0)
            h1 = hole(img, 178, 226, R, t); 
            if h1: occ.append(h1)
            h2 = hole(img, 58, 204, R * .5, -t) if shut < .6 else None
            if h2: occ.append(h2)
            if t < b_('atalho'):                                                 # o caminho comprido
                q = cl((t - tMat) / 1.1)
                for j in range(int(26 * q)): a = j / 26 * math.pi; rect(img, 118 - 62 * math.cos(a), 250 - 60 * math.sin(a), 3, 3, K['white'])
            occ.append(CR.lado(img, 30 + 4 * math.sin(t * 2), 338, t, t * 3, glow=1 if t > tMin else .3, piloto=True))
            if t >= tPre: occ.append(panel(img, 'PEDE: NEGATIVA', 34, 148, acc)); wmood = 'squint'
            if t >= b_('ninguém'): occ.append(panel(img, 'TEMOS: 0', 34, 182, K['vm2'])); 
            if b_('minhoca') - .1 <= t < b_('minhoca') + .9: pun = (178, 226)
        else:
            img = BG['road'].copy(); occ.append(CR.lado(img, CX + 2, GROUND, t, 0, glow=.3)); R = 34 * (1 - ease(cl((t - tPro) / .5))); h = hole(img, 176, 226, R, t)
            if h: occ.append(h)
            if t > tPro + .3: big_x(img, 176, 226, 14); occ.append((156, 206, 198, 246)); wmood = 'squint'
            occ.append(panel(img, 'HAWKING, 1992', 34, 160, K['white'])); occ.append(putc(img, look() if t < tPro else pose_for('shrug', t - tPro, t), RX)[1]); shake = 2 if tPro + .3 <= t < tPro + .5 else 0
    elif cena == 'placar':
        img = BG['shop'].copy(); occ.append(putc(img, E.keyp([(0, look()), (.25, POINT), (9, POINT)], t - S['placar']) if t < tPa else pose_for('shrug', t - tPa, t), 40)[1])
        if t >= tPt:
            hot = t < tPt + .75; sc = 2 if hot else 3; cy = 236 if hot else lerp(236, 176, ease(cl((t - tPt - .75) / .3))); s = 'EM PARTE'; w = tw(s, sc) + 12; h = 7 * sc + 10; x0 = int((150 if hot else 128) - w / 2); y0 = int(cy - h / 2)
            rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['ink']); rect(img, x0, y0, w, h, K['vm']); rect(img, x0 + 2, y0 + 2, w - 4, h - 4, K['white']); draw_text(img, s, x0 + 6, y0 + 5, K['vm'], sc); occ.append((x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2)); wmood = 'wow'
            if hot: pun = (150, 236); shake = 3 if t < tPt + .2 else 0
        if t >= tFu - .1: occ.append(panel(img, 'FUTURO', 90, 222, K['vd'])); big_ok(img, 196, 232); occ.append((184, 220, 210, 246))
        if t >= tPa - .1: occ.append(panel(img, 'PASSADO', 90, 268, K['roxo2'])); ep.text(img, '?', 190, 268, K['roxo'], 3, record=False); occ.append((188, 266, 206, 292)); wmood = 'squint'
    else:
        d = (t - S['loop']) * 170 if t < tCh else 0; img = scroll(BG['city'], d)
        if t >= D - LOOPEND: inicio(ta)
        elif t < tCh:
            for j in range(9): rect(img, (j * 67 - d * 2.2) % 330 - 30, 176 + j * 17 % 80, 26, 1, K['b4'])
            occ.append(CR.lado(img, 50, GROUND - int(t * 12) % 2, t, t * 14, glow=1 if t > l_('dois') - .3 else .3, piloto=True))
            if t > tDi: k = cl((t - tDi) / (l_('dois') - tDi)); occ.append(clock(img, 126, 212, 26, k * 2 * math.pi, '142 KM/H', K['vm']))
        else:
            k = t - tCh; flash = 1 if k < .12 else 0; wmood = 'wow' if k < 1.5 or t > tCom else 'ok'; porta = ease(cl((k - .3) / .35))
            occ.append(CR.lado(img, CX, GROUND, t, 0, glow=.3, porta=porta, piloto=k < .7))
            if k >= .7:
                q = cl((k - .7) / .8); yaw = None
                if q < 1: pose = pose_for('walk', t, t)
                elif t < tMu: pose = pose_for('lookup', t, t)
                elif t < tVc: pose = E.keyp([(0, look()), (.3, HOLD), (9, HOLD)], t - tMu)
                elif t < tCom: pose = breathe(IDLE, t); yaw = 0.
                else: pose = E.keyp([(0, breathe(IDLE, t)), (.2, POINTC), (9, POINTC)], t - tCom); yaw = 0.
                occ.append(putc(img, pose, lerp(140, RX, q), yaw=yaw)[1])
            if tCh + .5 < t < tMu: occ.append(panel(img, '+0,00000000003 S', 32, 194, acc))
            if tMu <= t < tVc:
                q = ease(cl((t - tMu) / .7)); occ.append(ticket(img, int(lerp(186, 58, q)), int(lerp(168, 214, q)))); wmood = 'squint'
                if l_('multa') <= t < l_('multa') + .9: pun = (74, 250)
            if tVc <= t:
                if t > l_('passado') - .1: occ.append(panel(img, 'PASSADO?', 34, 176, K['roxo2']))
                if t > l_('futuro', 1) - .1: occ.append(panel(img, 'FUTURO?', 138, 200, K['vd']))
    if pun is not None: img = N.punch(img, pun[0], pun[1], 2, Y0, Y1); occ = []
    if shake: img = np.roll(img, int(shake * (1 if int(t * 12) % 2 else -1)), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check, tw_=ta)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
