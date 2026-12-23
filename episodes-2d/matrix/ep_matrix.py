"""Matrix: dá pra desviar de bala? Obra citada no nome; o Remo faz a pose com a roupa dele (sem casaco, óculos ou marca)."""
from comum import *
import comum as C
C.cores(dict(ceu='#8cb8a0', ceu2='#b4d8b8', ceu3='#5c8c7c', pred='#47706a', pred2='#6c988a', jan='#c8e8c0', laje='#7c8c88', laje2='#a8b8b0', laje0='#4c5c5c', cod='#4ce07a', cod0='#1f6a40', metal='#8890a0', metal2='#c4ccd8', cobre='#d08848', cobre2='#f4bc78', cobre0='#8a5028', lab='#cfe0dc', lab2='#b0c8c4', grama='#4a9a50', grama2='#62b464', dia='#8fd0ec', dia2='#c4ecf8', nuv='#f4fafc', sala='#d8c0a0', sala2='#c0a484', asa='#d8f0f8', mosca='#3a5a78', mosca2='#6890b8', olho='#d8403c', chin='#e0508c', chin2='#ff90b8'))
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, r_, b_, m_, f_, n_, l_ = [_w(k) for k in ('gancho', 'reflexo', 'bala', 'mosca', 'longe', 'placar', 'loop')]
ACCS = dict(hook='#6cf08c', ch1='#ffd34d', ch2='#ff9a5a', ch3='#6fd8ff', ch4='#c09aff', score='#ffd34d', joke='#6cf08c')
CH = dict(gancho='hook', reflexo='ch1', bala='ch2', mosca='ch3', longe='ch4', placar='score', loop='joke')
SEALS = {S['reflexo']: '1 O REFLEXO', S['bala']: '2 A BALA', S['mosca']: '3 A MOSCA', S['longe']: '4 A SAÍDA'}; SD = N.SEAL_DUR; T1, T2 = 'MATRIX', 'DESVIAR DE BALA?'
LAB = [(0, g('Mas') - .1, T1, T2, 'white'), (g('Mas') - .1, g('Remo') - .2, 'QUANTO TEMPO?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['reflexo'], 'MEDIDOR: WATT', None, 'acc'),
       (S['reflexo'] + SD, r_('E'), 'ACENDEU... JÁ!', None, 'white'), (r_('E'), S['bala'], 'SÓ O COMEÇO', None, 'acc'),
       (S['bala'] + SD, b_('De', 0), '375 M/S', None, 'acc'), (b_('De', 0), b_('Seu'), 'CHEGA EM 13 MS', None, 'white'), (b_('Seu'), b_('Você'), '233 CONTRA 13', None, 'white'), (b_('Você'), S['mosca'], '18X MAIS RÁPIDO', None, 'acc'),
       (S['mosca'] + SD, m_('O', 1) if m_('O', 1) > m_('O') else m_('O'), 'OLHO DE MOSCA', None, 'white'), (m_('Pra') - .01, m_('Só'), 'CÂMERA LENTA!', None, 'acc'), (m_('Só'), S['longe'], '4X NÃO BASTA', None, 'white'),
       (S['longe'] + SD, f_('E'), 'DE BEM LONGE', None, 'acc'), (f_('E'), S['placar'], 'E SAI DA FRENTE', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('coluna') - .1, 'TESTE REAL', None, 'white'), (l_('coluna') - .1, l_('E', 1), 'TRAVOU!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
LAB = [(a, (LAB[i + 1][0] if i + 1 < len(LAB) and (b > LAB[i + 1][0] or abs(LAB[i + 1][0] - b) > 1.3) and not any(abs(LAB[i + 1][0] - (v + SD)) < .01 for v in SEALS) else b), *r) for i, (a, b, *r) in enumerate(LAB)]
needle = N.needle_from([(0, .8), (g('Mas'), .4), (r_('quarto'), .3), (b_('treze'), .1), (b_('dezoito'), .05), (m_('existe'), .6), (m_('Só'), .2), (f_('longe'), .4), (n_('impossível'), .02)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('desviou'), g('Mas'), g('Uót'), r_('acende'), b_('pistola'), b_('dezoito'), m_('mosca'), f_('oitenta'), n_('impossível'), l_('travou'), l_('Comenta')]

# ---------------- cenários ----------------
def predios(im, seed, col, base, h0, h1, jan=None):
    r = np.random.default_rng(seed); x = -6
    while x < AW:
        w = int(r.integers(24, 42)); h = int(r.integers(h0, h1)); a, b = max(0, x), min(AW, x + w); im[base - h:base, a:b] = K[col]
        if jan:
            for wy in range(base - h + 6, base - 4, 11):
                for wx in range(x + 5, x + w - 5, 8):
                    if r.random() < .5 and 0 <= wx < AW - 3: rect(im, wx, wy, 3, 5, K[jan])
        x += w + 1
def telhado():
    im = C.novo_fundo('#0c2018'); im[140:] = K['ceu3']; im[180:] = K['ceu']; im[240:] = K['ceu2']; predios(im, 3, 'pred2', GROUND, 60, 130); predios(im, 8, 'pred', GROUND, 20, 70, 'jan')
    im[GROUND:] = K['laje']; rect(im, 0, GROUND - 8, AW, 8, K['laje0']); rect(im, 0, GROUND - 8, AW, 2, K['laje2']); im[GROUND:GROUND + 3] = K['laje2']
    for y in range(GROUND + 20, 480, 24): rect(im, 0, y, AW, 1, K['laje0'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def campo():
    im = C.novo_fundo('#24506e'); im[140:] = K['dia']; im[240:] = K['dia2']
    for x, y, r in ((48, 176, 11), (64, 170, 14), (82, 178, 10), (176, 206, 9), (190, 201, 11)): disc(im, x, y, r, K['nuv'])
    im[GROUND:] = K['grama']
    for x in range(0, AW, 44): rect(im, x, GROUND, 22, 140, K['grama2'])
    rect(im, 0, GROUND, AW, 3, K['nuv']); return im
def sala():
    im = C.novo_fundo('#3a2c24'); im[140:] = K['sala']; im[(yy > 140) & (yy < GROUND) & (xx % 26 == 0)] = K['sala2']; rect(im, 30, 180, 52, 44, K['br0']); rect(im, 33, 183, 46, 38, K['dia']); rect(im, 55, 183, 2, 38, K['br0']); rect(im, 178, 292, 70, 6, K['ink']); rect(im, 179, 293, 68, 4, K['br2']); rect(im, 184, 298, 5, 42, K['br0']); rect(im, 238, 298, 5, 42, K['br0']); im[GROUND:] = K['br1']; im[GROUND:GROUND + 3] = K['br0']; return im
BG = dict(telhado=telhado(), lab=lab(), campo=campo(), sala=sala())
def codigo(img, t, y1=138):
    """chuva de números verde na faixa de cima e no céu"""
    r = np.random.default_rng(2)
    for x in range(2, AW, 9):
        sp = r.uniform(24, 60); o = r.uniform(0, 160)
        if 24 < x < 232 and y1 < 139: L = 14
        for k in range(5):
            y = (t * sp + o - k * 10) % (y1 - 4)
            if 60 < y < 136 and 20 < x < 236: continue
            draw_text(img, str(int(r.integers(0, 10)) if True else 0), x, int(y), K['cod'] if k == 0 else K['cod0'], 1)

# ---------------- objetos ----------------
def bala(img, x, y, sc=1., rings=True, sg=-1):
    """bala de cobre com anéis de ar; sg = sentido"""
    if rings:
        for k in range(4):
            rx = x - sg * (14 + k * 13) * sc; rr = (5 + k * 2.6) * sc
            for a in np.linspace(-1.5, 1.5, int(26 * sc)): rect(img, rx - sg * math.cos(a) * rr * .35 * -1, y + math.sin(a) * rr, 1 if k > 1 else 2, 1, K['nuv'])
        line(img, x - sg * 8 * sc, y, x - sg * 66 * sc, y, K['ceu2'], 1)
    w, h = 9 * sc, 4 * sc; C.poli(img, [(x - sg * w, y - h), (x + sg * w * .3, y - h), (x + sg * w * .9, y - h * .5), (x + sg * w * 1.15, y), (x + sg * w * .9, y + h * .5), (x + sg * w * .3, y + h), (x - sg * w, y + h)], K['cobre'], K['ink']); rect(img, min(x - sg * w * .8, x), y - h * .5, w * .8, max(1, h * .4), K['cobre2']); return (x - w - 2, y - h - 2, x + w + 2, y + h + 2)
BEND = P(chest=(-.85, 0, 0), pel=(-.5, 0, 0), head=(-.35, 0, 0), legL=(1.05, .25, 1.2), legR=(.7, .25, 1.2), armL=(.2, 1.25, .2), armR=(.1, 1.3, .2))
def dobra(img, s, x, t, k=1., ground=GROUND):
    p = keyp([(0, breathe(IDLE, t)), (1, BEND)], k); p = dict(p, armL=(p['armL'][0] + .25 * k * math.sin(t * 5), p['armL'][1], p['armL'][2]), armR=(p['armR'][0] - .25 * k * math.sin(t * 5), p['armR'][1], p['armR'][2])); inf, bb = C.putc(img, p, x, ground, R); s.add(bb); return inf, bb
def lancador(img, x, y, t, fogo=0.):
    """máquina de teste que dispara (nada de gente atirando)"""
    rect(img, x - 22, y + 10, 44, GROUND - y - 10, K['ink']); rect(img, x - 21, y + 11, 42, GROUND - y - 11, K['st1']); rect(img, x - 21, y + 11, 42, 3, K['st2']); rect(img, x - 24, y - 10, 48, 21, K['ink']); rect(img, x - 23, y - 9, 46, 19, K['metal']); rect(img, x - 23, y - 9, 46, 4, K['metal2']); rect(img, x - 44, y - 5, 21, 10, K['ink']); rect(img, x - 44, y - 4, 20, 8, K['st0']); disc(img, x + 8, y + 2, 4, K['vm2'] if fogo else K['cod'], K['ink'])
    if fogo > 0:
        for j in range(9): a = j * .7; line(img, x - 48, y, x - 48 + math.cos(a) * 22 * fogo, y + math.sin(a) * 22 * fogo, K['f2'], 3)
        disc(img, x - 48, y, 9 * fogo, K['white'])
    return (x - 46, y - 11, x + 25, GROUND)
def crono(img, cx, cy, ms, txt, acc, r=24):
    rect(img, cx - 4, cy - r - 8, 8, 7, K['ink']); disc(img, cx, cy, r + 2, K['ink']); disc(img, cx, cy, r, K['white']); a = -math.pi / 2 + ms / 250 * math.tau * .8
    for k in range(12): q = k * math.tau / 12; rect(img, cx + (r - 4) * math.cos(q) - 1, cy + (r - 4) * math.sin(q) - 1, 2, 2, K['ink'])
    line(img, cx, cy, cx + (r - 7) * math.cos(a), cy + (r - 7) * math.sin(a), K['vm2'], 3); disc(img, cx, cy, 3, K['ink']); b = panel(img, txt, int(cx - (tw(txt, 2) + 10) / 2), cy + r + 5, acc); return (min(cx - r - 2, b[0]), cy - r - 8, max(cx + r + 2, b[2]), b[3])
def lampada(img, x, y, on):
    line(img, x, 140, x, y - 14, K['ink'], 2); rect(img, x - 7, y - 16, 14, 7, K['ink'])
    if on:
        C.mistura(img, np.hypot(xx - x, yy - y) < 34, K['f2'], .35)
        for j in range(10): a = j * .628; line(img, x + math.cos(a) * 18, y + math.sin(a) * 18, x + math.cos(a) * 27, y + math.sin(a) * 27, K['f2'], 2)
    disc(img, x, y, 13, K['ink']); disc(img, x, y, 12, K['f2'] if on else K['st1']); disc(img, x - 4, y - 4, 3, K['white']); return (x - 28, y - 28, x + 28, y + 28)
def mosca(img, x, y, s, t, voa=False):
    f = math.sin(t * 40) if voa else .3
    for sg in (-1, 1): m = (((xx - x + 3 * s + sg * 5 * s) / (7 * s)) ** 2 + ((yy - y + (7 + 3 * f) * s) / (3.4 * s)) ** 2) < 1; C.mistura(img, m, K['asa'], .75); e = np.abs((((xx - x + 3 * s + sg * 5 * s) / (7 * s)) ** 2 + ((yy - y + (7 + 3 * f) * s) / (3.4 * s)) ** 2) - 1) < .25 / s * 2; img[e] = K['mosca']
    for i in range(3): line(img, x - 4 * s + i * 4 * s, y + 3 * s, x - 7 * s + i * 6 * s, y + 8 * s, K['ink'], max(1, int(s * .6))) 
    for dx, rr, c in ((-5, 5.4, 'mosca'), (2, 4.4, 'mosca2'), (8, 4.2, 'olho')): disc(img, x + dx * s, y - (1 if dx > 5 else 0) * s, rr * s, K[c], K['ink'])
    disc(img, x + 7 * s, y - 2.5 * s, 1.2 * s, K['white']); disc(img, x - 7 * s, y - 2 * s, 1.4 * s, K['mosca2']); return (x - 14 * s, y - 12 * s, x + 13 * s, y + 9 * s)
def chinelo(img, x, y, t=0):
    C.poli(img, [(x - 34, y - 5), (x + 26, y - 6), (x + 36, y), (x + 26, y + 6), (x - 34, y + 5)], K['chin'], K['ink']); rect(img, x - 32, y - 4, 58, 3, K['chin2']); line(img, x + 20, y - 5, x - 2, y - 17, K['ink'], 4); line(img, x - 2, y - 17, x - 16, y - 5, K['ink'], 4); line(img, x + 20, y - 5, x - 2, y - 16, K['white'], 2); line(img, x - 2, y - 16, x - 16, y - 5, K['white'], 2); return (x - 36, y - 19, x + 38, y + 7)
def fita(img, x, y, w, n, t, col):
    rect(img, x - 1, y - 1, w + 2, 32, K['ink']); fw = w / n; k = int(t * 12) % n
    for i in range(n): rect(img, x + i * fw + 1, y + 5, max(1, fw - 2), 20, col if i <= k else K['st0'])
    for q in range(0, w - 3, 8): rect(img, x + q + 2, y + 1, 4, 2, K['st2']); rect(img, x + q + 2, y + 27, 4, 2, K['st2'])
    return (x - 1, y - 1, x + w + 1, y + 31)
def barrah(img, x, y, w, W_, col, lbl): rect(img, x - 1, y - 1, W_ + 2, 18, K['ink']); rect(img, x, y, W_, 16, K['cz2']); rect(img, x, y, max(2, w), 16, col); b = panel(img, lbl, x, y - 22, K['white']); return (x - 1, b[1], max(x + W_ + 1, b[2]), y + 17)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt):
        codigo(img, tt + 9); dobra(img, s, 104, tt * .5, 1.)
        for j, (y, o) in enumerate(((262, 0), (246, 90), (274, 170))): x = 250 - ((tt * 36 + o) % 300); s_ = bala(img, x, y, 1.1) if -20 < x < 290 else None
    if cena == 'gancho':
        tM = g('Mas') - .1; tR = g('Remo') - .15; tT = g('Tempo') - .1
        if t < tM:
            img = BG['telhado'].copy(); tt = t if t < tT else tT + (t - tT) * .25; inicio(img, tt); s.humor = 'wow'
            if g('dobrando') - .1 <= t < g('trás') + .5: s.pun = (112, 282)
            if g('raspando') - .4 <= t < g('raspando') + .7: s.pun = (112, 270)
            if tT < t < g('raspando') - .4: s.add(panel(img, 'TEMPO PARADO', 40, 166, acc))
        elif t < tR: img = BG['lab'].copy(); s.add(C.putc(img, pose_for('shrug', t - tM, t), 78, GROUND, R)[1]); s.add(crono(img, 170, 236, (t * 260) % 300, '? MS', acc, 34)); s.humor = 'squint'; s.pun = (170, 252) if g('teria') - .1 <= t < g('teria') + .8 else None
        else: img = BG['telhado'].copy(); codigo(img, t); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 90, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'reflexo':
        img = BG['lab'].copy(); on = r_('acende') - .05; tq = r_('quase') - .1; tE = r_('E') - .1; lig = t > on; s.add(lampada(img, 98, 190, lig)); k = 233 * cl((t - on - .3) / (r_('quarto') - on - .1)); re = on + .3
        if t > on: s.add(crono(img, 178, 226, k, f'{int(k)} MS', acc, 30)); s.humor = 'wow'
        go = r_('quarto') + .1; s.add(C.putc(img, C.tremble(pose_for('look', t, t), t, .0) if t < go else pose_for('hop', t, t) if go < t < go + .35 else pose_for('recoil', t - go - .35, t) if t < tE else pose_for('walk', .15 * min(1, (t - tE) / .5), t), 78, GROUND - (10 * math.sin(math.pi * (t - go) / .35) if go < t < go + .35 else 0), R)[1])
        if t > tE + .5: s.add(panel(img, 'SÓ COMEÇOU!', 112, 296, K['white']))
        if on <= t < on + .7: s.pun = (98, 212)
        if r_('segundo') - .2 <= t < r_('segundo') + .6: s.pun = (178, 236)
    elif cena == 'bala':
        tD = b_('De', 0) - .1; tS = b_('Seu') - .1; tV = b_('Você') - .1
        if t < tD:
            img = BG['lab'].copy(); f0 = b_('pistola') - .1; u = t - f0; s.add(lancador(img, 206, 262, t, max(0, 1 - u / .25) if u > 0 else 0))
            if u < 0: s.humor = 'squint'; s.add(C.putc(img, C.apontar(t, S['bala']), 60, GROUND, R)[1])
            else:
                x = 158 - 40 * u; s.add(bala(img, max(66, x), 262, 1.9)); s.humor = 'wow'; s.tremer = 3 if u < .3 else 0; s.add(panel(img, '375 M/S', 50, 196, acc)) if t > b_('trezentos') - .1 else None
                if .25 < u < 1.3: s.pun = (118, 256)
        elif t < tS:
            img = BG['lab'].copy(); f0 = b_('chega') - .3; u = t - f0; s.add(lancador(img, 206, 262, t, max(0, 1 - u / .25) if u > 0 else 0)); q = cl(u / .5); s.add(C.putc(img, breathe(IDLE, t), 58, GROUND, R)[1]); rect(img, 62, 322, 100, 2, K['ink']); rect(img, 62, 318, 2, 10, K['ink']); rect(img, 160, 318, 2, 10, K['ink']); s.add(panel(img, '5 METROS', 68, 298, K['white']))
            if u > 0: s.add(bala(img, lerp(152, 84, q), 262, 1.2)); s.add(crono(img, 116, 196, 13 * q, f'{int(13 * q)} MS', acc, 20)); s.humor = 'wow'; s.tremer = 2 if u < .3 else 0
            if b_('treze') <= t < b_('treze') + .8: s.pun = (112, 214)
        elif t < tV:
            img = BG['lab'].copy(); k = ease(cl((t - b_('leva')) / 1.1)) if t > b_('leva') else 0; s.add(barrah(img, 40, 222, 9, 176, K['cobre'], 'BALA: 13')); s.add(barrah(img, 40, 288, 176 * k, 176, acc, f'VOCÊ: {int(233 * k)}')); s.humor = 'squint'
        else:
            img = BG['lab'].copy(); k = cl((t - b_('dezoito') + .5) / .8); n = int(1 + 17 * k)
            for i in range(n): x = 48 + (i % 6) * 27; y = 200 + (i // 6) * 26; rect(img, x - 1, y - 1, 24, 22, K['ink']); rect(img, x, y, 22, 20, acc); disc(img, x + 11, y + 10, 6, K['white']); a = t * 8 + i; line(img, x + 11, y + 10, x + 11 + 5 * math.cos(a), y + 10 + 5 * math.sin(a), K['ink'], 1)
            s.add((46, 198, 210, 276)); s.add(panel(img, f'{n}X', 104, 288, acc)); s.humor = 'wow'
            if b_('dezoito') + .2 <= t < b_('dezoito') + 1.: s.pun = (128, 272)
    elif cena == 'mosca':
        tO = m_('mosca') - .15; tF = m_('percebe') - .15; tP = m_('Pra') - .1; tS = m_('Só') - .1
        if t < tO: img = BG['telhado'].copy(); codigo(img, t); dobra(img, s, 104, t * .4, 1.); s.add(bala(img, 190 - (t - S['mosca']) * 14, 258, 1.1)); s.humor = 'ok'
        elif t < tF:
            img = BG['sala'].copy(); s.add(mosca(img, 116, 256, 4.2, t, int(t * 2) % 2)); s.humor = 'wow'
            if tO + .1 <= t < tO + .9: s.pun = (124, 250)
            if t > m_('olho') - .1: s.add(panel(img, 'OLHO', 170, 214, acc)); C.seta(img, 182, 236, 166, 246, K['ink'], 1)
        elif t < tP:
            img = BG['lab'].copy(); s.add(mosca(img, 56, 206, 1.5, t)); s.add(fita(img, 84, 190, 130, 30, t * 2.4, acc)); s.add(panel(img, '300 POR S', 84, 226, acc))
            if t > m_('seu') - .15: s.add(C.putc(img, breathe(IDLE, t), 56, GROUND, .7)[1]); s.add(fita(img, 84, 268, 130, 7, t * .55, K['cz'])); s.add(panel(img, '65 POR S', 84, 304, K['white']))
            s.humor = 'wow'
        elif t < tS:
            img = BG['sala'].copy(); u = t - tP; rect(img, 0, 312, AW, 28, K['br1']); rect(img, 0, 308, AW, 5, K['br2']); y = lerp(168, 236, cl(u / 1.9)); hit = u > 2.4; fx = 100 + (70 * ease(cl((u - 1.5) / .6)) if u > 1.5 else 0); fy = 298 - (46 * ease(cl((u - 1.5) / .6)) if u > 1.5 else 0); y = y if u < 2.2 else lerp(236, 303, cl((u - 2.2) / .15) ** 2); s.add(mosca(img, fx, fy, 1.8, t, u > 1.5)); s.add(chinelo(img, 100, y)); s.humor = 'wow'; s.tremer = 3 if 2.33 < u < 2.55 else 0
            for j in range(3): rect(img, 74 + j * 24, y - 28 - j % 2 * 5, 2, 8, K['nuv'])
            if m_('câmera') - .2 <= t < m_('câmera') + .5: s.pun = (112, 264)
        else:
            img = BG['lab'].copy(); k = ease(cl((t - m_('dá')) / .5)); k2 = ease(cl((t - m_('precisa')) / .7)) if t > m_('precisa') else 0; h4, h18 = 32 * k, 144 * k2
            for x, h, c, l1, l2 in ((66, h4, 'mosca2', 'MOSCA', '4X'), (140, h18, 'vm2', 'VOCÊ', '18X')):
                rect(img, x - 1, 317 - h, 46, h + 1, K['ink']); rect(img, x, 318 - h, 44, h - 1, K[c]) if h > 1 else None; s.add(panel(img, l1, x + 22 - (tw(l1, 2) + 10) // 2, 320, K['white'])); 
                if h > 20: draw_text(img, l2, x + 22 - tw(l2, 2) // 2, int(318 - h + 6), K['white'], 2)
            s.add((65, 170, 186, 320)); s.add(mosca(img, 88, 300 - h4, 1.2, t)); s.humor = 'squint'
            if m_('dezoito') - .1 <= t < m_('dezoito') + .7: s.tremer = 1
    elif cena == 'longe':
        tE = f_('E') - .1; t8 = f_('oitenta') - .15; img = BG['campo'].copy(); f0 = f_('Enquanto') - .1; q = cl((t - f0) / (f_('metros') - f0)) if t > f0 else 0
        if t < tE:
            for x in (30, 210): line(img, x, GROUND, x, GROUND - 24, K['nuv'], 2); line(img, x, GROUND - 24, x + (10 if x < 99 else -10), GROUND - 24, K['nuv'], 2)
            s.add(lancador(img, 228 - 0, 306, t, max(0, 1 - (t - f0) / .25) if t > f0 else 0) if False else (0, 0, 0, 0)) if False else None
            xb = lerp(204, 62, q); s.add(C.putc(img, breathe(IDLE, t) if q < 1 else pose_for('hop', t, t) if t < f_('metros') + .4 else C.waving(t), 44, GROUND, .5)[1])
            rect(img, 206, 304, 26, GROUND - 304, K['ink']); rect(img, 207, 305, 24, GROUND - 305, K['metal']); rect(img, 196, 308, 11, 6, K['ink']); s.add((196, 303, 232, GROUND))
            if t < f_('longe') - .2: s.humor = 'squint'
            if 0 < q < 1: s.add(bala(img, xb, 311, .8)); s.add(crono(img, 100, 200, 233 * q, f'{int(233 * q)} MS', K['white'], 20))
            if q > 0: line(img, lerp(204, 62, q), 330, 204, 330, K['ink'], 2); s.add(panel(img, f'{int(87 * q)} M', 118, 284 if q < 1 else 270, acc))
            if q >= 1: s.humor = 'wow'; t > f_('sete') + .8 and s.add(panel(img, 'QUASE 1 CAMPO', 62, 236, K['white']))
            if f_('sete') <= t < f_('sete') + .8: s.pun = (126, 272)
        else:
            k = eout(cl((t - f_('tirar') + .1) / .5)) if t > f_('tirar') - .1 else 0; x = lerp(120, 66, k); s.add(C.putc(img, breathe(IDLE, t) if k == 0 else pose_for('hop', t, t) if k < .97 else pose_for('recoil', .4, t), x, GROUND - 14 * math.sin(math.pi * k), R)[1]); xb = lerp(262, -30, cl((t - f_('tirar') - .1) / .9)) if t > f_('tirar') else 256; 
            if xb < 232: s.add(bala(img, xb, 200 if False else 264, 1.2)) if not (40 < xb < 96 and k < .5) else None
            if k > 0:
                for j in range(5): rect(img, 128 + j * 6, 280 + j * 9, 12, 2, K['nuv'])
            s.humor = 'wow'
    elif cena == 'placar':
        img = BG['telhado'].copy(); codigo(img, t); tP = n_('impossível'); hot = t < tP + .75; tb = n_('De') - .1; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tb, t) if t > tb else pose_for('recoil', t - tP, t), 46, GROUND, R)[1])
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 142 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (142, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(bala(img, 148, 246 + 2 * math.sin(t * 5), 2.4, True, 1)); rect(img, 130, 282, 36, 6, K['ink']); s.add(panel(img, 'VENCEU!', 110, 286, acc))
    elif t >= D - LOOPEND: img = BG['telhado'].copy(); inicio(img, ta)
    else:
        tD = l_('Dobrou') - .1; tB = l_('desviou') - .1; tC = l_('coluna') - .1; c = l_('Comenta'); img = BG['sala'].copy(); k = ease(cl((t - tD) / .6)); tr = t if t < tC else tC; inf, bb = dobra(img, s, 104, tr * .6 if t < tC else tC * .6 + (.02 if int(t * 12) % 2 else 0), k)
        if tB < t < tB + 2.2: q = cl((t - tB) / 1.8); x = lerp(236, -10, q); y = 252 - 14 * math.sin(math.pi * q); disc(img, x, y, 6, K['white'], K['ink']); line(img, x - 3, y - 1, x + 2, y + 2, K['st2'], 1); [rect(img, x + 10 + j * 8, y - 3 + j * 2, 6, 1, K['nuv']) for j in range(3)]; s.add((x - 7, y - 7, x + 7, y + 7)) if x > 8 else None
        s.humor = 'wow' if t < tC else 'squint'
        if t > tC:
            u = t - tC; s.add(panel(img, 'CREC!', 88, 240, K['vm2'])) if u < 1.6 else None; s.tremer = 3 if u < .3 else 0
            for j in range(4): a = t * 4 + j * 1.57; rect(img, 100 + 20 * math.cos(a), 286 + 6 * math.sin(a), 3, 3, K['f2'])
            if .1 < u < 1.2: s.pun = (112, 282)
            if u > 1.6: s.add(panel(img, 'SOCORRO', 116, 226, K['white']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
