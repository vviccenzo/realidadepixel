"""Perdido em Marte: dá pra viver de batata? Obra citada no nome; traje, estufa e batatas de desenho nosso."""
from objetos import *
C.cores({**OBJ, **dict(ma='#c86440', ma2='#e08858', ma3='#f0a878', ma1='#a04c34', ma0='#743428', ceuM='#e8b08c', ceuM2='#f4cca8', ceuM0='#c88468', bat='#c89458', bat2='#e4b87c', bat3='#f4d8a4', bat1='#94683c', fol='#4ca04c', fol2='#80cc68', fol0='#2c6c38', mort='#8c7450', mort2='#b09870', vid='#b8e4ec', gel='#a0d8f8', gel2='#e4f6ff', des='#d8b480', des2='#ecd0a0', des1='#b48c5c', sal='#fcfcf4', ven='#b45ce0', ven2='#dca0f8', met='#8c94a4', met2='#c0c8d4', met0='#4c5464', ouro='#f8c83c', ouro2='#fff0a0', prt='#f4f4f0')})
C.material('uni', ['#8c98a8', '#bcc8d4', '#e4ecf2', '#ffffff']); UNI = C.variante('uni', {'preto2': 'uni', 'preto': 'uni'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, f_, v_, p_, n_, l_ = [_w(k) for k in ('gancho', 'teste', 'frio', 'veneno', 'prato', 'placar', 'loop')]
ACCS = dict(hook='#ffb05a', ch1='#7ee08a', ch2='#7cd8ff', ch3='#d890ff', ch4='#ffd34d', score='#ffd34d', joke='#ffb05a')
CH = dict(gancho='hook', teste='ch1', frio='ch2', veneno='ch3', prato='ch4', placar='score', loop='joke')
SEALS = {S['teste']: '1 O TESTE', S['frio']: '2 O FRIO', S['veneno']: '3 O VENENO', S['prato']: '4 A FOME'}; SD = N.SEAL_DUR; T1, T2 = 'PERDIDO EM MARTE', 'SÓ DE BATATA?'
LAB = [(0, g('Já') - .1, T1, T2, 'white'), (g('Já') - .1, g('Remo') - .2, 'MARTE DE MENTIRA', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['teste'], 'MEDIDOR: WATT', None, 'acc'),
       (S['teste'] + SD, a_('Muita') - .1, 'TERRA DE DESERTO', None, 'white'), (a_('Muita') - .1, S['frio'], 'QUEM AGUENTOU?', None, 'acc'),
       (S['frio'] + SD, f_('ar') - .3, 'E LÁ FORA?', None, 'white'), (f_('ar') - .3, f_('Então') - .1, 'QUASE SEM AR', None, 'acc'), (f_('Então') - .1, S['veneno'], 'SÓ NA ESTUFA', None, 'white'),
       (S['veneno'] + SD, v_('lavar') - .2, 'SAL TÓXICO', None, 'acc'), (v_('lavar') - .2, S['prato'], 'LAVOU, SAIU?', None, 'white'),
       (S['prato'] + SD, p_('falta') - .2, 'SÓ BATATA', None, 'acc'), (p_('falta') - .2, S['placar'], 'PRATO INCOMPLETO', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('comeu') - .1, 'TESTE REAL', None, 'white'), (l_('comeu') - .1, l_('você') - .2, 'ACABOU TUDO!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .5), (g('nasceu'), .75), (a_('morreu'), .3), (a_('deram'), .7), (f_('negativos'), .25), (f_('estufa'), .6), (v_('veneno'), .3), (p_('sete'), .4), (p_('sempre'), .3), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('sozinho'), g('nasceu'), g('Uót'), a_('morreu'), a_('deram'), f_('negativos'), v_('veneno'), v_('nem'), p_('vinte'), p_('sete'), n_('parte'), l_('comeu'), l_('Comenta')]

def marte():
    im = C.novo_fundo('#3c1c20'); im[140:] = K['ceuM']; im[214:] = K['ceuM2']; h = 296 - 26 * np.sin(xx * .021 + .6) - 10 * np.sin(xx * .06); im[(yy > h) & (yy < GROUND)] = K['ma2']; h = 318 - 14 * np.sin(xx * .03 + 3); im[(yy > h) & (yy < GROUND)] = K['ma']; im[GROUND:] = K['ma']; im[GROUND:GROUND + 3] = K['ma3']; r = np.random.default_rng(3)
    for _ in range(26): x, y, w = int(r.uniform(0, AW)), int(r.uniform(GROUND + 12, 476)), int(r.uniform(4, 16)); rect(im, x, y, w, 3, K['ma1']); rect(im, x, y, w, 1, K['ma2'])
    disc(im, 40, 176, 9, K['ceuM2']); disc(im, 40, 176, 6, K['white']); return im
def deserto():
    im = C.novo_fundo('#2c3c54'); im[140:] = K['dia']; im[230:] = K['dia2']; h = 262 - 50 * np.abs(np.sin(xx * .028 + .5)); im[(yy > h) & (yy < GROUND)] = K['des1']; h = 304 - 12 * np.sin(xx * .03); im[(yy > h) & (yy < GROUND)] = K['des2']; im[GROUND:] = K['des']; im[GROUND:GROUND + 3] = K['des2']; return im
def dentro():
    """dentro da estufa: plástico, canteiro e Marte lá fora"""
    im = marte(); C.mistura(im, (yy >= 140) & (yy < GROUND), K['vid'], .5); [rect(im, x, 140, 3, 200, K['met2']) for x in range(16, AW, 56)]; rect(im, 0, 196, AW, 3, K['met2']); im[GROUND:] = K['ma0']; im[GROUND:GROUND + 4] = K['ma1']; return im
BG = dict(marte=marte(), deserto=deserto(), dentro=dentro(), lab=lab())
def batata(img, x, y, s=1., rosto=False):
    for k, c, o in ((1.12, 'ink', 0), (1, 'bat', 0), (.74, 'bat2', -1.6), (.34, 'bat3', -4)):
        a = ((xx - x - o * s) * .97 + (yy - y - o * s) * .24) / (13 * s * k + (.6 if k > 1 else 0)); b = (-(xx - x - o * s) * .24 + (yy - y - o * s) * .97) / (9.4 * s * k + (.6 if k > 1 else 0)); img[(a * a + b * b < 1) & (yy >= 140)] = K[c]
    if s > .5: [rect(img, x + q * s, y + w * s, max(1, 2 * s), max(1, s), K['bat1']) for q, w in ((-6, 2), (3, 4), (6, -2), (-1, -3))]
    return (x - 14 * s, y - 10 * s, x + 14 * s, y + 10 * s)
def planta(img, x, y, h, t=0, vivo=1., gelo=False):
    """pé de batata; vivo 0 = murcho"""
    if h < 1: return None
    c0, c1 = ('fol', 'fol2') if vivo > .5 else ('mort', 'mort2')
    if gelo: c0, c1 = 'gel', 'gel2'
    q = (1 - vivo) * .9; topo = (x + 14 * q + 1.5 * math.sin(t * 2 + x) * vivo, y - h * (1 - .45 * q)); line(img, x, y, *topo, K['ink'], 4); line(img, x, y, *topo, K[c0], 2)
    for j in range(5):
        k = .35 + j * .16; X, Y = lerp(x, topo[0], k), lerp(y, topo[1], k); sg = 1 if j % 2 else -1; r = h * .2 * (1.1 - .1 * j); X2, Y2 = X + sg * r * 1.2, Y + r * 1.1 * q; disc(img, X2, Y2, r + 1, K['ink'])
    for j in range(5):
        k = .35 + j * .16; X, Y = lerp(x, topo[0], k), lerp(y, topo[1], k); sg = 1 if j % 2 else -1; r = h * .2 * (1.1 - .1 * j); X2, Y2 = X + sg * r * 1.2, Y + r * 1.1 * q; disc(img, X2, Y2, r, K[c0]); disc(img, X2 - r * .3, Y2 - r * .3, r * .5, K[c1])
    return (x - h * .5, y - h, x + h * .5, y)
def estufa(img, cx, base, r, t, h=24, n=4):
    m = (np.hypot(xx - cx, (yy - base) * 1.15) < r) & (yy < base) & (yy >= 140); C.mistura(img, m, K['vid'], .55); [planta(img, cx - r * .66 + j * r * 1.32 / max(1, n - 1), base, h, t) for j in range(n)]
    e = np.abs(np.hypot(xx - cx, (yy - base) * 1.15) - r) < 1.6; img[e & (yy < base) & (yy >= 140)] = K['ink']; e = np.abs(np.hypot(xx - cx, (yy - base) * 1.15) - r * .9) < .8; img[e & (yy < base - r * .3) & (xx < cx) & (yy >= 140)] = K['white']; rect(img, cx - r - 2, base - 4, 2 * r + 4, 5, K['ink']); rect(img, cx - r - 1, base - 3, 2 * r + 2, 3, K['met2']); return (cx - r - 2, base - r / 1.15, cx + r + 2, base)
def caixote(img, x, y, w, h, t, planta_h=0, vivo=1., bats=False):
    """caixa que imita Marte: vidro, luz e terra"""
    rect(img, x, y, w, h, K['ink']); rect(img, x + 3, y + 3, w - 6, h - 6, K['met2']); rect(img, x + 7, y + 12, w - 14, h - 19, K['ink']); rect(img, x + 8, y + 13, w - 16, h - 21, K['ceuM2']); yt = y + h - 32; rect(img, x + 8, yt, w - 16, 24, K['des1']); rect(img, x + 8, yt, w - 16, 3, K['des2']); [rect(img, x + 12 + j * 12, y + 5, 7, 4, K['fogo2'] if (int(t * 3) + j) % 3 else K['white']) for j in range(int((w - 24) / 12) + 1)]
    planta(img, x + w / 2, yt, planta_h, t, vivo)
    if bats: [batata(img, x + w * q, yt + 13, .55) for q in (.28, .5, .72)]
    return (x, y, x + w, y + h)
def termo(img, x, y, k, col):
    rect(img, x - 7, y, 14, 92, K['ink']); disc(img, x, y + 98, 13, K['ink']); rect(img, x - 4, y + 3, 8, 90, K['white']); disc(img, x, y + 98, 10, col); h = 88 * k; rect(img, x - 4, y + 92 - h, 8, h + 3, col); return (x - 13, y, x + 13, y + 111)
def cristais(img, n, t, x0=20, x1=236, y0=300, y1=338, seed=5):
    r = np.random.default_rng(seed)
    for j in range(n): x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(3, 6); C.poli(img, [(x, y - s * 1.4), (x + s, y), (x, y + s * 1.4), (x - s, y)], K['ven2'] if (int(t * 4) + j) % 5 == 0 else K['ven'], K['ink'])
def prato(img, cx, cy, r): [img.__setitem__(((((xx - cx) / (r * k)) ** 2 + ((yy - cy) / (r * .42 * k)) ** 2) < 1), K[c]) for k, c in ((1.05, 'ink'), (1, 'prt'), (.72, 'met2'), (.68, 'prt'))]; return (cx - r, cy - r * .42, cx + r, cy + r * .42)
def pilha(img, cx, base, n, s=.8, lar=9):
    k = 0; y = base - 7 * s
    while k < n and lar > 0:
        for j in range(lar):
            if k >= n: break
            batata(img, cx + (j - (lar - 1) / 2) * 22 * s, y, s); k += 1
        lar -= 1; y -= 13 * s
    return (cx - 90, y, cx + 90, base)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; fora = [0]
    def bg(k): fora[0] = k == 'marte'; return BG[k].copy()
    def capacete(img, J, e=1.):
        x, y = J['head']; y -= 0; m = np.hypot(xx - x, yy - y); C.mistura(img, m < 12.5 * e, K['vid'], .35); img[np.abs(m - 12.5 * e) < .9] = K['ink']; img[(np.abs(m - 10 * e) < .8) & (xx < x) & (yy < y - 3 * e)] = K['white']
    def remo(img, p, x, uni=True, yaw=None): b = C.putc(img, p, x, GROUND, R, yaw=yaw, build=UNI if uni else C.remo); s.add(b[1]); fora[0] and uni and capacete(img, b[0]); return b[0]
    def inicio(img, tt):
        s.add(estufa(img, 186, GROUND, 66, tt, 26, 4)); J = remo(img, C.waving(tt) if False else breathe(P(armL=(2.3, .2, .3), armR=(.2, .3, .4)), tt), 66); h = J['wrL']; s.add(batata(img, h[0] + 4, h[1] - 12 + math.sin(tt * 5), 1.5))
    if cena == 'gancho':
        ts = g('fica') - .1; tp = g('planta') - .1; tD = g('Dá') - .1; tJ = g('Já') - .1; tn = g('nasceu') - .1; tR = g('Remo') - .15; u = g('Uót') - .2
        if t < ts: img = bg('marte'); inicio(img, t)
        elif t < tp: img = bg('marte'); s.add(C.putc(img, pose_for('look', t - ts, t), 128, GROUND, .34, build=UNI)[1]); s.humor = 'wow'
        elif t < tD: img = bg('dentro'); [planta(img, 110 + j * 30, GROUND, 44 * eout(cl((t - tp - j * .18) / .5)), t) for j in range(5)]; s.add((100, 292, 244, 340)); remo(img, C.apontar(t, tp), 60)
        elif t < tJ: img = bg('marte'); s.add(batata(img, 128, 252 + 2 * math.sin(t * 5), 5.)); s.add(panel(img, 'DÁ PRA VIVER?', 82, 176, K['white'])); s.humor = 'squint'
        elif t < tR:
            img = bg('lab'); k = eout(cl((t - tn) / .5)) if t > tn else 0; s.add(caixote(img, 108, 196, 116, 144, t, 60 * k)); remo(img, C.apontar(t, tJ), 58, False); s.humor = 'wow' if k else 'ok'
            if k and t < tn + .9: s.pun = (166, 270)
        else: img = bg('dentro'); [planta(img, 150 + j * 32, GROUND, 40, t) for j in range(3)]; s.add((136, 296, 230, 340)); remo(img, C.waving(t) if t < u else C.apontar(t, u), 90); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'teste':
        tt = a_('terra') - .15; ts = a_('Era') - .1; tm = a_('Muita') - .1; ta_ = a_('algumas') - .2; td = a_('deram') - .1
        if t < tt: img = bg('deserto'); s.add(caixote(img, 122, 220, 100, 120, t, 0)); remo(img, C.apontar(t, S['teste']), 66, False); s.add(panel(img, 'PERU', 20, 164, acc))
        elif t < ts:
            img = bg('lab')
            for x, a, b, n in ((24, 'des', 'des2', 'DESERTO'), (142, 'ma', 'ma2', 'MARTE')): rect(img, x, 192, 92, 92, K['ink']); rect(img, x + 2, 194, 88, 88, K['dia'] if n[0] == 'D' else K['ceuM2']); y = 240 - 8 * np.sin((xx - x) * .09); m = (yy > y) & (yy < 282) & (xx >= x + 2) & (xx < x + 90); img[m] = K[b]; img[m & (yy > y + 14)] = K[a]; s.add(panel(img, n, x + 46 - tw(n, 2) // 2 - 3, 294, K['white'])); s.add((x, 192, x + 92, 284))
            draw_text(img, '=', 122, 228, K['ink'], 3)
        elif t < tm:
            img = bg('deserto'); u = t - ts; img[(yy >= 284)] = K['des1']; rect(img, 0, 284, AW, 4, K['des2']); r = np.random.default_rng(4)
            for j in range(int(80 * cl(u / .8))): x, y = r.uniform(4, AW - 8), r.uniform(290, 470); rect(img, x, y, 5, 5, K['ink']); rect(img, x, y, 4, 4, K['sal'])
            s.add(panel(img, 'SAL DEMAIS!', 86, 230, K['white'])); planta(img, 52, 286, 38, t, 1 if u < .7 else .3); s.humor = 'wow'
        else:
            img = bg('lab'); v = cl((t - tm - .3) / .8); viva = t > ta_; s.humor = 'wow' if t < td else 'ok'
            for j in range(5):
                x = 34 + j * 46; ok_ = j in (1, 3); rect(img, x - 19, 292, 38, 48, K['ink']); rect(img, x - 18, 293, 36, 46, K['des1']); rect(img, x - 18, 293, 36, 4, K['des2']); planta(img, x, 293, 52 if not (ok_ and viva) else 52 + 14 * eout(cl((t - ta_) / .5)), t, 1. if ok_ else 1 - v)
                if ok_ and t > td: k = eout(cl((t - td) / .4)); [batata(img, x + q, 318 + w, .75 * k + .01) for q, w in ((-8, -6), (8, 0), (-5, 10))]
                s.add((x - 26, 226, x + 26, 340))
            if t > td + .3: s.add(panel(img, 'BATATA!', 104, 196, acc))
    elif cena == 'frio':
        tM = f_('Em') - .1; tA = f_('ar') - .3; tN = f_('Na') - .1; tE = f_('Então') - .1
        if t < tM: img = bg('deserto'); s.add(caixote(img, 122, 220, 100, 120, t, 44, 1, True)); remo(img, C.apontar(t, S['frio']), 66, False)
        elif t < tA:
            img = bg('marte'); q = cl((t - tM - .6) / 1.); s.add(termo(img, 196, 190, lerp(.75, .12, q), K['mar2'] if q > .5 else K['vm'])); remo(img, C.tremble(breathe(P(armL=(.9, .05, 2.), armR=(.9, .05, 2.), chest=(.15, 0, 0)), t), t), 76); s.humor = 'wow'
            if t > f_('sessenta') - .1: s.add(panel(img, '-60 GRAUS', 104, 214, acc))
        elif t < tN:
            img = BG['marte'].copy(); s.add(panel(img, 'AR DA TERRA', 24, 186, K['white'])); s.add(barra(img, 24, 210, 206 * eout(cl((t - tA) / .7)), 24, K['mar2'])); s.humor = 'wow'
            if t > f_('menos') - .2: s.add(panel(img, 'AR DE MARTE', 24, 256, K['white'])); s.add(barra(img, 24, 280, 2, 24, K['vm'])); C.seta(img, 58, 292, 36, 292, K['ink'], 2); s.add(panel(img, 'MENOS DE 1%', 74, 284, acc))
        elif t < tE: img = bg('marte'); u = t - f_('congela') + .1; [planta(img, 60 + j * 46, GROUND, 58, t if u < 0 else 0, 1., u > 0) for j in range(4)]; s.add((36, 276, 222, 340)); s.humor = 'wow'; s.tremer = 2 if 0 < u < .25 else 0; s.add(panel(img, 'CRAC!', 108, 236, acc)) if u > .1 else None
        else: img = bg('marte'); s.add(estufa(img, 160, GROUND, 84, t, 36, 4)); remo(img, C.apontar(t, tE), 42); s.add(panel(img, 'QUENTINHO', 126, 220, K['vd'])) if t > f_('fechada') - .2 else None
    elif cena == 'veneno':
        tv = v_('veneno') - .2; tl = v_('lavar') - .2; tn = v_('nem') - .1; ta_ = v_('água', 1) - .3; img = bg('marte')
        if t < ta_:
            m = yy >= 262; img[m] = K['ma1']; img[(yy >= 262) & (yy < 267)] = K['ma3']; img[(yy > 300) & ((xx * 7 + yy * 13) % 61 < 3)] = K['ma0']; n = 0 if t < tv else 26 if t < tn else 26; lav = cl((t - tl - .4) / 1.4)
            if t >= tv: cristais(img, int(26 * eout(cl((t - tv) / .5)) if t < tl else 26 - 17 * lav), t, 14, 244, 278, 340); s.humor = 'wow'
            b = C.putc(img, C.apontar(t, S['veneno']) if t < tl else P(armL=(1.5, .1, .1), armR=(1.2, .1, .3), chest=(.12, 0, 0)), 62, 262, R, build=UNI); s.add(b[1]); capacete(img, b[0])
            if v_('chamado') < t < tl: s.add(panel(img, 'PERCLORATO', 118, 226, acc))
            if t > tl:
                rect(img, 94, 202, 24, 20, K['ink']); rect(img, 95, 203, 22, 18, K['met']); line(img, 117, 210, 140, 202, K['ink'], 4); [rect(img, 144 + (j * 13) % 60, 212 + ((t * 90 + j * 17) % 50), 2, 6, K['mar2']) for j in range(22)]; s.add((104, 200, 206, 262))
                if t > tn: s.add(panel(img, 'AINDA TEM!', 124, 178, acc))
        else:
            x, y = 150, 256; k = 34 + 2 * math.sin(t * 5); C.poli(img, [(x, y - k * 1.9), (x + k * .8, y - k * .2), (x - k * .8, y - k * .2)], K['ouro'], K['ink']); disc(img, x, y, k + 1, K['ink']); disc(img, x, y, k, K['ouro']); C.poli(img, [(x, y - k * 1.8), (x + k * .72, y - k * .3), (x - k * .72, y - k * .3)], K['ouro']); disc(img, x - 10, y - 4, 9, K['ouro2']); s.add((x - 36, y - 64, x + 36, y + 36)); remo(img, C.apontar(t, ta_), 60); s.humor = 'wow'
            for j in range(4): a = t * 2 + j * 1.57; X, Y = x + 50 * math.cos(a), y - 12 + 46 * math.sin(a); rect(img, X - 3, Y, 7, 1, K['white']); rect(img, X, Y - 3, 1, 7, K['white'])
    elif cena == 'prato':
        tU = p_('Um') - .1; tC = p_('Comia') - .1; tE = p_('Em') - .1; tf = p_('E') - .1; tP = p_('Por') - .1; tS = p_('Pra') - .1; img = bg('lab')
        if t < tU: s.add(prato(img, 172, 300, 50)); s.add(batata(img, 172, 292, 1.5)); remo(img, C.apontar(t, S['prato']) if t < p_('Agora') - .1 else pose_for('lookup', t - p_('Agora'), t), 66, False)
        elif t < tC:
            q = int(60 * cl((t - tU) / 1.6)); rect(img, 62, 176, 134, 128, K['ink']); rect(img, 64, 178, 130, 124, K['white']); rect(img, 64, 178, 130, 20, K['vm']); draw_text(img, 'SÓ BATATA', 129 - tw('SÓ BATATA', 2) // 2, 182, K['white'], 2) if tw('SÓ BATATA', 2) < 120 else draw_text(img, 'SÓ BATATA', 129 - tw('SÓ BATATA', 1) // 2, 184, K['white'], 1); w = tw(str(q), 5); draw_text(img, str(q), 129 - w // 2, 212, K['ink'], 5); draw_text(img, 'DIAS', 129 - tw('DIAS', 2) // 2, 268, K['ink'], 2); s.add((62, 176, 196, 304))
        elif t < tE: n = 1 + int((t - tC) / .055); grade(img, 44, 210, 5, 4, 42, 32, min(20, n), lambda x, y: batata(img, x, y, 1.15)); s.add((28, 196, 228, 320)); s.add(panel(img, '20 POR DIA', 84, 168, acc)); s.humor = 'wow'
        elif t < tf:
            n = int(45 * cl((t - tE) / 1.6)); s.add(pilha(img, 146, GROUND, n, 1.0)); remo(img, pose_for('lookup', t - tE, t), 28, False); s.humor = 'wow'; t > p_('sete') - .2 and s.add(panel(img, '7.300 BATATAS', 88, 176, acc))
        elif t < tP:
            s.add(prato(img, 128, 288, 84)); s.add(batata(img, 128, 280, 1.9)); s.humor = 'squint'
            for j, (n, w) in enumerate((('CÁLCIO', 'cálcio'), ('VITAMINA', 'vitamina'), ('GORDURA', 'gordura'))):
                if t > p_(w) - .15: y = 172 + j * 25; C.xis(img, 70, y + 9, 6); s.add(panel(img, n, 88, y, K['vm2']))
        elif t < tS: s.add(pilha(img, 176, GROUND, 10, .9, 4)); remo(img, pose_for('flex', t - tP, t), 70, False); s.add(panel(img, 'UNS MESES', 128, 226, K['vd']))
        else: s.add(pilha(img, 176, GROUND, 3, .9, 3)); remo(img, pose_for('strain', t - tS, t), 70, False); s.add(panel(img, 'PRA SEMPRE', 128, 226, K['vm2'])); s.add(C.xis(img, 176, 274, 12)); s.humor = 'wow'
    elif cena == 'placar':
        img = bg('marte'); tP = n_('parte'); hot = t < tP + .75; tb = n_('Plantar') - .1; tt = n_('Viver') - .1; remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tt, t) if t > tt else C.waving(t) if t > tb else pose_for('recoil', t - tP, t), 40)
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(planta(img, 96, 252, 40, t)); s.add(panel(img, 'PLANTAR', 118, 226, K['vd'])); s.add(C.ok(img, 220, 235))
        if t > tt: s.add(batata(img, 96, 296, 1.2)); s.add(panel(img, 'SÓ ISSO', 118, 286, K['vm2'])); s.add(C.xis(img, 220, 295))
    elif t >= D - LOOPEND: img = bg('marte'); inicio(img, ta)
    else:
        tC = l_('Colheu') - .1; tm = l_('comeu') - .1; tE = l_('você') - .2; c = l_('Comenta')
        if t < tm:
            img = bg('dentro'); [planta(img, 150 + j * 32, GROUND, 40, t) for j in range(3)]; s.add((136, 296, 230, 340))
            if t < tC: remo(img, C.waving(t), 82)
            else: J = remo(img, keyp([(0, P(armL=(.5, .1, .2), armR=(.3, .1, .3), chest=(.5, 0, 0))), (.35, P(armL=(2.6, .1, .2), armR=(.2, .3, .4)))], t - tC) if t - tC < .35 else breathe(P(armL=(2.6, .1, .2), armR=(.2, .3, .4)), t), 82); h = J['wrL']; s.add(batata(img, h[0] + 2, h[1] - 10, 1.3)); s.humor = 'wow'
        elif t < tE:
            img = bg('dentro'); u = t - tm; n = int(28 * (1 - cl((u - .1) / 1.1))); s.add(pilha(img, 168, GROUND, n, .9, 7)) if n else None; s.humor = 'wow'
            if u < 1.2: remo(img, P(armL=(1.5 + .5 * math.sin(t * 26), .1, 1.2), armR=(1.5 - .5 * math.sin(t * 26), .1, 1.2), chest=(.2, 0, 0)), 58); [batata(img, lerp(140, 66, ((t * 3 + j * .33) % 1)), 286 - 26 * math.sin(((t * 3 + j * .33) % 1) * 3.14), .6) for j in range(3)]
            else: remo(img, pose_for('strain', u - 1.2, t), 74); s.add(panel(img, 'BURP!', 116, 260, acc))
        else:
            img = bg('marte'); s.humor = 'wow'; u = t - tE; remo(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, yaw=0. if t >= c else None)
            if t > l_('frita') - .15: rect(img, 32, 208, 34, 34, K['ink']); [rect(img, 34 + j * 5, 192 + (j * 7) % 9, 4, 30, K['ouro'] if j % 2 else K['ouro2']) for j in range(6)]; rect(img, 33, 214, 32, 27, K['vm']); s.add((32, 190, 66, 242)); s.add(panel(img, 'FRITA', 30, 248, K['white']))
            if t > l_('cozida') - .15: s.add(prato(img, 204, 226, 32)); batata(img, 204, 218, 1.1); s.add(panel(img, 'COZIDA', 180, 248, K['white']))
            if t > l_('purê') - .15: s.add(prato(img, 204, 316, 32)); [disc(img, 204 + q, 308 - w, r_, K['ouro2']) for q, w, r_ in ((-10, 0, 9), (9, 0, 9), (0, 7, 9))]; rect(img, 199, 296, 10, 6, K['ouro']); s.add(panel(img, 'PURÊ', 180, 275, K['white']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
