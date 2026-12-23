"""Jurassic Park: dá pra tirar DNA do mosquito no âmbar? Obra citada no nome; dinossauro, portão e parque nossos (sem logo)."""
from comum import *
import comum as C
C.cores(dict(moss0='#2c5038', moss1='#4a8050', moss2='#84b46c', deep='#26304c', purp='#6c5c94', haze='#a898c8', snow='#f4f0e4', ceu='#9cd4d8', ceu2='#d0ecd8', mata='#5c9c68', mata2='#7cb878', mata0='#3c7050', chao='#b89460', chao2='#d0b07c', ambar='#e89820', ambar2='#f8c850', ambar0='#a85c10', ambar3='#fff0a8', sangue='#c02834', mosq='#3a2c28', mosq2='#6c5444', asa='#e8e0c8', lab='#cfe0dc', lab2='#b0c8c4', gelo='#a8dcf0', gelo2='#e4f6fc', gelo0='#5ca0c4', pag='#f8f0d8', pag2='#d8c8a0', capa='#a83c48', capa2='#d86470', sapo='#5cb84c', sapo2='#98e078', papel='#c89858', papel2='#e0b878', papel0='#94683c', dn1='#5088d8', dn2='#e8705c'))
from arte_dino import ell, dino, bone, chicken, egg_xray
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, p_, i_, c_, n_, l_ = [_w(k) for k in ('gancho', 'ambar', 'prazo', 'idade', 'galinha', 'placar', 'loop')]
ACCS = dict(hook='#ffb83d', ch1='#ffd34d', ch2='#6fd8ff', ch3='#ff8a5a', ch4='#7ee08a', score='#ffd34d', joke='#ffb83d')
CH = dict(gancho='hook', ambar='ch1', prazo='ch2', idade='ch3', galinha='ch4', placar='score', loop='joke')
SEALS = {S['ambar']: '1 O MOSQUITO', S['prazo']: '2 A VALIDADE', S['idade']: '3 A IDADE', S['galinha']: '4 O ATALHO'}; SD = N.SEAL_DUR; T1, T2 = 'JURASSIC PARK', 'DÁ PRA FAZER?'
LAB = [(0, g('Dá') - .1, T1, T2, 'white'), (g('Dá') - .1, g('Remo') - .2, 'O PROBLEMA', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['ambar'], 'MEDIDOR: WATT', None, 'acc'),
       (S['ambar'] + SD, a_('Quanto'), 'PRESOS NA RESINA', None, 'white'), (a_('Quanto'), S['prazo'], 'RESULTADO', None, 'acc'),
       (S['prazo'] + SD, p_('É'), 'METADE SOME', None, 'white'), (p_('É'), p_('Mesmo'), 'COMO UM LIVRO', None, 'acc'), (p_('Mesmo'), S['idade'], 'ATÉ NO GELO', None, 'white'),
       (S['idade'] + SD, i_('No'), '10X O PRAZO', None, 'white'), (i_('No'), i_('Só'), 'E O SAPO?', None, 'acc'), (i_('Só'), S['galinha'], 'SOBROU NADA', None, 'white'),
       (S['galinha'] + SD, c_('Cientistas'), 'AVE É DINOSSAURO', None, 'white'), (c_('Cientistas'), c_('Mas', 1), 'BICO OU FOCINHO?', None, 'acc'), (c_('Mas', 1), S['placar'], 'PARENTE VIVO', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('O') - .1, 'O PARQUE DO REMO', None, 'white'), (l_('O') - .1, l_('E', 1), 'ATAQUE!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .8), (g('problema'), .4), (a_('Nada'), .15), (p_('acabou'), .08), (i_('dez'), .03), (c_('aves'), .3), (n_('impossível'), .02)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('mosquito'), g('parque'), g('Uót'), a_('Nada'), p_('metade'), p_('acabou'), i_('dez'), c_('dinossauros'), c_('focinho'), n_('impossível'), l_('galinha', 1), l_('Comenta')]

# ---------------- cenários ----------------
def selva():
    im = C.novo_fundo('#1c3428'); im[140:] = K['ceu']; im[210:] = K['ceu2']; r = np.random.default_rng(5)
    m = yy > 250 - 60 * np.exp(-((xx - 190) / 40.) ** 2) - 24 * np.exp(-((xx - 60) / 50.) ** 2); im[m] = K['mata2']
    for x in range(-6, AW, 17): y = 262 + int(r.integers(0, 22)); disc(im, x, y + 14, 15, K['mata']); rect(im, x - 15, y + 14, 30, 90, K['mata'])
    for x in (16, 250, 104):
        for y in range(196, 330, 8): rect(im, x - 3 + (y // 24) % 2, y, 7, 8, K['papel0'] if y % 16 else K['br0'])
        for a in np.linspace(-.3, math.pi + .3, 8): X, Y = x + math.cos(a) * 27, 196 - math.sin(a) * 13 + 8; line(im, x, 194, X, Y, K['mata0'], 4)
    im[GROUND - 26:] = K['mata0']; im[GROUND:] = K['chao']; rect(im, 0, GROUND, AW, 3, K['chao2'])
    for x in range(0, AW, 5): h = int(r.integers(2, 8)); rect(im, x, GROUND - 26 - h, 3, h, K['mata0'])
    for _ in range(60): rect(im, r.integers(0, AW), r.integers(GROUND + 8, 470), 4, 2, K['chao2'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def gelo():
    im = C.novo_fundo('#1c3450'); im[140:] = K['gelo']; m = yy > 230 + 26 * np.abs(((xx * .021) % 1) - .5) * 2; im[m] = K['gelo2']; im[GROUND:] = K['snow']; rect(im, 0, GROUND, AW, 3, K['gelo']); return im
BG = dict(selva=selva(), lab=lab(), gelo=gelo())

# ---------------- objetos ----------------
def mosquito(img, x, y, s, t=0, voa=False, cheio=1.):
    w = math.sin(t * 40) * .4 if voa else 0; o = max(1, int(s))
    for j in range(3): dx = -5 + j * 5; line(img, x + dx * s * .5, y + 2 * s, x + (dx - 5) * s, y + 8 * s, K['mosq'], o); line(img, x + (dx - 5) * s, y + 8 * s, x + (dx - 3) * s, y + 14 * s, K['mosq'], o)
    ell(img, x - 9 * s, y + 3 * s, 9 * s, 3.6 * s, K['mosq2'], K['mosq'], .25)
    if cheio > 0: ell(img, x - 9 * s, y + 3 * s, 7 * s * cheio, 2.8 * s, K['sangue'], None, .25)
    ell(img, x, y, 4.5 * s, 4 * s, K['mosq'], K['ink'])
    for a in (-.5 - w, -.95 - w): ell(img, x - 9 * s, y - 7 * s + (a + .5) * 5 * s, 10 * s, 2.3 * s, K['asa'], K['mosq2'], -a * .9)
    disc(img, x + 6 * s, y + 1 * s, 2.8 * s, K['mosq'], K['ink']); rect(img, x + 6 * s, y - .5 * s, max(1, 1.6 * s), max(1, 1.6 * s), K['vm2']); line(img, x + 8 * s, y + 2 * s, x + 15 * s, y + 7 * s, K['mosq'], o); return (x - 20 * s, y - 14 * s, x + 16 * s, y + 15 * s)
def ambar(img, x, y, r, t=0, bicho=True, cheio=1.):
    ell(img, x, y, r, r * .84, K['ambar'], K['ambar0'], .2); ell(img, x + r * .06, y + r * .05, r * .84, r * .68, K['ambar2'], None, .2)
    if bicho: mosquito(img, x + r * .12, y - r * .02, r / 26, t, False, cheio)
    ell(img, x - r * .5, y - r * .46, r * .2, r * .09, K['ambar3'], None, -.6); [disc(img, x + r * a, y + r * b, max(1, r * .04), K['ambar3']) for a, b in ((.55, -.3), (.4, .45), (-.6, .3))]; return (x - r - 1, y - r * .86, x + r + 1, y + r * .86)
def helice(img, cx, y0, y1, t, keep=1., amp=13, n=13, remendo=False):
    r = np.random.default_rng(3).permutation(n); some = set(r[:int(round(n * (1 - keep)))])
    for i in range(n):
        y = lerp(y0, y1, i / (n - 1)); a = t * 2 + i * .55; xa, xb = cx + math.sin(a) * amp, cx - math.sin(a) * amp; verde = remendo and i in some
        if i in some and not remendo: continue
        line(img, xa, y, xb, y, K['ink'], 4); line(img, xa, y, xb, y, K['sapo'] if verde else K['pag'], 2); disc(img, xa, y, 3, K['sapo2'] if verde else K['dn1'], K['ink']); disc(img, xb, y, 3, K['sapo2'] if verde else K['dn2'], K['ink'])
    return (cx - amp - 4, min(y0, y1) - 4, cx + amp + 4, max(y0, y1) + 4)
def portao(img, cx, t, op=1.):
    """portal de tronco e pedra, com tochas; placa sem texto de marca"""
    for sg in (-1, 1):
        x = cx + sg * 72; rect(img, x - 13, 196, 27, GROUND - 196, K['ink']); rect(img, x - 12, 197, 25, GROUND - 197, K['papel0'])
        for y in range(200, GROUND - 8, 18): rect(img, x - 10 + (y // 18 % 2) * 4, y, 16, 12, K['papel'])
        q = 6 + 3 * math.sin(t * 13 + sg); C.poli(img, [(x - 7, 194), (x, 194 - q * 2.4), (x + 7, 194)], K['ambar'], K['ink']); C.poli(img, [(x - 3, 193), (x, 193 - q), (x + 3, 193)], K['ambar3'])
    rect(img, cx - 90, 208, 180, 24, K['ink']); rect(img, cx - 89, 209, 178, 22, K['papel']); rect(img, cx - 89, 209, 178, 4, K['papel2']); w = tw('PARQUE', 2); draw_text(img, 'PARQUE', cx - w // 2, 214, K['ink'], 2)
    l = int(58 * (1 - op))
    for sg in (-1, 1):
        if l > 1: x0 = cx + (sg * 58 if sg < 0 else 58 - l); rect(img, x0, 232, l, GROUND - 232, K['br0']); [rect(img, x0 + q, 232, 1, GROUND - 232, K['ink']) for q in range(0, l, 9)]
    return (cx - 90, 180, cx + 90, GROUND)
def livro(img, cx, y, esp, w=92):
    """livro deitado aberto de lado; esp = altura do miolo"""
    h = max(0, esp); rect(img, cx - w / 2 - 3, y - 7, w + 6, 8, K['ink']); rect(img, cx - w / 2 - 2, y - 6, w + 4, 6, K['capa']); 
    if h > 0:
        rect(img, cx - w / 2, y - 6 - h, w, h, K['pag']); [rect(img, cx - w / 2, y - 6 - q, w, 1, K['pag2']) for q in range(2, int(h), 3)]
    rect(img, cx - w / 2 - 3, y - 14 - h, w + 6, 8, K['ink']); rect(img, cx - w / 2 - 2, y - 13 - h, w + 4, 6, K['capa']); rect(img, cx - w / 2 - 2, y - 13 - h, w + 4, 2, K['capa2']); rect(img, cx - w / 2 - 3, y - 13 - h, 5, h + 13, K['capa']); return (cx - w / 2 - 3, y - 14 - h, cx + w / 2 + 3, y + 1)
def paginas(img, x, y, u, n=14, seed=1):
    r = np.random.default_rng(seed)
    if not 0 < u < 1.3: return
    for _ in range(n): vx, vy = r.uniform(-90, 90), r.uniform(-120, -40); X, Y = x + vx * u, y + vy * u + 90 * u * u; 150 < Y < 336 and (rect(img, X - 1, Y - 1, 8, 7, K['ink']), rect(img, X, Y, 6, 5, K['pag']))
def sapo(img, x, y, t, s=1.):
    b = abs(math.sin(t * 5)) * 2; ell(img, x, y - 11 * s, 20 * s, 11 * s + b * .4, K['sapo'], K['ink']); ell(img, x + 4 * s, y - 7 * s, 12 * s, 6 * s + b, K['sapo2'])
    for sg in (-1, 1): ell(img, x + sg * 17 * s, y - 4 * s, 8 * s, 4 * s, K['sapo'], K['ink']); disc(img, x + sg * 9 * s, y - 23 * s, 5.5 * s, K['sapo'], K['ink']); disc(img, x + sg * 9 * s, y - 23 * s, 3.4 * s, K['white']); disc(img, x + sg * 9 * s + 1, y - 23 * s, 1.7 * s, K['ink'])
    line(img, x - 9 * s, y - 14 * s, x + 9 * s, y - 14 * s, K['ink'], 1); return (x - 26 * s, y - 30 * s, x + 26 * s, y)
def papelao(img, x, gy, s):
    """galinha gigante de papelão, com estaca"""
    a = np.zeros_like(img); a[:] = (1, 2, 3); bb = chicken(a, x, gy, 0, s); m = (a != np.array((1, 2, 3))).any(-1); a[m & (a == K['white']).all(-1)] = K['papel']; a[m & (a == K['st2']).all(-1)] = K['papel2']; line(img, x + 26 * s * .4, gy - 40, x + 60, gy, K['br0'], 5); img[m] = a[m]
    for q in range(3): line(img, x - 6 * s + q * 5 * s, gy - 22 * s, x - 4 * s + q * 5 * s, gy - 14 * s, K['papel0'], 1)
    return bb
def ovo(img, x, y, r=7): ell(img, x, y - r, r * .8, r, K['snow'], K['ink']); return (x - r, y - 2 * r, x + r, y)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def rugido(tt): return max(0., math.sin(tt * 3.2 + 1.4)) ** .5
    def inicio(img, tt):
        dino(img, 166, GROUND + 2, tt + 9, 1.72, .13 + .02 * math.sin(tt * 3), rugido(tt)); s.add((88, 206, 220, GROUND)); inf, bb = C.putc(img, C.tremble(P(armL=(1.5, .1, .3), armR=(1.4, .1, .4), chest=(-.12, 0, 0)), tt, .04), 42, GROUND, R); s.add(bb); ambar(img, inf['wrL'][0] + 7, inf['wrL'][1] - 4, 10, tt, True)
    if cena == 'gancho':
        tM = g('mosquito') - .1; tS = g('Do') - .1; tP = g('parque') - .15; tD = g('Dá') - .1; tO = g('O') - .1; tR = g('Remo') - .15
        if t < tM: img = BG['selva'].copy(); inicio(img, t); s.humor = 'wow'; s.tremer = 1 if rugido(t) > .8 else 0
        elif t < tS:
            img = BG['lab'].copy(); ch_ = ease(cl((t - g('guarda')) / .5)) if t > g('guarda') else 0; s.add(ambar(img, 126, 246, 74, t, True, ch_)); s.humor = 'wow'
            if g('sangue') - .1 <= t < g('sangue') + .8: s.pun = (112, 252)
        elif t < tP: img = BG['lab'].copy(); k = ease(cl((t - g('sai')) / .6)) if t > g('sai') else 0; s.add(ambar(img, 76, 266, 40, t)); s.add(helice(img, 170, 320, lerp(318, 176, k), t, 1, 18, 14)) if k > .05 else None; C.seta(img, 122, 262, 142, 262, acc, 3) if k > .3 else None; s.humor = 'wow'
        elif t < tD: img = BG['selva'].copy(); op = ease(cl((t - tP) / .6)); dino(img, 122, GROUND, t, .95, t * .9, rugido(t)); s.add(portao(img, 122, t, op)); s.humor = 'wow'; s.tremer = 2 if t < tP + .3 else 0
        elif t < tO: img = BG['selva'].copy(); s.add(portao(img, 146, t, 0)); s.add(C.putc(img, pose_for('shrug', t - tD, t), 50, GROUND, R)[1]); s.humor = 'squint'
        elif t < tR:
            img = BG['lab'].copy(); tv = g('validade') - .1; s.add(C.putc(img, C.apontar(t, tO), 58, GROUND, R)[1]); C.poli(img, [(124, 206), (142, 186), (190, 186), (208, 206)], K['gelo'], K['ink']); rect(img, 123, 205, 86, 126, K['ink']); rect(img, 124, 206, 84, 124, K['snow']); rect(img, 124, 206, 84, 26, K['dn1']); w = tw('DNA', 2); draw_text(img, 'DNA', 166 - w // 2, 212, K['white'], 2); helice(img, 166, 242, 296, t, 1, 11, 7); s.add((122, 186, 210, 331))
            if t > tv: s.add(C.carimbo(img, 'VALIDADE', 166, 312, 1, K['vm'])); s.humor = 'wow'
            if tv <= t < tv + .8: s.pun = (166, 288)
        else: img = BG['selva'].copy(); u = g('Uót') - .2; s.add(ovo(img, 166, GROUND, 26)); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 90, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'ambar':
        tV = a_('O', 0) - .1 if a_('O', 0) > a_('árvore') else a_('mais') - .2; tQ = a_('Quanto') - .1; tN = a_('Nada') - .1; img = BG['lab'].copy()
        if t < tV:
            k = int(cl((t - a_('insetos') + .3) / 1.) * 3)
            for j, (x, y) in enumerate(((116, 214), (180, 226), (140, 288))):
                if t > a_('Cientistas') or j == 0: s.add(ambar(img, x, y, 27, t, True, 0))
            q = (t - S['ambar']) * 1.3; lx, ly = 146 + 34 * math.cos(q), 244 + 32 * math.sin(q)
            if t > a_('Cientistas'): line(img, lx + 14, ly + 14, lx + 32, ly + 32, K['ink'], 7); line(img, lx + 14, ly + 14, lx + 31, ly + 31, K['br2'], 4); e = np.abs(np.hypot(xx - lx, yy - ly) - 20) < 2.6; C.mistura(img, np.hypot(xx - lx, yy - ly) < 20, K['gelo2'], .3); img[e] = K['ink']
            s.add(C.putc(img, C.apontar(t, S['ambar']), 50, GROUND, R)[1]); s.humor = 'ok'
            if a_('mosquito') - .1 <= t < a_('mosquito') + .8: s.pun = (118, 216)
        elif t < tQ:
            td = a_('novinho') - .1; s.add(ambar(img, 66, 230, 30, t, True, 0)); s.add(panel(img, '10.000 ANOS', 24, 268, acc)); s.humor = 'ok'
            if t > td: k = ease(cl((t - td) / .5)); dino(img, lerp(330, 188, k), 330, t, .95, .13, .2); s.add((130, 250, 252, 330)) if k > .9 else None; s.add(panel(img, '66 MILHÕES', 128, 210, K['vm2'])) if t > a_('perto') else None; s.humor = 'wow'
        else:
            rect(img, 96, 184, 122, 100, K['ink']); rect(img, 99, 187, 116, 88, K['deep']); rect(img, 148, 284, 18, 40, K['ink']); rect(img, 124, 324, 66, 16, K['ink']); s.add((96, 184, 218, 340)); w = tw('DNA ANTIGO', 1); draw_text(img, 'DNA ANTIGO', 157 - tw('DNA ANTIGO', 1) // 2, 194, K['gelo2'], 1)
            if t < tN: [rect(img, 112 + j * 12, 262 - 6 - 22 * abs(math.sin(t * 7 + j)), 8, 6 + 22 * abs(math.sin(t * 7 + j)), acc) for j in range(8)]
            else: draw_text(img, 'NADA', 157 - tw('NADA', 4) // 2, 220, K['vm2'], 4); line(img, 106, 266, 208, 266, K['vm2'], 2)
            s.add(C.putc(img, pose_for('look', t, t) if t < tN else pose_for('shrug', t - tN, t), 52, GROUND, R)[1]); s.humor = 'wow' if t > tN else 'ok'
            if tN <= t < tN + .9: s.pun = (156, 238); s.tremer = 2 if t < tN + .2 else 0
    elif cena == 'prazo':
        tL = p_('É') - .1; tG = p_('Mesmo') - .1
        if t < tL:
            img = BG['lab'].copy(); th = p_('desfaz') - .3; k = cl((t - th) / .8); s.add(bone(img, 104, 306, 96, -.12)); s.add(helice(img, 104, 178, 280, t, 1 - .5 * k, 20, 14)); s.humor = 'squint' if t > th else 'ok'
            if th < t: 
                for j in range(9): u = (t - th) * .9 - j * .05; 0 < u < 1.2 and rect(img, 84 + j * 5 + 8 * math.sin(j * 4 + u * 5), 190 + (j * 37) % 70 + 60 * u, 5, 3, K['dn1'] if j % 2 else K['dn2'])
            if t > p_('metade') - .1: s.add(panel(img, 'METADE', 144, 206, K['vm2']))
            if t > p_('quinhentos') - .1: s.add(panel(img, '521 ANOS', 104, 318, acc))
            if p_('quinhentos') - .1 <= t < p_('quinhentos') + .8: s.pun = (148, 300)
        else:
            ice = t >= tG; img = BG['gelo' if ice else 'lab'].copy(); h1 = p_('metade', 1) - .1; h2 = p_('metade', 2) - .1; fim = p_('acabou') - .1; H = 84.
            if t > h1: H = lerp(84, 42, eout(cl((t - h1) / .3)))
            if t > h2: H = lerp(42, 21, eout(cl((t - h2) / .3)))
            if ice: H = 21 * (1 - cl((t - tG - .6) / (fim - tG - .6)))
            s.add(livro(img, 146, GROUND - 2, H)); [paginas(img, 146, GROUND - 60, t - h, 16, i + 1) for i, h in enumerate((h1, h2))]; paginas(img, 146, GROUND - 30, t - fim, 8, 7)
            s.add(C.putc(img, pose_for('recoil', t - h1, t) if h1 < t < h1 + 1 else pose_for('shrug', t - fim, t) if t > fim else pose_for('look', t, t), 58, GROUND, R)[1]); s.humor = 'wow' if (h1 < t < tG or t > fim) else 'ok'; s.tremer = 2 if h1 < t < h1 + .2 or h2 < t < h2 + .2 else 0
            if ice:
                r = np.random.default_rng(2); [rect(img, (x + 9 * math.sin(t + x)) % AW, (y + t * 26) % 190 + 146, 2, 2, K['white']) for x, y in zip(r.uniform(0, AW, 46), r.uniform(0, 190, 46))]; m = max(0, 7 * cl((t - tG - .6) / (fim - tG - .6))); s.add(panel(img, f'{m:.1f}'.replace('.', ',') + ' MILHÕES', 86, 206, acc)) if t < fim else s.add(panel(img, 'ACABOU', 106, 206, K['vm2']))
                if fim <= t < fim + .8: s.pun = (146, 296)
            elif t > h1: s.add(panel(img, '1/2' if t < h2 else '1/4', 168, 178, acc))
    elif cena == 'idade':
        tN = i_('No') - .1; tSo = i_('Só') - .1
        if t < tN:
            img = BG['selva'].copy(); tq = i_('É') - .1; k = ease(cl((t - i_('faz')) / 1.)) if t > i_('faz') else 0
            if t < tq: some = t > i_('sumiram') - .1; dino(img, 118, GROUND, t, 1.6, .13, .3 if not some else 0, some); s.add((60, 216, 222, GROUND)); s.humor = 'wow'; s.add(panel(img, f'{int(66 * k)} MILHÕES', 72, 176, acc)) if k > 0 else None
            else:
                img = BG['lab'].copy(); n = int(10 * cl((t - tq) / .9)); rect(img, 37, 218, 17, 24, K['ink']); rect(img, 38, 219, 15, 22, K['dn1']); s.add(panel(img, 'PRAZO DO DNA', 36, 190, K['white']))
                for j in range(n): rect(img, 37 + j * 18, 288, 17, 24, K['ink']); rect(img, 38 + j * 18, 289, 15, 22, acc)
                s.add((36, 218, 218, 312)); s.add(panel(img, 'DINOSSAURO', 36, 260, acc)); s.add(panel(img, '10X', 174, 236, K['vm2'])) if t > i_('dez') - .1 else None; s.humor = 'wow'
                if i_('vezes') <= t < i_('vezes') + .8: s.pun = (170, 268)
        elif t < tSo:
            img = BG['lab'].copy(); ts = i_('sapo') - .3; s.add(helice(img, 90, 170, 318, t, .6, 22, 15, t > ts)); s.humor = 'ok'; u = cl((t - i_('DNA')) / .4) if t > i_('DNA') else 0; s.add(sapo(img, lerp(300, 178, eout(u)), 330, t, 1.35)) if u > .7 else sapo(img, lerp(300, 178, eout(u)), 330, t, 1.35)
            if t < ts and t > i_('buracos') - .1: s.add(panel(img, 'BURACOS', 126, 206, K['vm2']))
            if t > ts: C.seta(img, 146, 286, 120, 256, K['sapo2'], 3); s.humor = 'wow'
            if ts <= t < ts + .8: s.pun = (112, 262)
        else:
            img = BG['lab'].copy(); e = i_('não', 1) - .1; livro(img, 156, GROUND - 2, 0); s.add((108, 316, 206, 340)); s.add(C.putc(img, pose_for('look', t, t) if t < e else pose_for('shrug', t - e, t), 60, GROUND, R)[1]); s.humor = 'squint'; s.add(panel(img, 'VAZIO', 130, 262, K['vm2'])) if t > e else None
            if t > e: C.seta(img, 156, 288, 156, 310, K['vm2'], 2)
            if e <= t < e + .8: s.pun = (152, 298)
    elif cena == 'galinha':
        tC = c_('Cientistas') - .1; tE = c_('Mas', 1) - .1
        if t < tC:
            img = BG['selva'].copy(); td = c_('são') - .1; s.add(chicken(img, 76, GROUND, t, 1.7)); s.humor = 'ok'
            if t > td: k = eout(cl((t - td) / .4)); dino(img, lerp(330, 176, k), GROUND, t, 1.05, .13, rugido(t)); s.add((128, 258, 258, GROUND)) if k > .95 and False else None; s.add(panel(img, '=', 112, 236, acc)); s.humor = 'wow'
            s.add(panel(img, 'AVE', 58, 232, K['white'])) if t > c_('aves') - .1 else None
            if td + .3 <= t < td + 1.1: s.pun = (118, 274)
        elif t < tE:
            img = BG['lab'].copy(); tf = c_('cresceu') - .1; sn = ease(cl((t - tf) / .8)) if t > tf else 0; a = np.zeros_like(img); a[:] = K['lab']; egg_xray(a, 135, 240, t, sn, 1, acc); x0, y0, x1, y1 = 68, 180, 202, 340
            big = np.repeat(np.repeat(a[202:279, 104:167], 2, 0), 2, 1)[:, :]; hh, ww = big.shape[:2]; X, Y = 128 - ww // 2, 168; m = (big != K['lab']).any(-1); img[Y:Y + hh, X:X + ww][m] = big[m]; s.add((X, Y, X + ww, Y + hh)); s.humor = 'wow' if sn > 0 else 'ok'
            if t > c_('bico') - .1: s.add(panel(img, 'BICO' if sn < .5 else 'FOCINHO', 20, 180, K['white'] if sn < .5 else acc)); C.seta(img, 48, 204, 76, 224, K['white'] if sn < .5 else acc, 2)
            if t > c_('Eles') - .1: s.add(panel(img, 'NÃO NASCEU', 74, 308, K['vm2'])); s.humor = 'squint'
            if tf + .3 <= t < tf + 1.1: s.pun = (87, 226)
        else:
            img = BG['selva'].copy(); tb = c_('bota') - .1; pu = 6 * abs(math.sin(t * 9)) if tb - .4 < t < tb + .2 else 0; 
            if t > tb: u = cl((t - tb) / .4); s.add(ovo(img, 172 + 14 * u, GROUND - 26 * (1 - u) ** 2, 9))
            s.add(chicken(img, 138, GROUND - pu, t, 2.2)); s.add(C.putc(img, C.apontar(t, tE), 52, GROUND, R)[1]); s.humor = 'wow'
            if tb <= t < tb + .8: s.pun = (152, 296)
    elif cena == 'placar':
        img = BG['selva'].copy(); tP = n_('impossível'); hot = t < tP + .75; tc = n_('Com') - .1; tv = n_('venceu') - .1; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tc, t) if t > tc else pose_for('recoil', t - tP, t), 48, GROUND, R)[1])
        if t > tc: s.add(ambar(img, 158, 266, 40, t)); s.add(C.xis(img, 158, 266, 24))
        if t > tv: s.add(panel(img, 'VENCIDO', 118, 312, K['vm2']))
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 142 if hot else 128, 236 if hot else lerp(236, 184, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (142, 236); s.tremer = 3 if t < tP + .2 else 0
    elif t >= D - LOOPEND: img = BG['selva'].copy(); inicio(img, ta)
    else:
        tg = l_('galinha') - .3; tA = l_('O') - .1; tk = l_('galinha', 1) - .1; tE = l_('E', 1) - .1; c = l_('Comenta'); img = BG['selva'].copy()
        if t < tA:
            s.add(portao(img, 142, t, ease(cl((t - l_('Abriu') + .1) / .5)) if t < tg else 1)) if t < tg else None
            if t >= tg: q = eout(cl((t - tg) / .35)); s.add(papelao(img, 160, GROUND + 160 * (1 - q), 4.0)); s.tremer = 2 if .25 < t - tg < .5 else 0; s.humor = 'wow'
            s.add(C.putc(img, C.waving(t), 46, GROUND, R)[1])
            if l_('papelão') - .1 <= t < l_('papelão') + .7: s.pun = (148, 268)
        elif t < tE:
            s.add(papelao(img, 172, GROUND, 4.0)); u = t - tk
            if u < 0: s.add(C.putc(img, pose_for('look', t, t), 60, GROUND, R)[1])
            else:
                x = 70 + 34 * math.sin(u * 2.6); vai = math.cos(u * 2.6) > 0; s.add(C.putc(img, pose_for('walk', t * 2.2, t), x, GROUND, R)[1]); s.humor = 'wow'; gx = max(26, x - 34); a = np.zeros_like(img); a[:] = (1, 2, 3); chicken(a, AW - gx, GROUND - 8 * abs(math.sin(t * 11)), t * 3, 1.15); a = a[:, ::-1]; m = (a != np.array((1, 2, 3))).any(-1); img[m] = a[m]; s.add((gx - 20, 296, gx + 26, GROUND)); s.add(panel(img, 'COCÓ!', 24, 226, K['vm2']))
        else:
            s.add(portao(img, 152, t, 1)); s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 50, GROUND, R, yaw=0. if t >= c else None)[1]); dino(img, 160, GROUND, t, .8, t * .5, rugido(t)); s.humor = 'wow'
            if t > l_('ingresso') - .3: w = tw('INGRESSO', 2); x = 152 - w // 2; rect(img, x - 8, 242, w + 16, 26, K['ink']); rect(img, x - 7, 243, w + 14, 24, K['ambar2']); draw_text(img, 'INGRESSO', x, 248, K['ink'], 2); s.add((x - 8, 242, x + w + 8, 268))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
