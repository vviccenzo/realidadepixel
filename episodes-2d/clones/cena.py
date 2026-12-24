"""Naruto: clones. Dolly (277 tentativas), nasce bebê, gêmeos têm digitais diferentes, a memória não vai junto."""
from roda import *
cores(la='#f4f0e4', la0='#ccc4b0', pel='#e8b890', focin='#5c4c48', digi='#7c4c9c', digi2='#d08c40')
C.material('laran', ['#a83c14', '#d85c1c', '#f08030', '#f8b060']); C.material('azn', ['#182448', '#2c4480', '#4868b0', '#88a8e0']); NIN = traje('ninja', {'preto2': 'laran', 'preto': 'laran', 'bota_': 'azn'}, faixa('azn', True, 'ferro_'), cinto('breu', 'ferro_', 1), ombreiras('breu', None, 5.6), gola('branco_', True), listra('breu', 6, 1.2), botas('azn', None, .35))
FUNDOS.update(vila=lambda: f_campo('tarde', 'tarde2', 'folha', 'folha2'), pasto=lambda: f_campo(), lab=f_lab, quarto=lambda: f_quarto('rosa2', 'cereb2'), dojo=f_dojo, coz=lambda: f_quarto('ceu2', 'neve', 'aco', 'aco2', False), noite=lambda: f_palco('ceun2', 'roxo'))
def fumaca(img, x, y, u, r=30): 0 <= u < 1 and [disc(img, x + r * eout(u) * math.cos(a), y + r * .9 * eout(u) * math.sin(a), 13 * (1 - u) + 2, K['nuv'], K['cinza']) for a in np.linspace(0, 6.28, 9)[:-1]]
def ovelha(img, x, y, t, s=1., c='la', acesa=True):
    """ovelha: lã em cachos, focinho, orelhas, cascos, brinco numerado, mastigando"""
    q = lambda a, b: (x + a * s, y + b * s); L = lambda *p: [(*q(a, b), r * s, *q(e, d), k * s) for a, b, r, e, d, k in p]; [organico(img, L((a, -16, 3.6, a, -5, 3)), 'focin') or bloco(img, *q(a - 4, -4), 8 * s, 4 * s, 'ink') for a in (-20, -7, 11, 21)]; G = [(-30, -30, 9), (-26, -20, 9), (-14, -17, 10), (2, -16, 10), (17, -17, 10), (26, -26, 9), (20, -38, 10), (6, -43, 10), (-9, -43, 10), (-22, -39, 10), (-8, -29, 17), (10, -29, 16)]
    [ep.disc(img, *q(a, b), r * s + 1.3, K['ink']) for a, b, r in G]; [esfera(img, *q(a, b), r * s, r * s, K[c]) for a, b, r in G]; t_ = tons(K[c]); [[line(img, *q(a + 3 * math.cos(k), b + 3 * math.sin(k)), *q(a + 3 * math.cos(k + .8), b + 3 * math.sin(k + .8)), t_[1], max(1, int(s))) for k in (0, .8, 1.6, 2.4)] for a, b in ((-20, -34), (-8, -38), (6, -36), (16, -30), (-14, -24), (2, -26), (-26, -26), (12, -20), (-2, -16))]; mx = .8 * math.sin(t * 7)
    P2(img, [q(27, -46), q(16, -44), q(18, -38), q(28, -40)], 'focin'); organico(img, L((34, -42, 8.4, 41, -34 + mx, 5.6)), 'focin'); [esfera(img, *q(a, b), 5.6 * s, 5 * s, K[c]) for a, b in ((27, -51), (34, -53), (40, -50))]; olho_(img, *q(37, -43), 2.7 * s, .2, int(t * 2.2) % 6 == 0); line(img, *q(41, -31 + mx), *q(47, -33 + mx), K['ink'], max(1, int(s))); ep.disc(img, *q(45, -37 + mx), max(1, s), K['ink']); bloco(img, *q(17, -40), 5 * s, 5 * s, 'ouro'); return (x - 40 * s, y - 58 * s, x + 48 * s, y)
