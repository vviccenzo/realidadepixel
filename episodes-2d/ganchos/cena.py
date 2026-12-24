"""Attack on Titan: voar com ganchos e gás. Pêndulo (3x o peso), chegada na parede (60 km/h = 5 andares), cilindro (menos de 2 s)."""
from roda import *
cores(cpa='#4c7c50', gasc='#e4ecf2', telh='#b8583c', telh2='#d88458', pedra='#aca294', pedra2='#ccc4b0', cour='#8c5430', tijolo='#a85c48')
from equip import *
C.material('capav', ['#1c3c30', '#2e6448', '#48905c', '#8cc880']); C.material('jaq', ['#54301c', '#8c5830', '#c08848', '#ecc080']); C.material('calca', ['#7c7488', '#b8b0b8', '#ece4d8', '#fffcf0'])
PEC = (cinto('couro_', 'ferro_', 1), correias('couro_', 'ouro_m', True, True), mochila_gas('ferro_', 'couro_'), botas('couro_', 'jaq', .7), bolso('jaq'), gola('calca'), luvas('couro_', None, .1))
SOL = traje('soldado', {'preto2': 'jaq', 'preto': 'calca'}, *PEC, capa('capav', .52, .92)); SEM = traje('soldado_s', {'preto2': 'jaq', 'preto': 'calca'}, *PEC)
def vila(perto=True):
    im = C.novo_fundo('#4c2c3c'); R_.ceu(im, 140, 320, k_('tarde'), k_('tarde2'), 10); halo(im, 128, 214, 60, (255, 240, 180), .4); esfera(im, 128, 214, 15, 15, (255, 240, 184)); nuvens(im, [(60, 172, 8), (188, 196, 9), (108, 190, 5)], 'tarde2')
    muralha_(im, -4, 262, (196, 148, 132), 3, True, False, 280); im[262:340] = (im[262:340] * .6 + np.array((250, 190, 140)) * .4).astype(np.uint8); [rect(im, x, 256, 9, 7, (196, 144, 126)) for x in range(-2, 270, 16)]
    [enxaimel(im, x, GROUND, w, h, 'telh', p, seed=i) for i, (x, w, h, p) in enumerate(((66, 40, 50, (224, 196, 164)), (146, 44, 44, (232, 206, 170)), (106, 42, 66, (216, 190, 168))))] ; [enxaimel(im, x, GROUND, w, h, 'telh', p, seed=i + 4) for i, (x, w, h, p) in enumerate(((-20, 74, 134, (244, 228, 196)), (206, 80, 140, (236, 214, 186))))] if perto else None; topo_(im, '#4c2c3c'); R_.solo(im, GROUND, k_('pedra'), 'pedra'); [bloco(im, 62 + a, GROUND - 14, 13, 16, 'mad2') for a in (0,)]; elipse(im, 188, GROUND - 3, 7, 5, 'mad2'); return com_vida(im, 'passaros')
