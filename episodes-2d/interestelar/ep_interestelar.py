"""Interestelar: uma hora vale sete anos? Obra citada no nome; o Remo faz o papel do astronauta (traje nosso, sem logo)."""
from arte_tempo import *
C.cores(dict(mar='#2c6a94', mar2='#4a94b8', mar3='#8cc8dc', onda='#24588a', onda2='#3f8abc', espuma='#e8f6fa', ceuA='#1a2444', ceuB='#34466e', ceuC='#5c7494', brasa='#ff9a3a', brasa2='#ffd27a', brasa3='#c0502a', vaz='#08081a', grn='#3e8a4a', grn2='#66b45a', lab='#cfe0dc', lab2='#b0c8c4', dia='#8fd0ec', dia2='#c4ecf8', sala='#d8c0a0', sala2='#c0a484', lousa='#24503e', papel='#fff6e0', ourob='#f0b83c', noite='#0c1230', marA='#3f7ab8', st3='#a4b0c0'))
C.material('grisalho', ['#6a7280', '#9aa4b2', '#c8d0da', '#f0f4f8']); C.material('jaleco', ['#9ab0b8', '#c4d6da', '#e4f0f2', '#ffffff']); C.material('verde', ['#1e4a34', '#2f7450', '#4fa070', '#8cd0a0'])
AMIGO = C.variante('amigo', {'preto2': 'verde', 'preto': 'verde'}); VELHO = C.variante('velho', {'preto2': 'verde', 'preto': 'verde', 'cabelo': 'grisalho', 'barba': 'grisalho'}); FISICO = C.variante('fisico', {'preto2': 'jaleco', 'cabelo': 'grisalho', 'barba': 'grisalho'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, p_, v_, c_, b_, n_, l_ = [_w(k) for k in ('gancho', 'gps', 'gravidade', 'cabeca', 'buraco', 'placar', 'loop')]
ACCS = dict(hook='#ffb04a', ch1='#5fe0a0', ch2='#b49aff', ch3='#ffd34d', ch4='#ff8a4a', score='#ffd34d', joke='#ffb04a')
CH = dict(gancho='hook', gps='ch1', gravidade='ch2', cabeca='ch3', buraco='ch4', placar='score', loop='joke')
SEALS = {S['gps']: '1 CELULAR', S['gravidade']: '2 POR QUÊ?', S['cabeca']: '3 VOCÊ', S['buraco']: '4 O FILME'}; SD = N.SEAL_DUR; tI = 'INTERESTELAR'
LAB = [(0, g('Você') - .1, tI, '1 HORA = 7 ANOS?', 'white'), (g('Você') - .1, g('quando') - .1, 'CORRE!', None, 'acc'), (g('quando') - .1, g('Isso') - .1, '7 ANOS DEPOIS', None, 'white'), (g('Isso') - .1, g('Remo') - .2, 'EXISTE?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['gps'], 'MEDIDOR: WATT', None, 'acc'),
       (S['gps'] + SD, p_('Parece'), 'GPS ADIANTA', None, 'white'), (p_('Parece'), S['gravidade'], 'SEM CORREÇÃO', None, 'acc'),
       (S['gravidade'] + SD, v_('A', 0), 'MENOS PESO', None, 'white'), (v_('A', 0), S['cabeca'], 'PESOU? ATRASOU', None, 'acc'),
       (S['cabeca'] + SD, c_('Ou'), 'TESTE DE 2010', None, 'white'), (c_('Ou'), c_('Uns'), 'CABEÇA VELHA', None, 'acc'), (c_('Uns'), S['buraco'], 'QUASE NADA', None, 'white'),
       (S['buraco'] + SD, b_('Então'), 'A CONTA', None, 'white'), (b_('Então'), b_('Só'), '60 MIL VEZES', None, 'acc'), (b_('Só'), b_('Um'), 'BURACO NEGRO', None, 'white'), (b_('Um'), S['placar'], 'A CONTA FECHA', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('Com'), 'NA VOLTA...', None, 'white'), (l_('Com'), l_('E', 1), 'COM JUROS!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'VOCÊ IRIA?', None, 'acc'), (D - LOOPEND, D + 1, tI, '1 HORA = 7 ANOS?', 'white')]
needle = N.needle_from([(0, .5), (g('sete'), .85), (g('Isso'), .4), (p_('Já'), .7), (v_('regra'), .6), (c_('cima'), .75), (c_('Uns'), .5), (b_('Então'), .15), (b_('ela'), .7), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('sete'), g('onda'), g('Uót'), p_('Já'), p_('erraria'), v_('Pesou'), c_('cabeça'), b_('sessenta', 1), b_('fecha'), n_('parte'), l_('juros'), l_('Comenta')]

# ---------------- o buraco negro (disco que atravessa a frente e halo dobrado, desenho nosso) ----------------
def buraco(img, cx, cy, r, t):
    tt = int(t * 12) / 12; x0, x1, y0, y1 = max(0, int(cx - 3.1 * r)), min(AW, int(cx + 3.1 * r)), max(136, int(cy - 1.8 * r)), min(AH, int(cy + 1.8 * r))
    X = xx[y0:y1, x0:x1] - cx; Y = yy[y0:y1, x0:x1] - cy; d = np.hypot(X, Y); a = np.arctan2(Y, X); sub = img[y0:y1, x0:x1]; dt = (xx[y0:y1, x0:x1] + yy[y0:y1, x0:x1]) % 2 == 0
    q = d / r + .06 * np.sin(a * 5 - tt * 3)
    for a0, a1, col, dd in ((1.0, 1.2, 'brasa2', 0), (1.2, 1.36, 'brasa', 0), (1.36, 1.5, 'brasa3', 0), (1.5, 1.6, 'brasa3', 1)): m = (q >= a0) & (q < a1); sub[m & dt if dd else m] = K[col]
    sub[d < r] = K['vaz']; sub[(d >= r - 1) & (d < r + .6)] = K['white']
    e = np.hypot(X / (2.9 * r), (Y - .06 * r) / (.24 * r)); s_ = .08 * np.sin(X / r * 6 - tt * 8)
    for a0, a1, col in ((.88, 1., 'brasa3'), (.66, .88, 'brasa'), (.3, .66, 'brasa2'), (0, .3, 'white')): sub[(e + s_ >= a0) & (e + s_ < a1) | ((a0 == 0) & (e + s_ < a1))] = K[col]
    return (int(cx - 1.6 * r), int(cy - 1.6 * r), int(cx + 1.6 * r), int(cy + 1.6 * r))

# ---------------- cenários ----------------
def oceano():
    im = C.novo_fundo('#10162e'); im[140:] = K['ceuA']; im[190:] = K['ceuB']; im[262:] = K['ceuC']; C.estrelas(im, 90, 230, 60, 3); im[292:] = K['mar']; im[318:] = K['mar2']; im[GROUND + 30:] = K['mar']; return im
def orbita():
    im = C.novo_fundo('#0a0e24'); im[140:] = K['noite']; C.estrelas(im, 90, 330, 110, 6); d = np.hypot(xx - 120, yy - 560); im[d < 262] = K['mar3']; im[d < 256] = K['marA']; r = np.random.default_rng(3)
    for k in range(9): x, y = r.uniform(0, 270), r.uniform(320, 480); im[(d < 254) & (np.hypot((xx - x) * .6, yy - y) < r.uniform(8, 18))] = K['grn2' if k % 2 else 'grn']
    return im
def espaco():
    im = C.novo_fundo('#0a0e24'); im[140:] = K['noite']; C.estrelas(im, 90, 470, 150, 6); return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def rua():
    im = C.novo_fundo('#24506e'); im[140:] = K['dia']; im[240:] = K['dia2']; r = np.random.default_rng(5); x = -4
    while x < AW: w = int(r.integers(24, 40)); h = int(r.integers(40, 100)); rect(im, x, GROUND - h, w, h, K['mar3']); x += w + 2
    im[GROUND:] = K['st1']; im[GROUND:GROUND + 5] = K['st3']; return im
def sala():
    im = C.novo_fundo('#3a2c24'); im[140:] = K['sala']; im[(yy > 140) & (yy < GROUND) & (xx % 26 == 0)] = K['sala2']; rect(im, 14, 232, 46, 108, K['br0']); rect(im, 17, 235, 40, 105, K['br1']); disc(im, 50, 290, 2, K['ourob']); im[GROUND:] = K['br1']; im[GROUND:GROUND + 3] = K['br0']; return im
BG = dict(mar=oceano(), orbita=orbita(), espaco=espaco(), lab=lab(), rua=rua(), sala=sala())
def agua(img, t):
    for j in range(26): x = (j * 47 + t * (12 + j % 4 * 6)) % 300 - 15; rect(img, x, 298 + (j * 31) % 170, 8 + j % 3 * 5, 1, K['mar3'])
def onda(img, x, h, t):
    """parede de água vindo da esquerda, com crista"""
    b = GROUND - 4; f = 2 * math.sin(t * 9); C.poli(img, [(-20, b), (-20, b - h * .9), (x - 60, b - h), (x - 24, b - h + f), (x + 4, b - h * .9), (x + 12, b - h * .74), (x - 6, b - h * .78), (x - 12, b - h * .5), (x - 2, b - h * .2), (x + 18, b)], K['onda'], None)
    C.poli(img, [(-20, b - h * .2), (-20, b - h * .8), (x - 60, b - h * .92), (x - 30, b - h * .9), (x - 34, b - h * .5), (x - 20, b)], K['onda2'])
    for j in range(16): u = j / 15; px = lerp(-10, x + 6, u); py = b - h * (.9 + .1 * math.sin(u * 2.6)) + 3 * math.sin(t * 11 + j); disc(img, px, py, 3 + j % 3, K['espuma'])
    for j in range(8): disc(img, x + 8 + 8 * math.sin(j * 2 + t * 7), b - 2 - j * 2, 3, K['espuma'])
    for j in range(6): yy_ = b - h * (.15 + .12 * j); line(img, -10, yy_, max(0, x - 40), yy_ - 5, K['mar2'], 1)
def respingo(img, x, t):
    for j in range(5): q = (t * 3 + j / 5) % 1; rect(img, x - 14 - q * 14 + j * 5, GROUND - 2 - 14 * math.sin(q * 3.14), 2, 2, K['espuma'])
def calendario(img, x, y, ano):
    rect(img, x - 1, y - 1, 62, 44, K['ink']); rect(img, x, y, 60, 42, K['papel']); rect(img, x, y, 60, 11, K['vm2']); draw_text(img, str(ano), x + 30 - tw(str(ano), 2) // 2, y + 20, K['ink'], 2); return (x - 1, y - 1, x + 61, y + 43)
def boletos(img, x0, x1, n, h, t=0, chuva=0):
    r = np.random.default_rng(4)
    for i in range(n):
        x = r.uniform(x0, x1 - 16); k = 1 - ((x + 8 - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2; y = GROUND - 9 - r.uniform(0, 1) * h * max(.1, k); rect(img, x - 1, y - 1, 20, 12, K['ink']); rect(img, x, y, 18, 10, K['papel'] if i % 3 else K['dia2'])
        for b in range(4): rect(img, x + 9 + b * 2, y + 3, 1, 5, K['ink'])
        rect(img, x + 2, y + 3, 5, 2, K['vm2'])
    for i in range(chuva): q = (t * .9 + i / chuva) % 1; x = x0 + (i * 53) % (x1 - x0 - 16); y = lerp(146, GROUND - 20, q); rect(img, x - 1, y - 1, 20, 12, K['ink']); rect(img, x, y, 18, 10, K['papel']); rect(img, x + 2, y + 3, 5, 2, K['vm2']); rect(img, x + 10, y + 3, 6, 5, K['ink'])
def rel(img, cx, cy, r, a, col): C.relogio(img, cx, cy, r, a, col); return (cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2)
def lencol(img, t, k, acc):
    """a massa afunda a grade; relógio perto anda devagar, longe anda rápido"""
    cx, cy = 118, 262; py = lambda x, y0: y0 + k * 46 * math.exp(-(math.hypot((x - cx) / 1.5, (y0 - cy) * 2) / 30) ** 2)
    for j in range(9):
        y0 = 226 + j * 10; pr = None
        for x in range(26, 214, 4):
            q = (x, py(x, y0)); pr and line(img, *pr, *q, K['roxo2'] if 'roxo2' in K else K['b3'], 1); pr = q
    for i in range(12):
        x = 28 + i * 16.8; pr = None
        for y0 in range(226, 308, 4):
            q = (x, py(x, y0)); pr and line(img, *pr, *q, K['b3'], 1); pr = q
    y = cy + k * 34; disc(img, cx, y, 17, K['marA'], K['ink']); disc(img, cx - 5, y - 4, 6, K['grn2']); disc(img, cx + 7, y + 5, 5, K['grn'])
    return (24, 222, 216, 330)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt): s.add(buraco(img, 150, 200, 25, tt)); agua(img, tt + 9); s.add(C.putc(img, breathe(IDLE, tt), 74, GROUND, R, build=astronauta)[1])
    if cena == 'gancho':
        tv = g('Você') - .1; tq = g('quando') - .1; tr = g('Remo') - .15
        if t < tv:
            img = BG['mar'].copy(); inicio(img, t); s.humor = 'wow' if t > g('sete') else 'ok'
            if t > g('hora') - .1: s.add(panel(img, '1 HORA', 104, 252, K['white']))
            if t > g('sete') - .1: s.add(panel(img, '= 7 ANOS', 104, 278, acc))
            if g('sete') <= t < g('sete') + .9: s.pun = (140, 262)
        elif t < tq:
            img = BG['mar'].copy(); s.add(buraco(img, 172, 194, 22, t)); agua(img, t * 3); k = cl((t - tv) / (tq - tv)); tc = g('corre') - .1
            if t > tv + .2: onda(img, lerp(-40, 86, ease(cl((t - tv - .2) / 1.7))), lerp(80, 160, k), t)
            x = 110 + 46 * cl((t - tc) / 1.6); s.add(C.putc(img, pose_for('walk', t * 1.7, t) if t > tc else pose_for('recoil', t - tv - .4, t) if t > tv + .4 else breathe(IDLE, t), x, GROUND, R, build=astronauta)[1])
            if t > tc: respingo(img, x, t)
            s.humor = 'wow'; s.tremer = 2 if t > g('onda') else 1 if t > tc else 0
        elif t < tr:
            img = BG['sala'].copy(); te = g('envelheceu'); s.add(C.putc(img, pose_for('walk', t, t) if t < te - .5 else pose_for('recoil', t - te + .5, t), lerp(50, 84, cl((t - tq) / (te - tq - .5))), GROUND, R, build=astro_sem)[1])
            s.add(C.putc(img, C.waving(t) if t < te else breathe(IDLE, t), 172, GROUND, R, build=VELHO, yaw=-E.YAW)[1]); an = 2026 + int(7 * cl((t - tq - .1) / .9)); s.add(calendario(img, 100, 160, an)); s.humor = 'wow' if t < g('Isso') else 'squint'
            if te - .1 <= t < te + .9: s.pun = (132, 262)
        else:
            img = BG['mar'].copy(); s.add(buraco(img, 172, 200, 22, t)); agua(img, t); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 80, GROUND, R, build=astronauta)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'gps':
        to = p_('Os') - .1; tp = p_('mas') - .15
        if to <= t < tp:
            img = BG['orbita'].copy(); a = -2.2 + (t - to) * .16; x, y = 120 + 150 * math.cos(a) * .8, 322 + 130 * math.sin(a); x = lerp(70, 150, (t - to) / (tp - to)); y = 206 - 14 * math.sin((t - to) / (tp - to) * 3.14)
            for j in range(40): u = j / 39; rect(img, 10 + u * 220, 220 - 28 * math.sin(u * 3.14), 2, 1, K['b3'])
            s.add(satellite(img, x, y, t)); s.add(rel(img, x, y - 28, 14, t * 5, acc)); s.add(rel(img, 118, 282, 14, t * 3, K['white'])); s.add(panel(img, 'AQUI', 142, 272, K['white']))
            for j in range(3): q = (t * 1.2 + j / 3) % 1; line(img, x - 4 - 14 * q, y + 12 + 40 * q, x + 4 + 14 * q, y + 12 + 40 * q, K['b4'], 1)
            if t > p_('trinta') - .1: s.add(panel(img, '+38 MILIONÉSIMOS', 24, 236, acc)); s.humor = 'wow'
        else:
            img = BG['rua'].copy(); dr = ease(cl((t - tp - .3) / 2.)) if t > tp else 0; s.add(phone_map(img, 106, 214, t, dr, acc)); s.add(C.putc(img, pose_for('look', t, t) if t < tp + 1.2 else pose_for('shrug', t - tp - 1.2, t), 56, GROUND, R)[1])
            if t < to: s.add(panel(img, 'GPS', 110, 178, acc)) if t > p_('celular') - .2 else None
            if t > p_('dez') - .15: s.add(panel(img, 'ERRO: 10 KM', 78, 193, K['vm2'])); s.humor = 'wow'
            if p_('dez') <= t < p_('dez') + .8: s.pun = (136, 226)
    elif cena == 'gravidade':
        ta_ = v_('A', 0) - .1; tp = v_('Pesou') - .1
        if t < ta_:
            img = BG['orbita'].copy(); s.add(satellite(img, 150, 190, t)); s.add(rel(img, 112, 190, 13, t * 5, acc)); s.add(rel(img, 112, 284, 13, t * 2, K['white']))
            for j in range(3): q = (t * 1.5 + j / 3) % 1; y = 258 + 18 * q; seta(img, 146 + j * 16, y - 8, 146 + j * 16, y + 14, K['vm2'], 3)
            q = (t % 1); 
            if t > v_('gravidade') - .2: seta(img, 180, 196 + 4 * q, 180, 208 + 4 * q, K['vm2'], 1); s.add(panel(img, 'FRACA', 52, 214, acc)); s.add(panel(img, 'FORTE', 52, 250, K['vm2']))
            if v_('fraca') - .1 <= t < v_('fraca') + .8: s.pun = (112, 226)
        elif t < tp:
            img = BG['espaco'].copy(); k = ease(cl((t - v_('quanto')) / 1.6)); s.add(lencol(img, t, k, acc)); s.add(rel(img, 196, 206, 14, t * 5, acc)); s.add(rel(img, 150, 246 + 14 * k, 12, v_('quanto') * 5 + (t - v_('quanto')) * (5 - 4.6 * k), K['white']))
            if t > v_('devagar') - .2: s.add(panel(img, 'PERTO: LENTO', 28, 170, K['white'])); s.add(panel(img, 'LONGE: RÁPIDO', 28, 194, acc))
        else:
            img = BG['lab'].copy(); u = t - tp; y = lerp(140, 252, cl(u / .22) ** 2); s.add(rel(img, 126, 302, 34, 1 + (u * .3 if u > .22 else u * 6), acc)); C.poli(img, [(100, y + 16), (108, y - 18), (144, y - 18), (152, y + 16)], K['st0'], K['ink']); rect(img, 118, y - 26, 16, 8, K['ink']); draw_text(img, 'KG', 126 - tw('KG', 2) // 2, int(y - 8), K['white'], 2)
            s.add(C.putc(img, pose_for('recoil', u - .1, t), 48, GROUND, R)[1]); s.tremer = 3 if .2 < u < .45 else 0; s.humor = 'squint'
            if .2 < u < 1: s.pun = (126, 272)
    elif cena == 'cabeca':
        to = c_('Ou') - .1; img = BG['lab'].copy()
        if t < to:
            td = c_('puseram') - .2; 
            for y in (232, 306): rect(img, 106, y, 112, 5, K['br1']); rect(img, 106, y + 5, 112, 1, K['ink'])
            if t > td: s.add(atomic(img, 114, 277, t, 3, K['white'])); s.add(rel(img, 190, 288, 14, t * 2.2, K['ink']))
            if t > td + .5: s.add(atomic(img, 114, 203, t, 6, acc)); s.add(rel(img, 190, 214, 14, t * (2.2 if t < c_('cima') else 4), K['vm2']))
            if t > c_('trinta') - .2: line(img, 98, 232, 98, 304, K['ink'], 2); rect(img, 94, 231, 10, 2, K['ink']); rect(img, 94, 304, 10, 2, K['ink']); s.add(panel(img, '33 CM', 34, 188, acc)); C.seta(img, 76, 210, 92, 250, K['ink'], 1)
            if t > c_('rápido') - .3: s.add(panel(img, 'MAIS RÁPIDO', 104, 180, K['vm2'])); s.humor = 'wow'
            s.add(C.putc(img, pose_for('look', t, t) if t < td else C.apontar(t, td), 56, GROUND, R)[1])
            if c_('cima') <= t < c_('cima') + .9: s.pun = (160, 222)
        else:
            inf, bb = C.putc(img, breathe(IDLE, t) if t < c_('Uns') else pose_for('shrug', t - c_('Uns'), t), 92, GROUND, R); s.add(bb); s.add(rel(img, 158, 250, 18, t * 4, K['vm2'])); line(img, 104, 274, 140, 256, K['ink'], 1)
            if t > c_('pés') - .8: s.add(rel(img, 158, 318, 18, t * 2.2, K['ink'])); line(img, 104, 334, 140, 324, K['ink'], 1)
            if t > c_('cabeça') + .9: s.add(panel(img, '+VELHA', 124, 206, K['vm2']))
            if c_('cabeça') - .1 <= t < c_('cabeça') + .9: s.pun = (128, 256)
            if t > c_('noventa') - .1: s.add(panel(img, '0,00000009 S', 60, 176, K['white'])); s.humor = 'squint'
    elif cena == 'buraco':
        te = b_('Então') - .1; ts = b_('Só') - .15; tu = b_('Um') - .15
        if t < te:
            img = BG['sala'].copy(); td = b_('Sete') - .1; s.add(C.putc(img, pose_for('lookup', t, t), 52, GROUND, R, build=astro_sem)[1]); s.add(calendario(img, 100, 176, 2026 + int(7 * cl((t - b_('sete') + .2) / .9)) if t > b_('sete') - .2 else 2026)); s.add(panel(img, '7 ANOS', 98, 236, K['white'])) if t > b_('sete') else None
            if t > b_('sessenta') - .1: s.add(panel(img, '61 MIL HORAS', 88, 270, acc)); s.humor = 'wow'
        elif t < ts:
            img = BG['espaco'].copy(); s.add(rel(img, 74, 226, 34, 1.2 + .05 * math.sin(t), K['vm2'])); s.add(rel(img, 176, 226, 34, t * 22, acc)); s.add(panel(img, 'LÁ', 60, 272, K['white'])); s.add(panel(img, 'TERRA', 146, 272, acc))
            if t > b_('sessenta', 1) - .1: s.add(panel(img, '60.000X', 84, 158, acc)); s.humor = 'wow'
            if b_('sessenta', 1) <= t < b_('sessenta', 1) + .8: s.pun = (124, 206)
        elif t < tu:
            img = BG['espaco'].copy(); k = ease(cl((t - ts) / 1.)); cx, cy = 118, 220; s.add(buraco(img, cx, cy, lerp(12, 38, k), t * 1.6)); a = -2.2 + (t - ts) * 1.1; px, py = cx + 72 * math.cos(a), cy + 34 * math.sin(a)
            if t > b_('girando') - .1: v = .97 * ease(cl((t - b_('girando')) / 1.)); rect(img, 40, 314, 160, 12, K['ink']); rect(img, 41, 315, int(158 * v), 10, acc); rect(img, 198, 308, 3, 24, K['vm2']); s.add(panel(img, 'GIRO', 40, 291, acc)); s.add(panel(img, 'LIMITE', 138, 291, K['vm2'])); s.add((40, 308, 201, 332))
            disc(img, px, py, 6, K['mar2'], K['ink']); disc(img, px - 2, py - 2, 2, K['espuma'])
            if b_('buraco') <= t < b_('buraco') + .9: s.pun = (cx, cy - 6)
            s.humor = 'wow'
        else:
            img = BG['lab'].copy(); rect(img, 88, 168, 128, 96, K['br1']); rect(img, 91, 171, 122, 90, K['lousa']); s.add((88, 168, 216, 264)); q = cl((t - tu) / 1.6); buraco(img, 126, 204, 13, t)
            for j, l in enumerate(('1H=7 ANOS',)):
                if q > .3 + j * .4: draw_text(img, l[:int(1 + (q - .3 - j * .4) * 30)], 100, 226 + j * 16, K['white'], 2)
            tf = b_('ela') - .1; s.add(C.putc(img, C.apontar(t, tu) if t < tf else C.waving(t), 58, GROUND, R, build=FISICO)[1])
            if t > tf: s.add(C.ok(img, 152, 249)); s.humor = 'wow'
            if tf + .1 <= t < tf + .8: s.pun = (150, 226)
    elif cena == 'placar':
        img = BG['mar'].copy(); agua(img, t); tP = n_('parte'); hot = t < tP + .75; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - n_('ninguém'), t) if t > n_('ninguém') else pose_for('recoil', t - tP, t), 52, GROUND, R, build=astronauta)[1])
        if t >= tP:
            s.add(C.carimbo(img, 'EM PARTE', 150 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2 if hot else 3)); s.humor = 'wow'
            if hot: s.pun = (150, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('tempo') - .1: s.add(panel(img, 'TEMPO', 92, 214, K['vd'])); s.add(C.ok(img, 188, 224))
        if t > n_('planeta') - .1: s.add(panel(img, 'PLANETA', 92, 256, K['vm2'])); s.add(C.xis(img, 204, 266)); s.humor = 'squint'
    elif t >= D - LOOPEND: img = BG['mar'].copy(); inicio(img, ta)
    else:
        tv = l_('voltou') - .2; tj = l_('Com')
        if t < tv: img = BG['mar'].copy(); s.add(buraco(img, 150, 200, 25, t)); agua(img, t); s.add(C.putc(img, C.waving(t), 74, GROUND, R, build=astronauta)[1]); s.add(panel(img, '1 HORA', 110, 256, K['white'])) if t > l_('uma') - .1 else None
        else:
            img = BG['sala'].copy(); u = t - tv; h = 60 * ease(cl(u / 1.)) + (34 * ease(cl((t - tj) / .7)) if t > tj else 0); c = l_('Comenta'); s.add(C.putc(img, pose_for('recoil', u, t) if u < 1.2 else C.apontar(t, c, POINTC) if t > c else pose_for('shrug', u, t), 116, GROUND - h * .3, R, build=astro_sem, yaw=0. if t > l_('E', 1) else None, shadow=False)[1])
            boletos(img, 62, 226, int(20 + h * 1.1), h * .62, t, 7 if tj - .1 < t < l_('E', 1) + .6 else 3 if u < 1.4 else 0); s.humor = 'wow'
            if t > l_('sete') - .1 and t < tj: s.add(panel(img, '7 ANOS', 96, 166, acc))
            if tj <= t < l_('E', 1): s.add(panel(img, '+ JUROS', 94, 166, K['vm2']))
            if t < tv + .3 or tj < t < tj + .3: s.tremer = 2
            if tj + .1 <= t < tj + .9: s.pun = (120, 272)
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