def bebe(img, x, y, t, s=1.):
    """bebê: bochechas, orelhas, chupeta, body com botões, meias, mãozinhas mexendo"""
    q = lambda a, b: (x + a * s, y + b * s); L = lambda *p: [(*q(a, b), r * s, *q(e, d), k * s) for a, b, r, e, d, k in p]; f = math.sin(t * 6); [organico(img, L((d * 9, -9, 6, d * (20 + 2 * f * d), -5, 5.4)), 'pel') or organico(img, L((d * 20, -5, 5.6, d * 26, -7 - 2 * f * d, 5.4)), 'azul2') for d in (-1, 1)]; organico(img, L((0, -23, 13, 0, -12, 14)), 'ceu2'); [disc(img, *q(0, -20 + k * 6), 1.5 * s, K['ouro2'], K['ink']) for k in range(3)]; P2(img, [q(-9, -31), q(9, -31), q(0, -22)], 'branco'); [organico(img, L((d * 11, -26, 5, d * 23, -24 + 5 * f * d, 4)), 'ceu2') or disc(img, *q(d * 26, -25 + 6 * f * d), 4.6 * s, K['pel'], K['ink']) for d in (-1, 1)]
    [disc(img, *q(d * 21, -46), 4.6 * s, K['pel'], K['ink']) for d in (-1, 1)]; disc(img, *q(0, -49), 22 * s, K['pel'], K['ink']); [ep.disc(img, *q(d * 13, -40), 4 * s, (246, 160, 140)) for d in (-1, 1)]; [line(img, *q(a * .5, -68), *q(a, -75 - abs(a) * -.4), K['br0'], max(1, int(2 * s))) for a in (-7, -3, 1, 5)]; ch = int(t * 3) % 6 == 0; [olho_(img, *q(d * 8.5, -48), 4 * s, .1, ch) for d in (-1, 1)]; [line(img, *q(d * 5, -56), *q(d * 12, -57), K['br0'], max(1, int(1.6 * s))) for d in (-1, 1)]; elipse(img, *q(0, -37), 7.5 * s, 4.6 * s, 'rosa'); disc(img, *q(0, -37), 3 * s, K['verm'], K['ink']); return (x - 32 * s, y - 76 * s, x + 32 * s, y)
def digital(img, cx, cy, r, c, var=0.):
    elipse(img, cx, cy, r, r * 1.35, 'branco'); d = np.hypot((xx - cx + 6 * np.sin(yy * .09 + var)) * 1.25, (yy - cy + 5 * np.sin(xx * .11 + var * 2)) * .9 + var * 3); m = (((xx - cx) / r) ** 2 + ((yy - cy) / (r * 1.35)) ** 2 < .86); img[m & ((d % 9) < 4)] = K[c]; return (cx - r - 1, cy - r * 1.35, cx + r + 1, cy + r * 1.35)
SELO = P(armL=(1.25, -.25, 1.2), armR=(1.25, -.25, 1.2), chest=(.05, 0, 0))
def clones_(s, n, u, sc=.78, build=NIN):
    pos = [(44, 250), (196, 250), (92, 232), (150, 232), (24, 290), (206, 292), (62, 214), (178, 214)][:n]
    for i, (x, y) in enumerate(sorted(pos, key=lambda p: p[1])): v = u - i * .1; v > .15 and s.remo(x, breathe(SELO, s.t + i), y + 30, sc, build=build); fumaca(s.img, x, y - 6, v / .55)
def tubo(img, x, y, ok):
    """tentativa: potinho com o óvulo dentro"""
    c = K['vd'] if ok else K['verm']; rect(img, x, y, 8, 8, K['ink']); rect(img, x + 1, y + 1, 6, 6, tons(c)[3]); rect(img, x + 2, y + 2, 4, 4, c); rect(img, x + 3, y + 3, 2, 2, tons(c)[0]); rect(img, x + 1, y + 1, 2, 1, tons(c)[4])
def pia(img, t):
    """pia com gabinete, torneira pingando, espuma e a pilha de pratos sujos"""
    bloco(img, 70, 276, 98, 64, 'mad2'); [(bloco(img, x, 284, 42, 50, 'mad'), disc(img, x + (36 if x < 100 else 6), 308, 2, K['ouro2'], K['ink'])) for x in (75, 121)]; bloco(img, 64, 266, 110, 11, 'aco'); rect(img, 64, 267, 110, 2, K['white'])
    for w, c in ((7, K['ink']), (4, K['aco2'])): line(img, 160, 266, 160, 234, c, w); line(img, 160, 234, 142, 232, c, w); line(img, 142, 232, 142, 240, c, w)
    rect(img, 141, 244 + (t * 40) % 20, 2, 4, K['azul2']); bloco(img, 154, 246, 12, 4, 'verm')
    for i in range(9): x = 100 + (i % 2) * 8 - (i % 3) * 3 + math.sin(t * 3) * i * .3; y = 261 - i * 7; elipse(img, x, y, 23, 5, 'branco'); elipse(img, x, y - 1, 14, 2.4, 'neve', None); rect(img, x - 12, y - 2, 8, 2, (176, 112, 60)); rect(img, x + 4, y, 6, 2, (216, 84, 60)); rect(img, x - 22, y + 1, 44, 1, K['azul2'])
    [disc(img, 74 + j * 9, 264 - 4 * abs(math.sin(j * 1.7 + t)), 4 + j % 3, K['neve'], K['aco']) for j in range(9)]; [disc(img, 130 + j * 8, 250 - (t * 14 + j * 17) % 50, 2, K['neve']) for j in range(4)]
