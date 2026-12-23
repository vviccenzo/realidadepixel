"""Godzilla: um bicho de 100 metros fica de pé? Obra citada no nome; o monstro é desenho nosso (corais nas costas, chifre no nariz)."""
from objetos import *
_D = dict(moss0='#3c5434', moss1='#5c7c44', moss2='#84a45c', br2='#a8643c', deep='#2c3054', purp='#4c4c80', haze='#8c8cc0', f0='#d8402c', f1='#ff8a3c', f2='#ffd060')
C.cores({**OBJ, **_D, **dict(mo0='#2c4860', mo1='#3c6c88', mo2='#5c94ac', mo3='#88bcc8', bar_='#d8b088', bar2='#ecd0a8', cor='#ff8a5c', cor2='#ffb890', ag='#3478b0', ag2='#5c9ccc', ag3='#94c8e8', ag0='#245888', areia='#e8cc94', areia2='#f4e0b4', areia0='#c8a468', bal='#4c78a8', bal2='#74a0cc', bal3='#c4d8e8', bal0='#345880', ceuT='#f4b088', ceuT2='#f8d0a0', ceuT0='#d0807c', pr='#584c78', pr2='#7468a0', gor='#4c4450', gor2='#6c6474', gor3='#988c9c', cama='#c05040', lenc='#f0ece0', osso='#f0e8d0', osso2='#d0c4a0')})
from arte_dino import dino, bone, ell
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, p_, o_, a_, r_, n_, l_ = [_w(k) for k in ('gancho', 'peso', 'osso', 'agua', 'praia', 'placar', 'loop')]
ACCS = dict(hook='#ff9a6a', ch1='#ffd34d', ch2='#ff7a6a', ch3='#7cd8ff', ch4='#7ee08a', score='#ffd34d', joke='#ff9a6a')
CH = dict(gancho='hook', peso='ch1', osso='ch2', agua='ch3', praia='ch4', placar='score', loop='joke')
SEALS = {S['peso']: '1 O PESO', S['osso']: '2 O OSSO', S['agua']: '3 A ÁGUA', S['praia']: '4 A PRAIA'}; SD = N.SEAL_DUR; T1, T2 = 'GODZILLA', 'FICA DE PÉ?'
LAB = [(0, g('Remo') - .2, T1, T2, 'white'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['peso'], 'MEDIDOR: WATT', None, 'acc'),
       (S['peso'] + SD, p_('Agora') - .1, 'TIRANOSSAURO', None, 'white'), (p_('Agora') - .1, p_('peso') - .2, 'ESTICANDO...', None, 'acc'), (p_('peso') - .2, S['osso'], 'E O PESO?', None, 'white'),
       (S['osso'] + SD, o_('No') - .1, 'PESO X FORÇA', None, 'white'), (o_('No') - .1, S['agua'], '25 VEZES MAIS', None, 'acc'),
       (S['agua'] + SD, a_('O') - .1, 'A ÁGUA SEGURA', None, 'white'), (a_('O') - .1, S['praia'], 'MAIOR DE TODOS', None, 'acc'),
       (S['praia'] + SD, r_('monstro') - .3, 'SEM ÁGUA...', None, 'white'), (r_('monstro') - .3, S['placar'], 'NA BALANÇA', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('caiu') - .1, 'TESTE REAL', None, 'white'), (l_('caiu') - .1, l_('você') - .2, 'CAIU!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .7), (g('caísse'), .3), (p_('quinze'), .15), (o_('vinte'), .05), (a_('gigante'), .7), (r_('esmaga'), .1), (n_('impossível'), .02)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('pisa'), g('caísse') + .6, g('Uót'), p_('estica'), p_('quinze'), o_('carrega'), o_('cima'), a_('gigante'), r_('esmaga'), n_('impossível'), l_('caiu'), l_('Comenta')]

def ceu():
    im = C.novo_fundo('#3c2438'); im[140:] = K['ceuT0']; im[176:] = K['ceuT']; im[236:] = K['ceuT2']; disc(im, 40, 236, 20, K['fogo2']); return im
def mar_(im, y, t, claro=True):
    m = yy > y + 2 * np.sin(xx * .09 + t * 3); im[m] = K['ag']; im[m & (yy < y + 6)] = K['ag3']; im[m & (yy > y + 50)] = K['ag0']; [rect(im, (x * 37 + t * 12) % AW, y + 12 + (x * 23) % 90, 16, 2, K['ag2']) for x in range(16)]; return m
def fundo_mar():
    im = C.novo_fundo('#142c4c'); im[140:] = K['ag2']; im[190:] = K['ag']; im[270:] = K['ag0']; r = np.random.default_rng(5)
    for j in range(5): x = 20 + j * 54; m = (yy > 140) & (yy < 300) & (np.abs(xx - x - (yy - 140) * .35) < 7); C.mistura(im, m, K['ag3'], .3)
    for _ in range(20): x, y = int(r.uniform(0, AW)), int(r.uniform(150, 470)); disc(im, x, y, 1.5, K['ag3'])
    return im
def praia():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[220:] = K['dia2']; im[276:] = K['ag']; im[276:279] = K['ag3']; im[306:] = K['areia']; im[306:310] = K['areia2']; im[GROUND + 40:] = K['areia0']; return im
def cidade_(im, seed=3, hmax=74, hmin=28, base=GROUND): cidade(im, .7, base, 'pr', seed, hmin, hmax); im[base:] = K['met'] if 'met' in K else K['st0']; im[base:base + 3] = K['st1']
BG = dict(ceu=ceu(), mar=fundo_mar(), praia=praia(), lab=lab(), quintal=quintal())
def monstro(img, x, y, h, t, ph=None, roar=0., rot=0., flip=False, clip=None, triste=False):
    """monstro nosso, em pé, virado pra direita; h = altura; rot em graus (cai pra frente)"""
    k = h / 100.; a = np.zeros_like(img); X = lambda q: 128 + q * k; Y = lambda q: 300 - q * k; b = 0 if ph is None else abs(math.sin(ph * math.pi)) * 2
    for j in range(16, -1, -1): u = j / 16.; r = (11 - 9 * u) * k; disc(a, X(-12 - 50 * u), Y(30 - 24 * u ** .7 + 5 * math.sin(t * 2.4 + u * 3) * u), r + 1, K['ink'])
    for j in range(16, -1, -1): u = j / 16.; r = (11 - 9 * u) * k; disc(a, X(-12 - 50 * u), Y(30 - 24 * u ** .7 + 5 * math.sin(t * 2.4 + u * 3) * u), r, K['mo1'])
    for sg, c in ((-1, 'mo0'), (1, 'mo1')):
        f = 0 if ph is None else math.sin(ph * math.pi) * sg; fx, fy = sg * 9 + 11 * f, max(0, -math.cos(ph * math.pi) * 6 * sg if ph is not None else 0)
        for w, cc in ((21, 'ink'), (18, c)): line(a, X(sg * 6), Y(34), X(fx), Y(10 + fy), K[cc], max(2, int(w * k + (1 if cc == 'ink' else 0)))); ell(a, X(fx + 5), Y(5 + fy), 13 * k, 5.5 * k, K[cc] if cc != 'ink' else K['ink'], K['ink'] if cc == 'ink' else None)
    for q, w, r in ((-19, 34, 6), (-22, 46, 7.5), (-20, 60, 8), (-13, 74, 6.5), (-6, 86, 5)): disc(a, X(q), Y(w + b), r * k + 1, K['ink']); disc(a, X(q), Y(w + b), r * k, K['cor']); disc(a, X(q - 1), Y(w + b + 2), r * k * .5, K['cor2'])
    ell(a, X(0), Y(47 + b), 20 * k, 29 * k, K['mo1'], K['ink'], -.1); ell(a, X(-4), Y(52 + b), 13 * k, 21 * k, K['mo2'], None, -.1); ell(a, X(8), Y(43 + b), 11 * k, 21 * k, K['bar_'], None, -.1); [rect(a, X(1), Y(58 + b - j * 7), 14 * k, max(1, 1.4 * k), K['bar2']) for j in range(6)]
    aa = .2 * math.sin(t * 5) + .8 * roar
    for w, cc in ((9, 'ink'), (6.5, 'mo2')): line(a, X(10), Y(62 + b), X(22), Y(54 + b), K[cc], max(1, int(w * k))); line(a, X(22), Y(54 + b), X(30), Y(58 + b + 8 * aa), K[cc], max(1, int(w * k)))
    ell(a, X(16), Y(74 + b - 5 * roar), 12 * k, 4.5 * k, K['mo0'], K['ink'], .3 * roar); disc(a, X(6), Y(82 + b), 12 * k + 1, K['ink']); ell(a, X(16), Y(82 + b), 14 * k, 7.5 * k, K['mo1'], K['ink'], -.15 * roar); disc(a, X(6), Y(82 + b), 12 * k, K['mo1']); disc(a, X(4), Y(86 + b), 7 * k, K['mo2'])
    C.poli(a, [(X(20), Y(87 + b)), (X(27), Y(99 + b)), (X(28), Y(86 + b))], K['bar2'], K['ink'])
    if roar > .3: [rect(a, X(12 + j * 5), Y(76 + b), max(1, 2 * k), max(1, 3 * k), K['white']) for j in range(3)]
    ex, ey = X(11), Y(86 + b); disc(a, ex, ey, max(1.5, 3.6 * k), K['ink']); disc(a, ex, ey, max(1, 2.6 * k), K['fogo2']); rect(a, ex, ey - 1, max(1, 1.6 * k), max(2, 2.6 * k), K['ink'])
    if triste: line(a, ex - 4 * k, ey - 3 * k, ex + 4 * k, ey - 6 * k, K['ink'], 2)
    if flip: a = a[:, ::-1].copy()
    ox = AW - 1 - 128 if flip else 128
    q = math.radians(-rot if flip else rot); c_, s_ = math.cos(q), math.sin(q); dx, dy = xx - x, yy - y; sx = (dx * c_ + dy * s_ + ox).round().astype(int); sy = (-dx * s_ + dy * c_ + 300).round().astype(int); v = (sx >= 0) & (sx < AW) & (sy >= 0) & (sy < AH) & (yy >= 140)
    if clip is not None: v &= yy < clip
    sx, sy = sx.clip(0, AW - 1), sy.clip(0, AH - 1); p = a[sy, sx]; v &= p.any(-1); img[v] = p[v]
    ys, xs = np.nonzero(v); return (xs.min(), ys.min(), xs.max(), min(345, ys.max())) if len(xs) else None
def baleia(img, x, y, s=1., t=0, sq=0., nada=True):
    """baleia-azul de lado, virada pra direita; sq = achatada pelo peso"""
    w, h = 92 * s * (1 + .12 * sq), 26 * s * (1 - .3 * sq); f = 8 * s * math.sin(t * 2.5) * (1 if nada else .15); cy = y + 26 * s * .3 * sq
    C.poli(img, [(x - w * .7, cy - 6 * s), (x - w * 1.12, cy - 2 * s + f), (x - w * 1.12, cy + 4 * s + f), (x - w * .7, cy + 9 * s)], K['bal'], K['ink']); C.poli(img, [(x - w * 1.08, cy + f), (x - w * 1.36, cy - 14 * s + f), (x - w * 1.24, cy + f + 1), (x - w * 1.36, cy + 13 * s + f)], K['bal'], K['ink'])
    ell(img, x, cy, w * .86, h, K['bal'], K['ink']); m = (((xx - x) / (w * .86)) ** 2 + ((yy - cy) / h) ** 2 < 1); img[m & (yy > cy + h * .25) & (xx > x - w * .4)] = K['bal3']; img[m & (yy < cy - h * .45)] = K['bal2']; img[m & (yy > cy + h * .3) & (xx > x) & ((yy - int(cy)) % max(3, int(5 * s)) == 0)] = K['bal2']
    C.poli(img, [(x + w * .2, cy + h * .5), (x + w * .02, cy + h * 1.25), (x + w * .34, cy + h * .7)], K['bal0'], K['ink']); C.poli(img, [(x - w * .5, cy - h * .75), (x - w * .62, cy - h * 1.15), (x - w * .4, cy - h * .85)], K['bal0'], K['ink'])
    ex, ey = x + w * .55, cy + h * .02; disc(img, ex, ey, max(1.5, 3 * s), K['ink']); rect(img, ex, ey - 1, max(1, s), max(1, s), K['white']); sq > .5 and line(img, ex - 4 * s, ey - 5 * s, ex + 4 * s, ey - 3 * s, K['ink'], 2); return (x - w * 1.36, cy - h * 1.15, x + w * .86, cy + h)
def regua(img, x, y0, y1, txt, col, lado=1): line(img, x, y0, x, y1, col, 2); [rect(img, x - 5, y, 11, 2, col) for y in (y0, y1)]; return panel(img, txt, x + 8 if lado > 0 else x - 14 - tw(txt, 2), (y0 + y1) // 2 - 9, col)
def gorila(img, x, y, s, t):
    b = math.sin(t * 6) * 2 * s; E_ = lambda a, b_, c, d, col, o=K['ink'], an=0: ell(img, x + a * s, y - b_ * s, c * s, d * s, K[col], o, an)
    for sg in (-1, 1): E_(sg * 11, 10, 8, 12, 'gor'); E_(sg * 25, 36 + sg * b * .4, 8, 22, 'gor', K['ink'], sg * .25); E_(sg * 29, 17 + sg * b * .4, 7, 6, 'gor3')
    E_(0, 40, 22, 26, 'gor'); E_(0, 44, 14, 13, 'gor2'); E_(0, 70, 14, 13, 'gor'); E_(0, 67, 10, 9, 'gor3', None); E_(0, 62, 7, 4, 'gor2', None); [rect(img, x + q * s, y - 71 * s, 3 * s, 3 * s, K['ink']) for q in (-6, 3)]; rect(img, x - 8 * s, y - 75 * s, 16 * s, 2.5 * s, K['ink']); return (x - 36 * s, y - 84 * s, x + 36 * s, y)
def cubo(img, x, y, a, col='mo1', c2='mo2', c3='mo3'): q = a * .35; C.poli(img, [(x, y - a), (x + q, y - a - q), (x + a + q, y - a - q), (x + a, y - a)], K[c3], K['ink']); C.poli(img, [(x + a, y - a), (x + a + q, y - a - q), (x + a + q, y - q), (x + a, y)], K[col], K['ink']); rect(img, x, y - a, a, a, K['ink']); rect(img, x + 1, y - a + 1, a - 1, a - 1, K[c2]); return (x, y - a - q, x + a + q, y)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bg = lambda k: BG[k].copy()
    def remo(img, p, x, yaw=None): s.add(C.putc(img, p, x, GROUND, R, yaw=yaw)[1])
    def inicio(img, tt):
        up = 6 * tt; s.add(monstro(img, 150, 366 - up, 200, tt, None, .5 + .5 * math.sin(tt * 4), clip=326)); mar_(img, 320, tt); cidade(img, .7, 356, 'pr', 5, 26, 60) if False else None
        for j, h in ((0, 74), (1, 96), (2, 60)): x = 4 + j * 24; rect(img, x, 346 - h, 22, h + 134, K['ink']); rect(img, x + 1, 347 - h, 20, h + 133, K['pr']); [rect(img, x + 4 + q * 8, 353 - h + w * 11, 4, 5, K['jan'] if (q + w * 3 + j) % 4 else K['ink']) for q in range(2) for w in range(int(h / 11) + 8)]
        s.tremer = 1
    if cena == 'gancho':
        tp = g('pisa') - .15; tM = g('Mas') - .1; tc = g('caísse') - .1; tU = g('Um') - .1; tR = g('Remo') - .15; u = g('Uót') - .2; s.humor = 'wow'
        if t < tp: img = bg('ceu'); inicio(img, t)
        elif t < tM: img = bg('ceu'); v = t - tp; cidade_(img, 3, 64, 26); s.add(monstro(img, 90 + v * 30, GROUND + 2, 176, t, v * 1.6, .8)); [C.poli(img, [(90 + v * 30 + q, GROUND), (96 + v * 30 + q, GROUND - 10 - (j % 3) * 5), (104 + v * 30 + q, GROUND)], K['pr2'], K['ink']) for j, q in enumerate((-30, -12, 10, 26))]; s.tremer = 3 if (v * 1.6) % 1 < .22 else 0
        elif t < tU:
            img = bg('praia'); v = t - tc; q = 0 if v < 0 else cl(v / .75) ** 2.2; bate = v > .75; x = 74; s.add(monstro(img, x, GROUND - 46 * q, 150, t if not bate else tc, (t - tM) * 1.4 if v < 0 else None, .3, 82 * q, triste=v > 0)); s.tremer = 5 if .75 < v < 1.2 else 0
            if .7 < v < 1.4: [disc(img, 90 + j * 22, GROUND - 4 - (v - .7) * 30 * (1 + j % 3), 7 * (1.4 - v) + 2, K['areia2']) for j in range(7)]
            if bate and v < 1.9 and v > .9: s.add(panel(img, 'PLOFT!', 128, 190, K['white']))
        elif t < tR: img = bg('ceu'); cidade_(img, 3, 40, 20); s.add(monstro(img, 96, GROUND + 2, 178, t, None, .2)); s.add(regua(img, 172, GROUND - 176, GROUND - 2, '100 M', K['white']))
        else: img = bg('praia'); s.add(monstro(img, 178, 316, 84, t, None, .3, flip=True, clip=300)); [rect(img, 140 + j * 13, 298 + (j % 2), 9, 2, K['ag3']) for j in range(7)]; remo(img, C.waving(t) if t < u else C.apontar(t, u), 84); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'peso':
        tA = p_('Agora') - .1; tL = p_('também') - .2; tP = p_('peso') - .2; img = bg('lab')
        if t < tA:
            s.add(dino(img, 142, GROUND, t, 1.35, t * .5 % 1, .3)); 
            if t > p_('quatro') - .1: s.add(regua(img, 204, GROUND - 62, GROUND - 2, '4 M', acc, -1)) if False else (line(img, 60, GROUND - 62, 60, GROUND - 2, acc, 3), s.add(panel(img, '4 M', 18, 298, acc)))
            if t > p_('oito') - .1: s.add(panel(img, '8 TONELADAS', 82, 192, K['white']))
        elif t < tL:
            q = ease(cl((t - tA - .3) / 1.2)); k = lerp(1.35, 2.1, q); img = bg('ceu'); cidade_(img, 3, int(lerp(240, 44, q)) if q < 1 else 44, 20); s.add(dino(img, 126, GROUND, t, k, t * .5 % 1, .3)); s.humor = 'wow'; t > p_('cem') - .1 and t < p_('Ficou') and s.add(panel(img, '100 METROS', 34, 152, acc)); t > p_('vinte') - .15 and s.add(panel(img, '25X MAIS ALTO', 34, 152, acc))
        elif t < tP:
            s.add(cubo(img, 34, 318, 14)); a = lerp(20, 96, ease(cl((t - tL) / .8))); s.add(cubo(img, 96, 318, a)); s.humor = 'wow'
            for w, n, x, y in (('também', '25X', 40, 236), ('largo', '25X', 126, 322 - 0), ('comprido!', '25X', 198, 150)):
                pass
            C.seta(img, 88, 316, 88, 222, acc, 2); t > p_('largo') - .1 and C.seta(img, 98, 328, 192, 328, K['vm2'], 2); t > p_('comprido') - .1 and C.seta(img, 196, 226, 226, 196, K['vd'], 2)
            s.add(panel(img, '25', 58, 262, acc)); t > p_('largo') - .1 and s.add(panel(img, '25', 130, 262, K['vm2'])); t > p_('comprido') - .1 and s.add(panel(img, '25', 204, 236, K['vd']))
        else:
            s.humor = 'wow'; q = t - p_('quinze') + .1; s.add(cubo(img, 34, 318, 14)); s.add(cubo(img, 96, 318, 96)); w = panel(img, '25 X 25 X 25', 54, 162, K['white']); s.add(w)
            if q > 0: s.add(C.carimbo(img, '15.000X', 132, 268, 3, K['vm'])); s.tremer = 4 if q < .3 else 0
    elif cena == 'osso':
        tp = o_('Peso') - .15; tN = o_('No') - .1; tE = o_('É') - .1; img = bg('lab')
        if t < tp:
            to = o_('engrossa') - .2; q = ease(cl((t - to) / .6)); s.add(bone(img, 172, 252, 76, 1.57)) if q <= 0 else None
            if q > 0: a = np.zeros_like(img); bone(a, 86, 128 + 100, 38, 1.57, K['osso']); k = 1 + 1.3 * q; sy = ((yy - 250) / k + 228).round().astype(int).clip(0, AH - 1); sx = ((xx - 172) / k + 86).round().astype(int).clip(0, AW - 1); p = a[sy, sx]; m = p.any(-1) & (yy > 170) & (yy < 336) & (np.abs(xx - 172) < 46); img[m] = p[m]; s.add((130, 176, 214, 326))
            remo(img, C.apontar(t, S['osso']), 62); t > o_('seiscentas') - .2 and s.add(panel(img, 'FORÇA: 600X', 84, 154, acc))
        elif t < tN:
            s.humor = 'wow'; s.add(panel(img, 'PESO: 15.000X', 22, 184, K['vm2'])); s.add(barra(img, 22, 208, 212 * eout(cl((t - tp) / .6)), 24, K['vm'])); u = t - o_('Força') + .15
            if u > 0: s.add(panel(img, 'FORÇA: 600X', 22, 262, K['vd'])); s.add(barra(img, 22, 286, 8.5, 24, K['vd']))
        elif t < tE:
            u = t - o_('vinte') + .1; q = eout(cl(u / .3)) if u > 0 else 0; Y = lerp(150, 206, q ** 2); bone(img, 128, 288, 72, 1.57, K['osso']); C.poli(img, [(84, Y + 38), (94, Y), (162, Y), (172, Y + 38)], K['cz0'], K['ink']); draw_text(img, '25X', 128 - tw('25X', 3) // 2, Y + 10, acc, 3); s.add((84, Y, 172, Y + 38)); s.add((112, 246, 144, 334)); s.humor = 'wow'; s.tremer = 4 if .2 < u < .5 else 0
            if u > .5: pts = [(124, 262), (132, 272), (122, 282), (134, 292), (126, 304)]; [line(img, *a, *b, K['ink'], 2) for a, b in zip(pts, pts[1:])]; s.add(panel(img, 'CREC!', 168, 270, K['white']))
        else:
            tv = o_('vinte', 1) - .15; n = int(24 * cl((t - tv) / 1.3)) if t > tv else 0; rect(img, 38, 312, 180, 16, K['ink']); rect(img, 39, 313, 178, 14, K['cama']); [rect(img, x, 326, 8, 14, K['ink']) for x in (42, 206)]; rect(img, 38, 282, 6, 46, K['ink']); rect(img, 46, 300, 34, 13, K['ink']); rect(img, 47, 301, 32, 11, K['lenc'])
            disc(img, 66, 296, 8, K['ink']); rect(img, 74, 296, 118, 17, K['ink']); rect(img, 75, 297, 116, 15, K['mar2']); disc(img, 66, 296, 7, K['osso']); rect(img, 60, 289, 13, 5, K['ink']); s.add((38, 280, 218, 340)); im = bg('lab')
            for k in range(n): c = k % 6; l = k // 6; x, y = 88 + c * 18 + (l % 2) * 5, 288 - l * 27; cc = K[('cor', 'mo2', 'vd', 'am2', 'pr2')[(k * 3) % 5]]; disc(img, x, y - 14, 6, K['ink']); disc(img, x, y - 14, 5, K['bar2']); rect(img, x - 7, y - 9, 14, 17, K['ink']); rect(img, x - 6, y - 8, 12, 15, cc)
            if n: s.add((80, 268 - (n - 1) // 6 * 27, 206, 296)); s.humor = 'wow'; s.tremer = 1 if n < 24 else 0
            if n >= 24: s.add(panel(img, '24 PESSOAS', 38, 156, acc))
    elif cena == 'agua':
        tP = a_('Porque') - .1; tE = a_('Ela') - .1; tO = a_('O') - .1
        if t < tP: img = bg('ceu'); s.add(monstro(img, 164, 372 + 3 * math.sin(t * 2), 180, t, None, .2, flip=True, clip=330)); mar_(img, 316, t); img[GROUND:, :110] = K['areia']; img[GROUND:GROUND + 3, :110] = K['areia2']; remo(img, C.apontar(t, S['agua']), 56)
        elif t < tO:
            img = bg('mar'); y = 296 + 6 * math.sin(t * 2); s.add(monstro(img, 128, y, 140, t, t * .5, .3, 14)); s.humor = 'ok'
            if t > tE: [C.seta(img, x, 338 - 8 * ((t * 1.5) % 1), x, 314 - 8 * ((t * 1.5) % 1), K['white'], 3) for x in (68, 108, 148, 188)]
        else:
            img = bg('mar'); s.add(baleia(img, 140, 250 + 4 * math.sin(t * 2), .84, t)); s.humor = 'wow'; t > a_('cento') - .15 and s.add(panel(img, '190 TONELADAS', 60, 184, acc)); s.add(C.putc(img, C.waving(t), 34, 336, .3, shadow=False)[1]) if False else None
    elif cena == 'praia':
        tE = r_('E', 1) - .1; te = r_('esmaga') - .3; img = bg('praia')
        if t < tE:
            q = cl((t - te) / .5); s.add(baleia(img, 140, 308, .84, t, q, False)); s.humor = 'squint' if q else 'ok'
            if q > 0: [C.seta(img, x, 226 + 8 * ((t * 1.5) % 1), x, 252 + 8 * ((t * 1.5) % 1), K['vm2'], 3) for x in (84, 124, 164)]; s.add(panel(img, 'PESO', 100, 196, K['vm2'])); s.tremer = 2 if q < 1 else 0
        else:
            img = bg('lab'); q = eout(cl((t - r_('mais') + .1) / .8)); a = 12 * math.sin(t * 1.5) * .1; line(img, 128, 226, 128, 338, K['ink'], 6); line(img, 128, 226, 128, 338, K['cz2'], 3); line(img, 44, 276, 212, 276, K['ink'], 7); line(img, 44, 276, 212, 276, K['cz2'], 3); rect(img, 100, 332, 56, 8, K['ink']); s.add(monstro(img, 72, 274, 104, t, None, .2)); s.add((44, 270, 212, 280)); s.humor = 'wow'
            grade(img, 158, 266, 4, 9, 20, -9, 36 * q, lambda x, y: baleia(img, x, y, .1, 0)); s.add((142, 184, 228, 272)) if q > .1 else None
            t > r_('seiscentas') - .15 and s.add(panel(img, 'MAIS DE 600 BALEIAS', 14, 300, acc))
    elif cena == 'placar':
        tP = n_('impossível'); hot = t < tP + .75; tt = n_('Em') - .1; tm = n_('No') - .1
        if t < tt: img = bg('ceu'); cidade_(img, 3, 50, 20); s.add(monstro(img, 180, GROUND + 2, 120, t, None, .2, flip=True)); remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('recoil', t - tP, t), 60)
        elif t < tm: img = bg('ceu'); cidade_(img, 3, 50, 20); q = cl((t - n_('desaba') + .3) / .6) ** 2 if t > n_('desaba') - .3 else 0; s.add(monstro(img, 74, GROUND - 43 * q, 140, t, None, .2, 84 * q, triste=True)); s.tremer = 4 if q >= 1 and t < n_('desaba') + .7 else 0
        else: img = bg('ceu'); s.add(monstro(img, 180, 296 + 4 * math.sin(t * 2.5), 124, t, None, .3, -78, clip=322)); mar_(img, 300 + 2 * math.sin(t * 2), t); s.add(panel(img, 'BOIANDO', 90, 206, K['vd']))
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 134 if hot else 118, 236 if hot else lerp(236, 170, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (134, 236); s.tremer = 3 if t < tP + .2 else 0
    elif t >= D - LOOPEND: img = bg('ceu'); inicio(img, ta)
    else:
        tC = l_('Cresceu') - .1; tp = l_('passo') - .5; tc = l_('caiu') - .15; tE = l_('você') - .2; c = l_('Comenta'); img = bg('quintal')
        if t < tE:
            q = ease(cl((t - tC) / .9)); k = lerp(.3, .84, q); u = t - tc; hs = lerp(1.1, .55, q); s.humor = 'wow' if q else 'ok'; hx_ = 176; arr = u > .45
            if not arr: s.add(casa(img, hx_, GROUND, hs))
            else: C.poli(img, [(148, GROUND), (156, GROUND - 12), (170, GROUND - 5), (184, GROUND - 14), (204, GROUND)], K['par'], K['ink']); C.poli(img, [(160, GROUND - 4), (176, GROUND - 17), (188, GROUND - 6)], K['tel'], K['ink'])
            [(rect(img, x, GROUND - 9 * hs * 1.4, 3 * hs, 9 * hs * 1.4, K['cas']), disc(img, x + 1, GROUND - 16 * hs * 1.4, 8 * hs * 1.4, K['ter'])) for x in (22, 38, 226)]
            p = breathe(IDLE, t) if t < tC else pose_for('flex', t - tC, t) if t < tp else pose_for('walk', t - tp, t) if u < 0 else P(armL=(2.4, .2, .2), armR=(2.2, .2, .3))
            if u < 0: s.add(C.putc(img, p, 96, GROUND, k)[1])
            else: q2 = cl(u / .5) ** 2; s.add(girado(img, lambda a: C.putc(a, p, 96, GROUND, k, shadow=False), 96, GROUND, 86 * q2, 0, -9 * q2))
            s.tremer = 5 if .45 < u < .9 else 0
            if .4 < u < 1.2: [disc(img, 90 + j * 20, GROUND - 4 - (u - .4) * 26 * (1 + j % 3), 7 * (1.2 - u) + 2, K['nuv']) for j in range(7)]
            if 0 < q and t < tp: s.add(panel(img, '100 M', 36, 222, acc))
        else:
            img = bg('ceu'); s.humor = 'wow'; cidade_(img, 3, 44, 20); remo(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, 0. if t >= c else None)
            if t > l_('Godzíla') - .15: s.add(monstro(img, 52, GROUND + 2, 112, t, None, .5 + .5 * math.sin(t * 5)))
            if t > l_('King') - .15: s.add(gorila(img, 204, GROUND + 2, 1.15, t))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
