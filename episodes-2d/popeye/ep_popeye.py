"""Popeye: espinafre dá força? Obra citada no nome; lata, roupa e cenários de desenho nosso."""
from objetos import *
C.cores({**OBJ, **dict(lata='#a8b4c0', lata2='#dce4ec', lata0='#6c7888', rot='#3c8c4c', rot2='#6cbc64', rot3='#b0e08c', fo='#2c7038', cais='#9c7048', cais2='#c49468', cais0='#6c4a30', ag='#3478b0', ag2='#5c9ccc', ag3='#94c8e8', aco='#4c5464', aco2='#8c98a8', gin='#d8c0b0', gin2='#c0a498', pis='#4c4450', pis2='#6c6474', cap='#f4f4f0', bal='#5c84b0', bal2='#8cb0d4', lou='#24503e', lou2='#3c6c54', mad='#b88450', fer='#7c8494', fer2='#b4bcc8', azj='#c8e0e4', azj2='#a8c8d0', prt='#b87444', prt2='#d89460', pap='#f4ecd8')})
C.material('mar1', ['#1c3c70', '#2c60a8', '#5c90d0', '#a0c8f0']); C.material('branco1', ['#8c98a8', '#bcc8d4', '#e4ecf2', '#ffffff']); MAR = C.variante('marujo', {'preto2': 'branco1', 'preto': 'mar1'})
C.material('jaleco', ['#9ab0b8', '#c4d6da', '#e4f0f2', '#ffffff']); C.material('grisalho', ['#6a7280', '#9aa4b2', '#c8d0da', '#f0f4f8']); FIS = C.variante('cientista', {'preto2': 'jaleco', 'cabelo': 'grisalho', 'barba': 'grisalho'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, t_, b_, d_, f_, n_, l_ = [_w(k) for k in ('gancho', 'teste', 'proibir', 'dose', 'ferro', 'placar', 'loop')]
ACCS = dict(hook='#8ce070', ch1='#7cd8ff', ch2='#ff7a6a', ch3='#ffd34d', ch4='#d0a0ff', score='#ffd34d', joke='#8ce070')
CH = dict(gancho='hook', teste='ch1', proibir='ch2', dose='ch3', ferro='ch4', placar='score', loop='joke')
SEALS = {S['teste']: '1 O TESTE', S['proibir']: '2 O AVISO', S['dose']: '3 A DOSE', S['ferro']: '4 O FERRO'}; SD = N.SEAL_DUR; T1, T2 = 'POPEYE', 'DÁ FORÇA MESMO?'
LAB = [(0, g('Cientistas') - .1, T1, T2, 'white'), (g('Cientistas') - .1, g('Remo') - .2, 'O TESTE REAL', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['teste'], 'MEDIDOR: WATT', None, 'acc'),
       (S['teste'] + SD, t_('Uns') - .1, '10 SEMANAS', None, 'white'), (t_('Uns') - .1, t_('Quem') - .1, 'QUAL É A FALSA?', None, 'acc'), (t_('Quem') - .1, S['proibir'], 'O RESULTADO', None, 'white'),
       (S['proibir'] + SD, S['dose'], 'ISSO É DOPING?', None, 'acc'),
       (S['dose'] + SD, d_('E') - .1 if d_('E') > d_('dia') else d_('são') - .3, 'QUANTO COMER?', None, 'acc'), (d_('E') - .1 if d_('E') > d_('dia') else d_('são') - .3, S['ferro'], 'NÃO É NA HORA', None, 'white'),
       (S['ferro'] + SD, f_('Só') - .1, 'A VÍRGULA ERRADA', None, 'white'), (f_('Só') - .1, S['placar'], 'MITO DO MITO', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('força') - .2, 'TESTE REAL', None, 'white'), (l_('força') - .2, l_('você') - .2, 'DEU RUIM!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .8), (g('mesmo'), .4), (g('proibir'), .7), (t_('músculo'), .8), (d_('quatro'), .3), (f_('nunca'), .3), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('forte'), g('proibir'), g('Uót'), t_('músculo'), b_('doping'), d_('quatro'), d_('dez'), f_('nunca'), n_('parte'), l_('banheiro'), l_('Comenta')]

def cais():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[226:] = K['dia2']; [disc(im, x, y, r, K['nuv']) for x, y, r in ((160, 190, 8), (174, 186, 12), (190, 191, 8))]; im[272:] = K['ag']; im[272:275] = K['ag3']; [rect(im, (j * 47) % 250, 282 + (j * 13) % 44, 16, 2, K['ag2']) for j in range(12)]
    im[GROUND - 12:] = K['cais']; im[GROUND - 12:GROUND - 9] = K['cais2']; [rect(im, x, GROUND - 12, 2, 160, K['cais0']) for x in range(20, AW, 36)]; return im
def ginasio():
    im = C.novo_fundo('#3c2c38'); im[140:] = K['gin']; [rect(im, x, 164, 62, 70, K['ink']) or rect(im, x + 2, 166, 58, 66, K['azj']) for x in (16, 98, 180)]; [line(im, x + 14, 226, x + 40, 172, K['white'], 3) for x in (16, 98, 180)]; im[262:GROUND] = K['gin2']; im[GROUND:] = K['pis']; im[GROUND:GROUND + 4] = K['pis2']; return im
def banheiro():
    im = C.novo_fundo('#24383e'); im[140:] = K['azj']; im[(yy > 140) & (yy < GROUND) & ((yy % 18 == 0) | (xx % 18 == 0))] = K['azj2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
BG = dict(cais=cais(), gin=ginasio(), lab=lab(), wc=banheiro())
def folha(img, x, y, s=1., a=0.):
    q = lambda u, v: (x + (u * math.cos(a) - v * math.sin(a)) * s, y + (u * math.sin(a) + v * math.cos(a)) * s)
    C.poli(img, [q(0, 9), q(-7, 3), q(-8, -4), q(-3, -11), q(0, -14), q(3, -11), q(8, -4), q(7, 3)], K['rot'], K['ink']); C.poli(img, [q(0, 6), q(0, -12), q(-3, -9), q(-6, -3), q(-5, 2)], K['rot2']); line(img, *q(0, 14), *q(0, -9), K['rot3'], max(1, int(1.4 * s)))
def lata(img, x, y, s=1., aberta=False, t=0):
    """lata nossa: rótulo verde com folha; x,y = centro da base"""
    w, h = 15 * s, 38 * s
    if aberta: [folha(img, x + q * s, y - h - 5 * s, .75 * s, q * .06) for q in (-9, 9, 0)]
    rect(img, x - w - 1, y - h - 1, 2 * w + 2, h + 2, K['ink']); rect(img, x - w, y - h, 2 * w, h, K['lata']); rect(img, x - w, y - h, 4 * s, h, K['lata2']); rect(img, x + w - 4 * s, y - h, 4 * s, h, K['lata0']); rect(img, x - w, y - h + 6 * s, 2 * w, h - 12 * s, K['rot']); rect(img, x - w, y - h + 6 * s, 4 * s, h - 12 * s, K['rot2']); disc(img, x, y - h / 2, 9 * s, K['pap']); folha(img, x, y - h / 2 + s, .5 * s)
    if not aberta: rect(img, x - w - 1, y - h - 3 * s, 2 * w + 2, 3 * s, K['ink']); rect(img, x - w, y - h - 2 * s, 2 * w, 2 * s, K['lata2'])
    return (x - w - 2, y - h - (22 * s if aberta else 4 * s), x + w + 2, y)
def halter(img, x, y, L=46, r=17, col='aco'):
    line(img, x - L, y, x + L, y, K['ink'], 5); line(img, x - L, y, x + L, y, K['aco2'], 3)
    for sg in (-1, 1): rect(img, x + sg * L - 5, y - r - 1, 11, 2 * r + 2, K['ink']); rect(img, x + sg * L - 4, y - r, 9, 2 * r, K[col]); rect(img, x + sg * L - 4, y - r, 3, 2 * r, K['aco2']); rect(img, x + sg * (L - 9) - 3, y - r * .7, 7, r * 1.4, K['ink']); rect(img, x + sg * (L - 9) - 2, y - r * .7 + 1, 5, r * 1.4 - 2, K[col])
    return (x - L - 6, y - r - 1, x + L + 6, y + r + 1)
UP = P(armL=(2.75, .3, .15), armR=(2.75, .3, .15)); MEIO = P(armL=(1.9, .4, 1.5), armR=(1.9, .4, 1.5), legL=(.15, .15, .3), legR=(-.05, .15, .3))
def capsula(img, x, y, s, a, c1, c2):
    """cápsula redonda de duas cores"""
    ux, uy = math.cos(a), math.sin(a); u = (xx - x) * ux + (yy - y) * uy; v = -(xx - x) * uy + (yy - y) * ux; d = np.hypot(np.maximum(np.abs(u) - 15 * s, 0), v); ok_ = yy >= 140; img[(d < 10 * s + 1.4) & ok_] = K['ink']; m = (d < 10 * s) & ok_; img[m] = c2; img[m & (u < 0)] = c1; img[m & (v > 5.5 * s)] = (img[m & (v > 5.5 * s)] * .82).astype(np.uint8); img[m & (np.abs(v + 5 * s) < max(.8, 1.3 * s)) & (np.abs(u) < 14 * s)] = K['white']; img[m & (np.abs(u) < .8)] = K['ink']
    return (x - 27 * s, y - 22 * s, x + 27 * s, y + 22 * s)
def balde(img, x, y, s=1.):
    [folha(img, x + q * s, y - (34 + w) * s, .8 * s, q * .05) for q, w in ((-15, 1), (15, 1), (-7, 9), (8, 9), (0, 15), (0, 2))]; C.poli(img, [(x - 21 * s, y - 32 * s), (x + 21 * s, y - 32 * s), (x + 15 * s, y), (x - 15 * s, y)], K['bal'], K['ink']); C.poli(img, [(x - 18 * s, y - 29 * s), (x - 9 * s, y - 29 * s), (x - 7 * s, y - 2), (x - 13 * s, y - 2)], K['bal2']); return (x - 24 * s, y - 62 * s, x + 24 * s, y)
def monte(img, cx, base, n, lar=9, dx=15, dy=12):
    k = 0; y = base - 8
    while k < n and lar > 0:
        for j in range(lar):
            if k < n: folha(img, cx + (j - (lar - 1) / 2) * dx, y, 1., ((k * 37) % 13 - 6) * .14); k += 1
        lar -= 1; y -= dy
    return (cx - 76, y, cx + 76, base) if n else None
def pessoa(img, x, y, c): disc(img, x, y - 14, 4.5, K['ink']); disc(img, x, y - 14, 3.5, K['gin']); rect(img, x - 5, y - 10, 10, 12, K['ink']); rect(img, x - 4, y - 9, 8, 10, c)
def lista(img, x, y, folha_on, u=1.):
    rect(img, x, y, 112, 140, K['ink']); rect(img, x + 2, y + 2, 108, 136, K['mad']); rect(img, x + 7, y + 12, 98, 122, K['pap']); rect(img, x + 38, y - 5, 36, 13, K['ink']); rect(img, x + 39, y - 4, 34, 11, K['lata']); draw_text(img, 'DOPING', x + 56 - tw('DOPING', 2) // 2, y + 18, K['vm'], 2)
    for j in range(3): yb = y + 42 + j * 18; capsula(img, x + 22, yb + 4, .32, .4, K['vm'], K['white']); rect(img, x + 38, yb + 2, (54, 44, 50)[j], 4, K['ink'])
    if folha_on: folha(img, x + 22, y + 106, 1.1 + .6 * (1 - u)); rect(img, x + 38, y + 104, 54 * u, 5, K['rot'])
    return (x, y - 5, x + 112, y + 140)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bg = lambda k: BG[k].copy()
    def remo(img, p, x, b=C.remo, yaw=None): r = C.putc(img, p, x, GROUND, R, yaw=yaw, build=b); s.add(r[1]); return r[0]
    def levanta(img, x, b, u, L=46, r=17, per=1.3):
        q = .5 - .5 * math.cos(max(0, u) * 6.283 / per); p = keyp([(0, MEIO), (1, UP)], q); J = C.putc(img, p, x, GROUND, R, build=b)[0]; m = ((J['wrL'][0] + J['wrR'][0]) / 2, (J['wrL'][1] + J['wrR'][1]) / 2 - 3); s.add(halter(img, *m, L, r)); s.add((x - 14, m[1], x + 14, GROUND))
    def inicio(img, tt):
        J = remo(img, breathe(P(armL=(2.6, .15, .1), armR=(.5, .5, 1.6)), tt), 92, MAR); h = J['wrL']; s.add(lata(img, h[0] + 5, h[1] + 4, 1.25, True))
        for j in range(5): q = (tt * .8 + j * .2) % 1; folha(img, h[0] + 26 + 60 * q + j * 5, h[1] - 40 - 46 * math.sin(q * 3.1) + 70 * q, .7, tt * 3 + j)
    if cena == 'gancho':
        tf = g('fica') - .1; tE = g('Espinafre') - .1; tC = g('Cientistas') - .1; tp = g('pediram') - .1; tR = g('Remo') - .15; u = g('Uót') - .2; s.humor = 'wow'
        if t < tf: img = bg('cais'); inicio(img, t)
        elif t < tE: img = bg('cais'); levanta(img, 128, MAR, (t - tf) * .8, 76, 34, 1.7); s.add(panel(img, 'FORTE!', 30, 164, acc)) if t > g('forte') else None; s.tremer = 3 if 0 < t - g('forte') < .3 else 0
        elif t < tC: img = bg('cais'); s.add(lata(img, 128, 326, 3.1, False)); s.add(panel(img, '???', 184, 240, K['white'])); s.humor = 'squint'
        elif t < tp: img = bg('lab'); s.add(capsula(img, 166, 236 + 3 * math.sin(t * 4), 1.7, -.5, K['rot2'], K['cap'])); remo(img, C.apontar(t, tC), 66, FIS)
        elif t < tR:
            img = bg('lab'); s.add(lata(img, 128, 312, 2.4, False)); q = eout(cl((t - g('proibir') + .2) / .25)) if t > g('proibir') - .2 else 0
            if q: r = 74 + 40 * (1 - q); dd = np.hypot(xx - 128, yy - 264); an = np.abs((xx - 128) - (yy - 264)) < 11; v = (yy > 142) & (yy < 344); img[((np.abs(dd - r) < 9) | (an & (dd < r))) & v] = K['ink']; img[((np.abs(dd - r) < 6.5) | ((np.abs((xx - 128) - (yy - 264)) < 8) & (dd < r))) & v] = K['vm']; s.add((54, 190, 202, 338)); s.tremer = 4 if t < g('proibir') + .15 else 0
        else: img = bg('gin'); s.add(lata(img, 178, GROUND, 1.5, True)); remo(img, C.waving(t) if t < u else C.apontar(t, u), 92, MAR); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'teste':
        tQ = t_('Quarenta') - .1; tm = t_('maioria') - .1; tU = t_('Uns') - .1; tO = t_('Outros') - .1; tW = t_('Quem') - .1
        if t < tQ: img = bg('gin'); s.add(panel(img, '2019', 160, 244, acc)); remo(img, C.apontar(t, S['teste']), 84, FIS)
        elif t < tm: img = bg('gin'); n = 46 * cl((t - tQ) / 1.); grade(img, 34, 216, 12, 4, 17, 32, n, lambda x, y: pessoa(img, x, y, K[('mar', 'rot', 'vm', 'am2')[(x + y) % 4]])); s.add((26, 196, 228, 316)); s.humor = 'wow'; s.add(panel(img, '46 HOMENS', 72, 162, acc))
        elif t < tU: img = bg('gin'); levanta(img, 128, C.remo, t - tm, 60, 22); s.add(panel(img, '10 SEMANAS', 20, 164, acc)) if t > t_('dez') - .1 else None
        elif t < tW:
            img = bg('lab'); s.add(capsula(img, 74, 236 + 2 * math.sin(t * 4), 1.7, -.5, K['rot2'], K['cap'])); folha(img, 74, 296, 1.5); s.add((58, 272, 90, 320))
            if t > tO: s.add(capsula(img, 184, 236 + 2 * math.sin(t * 4 + 1), 1.7, -.5, K['cz2'], K['cap'])); s.add(panel(img, 'FALSA', 152, 288, K['vm2'])); s.humor = 'squint'
        else:
            img = bg('lab'); s.humor = 'wow'
            for j, (w, n, a) in enumerate((('músculo', 'MÚSCULO', .5), ('força', 'FORÇA', .5))):
                x = 24 + j * 112; u = t - t_(w) + .2; k = eout(cl(u / .6)) if u > 0 else 0; s.add(panel(img, n, x, 314, K['white'])); H = 130; h0, h1 = H * a * eout(cl((t - tW) / .5)), H * lerp(a, .92, k) * eout(cl((t - tW) / .5)); s.add(barra(img, x + 6, 304 - h0, 30, h0, K['cz2'])); s.add(barra(img, x + 48, 304 - h1, 30, h1, K['rot2'])); folha(img, x + 63, 304 - h1 - 16, .9) if j == 0 or True else None
                if k and u < .3: s.tremer = 2
    elif cena == 'proibir':
        ta_ = b_('aviso') - .2; tl = b_('lista') - .2; tm = b_('mesma') - .2
        if t < ta_: img = bg('lab'); s.add(capsula(img, 172, 226, 1.4, -.5, K['rot2'], K['cap'])); remo(img, pose_for('hop' if t < S['proibir'] + 1.4 else 'idle', t - S['proibir'], t), 78, FIS); s.add(C.ok(img, 172, 282)); s.humor = 'ok'
        elif t < tl: img = bg('lab'); remo(img, C.apontar(t, ta_), 70, FIS); q = 1 + .08 * math.sin(t * 14); C.poli(img, [(160, 214 - 30 * q), (160 + 34 * q, 214 + 30 * q), (160 - 34 * q, 214 + 30 * q)], K['am2'], K['ink']); rect(img, 157, 204, 7, 20, K['ink']); rect(img, 157, 230, 7, 7, K['ink']); s.add((122, 182, 198, 248)); s.humor = 'wow'
        else: img = bg('lab'); on = t > b_('doping') - .25; s.add(lista(img, 106, 176, on, eout(cl((t - b_('doping') + .25) / .4)))); remo(img, C.apontar(t, tl), 54, FIS); s.humor = 'wow'; s.tremer = 3 if on and t < b_('doping') + .1 else 0; s.pun = (166, 268) if b_('doping') + .1 < t < b_('doping') + .85 else None
    elif cena == 'dose':
        tC = d_('Calma') - .1; tq = d_('até') - .15; tb = d_('balde') - .3; tE = d_('hora') - .8
        if t < tC: img = bg('cais'); J = remo(img, breathe(P(armL=(1.5, .1, .5), armR=(.3, .3, .4)), t), 100, MAR); h = J['wrL']; s.add(lata(img, h[0] + 12, h[1] + 14, .9, t > d_('abrir')))
        elif t < tq: img = bg('lab'); s.add(lata(img, 170, GROUND, 1.5, False)); remo(img, C.apontar(t, tC), 74, FIS); s.add(C.xis(img, 170, 252, 12)) if t < d_('Calma') + 1.2 else s.add(panel(img, 'A DOSE?', 138, 240, K['white']))
        elif t < tb:
            img = bg('lab'); q = cl((t - tq) / 1.); s.add(monte(img, 158, GROUND, int(45 * q))); s.add(lata(img, 42, GROUND, 1., False)); s.humor = 'wow'; s.tremer = 2 if q < 1 else 0; s.add(panel(img, '4 KG POR DIA', 84, 184, acc)) if t > d_('quilos') - .2 else None
        elif t < tE:
            img = bg('lab'); s.humor = 'wow'
            for w, n, x in (('café', 'CAFÉ', 48), ('almoço', 'ALMOÇO', 128), ('janta', 'JANTA', 208)):
                u = t - d_(w) + .25
                if u > 0: y = GROUND - 30 * (1 - eout(cl(u / .25))) - 34; s.add(balde(img, x, y, 1.15)); s.add(panel(img, n, x - tw(n, 2) // 2 - 3, 316, K['white']))
        else:
            img = bg('gin'); levanta(img, 148, MAR, t - tE, 58, 22); td = d_('dez') - .2; n = int(10 * cl((t - td) / .9)) if t > td else 0; [(rect(img, 14 + (j % 2) * 24, 166 + (j // 2) * 24, 21, 21, K['ink']), rect(img, 15 + (j % 2) * 24, 167 + (j // 2) * 24, 19, 19, K['white'] if j >= n else acc), rect(img, 15 + (j % 2) * 24, 167 + (j // 2) * 24, 19, 5, K['vm'])) for j in range(10)]; s.add((14, 166, 60, 284)); s.humor = 'wow'
    elif cena == 'ferro':
        tD = f_('Dizem') - .1; te = f_('errou') - .1; te2 = f_('espinafre') - .2; tS = f_('Só') - .1; tn = f_('nunca') - .1; tO = f_('mito') - .1
        if t < tD: img = bg('lab'); C.poli(img, [(40, 312), (48, 292), (90, 292), (98, 312)], K['fer'], K['ink']); C.poli(img, [(48, 292), (58, 280), (100, 280), (90, 292)], K['fer2'], K['ink']); C.poli(img, [(90, 292), (100, 280), (108, 300), (98, 312)], K['aco'], K['ink']); s.add((40, 276, 106, 312)); draw_text(img, '+', 118, 286, K['ink'], 3); s.add(lata(img, 180, 322, 1.6, True)); s.add(panel(img, 'FERRO', 42, 240, K['white']))
        elif t < te2:
            img = bg('lab'); rect(img, 90, 172, 128, 90, K['ink']); rect(img, 92, 174, 124, 86, K['mad']); rect(img, 97, 179, 114, 76, K['lou']); s.add((90, 172, 218, 262)); err = t > te + .3; tx = '35' if err else '3,5'; draw_text(img, tx, 154 - tw(tx, 5) // 2, 192, K['white'] if not err else acc, 5); draw_text(img, 'FERRO', 154 - tw('FERRO', 2) // 2, 236, K['white'], 2); remo(img, C.apontar(t, tD), 54, FIS); s.humor = 'wow' if err else 'ok'; s.tremer = 2 if err and t < te + .5 else 0
        elif t < tS: img = bg('lab'); q = eout(cl((t - f_('dez') + .3) / .5)) if t > f_('dez') - .3 else 0; s.add(lata(img, 128, 330, 1.3 + 1.9 * q, True if q < .1 else False)); s.humor = 'wow'; s.add(panel(img, '10X MAIS FERRO', 44, 180, acc)) if q > .8 else None
        elif t < tO:
            img = bg('lab'); [(rect(img, x, y, 44, 56, K['ink']), rect(img, x + 1, y + 1, 42, 54, K['pap']), [rect(img, x + 6, y + 8 + j * 8, 30 - (j * 7) % 12, 3, K['cz']) for j in range(5)]) for x, y in ((106, 196), (156, 190), (128, 262), (178, 256))]; s.add((106, 190, 222, 320)); a = t * 1.8; X, Y = 162 + 34 * math.cos(a), 252 + 30 * math.sin(a * 1.3); remo(img, C.apontar(t, tS), 54, FIS)
            if t < tn: line(img, X + 12, Y + 12, X + 28, Y + 28, K['ink'], 7); line(img, X + 12, Y + 12, X + 28, Y + 28, K['mad'], 4); disc(img, X, Y, 18, K['ink']); disc(img, X, Y, 15, K['azj']); disc(img, X - 5, Y - 5, 4, K['white']); s.humor = 'squint'
            else: s.add(C.carimbo(img, 'NÃO EXISTE', 160, 254, 2)); s.humor = 'wow'; s.tremer = 3 if t < tn + .3 else 0
        else:
            img = bg('lab'); s.humor = 'wow'; s.add(C.carimbo(img, 'MITO', 128, 206, 3)); 
            if t > f_('também') - .1: s.add(C.carimbo(img, 'O ERRO TAMBÉM', 128, 280, 2)); s.tremer = 3 if t < f_('também') + .2 else 0
    elif cena == 'placar':
        img = bg('gin'); tP = n_('parte'); hot = t < tP + .75; tb = n_('substância') - .1; tt = n_('latinha') - .1; remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tt, t) if t > tt else C.waving(t) if t > tb else pose_for('recoil', t - tP, t), 40, MAR)
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 128, 236 if hot else lerp(236, 164, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(capsula(img, 128, 228, 1.1, -.5, K['rot2'], K['cap'])); s.add(C.ok(img, 188, 226))
        if t > tt: s.add(lata(img, 128, 326, 1.3, False)); s.add(C.xis(img, 188, 300))
    elif t >= D - LOOPEND: img = bg('cais'); inicio(img, ta)
    else:
        tC = l_('Comeu') - .1; tf = l_('foi') - .2; tE = l_('você') - .2; c = l_('Comenta')
        if t < tf:
            img = bg('cais'); q = cl((t - tC) / 1.5) if t > tC else 0; n = int(45 * (1 - q)); s.add(monte(img, 168, GROUND, n)); s.humor = 'wow' if q else 'ok'
            if 0 < q < 1: remo(img, P(armL=(1.5 + .5 * math.sin(t * 26), .1, 1.2), armR=(1.5 - .5 * math.sin(t * 26), .1, 1.2), chest=(.2, 0, 0)), 56, MAR); [folha(img, lerp(150, 64, (t * 3 + j * .33) % 1), 286 - 26 * math.sin(((t * 3 + j * .33) % 1) * 3.14), .7, t * 5 + j) for j in range(3)]
            else: remo(img, C.waving(t) if not q else C.tremble(pose_for('strain', t - tC - 1.5, t), t), 56 if not q else 90, MAR)
        elif t < tE:
            img = bg('wc'); u = t - tf; tb = .75; x = lerp(30, 176, cl(u / tb)); aberta = u < tb; k = 2 if (not aberta and int(t * 12) % 2) else 0; rect(img, 142 + k, 216, 68, 124, K['ink']); s.humor = 'wow'
            if aberta: rect(img, 146, 220, 60, 120, K['esp0']); remo(img, pose_for('walk', t * 2.2, t * 2.2), x, MAR)
            else: rect(img, 146 + k, 220, 60, 120, K['prt']); rect(img, 146 + k, 220, 60, 4, K['prt2']); rect(img, 154 + k, 232, 44, 40, K['prt2']); rect(img, 154 + k, 284, 44, 44, K['prt2']); disc(img, 198 + k, 280, 3, K['am2'], K['ink']); s.add(panel(img, 'OCUPADO', 132, 188, K['vm2'])); s.tremer = 2 if u < tb + .2 or int(t * 3) % 2 else 0; [folha(img, 130 - 60 * ((t * 1.2 + j * .33) % 1), 330 - 40 * math.sin(3.1 * ((t * 1.2 + j * .33) % 1)), .6, t * 4 + j) for j in range(3)]
            s.add((142, 216, 212, 340)) if not aberta else None
        else:
            img = bg('cais'); s.humor = 'wow'; remo(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, MAR, 0. if t >= c else None)
            if t > l_('come') - .15: s.add(balde(img, 56, 312, 1.3)); s.add(panel(img, 'COMO', 32, 208, K['vd']))
            if t > l_('passa') - .15: s.add(lata(img, 204, 314, 1.5, False)); s.add(C.xis(img, 204, 286, 12)); s.add(panel(img, 'LONGE!', 166, 220, K['vm2']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