@abertura
def ini(s, t): s.fundo('vila'); s.remo(118, breathe(SELO, t), sc=1.35, build=NIN); s.humor = 'wow'
@cena('gancho', '#ffa040')
def _(s, t, w):
    p, e, c, r = w('puf'), w('E'), w('Clone'), w('Remo'); s.humor = 'wow'
    if t < e: s.fundo('vila'); t > p and clones_(s, 8, t - p); s.remo(118, breathe(SELO, t), sc=1.35, build=NIN); t > p and fumaca(s.img, 118, 270, (t - p) / .5, 50); s.tremer = 2 if p < t < p + .3 else 0; t > w('mil') and s.painel('MIL!', 118, 160)
    elif t < c: s.fundo('dojo'); s.remo(80, breathe(IDLE, t), sc=1.2); s.remo(160, C.waving(t), sc=1.2); s.painel('VOCÊ?', 120, 176, 'white')
    elif t < r: s.fundo('lab'); s.d(ovelha, 66, 320, t, 1.1); s.d(ovelha, 168, 320, t, 1.1); t > w('três') and s.painel('3 DEFEITOS', 118, 190, 'verm2')
    else: s.fundo('dojo'); s.remo(100, breathe(SELO, t) if t < w('Uót') else C.apontar(t, w('Uót')), build=NIN)