def muro(): im = f_campo(seed=1); muralha_(im, 196); return im
FUNDOS.update(vila=vila, muro=muro, vila2=lambda: vila(False), campo=lambda: f_campo('tarde', 'tarde2'), oficina=oficina)
def cabo(s, x0, y0, x1, y1, w=2): trancado(s.img, x0, y0, x1, y1, w); a = math.atan2(y1 - y0, x1 - x0); gancho_(s.img, x1, y1, .42, a)
def jato(s, x, y, t, k=1.): halo(s.img, x, y, 20 * k, (255, 255, 255), .4); [disc(s.img, x - (6 + 52 * ((t * 3 + j / 9) % 1)) * k, y + ((j * 7) % 13 - 6) * ((t * 3 + j / 9) % 1) * 2, 3 + 7 * ((t * 3 + j / 9) % 1), K['gasc']) for j in range(9)]
def rapido(s, t, d=1): [rect(s.img, (j * 71 - d * t * 420) % 330 - 40, 158 + j * 19 % 176, 18 + j % 4 * 8, 1, (255, 252, 236)) for j in range(11)]
VOA = P(armL=(1.7, .5, .3), armR=(1.3, .5, .3), legL=(-.3, .1, .9), legR=(-.7, .1, 1.1), chest=(.5, 0, 0), head=(-.4, 0, 0), cape=1.5)
def voo(s, t): x = 122 + 30 * math.sin(t * 2.2); y = 316 - 20 * math.sin(t * 2.2 + 1.2); rapido(s, t); cabo(s, x - 4, y - 56, 24, 196); cabo(s, x + 10, y - 56, 214, 204); jato(s, x - 26, y - 44, t); s.remo(x, dict(VOA, cape=1.4 + .25 * math.sin(t * 14)), y, 1.2, build=SOL, shadow=False)
@abertura
def ini(s, t): s.fundo('vila'); voo(s, t); s.humor = 'wow'
@cena('gancho', '#8cd870')
def _(s, t, w):
    s.humor = 'wow'; g = w('ganchos') - .15; j = w('jato') - .1
    if t < g: ini(s, t)
    elif t < w('Dá'):                                                        # corte: o equipamento por perto
        s.fundo('oficina'); s.d(conjunto, 30, 334, t, giro=1 if t < j else .2, gas=cl((t - j) / 1.6) * .8 if t > j else 0, laminas=desde(t, g, .4)); a = eout(cl((t - g) / .35)); trancado(s.img, 172, 245, 176 + 26 * a, 236 - 4 * a, 2); s.add(gancho_(s.img, 186 + 26 * a, 234 - 4 * a, .7, -.1)); s.painel('2 GANCHOS', 128, 178) if t < j else s.painel('JATO DE GÁS', 100, 178); s.tremer = 1 if t > j else 0
    elif t < w('Uma'): s.fundo('vila'); voo(s, t); s.painel('??', 120, 160, 'white'); s.humor = 'squint'
    elif t < w('Remo'): s.fundo('oficina'); a = w('dois') - .2; q = 1 - desde(t, a, 1.6); s.d(cilindro, 160, 338, 1.7, q); s.remo(70, 'lookup', build=SOL); jato(s, 128, 206, t, .7) if a < t < a + 1.6 else None; t > a and s.painel('2 SEGUNDOS', 84, 172)
    else: s.fundo('oficina'); s.remo(100, C.waving(t) if t < w('Uót') else C.apontar(t, w('Uót')), build=SOL, sc=1.25); s.d(cilindro, 190, 340, 1.); s.d(gerador, 28, 340, t)
@cena('balanco', '#ffd34d')
def _(s, t, w):
    a = w('três') - .2; b = w('setenta') - .2; c = w('cinto') - .2; d = w('Dói'); q = .85 * math.sin((t - S['balanco']) * 1.7 + 1.2); s.humor = 'wow' if t > a else 'ok'
    if c < t < d:                                                            # detalhe: o cinto esticando
        s.fundo('vila2'); img = s.img; e = 3 * math.sin(t * 30); bloco(img, 40, 150, 176, 70, (192, 136, 72)); bloco(img, 40, 262, 176, 78, (236, 228, 216)); [line(img, x, 152, x + 6, 218, tons((192, 136, 72))[1], 3) for x in (70, 116, 170)]; [line(img, x, 266, x - 8, 338, tons((236, 228, 216))[1], 3) for x in (84, 128, 176)]; rect(img, 128, 264, 2, 76, K['ink']); bloco(img, 36, 222 + e, 184, 36, 'cour'); [rect(img, 42 + k * 8, 226 + e + z, 4, 1, tons(k_('cour'))[4]) for k in range(22) for z in (0, 28)]; bloco(img, 100, 216 + e, 56, 48, 'aco'); bloco(img, 111, 226 + e, 34, 28, 'cour'); bloco(img, 122, 230 + e, 9, 20, 'ouro'); trancado(img, 128, 141, 128, 216 + e, 5); [line(img, 100 - k * 13, 226 + e, 94 - k * 13, 254 + e, K['ink'], 1) for k in range(4)]; s.add((36, 141, 220, 340)); s.painel('210 KG', 72, 168); s.tremer = 1; return
    s.fundo('campo'); x, y = 122 + 118 * math.sin(q), 146 + 112 * math.cos(q); arc = [(122 + 118 * math.sin(k), 146 + 112 * math.cos(k)) for k in np.linspace(-.85, .85, 26)]; [ep.disc(s.img, i, j + 36, 1.6, K['white']) for i, j in arc]; bloco(s.img, 96, 141, 54, 6, 'mad'); trancado(s.img, 122, 145, x, y, 2)
    des = lambda im: C.putc(im, P(armL=(2.9, .15, .1), armR=(2.9, .15, .1), legL=(.2 + q * .3, .1, .5), legR=(-.1 + q * .3, .1, .5), cape=.2 + abs(math.cos((t - S['balanco']) * 1.7 + 1.2)) * .9), x, y + 84, 1.05, build=SOL, shadow=False); s.add(girado(s.img, des, x, y, math.degrees(-q)))
    v = 70 + 140 * math.cos(q) ** 6; forte = cl((v - 70) / 140)
    if t > a - .1: X, Y = x + 6 * math.sin(q), y + 58; C.seta(s.img, X + 34, Y - 20, X + 34, min(334, Y - 6 + 44 * forte), K['verm'], 5) if t < c + 9 and X < 178 else None
    if b > t > a: s.painel('3X O PESO', 122, 158)
    if t > b: s.d(C.panel, '70 KG' if t < w('sente') else '210 KG', 28, 306, s.acc, 2)
