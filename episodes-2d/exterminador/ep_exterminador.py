"""O Exterminador do Futuro: dá pra vestir um robô de pele viva? Obra citada no nome; robô de desenho nosso (sem o esqueleto do filme)."""
from comum import *
import comum as C
C.cores(dict(ceu='#8cb4d8', ceu2='#c4dcec', pred='#7088a8', pred2='#90a8c4', jan='#e8f0d0', calc='#b0aca4', calc2='#ccc8c0', calc0='#7c7870', lab='#cfe0dc', lab2='#b0c8c4', aco='#8c9cb0', aco2='#c0ccdc', aco3='#eef4fc', aco0='#4c5c74', olho='#48d8f0', olho2='#c8f8ff', pele='#e8a888', pele2='#f8c8a8', pele0='#b87058', pele1='#d08c6c', gel='#f0b8d8', gel2='#ffdcf0', gel0='#c878a8', fio='#fff0dc', curat='#f0e4c8', curat0='#c4ac84', sang='#c03440', sang2='#e86068', seca='#a89888', seca0='#786a5c', liq='#e87890', liq2='#f8a8b8', vidr='#d8f0f4', pena='#fff4c0'))
C.material('metal', ['#3c485c', '#748498', '#b0bccc', '#f0f6fc']); ROBO = C.variante('robo', {'*': 'metal'})
C.material('cam', ['#7c2c24', '#c04c38', '#e87c58', '#f8b890']); C.material('jeans', ['#20345c', '#38568c', '#5c80b8', '#94b4dc']); GENTE = C.variante('gente', {'preto2': 'cam', 'preto': 'jeans'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, p_, k_, c_, f_, n_, l_ = [_w(k) for k in ('gancho', 'pele', 'cola', 'corte', 'falta', 'placar', 'loop')]
ACCS = dict(hook='#ff6a5a', ch1='#ffb890', ch2='#ff9ad8', ch3='#ffd34d', ch4='#6fd8ff', score='#ffd34d', joke='#ff6a5a')
CH = dict(gancho='hook', pele='ch1', cola='ch2', corte='ch3', falta='ch4', placar='score', loop='joke')
SEALS = {S['pele']: '1 A PELE', S['cola']: '2 A COLA', S['corte']: '3 O CORTE', S['falta']: '4 O QUE FALTA'}; SD = N.SEAL_DUR; T1, T2 = 'EXTERMINADOR', 'PELE NO ROBÔ?'
LAB = [(0, g('Já') - .1, T1, T2, 'white'), (g('Já') - .1, g('Remo') - .2, 'JÁ DÁ PRA FAZER?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['pele'], 'MEDIDOR: WATT', None, 'acc'),
       (S['pele'] + SD, p_('Aí'), 'FEITA EM TÓQUIO', None, 'white'), (p_('Aí'), S['cola'], 'O ROBÔ SORRIU!', None, 'acc'),
       (S['cola'] + SD, k_('No'), 'POR QUE NÃO CAI?', None, 'white'), (k_('No'), S['corte'], 'FURINHOS EM V', None, 'acc'),
       (S['corte'] + SD, c_('Cortaram'), 'DEDO DE ROBÔ', None, 'white'), (c_('Cortaram'), S['falta'], '7 DIAS', None, 'acc'),
       (S['falta'] + SD, f_('O'), 'CADÊ ELE?', None, 'white'), (f_('O'), f_('E'), 'SEM SANGUE', None, 'acc'), (f_('E'), S['placar'], 'NÃO SENTE NADA', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('pele') - .1, 'TESTE REAL', None, 'white'), (l_('pele') - .1, l_('E', 1), 'EITA!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .6), (g('fizeram'), .8), (p_('sorriu'), .85), (k_('segura'), .85), (c_('fechou'), .9), (f_('sangue'), .4), (f_('sente'), .3), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('percebe'), g('metal'), g('Uót'), p_('sorriu'), k_('segura'), c_('fechou'), f_('sangue'), f_('cócega'), n_('parte'), l_('luva'), l_('Comenta')]

# ---------------- cenários ----------------
def rua():
    im = C.novo_fundo('#2c2438'); im[140:] = K['ceu']; im[220:] = K['ceu2']; r = np.random.default_rng(11); x = -8
    for c, h0, h1 in (('pred2', 110, 170), ('pred', 50, 120)):
        x = -8
        while x < AW:
            w = int(r.integers(30, 50)); h = int(r.integers(h0, h1)); a, b = max(0, x), min(AW, x + w); im[GROUND - h:GROUND, a:b] = K[c]
            if c == 'pred': [rect(im, wx, wy, 5, 7, K['jan']) for wy in range(GROUND - h + 8, GROUND - 10, 14) for wx in range(x + 6, x + w - 8, 11) if r.random() < .6]
            x += w + 2
    im[GROUND:] = K['calc']; rect(im, 0, GROUND, AW, 4, K['calc2']); [rect(im, x, GROUND + 4, 1, 140, K['calc0']) for x in range(0, AW, 34)]; rect(im, 0, GROUND + 40, AW, 2, K['calc0']); return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
BG = dict(rua=rua(), lab=lab())

# ---------------- objetos ----------------
def el(img, cx, cy, rx, ry, col, borda=None):
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    if borda is not None: img[((xx - cx) / (rx + 2)) ** 2 + ((yy - cy) / (ry + 2)) ** 2 < 1] = borda
    img[d < 1] = col
def rosto(img, cx, cy, pele=1., sor=0., t=0, cai=0., seca=0., s=1.):
    """rosto grande de robô (nosso: capacete liso, olhos redondos); pele = quanto já cobre de cima pra baixo; cai = pele escorregando"""
    P_ = lambda a: a * s; m = np.zeros((AH, AW, 3), np.uint8); q = np.zeros((AH, AW, 3), np.uint8); mk = ((xx - cx) / P_(46)) ** 2 + ((yy - cy) / P_(56)) ** 2 < 1
    def base(im, c, c2, c0, metal):
        rect(im, cx - P_(17), cy + P_(40), P_(34), P_(34), K['ink']); rect(im, cx - P_(15), cy + P_(40), P_(30), P_(34), c0)
        for sg in (-1, 1): el(im, cx + sg * P_(46), cy + P_(2), P_(7), P_(12), c0, K['ink'])
        el(im, cx, cy, P_(46), P_(56), c, K['ink']); mm = mk & (((xx - cx + P_(14)) / P_(40)) ** 2 + ((yy - cy + P_(16)) / P_(48)) ** 2 < 1); im[mm] = c2; im[mk & (xx > cx + P_(30))] = c0
        pisca = (t % 3.1) < .12
        for sg in (-1, 1):
            X, Y = cx + sg * P_(18), cy - P_(6)
            if metal: disc(im, X, Y, P_(11), K['ink']); disc(im, X, Y, P_(8), K['olho']); disc(im, X, Y, P_(3.5), K['olho2'])
            else:
                el(im, X, Y, P_(11), P_(1.5 if pisca else 7.5 - 2 * sor), K['white'], K['ink'])
                if not pisca: disc(im, X + math.sin(t * .8) * 2, Y, P_(4.5), K['olho']); disc(im, X + math.sin(t * .8) * 2, Y, P_(2), K['ink'])
        if metal:
            line(im, cx, cy - P_(54), cx, cy - P_(18), K['aco0'], 2); [disc(im, cx + a * P_(1), cy + b * P_(1), 2, K['aco0']) for a, b in ((-34, 18), (34, 18), (-26, -34), (26, -34), (-10, 46), (10, 46))]; rect(im, cx - P_(20), cy + P_(24), P_(40), P_(10), K['ink']); [rect(im, cx - P_(18) + j * P_(7.4), cy + P_(26), P_(5), P_(6), K['aco2']) for j in range(5)]; rect(im, cx - P_(4), cy + P_(6), P_(8), P_(9), c0)
        else:
            C.poli(im, [(cx - 2, cy - P_(4)), (cx + P_(7), cy + P_(13)), (cx - P_(5), cy + P_(13))], c0)
            for j in range(-16, 17): Y = cy + P_(28) - sor * P_(8) * ((j / 16.) ** 2) + sor * P_(3); rect(im, cx + j * P_(1.15), Y, 2, 3 + (sor * 3 if abs(j) < 12 else 0), K['pele0'] if abs(j) > 12 or not sor else K['sang'])
            if sor > .3: [el(im, cx + sg * P_(27), cy + P_(16), P_(8), P_(6), K['pele2']) for sg in (-1, 1)]
    rect(img, cx - 5, cy + 66, 10, max(0, GROUND - cy - 66), K['ink']); rect(img, cx - 3, cy + 66, 6, max(0, GROUND - cy - 66), K['aco0']); rect(img, cx - 26, GROUND - 7, 52, 7, K['ink']); rect(img, cx - 24, GROUND - 5, 48, 4, K['aco'])
    base(m, K['aco'], K['aco2'], K['aco0'], True); a, b, c0 = ('pele', 'pele2', 'pele1') if seca < .5 else ('seca', 'calc', 'seca0'); base(q, K[a], K[b], K[c0], False)
    if seca >= .5:
        for j in range(6): x0, y0 = cx - 30 + j * 12, cy - 40 + (j * 29) % 70; line(q, x0, y0, x0 + 7, y0 + 9, K['seca0'], 2); line(q, x0 + 7, y0 + 9, x0 + 3, y0 + 17, K['seca0'], 2)
    vm = m.any(-1); img[vm] = m[vm]
    if pele > 0:
        if cai: q = np.roll(q, int(cai), 0)
        vq = q.any(-1); lim = cy - P_(60) + P_(140) * pele; vq &= yy < lim + 4 * np.sin(xx * .25)
        img[vq] = q[vq]
    return (cx - P_(54), cy - P_(57), cx + P_(54), cy + P_(74))
def fusao(img, s, x, pose, ground, faixa, sc=R):
    """a mesma pessoa em pele e em metal: dentro da faixa do scanner aparece o robô"""
    a = img.copy(); _, bb = C.putc(img, pose, x, ground, sc, build=GENTE); C.putc(a, pose, x, ground, sc, build=ROBO); y0, y1 = faixa; img[int(y0):int(y1), max(0, x - 40):x + 40] = a[int(y0):int(y1), max(0, x - 40):x + 40]; s.add(bb); return bb
def scanner(img, x, y0, y1): 
    for y in (y0, y1): rect(img, x - 30, y - 1, 60, 3, K['ink']); rect(img, x - 29, y, 58, 1, K['vm2'])
    for sg in (-1, 1): rect(img, x + sg * 30 - 1, y0, 3, y1 - y0, K['ink'])
def camada(img, x0, x1, y, h, c, c2, lbl=None):
    rect(img, x0 - 1, y - 1, x1 - x0 + 2, h + 2, K['ink']); rect(img, x0, y, x1 - x0, h, c); rect(img, x0, y, x1 - x0, 3, c2)
def dedo(img, t, pele=1., corte=0., cura=0., curat=0.):
    """dedo de robô deitado: base na esquerda, ponta na direita"""
    y = 252; mexe = int(round(3 * math.sin(t * 2))); rect(img, 24, 226, 30, 114, K['ink']); rect(img, 26, 228, 26, 112, K['aco0'])
    for j, (x, w) in enumerate(((52, 52), (106, 46), (154, 40))): rect(img, x, y - 15 + mexe * j // 2, w, 30, K['ink']); rect(img, x + 1, y - 14 + mexe * j // 2, w - 2, 28, K['aco']); rect(img, x + 1, y - 14 + mexe * j // 2, w - 2, 5, K['aco2']); disc(img, x, y + mexe * j // 2, 6, K['aco0'], K['ink'])
    disc(img, 194, y + mexe, 15, K['aco'], K['ink'])
    if pele > 0:
        X = 60 + (152) * pele; h = 21; my = mexe / 2; m = (yy > y - h - 1 + my) & (yy < y + h + 1 + my) & (xx > 58) & (xx < min(X, 196)); m |= (np.hypot(xx - 194, yy - y - my) < h + 1) & (xx < X); mi = (yy > y - h + 1 + my) & (yy < y + h - 1 + my) & (xx > 60) & (xx < min(X, 196)); mi |= (np.hypot(xx - 194, yy - y - my) < h - 1) & (xx < X - 1); img[m] = K['ink']; img[mi] = K['pele']; img[mi & (yy < y - h + 8 + my)] = K['pele2']; img[mi & (yy > y + h - 7 + my)] = K['pele1']
        for xj in (106, 154): [rect(img, xj + q * 4 - 4, y - 9 + my, 1, 16, K['pele0']) for q in range(3)] if X > xj + 8 else None
        if pele >= 1: el(img, 204, y - 9 + my, 8, 6, K['pele2'], K['pele0'])
    if corte > 0:
        w = 5 * (1 - cura); L = int(24 * corte)
        if w > .5: C.poli(img, [(126, y - 14), (126 + w, y - 14 + L / 2), (128, y - 14 + L), (126 - w, y - 14 + L / 2)], K['aco2'], K['sang'])
        elif cura >= 1: line(img, 126, y - 12, 127, y + 8, K['pele2'], 1)
    if curat > 0: Y = lerp(170, y - 16, curat); rect(img, 106, Y - 1, 44, 32, K['ink']); rect(img, 107, Y, 42, 30, K['curat']); [disc(img, 113 + i * 10, Y + 6 + j * 9, 1.4, K['curat0']) for i in range(4) for j in range(3)]
    return (24, y - 22, 216, 340)
def luva(img, x, y, rot=0.):
    """pele da mão vazia, mole"""
    b = math.sin(rot * 6) * 2; rect(img, x - 7, y - 12, 14, 18, K['ink']); rect(img, x - 6, y - 11, 12, 16, K['pele'])
    for j in range(4): rect(img, x - 7 + j * 4, y + 4, 4, 11 + (j % 2) * 3 + b, K['ink']); rect(img, x - 6 + j * 4, y + 4, 2, 9 + (j % 2) * 3 + b, K['pele'])
    rect(img, x + 6, y - 4, 7, 5, K['ink']); rect(img, x + 6, y - 3, 6, 3, K['pele']); return (x - 8, y - 13, x + 14, y + 20)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt):
        m = 276 + 26 * math.sin(tt * 2.2 - .6); s.add(C.putc(img, pose_for('look', tt + 9, tt + 9), 52, GROUND, R)[1]); fusao(img, s, 150, breathe(IDLE, tt + 9), GROUND, (m - 17, m + 17)); scanner(img, 150, int(m - 17), int(m + 17))
    if cena == 'gancho':
        tF = g('Por') - .1; tJ = g('Já') - .1; tA = g('A') - .1; tR = g('Remo') - .15
        if t < tF:
            img = BG['rua'].copy(); inicio(img, t); s.humor = 'wow' if t > g('pele') else 'ok'
            if g('pele') - .1 <= t < g('pele') + .8: s.pun = (150, 286)
            if t > g('ninguém') - .1: x = 262 - (t - g('ninguém')) * 80; s.add(C.putc(img, pose_for('walk', t * 1.3, t), int(x), GROUND + 6, R, build=GENTE, yaw=None)[1]) if False else None; s.add(panel(img, 'OI, TUDO BEM?', 16, 226, K['white']))
        elif t < tJ:
            img = BG['lab'].copy(); tb = g('Por', 1) - .1; a = img.copy(); rosto(img, 126, 224, 1., .5, t); q = cl((t - tb) / .5) if t > tb else 0
            if q > 0: rosto(a, 126, 224, 0, 0, t); X = int(lerp(182, 126, ease(q))); img[140:346, X:] = a[140:346, X:]; rect(img, X - 1, 158, 3, 184, K['vm2'])
            s.add((70, 166, 182, 300)); s.humor = 'wow'
            if g('metal') - .1 <= t < g('metal') + .8: s.pun = (134, 226)
        elif t < tA: img = BG['rua'].copy(); s.add(C.putc(img, breathe(IDLE, t), 164, GROUND, R, build=ROBO)[1]); s.add(C.putc(img, pose_for('shrug', t - tJ, t), 74, GROUND, R)[1]); s.humor = 'squint'
        elif t < tR: img = BG['lab'].copy(); tv = g('viva') - .15; s.add(rosto(img, 150, 224, cl((t - tA) / .9), 1. if t > tv else 0, t)); s.add(C.putc(img, C.apontar(t, tA), 48, GROUND, R)[1]); s.humor = 'wow'; s.pun = (146, 236) if tv <= t < tv + .8 else None
        else: img = BG['rua'].copy(); u = g('Uót') - .2; s.add(C.putc(img, breathe(IDLE, t), 170, GROUND, R, build=ROBO)[1]); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 84, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'pele':
        tA = p_('Aí') - .1; tE = p_('em', 1) if False else p_('dois') - .15; tS = p_('sorriu') - .15; img = BG['lab'].copy()
        if t < tA:
            tc = p_('células') - .1; tk = p_('cultivaram') - .1; k = ease(cl((t - tk) / 1.3)) if t > tk else 0; cx, cy = 134, 254; m = ((xx - cx) / 78.) ** 2 + ((yy - cy) / 40.) ** 2; img[(((xx - cx) / 80.) ** 2 + ((yy - cy - 10) / 42.) ** 2) < 1] = K['ink']; img[m < 1] = K['vidr']; img[m < .84] = K['liq2']; s.add((54, 212, 214, 308)); r = np.random.default_rng(3)
            if k > 0: mm = m < .8 * k; img[mm] = K['pele']; img[mm & (m > .8 * k - .06)] = K['pele0']; img[mm & ((((xx - cx + 24) / 40.) ** 2 + ((yy - cy + 10) / 14.) ** 2) < k)] = K['pele2']
            if k < 1:
                n = 0 if t < tc else 34
                for j in range(n): a, q = r.uniform(0, 6.28), r.uniform(.1, .88); X, Y = cx + 72 * q * math.cos(a) + math.sin(t * 2 + j), cy + 36 * q * math.sin(a); (k * .9 < q) and (disc(img, X, Y, 4, K['pele'], K['pele0']), disc(img, X, Y, 1.5, K['sang']))
            if t > tc and k == 0: s.add(panel(img, 'CÉLULAS', 86, 178, acc))
            if k > .6: s.add(panel(img, 'PELE VIVA', 78, 178, acc)); s.humor = 'wow'
            if tc + .1 <= t < tc + .9: s.pun = (134, 236)
            if p_('pele', 1) - .1 <= t < p_('pele', 1) + .8: s.pun = (134, 220)
        else:
            k = ease(cl((t - p_('vestiram')) / 1.1)) if t > p_('vestiram') else 0; so = ease(cl((t - tS) / .4)) if t > tS else 0; s.add(rosto(img, 150, 226, k, so, t)); s.add(C.putc(img, pose_for('look', t, t) if t < tS else C.waving(t), 48, GROUND, R)[1]); s.humor = 'wow' if so else 'ok'; s.add(panel(img, '2024', 24, 196, acc)) if t > tE else None
            if tS + .1 <= t < tS + 1.: s.pun = (148, 240)
            if t > p_('bochecha') - .2: C.seta(img, 212, 280, 184, 250, acc, 2)
    elif cena == 'cola':
        tN = k_('Na') - .1; tR = k_('No') - .1; tG = k_('encheram') - .15; tO = k_('O') - .1; tS = k_('segura') - .1; img = BG['lab'].copy()
        if t < tN: te = k_('escorrega') - .5; c = 46 * ease(cl((t - te) / .9)) if t > te else 0; s.add(rosto(img, 150, 216, 1, 0, t, c)); s.add(C.putc(img, pose_for('look', t, t) if c == 0 else pose_for('recoil', t - te, t), 48, GROUND, R)[1]); s.humor = 'wow' if c else 'ok'
        elif t < tR:
            camada(img, 36, 218, 196, 36, K['pele'], K['pele2']); camada(img, 36, 218, 286, 36, K['sang2'], K['sang']); rect(img, 36, 233, 182, 53, K['curat']); b = 2 * math.sin(t * 4)
            for j in range(11): x = 46 + j * 16; q = cl((t - k_('fiozinhos') + .3 - j * .05) / .3); [rect(img, x + 3 * math.sin((y_ + j * 9) * .16) + b * .5, y_, 3, 2, K['pele0']) for y_ in range(233, 233 + int(53 * q), 2)]
            s.add((35, 195, 219, 323)); s.add(panel(img, 'PELE', 100, 204, acc)); s.add(panel(img, 'FIOZINHOS', 74, 250, K['white'])) if t > k_('prendem') else None; s.humor = 'ok'
            if k_('fiozinhos') + .2 <= t < k_('fiozinhos') + 1.: s.pun = (128, 260)
        else:
            q = ease(cl((t - k_('furinhos') + .2) / .5)); gq = ease(cl((t - tG) / .8)) if t > tG else 0; pq = ease(cl((t - tO + .2) / .8)) if t > tO - .2 else 0; pux = 5 * abs(math.sin((t - tS) * 7)) if tS < t < tS + 1.6 else 0; y0 = 262 - pux * .3
            camada(img, 36, 218, 262, 60, K['aco'], K['aco2'])
            for j in range(3):
                cx = 66 + j * 61; d = 40 * q
                if q > 0: C.poli(img, [(cx - 16, 262), (cx + 16, 262), (cx + 3, 262 + d), (cx - 3, 262 + d)], K['ink'], K['ink'])
                if gq > 0: k = gq; C.poli(img, [(cx - 3 - 11 * k, 262 + d - d * k), (cx + 3 + 11 * k, 262 + d - d * k), (cx + 2, 260 + d), (cx - 2, 260 + d)], K['gel'], K['gel0'])
            if gq > 0 and pq < 1:
                for j in range(3): cx = 66 + j * 61; gq < 1 and (rect(img, cx - 3, 226, 6, 36, K['gel2']), rect(img, cx - 6, 196, 12, 30, K['ink']), rect(img, cx - 5, 197, 10, 28, K['gel']))
            if pq > 0: Y = lerp(180, 226, pq) - pux; camada(img, 36, 218, int(Y), 34, K['pele'], K['pele2']); [rect(img, 58 + j * 61, Y + 34, 16, 262 - Y - 34, K['gel']) for j in range(3)] if pq == 1 else None
            if t > tS: C.seta(img, 128, 218, 128, 190 - pux, acc, 3); s.add(panel(img, 'NÃO SOLTA!', 70, 302, acc)); s.humor = 'wow'
            elif t > k_('gel') - .1 and pq == 0: s.add(panel(img, 'GEL', 108, 166, acc))
            s.add((35, 180, 219, 323))
            if k_('furinhos') + .2 <= t < k_('furinhos') + 1.: s.pun = (128, 286)
    elif cena == 'corte':
        img = BG['lab'].copy(); tc = c_('Cortaram') - .1; tb = c_('cobriram') - .1; te = c_('em') - .1; tf = c_('fechou') - .15; pl = ease(cl((t - c_('vestiram')) / .9)) if t > c_('vestiram') else 0; co = cl((t - tc) / .25) if t > tc else 0; cb = eout(cl((t - tb) / .4)) if t > tb else 0; cu = 1. if t > tf else 0
        if t > tf: cb = 0
        s.add(dedo(img, t, pl, co, cu, cb)); s.humor = 'squint' if tc < t < tb else 'wow' if t > tf else 'ok'; s.tremer = 2 if tc < t < tc + .2 else 0
        if t < c_('Antes') - .1: s.add(C.putc(img, C.apontar(t, S['corte']), 58, GROUND, .6)[1]) if False else None
        if t > te and t < tf: d = min(7, 1 + int(6.99 * cl((t - te) / (tf - te)))); s.add(panel(img, f'DIA {d}', 96, 292, acc))
        if t > tf: s.add(panel(img, 'FECHOU!', 88, 292, K['vd'])); s.add(C.ok(img, 192, 302)) if t > tf + .8 else None
        if tc < t < tb: s.add(panel(img, 'AI?', 146, 206, K['vm2']))
        if tc <= t < tc + .8: s.pun = (126, 254)
        if tf <= t < tf + .8: s.pun = (126, 262)
    elif cena == 'falta':
        tO = f_('O') - .1; tS = f_('Sem') - .1; tE = f_('E') - .1; tF = f_('fora') - .15
        if t < tO:
            img = BG['rua'].copy(); s.add(C.putc(img, pose_for('look', t, t) if t < f_('disfarçado') else pose_for('shrug', t - f_('disfarçado'), t), 70, GROUND, R)[1]); s.humor = 'squint'
            m = np.zeros_like(img); C.putc(m, IDLE, 166, GROUND, R, build=GENTE, shadow=False); v = m.any(-1); e = v & ~(np.roll(v, 1, 0) & np.roll(v, -1, 0) & np.roll(v, 1, 1) & np.roll(v, -1, 1)); img[e] = K['white']; w = tw('?', 4); draw_text(img, '?', 166 - w // 2, 282, K['white'], 4); s.add((146, 262, 188, GROUND))
        elif t < tF:
            img = BG['lab'].copy(); camada(img, 36, 218, 196, 110, K['pele'], K['pele2']); s.add((35, 195, 219, 307)); th = t < tS; r = [(50, 288), (92, 250), (128, 262), (168, 232), (206, 250)]
            for (a, b), (c, d) in zip(r, r[1:]): line(img, a, b, c, d, K['ink'], 15); line(img, a, b, c, d, K['pele1'], 11)
            for (a, b), (c, d) in ((r[1], (104, 214)), (r[2], (150, 292)), (r[3], (182, 208))): line(img, a, b, c, d, K['ink'], 9); line(img, a, b, c, d, K['pele1'], 6)
            s.add(panel(img, 'SEM SANGUE', 68, 166, acc)); s.humor = 'squint'
            if f_('comida') - .3 < t: s.add(C.xis(img, 128, 258, 24)); s.humor = 'wow'
            else: s.add(panel(img, 'VAZIO', 100, 264, K['white']))
            if f_('sangue') - .1 <= t < f_('sangue') + .7: s.pun = (118, 226)
        elif t < tE: img = BG['rua'].copy(); td = f_('dura') - .4; s.add(rosto(img, 150, 220, 1, 0, t, 0, 1. if t > td else 0)); s.add(C.putc(img, pose_for('recoil', t - td, t) if t > td else C.apontar(t, tF), 48, GROUND, R)[1]); s.humor = 'wow'; s.tremer = 2 if td < t < td + .2 else 0
        else:
            img = BG['lab'].copy(); s.add(rosto(img, 154, 220, 1, 0, .5)); inf, bb = C.putc(img, C.apontar(t, tE), 54, GROUND, R); s.add(bb); x, y = inf['wrL'][0] + 4, inf['wrL'][1] - 2; dx = 5 * math.sin(t * 16); line(img, x, y, 102 + dx, 256, K['ink'], 3); C.poli(img, [(88 + dx, 262), (106 + dx, 240), (118 + dx, 232), (112 + dx, 250), (96 + dx, 266)], K['pena'], K['ink']); s.humor = 'squint'
            if t > f_('nada') - .1: s.add(panel(img, '. . .', 196, 184, K['white']))
            if f_('cócega') - .1 <= t < f_('cócega') + .7: s.pun = (126, 246)
    elif cena == 'placar':
        img = BG['rua'].copy(); tP = n_('parte'); hot = t < tP + .75; tp = n_('A') - .1; td = n_('disfarce') - .1; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - td, t) if t > td else pose_for('recoil', t - tP, t), 46, GROUND, R)[1])
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 128, 236 if hot else lerp(236, 178, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tp: s.add(panel(img, 'PELE', 92, 218, K['vd'])); s.add(C.ok(img, 160, 228))
        if t > td: s.add(panel(img, 'DISFARCE', 92, 262, K['vm2'])); s.add(C.xis(img, 208, 272))
    elif t >= D - LOOPEND: img = BG['rua'].copy(); inicio(img, ta)
    else:
        tp = l_('pele') - .1; tE = l_('E', 1) - .1; c = l_('Comenta'); img = BG['rua'].copy(); MAO = P(armL=(1.25, .1, .25), armR=(.15, .25, .4))
        if t < tE:
            q = ease(cl((t - l_('Foi') + .1) / .7)) if t > l_('Foi') - .1 else 0; x = lerp(56, 92, q); bal = 3 * math.sin(t * 14) if q == 1 and t < tp else 0; mv = dict(MAO, armL=(1.25 + bal * .03, .1, .25)); a = np.zeros_like(img); inf2, bb2 = C.putc(a, mv if q > 0 else breathe(IDLE, t), AW - 158, GROUND, R, build=ROBO if t > tp else GENTE, shadow=False)
            a = a[:, ::-1]; v = a.any(-1); img[v] = a[v]; s.add((AW - bb2[2], bb2[1], AW - bb2[0], bb2[3])); u = t - tp
            pose = pose_for('walk', t * 1.2, t) if 0 < q < 1 else mv if q == 1 and u < 0 else breathe(IDLE, t) if q == 0 else keyp([(0, mv), (.4, P(armL=(1.9, .3, .4), armR=(.2, .3, .4), chest=(-.15, 0, 0)))], u); xx_ = x - (20 * eout(cl(u / .5)) if u > 0 else 0); inf, bb = C.putc(img, pose, xx_, GROUND, R); s.add(bb); s.humor = 'wow' if u > 0 else 'ok'
            if u > 0: s.add(luva(img, inf['wrL'][0] + 4, inf['wrL'][1] + 12, t)); s.tremer = 2 if u < .2 else 0
            if l_('inteira') - .1 <= t < l_('inteira') + .8: s.pun = (112, 286)
        else:
            for j, x in enumerate((104, 146, 190)):
                rb = t > l_('disfarçado') and j == int(t * 2.2) % 3; m = 276 + 24 * math.sin(t * 3); fusao(img, s, x, C.waving(t + j) if j == 1 else breathe(IDLE, t + j), GROUND, (m - 15, m + 15) if j == int(t * 1.1) % 3 else (0, 1)); j == int(t * 1.1) % 3 and scanner(img, x, int(m - 15), int(m + 15))
            s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 46, GROUND, R, yaw=0. if t >= c else None)[1]); s.humor = 'wow'; s.add(panel(img, 'QUAL É?', 106, 214, acc))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
