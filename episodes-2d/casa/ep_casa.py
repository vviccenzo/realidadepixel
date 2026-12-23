"""Up: quantos balões levantam uma casa? Obra citada no nome; casa, balões e cachorro de desenho nosso."""
from objetos import *
C.cores({**OBJ, **dict(b1='#ff5a5a', b1c='#ffa8a0', b2='#ffd34d', b2c='#fff0a0', b3='#4ddca0', b3c='#a8f4d0', b4='#4da3ff', b4c='#a8d4ff', b5='#c77dff', b5c='#e8c4ff', br='#f0f4f8', brc='#ffffff', brs='#c0ccd8', des='#e0b880', des2='#f0d4a4', des0='#b88c58', fio='#5c5068', pred='#8494ac', pred2='#a8b8cc', pred0='#5c6880', cil='#5c84b0', cil2='#8cb4d8', tij='#b8583c', tij2='#d87c58', tij0='#84402c', cao='#a87048', cao2='#d0a070', cao0='#6c4428', sofa='#8c4c80', sofa2='#b878ac', gel='#dce8ec', gel2='#b0c4cc', bat='#8c6c4c')})
C.material('caqui', ['#6c5434', '#a08050', '#ccac74', '#ecd8a4']); EXP = C.variante('explorador', {'preto2': 'caqui'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, b_, h_, f_, n_, l_ = [_w(k) for k in ('gancho', 'feito', 'balao', 'helio', 'festa', 'placar', 'loop')]
ACCS = dict(hook='#ff8a7a', ch1='#6cb8ff', ch2='#5ce8b0', ch3='#ffd34d', ch4='#d090ff', score='#ffd34d', joke='#ff8a7a')
CH = dict(gancho='hook', feito='ch1', balao='ch2', helio='ch3', festa='ch4', placar='score', loop='joke')
SEALS = {S['feito']: '1 O TESTE', S['balao']: '2 O BALÃO', S['helio']: '3 O HÉLIO', S['festa']: '4 A FESTA'}; SD = N.SEAL_DUR; T1, T2 = 'UP', 'QUANTOS BALÕES?'
LAB = [(0, g('Já') - .1, T1, T2, 'white'), (g('Já') - .1, g('Remo') - .2, 'JÁ FIZERAM!', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['feito'], 'MEDIDOR: WATT', None, 'acc'),
       (S['feito'] + SD, a_('subiu') - .3, '300 BALÕES', None, 'acc'), (a_('subiu') - .3, S['balao'], 'SUBIU MESMO!', None, 'white'),
       (S['balao'] + SD, b_('Juntos') - .1, 'MAIOR QUE PORTA', None, 'acc'), (b_('Juntos') - .1, S['helio'], '10 ANDARES', None, 'white'),
       (S['helio'] + SD, h_('Cada') - .1, '1 LITRO = 1 GRAMA', None, 'white'), (h_('Cada') - .1, S['festa'], 'A FORÇA TODA', None, 'acc'),
       (S['festa'] + SD, f_('sua') - .3, 'BALÃO DE FESTA', None, 'white'), (f_('sua') - .3, S['placar'], 'CASA DE TIJOLO', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('subiu') - .2, 'TESTE REAL', None, 'white'), (l_('subiu') - .2, l_('você') - .2, 'CASA ERRADA!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .6), (g('Quantos'), .4), (g('subiu'), .8), (a_('subiu'), .85), (f_('cento'), .3), (f_('sua'), .05), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('voando'), g('subiu'), g('Uót'), a_('trezentos'), a_('subiu'), b_('porta'), b_('prédio'), h_('duas'), f_('cento'), f_('praticamente'), n_('parte'), l_('subiu'), l_('Comenta')]

def ceu():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[290:] = K['dia2']; r = np.random.default_rng(8)
    return im
def deserto():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[236:] = K['dia2']; h = 306 - 14 * np.sin(xx * .024 + 1); im[(yy > h) & (yy < GROUND)] = K['des2']; im[GROUND:] = K['des']; im[GROUND:GROUND + 3] = K['des2']; [rect(im, x, GROUND + 60, 26, 4, K['nuv']) for x in range(4, AW, 50)]; return im
BG = dict(ceu=ceu(), des=deserto(), lab=lab(), quintal=quintal())
def nuvens(img, d):
    """nuvens que passam; d = quanto já subiu"""
    for j in range(7):
        x = (j * 83) % 260; y = 140 + (d * (1 + (j % 3) * .3) + j * 61) % 420 - 40
        for q, w, r in ((-14, 3, 9), (0, 0, 13), (15, 4, 9)):
            if y + w - r > 141: disc(img, x + q, y + w, r, K['nuv'])
CORB = ('b1', 'b2', 'b3', 'b4', 'b5')
def balao(img, x, y, r, c='b1', fio=0):
    if y - r * 1.2 < 141: return
    if fio: line(img, x, y + r * 1.2, x, y + r * 1.2 + fio, K['fio'], 1)
    d = ((xx - x) / r) ** 2 + ((yy - y) / (r * 1.18)) ** 2; e = ((xx - x) / (r + 1.3)) ** 2 + ((yy - y) / (r * 1.18 + 1.3)) ** 2; img[e < 1] = K['ink'] if r > 4 else K['fio']; img[d < 1] = K[c]
    if r > 4: C.poli(img, [(x - 2 - r * .08, y + r * 1.18 + 3 + r * .06), (x, y + r * 1.12), (x + 2 + r * .08, y + r * 1.18 + 3 + r * .06)], K[c], K['ink']); s2 = ((xx - x + r * .35) / (r * .3)) ** 2 + ((yy - y + r * .5) / (r * .34)) ** 2; img[s2 < 1] = K[c + 'c']
_P = {}
def cacho(img, cx, cy, rx, ry, n, r, bx, by, t, cor=None):
    """cacho de balões preso em (bx, by)"""
    k = (n, 3)
    if k not in _P: q = np.random.default_rng(3); a = np.arange(n) * 2.39996; d = np.sqrt((np.arange(n) + .5) / n); _P[k] = np.stack([d * np.cos(a) + q.normal(0, .03, n), d * np.sin(a) + q.normal(0, .03, n)], 1)
    P_ = _P[k]; o = sorted(range(n), key=lambda i: P_[i][1]); w = 1.5 * math.sin(t * 2)
    for i in o[::max(1, n // 26)]: X, Y = cx + P_[i][0] * rx + w, cy + P_[i][1] * ry; line(img, X, max(141, Y), bx, by, K['fio'], 1)
    for i in o: X, Y = cx + P_[i][0] * rx + w * (1 + P_[i][1] * -.3), cy + P_[i][1] * ry; balao(img, X, Y, r, cor or CORB[i % 5])
    return (max(0, cx - rx - r), max(141, cy - ry - r), min(AW, cx + rx + r), cy + ry + r)
def tijolo(img, x, y, s=1.):
    w, h = 40 * s, 60 * s; rect(img, x - w - 1, y - h - 1, 2 * w + 2, h + 1, K['ink']); m = (np.abs(xx - x) < w) & (yy >= y - h) & (yy < y); img[m] = K['tij']; fy = (yy - int(y - h)) % 8 == 0; fx = ((xx + ((yy - int(y - h)) // 8 % 2) * 7) % 14 == 0); img[m & (fy | fx)] = K['tij2']; C.poli(img, [(x - w - 8 * s, y - h), (x, y - h - 32 * s), (x + w + 8 * s, y - h)], K['tij0'], K['ink'])
    for q in (-24, 12): rect(img, x + q * s, y - 44 * s, 14 * s, 16 * s, K['ink']); rect(img, x + q * s + 1, y - 44 * s + 1, 14 * s - 2, 16 * s - 2, K['jan'])
    rect(img, x - 8 * s, y - 28 * s, 16 * s, 28 * s, K['ink']); rect(img, x - 7 * s, y - 27 * s, 14 * s, 27 * s, K['cas']); return (x - w - 8 * s, y - h - 32 * s, x + w + 8 * s, y)
def cao(img, x, y, s, t, tchau=False):
    disc(img, x, y, 8 * s + 1, K['ink']); disc(img, x, y, 8 * s, K['cao']); [C.poli(img, [(x + q * 5 * s, y - 7 * s), (x + q * 11 * s, y - 3 * s), (x + q * 9 * s, y + 5 * s)], K['cao0'], K['ink']) for q in (-1, 1)]; disc(img, x, y + 3 * s, 4.4 * s, K['cao2']); rect(img, x - 1.5 * s, y + s, 3 * s, 2 * s, K['ink']); [rect(img, x + q * s, y - 3 * s, 2 * s, 2 * s, K['ink']) for q in (-4, 2)]
    if tchau: a = .5 * math.sin(t * 14); X, Y = x + 16 * s + 4 * math.sin(a), y - 9 * s; line(img, x + 8 * s, y + 6 * s, X, Y, K['ink'], int(6 * s)); line(img, x + 8 * s, y + 6 * s, X, Y, K['cao'], int(4 * s)); disc(img, X, Y, 3 * s, K['cao2'], K['ink'])
def casinha(img, x, y, s=1., t=0, dog=True, tchau=False):
    """casinha de cachorro; y = base"""
    rect(img, x - 22 * s, y - 26 * s, 44 * s, 26 * s, K['ink']); rect(img, x - 21 * s, y - 25 * s, 42 * s, 25 * s, K['bat']); C.poli(img, [(x - 28 * s, y - 24 * s), (x, y - 44 * s), (x + 28 * s, y - 24 * s)], K['tel'], K['ink']); disc(img, x, y - 13 * s, 10 * s, K['ink']); rect(img, x - 10 * s, y - 13 * s, 20 * s, 13 * s, K['ink'])
    if dog: cao(img, x, y - 11 * s, .85 * s, t, tchau)
    return (x - 28 * s, y - 44 * s, x + 30 * s, y)
def cilindro(img, x, y, s=1.): rect(img, x - 12 * s, y - 62 * s, 24 * s, 62 * s, K['ink']); disc(img, x, y - 62 * s, 12 * s, K['ink']); disc(img, x, y - 62 * s, 11 * s, K['cil']); rect(img, x - 11 * s, y - 62 * s, 22 * s, 61 * s, K['cil']); rect(img, x - 8 * s, y - 62 * s, 4 * s, 58 * s, K['cil2']); rect(img, x - 4 * s, y - 80 * s, 8 * s, 9 * s, K['ink']); draw_text(img, 'HE', int(x - tw('HE', 2) // 2), int(y - 36 * s), K['white'], 2); return (x - 13 * s, y - 80 * s, x + 13 * s, y)
def peso(img, x, y, txt, s=1.): C.poli(img, [(x - 16 * s, y), (x - 12 * s, y - 24 * s), (x + 12 * s, y - 24 * s), (x + 16 * s, y)], K['cz0'], K['ink']); rect(img, x - 4 * s, y - 29 * s, 8 * s, 6 * s, K['ink']); draw_text(img, txt, int(x - tw(txt, 2) // 2), int(y - 18 * s), K['white'], 2); return (x - 16 * s, y - 30 * s, x + 16 * s, y)
def clipe(img, x, y, s=1.): [line(img, x + a * s, y + b * s, x + c * s, y + d * s, K['pred0'], max(2, int(2 * s))) for a, b, c, d in ((-5, 0, -5, 20), (-5, 20, 5, 20), (5, 20, 5, -3), (5, -3, -2, -3), (-2, -3, -2, 15), (-2, 15, 2, 15), (2, 15, 2, 2))]; return (x - 7 * s, y - 5 * s, x + 7 * s, y + 22 * s)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bg = lambda k: BG[k].copy()
    def remo(img, p, x, yaw=None): r = C.putc(img, p, x, GROUND, R, yaw=yaw, build=EXP); s.add(r[1]); return r[0]
    def voando(img, y, t_, n=60, rr=8, cx=128, cor=None, sc=1.):
        b = 2.5 * math.sin(t_ * 2.2); s.add(cacho(img, cx, y - 108 * sc + b * .6, 62 * sc, 44 * sc, n, rr, cx, y - 62 * sc + b, t_, cor)); s.add(casa(img, cx, y + b, sc))
    def inicio(img, tt): nuvens(img, 60 + tt * 26); voando(img, 328 - tt * 3, tt)
    if cena == 'gancho':
        tQ = g('Quantos') - .1; tJ = g('Já') - .1; tR = g('Remo') - .15; u = g('Uót') - .2; s.humor = 'wow'
        if t < tQ: img = bg('ceu'); inicio(img, t)
        elif t < tJ: img = bg('quintal'); s.add(casa(img, 172, GROUND, 1.1)); J = remo(img, breathe(P(armL=(2.3, .2, .3), armR=(.2, .3, .4)), t), 70); h = J['wrL']; line(img, h[0], h[1], h[0] + 4, h[1] - 28, K['fio'], 1); balao(img, h[0] + 4 + 2 * math.sin(t * 3), h[1] - 46, 14, 'b1'); s.add((h[0] - 12, h[1] - 64, h[0] + 20, h[1])); t > g('casa', 1) - .3 and s.add(panel(img, '???', 154, 204, K['white'])); s.humor = 'squint'
        elif t < tR:
            img = bg('ceu'); q = t - tJ; nuvens(img, q * 90); voando(img, 330 - 6 * q, t, 40, 8.5, 128, 'br'); t > g('três') - .15 and s.add(panel(img, '3.000 M', 22, 306, acc))
        else: img = bg('quintal'); s.add(casinha(img, 178, GROUND, 1.2, t)); J = remo(img, C.waving(t) if t < u else C.apontar(t, u), 86); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'feito':
        tT = a_('trezentos') - .1; tc = a_('cinco') - .2; tE = a_('subiu') - .3; th = a_('ficou') - .1
        if t < tE:
            img = bg('des'); q = cl((t - tT) / 1.) if t > tT else 0; n = int(40 * q); b = 0
            if n: s.add(cacho(img, 150, 212, 64, 42, 40, 8.5 * eout(q), 150, GROUND - 62, t, 'br'))
            s.add(casa(img, 150, GROUND, 1.)); remo(img, C.apontar(t, S['feito']), 44)
            if q > 0 and t < tc: s.add(panel(img, str(int(300 * q)), 26, 206, acc)); s.humor = 'wow'
            if t > tc: line(img, 122, 326, 178, 326, K['ink'], 4); line(img, 122, 326, 178, 326, acc, 2); s.add(panel(img, '5 M', 24, 206, acc))
        elif t < th: img = bg('des') if t < tE + 1. else bg('ceu'); u = t - tE; nuvens(img, (u - 1) * 120) if u > 1 else None; voando(img, GROUND - 40 * cl(u) ** 2 if u < 1 else 326, t, 40, 8.5, 128, 'br'); s.humor = 'wow'; t > a_('três') - .15 and s.add(panel(img, '3.000 M', 22, 306, acc))
        else: img = bg('ceu'); nuvens(img, 200 + t * 12); voando(img, 322, t, 40, 7, 92, 'br', .85); s.add(C.relogio(img, 204, 262, 30, (t - th) * 4.2, K['vm'])); s.add(panel(img, '1 HORA', 166, 306, acc)); s.humor = 'wow'
    elif cena == 'balao':
        tC = b_('Cada') - .1; tJ = b_('Juntos') - .1; tE = b_('casinha') - .3
        if t < tC: img = bg('quintal'); [balao(img, 150 + j * 26, 232 + 3 * math.sin(t * 3 + j), 12, CORB[j], 50) for j in range(3)]; s.add((134, 214, 218, 300)); remo(img, C.apontar(t, S['balao']), 72); t > b_('festa') - .3 and s.add(C.xis(img, 176, 262, 26))
        elif t < tJ:
            img = bg('des'); balao(img, 128, 252 + 2 * math.sin(t * 2), 62, 'br'); s.add((64, 176, 192, 336)); rect(img, 204, GROUND - 76, 34, 76, K['ink']); rect(img, 206, GROUND - 74, 30, 74, K['cas']); rect(img, 210, GROUND - 68, 22, 26, K['bat']); disc(img, 231, GROUND - 36, 2, K['b2']); s.add((204, GROUND - 76, 238, GROUND)); s.humor = 'wow'; remo(img, C.apontar(t, tC), 34)
            if t > b_('2,4 M') - .15: s.add(panel(img, '2,4 M', 100, 230, K['ink'] if False else acc))
        elif t < tE:
            img = bg('des'); q = eout(cl((t - tJ) / .8)); s.humor = 'wow'; s.add(cacho(img, 82, 226, 54 * q + 1, 60 * q + 1, 60, 8.5, 82, 316, t, 'br')); s.add(casa(img, 82, GROUND, .42))
            if t > b_('altura') - .2:
                h = 172 * eout(cl((t - b_('altura') + .2) / .5)); rect(img, 168, GROUND - h, 52, h, K['ink']); rect(img, 169, GROUND - h + 1, 50, h - 1, K['pred'])
                for j in range(10):
                    y = GROUND - 17 * j - 14
                    if y > GROUND - h + 2: rect(img, 169, y + 13, 50, 1, K['pred0']); [rect(img, 174 + w * 12, y, 7, 9, K['jan'] if (j + w) % 3 else K['pred0']) for w in range(4)]
                s.add((168, GROUND - h, 220, GROUND))
        else: img = bg('lab'); s.add(casa(img, 150, 306 + 3 * math.sin(t * 2.5), 1.5)); s.add(panel(img, 'BEM LEVE', 106, 320, acc)); remo(img, C.apontar(t, tE), 52)
    elif cena == 'helio':
        tU = h_('Um') - .1; tC = h_('Cada') - .1; tT = h_('Trezentos') - .1; img = bg('lab')
        if t < tU: s.add(cilindro(img, 176, GROUND, 1.5)); remo(img, pose_for('shrug', t - S['helio'], t), 80); s.humor = 'squint'
        elif t < tC:
            y = 232 - 10 * eout(cl((t - h_('levanta') + .1) / .8)) if t > h_('levanta') - .1 else 232; y += 2 * math.sin(t * 3); s.humor = 'wow'; balao(img, 92, y, 26, 'b2'); draw_text(img, '1 L', 92 - tw('1 L', 2) // 2, int(y - 6), K['ink'], 2); line(img, 92, y + 34, 92, y + 56, K['fio'], 1); s.add((64, y - 32, 120, y + 60)); s.add(clipe(img, 92, y + 58, 1.3)); t > h_('grama') - .15 and s.add(panel(img, '1 GRAMA', 134, 232, acc)); t > h_('clipe') - .15 and s.add(panel(img, '1 CLIPE', 134, 262, K['white']))
        elif t < tT: y = 216 + 2 * math.sin(t * 2); balao(img, 110, y, 48, 'br'); s.add((60, y - 58, 160, y + 60)); line(img, 110, y + 60, 110, y + 82, K['fio'], 1); peso(img, 110, y + 112, '7', 1.2); s.add(panel(img, '7 QUILOS', 148, 296, acc)) if t > h_('sete') - .2 else None; s.humor = 'wow'
        else:
            img = bg('ceu'); voando(img, 330, t, 40, 7.5, 80, 'br', .92); s.humor = 'wow'; s.add(panel(img, '300 X 7', 154, 206, K['white']))
            if t > h_('duas') - .2: s.add(panel(img, '= 2 T', 160, 234, acc)); C.seta(img, 188, 324, 188, 270, K['vd'], 5); s.tremer = 3 if t < h_('duas') + .1 else 0
    elif cena == 'festa':
        tC = f_('Cada') - .1; tP = f_('Pra') - .1; tE = f_('sua') - .3; tO = f_('O') - .1
        if t < tC: img = bg('quintal'); [balao(img, 140 + j * 30, 236 + 4 * math.sin(t * 3 + j), 13, CORB[j + 1], 60) for j in range(3)]; s.add((126, 218, 216, 316)); remo(img, C.apontar(t, S['festa']), 70)
        elif t < tP: img = bg('lab'); y = 240 + 3 * math.sin(t * 3); balao(img, 92, y, 24, 'b5'); line(img, 92, y + 30, 92, y + 48, K['fio'], 1); [clipe(img, 76 + j * 16, y + 52, 1.) for j in range(3)]; s.add((64, y - 30, 120, y + 72)); t > f_('catorze') - .15 and s.add(panel(img, '14 GRAMAS', 136, 246, acc)); s.humor = 'ok'
        elif t < tE:
            img = bg('ceu'); q = cl((t - tP) / 2.); n = int(330 * q ** 1.5); s.humor = 'wow'; [balao(img, (j * 97.3) % 262 - 2, 340 - ((j * 61.8) % 190), 6, CORB[j % 5]) for j in range(n)]; s.add(casa(img, 128, 336, .8)); c_ = f'{int(150 * cl((t - f_("cento") + .2) / .8))}.000' if t > f_('cento') - .2 else None
            if c_: w = tw(c_, 4); rect(img, 128 - w // 2 - 6, 216, w + 12, 40, K['ink']); draw_text(img, c_, 128 - w // 2, 222, acc, 4); s.add((128 - w // 2 - 6, 216, 128 + w // 2 + 6, 256)); s.tremer = 2 if t < f_('cento') + .7 else 0
        else:
            img = bg('quintal'); u = t - f_('Pesa') + .1; k = 6 * eout(cl(u / .3)) if u > 0 else 0; s.add(cacho(img, 160, 196, 52, 34, 26, 8, 160, GROUND - 100 + k, t)); s.add(tijolo(img, 160, GROUND + k, 1.05)); rect(img, 100, GROUND, 120, k + 1, K['gra']); u > 0 and [line(img, 160 + q, GROUND + 3, 160 + q * 1.3, GROUND + 9, K['ink'], 2) for q in (-46, -20, 22, 48)]; remo(img, pose_for('pull' if False else 'lookup', t - tE, t) if t < tO else pose_for('shrug', t - tO, t), 56); s.humor = 'wow'; s.tremer = 3 if 0 < u < .3 else 0
            if t > f_('praticamente') - .15: s.add(C.carimbo(img, 'NÃO SOBE', 160, 296, 2)); s.tremer = 3 if t < f_('praticamente') + .1 else 0
    elif cena == 'placar':
        img = bg('quintal'); tP = n_('parte'); hot = t < tP + .75; tb = n_('Casinha') - .1; tt = n_('sua') - .1; remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tt, t) if t > tt else C.waving(t) if t > tb else pose_for('recoil', t - tP, t), 36)
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 128, 236 if hot else lerp(236, 164, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: y = 276 - 6 * eout(cl(t - tb)); s.add(cacho(img, 98, y - 58, 26, 18, 16, 5.5, 98, y - 28, t)); s.add(casa(img, 98, y, .5)); s.add(C.ok(img, 98, 312))
        if t > tt: s.add(tijolo(img, 190, 276, .72)); s.add(C.xis(img, 190, 312))
    elif t >= D - LOOPEND: img = bg('ceu'); inicio(img, ta)
    else:
        ts = l_('subiu') - .2; tC = l_('Com') - .1; tE = l_('você') - .2; c = l_('Comenta')
        if t < tC:
            img = bg('quintal'); u = t - ts; am = t > l_('Amarrou') - .1; s.add(casa(img, 178, GROUND, 1.05)); y = GROUND - (0 if u < 0 else 74 * ease(cl(u / 1.8)))
            if am: s.add(cacho(img, 178, 208, 36, 26, 22, 7, 178, GROUND - 68, t)); s.add(cacho(img, 104, y - 84, 26, 20, 14, 7, 104, y - 38, t))
            s.add(casinha(img, 104, y, .85, t, True)); remo(img, C.apontar(t, l_('Amarrou') - .1) if am and u < 0 else pose_for('lookup', u, t) if u > 0 else C.waving(t), 40); s.humor = 'wow' if u > 0 else 'ok'
        elif t < tE: img = bg('ceu'); nuvens(img, (t - tC) * 60); y = 322 + 3 * math.sin(t * 2.4); s.add(cacho(img, 128, y - 122, 58, 34, 34, 9, 128, y - 74, t)); s.add(casinha(img, 128, y, 1.7, t, True, t > l_('dando') - .3)); s.humor = 'wow'; t > l_('tchau') - .1 and s.add(panel(img, 'TCHAU!', 184, 268, acc))
        else:
            img = bg('quintal'); s.humor = 'wow'; remo(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, 0. if t >= c else None); u = t - tE
            if u > .4: y = 306 + 3 * math.sin(t * 2); s.add(cacho(img, 54, y - 78, 28, 22, 14, 7, 54, y - 30, t)); [rect(img, 54 + a_1, y + b1, w1, h1, K[c1]) for a_1, b1, w1, h1, c1 in ((-33, -29, 66, 30, 'ink'), (-31, -27, 62, 16, 'sofa'), (-31, -14, 62, 13, 'sofa2'), (-31, -20, 9, 19, 'sofa'), (22, -20, 9, 19, 'sofa'))]; s.add((21, y - 30, 87, y + 2))
            if u > .9: y = 312 + 3 * math.sin(t * 2 + 1); s.add(cacho(img, 200, y - 104, 28, 22, 14, 7, 200, y - 58, t)); rect(img, 183, y - 59, 34, 60, K['ink']); rect(img, 185, y - 57, 30, 18, K['gel']); rect(img, 185, y - 37, 30, 36, K['gel']); rect(img, 188, y - 52, 3, 9, K['gel2']); rect(img, 188, y - 32, 3, 14, K['gel2']); s.add((183, y - 59, 217, y))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