@cena('parede', '#ff7050')
def _(s, t, w):
    c = w('é', 1); d = w('No'); r = w('Na'); s.humor = 'wow'; img = None
    if t < c:
        s.fundo('muro'); img = s.img; u = cl((t - S['parede'] - .2) / (w('sessenta') - S['parede'] + .5)); x = lerp(10, 160, u ** 1.5); u < 1 and rapido(s, t); cabo(s, x + 20, 246, 214, 222); jato(s, x - 26, 270, t) if u < 1 else None; s.remo(x, dict(VOA, cape=1.5) if u < .97 else 'recoil', 314, 1.2, build=SOL, shadow=False)
        if u >= .97: k = cl((t - w('sessenta') - .5) / .5); [P2(img, [(196 - 46 * k * math.cos(j * .7 - 1.4) - j % 3, 262 + 52 * k * math.sin(j * .7 - 1.4) + 40 * k * k), (202 - 46 * k * math.cos(j * .7 - 1.4), 260 + 52 * k * math.sin(j * .7 - 1.4) + 40 * k * k), (199 - 46 * k * math.cos(j * .7 - 1.4), 268 + 52 * k * math.sin(j * .7 - 1.4) + 40 * k * k)], 'pedra') for j in range(9) if k < 1]; [line(img, 200, 262, 200 + 26 * math.cos(z), 262 + 26 * math.sin(z), K['ink'], 1) for z in (-1.2, -.6, .1, .7, 1.4)]
        t > w('sessenta') - .1 and s.painel('60 KM/H', 78, 176); s.tremer = 3 if u >= .97 and t < w('sessenta') + .9 else 0
    elif t < d: s.fundo('campo'); s.d(fachada, 26, 104, 5, t, w('cinco')); y = min(GROUND, 176 + 260 * ((t - c) % 1.5) ** 2); s.remo(182, cair(t) if y < GROUND else 'recoil', y, 1.1, build=SOL, shadow=False, u=.3); y >= GROUND and [disc(s.img, 182 + z * 26 * ((t - c) % 1.5), 340 - 4, 5, (214, 204, 184)) for z in (-1, -.6, .6, 1)]
    elif t < r: s.preso = True; s.fundo('muro'); u = cl((t - d) / (r - d)); img = s.img; Y = lerp(336, 236, u); cabo(s, 176, Y - 44, 214, 152); s.add(girado(img, lambda im: C.putc(im, correr(t, 2.2), 172, Y, 1.15, build=SEM, shadow=False), 180, Y - 40, -78)); [disc(img, 192, Y + 6 + k * 13, 4 - k, (214, 204, 184)) for k in range(3)]; s.humor = 'ok'
    else:
        s.fundo('muro'); k = t - w('quebra'); s.remo(64, C.tremble(C.KNEEL, t) if k > 0 else C.KNEEL, build=SOL, sc=1.15); s.d(perna_raiox, 122, 170, t, eout(cl(k / .2)) if k > 0 else 0); s.tremer = 3 if 0 < k < .3 else 0; k > 0 and s.painel('AI!', 64, 206, 'white')
