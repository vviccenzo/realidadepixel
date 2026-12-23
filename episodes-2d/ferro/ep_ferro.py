"""Homem de Ferro: dá pra voar de armadura? Obra citada no nome; armadura verde-petróleo e traje de desenho nosso, sem marca."""
from objetos import *
C.cores({**OBJ, **dict(ceuT='#f0a880', ceuT2='#f8d0a0', ceuT0='#c87888', pr='#4c4870', pr2='#686498', tet='#7c5464', tet2='#a47480', tur='#8c98a8', tur2='#c8d0dc', tur0='#4c5464', lago='#3c84c0', lago2='#6cacdc', lago3='#a4d0ec', car='#d04c3c', car2='#f08068', asf='#545c6c', faixa='#f0d060', gal='#d84c34', gal2='#f08860', gal0='#8c2c20', mapa='#98cc88', mapa2='#c8e4b0', rua='#f0ead0', ago='#7c8698', ago2='#b0bccc', ago3='#dce4ec', pla='#a87048', pla2='#d0a070', elA0='#1c7c7c', elA1='#30b0a4', elA2='#88e4d4', elA3='#e4fff8', visA='#e89858', visA2='#ffd0a0', elB0='#a8b4c4', elB1='#e4e8f0', elB2='#ffffff', elB3='#ffffff', visB='#28344c', visB2='#5c7ca8')})
C.material('pet', ['#104c50', '#1c7c7c', '#30b0a4', '#88e4d4']); C.material('gra', ['#2c3440', '#485464', '#6c7c90', '#a0b0c0']); C.material('cobre', ['#74381c', '#b86434', '#e89858', '#ffd0a0']); ARM = C.variante('armadura', {'preto': 'gra', 'preto2': 'pet', 'cabelo': 'pet', 'barba': 'pet', 'pele': 'gra', '*': 'cobre'})
C.material('capb', ['#8c98a8', '#c8d0dc', '#f0f4f8', '#ffffff']); C.material('macac', ['#1c3468', '#3058a8', '#5c88d4', '#a0c0f0']); PIL = C.variante('piloto', {'preto2': 'macac', 'preto': 'macac', 'cabelo': 'capb', 'barba': 'capb', 'pele': 'macac'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, r_, q_, k_, n_, l_ = [_w(k) for k in ('gancho', 'traje', 'recorde', 'tanque', 'casca', 'placar', 'loop')]
ACCS = dict(hook='#4ce0cc', ch1='#ffc04a', ch2='#7cc0ff', ch3='#ff8a5a', ch4='#c0ccdc', score='#ffd34d', joke='#4ce0cc')
CH = dict(gancho='hook', traje='ch1', recorde='ch2', tanque='ch3', casca='ch4', placar='score', loop='joke')
SEALS = {S['traje']: '1 O TRAJE', S['recorde']: '2 O RECORDE', S['tanque']: '3 O TANQUE', S['casca']: '4 A CASCA'}; SD = N.SEAL_DUR; T1, T2 = 'HOMEM DE FERRO', 'DÁ PRA VOAR?'
LAB = [(0, g('Já') - .1, T1, T2, 'white'), (g('Já') - .1, g('Remo') - .2, 'JÁ EXISTE!', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['traje'], 'MEDIDOR: WATT', None, 'acc'),
       (S['traje'] + SD, a_('Juntas') - .1, '5 TURBINAS', None, 'acc'), (a_('Juntas') - .1, a_('asa') - .5, 'A FORÇA', None, 'white'), (a_('asa') - .5, S['recorde'], 'SEM ASA!', None, 'acc'),
       (S['recorde'] + SD, S['tanque'], 'O MAIS RÁPIDO', None, 'white'),
       (S['tanque'] + SD, q_('Nessa') - .1, 'BEBE MUITO', None, 'white'), (q_('Nessa') - .1, q_('Quer') - .1, 'ATÉ ONDE VAI?', None, 'acc'), (q_('Quer') - .1, S['casca'], 'MAIS TANQUE?', None, 'white'),
       (S['casca'] + SD, k_('Uma') - .1, 'O EMPURRÃO', None, 'acc'), (k_('Uma') - .1, k_('Sobram') - .1, '1 CM DE AÇO', None, 'white'), (k_('Sobram') - .1, S['placar'], 'SOBRA POUCO', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('armadura') - .2, 'TESTE REAL', None, 'white'), (l_('armadura') - .2, l_('você') - .2, 'FOI SOZINHA!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .7), (g('Dá'), .4), (g('voa'), .85), (r_('cento'), .9), (q_('acabou'), .4), (k_('cento', 1), .15), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('voando'), g('voa'), g('Uót'), a_('mil'), a_('empurrão'), r_('cento'), r_('Passa'), q_('acabou'), k_('cento', 1), k_('onze'), n_('parte'), l_('armadura'), l_('Comenta')]

def tarde():
    im = C.novo_fundo('#3c2438'); im[140:] = K['ceuT0']; im[178:] = K['ceuT']; im[236:] = K['ceuT2']; disc(im, 44, 232, 20, K['fogo2']); return im
def campo():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[236:] = K['dia2']; [disc(im, x, y, r, K['nuv']) for x, y, r in ((150, 176, 8), (164, 172, 12), (180, 177, 8))]; im[(yy > 304 - 12 * np.sin(xx * .024)) & (yy < GROUND)] = K['gra2']; im[GROUND:] = K['gra']; im[GROUND:GROUND + 3] = K['gra2']; return im
BG = dict(tarde=tarde(), campo=campo(), lab=lab(), quintal=quintal())
def telhados(img, d, base=346):
    """cidade passando por baixo, vista do alto do voo"""
    for camada, (v, c, c2, hh) in enumerate(((.5, 'pr2', 'jan', 74), (1., 'pr', 'jan', 44))):
        for j in range(9):
            w = 38; x = (j * w - d * v) % (9 * w) - 50; h = hh + (j * 37 + camada * 11) % 34; rect(img, x, base - h, w - 3, h + 134, K['ink']); rect(img, x + 1, base - h + 1, w - 5, h + 133, K[c]); [rect(img, x + 6 + q * 9, base - h + 8 + e * 12, 4, 6, K[c2] if (q + e * 2 + j) % 3 else K['ink']) for q in range(3) for e in range(14)]
            if j % 3 == 0: rect(img, x + 10, base - h - 12, 14, 12, K['ink']); rect(img, x + 11, base - h - 11, 12, 11, K['tet2'])
def chama(img, x, y, L, t, a=1.5708, w=5.):
    if L < 2: return
    L *= .85 + .3 * ((math.sin(t * 40 + x) + 1) / 2); n = max(4, int(L / 2))
    for c, k, ww in (('fogo', 1, 1.), ('fogo2', .72, .75), ('white', .4, .5)):
        for j in range(n): u = j / n * k; X, Y = x + L * u * math.cos(a), y + L * u * math.sin(a); Y > 141 and disc(img, X, Y, max(.8, w * ww * (1 - u / k * .85)), K[c])
VOO = P(armL=(.3, .3, .1), armR=(.15, .35, .1), legL=(-.05, .06, .15), legR=(-.12, .06, .25), chest=(.05, 0, 0)); PE = P(armL=(.25, .28, .1), armR=(.1, .3, .1))
def elmo(img, J, build, e=1.):
    """capacete fechado: casco redondo, viseira única de canto arredondado e queixo; segue a cabeça e o pescoço"""
    x, y = J['head']; r = 10.2 * e; cx, cy = x + .5 * e, y - .5 * e; c0, c1, c2, c3 = [K[k] for k in (('elA0', 'elA1', 'elA2', 'elA3') if build is ARM else ('elB0', 'elB1', 'elB2', 'elB3'))]; v = yy >= 140
    d = np.hypot((xx - cx) / 1., (yy - cy) / 1.08); q = (np.abs(xx - cx - 1.5 * e) < 6.2 * e) & (yy > cy + 4 * e) & (yy < cy + 12 * e); m = (d < r) | q; mo = (d < r + 1.3) | ((np.abs(xx - cx - 1.5 * e) < 7.5 * e) & (yy > cy + 4 * e) & (yy < cy + 13.2 * e))
    img[mo & v] = K['ink']; img[m & v] = c1; img[m & v & (xx - cx + (yy - cy) * .5 > 5 * e)] = c0; img[m & v & (xx - cx + (yy - cy) * .8 < -4.5 * e)] = c2; img[(np.hypot(xx - cx + 4 * e, yy - cy + 6 * e) < 2 * e) & v] = c3
    a = np.hypot(np.maximum(np.abs(xx - cx - 4.2 * e) - 2.8 * e, 0), np.maximum(np.abs(yy - cy - .6 * e) - .8 * e, 0)); img[(a < 3.5 * e) & mo & v] = K['ink']; img[(a < 2.4 * e) & m & v] = K['visA'] if build is ARM else K['visB']; img[(a < 2.4 * e) & m & v & (yy < cy - .4 * e)] = K['visA2'] if build is ARM else K['visB2']
def pc(img, p, x, y=GROUND, sc=R, yaw=None, build=C.remo, **k):
    J, bb = C.putc(img, p, x, y, sc, yaw=yaw, build=build, **k)
    if build in (ARM, PIL): elmo(img, J, build, sc / .84)
    return J, bb
def voador(img, x, y, t, build, fogo=1., p=None, inc=0., turb=True, scale=R, mira=1.5708, costas=True):
    """personagem com jatos nos braços e nas costas; y = pés; inc = inclinação em graus"""
    def des(b):
        J, bb = pc(b, p or breathe(VOO, t), x, y, scale, build=build, shadow=False); k = scale / .84
        if costas: cx, cy = J['chest'][0] - 11 * k, J['chest'][1] + 2; rect(b, cx - 6 * k, cy - 9 * k, 11 * k, 19 * k, K['ink']); rect(b, cx - 5 * k, cy - 8 * k, 9 * k, 17 * k, K['tur']); rect(b, cx - 5 * k, cy - 8 * k, 3 * k, 17 * k, K['tur2']); chama(b, cx - .5, cy + 11 * k, 26 * fogo * k, t, mira, 4 * k); 
        for w in ('wrR', 'wrL'):
            hx_, hy_ = J[w]
            for q in ((-4, 4) if turb else (0,)): rect(b, hx_ + (q - 3.5) * k, hy_ - 7 * k, 7 * k, 15 * k, K['ink']); rect(b, hx_ + (q - 2.5) * k, hy_ - 6 * k, 5 * k, 13 * k, K['tur']); rect(b, hx_ + (q - 2.5) * k, hy_ - 6 * k, 2 * k, 13 * k, K['tur2']); chama(b, hx_ + q * k, hy_ + 9 * k, 28 * fogo * k, t + q, mira, 3.6 * k)
    return girado(img, des, x, y - 40 * scale / .84, inc)
def carro(img, x, y, t, c='car', c2='car2', s=1.):
    q = lambda *p: [(x + a * s, y + b * s) for a, b in p]; C.poli(img, q((-22, -22), (-13, -35), (11, -35), (22, -22)), K['jan'] if False else K['lago3'], K['ink']); line(img, x, y - 34 * s, x, y - 22 * s, K['ink'], 2); C.poli(img, q((-44, -20), (-38, -24), (28, -23), (43, -18), (45, -8), (-44, -8)), K[c], K['ink']); rect(img, x - 42 * s, y - 20 * s, 70 * s, 3 * s, K[c2])
    for a in (-25, 26): disc(img, x + a * s, y - 8 * s, 9 * s, K['ink']); disc(img, x + a * s, y - 8 * s, 5 * s, K['ago2']); line(img, x + a * s, y - 8 * s, x + (a + 5 * math.cos(t * 20)) * s, y + (-8 + 5 * math.sin(t * 20)) * s, K['ink'], 1)
    return (x - 45 * s, y - 36 * s, x + 46 * s, y)
def mini(img, x, y, c): rect(img, x - 14, y - 9, 29, 8, K['ink']); rect(img, x - 13, y - 8, 27, 6, K[c]); rect(img, x - 8, y - 15, 17, 7, K['ink']); rect(img, x - 7, y - 14, 15, 6, K['lago3']); [disc(img, x + q, y - 2, 3.4, K['ink']) for q in (-8, 9)]
def galao(img, x, y, s=1., cheio=1.):
    rect(img, x - 17 * s, y - 40 * s, 34 * s, 40 * s, K['ink']); rect(img, x - 16 * s, y - 39 * s, 32 * s, 38 * s, K['gal']); rect(img, x - 16 * s, y - 39 * s, 5 * s, 38 * s, K['gal2']); rect(img, x - 10 * s, y - 48 * s, 20 * s, 9 * s, K['ink']); rect(img, x - 7 * s, y - 45 * s, 14 * s, 6 * s, K['ceuT2']); rect(img, x + 9 * s, y - 47 * s, 6 * s, 8 * s, K['ink']); line(img, x - 9 * s, y - 32 * s, x + 11 * s, y - 8 * s, K['gal0'], max(1, int(3 * s))); line(img, x + 11 * s, y - 32 * s, x - 9 * s, y - 8 * s, K['gal0'], max(1, int(3 * s))); return (x - 17 * s, y - 48 * s, x + 17 * s, y)
def placa(img, x, y, txt, lado): w = tw(txt, 2) + 14; rect(img, x - 3, y, 6, GROUND - y, K['ink']); rect(img, x - 2, y, 4, GROUND - y, K['pla']); pts = [(x - w / 2, y - 11), (x + w / 2, y - 11), (x + w / 2 + 9, y), (x + w / 2, y + 11), (x - w / 2, y + 11)]; pts = pts if lado > 0 else [(2 * x - a, b) for a, b in pts]; C.poli(img, pts, K['pla2'], K['ink']); draw_text(img, txt, int(x - tw(txt, 2) // 2), y - 7, K['ink'], 2); return (x - w / 2 - 9, y - 11, x + w / 2 + 9, y + 11)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bg = lambda k: BG[k].copy()
    def remo(img, p, x, b=C.remo, yaw=None): r = pc(img, p, x, GROUND, R, yaw=yaw, build=b); s.add(r[1]); return r[0]
    def inicio(img, tt): telhados(img, 200 + tt * 14); s.add(voador(img, 128, 292 - tt * 5 + 2 * math.sin(tt * 5), tt, ARM, 1.1, scale=1.05)); s.tremer = 1
    if cena == 'gancho':
        ts = g('sai') - .15; tD = g('Dá') - .1; tJ = g('Já') - .1; tso = g('só') - .2; tR = g('Remo') - .15; u = g('Uót') - .2; s.humor = 'wow'
        if t < ts: img = bg('tarde'); inicio(img, t)
        elif t < tD: img = bg('tarde'); v = t - ts; telhados(img, 226 + v * v * 90 + v * 60); [rect(img, AW - (t * 460 + j * 67) % (AW + 60), 150 + (j * 41) % 130, 40, 1, K['nuv']) for j in range(9)]; s.add(voador(img, 118 + 10 * math.sin(v), 270 + 4 * math.sin(t * 6), t, ARM, 1.4, None, min(52, v * 110), scale=1.0)); s.tremer = 2 if v < .3 else 0
        elif t < tJ: img = bg('tarde'); telhados(img, 700 + (t - tD) * 10); s.add(voador(img, 100, 286 + 4 * math.sin(t * 3), t, ARM, .9)); s.add(panel(img, '???', 158, 216, K['white'])); s.humor = 'squint'
        elif t < tR:
            img = bg('campo'); s.add(voador(img, 96, 310 + 5 * math.sin(t * 3) - 22 * ease(cl((t - tJ) / 1.)), t, PIL, 1.))
            if t > tso: s.add(C.relogio(img, 188, 236, 32, (t - tso) * 5, K['vm'])); s.add(panel(img, '4 MIN', 160, 284, acc))
        else: img = bg('campo'); J = remo(img, C.waving(t) if t < u else C.apontar(t, u), 70); s.add(pc(img, breathe(PE, t), 178, GROUND, R, build=ARM)[1]); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'traje':
        tS = a_('São') - .1; tJ = a_('Juntas') - .1; tm = a_('mais') - .1; tA = a_('asa') - .5; tq = a_('quem') - .1
        if t < tJ:
            img = bg('lab'); on = t > tS; k = 1.05; J, bb = pc(img, breathe(P(armL=(1.0, .7, .1), armR=(-.7, .7, .1)) if on else IDLE, t), 128, GROUND, k, build=PIL); s.add(bb); s.humor = 'wow' if on else 'ok'
            if on:
                n = 0; pts = [(J['wrR'][0] - 6, J['wrR'][1], 'duas'), (J['wrR'][0] + 6, J['wrR'][1], 'duas'), (J['wrL'][0] - 6, J['wrL'][1], 'cada'), (J['wrL'][0] + 6, J['wrL'][1], 'cada')]
                for x, y, w in pts:
                    v = t - a_(w) + .25
                    if v > 0: rect(img, x - 6, y - 12 - 20 * (1 - eout(cl(v / .2))), 12, 24, K['ink']); rect(img, x - 5, y - 11 - 20 * (1 - eout(cl(v / .2))), 10, 22, K['tur']); rect(img, x - 5, y - 11 - 20 * (1 - eout(cl(v / .2))), 3, 22, K['tur2']); n += 1
                v = t - a_('costas') + .3
                if v > 0: x, y = J['chest'][0] - 16, J['chest'][1] + 2; rect(img, x - 8, y - 15, 15, 30, K['ink']); rect(img, x - 7, y - 14, 13, 28, K['tur']); rect(img, x - 7, y - 14, 4, 28, K['tur2']); n += 1
                if n: tx = str(n); rect(img, 22, 178, 40, 46, K['ink']); rect(img, 24, 180, 36, 42, K['esp0']); draw_text(img, tx, 42 - tw(tx, 5) // 2, 184, acc, 5); s.add((22, 178, 62, 224))
        elif t < tm: img = bg('campo'); s.add(voador(img, 72, 316 + 4 * math.sin(t * 4), t, PIL, 1.2)); s.humor = 'wow'; t > a_('mil') - .15 and (s.add(panel(img, '1.050', 142, 214, acc)), s.add(panel(img, 'CAVALOS', 132, 240, K['white'])))
        elif t < tA: img = bg('campo'); n = 1 + int((t - tm) / .09); grade(img, 34, 216, 5, 2, 46, 48, min(10, n), lambda x, y: mini(img, x, y, ('car', 'lago', 'fogo2', 'ter')[(x // 7) % 4])); s.add((20, 200, 234, 268)); s.add(panel(img, '10 CARROS', 74, 296, acc)); s.humor = 'wow'; s.tremer = 1 if n < 10 else 0
        elif t < tq: img = bg('campo'); C.poli(img, [(60, 262), (178, 226), (196, 232), (120, 272)], K['ago2'], K['ink']); C.poli(img, [(60, 262), (178, 226), (184, 228), (70, 266)], K['ago3']); s.add((60, 226, 196, 272)); s.add(C.xis(img, 128, 248, 26)); s.humor = 'squint'
        else:
            img = bg('campo'); s.add(voador(img, 128, 292 + 5 * math.sin(t * 4), t, PIL, 1.3)); s.humor = 'wow'
            if t > a_('empurrão') - .2: [C.seta(img, x, 296 + 10 * ((t * 2) % 1), x, 322 + 10 * ((t * 2) % 1), acc, 4) for x in (78, 178)]; s.add(panel(img, 'EMPURRA', 152, 262, acc)) if False else None
    elif cena == 'recorde':
        tE = r_('Em') - .1; tP = r_('Passa') - .1; img = bg('campo'); v = t - S['recorde']
        if t < tP:
            img[286:] = K['lago']; img[286:289] = K['lago3']; [rect(img, AW - ((t * (260 + j % 3 * 60) + j * 53) % (AW + 60)), 296 + (j * 31) % 170, 26, 2, K['lago2']) for j in range(16)]; [(C.poli(img, [(X - 6, 300), (X, 284), (X + 6, 300)], K['fogo'], K['ink'])) for X in [AW - ((t * 300 + j * 150) % 320) for j in range(2)]]; [rect(img, AW - (t * 480 + j * 67) % (AW + 60), 150 + (j * 41) % 120, 40, 1, K['nuv']) for j in range(8)]
            s.add(voador(img, 92 + 6 * math.sin(t * 2), 262 + 3 * math.sin(t * 6), t, PIL, 1.5, None, 58)); s.humor = 'wow'
            if t > tE and t < r_('cento') - .2: s.add(panel(img, '2019', 176, 180, acc))
            if t > r_('cento') - .2: q = eout(cl((t - r_('cento') + .2) / 1.)); n = str(int(136 * q)); w = tw(n, 4); rect(img, 142, 176, 78, 36, K['ink']); draw_text(img, n, 181 - w // 2, 180, acc, 4); draw_text(img, 'KM/H', 181 - tw('KM/H', 2) // 2, 218, K['ink'], 2); s.add((142, 176, 220, 232))
        else:
            v = t - tP; rect(img, 0, GROUND - 26, AW, 26, K['asf']); [rect(img, AW - ((t * 380 + j * 60) % (AW + 60)), GROUND - 15, 30, 3, K['faixa']) for j in range(5)]; s.add(carro(img, lerp(140, 52, cl(v / 1.2)), GROUND - 4, t, s=1.)); s.add(voador(img, lerp(40, 172, ease(cl(v / 1.)) ), 262 + 3 * math.sin(t * 6), t, PIL, 1.5, None, 58)); s.humor = 'wow'
    elif cena == 'tanque':
        tA = q_('As') - .1; tQ = q_('quatro') - .3; tN = q_('Nessa') - .1; tac = q_('acabou') - .2; tq = q_('Quer') - .1; tL = q_('Leva') - .1; tS = q_('Só') - .1; s.humor = 'wow'
        if t < tA: img = bg('campo'); s.add(galao(img, 178, GROUND, 1.7)); remo(img, C.apontar(t, S['tanque']), 74); s.humor = 'ok'
        elif t < tN:
            img = bg('campo'); s.add(voador(img, 88, 306 + 4 * math.sin(t * 4), t, PIL, 1.3)); q = 1 - cl((t - tA) / (tN - tA)); rect(img, 172, 200, 46, 108, K['ink']); rect(img, 175, 203, 40, 102, K['ago3']); h = 100 * q; rect(img, 175, 304 - h, 40, h, K['gal'] if q < .3 else K['fogo']); rect(img, 184, 193, 22, 8, K['ink']); s.add((172, 193, 218, 308)); t > tQ and s.add(panel(img, '4 MIN', 164, 166, acc))
        elif t < tac:
            img = bg('campo'); img[140:346] = K['mapa']; [rect(img, 0, y, AW, 4, K['rua']) for y in range(158, 346, 32)]; [img.__setitem__((np.abs(xx - x - (yy - 240) * .2) < 2) & (yy > 140) & (yy < 346), K['rua']) for x in range(10, AW + 30, 40)]; img[(np.hypot(xx - 200, yy - 316) < 24) & (yy < 346)] = K['lago2']; q = ease(cl((t - tN - .3) / 1.3)); X, Y = lerp(48, 196, q), lerp(306, 196, q); line(img, 48, 306, X, Y, K['ink'], 6); line(img, 48, 306, X, Y, K['vm2'], 3); disc(img, 48, 306, 7, K['vm'], K['ink']); disc(img, X, Y, 7, K['fogo2'], K['ink']); s.add((40, 298, 56, 314)); s.add((X - 8, Y - 8, X + 8, Y + 8)); t > q_('nove') - .2 and s.add(panel(img, '9 KM', 64, 216, acc))
        elif t < tq: img = bg('campo'); v = t - tac; y = 262 + (min(78, 130 * v * v)); s.add(voador(img, 128, y, t, PIL, .5 if v < .15 else 0, P(armL=(2.3 + .4 * math.sin(t * 20), .5, .3), armR=(2.3 - .4 * math.sin(t * 20), .5, .3), legL=(.4, .2, .5), legR=(-.4, .2, .5)) if v < .8 else pose_for('recoil', .3, t))); s.add(panel(img, 'PUF!', 166, 220, K['white'])); s.tremer = 3 if .75 < v < 1. else 0; [disc(img, 128 + q_1 * 12, y - 50 - v * 30 - abs(q_1) * 4, 6, K['cz2']) for q_1 in (-1, 0, 1)] if v < .9 else None
        else:
            img = bg('campo'); n = 0 if t < tL else 1 + int(t > q_('mais', 1)) + int(t > q_('combustível')); af = ease(cl((t - tS) / 1.6)); y = lerp(290, GROUND - 2, af) + 3 * math.sin(t * 5) * (1 - af); [galao(img, 62 - (j % 2) * 26 + 4, y - 6 - (j // 2) * 40 + (0 if n else 0), .85) for j in range(n)]; n and s.add((22, y - 90, 80, y)); s.add(voador(img, 104, y, t, PIL, 1.3)); n and [line(img, 80, y - 26, 96, y - 40, K['ink'], 3)]
            if n: s.add(panel(img, 'MAIS PESO', 134, 226, acc)) if t > tS else s.add(panel(img, f'{n} TANQUE' + ('S' if n > 1 else ''), 134, 226, K['white']))
            if t > tS: C.seta(img, 186, 256, 186, 296, K['vm2'], 5)
    elif cena == 'casca':
        tA = k_('As') - .1; tU = k_('Uma') - .1; tc = k_('cento', 1) - .3; tS = k_('Sobram') - .1; tl = k_('pra') - .1; img = bg('lab'); s.humor = 'wow'; E = 150; esc = 1.25
        if t < tA: s.add(pc(img, breathe(PE, t), 176, GROUND, 1.0, build=ARM)[1]); remo(img, C.apontar(t, S['casca']), 76); s.humor = 'ok'
        else:
            q = eout(cl((t - k_('cento') + .3) / .7)) if t > k_('cento') - .3 else 0; H = 144 * q * .9
            if t < tU: s.add(voador(img, 70, 322 + 3 * math.sin(t * 5), t, PIL, 1.4)); 
            elif t < tS:
                u = t - tU; s.add(pc(img, breathe(PE, t), 66, GROUND, 1.0, build=ARM)[1]); 
                if t < tc: x = 172; rect(img, x - 34, 214, 68, 78, K['ink']); rect(img, x - 33, 215, 60, 76, K['ago2']); rect(img, x - 33, 215, 60, 6, K['ago3']); rect(img, x + 27, 215, 6, 76, K['ago']); s.add((x - 34, 214, x + 34, 292)); s.add(panel(img, '1 CM', 148, 302, acc))
            if t < tU or t > tc:
                x0 = 136; s.add(barra(img, x0, 316 - H, 30, H, K['fogo'])) if H > 2 else None; H > 100 and s.add(panel(img, '144', x0 - 3, 322, K['fogo2']))
                if t > tc: h2 = 133 * .9 * eout(cl((t - tc) / .6)); h2 > 2 and s.add(barra(img, x0 + 50, 316 - h2, 30, h2, K['ago2'])); s.add(panel(img, '133', x0 + 47, 322, K['white']))
            if t > tS:
                y1, y2 = 316 - 144 * .9, 316 - 133 * .9; rect(img, 187, y1, 28, y2 - y1, K['vd']) if int(t * 6) % 2 or t > tS + 1 else None; s.add(panel(img, 'SOBRA 11 KG', 20, 162, K['vd'])); u = t - tl; remo(img, pose_for('lookup', t - tS, t) if u < 0 else pose_for('strain', u, t), 74); u > .3 and s.add(C.xis(img, 74, 226, 10))
    elif cena == 'placar':
        img = bg('campo'); tP = n_('parte'); hot = t < tP + .75; tb = n_('Voar') - .1; tt = n_('armadura') - .3; remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tt, t) if t > tt else C.waving(t) if t > tb else pose_for('recoil', t - tP, t), 34)
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 122, 236 if hot else lerp(236, 164, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(voador(img, 104, 284 + 3 * math.sin(t * 4), t, PIL, 1.)); s.add(C.ok(img, 104, 326))
        if t > tt: s.add(pc(img, breathe(PE, t), 190, 312, R, build=ARM, shadow=False)[1]); s.add(C.xis(img, 190, 326, 7))
    elif t >= D - LOOPEND: img = bg('tarde'); inicio(img, ta)
    else:
        tL = l_('Ligou') - .1; tA = l_('armadura') - .2; tE = l_('você') - .2; c = l_('Comenta'); img = bg('quintal')
        if t < tE:
            u = t - tA; y = GROUND if u < 0 else GROUND - 60 * u * u - 20 * u; f = 0 if t < tL else .5 + .7 * cl((t - tL) / 1.2); s.humor = 'wow' if t > tL else 'ok'; x = 168 + (2 if t > tL and u < 0 and int(t * 12) % 2 else 0); y - 84 > 60 and y > 176 and s.add(voador(img, x, y, t, ARM, f, breathe(PE, t), 0)); y <= 176 and u < 2.2 and chama(img, 168, max(146, y - 10), 40, t)
            [disc(img, 168 + (j - 3) * 12 * min(1.6, .6 + (t - tL)), GROUND - 4 - j % 2 * 4, 7, K['nuv']) for j in range(7)] if tL + .3 < t < tA + .8 else None
            remo(img, C.waving(t) if t < tL else C.apontar(t, tL) if u < 0 else pose_for('lookup', u, t), 74); s.tremer = 2 if t > tL + .4 and u < .5 else 0
            if u > .9: s.add(panel(img, 'VOLTA AQUI!', 100, 262, K['white']))
        else:
            s.humor = 'wow'; u = t - tE; s.add(placa(img, 50, 236, 'PRAIA', -1)); u > .5 and s.add(placa(img, 208, 236, 'BAR', 1) if False else placa(img, 204, 236, 'JOGO', 1)); u > .9 and s.add(placa(img, 50, 278, 'CASA', -1)); u > 1.2 and s.add(placa(img, 204, 278, 'LUA', 1)); remo(img, breathe(IDLE, t), 128) if t < c else remo(img, C.apontar(t, c, POINTC), 128, yaw=0.)
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
