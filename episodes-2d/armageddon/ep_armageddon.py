"""Armageddon: bomba ou batida no asteroide? Obra citada no nome; asteroide, bomba, sonda e traje de desenho nosso."""
from comum import *
import comum as C
C.cores(dict(esp='#2c3464', esp2='#3c4880', esp0='#1c2248', neb='#54508c', est='#f0ecd8', roc='#a08c80', roc2='#c8b4a0', roc3='#e4d4bc', roc1='#786860', roc0='#50443f', cra='#645650', fogo='#ff8a3c', fogo2='#ffd060', fogo0='#d8402c', mar='#3878c8', mar2='#68a8e8', ter='#5cac5c', ter2='#90d078', nuv='#f4f8fc', bom='#4c5868', bom2='#8090a4', bom3='#c0ccd8', am3='#f4c43c', son='#d8dce4', son2='#ffffff', pain='#2c4c9c', pain2='#5c88dc', our='#e0a840', lab='#cfe0dc', lab2='#b0c8c4', dia='#9cd4ec', dia2='#d0ecf4', gra='#5ca858', gra2='#7cc870', tel='#c05040', tel2='#e07c60', par='#f0e0c0', mapa='#98cc88', mapa2='#b8e0a0', cas='#7c5c40'))
C.material('traje', ['#8c4418', '#d87020', '#f89c48', '#ffd098']); ASTRO = C.variante('astro', {'preto2': 'traje', 'preto': 'traje'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, b_, p_, v_, c_, n_, l_ = [_w(k) for k in ('gancho', 'bomba', 'pedacos', 'batida', 'cedo', 'placar', 'loop')]
ACCS = dict(hook='#ff9a4a', ch1='#ffd34d', ch2='#ff7a6a', ch3='#6fd8ff', ch4='#7ee08a', score='#ffd34d', joke='#ff9a4a')
CH = dict(gancho='hook', bomba='ch1', pedacos='ch2', batida='ch3', cedo='ch4', placar='score', loop='joke')
SEALS = {S['bomba']: '1 A BOMBA', S['pedacos']: '2 OS PEDAÇOS', S['batida']: '3 A BATIDA', S['cedo']: '4 A HORA CERTA'}; SD = N.SEAL_DUR; T1, T2 = 'ARMAGEDDON', 'BOMBA OU BATIDA?'
LAB = [(0, g('Daria') - .1, T1, T2, 'white'), (g('Daria') - .1, g('Remo') - .2, 'DARIA CERTO?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['bomba'], 'MEDIDOR: WATT', None, 'acc'),
       (S['bomba'] + SD, b_('Pra'), 'O TAMANHO DELE', None, 'white'), (b_('Pra'), S['pedacos'], '1 BILHÃO DE VEZES', None, 'acc'),
       (S['pedacos'] + SD, p_('Aí'), 'E SE RACHAR?', None, 'white'), (p_('Aí'), S['batida'], 'DUAS PEDRADAS', None, 'acc'),
       (S['batida'] + SD, v_('Jogou'), 'A NASA BATEU!', None, 'white'), (v_('Jogou'), v_('A', 0) if v_('A', 0) > v_('Jogou') else v_('meta') - .1, 'NAVE NA PEDRA', None, 'acc'), (v_('meta') - .1, S['cedo'], 'MUITO MAIS!', None, 'white'),
       (S['cedo'] + SD, c_('Deixou'), 'ANOS ANTES', None, 'acc'), (c_('Deixou'), S['placar'], 'NA ÚLTIMA HORA', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('direto') - .1, 'TESTE REAL', None, 'white'), (l_('direto') - .1, l_('E', 1), 'ERROU A CONTA', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .6), (g('Daria'), .4), (b_('bilhão'), .05), (p_('duas', 1), .05), (v_('bateu'), .7), (v_('Mudou'), .9), (c_('última'), .1), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('gigante'), g('racha'), g('Uót'), b_('bilhão'), p_('duas', 1), v_('bateu'), v_('Mudou'), c_('cedo'), n_('parte'), l_('direto'), l_('Comenta')]

# ---------------- cenários ----------------
def espaco():
    im = C.novo_fundo('#1c1830'); im[140:] = K['esp']; r = np.random.default_rng(6)
    for cx, cy, a, b, c in ((60, 190, 90, 30, 'esp2'), (200, 250, 100, 34, 'esp2'), (180, 180, 50, 14, 'neb')): im[(((xx - cx) / a) ** 2 + ((yy - cy + (xx - cx) * .3) / b) ** 2 < 1) & (yy > 140)] = K[c]
    for _ in range(90): x, y = int(r.uniform(0, AW)), int(r.uniform(142, 478)); im[y, x] = K['est']
    for _ in range(12): x, y = int(r.uniform(6, AW - 6)), int(r.uniform(150, 340)); rect(im, x - 1, y, 3, 1, K['est']); rect(im, x, y - 1, 1, 3, K['est'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def quintal():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[240:] = K['dia2']; [disc(im, x, y, r, K['nuv']) for x, y, r in ((30, 180, 9), (44, 176, 13), (60, 181, 9))]; im[(yy > 312 - 14 * np.sin(xx * .02 + 1)) & (yy < GROUND)] = K['gra2']; im[GROUND:] = K['gra']; rect(im, 0, GROUND, AW, 3, K['gra2']); return im
BG = dict(esp=espaco(), lab=lab(), quintal=quintal())

# ---------------- objetos ----------------
_RC = {}
def _rocha(r, seed=1):
    """pedra redonda e torta, com crateras e luz; guardada por tamanho"""
    r = max(3, int(r)); k = (r, seed)
    if k not in _RC:
        n = 2 * r + 9; y, x = np.mgrid[0:n, 0:n] - n // 2 + .01; a = np.arctan2(y, x); d = np.hypot(x, y); q = np.random.default_rng(seed); f = 1 - .10 * np.abs(np.sin(a * 2.5 + seed)) - .05 * np.sin(a * 7 + seed * 2) - .03 * np.sin(a * 13); im = np.zeros((n, n, 3), np.uint8); im[d < r * f + 1.6] = K['ink']; m = d < r * f; luz = (-x * .6 - y * .8) / r + .12 * np.sin(x * .5 / max(1, r / 30) + y * .3) ; im[m] = K['roc']; im[m & (luz > .32)] = K['roc2']; im[m & (luz > .66)] = K['roc3']; im[m & (luz < -.22)] = K['roc1']; im[m & (luz < -.62)] = K['roc0']
        for _ in range(9 if r > 14 else 3):
            aa, dd, cr = q.uniform(0, 6.28), q.uniform(0, .72) * r, q.uniform(.07, .2) * r; cx, cy = dd * math.cos(aa), dd * math.sin(aa); e = ((x - cx) / cr) ** 2 + ((y - cy) / (cr * .8)) ** 2; im[m & (e < 1)] = K['cra']; im[m & (e < 1.1) & (e > .7) & (y - cy > 0)] = K['roc3']
        _RC[k] = im
    return _RC[k]
def cola_(img, im, cx, cy, mask=None):
    h, w = im.shape[:2]; X, Y = int(cx - w // 2), int(cy - h // 2); x0, y0, x1, y1 = max(0, X), max(140, Y), min(AW, X + w), min(AH, Y + h)
    if x1 <= x0 or y1 <= y0: return
    s_ = im[y0 - Y:y1 - Y, x0 - X:x1 - X]; m = s_.any(-1)
    if mask is not None: m &= mask[y0 - Y:y1 - Y, x0 - X:x1 - X]
    img[y0:y1, x0:x1][m] = s_[m]
def rocha(img, cx, cy, r, seed=1, metade=None):
    im = _rocha(r, seed); n = im.shape[0]; mk = None
    if metade: X = np.mgrid[0:n, 0:n][1] - n // 2; Y = np.mgrid[0:n, 0:n][0]; z = 4 * np.sin(Y * .5) + 2 * np.sin(Y * 1.3); mk = X < z if metade < 0 else X > z
    cola_(img, im, cx, cy, mk); return (max(0, cx - r), max(140, cy - r), min(AW, cx + r), cy + r)
def cauda(img, cx, cy, r, t, dx=1., dy=-.55):
    for j in range(44):
        q = (t * 1.6 + j * .618) % 1; o = ((j * 7) % 19 - 9) / 9. * r * .75; X, Y = cx + dx * r * (.4 + 1.6 * q) - dy * o, cy + dy * r * (.4 + 1.6 * q) + dx * o
        if Y > 140: disc(img, X, Y, r * .34 * (1 - q) + 1, K[('fogo0', 'fogo', 'fogo2')[j % 3]])
def terra(img, cx, cy, r, t=0):
    d = np.hypot(xx - cx, yy - cy); m = d < r; img[(d < r + 5) & ~m] = K['mar2']; img[m] = K['mar']; f = np.sin((xx - cx) * .05 * 60 / r + 1.2 + t * .1) * np.cos((yy - cy) * .06 * 60 / r) + .4 * np.sin((xx + yy) * .11 * 60 / r + t * .1); img[m & (f > .35)] = K['ter']; img[m & (f > .8)] = K['ter2']; w = np.sin((yy - cy) * .16 * 60 / r + np.sin((xx - cx) * .04 + t * .3) * 2); img[m & (w > .93)] = K['nuv']; return (max(0, cx - r), max(140, cy - r), min(AW, cx + r), min(346, cy + r))
def bomba(img, x, y, s=1., t=0):
    """bomba nossa: barril com faixa amarela e luz"""
    w, h = 13 * s, 20 * s; C.poli(img, [(x - w, y - h * .7), (x - w * .6, y - h), (x + w * .6, y - h), (x + w, y - h * .7), (x + w, y + h * .8), (x + w * .6, y + h), (x - w * .6, y + h), (x - w, y + h * .8)], K['bom'], K['ink']); rect(img, x - w + 2, y - h * .7, 3 * s, h * 1.4, K['bom2']); rect(img, x - w + 1, y - 5 * s, 2 * w - 1, 10 * s, K['am3']); [C.poli(img, [(x - w + 3 + j * 7 * s, y - 5 * s), (x - w + 6 * s + j * 7 * s, y - 5 * s), (x - w + 3 * s + j * 7 * s, y + 5 * s), (x - w + j * 7 * s, y + 5 * s)], K['ink']) for j in range(1, 3)]
    disc(img, x, y - h * .55, 3.4 * s, K['vm2'] if int(t * 4) % 2 else K['fogo0'], K['ink']); return (x - w - 1, y - h - 1, x + w + 1, y + h + 1)
def sonda(img, x, y, s=1., t=0, fogo=True):
    """sonda nossa: cubo dourado com dois painéis"""
    for sg in (-1, 1): rect(img, x - 4 * s, (y - 34 * s) if sg < 0 else (y + 8 * s), 9 * s, 26 * s, K['ink']); rect(img, x - 3 * s, (y - 33 * s) if sg < 0 else (y + 9 * s), 7 * s, 24 * s, K['pain']); [rect(img, x - 3 * s, (y - 33 * s if sg < 0 else y + 9 * s) + q * 6 * s, 7 * s, max(1, s), K['pain2']) for q in range(1, 4)]
    rect(img, x - 10 * s, y - 9 * s, 20 * s, 18 * s, K['ink']); rect(img, x - 9 * s, y - 8 * s, 18 * s, 16 * s, K['our']); rect(img, x - 9 * s, y - 8 * s, 18 * s, 4 * s, K['fogo2']); rect(img, x + 9 * s, y - 4 * s, 5 * s, 8 * s, K['ink']); rect(img, x + 9 * s, y - 3 * s, 4 * s, 6 * s, K['son'])
    if fogo: q = (9 + 5 * math.sin(t * 30)) * s; C.poli(img, [(x - 10 * s, y - 4 * s), (x - 10 * s - q, y), (x - 10 * s, y + 4 * s)], K['fogo2'], K['fogo'])
    return (x - 11 * s, y - 35 * s, x + 15 * s, y + 35 * s)
def explosao(img, cx, cy, u, r=60):
    if not 0 <= u < 1: return
    k = eout(u); R_ = r * k
    for j in range(16): a = j * .3927; line(img, cx + R_ * .4 * math.cos(a), cy + R_ * .4 * math.sin(a), cx + R_ * 1.25 * math.cos(a), cy + R_ * 1.25 * math.sin(a), K['fogo2'], 3)
    if u < .7: disc(img, cx, cy, R_ * .9, K['fogo']); disc(img, cx, cy, R_ * .65, K['fogo2']); disc(img, cx, cy, R_ * .36, K['white'])
def casa(img, x, y):
    rect(img, x - 27, y - 40, 54, 40, K['ink']); rect(img, x - 26, y - 39, 52, 39, K['par']); C.poli(img, [(x - 34, y - 38), (x, y - 66), (x + 34, y - 38)], K['tel'], K['ink']); C.poli(img, [(x - 28, y - 41), (x, y - 63), (x + 4, y - 60), (x - 18, y - 41)], K['tel2']); rect(img, x - 7, y - 24, 14, 24, K['ink']); rect(img, x - 6, y - 23, 12, 23, K['cas']); [(rect(img, x + q, y - 31, 11, 11, K['ink']), rect(img, x + q + 1, y - 30, 9, 9, K['mar2'])) for q in (-22, 11)]; return (x - 34, y - 66, x + 34, y)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt): q = tt + 1; terra(img, 34, 372, 92, 0); cx, cy = 172 - q * 5, 218 + q * 4; cauda(img, cx, cy, 52, tt + 5); s.add(rocha(img, cx, cy, 52)); s.tremer = 1
    def solo(img, d=0):
        """superfície do asteroide para o Remo pisar"""
        m = yy > GROUND - 4 + 4 * np.sin((xx + d) * .06) * (np.abs(xx - 60) > 30); img[m] = K['roc']; img[m & (yy < GROUND + 5)] = K['roc3']; [img.__setitem__((((xx - x) / 16.) ** 2 + ((yy - y) / 5.) ** 2 < 1), K['cra']) for x, y in ((30, 372), (214, 380), (120, 420), (240, 440))]
    if cena == 'gancho':
        tS = g('solução') - .15; tP = g('A') - .1; tT = g('Terra') - .2; tD = g('Daria') - .1; tJ = g('Já') - .1; tR = g('Remo') - .15; img = BG['esp'].copy()
        if t < tS: inicio(img, t); s.humor = 'wow'; s.pun = (150, 236) if g('gigante') - .1 <= t < g('gigante') + .7 else None
        elif t < tP:
            solo(img); td = g('dentro') - .2; q = ease(cl((t - td) / .8)) if t > td else 0; rect(img, 130, GROUND - 4, 44, 60, K['roc0']); rect(img, 134, GROUND - 2, 36, 58, K['ink']); Y = lerp(286, 322, q); line(img, 152, 150, 152, Y - 20, K['bom3'], 2); rect(img, 96, 176, 70, 6, K['ink']); rect(img, 97, 177, 68, 4, K['am3']); rect(img, 96, 176, 6, 160, K['ink']); rect(img, 97, 177, 4, 160, K['am3']); s.add(bomba(img, 152, Y, 1.1, t)); s.add(C.putc(img, C.apontar(t, tS), 58, GROUND, R, build=ASTRO)[1]); s.humor = 'wow'
            img[346:, :] = K['roc1'] if False else img[346:, :]
            if g('bomba') - .1 <= t < g('bomba') + .7: s.pun = (140, 290)
        elif t < tD:
            u = t - (g('racha') - .1); terra(img, 34, 372, 92, 0); sep = 0 if u < 0 else 8 + 90 * ease(cl(u / 1.8)); [rocha(img, 142 + sg * sep * 1.1, 214 - sep * .5, 50, 1, sg) for sg in (-1, 1)]; s.add((92, 164, 192, 264)) if sep < 30 else None; explosao(img, 142, 214, u / .8, 62); s.humor = 'wow'; s.tremer = 4 if 0 < u < .4 else 0
            if t > g('salva') - .1: s.add(panel(img, 'UFA!', 30, 262, K['vd'])); s.humor = 'ok'
        elif t < tJ: img = BG['lab'].copy(); s.add(bomba(img, 170, 306, 1.6, t)); s.add(C.putc(img, pose_for('shrug', t - tD, t), 76, GROUND, R, build=ASTRO)[1]); s.humor = 'squint'
        elif t < tR:
            img = BG['lab'].copy(); to = g('outro') - .3; rect(img, 92, 170, 126, 100, K['ink']); rect(img, 95, 173, 120, 94, K['esp']); s.add((92, 170, 218, 270)); s.add(C.putc(img, C.apontar(t, tJ), 54, GROUND, R)[1])
            if t < to: bomba(img, 126, 214, .9, t); C.seta(img, 148, 214, 164, 214, K['white'], 2); rocha(img, 190, 214, 18, 2); t > g('conta') and s.add(C.xis(img, 154, 246, 9))
            else: x = lerp(112, 160, ease(cl((t - to) / .7))); rocha(img, 190, 214, 18, 2); sonda(img, x, 214, .8, t); s.humor = 'wow'
            if to <= t < to + .9: s.pun = (152, 220)
        else: solo(img); u = g('Uót') - .2; s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 92, GROUND, R, build=ASTRO)[1]); terra(img, 184, 214, 26, 0); s.add((156, 186, 212, 242)); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'bomba':
        tO = b_('O', 0) - .1; tP = b_('Pra') - .1; tp = b_('precisa') - .1
        if t < tO: img = BG['lab'].copy(); s.add(bomba(img, 160, 298, 1.9, t)); s.add(C.putc(img, C.apontar(t, S['bomba']), 66, GROUND, R)[1])
        elif t < tP:
            img = BG['esp'].copy(); tm = b_('quase') - .1
            if t < tm: s.add(rocha(img, 128, 226, 66)); s.add(panel(img, '1.000 KM', 84, 306, acc)) if t > b_('mil') - .1 else None; [C.seta(img, 128, 158 + 0, 128 + sg * 70, 158, acc, 2) for sg in (-1, 1)] if False else None; s.humor = 'wow'; line(img, 62, 300, 194, 300, acc, 2); [rect(img, x, 295, 2, 11, acc) for x in (62, 193)]
            else:
                img[140:346] = K['mar2']; m = (yy > 150) & (yy < 344) & (xx + 9 * np.sin(yy * .07) < 176 - (yy - 150) * .14) ; img[m] = K['mapa']; img[m & ((xx * 3 + yy * 5) % 47 < 4)] = K['mapa2']; q = ease(cl((t - tm) / .8)); x0, y0, x1, y1 = 158, 312, 78, 196; C.mistura(img, np.hypot(xx - 118, yy - 254) < 70 * q, K['roc'], .72); e = np.abs(np.hypot(xx - 118, yy - 254) - 70 * q) < 1.6; img[e] = K['ink']; line(img, x0, y0, lerp(x0, x1, q), lerp(y0, y1, q), K['white'], 3)
                for x, y, n in ((x0, y0, 'RIO'), (x1, y1, 'BRASÍLIA')): disc(img, x, y, 5, K['vm'], K['ink'])
                s.add(panel(img, 'RIO', 168, 302, K['white'])); s.add(panel(img, 'BRASÍLIA', 36, 164, K['white'])) if t > b_('Brasília') - .3 else None; s.humor = 'wow'
        elif t < tp:
            img = BG['lab'].copy(); rect(img, 96, 172, 122, 96, K['ink']); rect(img, 99, 175, 116, 90, K['esp0']); rocha(img, 132, 220, 24, 1); draw_text(img, '= ?', 166, 212, K['white'], 3); s.add((96, 172, 218, 268)); s.add(C.putc(img, C.apontar(t, b_('estudantes')), 56, GROUND, R)[1]); s.humor = 'ok'
        else:
            img = BG['esp'].copy(); tb = b_('bilhão') - .2; k = ease(cl((t - tb) / 1.1)) if t > tb else 0; s.add(bomba(img, 48, 306, .55, t)); s.add(panel(img, 'A MAIOR', 14, 320, K['white'])) if t > b_('maior') - .2 else None; s.humor = 'wow'
            if k > 0: r = 86 * k; disc(img, 148, 232, r, K['fogo0']); disc(img, 148, 232, r * .8, K['fogo']); disc(img, 148, 232, r * .52, K['fogo2']); s.add((148 - r * .8, 232 - r, 148 + r * .8, 232 + r)); s.tremer = 2 if k < 1 else 0
            if k >= 1 or t > tb + .3: w = tw('1.000.000.000', 2); rect(img, 148 - w // 2 - 5, 220, w + 10, 24, K['ink']); draw_text(img, '1.000.000.000', 148 - w // 2, 225, K['white'], 2)
            else: s.add(panel(img, 'PRECISA DE...', 74, 210, acc)) if k == 0 else None
            if tb + .7 <= t < tb + 1.: s.tremer = 3
    elif cena == 'pedacos':
        img = BG['esp'].copy(); tR = p_('Rachou') - .1; tS = p_('Se') - .1; tA = p_('Aí') - .1; td = p_('duas', 1) - .15; terra(img, 128, 420, 118, 0); s.humor = 'wow'
        if t < tR: y = 196 + 6 * math.sin(t * 2); cauda(img, 128, y, 36, t, .15, -1); s.add(rocha(img, 128, y, 36))
        else:
            u = t - tR - .25; sep = 0 if u < 0 else 4 + 16 * eout(cl(u / .6)); y = 200 + max(0, t - tS) * 9; [rocha(img, 128 + sg * sep, y, 36, 1, sg) for sg in (-1, 1)]; s.add((70, max(144, y - 36), 186, y + 36)); explosao(img, 128, y, u / .5, 34) if u >= 0 else None; s.tremer = 3 if 0 < u < .25 else 0
            if t > tS + .4 and t < tA: [C.seta(img, 128 + sg * 30, y + 34, 128 + sg * 30, y + 54, K['vm2'], 2) for sg in (-1, 1)] if y < 250 else None
            if t > tS and t < tA: s.add(panel(img, 'JUNTINHAS', 84, 166 if y > 230 else 152, acc)) if y > 232 else None
            if u > .2 and t < tS: s.pun = (128, 206) if u < 1. else None
            if t > tA:
                img = BG['esp'].copy(); terra(img, 128, 420, 118, 0); v = t - td; q = cl((v + .5) / .5) ** 2; [rocha(img, 128 + sg * lerp(26, 44, q), lerp(228, 312, q), 20, 3 + sg) for sg in (-1, 1)] if v < 0 else [explosao(img, 128 + sg * 44, 308, (v - (sg > 0) * .25) / .8, 44) for sg in (-1, 1)]; s.occ = []; s.tremer = 4 if 0 < v < .5 else 0
                if v < 0: pass
                else: s.add(panel(img, '2 PEDRADAS', 74, 172, K['vm2']))
    elif cena == 'batida':
        tE = v_('Em') - .1; tJ = v_('Jogou') - .1; tn = v_('numa') - .1; tM = v_('meta') - .15; tU = v_('Mudou') - .1; img = BG['esp'].copy()
        if t < tE: s.add(rocha(img, 180, 214, 26, 2)); solo(img); s.add(C.putc(img, C.apontar(t, S['batida']), 82, GROUND, R, build=ASTRO)[1])
        elif t < tJ:
            u = t - (v_('bateu') - .1); x = lerp(40, 132, cl((u + 1.9) / 1.9)); s.add(rocha(img, 184 + (8 * eout(cl(u / .6)) if u > 0 else 0), 236, 34, 2)); s.add(sonda(img, x, 236, 1.15, t)) if u < 0 else explosao(img, 150, 236, u / .9, 52); s.humor = 'wow'; s.tremer = 4 if 0 < u < .3 else 0; s.add(panel(img, '2022', 22, 164, acc)); s.add(panel(img, 'DE PROPÓSITO!', 58, 300, K['white'])) if t > v_('propósito') - .3 else None
            if 0 <= u < .8: s.pun = (152, 238)
        elif t < tM:
            for j in range(12): y = 150 + (j * 53) % 190; x = AW - ((t * 420 + j * 71) % (AW + 60)); rect(img, x, y, 34, 1, K['est'])
            if t < tn: s.add(sonda(img, 120 + 3 * math.sin(t * 5), 236, 1.7, t)); s.add(panel(img, '22.000 KM/H', 62, 312, acc)) if t > v_('vinte', 1) - .1 else None
            else: s.add(rocha(img, 170, 232, 58, 2)); s.add(sonda(img, 58 + (t - tn) * 6, 232, .5, t)); s.add(panel(img, '170 M', 144, 298, acc)) if t > v_('setenta') - .4 else None
            s.humor = 'wow'
        else:
            k2 = t > tU; cx, cy = 92, 226; ra = 52 if not k2 else lerp(52, 43, ease(cl((t - tU) / .6))); a = t * 1.8
            for q in range(44): b = q * .1428; rect(img, cx + 52 * math.cos(b), cy + 26 * math.sin(b), 2, 1, K['roc1']); k2 and rect(img, cx + ra * math.cos(b), cy + ra * .5 * math.sin(b), 2, 2, acc)
            px_, py = cx + ra * math.cos(a), cy + ra * .5 * math.sin(a); f = math.sin(a) > 0
            if not f: rocha(img, px_, py, 7, 2)
            rocha(img, cx, cy, 24, 5); f and rocha(img, px_, py, 7, 2); s.add((38, 198, 146, 254)); s.humor = 'wow' if k2 else 'ok'
            tm = v_('setenta', 1) - .1; s.add(panel(img, 'META', 154, 176, K['white'])); t > tm and s.add(panel(img, '73 S', 154, 198, K['white']))
            if t > tm: rect(img, 37, 283, 8, 14, K['ink']); rect(img, 38, 284, 6, 12, K['cz2']); s.add((37, 283, 45, 297))
            if k2: w = 178 * eout(cl((t - tU) / .7)); rect(img, 37, 303, w + 2, 18, K['ink']); rect(img, 38, 304, w, 16, acc); s.add((37, 303, 39 + w, 321)); s.add(panel(img, '32 MIN', 154, 236, acc)) if t > v_('trinta') - .1 else None; s.tremer = 2 if .5 < t - tU < .7 else 0
    elif cena == 'cedo':
        img = BG['esp'].copy(); tc = c_('mas') - .1; te = c_('Um') - .1; tL = c_('Deixou') - .1; tN = c_('Aí') - .1
        if t < te:
            s.add(rocha(img, 184, 206, 34, 2)); solo(img); s.add(C.putc(img, pose_for('shrug', t - S['cedo'], t) if t < tc else C.apontar(t, tc), 76, GROUND, R, build=ASTRO)[1]); s.humor = 'ok'
            if t > c_('cedo') - .1: s.add(panel(img, 'CEDO!', 118, 262, acc)); s.humor = 'wow'
        else:
            tarde = t >= tL; terra(img, 36, 300, 24, 0); s.add((8, 272, 64, 328)); x0, y0 = 220, 206; q0 = c_('empurrãozinho') - .1; [rect(img, lerp(x0, 40, j / 26.), lerp(y0, 296, j / 26.), 3, 1, K['roc2']) for j in range(26)]
            if not tarde:
                q = cl((t - te) / (tL - te - .3)); qe = .16; X = lerp(x0, 40, q); Y = lerp(y0, 296, q); dv = max(0, q - qe) * 118; Y -= dv; [rect(img, lerp(x0, 40, j / 40. * 1.), lerp(y0, 296, j / 40.) - max(0, j / 40. - qe) * 118, 3, 2, acc) for j in range(int(40 * q))]; s.add(rocha(img, X, Y, 14, 2)); 
                if t < q0 + .8: s.add(sonda(img, 226 - 2, 236, .5, t, True)) if False else sonda(img, lerp(196, 206, cl((t - te) / .6)), 238, .55, t) if q < qe + .02 else explosao(img, 196, 226, (t - te - (qe + .02) * (tL - te - .3)) / .6, 20)
                s.humor = 'wow'
                if t > c_('anos') - .1: s.add(panel(img, 'ANOS ANTES', 112, 262, acc))
                if t > c_('enorme') - .2: C.seta(img, 60, 262, 60, 214, acc, 2); s.add(panel(img, 'PASSOU LONGE', 36, 156, K['vd']))
            else:
                u = t - tN; ti = c_('sai') - .1; q = lerp(.62, .72, cl((t - tL) / (tN - tL))) if t < ti else lerp(.72, .95, cl((t - ti) / .5)); X, Y = lerp(x0, 40, q), lerp(y0, 296, q); s.add(panel(img, 'EM CIMA DA HORA', 40, 164, K['vm2']))
                if t < ti + .5: s.add(rocha(img, X, Y, 14, 2)); xs = lerp(150, X + 6, cl((t - tL) / 2.2)); t < tL + 2.2 and sonda(img, X + 2, lerp(334, Y + 18, cl((t - tL) / 2.2)) - 8, .5, t); explosao(img, X, Y + 14, (t - tL - 2.2) / .6, 14)
                else: explosao(img, 46, 292, (t - ti - .5) / 1.4, 54); s.tremer = 4 if t < ti + .8 else 0
                s.humor = 'wow'
    elif cena == 'placar':
        img = BG['quintal'].copy(); tP = n_('parte'); hot = t < tP + .75; tb = n_('Bomba') - .1; tt = n_('Batida') - .1; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else C.waving(t) if t > tt else pose_for('shrug', t - tb, t) if t > tb else pose_for('recoil', t - tP, t), 46, GROUND, R)[1])
        if t >= tP: s.add(C.carimbo(img, 'EM PARTE', 146 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(bomba(img, 108, 232, .8, t)); s.add(panel(img, 'TARDE', 126, 220, K['vm2'])); s.add(C.xis(img, 206, 230))
        if t > tt: s.add(sonda(img, 104, 294, .8, t)); s.add(panel(img, 'CEDO', 126, 284, K['vd'])); s.add(C.ok(img, 198, 294))
    elif t >= D - LOOPEND: img = BG['esp'].copy(); inicio(img, ta)
    else:
        td = l_('direto') - .1; ti = l_('dele') - .1; tE = l_('E', 1) - .1; c = l_('Comenta')
        if t < l_('Desviou') - .1: img = BG['quintal'].copy(); s.add(casa(img, 172, GROUND)); s.add(C.putc(img, C.waving(t), 74, GROUND, R)[1])
        elif t < td: img = BG['esp'].copy(); u = t - l_('Desviou') - .3; s.add(rocha(img, 168, 226 - max(0, u) * 14, 34, 2)); s.add(sonda(img, lerp(50, 122, cl((u + .5) / .5)), 246, .9, t)) if u < 0 else explosao(img, 136, 242, u / .7, 34); s.humor = 'wow'; s.tremer = 3 if 0 < u < .25 else 0
        elif t < tE:
            img = BG['quintal'].copy(); u = t - ti; q = cl(1 + u / .75); s.humor = 'wow'
            if u < 0: s.add(casa(img, 172, GROUND)); X, Y = lerp(250, 172, q), lerp(178, 300, q ** 1.5); q > 0 and (cauda(img, X, Y, 17, t, .8, -.8), rocha(img, X, Y, 17, 2))
            else: C.poli(img, [(136, GROUND), (142, GROUND - 14), (152, GROUND - 6), (164, GROUND - 18), (184, GROUND - 9), (196, GROUND - 17), (208, GROUND)], K['par'], K['ink']); C.poli(img, [(140, GROUND - 6), (156, GROUND - 24), (164, GROUND - 12)], K['tel'], K['ink']); s.add(rocha(img, 178, GROUND - 14, 19, 2)); explosao(img, 172, GROUND - 24, u / .7, 52); s.tremer = 4 if u < .4 else 0; u > .5 and s.add(panel(img, 'OPS', 156, 262, K['vm2']))
            s.add(C.putc(img, pose_for('lookup', t - td, t) if u < 0 else pose_for('recoil', u, t), 66, GROUND, R)[1])
        else:
            img = BG['quintal'].copy(); s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, GROUND, R, yaw=0. if t >= c else None)[1]); tb = l_('bomba') - .1; tt = l_('batida') - .1; s.humor = 'wow'
            if t > tb: s.add(bomba(img, 60, 292, 1.5, t)); s.add(panel(img, 'BOMBA?', 26, 226, acc))
            if t > tt: s.add(sonda(img, 196, 290, 1.15, t)); s.add(panel(img, 'BATIDA?', 150, 226, K['vd']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