def fachada(img, x, w_, n, t, t0):
    """prédio de n andares numerados, com sacadas, toldos e telhado"""
    h = 33; top = GROUND - n * h; bloco(img, x, top, w_, n * h, (216, 172, 140)); bloco(img, x - 4, top - 7, w_ + 8, 7, 'pedra'); [bloco(img, x + 12 + k * 30, top - 16, 12, 9, 'aco') for k in range(3)]
    for k in range(n):
        y = GROUND - (k + 1) * h; rect(img, x, y + h - 2, w_, 2, tons((216, 172, 140))[0]); lig = t > t0 - .8 + k * .12
        if k: [(rect(img, x + a - 1, y + 4, 20, 22, K['ink']), rect(img, x + a, y + 5, 18, 20, (255, 214, 120) if (k + i) % 3 else (124, 176, 214)), rect(img, x + a + 8, y + 5, 1, 20, K['ink']), rect(img, x + a, y + 5, 7, 3, (255, 250, 232)), bloco(img, x + a - 4, y + 25, 26, 3, 'pedra'), [rect(img, x + a - 3 + z * 4, y + 17, 1, 8, K['ink']) for z in range(7)], rect(img, x + a - 4, y + 16, 26, 1, K['ink'])) for i, a in enumerate((34, 70))]
        else: bloco(img, x + 40, y + 8, 18, 25, 'mad'); bloco(img, x + 66, y + 10, 32, 14, 'ceu2'); [rect(img, x + 64 + z * 6, y + 4, 6, 7, K['verm' if z % 2 else 'branco']) for z in range(6)]
        bloco(img, x + 6, y + 8, 18, 18, 'verm' if lig else 'aco0'); ep.draw_text(img, str(k + 1), x + 11, y + 10, K['white'], 2)
    return (x - 4, top - 16, x + w_ + 4, GROUND)
@cena('gas', '#5cd0ff')
def _(s, t, w):
    a = w('empurrão'); m = w('menos'); c = w('Pra'); s.humor = 'wow'
    if t < a:
        s.fundo('oficina'); so = t - w('solta'); q = 1 - .9 * cl(so / 1.1) if so > 0 else 1; so > 0 and halo(s.img, 112, 180, 60, (220, 244, 255), .4); so > 0 and [disc(s.img, 112 + (j % 7 - 3) * 17 * ((t * 2 + j * .13) % 1) * 1.5, 196 - 46 * ((t * 2 + j * .13) % 1), 5 + 9 * ((t * 2 + j * .13) % 1), K['gasc']) for j in range(14)]; s.d(cilindro, 112, 338, 1.75, q); s.d(manometro, 194, 214, 25, q, '200 BAR'); s.remo(28, 'recoil' if so > 0 else 'lookup', build=SOL, u=max(0, so), sc=.95); s.tremer = 1 if so > 0 else 0
    elif t < c:
        s.fundo('campo'); v = t - m + .4; alto = 1.8; h = 50 * math.sin(math.pi * cl(v / alto)) if v > 0 else 0; h > 2 and (halo(s.img, 80, GROUND - h + 10, 40, (230, 244, 255), .4), [disc(s.img, 80 + (j % 5 - 2) * (6 + 14 * ((t * 3 + j / 10) % 1)), GROUND - h + 4 + (h + 6) * ((t * 3 + j / 10) % 1), 3 + 8 * ((t * 3 + j / 10) % 1), K['gasc']) for j in range(12)]); s.remo(84, dict(VOA, cape=1.) if h > 2 else 'recoil', GROUND - h, 1.2, build=SOL, u=max(0, v - alto)); s.d(cronometro, 184, 232, 34, max(0, min(v, alto))); v > 0 and s.painel(f'{min(v, alto):.1f} S'.replace('.', ','), 184, 284)
    else: s.fundo('campo'); u = t - c; x = 30 + max(0, 90 - 110 * u); s.d(caminhao, x, GROUND, t, lambda im, X, Y: [cilindro(im, X + 12 + i * 20 + (j % 2) * 10, Y - 1 - j * 41, .56) for j in range(3) for i in range(6 - j)]); s.humor = 'squint'
