"""Velozes e Furiosos 5: dois carros arrastam um cofre? Obra citada no nome; carros e cofre nossos, sem marca."""
from comum import *
import comum as C
C.cores(dict(ceu='#f0a868', ceu2='#f8cc8c', ceu3='#d87c5c', morro='#7c6a78', morro2='#9c8088', pred='#e8d8b8', pred2='#c8b094', pred0='#8c7468', jan='#5c84a8', asf='#4c5260', asf2='#5e6474', faixa='#f0d060', preto_='#2c3040', preto2_='#484e62', verm='#c8382c', verm2='#f06448', verm0='#80201c', aco='#8c98a8', aco2='#b8c4d0', aco0='#5a6474', nota='#4c9c5c', nota2='#88cc88', lab='#cfe0dc', lab2='#b0c8c4', lousa='#24503e', pic='#3878b0', pic2='#64a4d8', fumo='#e8ecf0', faisca='#ffe070', madeira='#b88450', pele='#e0a878', noite='#2a2438', azulp='#3058a8'))
C.material('farda', ['#1c3468', '#3058a8', '#5c88d4', '#a0c0f0']); POL = C.variante('policial', {'preto2': 'farda', 'preto': 'farda', 'cabelo': 'farda'})
C.material('jaleco', ['#9ab0b8', '#c4d6da', '#e4f0f2', '#ffffff']); C.material('grisalho', ['#6a7280', '#9aa4b2', '#c8d0da', '#f0f4f8']); FISICO = C.variante('fisico', {'preto2': 'jaleco', 'cabelo': 'grisalho', 'barba': 'grisalho'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, p_, u_, c_, k_, n_, l_ = [_w(k) for k in ('gancho', 'peso', 'pneu', 'conta', 'truque', 'placar', 'loop')]
ACCS = dict(hook='#ffd34d', ch1='#7ee08a', ch2='#ff8a5a', ch3='#6fd8ff', ch4='#d0a0ff', score='#ffd34d', joke='#ffd34d')
CH = dict(gancho='hook', peso='ch1', pneu='ch2', conta='ch3', truque='ch4', placar='score', loop='joke')
SEALS = {S['peso']: '1 O PESO', S['pneu']: '2 O PNEU', S['conta']: '3 A CONTA', S['truque']: '4 O TRUQUE'}; SD = N.SEAL_DUR; T1, T2 = 'VELOZES 5', '2 CARROS, 1 COFRE'
LAB = [(0, g('Dá') - .1, T1, T2, 'white'), (g('Dá') - .1, g('Um') - .1, 'DÁ PRA FAZER?', None, 'acc'), (g('Um') - .1, g('Remo') - .2, 'A CONTA...', None, 'white'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['peso'], 'MEDIDOR: WATT', None, 'acc'),
       (S['peso'] + SD, p_('daria'), 'COFRE CHEIO', None, 'white'), (p_('daria'), p_('É'), '14 TONELADAS', None, 'acc'), (p_('É'), S['pneu'], 'DEZ CARROS', None, 'white'),
       (S['pneu'] + SD, u_('Ele'), 'NÃO É O MOTOR', None, 'white'), (u_('Ele'), u_('Passou'), 'TEM QUE AGARRAR', None, 'acc'), (u_('Passou'), u_('E', 1), 'PATINOU!', None, 'white'), (u_('E', 1), S['conta'], 'O COFRE GANHA', None, 'acc'),
       (S['conta'] + SD, c_('menos'), 'E AÍ, CORRE?', None, 'white'), (c_('menos'), c_('A'), '3,7 KM/H', None, 'acc'), (c_('A'), c_('Pra'), 'ANDANDO!', None, 'white'), (c_('Pra'), S['truque'], '467 CARROS', None, 'acc'),
       (S['truque'] + SD, k_('Em', 1), 'COFRE DE VERDADE', None, 'white'), (k_('Em', 1), S['placar'], 'O COFRE OCO', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('só'), 'TESTE REAL', None, 'white'), (l_('só'), l_('E', 1), 'SÓ O PARA-CHOQUE', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .8), (g('Dá'), .5), (g('chorar'), .15), (p_('daria'), .3), (u_('patina'), .2), (c_('menos'), .1), (c_('igual'), .05), (k_('verdade'), .6), (k_('oco'), .4), (n_('parte'), .5)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('arrancam'), g('chorar'), g('Uót'), p_('catorze'), u_('patina'), c_('andando'), c_('quatrocentos'), k_('oco'), n_('parte'), l_('só'), l_('Comenta')]

# ---------------- cenários ----------------
def fundo():
    im = C.novo_fundo('#4a2c34'); im[140:] = K['ceu3']; im[172:] = K['ceu']; im[222:] = K['ceu2']; disc(im, 60, 214, 20, K['faisca'])
    m = yy > 232 - 44 * np.exp(-((xx - 170) / 26.) ** 2) - 20 * np.exp(-((xx - 90) / 40.) ** 2); im[m & (yy < GROUND)] = K['morro2']; return im
def _casas():
    a = np.zeros((AH, AW, 3), np.uint8); r = np.random.default_rng(4); x = 0
    while x < AW - 22:
        w = int(r.integers(26, 44)); h = int(r.integers(44, 100)); c = ['pred', 'pred2', 'ceu', 'morro'][int(r.integers(0, 4))]; rect(a, x, GROUND - h, w, h, K['pred0']); rect(a, x + 1, GROUND - h + 1, w - 2, h - 1, K[c]); rect(a, x - 1, GROUND - h, w + 2, 4, K['pred0'])
        for y in range(GROUND - h + 10, GROUND - 14, 15):
            for q in range(x + 5, x + w - 8, 11): rect(a, q, y, 6, 8, K['pred0']); rect(a, q + 1, y + 1, 4, 6, K['jan'])
        x += w + 2
    return a
CASAS = _casas(); FUNDO = fundo()
def rua(d):
    im = FUNDO.copy(); r = np.roll(CASAS, -int(d * .6), 1); m = r.any(-1); im[m] = r[m]; im[GROUND - 22:] = K['asf2']; rect(im, 0, GROUND - 22, AW, 3, K['pred']); im[GROUND + 26:] = K['asf']
    for x in range(-int(d) % 54 - 54, AW, 54): rect(im, x, GROUND + 70, 28, 5, K['faixa'])
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
LAB_ = lab()

# ---------------- objetos ----------------
def roda(img, x, y, r, a):
    disc(img, x, y, r, K['ink']); disc(img, x, y, r * .62, K['aco2']); disc(img, x, y, r * .2, K['ink'])
    for k in range(5): q = a + k * 1.2566; line(img, x, y, x + r * .55 * math.cos(q), y + r * .55 * math.sin(q), K['aco0'], 2 if r > 9 else 1)
def cabeca(img, x, y): disc(img, x, y, 6, K['ink']); disc(img, x, y, 5, K['pele']); rect(img, x - 6, y - 6, 12, 5, K['ink']); rect(img, x + 1, y - 1, 5, 2, K['ink'])
def carro(img, x, y, t, col='preto', v=1., dirige=True, emp=0):
    """carro forte visto de lado, virado pra direita; x = centro, y = chão"""
    c, c2 = K[{'preto': 'preto_', 'verm': 'verm'}[col]], K[{'preto': 'preto2_', 'verm': 'verm2'}[col]]; b = (1 if int(t * 12) % 2 else 0) if v > .3 else 0; Y = y - b; r = lambda X, YY: (x + X, Y + YY + (emp * X / 50))
    if dirige: pass
    C.poli(img, [r(-24, -26), r(-14, -40), r(12, -40), r(24, -26)], K['ink'], K['ink']); C.poli(img, [r(-20, -26), r(-12, -37), r(-1, -37), r(-1, -26)], K['jan']); C.poli(img, [r(2, -26), r(2, -37), r(11, -37), r(20, -26)], K['jan'])
    if dirige: cabeca(img, *r(9, -29))
    C.poli(img, [r(-50, -22), r(-46, -28), r(-20, -28), r(26, -27), r(46, -24), r(51, -18), r(51, -7), r(-50, -7)], c, K['ink']); C.poli(img, [r(-48, -22), r(-45, -26), r(-20, -26), r(26, -25), r(44, -22)], c2)
    rect(img, x - 50, Y - 12, 101, 1, c2); rect(img, x + 45, Y - 20, 6, 4, K['faisca']); rect(img, x - 50, Y - 21, 4, 5, K['verm2']); line(img, x + 1, Y - 25, x + 1, Y - 9, K['ink'], 1); rect(img, x - 10, Y - 19, 6, 2, K['ink'])
    a = t * 22 * v; roda(img, x - 30, y - 9, 10, a); roda(img, x + 31, y - 9, 10, a)
    return (x - 52, y - 42, x + 53, y)
def cofre(img, x, y, s=70, porta=0., t=0, oco=False):
    """cubo de aço com porta redonda; x = centro, y = base"""
    h = s / 2; rect(img, x - h - 1, y - s - 1, s + 2, s + 2, K['ink']); rect(img, x - h, y - s, s, s, K['aco']); rect(img, x - h, y - s, s, 4, K['aco2']); rect(img, x - h, y - 5, s, 5, K['aco0'])
    for sx in (-1, 1):
        for sy in (.1, .9): disc(img, x + sx * (h - 5), y - s * sy, 2, K['aco0'])
    r = s * .34; cy = y - s * .5; disc(img, x, cy, r + 2, K['ink'])
    if porta > 0:
        disc(img, x, cy, r, K['ink'])
        for j in range(12): px_, py = x - r * .7 + (j % 4) * r * .38, cy + r * .5 - (j // 4) * r * .34; rect(img, px_, py, r * .34, r * .28, K['nota']); rect(img, px_ + 1, py + 1, r * .34 - 2, 2, K['nota2'])
        w = r * (1 - porta * .7); X = x + r + w * porta; m = (((xx - X) / max(2, w)) ** 2 + ((yy - cy) / r) ** 2) < 1; img[m] = K['aco2']; m2 = np.abs(((xx - X) / max(2, w)) ** 2 + ((yy - cy) / r) ** 2 - 1) < .12; img[m2] = K['ink']
    else:
        disc(img, x, cy, r, K['aco2']); disc(img, x, cy, r * .78, K['aco']); a = t
        for k in range(3): q = a + k * 2.094; line(img, x, cy, x + r * .55 * math.cos(q), cy + r * .55 * math.sin(q), K['ink'], 3); disc(img, x + r * .55 * math.cos(q), cy + r * .55 * math.sin(q), 2, K['ink'])
        disc(img, x, cy, r * .2, K['aco0'], K['ink'])
    return (x - h - 1, y - s - 1, x + h + 1, y + 1)
def cabo(img, x0, y0, x1, y1): line(img, x0, y0, x1, y1, K['ink'], 3); line(img, x0, y0, x1, y1, K['aco2'], 1)
def faiscas(img, x, y, t, n=12, k=1.):
    for j in range(n): q = (t * 4 + j / n) % 1; rect(img, x - 34 * q * (.5 + (j % 3) * .4), y - 2 - 18 * k * math.sin(q * 3.1) * (j % 4 + 1) / 4, 3 if j % 2 else 2, 2, K['faisca'] if j % 3 else K['white'])
def fumaca(img, x, y, t, n=7, r=8):
    for j in range(n): q = (t * 1.4 + j / n) % 1; disc(img, x - 40 * q + 5 * math.sin(j), y - 4 - 16 * q, r * (.4 + q * .8), K['fumo'] if j % 2 else K['aco2'])
def comboio(img, s, t, d, dx=0, v=1.):
    """dois carros puxando o cofre"""
    j = int(t * 12) % 2 if v > .3 else 0; cy = GROUND + 4; s.add(carro(img, 176 + dx, cy - 22, t + .3, 'verm', v)); cabo(img, 82 + dx, cy - 30, 126 + dx, cy - 34); s.add(cofre(img, 46 + dx, cy - j, 70, t=d * .02)); cabo(img, 82 + dx, cy - 18, 116 + dx, cy - 14); s.add(carro(img, 166 + dx, cy + 2, t, 'preto', v))
    if v > .3: faiscas(img, 30 + dx, cy, t)
def velocimetro(img, cx, cy, v, txt, acc):
    disc(img, cx, cy, 31, K['ink']); disc(img, cx, cy, 29, K['white'])
    for k in range(9): a = math.pi * (.85 + 1.3 * k / 8); line(img, cx + 22 * math.cos(a), cy + 22 * math.sin(a), cx + 27 * math.cos(a), cy + 27 * math.sin(a), K['verm'] if k > 6 else K['ink'], 2)
    a = math.pi * (.85 + 1.3 * cl(v)); line(img, cx, cy, cx + 20 * math.cos(a), cy + 20 * math.sin(a), K['verm'], 3); disc(img, cx, cy, 4, K['ink']); b = panel(img, txt, int(cx - (tw(txt, 2) + 10) / 2), cy + 12, acc); return (min(cx - 32, b[0]), cy - 32, max(cx + 32, b[2]), b[3])
def picape(img, x, y, t):
    C.poli(img, [(x - 27, y - 14), (x - 27, y - 22), (x - 4, y - 22), (x, y - 36), (x + 15, y - 36), (x + 20, y - 22), (x + 28, y - 20), (x + 28, y - 8), (x - 27, y - 8)], K['pic'], K['ink']); C.poli(img, [(x + 2, y - 24), (x + 4, y - 33), (x + 13, y - 33), (x + 17, y - 24)], K['pic2']); cabeca(img, x + 9, y - 27); roda(img, x - 16, y - 7, 7, t * 9); roda(img, x + 18, y - 7, 7, t * 9); return (x - 28, y - 37, x + 29, y)
VOLANTE = P(armL=(1.4, .2, .5), armR=(1.4, .2, .5))

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt): comboio(img, s, tt + 9, tt * 230)
    if cena == 'gancho':
        tD = g('Dá') - .1; tU = g('Um') - .1; tR = g('Remo') - .15
        if t < tD:
            img = rua(t * 230); inicio(img, t); s.humor = 'wow'; s.tremer = 1 if int(t * 12) % 3 == 0 else 0
            if g('cofre') - .1 <= t < g('cofre') + .8: s.pun = (60, 306)
            for j in range(5): q = (t * 1.3 + j / 5) % 1; x = 270 - 300 * q; rect(img, x, GROUND - 60 - 40 * math.sin(q * 3.1) - j * 6, 5, 4, K['pred0'])
        elif t < tU: img = rua(tD * 230); s.add(cofre(img, 164, GROUND, 84)); s.add(C.putc(img, pose_for('shrug', t - tD, t), 74, GROUND, R)[1]); s.humor = 'squint'; s.add(panel(img, 'DÁ?', 148, 226, acc)) if t > g('isso') else None
        elif t < tR:
            img = LAB_.copy(); q = cl((t - tU) / 1.4); rect(img, 90, 166, 126, 92, K['madeira']); rect(img, 93, 169, 120, 86, K['lousa']); s.add((90, 166, 216, 258)); tc = g('chorar') - .1; s.add(C.putc(img, C.apontar(t, tU) if t < tc else pose_for('shrug', t - tc, t), 58, GROUND, R, build=FISICO)[1])
            rect(img, 104, 182, 14, 14, K['white']); rect(img, 107, 185, 8, 8, K['lousa'])
            for j in range(2): rect(img, 140 + j * 32, 186, 22, 7, K['white']); rect(img, 145 + j * 32, 182, 10, 4, K['white'])
            draw_text(img, '= ?' if t < tc else '= :(', 126, 212, K['white'], 3); [line(img, 100 + i * 14, 244, 108 + i * 14, 244, K['white'], 1) for i in range(int(8 * q))]
            s.humor = 'squint' if t > tc else 'ok'
            if tc <= t < tc + .8: s.pun = (150, 226)
        else: img = rua(tD * 230); u = g('Uót') - .2; s.add(carro(img, 170, GROUND + 4, 0, 'verm', 0, False)); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 78, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'peso':
        tE = p_('É') - .1; tc = p_('com') - .1; tt = p_('daria') - .1
        if t < tE:
            img = LAB_.copy(); q = ease(cl((t - tt) / .9)); w = 1.5 * q; rect(img, 92, 326, 116, 14, K['ink']); rect(img, 93, 327, 114, 12, K['st1']); s.add(cofre(img, 150, 326 + w, 92, ease(cl((t - tc) / .5)) if t > tc else 0)); s.add(C.putc(img, pose_for('look', t, t) if t < tt else pose_for('recoil', t - tt, t), 48, GROUND, R, build=FISICO)[1])
            if tc < t < p_('dólares') - .3: s.add(panel(img, '100 MILHÕES', 86, 204, K['nota2']))
            if t > tt: s.add(panel(img, f'{int(round(14 * q))} T', 128, 204, acc)); s.humor = 'wow'; s.tremer = 2 if .7 < t - tt < .95 else 0
            if p_('dólares') - .3 <= t < tt: s.pun = (150, 266)
            if p_('catorze') <= t < p_('catorze') + .8: s.pun = (150, 254)
        else:
            d = (t - tE) * 16; img = rua(300 + d); n = int(10 * cl((t - tE) / 1.1)); cy = GROUND + 4
            for i in range(n):
                r_, c = divmod(i, 5); x = 54 + c * 38 + (r_ % 2) * 0; y = cy - r_ * 21; col = [K['verm'], K['pic'], K['faixa'], K['nota'], K['aco2']][(i * 2 + r_) % 5]; rect(img, x - 17, y - 11, 34, 10, K['ink']); rect(img, x - 16, y - 10, 32, 8, col); rect(img, x - 10, y - 18, 20, 8, K['ink']); rect(img, x - 9, y - 17, 18, 7, col); rect(img, x - 7, y - 16, 6, 5, K['jan']); rect(img, x + 1, y - 16, 6, 5, K['jan'])
            s.add((36, cy - 42, 226, cy)); s.humor = 'wow'; faiscas(img, 60, cy, t, 8, .5); s.add(panel(img, '10 CARROS', 62, 236, acc)) if t > p_('dez') - .1 else None
            if t > p_('roda') - .3: roda(img, 206, 246, 13, 0); s.add(C.xis(img, 206, 246, 9)); s.add((192, 232, 220, 260))
    elif cena == 'pneu':
        tE = u_('Ele') - .1; tP = u_('Passou') - .1; tC = u_('E', 1) - .1
        if t < tE:
            img = rua(100); tn = u_('nem') - .1; tq = u_('pneu') - .15; rev = t < tn; s.add(carro(img, 128, GROUND + 6, t, 'preto', 0, True, -2 if rev and int(t * 12) % 2 else 0)); s.tremer = 1 if rev else 0
            C.seta(img, 164, 262, 164, 306, acc if t < tq else K['aco2'], 2) if t < tq else C.seta(img, 98, 262, 98, 322, acc, 2); s.add(panel(img, 'MOTOR' if t < tq else 'PNEU', 140 if t < tq else 78, 240, K['white'] if t < tq else acc)); s.add(C.ok(img, 220, 250)) if tn < t < tq else None; s.humor = 'wow' if t > tq else 'ok'
            if tq <= t < tq + .8: s.pun = (98, 292)
        else:
            img = FUNDO.copy(); gy = 318; img[gy:] = K['asf']; rect(img, 0, gy, AW, 4, K['asf2'])
            for x in range(0, AW, 9): rect(img, x + x % 4, gy - 1, 4, 2, K['asf2'])
            if t < tC:
                slip = t > tP; a = (t - tE) * (1.5 if not slip else 30); cx, cy, r = 112, gy - 57, 56; disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['preto_'])
                for k in range(20): q = a + k * .31416; line(img, cx + (r - 6) * math.cos(q), cy + (r - 6) * math.sin(q), cx + r * math.cos(q), cy + r * math.sin(q), K['aco0'], 4)
                disc(img, cx, cy, r * .62, K['ink']); disc(img, cx, cy, r * .58, K['aco2'])
                for k in range(5): q = a + k * 1.2566; line(img, cx, cy, cx + r * .5 * math.cos(q), cy + r * .5 * math.sin(q), K['aco0'], 6)
                disc(img, cx, cy, 9, K['ink']); s.add((55, cy - 58, 170, gy))
                if not slip:
                    if t > u_('agarrar') - .3:
                        for j in range(5): rect(img, 92 + j * 9, gy - 3, 5, 8, acc)
                        (u_('agarrar') - .1 <= t < u_('agarrar') + .8) or s.add(panel(img, 'AGARRA', 164, 270, acc))
                    if u_('agarrar') - .1 <= t < u_('agarrar') + .8: s.pun = (116, 292)
                else: fumaca(img, 74, gy, t, 12, 14); faiscas(img, 90, gy, t, 10); s.add(panel(img, 'PATINA', 164, 270, K['vm2'])); s.tremer = 2; s.humor = 'squint'
            else:
                k = cl((t - tC) / .4); s.add(cofre(img, 80, gy, 88)); b = u_('agarra') - .1; q = ease(cl((t - b) / .4)) if t > b else 0
                for j in range(int(9 * max(.3, q))): rect(img, 42 + j * 9, gy - 2, 5, 9, K['vm2'])
                x = 186; r = 26; a = t * 30; disc(img, x, gy - r, r, K['ink']); disc(img, x, gy - r, r * .6, K['aco2']); [line(img, x, gy - r, x + r * .5 * math.cos(a + i * 1.2566), gy - r + r * .5 * math.sin(a + i * 1.2566), K['aco0'], 4) for i in range(5)]; rect(img, x - 6, gy - 2, 5, 7, acc); rect(img, x + 3, gy - 2, 5, 7, acc); fumaca(img, x - 8, gy, t, 7, 7); cabo(img, 125, gy - 30, x - 20, gy - 30); s.add((x - r, gy - 2 * r, x + r, gy)); 
                if q > 0: s.add(panel(img, 'AGARRA MAIS', 36, 200, K['vm2'])); s.humor = 'wow'
                if q > 0 and t < b + .9: s.pun = (96, 276)
    elif cena == 'conta':
        tA = c_('A') - .1; tP = c_('Pra') - .1; tm = c_('menos') - .15
        if t < tP:
            d = (t - S['conta']) * 9; img = rua(d); s_ = s; comboio(img, s_, t * .25, d, 0, .28); fumaca(img, 124, GROUND + 6, t, 5, 6); v = .75 * ease(cl((t - S['conta'] - .8) / 1.4)) if t < tm else lerp(.75, .05, ease(cl((t - tm) / .5)))
            s.add(velocimetro(img, 72, 190, v, '? KM/H' if t < tm else '3,7 KM/H', acc)); s.humor = 'squint' if t > tm else 'ok'
            if c_('quatro') - .1 <= t < c_('quatro') + .9: s.pun = (72, 206)
            if t > tA: x = lerp(-16, 212, (t - tA) / (tP - tA)); s.add(C.putc(img, pose_for('walk', t * .8, t), x, GROUND + 7, R, build=POL)[1]); s.humor = 'wow'; s.add(panel(img, 'OI!', int(min(196, x + 8)), 238, K['white'])) if t > c_('alcançava') else None
        else:
            img = FUNDO.copy(); img[140:] = K['asf']; n = int(467 * ease(cl((t - c_('igual')) / (c_('carros') - c_('igual'))))); s.add((30, 176, 230, 300))
            for i in range(n):
                r_, c = divmod(i, 26); x = 34 + c * 7.4 + (1 if int(t * 12 + i) % 2 else 0); y = 178 + r_ * 6.6; rect(img, x, y, 6, 4, [K['verm2'], K['aco2'], K['pic2'], K['faixa'], K['nota2']][(i * 7) % 5]); rect(img, x + 2, y + 1, 2, 2, K['ink'])
            s.add(panel(img, f'{n} CARROS', 78, 312, acc)); s.add(cofre(img, 0, 0, 10)) if False else None; s.humor = 'wow'; s.tremer = 1
            if c_('sete') - .1 <= t < c_('sete') + .8: s.pun = (130, 290)
    elif cena == 'truque':
        tE = k_('Em', 0) - .1; tO = k_('Em', 1) - .1; to = k_('oco') - .2
        def camera(x):
            y = 292; line(img, x, y + 6, x - 14, GROUND + 5, K['ink'], 3); line(img, x, y + 6, x + 14, GROUND + 5, K['ink'], 3); line(img, x, y, x, GROUND + 4, K['ink'], 2); rect(img, x - 13, y - 13, 28, 19, K['ink']); rect(img, x - 12, y - 12, 26, 17, K['st1']); rect(img, x - 22, y - 9, 10, 11, K['ink']); disc(img, x - 4, y - 19, 7, K['ink']); disc(img, x + 9, y - 18, 6, K['ink'])
            if int(t * 2) % 2: rect(img, x + 9, y - 10, 3, 3, K['vm2'])
            s.add((x - 23, y - 26, x + 16, GROUND + 5))
        if t < tE: img = rua(80); s.add(carro(img, 96, GROUND + 6, 0, 'preto', 0)); camera(196); s.add(C.putc(img, C.waving(t), 226 if False else 158, GROUND + 5, R)[1]); s.humor = 'ok'; s.add(panel(img, 'GRAVANDO', 60, 176, K['vm2']))
        elif t < tO:
            d = (t - tE) * 170; img = rua(80 + d); cy = GROUND + 4; j = int(t * 12) % 2; s.add(cofre(img, 60, cy - j, 54, t=d * .02)); cabo(img, 88, cy - 16, 110, cy - 14); s.add(carro(img, 160, cy + 2, t, 'preto')); faiscas(img, 46, cy, t); s.add(panel(img, 'DE VERDADE!', 40, 164, acc)); s.add(panel(img, '4 T', 44, 252, K['white'])) if t > k_('quatro') - .1 else None; s.tremer = 1; s.humor = 'wow'
            if k_('verdade') - .1 <= t < k_('verdade') + .7: s.pun = (90, 304)
        else:
            d = (t - tE) * 90; img = rua(80 + d); cy = GROUND + 4; j = int(t * 12) % 2; k = ease(cl((t - to) / .5)); x, q = 100, 96; s.add(cofre(img, x, cy - j, q, t=d * .02))
            if k > 0:
                w = int(88 * k); rect(img, x - w // 2 - 1, cy - 89 - j, w + 2, 84, K['ink']); rect(img, x - w // 2, cy - 88 - j, w, 82, K['noite'])
                if k >= 1: s.add(picape(img, x + 2, cy - 8 - j, t)); rect(img, x - 4, cy - 82 - j, 8, 3, K['faisca'])
            faiscas(img, 62, cy, t, 8); s.humor = 'wow' if k > 0 else 'ok'
            if t > k_('picape') + 1.: s.add(panel(img, 'PICAPE!', 166, 262, acc))
            if k_('picape') - .1 <= t < k_('picape') + 1.: s.pun = (118, 300)
            s.add(panel(img, 'OCO', 82, 226, K['white'])) if to < t < k_('picape') - .1 else None
    elif cena == 'placar':
        img = rua(80); tP = n_('parte'); hot = t < tP + .75; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - n_('foge'), t) if t > n_('foge') else pose_for('recoil', t - tP, t), 46, GROUND, R)[1])
        if t >= tP:
            s.add(C.carimbo(img, 'EM PARTE', 150 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2 if hot else 3)); s.humor = 'wow'
            if hot: s.pun = (150, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('até') - .1: s.add(panel(img, 'ARRASTAR', 84, 214, K['vd'])); s.add(C.ok(img, 198, 224))
        if t > n_('fugir') - .1: s.add(panel(img, 'FUGIR', 84, 256, K['vm2'])); s.add(C.xis(img, 168, 266)); s.humor = 'squint'
    elif t >= D - LOOPEND: img = rua(ta * 230); inicio(img, ta)
    else:
        tf = l_('fundo') - .1; ts = l_('só') - .1; tE = l_('E', 1) - .1; img = rua(80); cy = GROUND + 4
        if t < tE:
            s.add(cofre(img, 60, cy, 70))
            if t < ts: rev = t > l_('pisou') - .1; s.add(carro(img, 170 + (int(t * 12) % 2 if rev else 0), cy + 2, t, 'preto', 1.6 if rev else 0, True, -3 if t > tf else 0)); cabo(img, 96, cy - 16, 119, cy - 13); fumaca(img, 138, cy + 2, t, 9, 9) if rev else None; s.tremer = 1 if rev else 0; s.humor = 'wow' if rev else 'ok'
            else:
                u = t - ts; x = 170 + 260 * u * u * 1.5
                if x < 330: s.add(carro(img, x, cy + 2, t, 'preto', 2, True, -3)) if x < 215 else carro(img, x, cy + 2, t, 'preto', 2, True, -3)
                q = cl(u / .7); bx = 132; by = cy - 14 - 60 * math.sin(math.pi * q) + 12 * q; an = q * 9; c, z = math.cos(an), math.sin(an); C.poli(img, [(bx - 9 * z - 3 * c, by - 18 * c), (bx + 3 * c - 9 * z, by - 18 * c + 3), (bx + 9 * z + 3 * c, by + 4 * c + 4), (bx + 9 * z - 3 * c, by + 4 * c + 2)], K['aco2'], K['ink']) if q < 1 else (rect(img, bx - 19, cy - 6, 38, 8, K['ink']), rect(img, bx - 18, cy - 5, 36, 6, K['aco2']), rect(img, bx - 6, cy - 4, 12, 4, K['white']))
                cabo(img, 96, cy - 16, bx - 4, by if q < 1 else cy - 3); fumaca(img, 170, cy + 2, t, 9, 9) if u < 1 else None; s.humor = 'wow' if u < 1 else 'squint'; s.tremer = 3 if u < .25 else 0
                if .45 < u < 1.4: s.pun = (112, 300)
        else:
            c = l_('Comenta'); a = l_('puxando') - .1; b = l_('largava') - .1; s.add(cofre(img, 62, GROUND, 66)); cor = b < t < c; s.add(C.putc(img, pose_for('walk', t * 1.8, t) if cor else breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 150 + (30 * (t - b) / (c - b) if cor else 30 if t >= c else 0), GROUND, R, yaw=0. if t >= c else None)[1])
            if t > a: s.add(panel(img, 'COFRE?', 34, 244, acc))
            if t > b: s.add(panel(img, 'CORRER?', 138, 232, K['vd']))
            s.humor = 'wow'
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
