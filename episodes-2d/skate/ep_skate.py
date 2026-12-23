"""De Volta para o Futuro 2: cadê o skate voador? Obra citada no nome; skate desenhado por nós, sem marca."""
from comum import *
import comum as C
C.cores(dict(ceu='#7cc4e8', ceu2='#b4e2f2', pred='#5c86b0', pred2='#86b0d0', jan='#e4f6fc', rosa='#e8408c', rosa2='#ff86b8', rosa0='#a02460', amar='#ffd34d', piso='#8a94a4', piso2='#b4bcc8', mad='#d8a468', mad2='#ecc48c', mad0='#a87440', mar='#2470a8', mar2='#3c90c8', mar3='#8cd0ec', falesia='#e8ece4', grama='#5cb060', lab='#cfe0dc', lab2='#b0c8c4', gelo='#bdf0ff', chama='#ff8a30', chama2='#ffe08a', casco='#c83c3c', nuv='#f4fafc', ima='#d03c3c', azul='#3060c0', metal='#6c7888', metal2='#aab6c4'))
C.material('jatoroupa', ['#7a2c1c', '#c0502c', '#ec7c40', '#ffc088']); PIL = C.variante('piloto', {'preto2': 'jatoroupa', 'cabelo': 'jatoroupa'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, i_, p_, j_, m_, n_, l_ = [_w(k) for k in ('gancho', 'ima', 'pista', 'jato', 'mar', 'placar', 'loop')]
ACCS = dict(hook='#ff86b8', ch1='#6fe0ff', ch2='#ffc060', ch3='#ff9a4a', ch4='#5fd8f0', score='#ffd34d', joke='#ff86b8')
CH = dict(gancho='hook', ima='ch1', pista='ch2', jato='ch3', mar='ch4', placar='score', loop='joke')
SEALS = {S['ima']: '1 O ÍMÃ', S['pista']: '2 A PISTA', S['jato']: '3 O JATO', S['mar']: '4 O TANQUE'}; SD = N.SEAL_DUR; T1, T2 = 'DE VOLTA PARA', 'O FUTURO 2'
LAB = [(0, g('O', 0) - .1 if g('O', 0) > 1 else g('Calma') - 2.6, T1, T2, 'white'), (g('Calma') - 2.6, g('Calma') - .1, 'CADÊ O SKATE?', None, 'acc'), (g('Calma') - .1, g('Só') - .1, 'ELE EXISTE!', None, 'acc'), (g('Só') - .1, g('Remo') - .2, 'PEGADINHA...', None, 'white'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['ima'], 'MEDIDOR: WATT', None, 'acc'),
       (S['ima'] + SD, i_('Dentro'), 'FLUTUA!', None, 'acc'), (i_('Dentro'), i_('E'), 'POR DENTRO', None, 'white'), (i_('E'), S['pista'], '-197 GRAUS', None, 'acc'),
       (S['pista'] + SD, p_('Saiu'), 'O SEGREDO', None, 'white'), (p_('Saiu'), p_('E', 1), 'SEM ÍMÃ, CAI', None, 'acc'), (p_('E', 1), S['jato'], '10 A 20 MIN', None, 'acc'),
       (S['jato'] + SD, j_('trinta'), 'SEM PISTA!', None, 'white'), (j_('trinta'), S['mar'], '35 KM NO MAR', None, 'acc'),
       (S['mar'] + SD, m_('Na'), 'PARADA NO BARCO', None, 'white'), (m_('Na'), S['placar'], 'TCHIBUM!', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('ficou') - .1, 'TESTE REAL', None, 'white'), (l_('ficou') - .1, l_('E', 1), 'CADÊ O REMO?', None, 'acc'), (l_('E', 1), D - LOOPEND, 'ÍMÃ OU JATO?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .6), (g('cadê'), .2), (g('existe'), .85), (g('pegadinha'), .5), (i_('flutua'), .9), (p_('Saiu'), .25), (j_('atravessou'), .9), (m_('bebe'), .5), (m_('errou'), .2), (n_('possível'), .85)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('voador'), g('existe'), g('Uót'), i_('flutua'), i_('duzentos'), p_('Saiu'), j_('atravessou'), m_('Tchibum'), n_('possível'), l_('ficou'), l_('Comenta')]

# ---------------- cenários ----------------
def base(topo): im = C.novo_fundo(topo); im[140:] = K['ceu']; im[236:] = K['ceu2']; return im
def nuvens(im, L):
    for x, y, r in L: disc(im, x, y, r, K['nuv']); disc(im, x + r, y + 3, r * .8, K['nuv']); disc(im, x - r, y + 4, r * .7, K['nuv'])
def _torres(seed, col, h0, h1, jan):
    a = np.zeros((AH, AW, 3), np.uint8); r = np.random.default_rng(seed); x = 0
    while x < AW - 20:
        w = int(r.integers(24, 42)); h = int(r.integers(h0, h1)); rect(a, x, GROUND - h, w, h, K[col]); disc(a, x + w // 2, GROUND - h, w // 2 - 2, K[col])
        if jan:
            for y in range(GROUND - h + 6, GROUND - 6, 12): rect(a, x + 4, y, w - 8, 4, K['jan'])
        x += w + 6
    return a
FA, FB = _torres(3, 'pred2', 90, 150, 0), _torres(7, 'pred', 40, 100, 1)
def rolar(img, d, v=(.3, .8)):
    for im, k in ((FA, v[0]), (FB, v[1])): r = np.roll(im, -int(d * k), 1); m = r.any(-1); img[m] = r[m]
def chao(img, d, c='piso', c2='piso2'):
    img[GROUND:] = K[c]; img[GROUND:GROUND + 4] = K[c2]
    for x in range(-int(d) % 60 - 60, AW, 60): rect(img, x, GROUND + 60, 30, 5, K[c2])
def rua(d): im = BG['ceu'].copy(); rolar(im, d); chao(im, d); return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
_c = base('#1c4a70'); nuvens(_c, [(52, 170, 12), (176, 206, 9)]); BG = dict(ceu=_c, lab=lab())
def mar(t, d=0):
    im = BG['ceu'].copy(); im[262:] = K['mar2']; im[300:] = K['mar']
    for j in range(40): x = (j * 47 - d - t * 9) % 300 - 15; rect(im, x, 268 + (j * 29) % 200, 9 + j % 3 * 5, 1, K['mar3'])
    return im
PY = GROUND - 34
def pista(img, d=0, x1=AW, raio=False):
    """piso de madeira com ímãs escondidos embaixo"""
    x1 = int(min(AW, x1)); 
    if x1 <= 0: return
    img[PY:480, :x1] = K['mad0']; rect(img, 0, PY, x1, 9, K['mad2']); rect(img, 0, PY + 9, x1, 2, K['ink'])
    for x in range(-int(d) % 34 - 34, x1, 34): rect(img, x, PY, 1, 9, K['mad'])
    if raio:
        rect(img, 0, PY + 11, x1, 21, K['st0'])
        for x in range(-int(d) % 34 - 34, x1, 34): rect(img, x + 2, PY + 14, 15, 14, K['ima']); rect(img, x + 17, PY + 14, 15, 14, K['azul'])

# ---------------- skates ----------------
def skate(img, cx, y, t, w=58, gelo=False, tilt=0):
    """prancha rosa com listra amarela e duas bases redondas; y = parte de cima"""
    h = w / 2; f = lambda u: y + tilt * u
    C.poli(img, [(cx - h - 5, f(-1) - 5), (cx - h + 5, f(-.8)), (cx + h - 5, f(.8)), (cx + h + 5, f(1) - 5), (cx + h + 2, f(1)), (cx + h - 7, f(.8) + 6), (cx - h + 7, f(-.8) + 6), (cx - h - 2, f(-1))], K['rosa'], K['ink']); line(img, cx - h + 6, f(-.8) + 3, cx + h - 6, f(.8) + 3, K['amar'], 1)
    for sg in (-1, 1): x = cx + sg * h * .55; yy_ = f(sg * .55) + 7; rect(img, x - 8, yy_ - 1, 16, 5, K['ink']); rect(img, x - 7, yy_, 14, 3, K['gelo'] if int(t * 12) % 2 or gelo else K['mar3'])
    if gelo:
        for j in range(12): q = (t * 1.1 + j / 12) % 1; x = cx + (j * 37 % w) - h - 16 * q; disc(img, x, y + 12 + 8 * q, 4 * (1 - q) + 1, K['nuv'])
    return (cx - h - 6, y - 6, cx + h + 6, y + 13)
RIDE = P(legL=(.55, .25, .6), legR=(-.25, .25, .6), armL=(.5, 1.15, .3), armR=(.3, 1.2, .35), chest=(.12, .1, 0), head=(-.05, .1, 0), hips_y=-3.)
def surfa(img, s, x, y, t, build=C.remo, gelo=False, pose=None, w=58, tilt=0):
    y = y + (1 if int(t * 6) % 2 else 0); p = pose or dict(RIDE, armL=(.5 + .12 * math.sin(t * 5), 1.15, .3), armR=(.3 - .12 * math.sin(t * 5), 1.2, .35)); s.add(skate(img, x, y, t, w, gelo, tilt)); inf, bb = C.putc(img, p, x, y + 1, R, build=build, shadow=False); s.add(bb); return inf
def sombra(img, x, w=50, y=GROUND):
    m = (((xx - x) / (w / 2)) ** 2 + ((yy - y - 3) / 3.) ** 2) < 1; C.mistura(img, m, K['ink'], .35)
def prancha(img, x, y, t, liga=True):
    """prancha a jato: caixa com turbinas e fogo"""
    rect(img, x - 25, y - 1, 50, 12, K['ink']); rect(img, x - 24, y, 48, 10, K['metal']); rect(img, x - 24, y, 48, 3, K['metal2'])
    for k in range(5):
        a = x - 20 + k * 9; rect(img, a, y + 10, 6, 5, K['ink'])
        if liga: h = 11 + (int(t * 12) * 7 + k * 5) % 8; C.poli(img, [(a - 1, y + 15), (a + 6, y + 15), (a + 2.5, y + 15 + h)], K['chama']); C.poli(img, [(a + 1, y + 15), (a + 5, y + 15), (a + 2.5, y + 14 + h * .55)], K['chama2'])
    return (x - 26, y - 2, x + 26, y + 28)
JET = P(legL=(.12, .2, .2), legR=(.05, .2, .2), armL=(.15, .5, .3), armR=(.1, .55, .3), chest=(.22, 0, 0), head=(-.15, 0, 0))
def voaJato(img, s, x, y, t, liga=True): s.add(prancha(img, x, y, t, liga)); s.add(C.putc(img, dict(JET, armL=(.15 + .1 * math.sin(t * 6), .5, .3)), x, y + 1, R, build=PIL, shadow=False, rot=0)[1])
def barco(img, x, y, t):
    y += int(2 * math.sin(t * 3)); C.poli(img, [(x - 50, y), (x + 50, y), (x + 38, y + 24), (x - 40, y + 24)], K['casco'], K['ink']); rect(img, x - 49, y + 3, 96, 4, K['nuv']); rect(img, x + 22, y - 24, 20, 24, K['ink']); rect(img, x + 23, y - 23, 18, 23, K['nuv']); rect(img, x + 26, y - 19, 12, 8, K['azul']); return y
def tanque(img, x, y, v, acc): 
    rect(img, x - 1, y - 1, 24, 72, K['ink']); rect(img, x, y, 22, 70, K['st1']); h = int(66 * cl(v)); rect(img, x + 2, y + 68 - h, 18, h, K['vm2'] if v < .3 else acc); b = panel(img, 'TANQUE', x - 26, y + 74, K['white']); return (min(x - 1, b[0]), y - 1, max(x + 23, b[2]), b[3])
def agua(img, x, y, u):
    for j in range(16): a = math.pi * (j + .5) / 16; q = cl(u / .9); r = 60 * q; disc(img, x + math.cos(a) * r, y - math.sin(a) * r * 1.3 + 60 * q * q, max(1, 5 * (1 - q)), K['mar3'] if j % 2 else K['nuv'])
def vento(img, t, n=8, v=320):
    for j in range(n): rect(img, 300 - (j * 61 + t * v) % 340, 156 + (j * 47) % 170, 20, 1, K['nuv'])
def capa(img, x, y, t):
    """supercondutor travado no ar sobre o ímã"""
    rect(img, x - 38, y + 40, 76, 18, K['ink']); rect(img, x - 37, y + 41, 37, 16, K['ima']); rect(img, x, y + 41, 37, 16, K['azul']); yb = y + (1 if int(t * 5) % 2 else 0); rect(img, x - 22, yb - 1, 44, 16, K['ink']); rect(img, x - 21, yb, 42, 14, K['st1']); rect(img, x - 21, yb, 42, 4, K['gelo'])
    for j in range(12): q = (t * .9 + j / 12) % 1; disc(img, x - 20 + j * 37 % 42 + 6 * math.sin(j), yb + 14 + 18 * q, 4 * (1 - q) + 1, K['nuv'])
    for k in range(3): line(img, x - 12 + k * 12, y + 20, x - 12 + k * 12, y + 34, K['amar'], 1)
    return (x - 39, y - 2, x + 39, y + 59)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    if cena == 'gancho' or t >= D - LOOPEND:
        tt = ta; tO = g('Calma') - 2.6; tC = g('Calma') - .1; tS = g('Só') - .1; tR = g('Remo') - .15
        if tt < tO:
            img = rua(tt * 130 + 400); vento(img, tt); sombra(img, 116); surfa(img, s, 116, GROUND - 40 - 8 * math.sin(tt * 3), tt); s.humor = 'wow'
            if g('quinze') - .2 <= tt: s.add(panel(img, '2015', 40, 164, acc))
            if g('voador') - .3 <= tt < g('voador') + .6: s.pun = (116, 262)
        elif tt < tC:
            img = rua(400 + tO * 130); s.add(C.putc(img, pose_for('shrug', t - tO, t), 100, GROUND, R)[1]); ano = 2015 + int(11 * ease(cl((t - tO) / 1.1))); s.add(panel(img, str(ano), 150, 220, acc)); s.humor = 'squint'
            x = 178; rect(img, x - 18, 300, 4, 40, K['br0']) if False else None
        elif tt < tS:
            img = rua(400 + tO * 130); k = eout(cl((t - tC) / .6)); x = lerp(-60, 60, k) if False else 160; y = lerp(150, GROUND - 26, k); s.add(C.putc(img, pose_for('recoil', t - tC, t) if t < g('existe') else C.apontar(t, g('existe')), 66, GROUND, R)[1]); sombra(img, x, 50 * k); s.add(skate(img, x, y + 2 * math.sin(t * 5), t, gelo=True)); s.humor = 'wow'
            if g('existe') - .1 <= t: s.pun = (134, 292)
        elif tt < tR:
            img = rua(400 + tO * 130); u = t - tS; tp = g('pegadinha'); s.add(C.putc(img, pose_for('look', t, t), 66, GROUND, R)[1]); sombra(img, 160); s.add(skate(img, 160, GROUND - 24, t, gelo=True)); s.humor = 'squint'; s.add(panel(img, 'PEGADINHA?', 90, 212, K['vm2'])) if t > tp - .1 else None
        else:
            img = rua(400 + tO * 130); u = g('Uót') - .2; sombra(img, 80); surfa(img, s, 84, GROUND - 24, t, pose=C.waving(t) if t < u else C.apontar(t, u)); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'ima':
        tD = i_('Dentro') - .1; tE = i_('E') - .1
        if t < tD:
            d = (t - S['ima']) * 90; img = BG['ceu'].copy(); rolar(img, d); pista(img, d); sombra(img, 112, 56, PY + 1); surfa(img, s, 112, PY - 20, t, gelo=True); s.humor = 'wow'
            if i_('flutua') - .1 <= t < i_('flutua') + .9: s.pun = (112, 262)
            if t < i_('flutua') - .1 and t > S['ima'] + SD: s.add(panel(img, '2015', 40, 164, acc))
        else:
            img = BG['lab'].copy(); s.add(capa(img, 146, 246, t)); s.add(C.putc(img, C.apontar(t, tD) if t < tE else pose_for('strain', t, t), 54, GROUND, R)[1]); rect(img, 100, 304, 92, 5, K['br1']); rect(img, 108, 309, 4, 31, K['br0']); rect(img, 180, 309, 4, 31, K['br0'])
            if (i_('supercondutor') - .1 < t < i_('travado') - .1) or i_('travado') + .9 <= t < tE: s.add(panel(img, 'SUPERCONDUTOR', 82, 214, acc))
            if t > i_('ímã') - .1 and t < tE: s.add(panel(img, 'ÍMÃ', 194, 284, K['vm2']))
            if i_('travado') - .1 <= t < i_('travado') + .9: s.pun = (146, 264)
            if t >= tE:
                q = ease(cl((t - tE) / (i_('duzentos') - tE + .3))); v = int(lerp(20, -197, q)); rect(img, 196, 176, 14, 68, K['ink']); rect(img, 198, 178, 10, 64, K['white']); h = int(56 * (1 - q) + 4); rect(img, 200, 240 - h, 6, h, K['vm2'] if v > 0 else K['azul']); disc(img, 203, 246, 8, K['vm2'] if v > 0 else K['azul'], K['ink']); s.add((195, 175, 212, 255)); s.add(panel(img, f'{v} GRAUS', 78, 196, acc)); s.humor = 'wow'; s.tremer = 1 if q > .9 else 0
                for j in range(14): x = 40 + (j * 41) % 180; y = 150 + (t * 34 + j * 29) % 180; rect(img, x, y, 2, 2, K['nuv'])
    elif cena == 'pista':
        tS = p_('Saiu') - .1; tG = p_('E', 1) - .1; te = p_('esconderam') - .1
        if t < tS:
            d = (t - S['pista']) * 70; img = BG['ceu'].copy(); rolar(img, d); r = t > te; pista(img, d, raio=r); sombra(img, 112, 56, PY + 1); surfa(img, s, 112, PY - 20, t, gelo=True)
            if t > te: s.humor = 'wow'
            if te <= t < te + 1.: s.pun = (112, 290)
            if t > p_('duzentos') - .1: s.add(panel(img, '200 M DE ÍMÃ', 40, 164, acc))
        elif t < tG:
            img = BG['ceu'].copy(); rolar(img, 230); chao(img, 0); pista(img, 0, 96, True); k = cl((t - tS) / .7); hit = p_('acabou') - .1; q = cl((t - hit) / .25) ** 2 if t > hit else 0; x = lerp(40, 148, k); y = lerp(PY - 20, GROUND - 11, q); u = t - hit
            if u < .27: surfa(img, s, x, y, t, gelo=True)
            else: s.add(skate(img, x, y, t)); s.add(C.putc(img, pose_for('recoil', u - .27, t), x + 6, GROUND - 10, R, shadow=False)[1])
            s.tremer = 3 if .25 < u < .5 else 0; s.humor = 'squint' if u > 0 else 'ok'
            if .1 < u < 1: s.pun = (140, 292)
        else:
            img = BG['ceu'].copy(); rolar(img, 230); pista(img, 0, raio=True); tb = p_('desce') - .1; k = cl((t - tG) / (tb - tG)); q = ease(cl((t - tb) / .7)); y = lerp(PY - 20, PY - 11, q); sombra(img, 100, 56, PY + 1); surfa(img, s, 100, y, t, gelo=q < .5, pose=breathe(IDLE, t) if q < 1 else pose_for('shrug', t - tb, t)); s.add(C.relogio(img, 186, 222, 24, k * 12, acc) or (160, 196, 212, 248))
            if t > p_('dez') - .1: s.add(panel(img, '10 A 20 MIN', 118, 256, acc))
            s.humor = 'squint' if q > 0 else 'ok'
    elif cena == 'jato':
        tA = j_('Em') - .15
        if t < tA:
            img = rua(300); s.add(C.putc(img, pose_for('shrug', t, t) if t < j_('jato') - .3 else pose_for('recoil', t - j_('jato') + .3, t), 54, GROUND, R)[1]); u = t - j_('jato') + .35
            if u > 0: y = GROUND - 16 - 34 * ease(cl(u / .8)); s.add(prancha(img, 156, y, t)); s.humor = 'wow'; s.tremer = 1 if u < .7 else 0
            else: s.add(prancha(img, 156, GROUND - 16, t, False))
            if 0 < u < .9: s.pun = (150, 288)
        else:
            d = (t - tA) * 120; img = mar(t, d); vento(img, t, 10, 420); kf = cl((t - tA) / 1.6); x0 = -60 - d * .8 + 60
            if x0 > -120: C.poli(img, [(x0 - 60, 262), (x0 - 60, 220), (x0 + 60, 224), (x0 + 74, 262)], K['falesia'], None); rect(img, x0 - 60, 216, 120, 6, K['grama'])
            ti = j_('Inglaterra') - .3
            if t > ti: xe = lerp(300, 190, ease(cl((t - ti) / 1.4))); C.poli(img, [(xe - 14, 264), (xe, 214), (AW + 10, 208), (AW + 10, 264)], K['falesia'], None); C.poli(img, [(xe, 214), (AW + 10, 208), (AW + 10, 202), (xe + 4, 208)], K['grama'], None)
            voaJato(img, s, 104, 292 + 5 * math.sin(t * 2.2), t); s.humor = 'wow'
            if t > j_('trinta') - .1: s.add(panel(img, '35 KM', 36, 164, acc))
            if t > j_('vinte') - .1: s.add(panel(img, '22 MIN', 118, 164, K['white']))
            if j_('turbinas') - .3 <= t < j_('turbinas') + .7: s.pun = (104, 284)
    elif cena == 'mar':
        tB = m_('pousar') - .5; tN = m_('Na') - .1; tT = m_('Tchibum') - .1
        if t < tB:
            img = mar(t, t * 110); vento(img, t, 8, 380); v = lerp(1, .08, cl((t - S['mar'] - .5) / (tB - S['mar'] - .8))); voaJato(img, s, 92, 292 + 4 * math.sin(t * 2.2), t); s.add(tanque(img, 184, 196, v, acc)); s.humor = 'squint' if v < .4 else 'ok'
            if m_('dez') <= t < m_('dez') + .7: s.pun = (178, 236)
        elif t < tN:
            img = mar(t); yb = barco(img, 118, 312, t); k = ease(cl((t - tB) / 1.)); x = lerp(40, 104, k); y = lerp(230, yb - 12, k); voaJato(img, s, x, y, t, k < 1); v = .08 + .9 * ease(cl((t - m_('encher')) / .8)); s.add(tanque(img, 192, 186, v, acc)); s.humor = 'wow' if v > .5 else 'ok'
            if k >= 1: line(img, 126, yb - 6, 134, yb - 4, K['ink'], 2)
        else:
            img = mar(t); ta_ = m_('errou') - .2; k = cl((t - tN) / (tT - tN)); yb = barco(img, 88, 312, t); u = t - tT
            if u < 0: x = lerp(30, 176, ease(k)); y = lerp(220, 268, k) + (30 * cl((t - ta_ - .6) / (tT - ta_ - .6)) ** 2 if t > ta_ + .6 else 0); voaJato(img, s, x, y, t, t < ta_ + .5); s.humor = 'wow'
            else:
                q = ease(cl((u - .4) / .5)); y = lerp(400, GROUND + 30, q); bb = C.putc(img, C.waving(t), 178, y, R, build=PIL, shadow=False)[1] if q > 0 else (160, 300, 196, 308); s.add((bb[0], min(bb[1], 300), bb[2], 308)); b = mar(t); img[308:] = np.where((xx[308:] < 140)[..., None], img[308:], b[308:]); barco(img, 88, 312, t); agua(img, 178, 306, u) if u < .9 else None
                for r in (18, 26): 
                    for a in range(0, 360, 10): rect(img, 178 + r * math.cos(a) * 1.2, 309 + r * .2 * math.sin(a), 3, 1, K['nuv'])
                s.tremer = 3 if u < .3 else 0; s.humor = 'squint'
                if u < 1.: s.pun = (166, 288)
    elif cena == 'placar':
        img = rua(300); tP = n_('possível'); hot = t < tP + .75; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else C.waving(t), 46, GROUND, R)[1])
        if t >= tP: s.add(C.carimbo(img, 'POSSÍVEL!', 148 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2 if hot else 3, K['vd'])); s.humor = 'wow'
        if tP <= t and hot: s.pun = (148, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('pista') - .4: s.add(panel(img, 'ÍMÃ: PISTA', 80, 206, acc)); s.add(skate(img, 176, 236, t, 40, True))
        if t > n_('combustível') - .3: s.add(panel(img, 'JATO: TANQUE', 80, 262, hx('#ff9a4a'))); s.add(prancha(img, 176, 288, t))
    else:
        tP = l_('pulou') - .2; tF = l_('pista') + .15; tE = l_('E', 1) - .1; img = BG['ceu'].copy(); rolar(img, 230); chao(img, 0)
        if t < tP: d = (t - S['loop']) * 90; img = BG['ceu'].copy(); rolar(img, d); pista(img, d, raio=True); sombra(img, 80, 56, PY + 1); surfa(img, s, 80, PY - 20, t, gelo=True); s.humor = 'ok'
        elif t < tE:                                                          # o skate cai e trava; o Remo voa e entra de cabeça na lixeira
            pista(img, 0, 90, True); k = cl((t - tP) / (tF - tP)); x = lerp(70, 118, k); yk = lerp(PY - 20, GROUND - 11, k * k) - 30 * math.sin(math.pi * k); u = t - tF; bx = 196
            if u < 0: surfa(img, s, x, yk, t, gelo=True, pose=pose_for('hop', t, t))
            else:
                s.add(skate(img, 118, GROUND - 11, t)); q = cl(u / .75)
                if q < 1: s.add(C.put(img, C.remo, pose_for('hop', t, t), lerp(126, bx, q), lerp(GROUND - 10, GROUND - 20, q) - 46 * math.sin(math.pi * q), scale=R, rot=[0, 3, 3, 2][int(q * 3.99)], shadow=False)[1])
                else: s.add(C.put(img, C.remo, P(legL=(.5 * math.sin(t * 9), .2, .5), legR=(-.5 * math.sin(t * 9), .2, .5)), bx, GROUND - 6, scale=R, rot=2, shadow=False)[1])
                s.tremer = 3 if u < .25 or .75 < u < 1. else 0; s.humor = 'wow' if u < 1.4 else 'squint'
                if .75 < u < 1.9: s.pun = (166, 288)
            C.poli(img, [(bx - 19, GROUND - 42), (bx + 19, GROUND - 42), (bx + 15, GROUND), (bx - 15, GROUND)], K['metal'], K['ink']); rect(img, bx - 21, GROUND - 45, 42, 5, K['ink']); rect(img, bx - 20, GROUND - 44, 40, 3, K['metal2'])
            for j in (-8, 0, 8): rect(img, bx + j - 1, GROUND - 36, 2, 30, K['metal2'])
        else:
            c = l_('Comenta'); a = l_('ímã', 1) - .3; b = l_('jato') - .3; s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 122, GROUND, R, yaw=0.)[1])
            for x, tx, lbl, col, f in ((56, a, 'ÍMÃ?', acc, 0), (190, b, 'JATO?', hx('#ff9a4a'), 1)):
                y = GROUND - 26 - (14 * ease(cl((t - tx) / .3)) if t > tx else 0) + 2 * math.sin(t * 4 + f)
                s.add(prancha(img, x, y, t) if f else skate(img, x, y, t, 50, True))
                if t > tx: s.add(panel(img, lbl, x - (tw(lbl, 2) + 10) // 2, 258, col))
            s.humor = 'wow'
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