def cronometro(img, cx, cy, r, v):
    bloco(img, cx - 5, cy - r - 13, 10, 9, 'aco'); [bloco(img, cx + d * r * .72 - 4, cy - r * .72 - 8, 8, 7, 'aco') for d in (-1, 1)]; disc(img, cx, cy, r + 4, K['aco'], K['ink']); ep.disc(img, cx, cy, r, K['branco']); [line(img, cx + (r - 2) * math.cos(k * .2618), cy + (r - 2) * math.sin(k * .2618), cx + (r - (8 if k % 2 == 0 else 5)) * math.cos(k * .2618), cy + (r - (8 if k % 2 == 0 else 5)) * math.sin(k * .2618), K['ink'], 2 if k % 6 == 0 else 1) for k in range(24)]
    a = v / 4 * 6.2832; an = (np.arctan2(xx - cx, cy - yy)) % 6.2832; img[(np.hypot(xx - cx, yy - cy) < r - 10) & (an < a)] = (255, 176, 160); line(img, cx, cy, cx + (r - 6) * math.sin(a), cy - (r - 6) * math.cos(a), K['verm'], 2); disc(img, cx, cy, 4, K['ouro'], K['ink']); return (cx - r - 5, cy - r - 13, cx + r + 5, cy + r + 5)
@cena('gancho2', '#d8b0ff')
def _(s, t, w):
    s.fundo('muro'); img = s.img; e, g, h, f = w('entrar'), w('aguentar'), w('soltar'), w('Se'); u = cl((t - e + .4) / .4); x = lerp(110, 206, u) if t < h else lerp(206, 116, cl((t - h) / .5)) if t < w('Toda') else 206; caiu = t > f + .5; k = t - f - .5
    if caiu: x = lerp(206, 150, cl(k / .4))
    yq = 256 + (50 * min(1, cl(k)) ** 2 if caiu else 0); T = t > g and t < h; v = 2 * math.sin(t * 40) if T else 0
    if t > e: C.poli(img, [(196, 240), (214, 246), (226, 256), (214, 266), (196, 272), (202, 256)], K['ink']); [line(img, 206, 256, 206 + 34 * math.cos(z), 256 + 34 * math.sin(z), K['ink'], 1) for z in (-1.3, -.7, .8, 1.4)]
    trancado(img, 0, 286 + (20 if caiu else 0) + v, x - 58, yq + v * .5, 5); s.add(gancho_(img, x, yq, 1.35, 0 if not caiu else .4 * cl(k), 1. if (e < t < h or t > w('Toda')) and not caiu else .25))
    for j0, n in ((e, 1), (f + .5, 2)):
        z = (t - j0) / .7
        if 0 < z < 1: [P2(img, [(198 - 60 * z * abs(math.cos(j)) + q, 256 + 56 * z * math.sin(j) + 60 * z * z + r) for q, r in ((-3, 0), (3, -3), (2, 4))], 'pedra') for j in range(11)]; halo(img, 198, 256, 34, (255, 230, 170), .5 * (1 - z))
    lb = [(e, 'ENTRAR'), (g, 'AGUENTAR'), (h, 'SOLTAR')]
    for i, (a, l) in enumerate(lb):
        if t > a: s.d(C.panel, l, 44, 150 + i * 24, K['white'], 2); C.ok(img, 24, 161 + i * 24) if t < f else C.xis(img, 24, 161 + i * 24, 6)
    s.tremer = 2 if 0 < t - e < .2 or 0 < k < .3 else 0; s.humor = 'wow'; caiu and s.remo(74, cair(t), min(GROUND, 296 + 200 * k ** 2), 1., build=SOL, shadow=False)
