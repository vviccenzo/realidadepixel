"""Homem-Aranha: a teia para um trem? Obra citada no nome; o Remo usa um carretel no braço (sem máscara, símbolo ou uniforme)."""
from arte_teia import *
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, f_, s_, c_, p_, n_, l_ = [_w(k) for k in ('gancho', 'forca', 'seda', 'campea', 'pulso', 'placar', 'loop')]
ACCS = dict(hook='#ffd34d', ch1='#5fd068', ch2='#ff7ab0', ch3='#5fd8f0', ch4='#c09aff', score='#ffd34d', joke='#ffd34d')
CH = dict(gancho='hook', forca='ch1', seda='ch2', campea='ch3', pulso='ch4', placar='score', loop='joke')
SEALS = {S['forca']: '1 FORÇA', S['seda']: '2 SEDA', S['campea']: '3 CAMPEÃ', S['pulso']: '4 PULSO'}
SD = N.SEAL_DUR; tHA = 'HOMEM-ARANHA'
LAB = [(0, g('A', 0) - .1, tHA, 'PARA UM TREM?', 'white'), (g('A') - .1, g('Remo') - .2, 'A TEIA? FÁCIL', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['forca'], 'MEDIDOR: WATT', None, 'acc'),
       (S['forca'] + SD, f_('É'), '300.000 N', None, 'acc'), (f_('É'), S['seda'], '30 TONELADAS', None, 'acc'), (S['seda'] + SD, s_('A'), 'O TREM PEDE 3', None, 'white'), (s_('A'), s_('Nessa'), 'SEDA: 1,5 A 12', None, 'acc'), (s_('Nessa'), S['campea'], 'APROVADA!', None, 'acc'),
       (S['campea'] + SD, c_('uma'), 'O TRANCO', None, 'white'), (c_('uma'), c_('mais', 1), 'A CAMPEÃ', None, 'acc'), (c_('mais', 1), S['pulso'], '10X O KEVLAR', None, 'acc'),
       (S['pulso'] + SD, p_('E'), 'SEM GLÂNDULA', None, 'white'), (p_('E'), p_('Em'), 'FAZENDA? NÃO', None, 'acc'), (p_('Em'), p_('A'), '6X O KEVLAR', None, 'acc'), (p_('A'), S['placar'], 'LAGARTA!', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('A'), 'TESTE REAL', None, 'white'), (l_('A'), l_('E', 1), 'GRUDOU!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'CONFIAVA?', None, 'acc'), (D - LOOPEND, D + 1, tHA, 'PARA UM TREM?', 'white')]
needle = N.needle_from([(0, .5), (g('só'), .85), (g('difícil'), .6), (f_('trezentos'), .3), (s_('Nessa'), .8), (c_('mais', 1), .95), (p_('O'), .3), (p_('Gente'), .1), (p_('seis'), .6), (p_('lagarta'), .4), (n_('parte'), .55), (D - LOOPEND, .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('trem'), g('Uót'), f_('trezentos'), f_('vinte'), s_('acertou'), c_('dez'), p_('comem'), p_('lagarta'), n_('parte'), l_('grudou'), l_('Comenta')]

# ---------------- cenários claros (roupa preta com contraste) ----------------
def predios(im, seed, col, base, h0, h1, jan=None):
    r = np.random.default_rng(seed); x = -6
    while x < AW:
        w = int(r.integers(22, 42)); h = int(r.integers(h0, h1)); a, b = max(0, x), min(AW, x + w); im[base - h:base, a:b] = K[col]
        if jan:
            for wy in range(base - h + 6, base - 6, 10):
                for wx in range(x + 5, x + w - 5, 8):
                    if r.random() < .5 and 0 <= wx < AW - 3: rect(im, wx, wy, 3, 5, K[jan])
        x += w + 1
def trilho():
    im = C.novo_fundo('#3a2348'); im[140:] = K['ceu3']; im[180:] = K['ceu']; im[232:] = K['ceu2']; disc(im, 70, 232, 26, K['f2']); predios(im, 4, 'pred2', GROUND, 40, 120, 'ceu2'); predios(im, 8, 'pred', GROUND, 14, 70)
    im[GROUND:] = K['st0']; im[GROUND:GROUND + 4] = K['st2']; im[GROUND + 9:GROUND + 12] = K['ink']
    for x in range(-6, AW, 54): rect(im, x, GROUND + 12, 12, 140, K['st1']); rect(im, x + 12, GROUND + 12, 42, 140, K['pred'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def rio():
    im = C.novo_fundo('#1c3a30'); im[140:] = K['ceu2']; r = np.random.default_rng(8)
    for k in range(60): x = r.uniform(-10, 280); disc(im, x, r.uniform(200, 250) - (30 if x < 50 or x > 220 else 0), r.uniform(10, 20), K['mata2'] if k % 3 else K['mata'])
    im[250:] = K['mata']; im[262:] = K['rio']; rect(im, 18, 150, 10, 190, K['br1']); rect(im, 208, 168, 10, 172, K['br1']); im[GROUND:] = K['rio']; return im
def quarto():
    im = C.novo_fundo('#3a2c24'); im[140:] = K['sala']; im[(yy > 140) & (yy < GROUND) & (xx % 26 == 0)] = K['sala2']; rect(im, 0, 140, AW, 12, K['br1']); rect(im, 0, 152, AW, 2, K['ink'])
    rect(im, 150, 190, 62, 56, K['br0']); rect(im, 153, 193, 56, 50, K['rio2']); rect(im, 180, 193, 2, 50, K['br0']); rect(im, 140, 296, 110, 44, K['b2']); rect(im, 140, 290, 110, 10, K['white']); im[GROUND:] = K['br1']; im[GROUND:GROUND + 3] = K['br0']; return im
BG = dict(trilho=trilho(), lab=lab(), rio=rio(), quarto=quarto())

def tremzao(img, x, t, sp=0):
    """metrô na escala do Remo: frente em x, corpo saindo pela direita"""
    x = int(x) + (int(t * 24) % 2 if sp else 0); y = GROUND - 116
    rect(img, x + 10, y - 1, AW, 108, K['ink']); rect(img, x + 11, y, AW, 106, K['trainb']); rect(img, x + 11, y, AW, 7, K['st2'])
    for i in range(12): rect(img, x + i - 1, y + 14 - i, 1, 92 + i, K['ink']); rect(img, x + i, y + 15 - i, 1, 90 + i, K['trainb'])
    rect(img, x + 2, y + 24, 14, 34, K['ink']); rect(img, x + 3, y + 25, 12, 32, K['b4']); rect(img, x + 4, y + 26, 3, 28, K['white'])
    rect(img, x + 1, y + 78, AW, 7, K['am2'])
    for wx in range(x + 30, AW, 34): rect(img, wx - 1, y + 23, 26, 34, K['ink']); rect(img, wx, y + 24, 24, 32, K['b3']); rect(img, wx + 2, y + 26, 4, 28, K['b4'])
    disc(img, x + 4, y + 70, 5, K['white'], K['ink'])
    for wx in range(x + 26, AW + 12, 40):
        disc(img, wx, GROUND - 8, 9, K['ink']); disc(img, wx, GROUND - 8, 7, K['st1']); a = t * 10 * (1 if sp else .1); line(img, wx, GROUND - 8, wx + 6 * math.cos(a), GROUND - 8 + 6 * math.sin(a), K['st2'], 2)
        if sp:
            for j in range(4): q = (t * 5 + j / 4 + wx) % 1; rect(img, wx - 8 - q * 18, GROUND - 3 - q * 10 * (j % 2 + .5), 2, 2, K['am2'] if j % 2 else K['white'])
    return (x - 1, y - 2, AW, GROUND)
SEG = P(armR=(1.5, .12, .25), armL=(1.35, .15, .3), chest=(-.22, 0, 0), head=(-.05, 0, 0), legL=(.7, .12, .25), legR=(.15, .12, .5))
def seguraTrem(img, s, xr, xt, t, sp):
    s.add(tremzao(img, xt, t, sp)); inf, bb = C.putc(img, C.tremble(SEG, t, .05 if sp else .015), xr, GROUND, R, build=teia); s.add(bb); a = inf['wrR']; b = inf['wrL']
    for (sx, sy), dy, xx_ in ((a, 20, 6), (a, 66, 0), (b, 44, 0), (b, 92, 2)): web(img, (sx + 6, sy), (xt + xx_ + 1, GROUND - 116 + dy), t, 0, 1.5 if sp else .4, w=2)
    if sp:
        for j in range(6): q = (t * 4 + j / 6) % 1; rect(img, xr + 12 + q * 16, GROUND - 2 - q * 12 * (j % 3) / 2, 3, 2, K['white'])
    return inf
def barra(img, x, base, h, col, lbl, val): rect(img, x - 1, base - h - 1, 40, h + 2, K['ink']); rect(img, x, base - h, 38, h, col); b = panel(img, lbl, int(x + 19 - (tw(lbl, 2) + 10) / 2), base + 4, K['white']); draw_text(img, val, int(x + 19 - tw(val, 2) / 2), base - h + 4 if h > 20 else base - h - 18, K['ink'], 2); return (min(x, b[0]), base - h - 20, max(x + 39, b[2]), b[3])

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    if cena == 'gancho':
        img = BG['trilho'].copy(); tO = g('Remo') - .1
        if t < tO - .1:
            k = 1 - (1 - cl(t / 3.2)) ** 2; seguraTrem(img, s, 96 - 34 * k, 150 - 34 * k, t, t < 3.2); s.tremer = 1 if t < 3 and int(t * 12) % 3 == 0 else 0; s.humor = 'wow' if t < 3.4 else 'ok'
            if g('fio') - .15 <= t < g('aguenta') + .7: s.pun = (112, 262)
            if g('difícil') - .1 <= t: s.add(panel(img, 'O DIFÍCIL?', 34, 160, acc))
        else:
            s.add(tremzao(img, 116, t)); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 62, GROUND, R, build=teia)[1])
            if t > u: s.humor = 'wow'
    elif cena == 'forca' and t < f_('É'):
        img = BG['trilho'].copy(); k = eout(cl((t - S['forca']) / 1.2)); v = 300 * ease(cl((t - f_('segurar')) / (f_('mil') - f_('segurar') + .2)))
        x = int(lerp(290, 82, k)); y = GROUND - 31; s.add(train(img, x, y, t, True, 4)); web(img, (30, y + 6), (x - 4, y + 6), t, 0, 1, w=1); web(img, (30, y + 22), (x - 4, y + 22), t, 0, 1, w=1)
        s.add(C.putc(img, C.tremble(SEG, t, .03), 34, GROUND, .34, build=teia)[1])
        if t > f_('quatro') - .1:
            s.add(panel(img, '4 VAGÕES', 140, 282, K['white']))
        s.add(gauge(img, 116, 196, v, acc)); 
        if v > 290: s.tremer = 2 if t < f_('mil') + .4 else 0; s.humor = 'wow'
        if f_('mil') <= t < f_('mil') + 1: s.pun = (116, 206)
    elif cena == 'forca':
        img = BG['lab'].copy(); n = 20 * cl((t - f_('trinta') + .2) / 1.5); s.add(cars_on_thread(img, 104, t, n, t - f_('trinta') + .2, acc)); s.add(C.putc(img, pose_for('lookup', t, t), 196, GROUND, R, build=teia)[1])
        if t > f_('vinte') - .1: s.add(panel(img, '20 CARROS', 54, 250, acc)); s.humor = 'wow'
        if f_('pendurados') - .1 <= t < f_('pendurados') + 1: s.pun = (100, 196)
    elif cena == 'seda':
        img = BG['lab'].copy(); s.add(microscope(img, 58, 172, t, acc)); s.add(C.putc(img, C.apontar(t, s_('Nessa')) if t > s_('Nessa') else pose_for('look', t, t), 186, 270 + 0, .55, build=teia)[1]); rect(img, 160, 270, 56, 4, K['br1'])
        tm = s_('pouco') - .2; band = ease(cl((t - s_('um')) / (s_('doze') - s_('um')))); s.add(ruler(img, 306, t, band, t - tm if t > tm else None, acc))
        if t > tm: s.add(panel(img, 'O TREM', 40, 246, K['white'])); C.seta(img, 74, 268, 81, 286, K['white'], 1)
        if s_('um') <= t: s.add(panel(img, 'SEDA', 118, 278, acc))
        if s_('faixa') - .1 <= t < s_('faixa') + .9: s.pun = (98, 300)
        if t > s_('acertou') - .1: s.add(C.ok(img, 146, 180)); s.humor = 'wow'
    elif cena == 'campea' and t < c_('mais', 1) - .1:
        img = BG['rio'].copy()
        for j in range(20): x = (j * 47 + t * 14) % 290 - 10; rect(img, x, 268 + j * 9, 8, 1, K['rio2'])
        tu = c_('uma') - .2; imp = c_('absorver'); amp = 6 * math.exp(-max(0, t - imp) * 1.6) * math.sin((t - imp) * 14) if t > imp else 0
        for a, b in (((28, 160), (118, 226)), ((208, 178), (118, 226)), ((28, 300), (118, 226)), ((208, 300), (118, 226))): web(img, a, (b[0] + amp, b[1]), t, 2, .3, w=2)
        orb(img, 118 + amp, 226, 62, t); s.add((50, 160, 186, 292))
        if t < tu:                                                            # o tranco: algo bate na teia e ela segura
            k = cl((t - imp + .4) / .4); x = lerp(280, 124, k) + amp; car_y = lerp(180, 222, k)
            if t > imp - .4: rect(img, x - 1, car_y - 1, 36, 18, K['ink']); rect(img, x, car_y, 34, 16, K['trainb']); rect(img, x, car_y + 10, 34, 3, K['am2']); rect(img, x + 3, car_y + 3, 7, 5, K['b4']); rect(img, x + 14, car_y + 3, 7, 5, K['b4']); s.tremer = 2 if 0 < t - imp < .25 else 0
        else:
            spider(img, 118, lerp(160, 218, ease(cl((t - tu) / .6))), t, 1.7, .6)
            if t > c_('Madagascar') - .1: s.add(panel(img, 'MADAGASCAR', 60, 306, acc))
            if c_('energia') - .1 <= t < c_('energia') + 1: s.pun = (118, 226)
    elif cena == 'campea':
        img = BG['lab'].copy(); k = ease(cl((t - c_('dez') + .1) / .6)); s.add(barra(img, 54, 316, 16, K['cz'], 'KEVLAR', '1X')); s.add(barra(img, 128, 316, int(16 + 144 * k), acc, 'SEDA', '10X' if k > .9 else ''))
        spider(img, 147, 316 - 16 - 144 * k - 10 if k < .95 else 146 + 0, t, 1., .4) if k < .8 else None
        if t > c_('coletes') - .2: s.add(vest(img, 64, 262))
        s.humor = 'wow'
        if c_('dez') + .4 <= t < c_('dez') + .7: s.tremer = 2
        s.add(C.putc(img, pose_for('lookup', t, t), 208, GROUND, R, build=teia)[1])
    elif cena == 'pulso' and t < p_('E'):
        img = BG['lab'].copy(); k = cl((t - S['pulso'] - .3) / 1.2); s.add(C.putc(img, breathe(WRIST, t), 58, GROUND, R)[1])
        s.add(xray(img, 100, 200, t, k, acc, t - p_('glândula')))
        if t > p_('glândula') + .9: s.add(panel(img, 'GLÂNDULA?', 100, 286, K['white']))
        if p_('glândula') <= t < p_('glândula') + .9: s.pun = (150, 240)
        s.humor = 'squint'
    elif cena == 'pulso' and t < p_('Em'):
        img = BG['lab'].copy(); q = t - p_('comem'); al = 5 if q < 0 else max(1, 5 - int(q / .28) - 1); rect(img, 60, 262, 130, 78, K['br1']); rect(img, 60, 262, 130, 5, K['br2']); s.add(box_spiders(img, 72, 200, t, al, (q % .28) if 0 < q < 1.2 else None)); (p_('comem') - .1 <= t < p_('comem') + 1) or s.add(panel(img, f'ARANHAS: {al}', 70, 168, acc if al > 1 else K['vm2']))
        s.add(C.putc(img, pose_for('recoil', q, t) if q > 0 else pose_for('look', t, t), 34, GROUND, R)[1])
        if p_('comem') - .1 <= t < p_('comem') + 1: s.pun = (124, 230)
    elif cena == 'pulso':
        img = BG['lab'].copy(); (bb, (sx, sy)) = silkworm(img, 44, 232, t, 1.9); s.add(bb); rect(img, 30, 246, 90, 4, K['br1'])
        if t < p_('bicho-da-seda') + .5:
            k = ease(cl((t - p_('puseram')) / (p_('bicho-da-seda') - p_('puseram')))); spider(img, 78, lerp(160, 200, k), t, .8, .5) if k < .8 else None; C.seta(img, 78, 184, 78, 212, acc)
            s.add(panel(img, 'GENE', 90, 172, acc)); s.add((58, 150, 96, 216))
        if t > p_('fez') - .2: gold_spiral(img, sx, sy, t, cl((t - p_('fez') + .2) / 1.2)); s.add((sx, sy - 24, sx + 42, sy + 24))
        if t > p_('seis') - .3 and t < p_('A'):
            k = ease(cl((t - p_('seis') + .3) / .6)); s.add(barra(img, 118, 316, 18, K['cz'], 'KEVLAR', '1X')); s.add(barra(img, 198, 316, int(18 + 90 * k), acc, 'FIO', '6X' if k > .9 else ''))
        if t >= p_('A'):
            (p_('lagarta') - .1 <= t < p_('lagarta') + .9) or s.add(panel(img, 'FÁBRICA', 52, 172, K['white'])); s.add(C.putc(img, C.apontar(t, p_('A')) if t < p_('lagarta') else pose_for('shrug', t - p_('lagarta'), t), 186, GROUND, R, build=teia)[1])
            if p_('lagarta') - .1 <= t < p_('lagarta') + .9: s.pun = (80, 226); s.humor = 'wow'
    elif cena == 'placar':
        img = BG['trilho'].copy(); tP = n_('parte'); hot = t < tP + .75; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else breathe(WRIST, t) if t > n_('quem') else pose_for('recoil', t - tP, t), 46, GROUND, R, build=teia)[1])
        if t >= tP:
            s.add(C.carimbo(img, 'EM PARTE', 150 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2 if hot else 3)); s.humor = 'wow'
            if hot: s.pun = (150, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('teia') - .1: s.add(panel(img, 'TEIA', 90, 214, K['vd'])); s.add(C.ok(img, 184, 224))
        if t > n_('reprova') - .1: s.add(panel(img, 'PULSO', 90, 256, K['vm2'])); s.add(C.xis(img, 184, 266)); s.humor = 'squint'
    elif t >= D - LOOPEND:
        img = BG['trilho'].copy(); seguraTrem(img, s, 96, 150, ta, True)
    else:
        img = BG['quarto'].copy(); tm = l_('mirou'); tT = l_('teto'); tG = l_('grudou'); tA = l_('A'); tV = l_('E', 1); X = 90
        if t < tm:
            s.add(C.putc(img, breathe(WRIST, t), X, GROUND, R, build=teia)[1]); bb, (sx, sy) = silkworm(img, 150, 284, t, 1.); s.add(bb)
            if t > l_('Encheu'): web(img, (148, 284), (X + 14, 288), t, 3, .5, K['f1']); s.add(panel(img, 'SEDA', 34, 170, acc))
        elif t < tG:
            inf, bb = C.putc(img, keyp([(0, breathe(IDLE, t)), (.3, SHOOT_UP), (9, SHOOT_UP)], t - tm), X, GROUND, R, build=teia); s.add(bb)
            if t > tT: web(img, (inf['wrR'][0], inf['wrR'][1]), (X + 10, 154), t, 0, 1, K['f1'], 2)
        else:                                                                 # pendurado pelo topete
            k = eout(cl((t - tG) / .5)); sw = 7 * math.sin((t - tG) * 2.6); up = 26 * k + 2 * math.sin(t * 5)
            pose = P(armL=(.9 + .4 * math.sin(t * 6), .4, .5), armR=(.8 - .4 * math.sin(t * 6), .4, .5), legL=(.3 + .3 * math.sin(t * 5), .1, .5), legR=(.1 - .3 * math.sin(t * 5), .1, .6), head=(-.1, 0, 0))
            if t > tV: pose = keyp([(0, pose), (.3, POINTC), (9, POINTC)], t - l_('Comenta')) if t > l_('Comenta') else pose
            inf, bb = C.putc(img, pose, X + sw, GROUND - up, R, build=teia, shadow=False, yaw=.3 if t < tV else 0.); s.add(bb); web(img, (X + 2, 154), (bb[0] + (bb[2] - bb[0]) / 2, bb[1] + 4), t, 0, .6, K['f1'], 2); disc(img, X + 2, 155, 5, K['f1'], K['ink'])
            s.humor = 'wow'
            if l_('teia') - .1 <= t < l_('aguentou') + .5: s.pun = (X, 238)
            if l_('mira') <= t < tV: s.add(panel(img, 'MIRA: 0', 130, 166, K['vm2'])); s.humor = 'squint'
            if t < tG + .2: s.tremer = 2
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