@cena('ovelha', '#8ce060')
def _(s, t, w):
    a, b, d = w('Ela'), w('Só'), w('Primeiro'); s.humor = 'wow'
    if t < a: s.fundo('pasto'); s.d(ovelha, 112, GROUND, t, 2.); s.painel('DOLLY, 1996', 118, 176)
    elif t < b: img = s.fundo('lab'); s.d(ovelha, 62, 316, t, 1.); u = desde(t, w('célula') - .2, 1.2); C.seta(img, 108, 268, 108 + 22 * u + 4, 268, s.acc, 4); disc(img, 122 + 20, 268, 16, K['cereb2'], K['ink']); disc(img, 142, 268, 6, K['roxo']); t > w('adulta') - .8 and (s.d(ovelha, 188, 316, t, .7)); s.painel('1 CÉLULA', 126, 200)
    else:
        img = s.fundo('lab'); n = int(conta(t, w('duzentas'), 277, 1.8)) if t > w('duzentas') else 0; cols = 24; bloco(img, 9, 190, 222, 116, 'aco0'); [tubo(img, 13 + (i % cols) * 9, 193 + (i // cols) * 9, i == 276) for i in range(n)]; s.add((14, 196, 230, 304)); s.painel(f'{n} TENTATIVAS', 110, 164); t > w('certo') - .3 and s.painel('SÓ 1 DEU CERTO', 118, 312, 'vd'); s.tremer = 2 if d < t < d + .2 else 0
@cena('bebe', '#ff90b0')
def _(s, t, w):
    a, b, n = w('Se'), w('Pra'), w('Não'); s.humor = 'wow'
    if t < b: s.fundo('quarto'); s.d(bebe, 118, 326, t, 1.7); t > w('hoje') and s.painel('ESSE É VOCÊ', 118, 176); s.humor = 'wow'
    elif t < n: img = s.fundo('quarto'); u = cl((t - b) / (n - b - .3)); s.d(bebe, 54, GROUND, t, .9); C.seta(img, 92, 300, 128, 300, s.acc, 4); s.remo(172, breathe(IDLE, t), sc=.5 + .75 * u); s.painel(f'{int(30 * u)} ANOS', 118, 180); s.humor = 'squint'
    else: s.fundo('vila'); s.remo(64, SOCO0, sc=1.1, yaw=None, build=NIN); s.d(bebe, 120, GROUND, t, .8); s.remo(190, soco((t * 1.1) % 1, t), sc=1.1, yaw=-1.); s.painel('BUÁ!', 120, 246, 'white'); s.humor = 'squint'
@cena('gemeos', '#a0c8ff')
def _(s, t, w):
    a, b, c = w('Gêmeos'), w('cada'), w('Ela'); 
    if t < b: s.fundo('pasto'); s.remo(78, C.waving(t), sc=1.25); s.remo(158, C.waving(t), sc=1.25); t > a and s.painel('CLONES NATURAIS', 118, 170); s.humor = 'wow'
    elif t < c: s.fundo('lab'); s.d(digital, 68, 250, 40, 'digi', 0.); s.d(digital, 168, 250, 40, 'digi2', 2.4); s.painel('DIFERENTES!', 118, 164); s.humor = 'wow'
    else: img = s.fundo('noite'); elipse(img, 118, 250, 96, 78, 'cereb'); elipse(img, 118, 250, 84, 66, 'cereb0', None); [(bebe(img, 118 + sg * 40 + 4 * math.sin(t * 2 + sg), 282 + 4 * math.sin(t * 1.4 + sg), t + sg, .85)) for sg in (-1, 1)]; s.add((22, 170, 214, 328)); s.humor = 'ok'
@cena('mente', '#c8a0ff')
def _(s, t, w):
    m, c, l, e = w('memória'), w('clone'), w('não', 1), w('É'); img = s.fundo('noite'); s.remo(62, breathe(IDLE, t), sc=1.1); s.remo(174, breathe(IDLE, t + 1), sc=1.1); s.d(cerebro, 62, 196, 26, t, 1.); s.d(cerebro, 174, 196, 26, t, 0.); u = (t * .8) % 1; m < t < l and [rect(img, lerp(92, 124, u), 190 + j * 9, 8, 4, K['ouro2']) for j in range(3)]; m < t and s.d(C.xis, 134, 198, 9)
    L = [('nome', 'NOME?'), ('amigos', 'AMIGOS?'), ('senha', 'SENHA?')]; [texto(img, tx, 118, 262 + i * 22, 'white') for i, (k, tx) in enumerate(L) if t > w(k) and t < e]; s.humor = 'squint' if t > l else 'ok'; t > e and s.painel('OUTRA PESSOA', 118, 290)
@cena('placar', '#ffd34d')
def _(s, t, w):
    p, b, v = w('parte'), w('Copiar'), w('você') - .4; hot = p < t < p + .7; s.fundo('pasto'); s.humor = 'wow'; t < b and s.remo(74, 'recoil' if t > p else None, build=NIN, u=t - p)
    if t > p: s.d(C.carimbo, 'EM PARTE', 120, 230 if hot else lerp(230, 168, desde(t, p + .7, .3)), 2); s.tremer = 3 if t < p + .2 else 0; hot and s.zoom(120, 230)
    if t > b: s.d(ovelha, 62, GROUND, t, 1.); s.d(C.ok, 62, 264)
    if t > v: s.remo(172, 'shrug', u=t - v, sc=1.); s.d(C.xis, 172, 230, 10)
@cena('loop', '#ffa040')
def _(s, t, w):
    m, v = w('mesma') - .3, w('você') - .2; s.humor = 'wow'
    if t < v:
        img = s.fundo('coz'); pia(img, t); s.add((70, 196, 166, 340)); p = lambda q: C.keyp([(0, breathe(IDLE, t)), (.25, POINT), (9, POINT)], q); s.remo(36, p(t - m), sc=1.1, build=NIN); s.remo(202, p(t - m), sc=1.1, yaw=-1.1, build=NIN); fumaca(img, 202, 280, (t - w('clone')) / .6, 40); t > m and s.painel('LAVA VOCÊ!', 118, 160, 'white')
    else: s.fundo('vila'); s.remo(70, breathe(IDLE, t), sc=1.15, build=NIN); s.remo(150, C.apontar(t, w('Comenta'), C.POINTC), sc=1.15, build=NIN)
roda('ovelha=1 FALHA MUITO; bebe=2 NASCE FILHOTE; gemeos=NEM É IGUAL; mente=3 SEM MEMÓRIA', '''
gancho | 0 CLONES DO NARUTO/DÁ PRA SE COPIAR? ; Clone JÁ EXISTE! * ; Remo COBAIA: REMO ; Uót MEDIDOR: WATT *
ovelha | 0 A OVELHA COPIADA ; Só QUANTAS VEZES? *
bebe | 0 SEU CLONE, HOJE * ; Pra TEM QUE ESPERAR ; Não NÃO SERVE PRA LUTA
gemeos | 0 OLHA OS GÊMEOS ; cada AS DIGITAIS * ; Ela FEITAS NA BARRIGA
mente | 0 E A CABEÇA? ; clone NÃO LEMBRA DE NADA * ; É PARECE, MAS NÃO É
placar | 0 VEREDITO
loop | 0 TESTE REAL ; mesma-.3 MESMA PREGUIÇA! * ; você E VOCÊ?''', 'gancho .5; ovelha .6; ovelha duzentas .3; bebe .3; mente .1; placar parte .5', 'gancho puf Uót; ovelha certo; bebe hoje; gemeos cada; mente senha; placar parte; loop mesma Comenta')