@cena('placar', '#ffd34d')
def _(s, t, w):
    p = w('parte'); hot = p < t < p + .7; b, v = w('Balançar'), w('Voar'); s.fundo('vila2'); s.humor = 'wow' if t > p else 'ok'
    if t < max(b, p + .7): s.remo(74, 'recoil' if t > p else C.apontar(t, S['placar']), build=SOL, u=t - p, sc=1.25)
    if t > b: q = .35 * math.sin((t - b) * 3); X, Y = 82 + 70 * math.sin(q), 188 + 60 * math.cos(q); bloco(s.img, 60, 184, 46, 5, 'mad'); trancado(s.img, 82, 188, X, Y, 2); s.add(girado(s.img, lambda im: C.putc(im, P(armL=(2.9, .15, .1), armR=(2.9, .15, .1), legL=(.3, .1, .5)), X, Y + 84, 1.05, build=SOL, shadow=False), X, Y, math.degrees(-q))); s.d(C.ok, 34, 250)
    if t > v: s.d(cilindro, 178, 338, 1.35, 0.); s.d(C.xis, 178, 292, 16)
    if t > p: s.d(C.carimbo, 'EM PARTE', 128, 230 if hot else lerp(230, 160, desde(t, p + .7, .3)), 2); s.tremer = 3 if t < p + .2 else 0; hot and s.zoom(128, 230)
@cena('loop', '#8cd870')
def _(s, t, w):
    a, b = w('puxou'), w('você') - .2; img = s.fundo('oficina' if t > b else 'vila2'); s.humor = 'wow'
    if t < b:
        u = cl((t - a) / 1.3) ** 2; ang = -50 * u; s.add(girado(img, lambda im: enxaimel(im, 154, GROUND, 74, 118, 'telh', (244, 228, 196), seed=4), 146, GROUND, ang)); x1, y1 = (168, 206) if u < .1 else (150 - 46 * u, 214 + 52 * u); cabo(s, 82, 284, x1, y1); s.remo(66, 'pull' if u < .75 else C.KNEEL, build=SOL, u=t, sc=1.15); s.tremer = 3 if u > .95 and t < a + 1.7 else 0; u > .5 and s.painel('OPS!', 60, 178, 'white')
        for j in range(10): z = (t * .8 + j / 10) % 1; u > .1 and P2(img, [(130 + j * 11 - 30 * u, 200 + 130 * z), (138 + j * 11 - 30 * u, 202 + 130 * z), (134 + j * 11 - 30 * u, 208 + 130 * z)], 'telh')
        u > .8 and [disc(img, 60 + j * 19, 338 - 8 * math.sin(j + t * 6), 9 + 4 * math.sin(j * 2 + t * 5), (222, 206, 184)) for j in range(9)]
    else: k = math.sin((t - b) * 5); s.d(conjunto, 128, 340, t, giro=1., gas=.3) if False else None; s.remo(96, C.apontar(t, w('Comenta'), C.POINTC) if t > w('Comenta') - .1 else dict(C.waving(t)), sc=1.3, build=SOL); s.d(cilindro, 190, 340, 1.25, .5 + .5 * k); s.d(gerador, 18, 340, t)
roda('balanco=1 O BALANÇO; parede=2 A CHEGADA; gas=3 O GÁS; gancho2=4 O GANCHO', '''
gancho | 0 ATTACK ON TITAN/DÁ PRA VOAR ASSIM? ; Uma ACABA LOGO! * ; Remo COBAIA: REMO ; Uót MEDIDOR: WATT *
balanco | 0 VOCÊ VIRA PÊNDULO ; setenta PESO NO CINTO *
parede | 0 CONTRA O MURO ; é#1 CAIR 5 ANDARES * ; No NO DESENHO ; Na AÍ, A PERNA... *
gas | 0 SOLTA TUDO! ; empurrão TEMPO NO AR * ; Pra HAJA CILINDRO!
gancho2 | 0 3 TAREFAS ; Se FALHOU, CAIU *
placar | 0 VEREDITO
loop | 0 TESTE REAL ; puxou VEIO O PRÉDIO! * ; você E VOCÊ?''', 'gancho .6; gancho Uma .3; balanco três .8; parede quebra .1; gas menos .2; placar parte .5', 'gancho Dá Uót; balanco três; parede quebra; gas solta menos; gancho2 falhar; placar parte; loop puxou Comenta')
