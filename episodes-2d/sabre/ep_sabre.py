"""Star Wars: por que ninguém fez um sabre de luz? Obra citada no nome; sabre, roupa e cenários de desenho nosso."""
from objetos import *
C.cores({**OBJ, **dict(hg='#3c4460', hg2='#505a7c', hg0='#282e46', hgl='#a8c8e8', lam='#ff9a30', lam2='#ffe0a0', azu='#4da3ff', azu2='#d0e8ff', ver='#4cdc7c', ver2='#d4ffe0', rox='#b070ff', rox2='#ecd8ff', cob='#b87444', cob2='#e0a070', cob0='#784428', cou='#3c7050', aco='#7c8698', aco2='#b0bccc', aco3='#dce4ec', aco0='#4c5464', las='#ff3c5c', las2='#ffb0bc', pla='#6ce0ff', pla2='#e8fcff', tij='#a8543c', tij2='#cc7858', tij0='#74382c', ofi='#c8b8a4', ofi2='#b0a08c', bob='#8c68e0', bob2='#c4a8ff', gelo='#a8dcf0', gelo2='#e4f6fc', gelo0='#5ca0c4', far='#fcf8ec', noi='#3c4474', noi2='#4c5890', lan='#ffe890', carro_='#e05c4c')})
C.material('tun', ['#786850', '#b0a080', '#dcccac', '#f8f0d8']); C.material('cin', ['#586478', '#8898ac', '#b8c4d4', '#e8f0f8']); JED = C.variante('tunica', {'preto2': 'tun', 'preto': 'cin'}); C.material('esc', ['#4c2838', '#84405c', '#b86884', '#e8a8bc']); RIV = C.variante('rival', {'preto2': 'esc', 'preto': 'cin', 'cabelo': 'cin', 'barba': 'cin'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, p_, h_, d_, n_, l_ = [_w(k) for k in ('gancho', 'laser', 'plasma', 'segurar', 'duelo', 'placar', 'loop')]
ACCS = dict(hook='#ffa84a', ch1='#ff7a8c', ch2='#6ce0ff', ch3='#c4a8ff', ch4='#a8e8d8', score='#ffd34d', joke='#ffa84a')
CH = dict(gancho='hook', laser='ch1', plasma='ch2', segurar='ch3', duelo='ch4', placar='score', loop='joke')
SEALS = {S['laser']: '1 O LASER', S['plasma']: '2 O PLASMA', S['segurar']: '3 A LÂMINA', S['duelo']: '4 O DUELO'}; SD = N.SEAL_DUR; T1, T2 = 'STAR WARS', 'SABRE DE LUZ REAL?'
LAB = [(0, g('Uma') - .1, T1, 'SABRE DE LUZ?', 'white'), (g('Uma') - .1, g('Remo') - .2, 'JÁ CORTA AÇO!', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['laser'], 'MEDIDOR: WATT', None, 'acc'),
       (S['laser'] + SD, a_('ar') - .3, 'A LUZ NÃO PARA', None, 'white'), (a_('ar') - .3, a_('Ou') - .1, 'CADÊ O FEIXE?', None, 'acc'), (a_('Ou') - .1, S['plasma'], 'SEM PONTA', None, 'white'),
       (S['plasma'] + SD, p_('corta') - .2, 'MAIS QUE O SOL', None, 'acc'), (p_('corta') - .2, S['segurar'], 'CORTA MESMO!', None, 'white'),
       (S['segurar'] + SD, h_('prender') - .3, 'CADÊ A LÂMINA?', None, 'white'), (h_('prender') - .3, h_('gasto') - .4, 'SÓ COM ÍMÃ', None, 'acc'), (h_('gasto') - .4, S['duelo'], 'E A CONTA DE LUZ?', None, 'white'),
       (S['duelo'] + SD, d_('Cientistas') - .1, 'SEM CHOQUE', None, 'acc'), (d_('Cientistas') - .1, S['placar'], 'LUZ QUE GRUDA', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('Jogou') - .1, 'TESTE REAL', None, 'white'), (l_('Jogou') - .1, l_('você') - .2, 'TRUQUE!', None, 'acc'), (l_('você') - .2, D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, 'SABRE DE LUZ?', 'white')]
needle = N.needle_from([(0, .7), (g('ninguém'), .3), (g('verdade'), .7), (a_('invisível'), .2), (p_('corta'), .75), (h_('some'), .2), (h_('oitocentos'), .08), (d_('direto'), .1), (n_('impossível'), .03)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('corta'), g('corta', 1), g('Uót'), a_('fura'), p_('vinte'), p_('corta'), h_('some'), h_('oitocentos'), d_('direto'), n_('impossível'), l_('lanterna'), l_('Comenta')]

def hangar():
    im = C.novo_fundo('#1c2438'); im[140:] = K['hg']; [rect(im, x, 140, 3, 200, K['hg0']) for x in range(26, AW, 52)]; [rect(im, x, 158, 30, 5, K['hgl']) for x in range(38, AW, 52)]; rect(im, 0, 250, AW, 4, K['hg0']); im[254:GROUND] = K['hg2']; [rect(im, x, 254, 2, 86, K['hg0']) for x in range(0, AW, 26)]; im[GROUND:] = K['aco0']; im[GROUND:GROUND + 3] = K['aco2']; return im
def parede(img, x, w=60):
    x1 = min(AW, x + w); m = (xx >= x) & (xx < x1) & (yy >= 150) & (yy < GROUND); img[m] = K['tij']; f = (yy % 12 == 0) | ((xx + (yy // 12 % 2) * 10) % 20 == 0); img[m & f] = K['tij2']; rect(img, x - 1, 150, 2, 190, K['ink']); rect(img, x, 149, x1 - x, 2, K['ink'])
def oficina():
    im = C.novo_fundo('#3c3028'); im[140:] = K['ofi']; im[270:GROUND] = K['ofi2']; rect(im, 14, 160, 76, 50, K['aco0']); [line(im, 24 + j * 14, 168, 24 + j * 14, 196, K['aco2'], 4) for j in range(5)]; im[GROUND:] = K['aco0']; im[GROUND:GROUND + 3] = K['aco']; return im
def quarto():
    im = C.novo_fundo('#1c1c38'); im[140:] = K['noi']; im[(yy > 140) & (yy < GROUND) & (xx % 24 < 2)] = K['noi2']; rect(im, 26, 164, 54, 50, K['ink']); rect(im, 28, 166, 50, 46, K['esp0']); disc(im, 60, 182, 8, K['lan']); im[GROUND:] = K['tij0']; im[GROUND:GROUND + 3] = K['tij']; parede(im, 214, 60); return im
BG = dict(hg=hangar(), lab=lab(), ofi=oficina(), qua=quarto(), esp=espaco())
CORL = dict(lam=('lam', 'lam2'), azu=('azu', 'azu2'), ver=('ver', 'ver2'), rox=('rox', 'rox2'), las=('las', 'las2'), pla=('pla', 'pla2'))
def cabo(img, x, y, a, s=1.): dx, dy = math.cos(a), math.sin(a); P0, P1 = (x - 9 * s * dx, y - 9 * s * dy), (x + 9 * s * dx, y + 9 * s * dy); line(img, *P0, *P1, K['ink'], int(8 * s)); line(img, *P0, *P1, K['cob'], int(5 * s)); line(img, x - 4 * s * dx, y - 4 * s * dy, x + 3 * s * dx, y + 3 * s * dy, K['cou'], int(5 * s)); disc(img, x + 5 * s * dx, y + 5 * s * dy - s, 1.4 * s, K['am2']); return P1
def lamina(img, P1, a, L, t, cor='lam', w=1.):
    """lâmina com brilho em volta, miolo claro e ponta redonda"""
    if L < 2: return
    c1, c2 = CORL[cor]; u = np.clip(((xx - P1[0]) * math.cos(a) + (yy - P1[1]) * math.sin(a)), 0, L); d = np.hypot(xx - P1[0] - u * math.cos(a), yy - P1[1] - u * math.sin(a)); v = yy >= 140; f = .5 if int(t * 24) % 2 else 0
    C.mistura(img, (d < (9 + f * 2) * w) & v, K[c1], .28); img[(d < (4.6 + f) * w) & v] = K[c1]; img[(d < 2.5 * w) & v] = K[c2]
def sabre(img, x, y, a, L, t, cor='lam', s=1.): P1 = cabo(img, x, y, a, s); lamina(img, P1, a, L, t, cor, s); q = (P1[0] + L * math.cos(a), P1[1] + L * math.sin(a)); return (min(x, q[0]) - 8, max(140, min(y, q[1]) - 8), max(x, q[0]) + 8, max(y, q[1]) + 8), q
def faisca(img, x, y, t, n=12, r=26, cor='fogo2'):
    for j in range(n): q = (t * 3 + j * .618) % 1; a = -2.9 + j * 2.6 / n; X, Y = x + r * q * math.cos(a), y + r * q * math.sin(a) + 22 * q * q; Y > 141 and rect(img, X, Y, 3 - 2 * q, 2, K[cor] if j % 3 else K['fogo'])
def termo(img, x, k, col, base=318, H=118): rect(img, x - 8, base - H - 6, 16, H + 6, K['ink']); disc(img, x, base, 14, K['ink']); rect(img, x - 5, base - H - 3, 10, H, K['white']); disc(img, x, base, 11, col); h = H * k; rect(img, x - 5, base - 6 - h, 10, h + 4, col); return (x - 14, base - H - 6, x + 14, base + 14)
def tocha(img, x, y, t, L=26, on=True):
    """tocha de plasma apontada para baixo; (x, y) = bico"""
    line(img, x + 26, y - 34, x + 3, y - 14, K['ink'], 11); line(img, x + 26, y - 34, x + 3, y - 14, K['cob'], 7); rect(img, x - 6, y - 16, 12, 16, K['ink']); rect(img, x - 5, y - 15, 10, 14, K['aco2']); C.poli(img, [(x - 5, y - 2), (x + 5, y - 2), (x + 2, y + 4), (x - 2, y + 4)], K['cob2'], K['ink'])
    if on: lamina(img, (x, y + 5), 1.5708, L, t, 'pla', .8)
def carrinho(img, x, y, c='carro_'): rect(img, x - 6, y - 4, 12, 4, K['ink']); rect(img, x - 5, y - 4, 10, 3, K[c]); rect(img, x - 3, y - 7, 6, 3, K[c]); rect(img, x - 4, y - 1, 2, 2, K['ink']); rect(img, x + 3, y - 1, 2, 2, K['ink'])
def bolaluz(img, x, y, r, t, c='gelo2'): [line(img, x + r * math.cos(a) * 1.3, y + r * math.sin(a) * 1.3, x + r * math.cos(a) * 1.8, y + r * math.sin(a) * 1.8, K['lan'], 2) for a in [t * 2 + j * .785 for j in range(8)]]; disc(img, x, y, r, K['fogo2'], K['ink']); disc(img, x, y, r * .62, K['white'])
GUARDA = P(armL=(1.45, .1, .5), armR=(1.25, -.15, .8), legL=(.35, .15, .3), legR=(-.3, .15, .2), chest=(.08, 0, 0)); ALTO = P(armL=(2.7, .1, .7), armR=(2.5, -.1, .9), legL=(.3, .15, .3), legR=(-.25, .15, .2)); BAIXO = P(armL=(1.0, .1, .2), armR=(.8, -.1, .4), legL=(.55, .15, .6), legR=(-.4, .15, .3), chest=(.3, 0, 0))

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bg = lambda k: BG[k].copy()
    def remo(img, p, x, b=JED, yaw=None): r = C.putc(img, p, x, GROUND, R, yaw=yaw, build=b); s.add(r[1]); return r[0]
    def armado(img, p, x, a, L, tt, cor='lam', b=JED): J = remo(img, p, x, b); return s.add(sabre(img, J['wrL'][0] + 2, J['wrL'][1], a, L, tt, cor)[0])
    def viga(img, u):
        """viga de aço cortada: u = tempo desde o corte"""
        for sg, x in ((-1, 176), (1, 214)):
            dy = 0 if sg < 0 or u < 0 else min(46, 90 * u * u); rot_ = 0 if sg < 0 or u < 0 else min(16, 30 * u); C.poli(img, [(x - 19, 250 + dy), (x + 19, 250 + dy + rot_), (x + 19, 270 + dy + rot_), (x - 19, 270 + dy)], K['aco2'], K['ink']); line(img, x - 18, 253 + dy, x + 18, 253 + dy + rot_, K['aco3'], 2)
        rect(img, 160, 271, 12, 69, K['ink']); rect(img, 161, 271, 10, 69, K['aco0'])
        if 0 < u < 1.4: rect(img, 193, 250, 3, 20, K['fogo2']); faisca(img, 195, 262, t)
        s.add((157, 250, 195, 340))
    def inicio(img, tt): viga(img, -1); armado(img, breathe(ALTO, tt), 98, -1.15 + .04 * math.sin(tt * 5), 72, tt)
    if cena == 'gancho':
        tc = g('corta') - .15; tP = g('Por') - .1; tU = g('Uma') - .1; tR = g('Remo') - .15; u = g('Uót') - .2; s.humor = 'wow'
        if t < tP:
            img = bg('hg')
            if t < tc: inicio(img, t)
            else: v = t - tc; q = ease(cl(v / .22)); viga(img, v - .15); armado(img, keyp([(0, ALTO), (.22, BAIXO), (9, BAIXO)], v), 98 + 22 * q, lerp(-1.15, .1, q), 72, t); s.tremer = 3 if .1 < v < .4 else 0
        elif t < tU: img = bg('hg'); a = -.9 + .1 * math.sin(t * 2); s.add(sabre(img, 88, 292, a, 84 * (.5 + .5 * math.sin(t * 6) > .25), t, 'lam', 2.)[0]); s.add(panel(img, '???', 172, 270, K['white'])); s.humor = 'squint'
        elif t < tR: img = bg('ofi'); x = lerp(84, 170, cl((t - tU) / (tR - tU))); rect(img, 40, 286, 180, 22, K['ink']); rect(img, 41, 287, 178, 20, K['aco2']); rect(img, 41, 287, 178, 4, K['aco3']); rect(img, 74, 286, x - 74, 22, K['ofi2']); tocha(img, x, 262, t, 40); faisca(img, x, 300, t, 16, 34); s.add((40, 226, 220, 330))
        else: img = bg('hg'); armado(img, C.apontar(t, u) if t > u else breathe(GUARDA, t), 100, -1.1 if t < u else -.5, 60, t); s.humor = 'ok' if t < u else 'wow'
    elif cena == 'laser':
        tS = a_('Só') - .1; tE = a_('ar') - .3; tO = a_('Ou') - .1; tf = a_('fura') - .1
        if t < tO:
            img = bg('lab'); parede(img, 214, 60); J = remo(img, C.apontar(t, S['laser']), 58, C.remo); x, y = J['wrL'][0] + 8, J['wrL'][1]; rect(img, x - 7, y - 3, 16, 6, K['ink']); rect(img, x - 6, y - 2, 13, 4, K['aco2']); s.add((200, 236, 228, 300))
            if t < tE: L = (213 - x - 9) * (cl((t - tS) / .12) if t > tS else .25); lamina(img, (x + 9, y), 0, L, t, 'las', .6); t > a_('bater') - .1 and (disc(img, 214, y, 5, K['las2']), faisca(img, 212, y, t, 8, 14)); t > tS and s.add(panel(img, 'NÃO PARA!', 96, y - 40, acc)); s.humor = 'wow' if t > tS else 'ok'
            else:
                [rect(img, x + 9 + j * 12, y, 5, 1, K['las2']) for j in range(int((205 - x) / 12))]; disc(img, 214, y, 5, K['las2']); s.humor = 'squint'; t > a_('invisível') - .3 and s.add(panel(img, 'INVISÍVEL', 98, y - 40, acc))
        elif t < tf: img = bg('hg'); J = remo(img, breathe(GUARDA, t), 104); cabo(img, J['wrL'][0] + 2, J['wrL'][1], -1.0); X, Y = J['wrL'][0] + 8, J['wrL'][1] - 10; [rect(img, X + j * 6, Y - j * 9, 2, 4, K['las2']) for j in range(0, 9, 2)]; s.add(panel(img, 'NÃO BRILHA', 128, 190, acc)); s.humor = 'squint'
        else:
            img = bg('lab'); parede(img, 164, 110); u = t - tf; s.humor = 'wow'; r = 13 * eout(cl(u / .5)); disc(img, 196, 262, r + 3, K['tij0']); disc(img, 196, 262, r, K['ink']); [disc(img, 194 + 6 * math.sin(j + t * 3), 250 - ((t * 26 + j * 13) % 60), 5 - j * .6, K['cz2']) for j in range(5)]; J = remo(img, C.apontar(t, tf - 1), 58); cabo(img, J['wrL'][0] + 4, J['wrL'][1], 0); [rect(img, J['wrL'][0] + 16 + j * 12, J['wrL'][1], 5, 1, K['las']) for j in range(6)]; s.add((160, 190, 230, 280)); s.tremer = 2 if u < .3 else 0
    elif cena == 'plasma':
        tt = p_('tocha') - .2; tv = p_('vinte') - .3; tc = p_('corta') - .2
        if t < tt:
            img = bg('lab'); disc(img, 172, 250, 47, K['ink']); disc(img, 172, 250, 45, K['hg0']); [line(img, 172, 250, 172 + 42 * math.cos(a), 250 + 42 * math.sin(a), K['bob2'] if k % 2 else K['pla'], 2) for k, a in enumerate([t * (1 + .3 * j) * (-1) ** j + j * 1.05 for j in range(6)])]; disc(img, 172, 250, 11, K['pla']); disc(img, 172, 250, 6, K['pla2']); rect(img, 152, 294, 40, 46, K['ink']); rect(img, 154, 296, 36, 44, K['cob']); s.add((125, 203, 219, 340)); remo(img, C.apontar(t, S['plasma']), 66, C.remo); s.humor = 'wow'
        elif t < tv: img = bg('ofi'); s.add((90, 180, 180, 330)); tocha(img, 128, 236, t, 74); faisca(img, 128, 314, t, 14, 30, 'pla'); s.humor = 'wow'
        elif t < tc:
            img = bg('ofi'); q = eout(cl((t - tv) / .7)); s.add(termo(img, 78, .96 * q, K['pla'])); tocha(img, 28, 214, t, 22) if False else None; s.add(panel(img, 'TOCHA', 48, 166, K['white'])); s.add(panel(img, '20.000', 98, 206, acc)); s.humor = 'wow'
            if t > p_('três') - .3: q = eout(cl((t - p_('três') + .3) / .5)); s.add(termo(img, 190, .27 * q, K['fogo'])); sol(img, 226 - 6, 262, 11, t) if False else None; s.add(panel(img, 'SOL', 172, 176, K['fogo2'])); s.add(panel(img, '5.500', 112, 270, K['fogo2']))
        else:
            img = bg('ofi'); u = t - tc; k = cl(u / 1.4); s.humor = 'wow'; x0 = 128; h = 74; d = 12 * eout(cl((u - 1.4) / .4)); [(rect(img, X, 236, 74, h, K['ink']), rect(img, X + 1, 237, 72, h - 2, K['aco2']), rect(img, X + 1, 237, 72, 5, K['aco3'])) for X in (x0 - 75 - d, x0 + 1 + d)]; s.add((40, 236, 216, 310))
            if d < 1: rect(img, x0 - 2, 237, 5, h * k, K['fogo2']); tocha(img, x0, 214, t, 20 + h * k); faisca(img, x0, 240 + h * k, t, 16, 30)
            if t > p_('cinco') - .2: line(img, 226, 238, 226, 308, acc, 2); [rect(img, 222, y, 9, 2, acc) for y in (237, 308)]; s.add(panel(img, '5 CM', 176, 262, acc))
    elif cena == 'segurar':
        tN = h_('No') - .1; tP = h_('prender') - .3; tc = h_('câmara') - .3; tG = h_('gasto') - .4; to = h_('oitocentos') - .2; tm = h_('num') - .1
        if t < tP:
            img = bg('hg'); J = remo(img, breathe(GUARDA, t), 100); a = -1.05; x, y = J['wrL'][0] + 2, J['wrL'][1]; q = cl((t - tN) / (h_('some') - tN + .2)) if t > tN else 0; P1 = cabo(img, x, y, a); L = 66
            if q < .35: lamina(img, P1, a, L * (1 - q), t, 'pla', 1 + q)
            if 0 < q: [disc(img, P1[0] + (j * 7 % 60) * math.cos(a) + 22 * q * math.sin(j * 2.1 + t * 2), max(146, P1[1] + (j * 7 % 60) * math.sin(a) - 24 * q), (7 - j % 3) * (1 - q), K['pla'] if j % 2 else K['pla2']) for j in range(16)] if q < 1 else None
            s.add((P1[0], 168, P1[0] + 44, P1[1])); s.humor = 'wow' if q else 'ok'; q >= 1 and s.add(panel(img, 'SUMIU!', 146, 200, acc))
        elif t < tc:
            img = bg('lab'); cx = 128; lamina(img, (cx, 324), -1.5708, 128, t, 'pla', 2.2); s.humor = 'wow'
            for j in range(5): y = 208 + j * 26; e = ((xx - cx) / 40.) ** 2 + ((yy - y) / 9.) ** 2; m = (e < 1.12) & (e > .62); fr = m & ((yy > y) | (np.abs(xx - cx) > 12)); img[fr] = K['bob'] if (int(t * 6) + j) % 5 else K['bob2']; img[(np.abs(e - 1.15) < .07) & ((yy > y) | (np.abs(xx - cx) > 12))] = K['ink']
            s.add((86, 186, 170, 336)); s.add(panel(img, 'ÍMÃ', 186, 250, acc))
        elif t < tG:
            img = bg('hg'); cx, cy, r = 142, 250, 86; d = np.hypot(xx - cx, yy - cy); v = yy > 142; img[(d < r + 2) & v] = K['ink']; img[(d < r) & v] = K['aco']; img[(d < r - 10) & v] = K['ink']; img[(d < r - 12) & v] = K['hg0']; [disc(img, cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a), 3, K['aco3']) for a in [j * .5236 for j in range(12)] if cy + (r - 5) * math.sin(a) > 146]
            e = np.abs(np.hypot((xx - cx) / 1., (yy - cy) / 1.) - 44 - 3 * np.sin(np.arctan2(yy - cy, xx - cx) * 5 + t * 6)); C.mistura(img, e < 14, K['pla'], .3); img[e < 6] = K['pla']; img[e < 2.6] = K['pla2']; s.add((56, 164, 228, 338)); s.add(C.putc(img, C.apontar(t, tc), 26, GROUND, .42, build=JED)[1]); s.humor = 'wow'
        elif t < to: img = bg('lab'); q = eout(cl((t - h_('sessenta') + .2) / .6)) if t > h_('sessenta') - .2 else 0; tx = str(int(63 * q)) if q else '?'; w = tw(tx, 8); rect(img, 58, 186, 140, 104, K['ink']); rect(img, 61, 189, 134, 98, K['hg0']); draw_text(img, tx, 128 - w // 2, 198, acc, 8); draw_text(img, 'MEGAWATTS', 128 - tw('MEGAWATTS', 2) // 2, 266, K['white'], 2); s.add((58, 186, 198, 290)); s.humor = 'wow'; s.tremer = 2 if 0 < q < .95 else 0
        else:
            img = bg('lab'); s.humor = 'wow'; q = cl((t - to) / .9); f = ease(cl((t - tm) / .8)) if t > tm else 0; cx, cy = 128, 290
            for k in range(int(800 * q)):
                x, y = 18 + (k % 40) * 5, 174 + (k // 40) * 6; x, y = lerp(x, cx, f), lerp(y, cy, f)
                if f < 1: rect(img, x, y, 4, 2, K[('carro_', 'azu', 'ver', 'am2')[(k * 7 + k // 40) % 4]]); rect(img, x + 1, y - 1, 2, 1, K['aco0']); rect(img, x, y + 2, 1, 1, K['ink']); rect(img, x + 3, y + 2, 1, 1, K['ink'])
            if f > 0: s.add(sabre(img, cx, cy, -1.5708, 70 * f, t, 'lam', 2.)[0])
            else: s.add((18, 173, 218, 292)); s.add(panel(img, '800 CARROS', 72, 306, acc))
            s.tremer = 2 if 0 < q < 1 or .6 < f < 1 else 0
    elif cena == 'duelo':
        tC = d_('Cientistas') - .1; tM = d_('nuvem') - .4; tp = d_('passam') - .2
        if t < tC:
            img = bg('hg'); per = 1.5; u = t - S['duelo'] - .9; q = 0 if u < 0 else .5 - .5 * math.cos(u * 6.283 / per); a = lerp(-1.25, -.3, q); p = keyp([(0, ALTO), (1, BAIXO)], q); f = a
            def riv(b): J = C.putc(b, p, AW - 1 - 200, GROUND, R, build=RIV)[0]; sabre(b, J['wrL'][0] + 2, J['wrL'][1], a, 60, t, 'azu')
            c = np.zeros_like(img); riv(c); c = c[:, ::-1]; J = remo(img, p, 56); m = c.any(-1); img[m] = c[m]; s.add((180, 250, 226, 340)); s.add(sabre(img, J['wrL'][0] + 2, J['wrL'][1], a, 60, t, 'lam')[0]); s.humor = 'wow' if t > tp else 'ok'
            if t > d_('direto') - .1: s.add(panel(img, 'PASSOU DIRETO', 50, 160, acc))
        elif t < tM:
            img = bg('esp'); u = t - (d_('grudar') - .1); q = ease(cl((u + 1.) / 1.)); dd = lerp(70, 15, q); a = 0 if u < 0 else u * 4; cx, cy = 128, 242; [bolaluz(img, cx + sg * dd * math.cos(a), cy + sg * dd * math.sin(a), 13, t) for sg in (-1, 1)]; s.add((cx - dd - 20, cy - 34, cx + dd + 20, cy + 34)); s.humor = 'wow'; u > 0 and s.add(panel(img, 'GRUDOU!', 92, 298, acc)); s.tremer = 2 if 0 < u < .2 else 0
        else:
            img = bg('lab'); C.mistura(img, (yy >= 140) & (yy < GROUND), K['gelo'], .5); r = np.random.default_rng(4); [disc(img, 104 + r.normal(0, 26) + 2 * math.sin(t * 2 + j), 246 + r.normal(0, 18), 3, K['gelo0'] if j % 3 else K['gelo2']) for j in range(90)]; [bolaluz(img, 104 + sg * 11 * math.cos(t * 3), 246 + sg * 11 * math.sin(t * 3), 9, t) for sg in (-1, 1)]; s.add((40, 196, 168, 296)); s.add(termo(img, 206, lerp(.6, .03, cl((t - tM) / 1.)), K['azu'])); s.humor = 'wow'; t > d_('zero absoluto') - .2 and s.add(panel(img, 'QUASE ZERO', 44, 306, K['azu2'])); [C.poli(img, [(x, 140), (x + 5, 140 + h), (x + 10, 140)], K['gelo2'], K['gelo0']) for x, h in ((8, 22), (22, 34), (38, 18), (54, 28), (150, 24), (166, 36), (182, 18))]
    elif cena == 'placar':
        img = bg('hg'); tP = n_('impossível'); hot = t < tP + .75; tb = n_('Cortar') - .1; tt = n_('Parar') - .1; J = remo(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - tt, t) if t > tt else C.waving(t) if t > tb else pose_for('recoil', t - tP, t), 40)
        if t >= tP: s.add(C.carimbo(img, 'IMPOSSÍVEL', 134 if hot else 126, 236 if hot else lerp(236, 170, ease(cl((t - tP - .75) / .3))), 2)); s.humor = 'wow'
        if tP <= t and hot: s.pun = (134, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tb: s.add(panel(img, 'CORTAR AÇO', 74, 226, K['vd'])); s.add(C.ok(img, 214, 235))
        if t > tt: s.add(panel(img, 'PARAR NO AR', 74, 276, K['vm2'])); s.add(C.xis(img, 218, 285, 8))
    elif t >= D - LOOPEND: img = bg('hg'); inicio(img, ta)
    else:
        tL = l_('Ligou') - .1; tl = l_('lanterna') - .4; tJ = l_('Jogou') - .1; tE = l_('você') - .2; c = l_('Comenta')
        if t < tE:
            img = bg('qua'); on = t > tL + .2; J = remo(img, C.waving(t) if t < tL else breathe(P(armL=(1.55, .1, .1), armR=(.3, .3, .4)) if t < tJ else P(armL=(1.55, .1, .1), armR=(1.9 + .3 * math.sin(t * 12) * (t < tJ + .6), -.3, .3)), t), 66); x, y = J['wrL'][0] + 4, J['wrL'][1]
            if t > tL:
                P1 = cabo(img, x, y, 0); po = cl((t - tJ - .3) / .7) if t > tJ else 0
                if on:
                    m = (xx > P1[0]) & (xx < 214) & (np.abs(yy - y) < 3 + (xx - P1[0]) * .11); C.mistura(img, m, K['lan'], .22 + .5 * po); e = ((xx - 216) / 6.) ** 2 + ((yy - y) / 19.) ** 2 < 1; C.mistura(img, e, K['lan'], .8); s.humor = 'squint' if t > tl else 'wow'
                    if po: r = np.random.default_rng(2); [rect(img, P1[0] + r.uniform(4, 130), y + r.normal(0, 9) + 10 * ((t - tJ) % 1.) * r.uniform(.2, 1), 2, 2, K['far']) for _ in range(int(90 * po))]; lamina(img, P1, 0, (213 - P1[0]) * po, t, 'lam', .9); s.humor = 'wow'
                    s.add((P1[0], y - 14, 222, y + 14)); (t > tl and t < tJ and s.add(panel(img, 'É LANTERNA', 110, y - 52, acc))); po >= 1 and s.add(panel(img, 'FARINHA!', 118, y - 52, acc))
        else:
            img = bg('hg'); s.humor = 'wow'; u = t - tE; remo(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 128, JED, 0. if t >= c else None)
            for j, (k, x) in enumerate((('lam', 30), ('azu', 72), ('ver', 184), ('rox', 224))):
                if u > .3 + j * .3: s.add(sabre(img, x, 316 + 2 * math.sin(t * 2 + j), -1.5708, 92 * eout(cl((u - .3 - j * .3) / .3)) * (1 if x < 200 else .9), t, k, 1.2)[0])
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
