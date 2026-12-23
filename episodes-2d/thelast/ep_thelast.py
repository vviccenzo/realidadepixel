"""The Last of Us: o fungo zumbi existe? Obra citada no nome; infectados em silhueta com cogumelos, desenho nosso."""
from arte_fungo import *
C.cores(dict(ceu='#c8a878', ceu2='#e4cc98', ceu3='#a08468', ru='#6c6a5c', ru2='#8c8874', hera='#4c8a48', asf2='#5c5a54', asf3='#7a766a', mata='#a8d8a0', mata2='#7cc080', mata3='#58a468', terra='#7a5436', terra2='#9c7048', folha='#3f9a4c', folha2='#66c266', lab='#cfe0dc', lab2='#b0c8c4', sala='#d8c0a0', sala2='#c0a484', capv='#e06a3a', capv2='#ff9a5a', vermq='#ff6a4a', gota='#4aa8e0', sol='#ffd84a', mar_='#3f8ac8', quente='#f07a4a'))
C.material('zumbi', ['#241c2c', '#3a3044', '#544a60', '#6e6480']); ZUMBI = C.variante('zumbi', {'*': 'zumbi'}); C.material('pijama', ['#3a5a8a', '#5a86c0', '#8cb4e4', '#c8e0f8']); PIJ = C.variante('pijama', {'preto2': 'pijama', 'preto': 'pijama'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, r_, c_, f_, n_, l_ = [_w(k) for k in ('gancho', 'formiga', 'precisao', 'calor', 'febre', 'placar', 'loop')]
ACCS = dict(hook='#ffb04a', ch1='#7ee06a', ch2='#ff8ac0', ch3='#ff7a4a', ch4='#5fd8f0', score='#ffd34d', joke='#ffb04a')
CH = dict(gancho='hook', formiga='ch1', precisao='ch2', calor='ch3', febre='ch4', placar='score', loop='joke')
SEALS = {S['formiga']: '1 A FORMIGA', S['precisao']: '2 A MIRA', S['calor']: '3 O CALOR', S['febre']: '4 E SE...'}; SD = N.SEAL_DUR; T1 = 'THE LAST OF US'
LAB = [(0, g('Ele') - .1, T1, 'FUNGO REAL?', 'white'), (g('Ele') - .1, g('Será') - .1, 'JÁ CONTROLA', None, 'acc'), (g('Será') - .1, g('Remo') - .2, 'E A GENTE?', None, 'white'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['formiga'], 'MEDIDOR: WATT', None, 'acc'),
       (S['formiga'] + SD, a_('Ela') - .1, 'INVASÃO', None, 'white'), (a_('Ela') - .1, a_('morde') - .1, 'ELA SOBE', None, 'acc'), (a_('morde') - .1, a_('E', 1) if a_('E', 1) > 0 else a_('talo'), 'A MORDIDA', None, 'white'), (a_('talo') - .3, S['precisao'], 'BROTOU!', None, 'acc'),
       (S['precisao'] + SD, r_('meio-dia') - .8, 'LUGAR EXATO', None, 'white'), (r_('meio-dia') - .8, r_('E', 1), 'HORA EXATA', None, 'acc'), (r_('E', 1), r_('Ele') - .1, 'POR DENTRO', None, 'white'), (r_('Ele') - .1, S['calor'], 'MARIONETE', None, 'acc'),
       (S['calor'] + SD, c_('Testaram'), 'QUENTE DEMAIS', None, 'acc'), (c_('Testaram'), S['febre'], '5 MIL FUNGOS', None, 'white'),
       (S['febre'] + SD, f_('Na'), 'FEBRE AJUDA', None, 'white'), (f_('Na'), f_('Mas'), 'IGUAL À SÉRIE?', None, 'acc'), (f_('Mas'), S['placar'], 'NÃO SABE PILOTAR', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('Era'), 'VIROU ZUMBI?', None, 'white'), (l_('Era'), l_('E', 1), 'SEGUNDA-FEIRA', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, 'FUNGO REAL?', 'white')]
LAB = [(a, b if b <= LAB[i + 1][0] + 1e-6 else LAB[i + 1][0], *r) if i + 1 < len(LAB) else (a, b, *r) for i, (a, b, *r) in enumerate(LAB)]
needle = N.needle_from([(0, .6), (g('controla'), .85), (g('gente'), .5), (a_('muda'), .8), (r_('estranho'), .7), (c_('quente'), .15), (c_('Testaram'), .2), (f_('acostuma'), .45), (f_('basta'), .1), (n_('impossível'), .02)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('real'), g('cabeça'), g('Uót'), a_('morde'), a_('brota'), r_('músculos'), c_('quente'), f_('calor'), f_('formiga'), n_('impossível'), l_('zumbi'), l_('Comenta')]

# ---------------- cenários ----------------
def ruina():
    im = C.novo_fundo('#2e2838'); im[140:] = K['ceu3']; im[186:] = K['ceu']; im[250:] = K['ceu2']; r = np.random.default_rng(6)
    for col, h0, h1 in (('ru2', 70, 150), ('ru', 30, 100)):
        x = -8
        while x < AW:
            w = int(r.integers(28, 46)); h = int(r.integers(h0, h1)); top = GROUND - h
            for k in range(w): rect(im, x + k, top + int(r.integers(0, 4)) + abs(k - w // 3) // 5, 1, h, K[col])
            for wy in range(top + 14, GROUND - 6, 13):
                for wx in range(x + 5, x + w - 5, 9):
                    if r.random() < .5 and 0 <= wx < AW - 5: rect(im, wx, wy, 4, 6, K['asf2'])
            if r.random() < .7:
                hx0 = x + r.integers(0, w - 6)
                for j in range(int(r.integers(14, 30))): disc(im, hx0 + 4 * math.sin(j * .7), top + 4 + j * 3, 3 + j % 2, K['hera'])
            x += w + 3
    im[GROUND:] = K['asf2']; im[GROUND:GROUND + 4] = K['asf3']
    for x in range(0, AW, 13): disc(im, x + x % 7, GROUND, 3 + x % 3, K['hera']) if x % 4 else None
    for x in range(10, AW, 60): rect(im, x, GROUND + 60, 28, 4, K['asf3'])
    return im
def mata():
    im = C.novo_fundo('#1c3a2a'); im[140:] = K['mata']; r = np.random.default_rng(3)
    for x in range(-10, 280, 34): rect(im, x + r.integers(0, 14), 140, int(r.integers(7, 14)), 200, K['mata2'])
    for k in range(46): disc(im, r.uniform(-10, 280), r.uniform(140, 172), r.uniform(8, 17), K['mata3'] if k % 2 else K['mata2'])
    im[GROUND:] = K['terra']; im[GROUND:GROUND + 5] = K['folha']; im[GROUND + 5:GROUND + 8] = K['g1']
    for k in range(40): rect(im, r.uniform(0, 270), r.uniform(GROUND + 14, 478), 5, 2, K['terra2'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def quarto():
    im = C.novo_fundo('#3a2c24'); im[140:] = K['sala']; im[(yy > 140) & (yy < GROUND) & (xx % 26 == 0)] = K['sala2']; rect(im, 152, 176, 58, 50, K['br0']); rect(im, 155, 179, 52, 44, K['b4']); rect(im, 180, 179, 2, 44, K['br0']); disc(im, 170, 194, 7, K['sol'])
    rect(im, 128, 300, 120, 32, K['ink']); rect(im, 129, 301, 118, 30, K['br1']); rect(im, 129, 292, 118, 14, K['white']); rect(im, 129, 298, 84, 22, K['b2']); rect(im, 216, 284, 28, 12, K['ink']); rect(im, 217, 285, 26, 10, K['white']); im[GROUND:] = K['br1']; im[GROUND:GROUND + 3] = K['br0']; return im
BG = dict(ruina=ruina(), mata=mata(), lab=lab(), quarto=quarto())
def esporos(img, t, n=22, col='cream'):
    for j in range(n): x = (j * 53 + t * (7 + j % 5 * 3)) % 280 - 5; y = 146 + (j * 37 + 8 * math.sin(t + j)) % 185; rect(img, x, y, 2 if j % 3 else 1, 2 if j % 3 else 1, K[col])

# ---------------- objetos ----------------
def cogu(img, x, y, r, t=0, olho=False, triste=False):
    """cogumelo nosso: pé creme, chapéu laranja; pode ter carinha"""
    b = .6 * math.sin(t * 6); rect(img, x - r * .32 - 1, y - r * .9, r * .64 + 2, r * .9 + 1, K['ink']); rect(img, x - r * .32, y - r * .9, r * .64, r * .9, K['cream']); cy = y - r * .85 + b
    for rr, c in ((r + 1, 'ink'), (r, 'capv')): m = (np.hypot(xx - x, (yy - cy) * 1.25) < rr) & (yy <= cy + 1 + (rr > r)); img[m] = K[c]
    m = (np.hypot(xx - x + r * .25, (yy - cy + r * .2) * 1.3) < r * .55) & (yy < cy - 1); img[m] = K['capv2']
    for dx, dy, q in ((-.45, .25, .13), (.35, .4, .17), (.05, .15, .1)): disc(img, x + dx * r, cy - dy * r, max(1, r * q), K['cream'])
    if olho:
        for sx in (-1, 1): rect(img, x + sx * r * .16 - 1, y - r * .55, 2, 3, K['ink'])
        rect(img, x - 2, y - r * .22 - (0 if triste else 1), 4, 1, K['ink'])
    return (x - r - 1, cy - r * .85 - 1, x + r + 1, y + 1)
ZP = P(chest=(.3, .1, .15), head=(.3, .1, .35), armL=(1.25, .2, .25), armR=(1.05, .25, .5), legL=(.25, .1, .2), legR=(-.15, .1, .3))
def zumbi(img, s, x, t, yaw=None, k=0):
    sw = math.sin(t * 4 + k); p = dict(ZP, legL=(.3 * sw, .1, .25), legR=(-.3 * sw, .1, .25), armL=(1.25 + .1 * sw, .2, .25), chest=(.3, .1, .15 * sw), head=(.3, .1, .3 * sw)); inf, bb = C.putc(img, p, x, GROUND, R, build=ZUMBI, yaw=yaw); hx_, hy_ = (bb[0] + bb[2]) / 2 + (4 if yaw is None else -4), bb[1] + 3
    for dx, dy, r in ((-6, 3, 5), (4, 4, 4), (-1, 0, 8)): cogu(img, hx_ + dx, hy_ + dy, r, t + dx)
    s.add((bb[0], bb[1] - 12, bb[2], bb[3])); return inf
def ramo(img, x, y0, y1, t):
    for y in range(int(y1), int(y0)): k = (y0 - y) / max(1, y0 - y1); X = x + 1.5 * k * math.sin(t * 1.2); rect(img, X - 3, y, 7, 1, K['ink']); rect(img, X - 2, y, 5, 1, K['folha']); rect(img, X - 2, y, 1, 1, K['folha2'])
def folha(img, x, y, L, t=0, sg=1):
    """folha comprida presa no ramo em (x, y)"""
    w = 1.5 * math.sin(t * 1.5); pts = [(x, y), (x + sg * L * .25, y - 13), (x + sg * L * .6, y - 13 + w), (x + sg * L, y + 2 + w), (x + sg * L * .6, y + 9 + w), (x + sg * L * .25, y + 7)]; b = C.poli(img, pts, K['folha'], K['ink']); C.poli(img, [pts[0], pts[1], pts[2], pts[3]], K['folha2']); line(img, x, y, x + sg * L * .94, y + 1 + w, K['g1'], 1); return b
def termo(img, x, y, v, acc, lbl, vmax=42.):
    h = 92; f = cl((v - 20) / (vmax - 20)); rect(img, x - 7, y - 1, 14, h + 4, K['ink']); rect(img, x - 5, y + 1, 10, h, K['white']); col = K['vm2'] if v > 36.8 else K['capv2']; rect(img, x - 3, y + h - (h - 4) * f, 6, (h - 4) * f + 4, col); disc(img, x, y + h + 6, 10, col, K['ink'])
    for k in range(6): rect(img, x + 2, y + 8 + k * 15, 3, 1, K['ink'])
    b = panel(img, lbl, x - (tw(lbl, 2) + 10) // 2, y - 24, acc); return (min(b[0], x - 11), b[1], max(b[2], x + 11), y + h + 17)
def placa(img, x, y, on):
    disc(img, x, y, 8, K['ink']); disc(img, x, y, 7, K['white']); disc(img, x, y, 5, K['mata3'] if on else K['st2'])
    if on: disc(img, x - 2, y - 1, 2, K['g3'])
    else: line(img, x - 3, y - 3, x + 3, y + 3, K['vm2'], 1); line(img, x + 3, y - 3, x - 3, y + 3, K['vm2'], 1)
def cordas(img, pts, cx, cy):
    rect(img, cx - 26, cy - 2, 52, 5, K['ink']); rect(img, cx - 25, cy - 1, 50, 3, K['br2']); rect(img, cx - 2, cy - 10, 4, 18, K['br2'])
    for k, (x, y) in enumerate(pts): line(img, cx - 22 + 44 * k / max(1, len(pts) - 1), cy + 2, x, y, K['ink'], 1)
TORTO = P(chest=(.25, .1, .18), head=(.35, .1, .3), armL=(.05, .05, .2), armR=(0, .05, .2), pel=(.05, 0, .05))

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt): esporos(img, tt + 9); zumbi(img, s, 168 - 3 * tt, tt + 9, -E.YAW); s.add(C.putc(img, C.tremble(pose_for('recoil', .3, tt), tt), 70, GROUND, R, build=explorador)[1])
    if cena == 'gancho':
        tE = g('Ele') - .1; tS = g('Será') - .1; tR = g('Remo') - .15
        if t < tE:
            img = BG['ruina'].copy(); inicio(img, t); s.humor = 'wow'
            if g('real') - .15 <= t < g('real') + .8: s.pun = (152, 278); s.tremer = 2 if t < g('real') + .1 else 0
        elif t < tS:
            img = BG['mata'].copy(); esporos(img, t); k = ease(cl((t - g('sai') + .1) / .8)); folha(img, 20, 300, 190, t * .3); s.add(ant(img, 112, 268, 27, 0, t, walk=t < g('sai'), inf=1, stalk=k)); s.humor = 'wow' if k > 0 else 'ok'
            if g('cabeça') - .1 <= t < g('cabeça') + .9: s.pun = (140, 236)
        elif t < tR:
            img = BG['ruina'].copy(); esporos(img, t); u = t - tS; zumbi(img, s, 204 - 22 * u, t, -E.YAW); zumbi(img, s, 166 - 20 * u, t + 1, -E.YAW, 2); s.add(C.putc(img, C.tremble(pose_for('recoil', .3, t), t), 56, GROUND, R, build=explorador)[1]); s.humor = 'squint'; s.tremer = 1
        else:
            img = BG['ruina'].copy(); esporos(img, t); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 90, GROUND, R, build=explorador)[1]); s.humor = 'wow' if t > u else 'ok'; cogu(img, 160, GROUND, 9, t); cogu(img, 176, GROUND, 6, t)
    elif cena == 'formiga':
        tE = a_('Ela') - .1; tU = a_('sobe') - .15; tM = a_('morde') - .1; tD = a_('Ali') - .1; tB = a_('talo') - .3; img = BG['mata'].copy(); esporos(img, t)
        if t < tE:
            k = cl((t - a_('invade')) / .8); s.add(ant(img, 118, 306, 23, 0, t, walk=t < a_('invade'), inf=k)); q = cl((t - S['formiga'] - .6) / 1.); 
            if q < 1:
                for j in range(9): x = lerp(60 + j * 14, 106 + (j * 7) % 26, q); y = lerp(160 + (j * 23) % 40, 296 + j % 3 * 6, q); disc(img, x, y, 2, K['cream'], K['ink'])
            if t > a_('muda') - .1: s.add(panel(img, '???', 128, 236, acc)); s.humor = 'wow'
            if a_('invade') - .1 <= t < a_('invade') + .8: s.pun = (118, 290)
        elif t < tU:
            k = cl((t - tE) / (tU - tE)); disc(img, 52, GROUND + 4, 26, K['terra2'], K['ink']); disc(img, 52, GROUND - 4, 8, K['ink']); img[GROUND + 6:GROUND + 32, 20:86] = K['terra']; ramo(img, 184, GROUND, 150, t); folha(img, 184, 220, 40, t); s.add(ant(img, lerp(70, 148, k), GROUND - 22, 16, 0, t, inf=1)); s.add(panel(img, 'NINHO', 30, 282, K['white']))
        else:
            ramo(img, 74, GROUND, 146, t); folha(img, 74, 196, 128, t); folha(img, 72, 270, 44, t + 1, -1)
            if t < tM: k = ease(cl((t - tU) / (tM - tU))); s.add(ant(img, 92, lerp(318, 240, k), 16, -math.pi / 2, t, inf=1))
            else:
                dead = t > tD + .3; b = cl((t - tM - .15) / .15); st = ease(cl((t - tB) / 1.)); s.add(ant(img, 128, 222, 22, -.0, t, walk=False, inf=1, dead=dead, stalk=st, bite=b)); s.humor = 'wow' if st > 0 else 'squint' if dead else 'ok'; s.tremer = 2 if .15 < t - tM < .35 else 0
                if tM <= t < tM + 1.: s.pun = (140, 214)
                if tB + .1 <= t < tB + 1.: s.pun = (134, 200)
    elif cena == 'precisao':
        tM = r_('meio-dia') - .8; tL = r_('lugar') - .2; tE = r_('E', 1) - .1; tP = r_('Ele') - .1
        if t < tE:
            img = BG['mata'].copy(); esporos(img, t); ramo(img, 122, GROUND, 150, t); folha(img, 122, 258, 84, t); s.add(ant(img, 164, 280 - 8, 14, 0, t, walk=False, inf=1, dead=True, bite=1, stalk=1 if t > tL else 0))
            if t > r_('vinte') - .2: k = ease(cl((t - r_('vinte') + .2) / .5)); y1 = lerp(GROUND, 260, k); line(img, 104, GROUND, 104, y1, K['ink'], 3); rect(img, 98, GROUND - 2, 13, 3, K['ink']); rect(img, 98, y1, 13, 3, K['ink']); s.add(panel(img, '25 CM', 34, 292, acc))
            if t > tM: q = ease(cl((t - tM) / .8)); x, y = lerp(20, 70, q), lerp(260, 176, q); disc(img, x, y, 17, K['ceu2']); disc(img, x, y, 14, K['sol']); [line(img, x + 19 * math.cos(a), y + 19 * math.sin(a), x + 24 * math.cos(a), y + 24 * math.sin(a), K['sol'], 2) for a in [t + j * .785 for j in range(8)]]; s.add(panel(img, 'MEIO-DIA', 96, 164, K['white']))
            if t > r_('úmido') - .1:
                for j in range(9): q = (t * 1.1 + j / 9) % 1; x = 128 + (j * 37) % 90; y = 196 + 60 * q; disc(img, x, y, 2, K['gota']); rect(img, x, y - 4, 1, 3, K['gota'])
                s.add(panel(img, 'ÚMIDO', 150, 196, K['gota'])); s.humor = 'wow'
            if r_('vinte') <= t < r_('vinte') + .9: s.pun = (100, 288)
        elif t < tP + .9:
            img = BG['lab'].copy(); k = cl((t - r_('estranho')) / 1.5); rect(img, 30, 176, 180, 126, K['ink']); rect(img, 32, 178, 176, 122, K['b0']); s.add(xray_ant(img, 112, 246, 42, t, k, acc)); s.add((30, 176, 210, 302))
            if t > r_('entra'): s.add(panel(img, 'CÉREBRO: LIVRE', 40, 152, K['white'])); line(img, 145, 172, 145, 236, K['white'], 1)
            if t > r_('entra') - .1 and t < tP: s.humor = 'wow'
            if r_('cérebro') - .1 <= t < r_('cérebro') + .8: s.pun = (134, 236)
            if t > tP: s.add(panel(img, 'MÚSCULOS: DELE', 40, 310, K['g3']))
        else:
            img = BG['mata'].copy(); j = 5 * math.sin(t * 7); x, y = 116, 304 + 2 * math.sin(t * 7); s.add(ant(img, x, y, 23, .08 * math.sin(t * 7), t, walk=True, inf=1)); cordas(img, [(x - 26, y), (x - 8, y - 6), (x + 6, y - 6), (x + 20, y - 8)], x, 224 + j * .5); s.add(cogu(img, x, 220 + j * .5, 24, t, True)); s.humor = 'wow'
            if r_('puxa') - .1 <= t < r_('puxa') + .9: s.pun = (116, 244)
    elif cena == 'calor':
        tO = c_('O') - .1; tT = c_('Testaram') - .1; tc = c_('cada') - .15
        if t < tT:
            img = BG['lab'].copy(); q = c_('quente') - .2; hot = t > q; s.add(C.putc(img, breathe(IDLE, t) if not hot else C.waving(t) if t < tO else breathe(IDLE, t), 78, GROUND, R)[1])
            if hot:
                for j in range(6): u = (t * 1.2 + j / 6) % 1; x = 54 + j * 10; line(img, x + 3 * math.sin(u * 9), 268 - 26 * u, x + 3 * math.sin(u * 9 + 1), 262 - 26 * u, K['vermq'], 2)
            v = 20 + 17 * ease(cl((t - c_('corpo')) / 1.2)); s.add(termo(img, 196, 208, v, acc, f'{int(round(v))} GRAUS')) if t > tO else None
            m = c_('maioria') - .2; cx = lerp(170, 118, ease(cl((t - S['calor'] - .3) / 1.4))); u = t - m
            if u < 0: s.add(cogu(img, cx + (22 if t > tO else 0) * ease(cl((t - tO) / .3)), GROUND, 13, t, True))
            else: x = 140 - 0; k = cl(u / 1.); s.add(cogu(img, x, GROUND, max(4, 13 - 8 * k), t * 3, k < .8, True)); [disc(img, x + 6 * math.sin(j * 2 + t * 4), GROUND - 14 - ((t * 30 + j * 9) % 34), 3, K['st2']) for j in range(5)]
            s.humor = 'wow' if hot else 'ok'
            if q <= t < q + .9: s.pun = (100, 286)
        else:
            img = BG['lab'].copy(); k = cl((t - tc) / (c_('crescer') - tc)); v = 30 + 7 * k; n = int(40 * (.06 * (v - 30))); mortos = set(np.random.default_rng(2).permutation(40)[:n]); s.add((36, 176, 182, 282))
            for i in range(40): x = 44 + i % 8 * 18; y = 186 + i // 8 * 21; q = cl((t - tT - i * .02) / .15); placa(img, x, y, i not in mortos) if q > 0 else None
            s.add(termo(img, 204, 202, v, acc, f'{int(v)} C')) if t > tc else None; s.add(panel(img, '4.802 TIPOS', 40, 298, K['white'])) if t < c_('mais') else s.add(panel(img, '-6% POR GRAU', 40, 298, acc)); s.humor = 'wow' if n > 6 else 'ok'
            if c_('seis') - .1 <= t < c_('seis') + .8: s.pun = (110, 262)
    elif cena == 'febre':
        tN = f_('Na') - .1; tM = f_('Mas') - .1; tA = f_('E', 1) - .1
        if t < tN:
            img = BG['quarto'].copy(); v = 37 + 2 * ease(cl((t - f_('febre')) / 1.)); s.add(C.putc(img, C.tremble(breathe(TORTO, t), t, .04), 66, GROUND, R, build=PIJ)[1]); s.add(termo(img, 126, 196, v, acc, f'{int(v)} GRAUS'))
            for j in range(5): u = (t * 1.4 + j / 5) % 1; x = 46 + j * 10; line(img, x + 3 * math.sin(u * 9), 268 - 24 * u, x + 3 * math.sin(u * 9 + 1), 262 - 24 * u, K['vermq'], 2)
            k = cl((t - f_('barra')) / .5) if t > f_('barra') else 0; s.add(cogu(img, 100, GROUND, 11 if k == 0 else max(3, 11 - 8 * k), t * 3, True, True)); s.humor = 'squint'
            if f_('febre') <= t < f_('febre') + .8: s.pun = (100, 262)
        elif t < tM:
            img = BG['ruina'].copy(); k = ease(cl((t - f_('esquenta', 1)) / 1.)) if t > f_('esquenta', 1) - .01 else 0; cx, cy = 84, 236; disc(img, cx, cy, 42, K['ink']); disc(img, cx, cy, 40, K['mar_']); m = np.hypot(xx - cx, yy - cy) < 40
            for x, y, r in ((-14, -14, 15), (10, -20, 10), (16, 10, 14), (-18, 20, 9)): img[m & (np.hypot(xx - cx - x, yy - cy - y) < r)] = K['folha2']
            C.mistura(img, m, K['quente'], .6 * k); s.add((42, 194, 126, 278)); s.add(termo(img, 200, 196, 24 + 15 * k, acc, 'MUNDO')); 
            for j in range(5): u = (t * 1.2 + j / 5) % 1; line(img, 58 + j * 13, 190 - 20 * u, 60 + j * 13, 184 - 20 * u, K['vermq'], 2) if k > .3 else None
            ac = t > f_('acostuma') - .1; r = 14 + (6 * ease(cl((t - f_('acostuma') + .1) / .5)) if ac else 0); s.add(cogu(img, 152, GROUND, r, t, True))
            if ac: rect(img, 143, GROUND - 13, 8, 5, K['ink']); rect(img, 153, GROUND - 13, 8, 5, K['ink']); rect(img, 143, GROUND - 13, 18, 1, K['ink']); s.humor = 'wow'
            if ac and t < f_('acostuma') + .8: s.pun = (142, 294)
        elif t < tA:
            img = BG['lab'].copy(); u = t - tM; j = math.sin(t * 8); p = P(armL=(1.2 + 1.1 * j, .9, .5), armR=(1.2 - 1.1 * j, .9, .4), legL=(.7 * j, .3, .5), legR=(-.7 * j, .3, .5), head=(.2 * j, 0, .3 * j), chest=(.1, 0, .2 * j)); inf, bb = C.putc(img, p, 122, GROUND, R, yaw=0.); s.add(bb); cx, cy = 122, 218 + 3 * j; cordas(img, [inf['wrL'], (bb[0] + 14, bb[1] + 20), (bb[2] - 14, bb[1] + 20), inf['wrR']], cx, cy); s.add(cogu(img, cx, cy - 4, 24, t * 2, True, True)); s.humor = 'squint'; s.add(panel(img, 'COMO ANDA?', 34, 156, acc)) if t > f_('aprender') - .1 else None
            if f_('pilotar') - .1 <= t < f_('pilotar') + .8: s.pun = (122, 264)
        else:
            img = BG['mata'].copy(); esporos(img, t); k = cl((t - tA) / 2.6); x = lerp(20, 140, k); y = 312; s.add(ant(img, x, y, 20, 0, t, inf=1)); s.add(cogu(img, x - 2, y - 6, 17, t, True)); line(img, x + 4, y - 14, x + 16, y - 10, K['ink'], 1); s.humor = 'ok'
            if f_('formiga') - .1 <= t: s.pun = (x, 284)
    elif cena == 'placar':
        img = BG['ruina'].copy(); esporos(img, t); tP = n_('impossível'); hot = t < tP + .75; tF = n_('Mas') - .1; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tF, t) if t > tF else C.waving(t), 46, GROUND, R, build=explorador)[1])
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 142 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (142, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tF: im2 = img[:, ::-1].copy(); X = lerp(250, 158, ease(cl((t - tF) / .8))); b = ant(im2, AW - X, 318, 16, 0, t, walk=t < tF + .8, inf=1); img[:] = im2[:, ::-1]; s.add((AW - b[2], b[1], AW - b[0], b[3])); s.add(panel(img, 'PSIU!', 136, 250, acc)) if t > tF + .6 else None
    elif t >= D - LOOPEND: img = BG['ruina'].copy(); inicio(img, ta)
    else:
        tM = l_('Mediu') - .1; tE = l_('Era') - .1; tV = l_('E', 1) - .1; c = l_('Comenta'); img = BG['quarto'].copy(); sw = math.sin(t * 5)
        if t < tM: p = dict(TORTO, legL=(.25 * sw, .1, .2), legR=(-.25 * sw, .1, .2), chest=(.25, .1, .2 * sw)); x = lerp(120, 78, cl((t - S['loop']) / (tM - S['loop']))); 
        elif t < tE: p = breathe(TORTO, t) if t < l_('meio', 1) + .3 else pose_for('recoil', t - l_('meio', 1) - .3, t); x = 78
        elif t < tV: p = pose_for('shrug', t - tE, t); x = 78
        else: p = breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC); x = 90
        s.add(C.putc(img, p, x, GROUND, R, build=PIJ, yaw=0. if t > tV else (-E.YAW if t < tM else None))[1])
        if l_('zumbi') - .5 <= t < tM: s.add(panel(img, 'ZUMBI?', 40, 176, K['vm2'])); s.humor = 'wow'
        if tM <= t < tE: v = 20 + 16.5 * ease(cl((t - tM) / 1.)); s.add(termo(img, 134, 190, v, acc, '36,5' if v > 36.4 else f'{int(v)}')); s.humor = 'ok'
        if t >= tE and t < tV + 9:
            x0, y0 = 88, 156; rect(img, x0 - 1, y0 - 1, 52, 50, K['ink']) if t < tV else None
            if t < tV: rect(img, x0, y0, 50, 48, K['white']); rect(img, x0, y0, 50, 12, K['vm2']); draw_text(img, 'SEG', x0 + 25 - tw('SEG', 2) // 2, y0 + 22, K['ink'], 2); s.add((x0 - 1, y0 - 1, x0 + 51, y0 + 49)); s.humor = 'squint'
            if l_('segunda-feira') - .1 <= t < l_('segunda-feira') + .9: s.pun = (110, 214)
        if t > tV: q = ease(cl((t - tV) / .6)); s.add(cogu(img, 90 + 48, GROUND, 14 * q + 1, t, True)); s.humor = 'wow'
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
