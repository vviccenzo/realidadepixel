"""Star Wars: a Estrela da Morte explode a Terra? Obra citada no nome; estação, sala e uniforme de desenho nosso."""
from objetos import *
C.cores({**OBJ, **dict(met='#8c94a4', met2='#b4bcc8', met3='#dce0e8', met1='#646c7c', met0='#444a5a', raio='#7cf07c', raio2='#d8ffd0', sala='#a8b0c0', sala2='#8890a4', sala3='#c8d0dc', per='#d8904c', per2='#f0b878', per3='#b86c3c', bom='#4c5868', bom2='#8090a4', am3='#f4c43c', quente='#f08c4c', quente2='#f8b878', seco='#b88450', seco2='#d8a870')})
C.material('uni', ['#8c4418', '#d87020', '#f89c48', '#ffd098']); UNI = C.variante('uni', {'preto2': 'uni', 'preto': 'uni'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, k_, c_, b_, f_, n_, l_ = [_w(k) for k in ('gancho', 'cola', 'conta', 'bomba', 'ferver', 'placar', 'loop')]
ACCS = dict(hook='#7cf07c', ch1='#6fd8ff', ch2='#ffd34d', ch3='#ff9a4a', ch4='#ff7a6a', score='#ffd34d', joke='#7cf07c')
CH = dict(gancho='hook', cola='ch1', conta='ch2', bomba='ch3', ferver='ch4', placar='score', loop='joke')
SEALS = {S['cola']: '1 A COLA', S['conta']: '2 A CONTA', S['bomba']: '3 A BOMBA', S['ferver']: '4 O ATALHO'}; SD = N.SEAL_DUR; T1, T2 = 'STAR WARS', 'ADEUS, TERRA?'
LAB = [(0, g('Já') - .1, T1, T2, 'white'), (g('Já') - .1, g('Remo') - .2, 'QUANTA ENERGIA?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['cola'], 'MEDIDOR: WATT', None, 'acc'),
       (S['cola'] + SD, k_('Quebrou') - .1, 'A GRAVIDADE', None, 'white'), (k_('Quebrou') - .1, k_('Pra') - .1, 'ELA SE REMONTA', None, 'acc'), (k_('Pra') - .1, S['conta'], 'SEM VOLTA', None, 'white'),
       (S['conta'] + SD, c_('semana') - .2, 'O PREÇO', None, 'white'), (c_('semana') - .2, S['bomba'], '7 DIAS DE SOL', None, 'acc'),
       (S['bomba'] + SD, b_('juntar') - .3, 'A MAIOR DE TODAS', None, 'white'), (b_('juntar') - .3, S['ferver'], 'TODA A ENERGIA', None, 'acc'),
       (S['ferver'] + SD, f_('ferver') - .2, 'MAIS BARATO?', None, 'white'), (f_('ferver') - .2, S['placar'], 'MAR FERVENDO', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('acabou') - .1, 'TESTE REAL', None, 'white'), (l_('acabou') - .1, l_('você') - .2, 'APAGÃO!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .6), (g('explode'), .8), (g('precisa'), .2), (k_('junta'), .15), (c_('semana'), .05), (b_('TRILX'), .03), (f_('ferver'), .35), (n_('impossível'), .02)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('explode'), g('precisa'), g('Uót'), k_('Quebrou'), c_('semana'), b_('TRILX'), b_('300'), f_('ferver'), n_('impossível'), l_('acabou'), l_('Comenta')]

def sala():
    im = C.novo_fundo('#1c2438'); im[140:] = K['sala']; [rect(im, x, 140, 2, 200, K['sala2']) for x in range(20, AW, 46)]; rect(im, 84, 152, 132, 84, K['ink']); rect(im, 88, 156, 124, 76, K['esp']); r = np.random.default_rng(2)
    for _ in range(26): im[int(r.uniform(158, 230)), int(r.uniform(90, 210))] = K['est']
    im[GROUND:] = K['met0']; im[GROUND:GROUND + 3] = K['met2']; [rect(im, x, GROUND + 3, 2, 140, K['met1']) for x in range(10, AW, 40)]; return im
BG = dict(esp=espaco(), lab=lab(), quintal=quintal(), sala=sala())
def estacao(img, cx, cy, r, carga=0., t=0):
    """bola de metal com vala no meio e prato; desenho nosso"""
    d = np.hypot(xx - cx, yy - cy); v = yy >= 140; img[(d < r + 1.6) & v] = K['ink']; m = (d < r) & v; q = (-(xx - cx) * .5 - (yy - cy) * .8) / r; img[m] = K['met']; img[m & (q > .4)] = K['met2']; img[m & (q > .74)] = K['met3']; img[m & (q < -.25)] = K['met1']; img[m & (q < -.62)] = K['met0']
    if r > 16:
        px = ((xx - int(cx)) // 7 * 31 + (yy - int(cy)) // 5 * 17) % 13; img[m & (px == 0) & (d < r - 3)] = K['met1']; img[m & (px == 4) & (d < r - 3) & (q > -.2)] = K['met2']
    img[m & (np.abs(yy - cy - 1) < max(1, r * .045))] = K['met0']
    dx, dy, rr = cx + r * .42, cy - r * .44, r * .27; disc(img, dx, dy, rr + 1, K['ink']); disc(img, dx, dy, rr, K['met0']); disc(img, dx + rr * .15, dy + rr * .2, rr * .7, K['met1'])
    if carga > 0: disc(img, dx, dy, rr * (.25 + .55 * carga), K['raio']); disc(img, dx, dy, rr * .4 * carga, K['raio2'])
    return caixa(cx, cy, r), (dx, dy)
def raio(img, a, b, t, w=6): k = w + (2 if int(t * 24) % 2 else 0); line(img, *a, *b, K['raio'], k + 3); line(img, *a, *b, K['raio2'], k - 1)
def partida(img, cx, cy, r, sep, t=0, n=7):
    """a Terra quebrada em fatias, afastadas por sep"""
    if sep < .5: return terra(img, cx, cy, r, t)
    a = np.zeros_like(img); terra(a, cx, cy, r, t); d = np.hypot(xx - cx, yy - cy); a[d >= r] = 0; core = d < r * .42; a[core] = K['fogo']; a[d < r * .28] = K['fogo2']; an = np.arctan2(yy - cy, xx - cx) + .10 * np.sin(d * .2) + .05 * np.sin(d * .9)
    for j in range(n):
        m = (((an / 6.2832 * n) % n).astype(int) == j) & a.any(-1); q = (j + .5) / n * 6.2832; dx, dy = int(sep * math.cos(q)), int(sep * math.sin(q)); Y, X = np.nonzero(m); Y2, X2 = Y + dy, X + dx; g_ = (Y2 >= 140) & (Y2 < AH) & (X2 >= 0) & (X2 < AW); img[Y2[g_], X2[g_]] = a[Y[g_], X[g_]]
    return caixa(cx, cy, r + sep) if sep < 40 else None
def bomba(img, x, y, s=1., t=0):
    w, h = 13 * s, 20 * s; C.poli(img, [(x - w, y - h * .7), (x - w * .6, y - h), (x + w * .6, y - h), (x + w, y - h * .7), (x + w, y + h * .8), (x + w * .6, y + h), (x - w * .6, y + h), (x - w, y + h * .8)], K['bom'], K['ink']); rect(img, x - w + 2, y - h * .7, 3 * s, h * 1.4, K['bom2']); rect(img, x - w + 1, y - 5 * s, 2 * w - 1, 10 * s, K['am3']); disc(img, x, y - h * .55, 3.4 * s, K['vm2'] if int(t * 4) % 2 else K['fogo0'], K['ink']); return (x - w - 1, y - h - 1, x + w + 1, y + h + 1)
def console(img, x, ap=False):
    C.poli(img, [(x - 24, GROUND), (x - 18, GROUND - 36), (x + 18, GROUND - 36), (x + 24, GROUND)], K['met1'], K['ink']); rect(img, x - 21, GROUND - 41, 42, 7, K['ink']); rect(img, x - 20, GROUND - 40, 40, 5, K['met3']); h = 3 if ap else 9; rect(img, x - 10, GROUND - 40 - h, 20, h, K['ink']); rect(img, x - 9, GROUND - 39 - h, 18, h - 1, K['raio'] if ap else K['vm2']); return (x - 24, GROUND - 50, x + 24, GROUND)
def tomada(img, x0, y0, x1, y1, liga=True):
    for w, c in ((7, 'ink'), (4, 'met3')): line(img, x0, y0, (x0 + x1) / 2, y0 + 22, K[c], w); line(img, (x0 + x1) / 2, y0 + 22, x1, y1, K[c], w)
    rect(img, x1 - 10, y1 - 8, 18, 17, K['ink']); rect(img, x1 - 9, y1 - 7, 16, 15, K['vm2']); [rect(img, x1 + 8, y1 + q, 7, 3, K['met3']) for q in (-5, 4)]
def ferve(img, cx, cy, r, u, t):
    q = cl(u / 1.2); terra(img, cx, cy, r, 0, 'quente' if q > .5 else 'mar', 'quente2' if q > .5 else 'mar2', 'seco' if q > .5 else 'ter', 'seco2' if q > .5 else 'ter2')
    for j in range(26):
        a = j * 2.4; z = (t * .9 + j * .618) % 1; rr = r * (.3 + .65 * ((j * 37) % 10) / 10); X, Y = cx + rr * math.cos(a), cy + rr * math.sin(a) - 26 * z; Y > 146 and disc(img, X, Y, (2 + 5 * z) * q * (r / 60), K['nuv'])
    return caixa(cx, cy, r)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; esp = lambda: BG['esp'].copy()
    def inicio(img, tt): b, d = estacao(img, 84, 218, 62, cl(.55 + tt * .22), tt); s.add(b); s.add(terra(img, 214, 306, 32, 0, 'per', 'per2', 'per3', 'per2')); s.tremer = 1; return d
    if cena == 'gancho':
        ti = g('tiro') - .1; te = g('explode') - .15; tE = g('E') - .1 if g('E') > te else g('mirasse') - .5; tD = g('Dá') - .1; tJ = g('Já') - .1; tp = g('precisa') - .1; tR = g('Remo') - .15; s.humor = 'wow'
        if t < tE:
            img = esp()
            if t < te:
                d = inicio(img, t)
                if t > ti: q = cl((t - ti) / .25); raio(img, d, (lerp(d[0], 206, q), lerp(d[1], 298, q)), t); s.tremer = 2
                if g('Morte') - .3 < t < ti: s.pun = (92, 200)
            else: u = t - te; b, _ = estacao(img, 84, 218, 62, 0, t); s.add(b); explosao(img, 214, 300, u / 1.1, 74); [disc(img, 214 + (10 + 60 * eout(cl(u))) * math.cos(j * 1.7), min(344, 296 + (10 + 60 * eout(cl(u))) * math.sin(j * 1.7)), 4 - (j % 3), K[('per', 'per2', 'per3')[j % 3]]) for j in range(11)]; s.tremer = 5 if u < .5 else 0
        elif t < tD:
            img = esp(); b, d = estacao(img, 60, 206, 40, .3 + .3 * math.sin(t * 6), t); s.add(b); s.add(terra(img, 190, 270, 48, 0)); r = 60 - 6 * math.sin(t * 5); [line(img, 190 + sx * r, 270 + sy * r * .95, 190 + sx * (r - 16), 270 + sy * r * .95, K['vm2'], 3) or line(img, 190 + sx * r, 270 + sy * r * .95, 190 + sx * r, 270 + sy * (r * .95 - 16), K['vm2'], 3) for sx in (-1, 1) for sy in (-1, 1)]
        elif t < tJ: img = esp(); terra(img, 134, 242, 84, 0); s.add(panel(img, '???', 116, 236, K['white'])); s.humor = 'squint'; s.pun = None
        elif t < tp: img = BG['lab'].copy(); rect(img, 92, 176, 124, 92, K['ink']); rect(img, 95, 179, 118, 86, K['esp0']); terra(img, 124, 222, 20, 0); draw_text(img, '= ?', 156, 214, K['white'], 3); s.add((92, 176, 216, 268)); s.add(C.putc(img, C.apontar(t, tJ), 54, GROUND, R)[1])
        elif t < tR: img = esp(); sol(img, 74, 236, 66, t); tomada(img, 128, 262, 188, 292); b, _ = estacao(img, 222, 250, 24, .8, t); s.add((8, 170, 140, 302)); s.add(b); s.pun = (92, 236) if t < g('Sol') + .1 and t > g('Sol') - .3 and False else None
        else: img = BG['sala'].copy(); terra(img, 150, 196, 22, 0); s.add((128, 174, 172, 218)); s.add(console(img, 182)); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 84, GROUND, R, build=UNI)[1]); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'cola':
        img = esp(); cx, cy = 128, 238; tg = k_('gravidade') - .2; tQ = k_('Quebrou') - .1; tC = k_('caem') - .1; tJ = k_('junta') - .1; tP = k_('jogar') - .1
        if t < tQ:
            terra(img, cx, cy, 58, 0); s.add(caixa(cx, cy, 58))
            if t > tg:
                q = (t * 1.1) % 1
                for j in range(8): a = j * .785 + .39; r0, r1 = 104 - 20 * q, 82 - 20 * q; C.seta(img, cx + r0 * math.cos(a), max(150, cy + r0 * math.sin(a)), cx + r1 * math.cos(a), cy + r1 * math.sin(a), acc, 3)
        else:
            sep = 30 * eout(cl((t - tQ) / .7)) if t < tC else lerp(30, 0, cl((t - tC) / (tJ - tC + .3)) ** 2) if t < tP else 120 * cl((t - tP) / 3.4); s.add(partida(img, cx, cy, 58, sep, 0)); s.humor = 'wow'; s.tremer = 3 if t < tQ + .3 or 0 < t - tP < .4 or 0 < t - tJ - .3 < .2 else 0
            if tJ + .5 < t < tP: s.add(panel(img, 'INTEIRA!', 92, 320, acc)); s.humor = 'ok'
            if t > tP + 1.: explosao(img, cx, cy, (t - tP - 1.) / 1.2, 30) if False else None; s.add(panel(img, 'NUNCA MAIS VOLTA', 62, 300, acc)) if t > k_('nunca') - .2 else None
    elif cena == 'conta':
        tE = c_('Estudantes') - .1; tS = c_('É') - .1; tw_ = c_('semana') - .2; tt = c_('tiro') - .15; s.humor = 'wow'
        if t < tE: img = BG['lab'].copy(); terra(img, 178, 236, 40, 0); s.add(caixa(178, 236, 40)); C.poli(img, [(150, 282), (206, 282), (206, 304), (150, 304), (140, 293)], K['am2'], K['ink']); draw_text(img, '???', 160, 286, K['ink'], 2); s.add((140, 282, 206, 304)); line(img, 172, 274, 158, 284, K['ink'], 1); s.add(C.putc(img, pose_for('shrug', t - S['conta'], t), 70, GROUND, R)[1])
        elif t < tS: img = BG['lab'].copy(); rect(img, 92, 170, 126, 98, K['ink']); rect(img, 95, 173, 120, 92, K['esp0']); terra(img, 122, 220, 18, 0); draw_text(img, '=', 148, 213, K['white'], 2); sol(img, 188, 220, 15, t); s.add((92, 170, 218, 268)); s.add(C.putc(img, C.apontar(t, tE), 54, GROUND, R)[1])
        elif t < tw_: img = esp(); s.add(sol(img, 128, 242, 70, t))
        elif t < tt:
            img = esp(); n = 1 + int((t - tw_) / .3); s.add((20, 196, 236, 268))
            for j in range(7): x = 22 + j * 31; rect(img, x, 196, 28, 60, K['ink']); rect(img, x + 1, 197, 26, 58, K['par']); rect(img, x + 1, 197, 26, 12, K['vm']); draw_text(img, str(j + 1), x + 12, 199, K['white'], 1); j < n and sol(img, x + 14, 233, 8, t)
            t > c_('Sete') - .1 and s.add(panel(img, '= 1 TIRO', 90, 284, acc))
        else: img = esp(); b, d = estacao(img, 66, 218, 46, 1, t); s.add(b); s.add(terra(img, 200, 286, 40, 0)); u = t - tt - .15; u > 0 and raio(img, d, (176, 262), t, 9); explosao(img, 182, 268, (u - .15) / 1.4, 60); s.tremer = 4 if .1 < u < .7 else 0
    elif cena == 'bomba':
        tm = b_('MILX') - .15; tj = b_('juntar') - .3; tL = b_('Levaria') - .1; s.humor = 'wow'
        if t < tm:
            img = BG['lab'].copy(); s.add(bomba(img, 168, 296, 2.1, t)); s.add(C.putc(img, C.apontar(t, S['bomba']), 74, GROUND, R)[1])
            if t > b_('maior') - .1: s.add(panel(img, 'A MAIOR', 132, 226, acc))
        elif t < tj:
            img = esp(); n = 6 + 300 * cl((t - tm) / 1.) ** 2; grade(img, 14, 168, 16, 9, 16, 21, n, lambda x, y: bomba(img, x, y, .42, 0)); w = tw('MIL TRILHÕES', 3); rect(img, 128 - w // 2 - 6, 230, w + 12, 32, K['ink']); draw_text(img, 'MIL TRILHÕES', 128 - w // 2, 236, acc, 3); s.add((14, 230, 240, 262)); s.tremer = 2 if t < tm + .9 else 0
        elif t < tL:
            img = esp(); s.add(terra(img, 88, 244, 56, 0)); [rect(img, 88 + 44 * math.sin(j * 2.1) * ((j % 5 + 1) / 5), 244 + 44 * math.cos(j * 2.1) * ((j % 5 + 1) / 5), 2, 2, K['jan']) for j in range(40)]; q = cl((t - tj) / 2.2); rect(img, 178, 200, 44, 92, K['ink']); rect(img, 190, 192, 20, 8, K['ink']); rect(img, 181, 203, 38, 86, K['met0']); h = 86 * q; rect(img, 181, 289 - h, 38, h, acc); s.add((178, 192, 222, 292)); C.seta(img, 150, 244, 170, 244, K['white'], 3)
        else:
            img = esp(); q = eout(cl((t - tL) / 2.)); s.add(barra(img, 22, 210, max(3, 212 * q), 20, acc)); s.add(panel(img, 'JUNTAR: 300 BILHÕES', 22, 184, acc))
            if t > b_('universo') - .1: s.add(barra(img, 22, 274, 9, 20, K['mar2'])); s.add(panel(img, 'UNIVERSO: 14 BILHÕES', 22, 248, K['mar2'])); s.add(panel(img, 'DE ANOS', 22, 304, K['white']))
    elif cena == 'ferver':
        tP = f_('Pra') - .1; tO = f_('Os') - .1; tf = f_('ferver') - .15; tG = f_('Gasta') - .1
        if t < tP: img = BG['sala'].copy(); terra(img, 150, 196, 22, 0); s.add((128, 174, 172, 218)); s.add(console(img, 182)); s.add(C.putc(img, C.apontar(t, S['ferver']), 84, GROUND, R, build=UNI)[1])
        elif t < tO: img = esp(); s.add(terra(img, 128, 240, 62, 0)); t > f_('explodir') - .1 and (bomba(img, 206, 214, 1., t), s.add(C.xis(img, 206, 214, 16)))
        elif t < tf: img = BG['lab'].copy(); rect(img, 92, 176, 124, 92, K['ink']); rect(img, 95, 179, 118, 86, K['esp0']); terra(img, 154, 222, 30, 0); s.add((92, 176, 216, 268)); s.add(C.putc(img, C.apontar(t, tO), 54, GROUND, R)[1])
        elif t < tG: img = esp(); s.add(ferve(img, 128, 246, 70, t - tf, t)); s.humor = 'wow'; s.pun = (128, 240) if .9 < t - tf < 1.5 else None
        else:
            img = esp(); s.humor = 'wow'; q = eout(cl((t - tG) / .6)); s.add(panel(img, 'EXPLODIR', 22, 178, acc)); s.add(barra(img, 22, 202, 212 * q, 22, K['fogo'])); s.add(panel(img, 'FERVER O MAR', 22, 254, K['vd'])); s.add(barra(img, 22, 278, 2, 22, K['vd'])); C.seta(img, 56, 289, 34, 289, K['white'], 2)
    elif cena == 'placar':
        tP = n_('impossível'); hot = t < tP + .75; tf = n_('falta') - .15
        img = esp()
        if t < tf: s.add(terra(img, 60, 292, 30, 0)); b, _ = estacao(img, 190, 300, 30, 0, t); s.add(b)
        else: s.add(sol(img, 66, 268, 46, t)); tomada(img, 104, 284, 166, 306); b, _ = estacao(img, 212, 270, 28, .5 + .5 * math.sin(t * 8), t); s.add(b)
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 134 if hot else 118, 236 if hot else lerp(236, 170, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (134, 236); s.tremer = 3 if t < tP + .2 else 0
    elif t >= D - LOOPEND: img = esp(); inicio(img, ta)
    else:
        tA = l_('botão') - .1; ta_ = l_('acabou') - .1; tE = l_('você') - .2; c = l_('Comenta')
        if t < ta_: img = BG['sala'].copy(); ap = t > tA; terra(img, 150, 196, 22, 0); s.add((128, 174, 172, 218)); s.add(console(img, 142, ap)); s.add(C.putc(img, C.waving(t) if t < l_('Apertou') - .1 else C.apontar(t, l_('Apertou') - .1), 88, GROUND, R, build=UNI)[1]); s.humor = 'wow' if ap else 'ok'; s.tremer = 2 if 0 < t - tA < .3 else 0
        elif t < tE:
            u = t - ta_ - .35; img = esp(); luz = 1. if u < 0 else 0 if u > .5 or int(u * 12) % 2 else .5; cidade(img, luz, GROUND, 'esp2'); img[GROUND:] = K['met0']; s.humor = 'wow'; s.add(C.putc(img, breathe(IDLE, t) if u < 0 else pose_for('recoil', u, t) if u < .8 else pose_for('shrug', u - .8, t), 128, GROUND, R, build=UNI)[1]); u > .7 and s.add(panel(img, 'OPS', 168, 262, K['white']))
        else:
            img = esp(); s.humor = 'wow'; s.add(terra(img, 60, 214, 30, 0)); u = t - tE; s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, GROUND, R, yaw=0. if t >= c else None, build=UNI)[1]); img[GROUND:] = K['met0']; img[GROUND:GROUND + 3] = K['met2']
            if u > .5: s.add(terra(img, 200, 200, 24, 0, 'per3', 'per', 'per', 'per2'))
            if u > .9: disc(img, 54, 298, 19, K['par']); img[(np.abs(np.hypot((xx - 54), (yy - 298) * 3.) - 32) < 3) & ~((yy < 298) & (np.abs(xx - 54) < 19))] = K['per2']; s.add((22, 278, 86, 318))
            if u > 1.3: s.add(estacao(img, 204, 296, 22, .5, t)[0])
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
