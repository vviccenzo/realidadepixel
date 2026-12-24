"""Catálogo da onda 2 em diante: mesmos lápis e regras de catalogo.py"""
import catalogo as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
C.cores(dict(laranja='#f08838', breu='#08080f', des0='#965442'))
onda = lambda t, v=6, a=1.: a * math.sin(t * v)
# --- bichos ---
@obj('picapau', 100, 130, 'pica-pau bicada bicadas ave', False, 'step')
def _(g, t, u, bate=1):
    """pica-pau agarrado no tronco: crista vermelha, asa listrada, lascas voando"""
    k = abs(math.sin(t * 22)) if bate else 0; g.o('mad', (44, -90, 17, 44, 74, 19)); [g.l('mad0', 1, (32 + j * 7, -86 + j * 9), (33 + j * 7, 66 - j * 5)) for j in range(4)]; g.d(33, -26, 7, 'mad0'); h = 10 * k
    g.P('ink', (-22, 40), (-8, 36), (-4, 74), (-16, 70)); g.o((44, 48, 70), (-6, -4, 17, -12, 34, 13)); g.o('branco', (4, 0, 9, 0, 26, 8), borda=False); g.P((30, 32, 50), (-22, -12), (-8, -8), (-10, 34), (-24, 44), (-30, 14)); [g.l('white', 2, (-26 + j, 2 + j * 9), (-12, 4 + j * 9)) for j in range(4)]
    g.o((44, 48, 70), (-2 + h, -36, 14)); g.P('verm', (-14 + h, -42), (-26 + h, -62), (-6 + h, -56), (4 + h, -66), (10 + h, -46)); g.o('branco', (2 + h, -30, 7), borda=False); g.P('aco', (9 + h, -40), (28 + h, -33), (9 + h, -29)); g.z(4 + h, -39, 5, 0); [g.l('ouro', 3, (x, 28), (30, 32), ink=2) for x in (0, 6)]
    bate and [g.f(26 - 30 * q, -28 - 26 * math.sin(math.pi * q) + 30 * q, 2.5, 'mad2') for j in range(5) for q in ((t * 2 + j / 5) % 1,)]
@obj('martelo', 90, 100, 'martelo', False, 'stamp')
def _(g, t, u): a = .5 * abs(math.sin(t * 5)); R = lambda x, y: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)); g.l('mad', 9, R(0, 48), R(0, -20), ink=2); g.P('aco', R(-30, -40), R(22, -40), R(22, -16), R(-30, -16)); g.P('aco2', R(22, -38), R(40, -30), R(22, -18)); g.P('white', R(-26, -37), R(16, -37), R(16, -34), R(-26, -34), borda=None)
@obj('sapo', 100, 70, 'sapo', False, 'squeak')
def _(g, t, u):
    c = (96, 176, 84); y = 3 * math.sin(t * 2); [g.o(c, (s * 24, 8 + y, 9, s * 40, 20 + y, 6), (s * 40, 20 + y, 6, s * 28, 28 + y, 5)) for s in (-1, 1)]; g.o(c, (-12, 2 + y, 21, 12, 2 + y, 21)); g.o((226, 232, 170), (-8, 14 + y, 12, 8, 14 + y, 12), borda=False); [g.o(c, (s * 14, -20 + y, 10)) for s in (-1, 1)]; [g.z(s * 14, -21 + y, 7, 0) for s in (-1, 1)]; g.l('ink', 2, (-14, 2 + y), (0, 6 + y), (14, 2 + y)); [g.f(x, z + y, 3, tm(c, 1)) for x, z in ((-22, -4), (24, 0), (4, -10))]
# --- máquinas ---
@obj('carro-voador', 200, 100, 'carro-voador', False, 'whoosh')
def _(g, t, u, asas=1, rodas=1):
    """carro esportivo que abre asas, com cauda dupla e hélice atrás"""
    k = eout(cl((u - .3) / 1.)) if asas else 0; y = 3 * math.sin(t * 2.4) * (asas and k)
    g.P('azul', (-60, -8 + y), (-96, -34 + y), (-90, -36 + y), (-48, -14 + y)); g.P('azul2', (-98, -52 + y), (-88, -52 + y), (-84, -30 + y), (-96, -30 + y)); g.l((210, 220, 236), 2, (-66, -22 + y + 20 * math.sin(t * 40)), (-66, -22 + y - 20 * math.sin(t * 40)))
    k > .02 and g.P((190, 206, 230), (-24, -18 + y), (14, -18 + y), (14 + 26 * k, -18 - 44 * k + y), (-4 + 26 * k, -18 - 46 * k + y))
    g.o('azul', (-50, 4 + y, 15, 40, 8 + y, 14), (40, 8 + y, 14, 74, 13 + y, 8)); g.P('ceu2', (-26, -8 + y), (-8, -26 + y), (22, -24 + y), (44, -5 + y)); g.l('ink', 2, (6, -26 + y), (8, -6 + y)); g.l('white', 2, (-6, -20 + y), (-14, -11 + y)); g.r(-60, 10 + y, 128, 2, 'white')
    rodas and [(g.d(x, 22 + y, 11, 'ink'), g.d(x, 22 + y, 5, 'aco'), g.l('white', 1, (x - 4 * math.cos(t * 9), 22 + y - 4 * math.sin(t * 9)), (x + 4 * math.cos(t * 9), 22 + y + 4 * math.sin(t * 9)))) for x in (-40, 46)]
    k > .02 and g.P('white', (-34, 2 + y), (16, 2 + y), (4 - 40 * k, 2 + 52 * k + y), (-22 - 40 * k, 2 + 50 * k + y)); g.f(78, 12 + y, 4, 'ouro2')
@obj('aviao-pedal', 220, 110, 'aviao-pedal', False, 'whoosh')
def _(g, t, u):
    """ultraleve movido a pedal: asa enorme e fina, cabine de plástico, hélice lenta"""
    y = 3 * math.sin(t * 1.6); g.l('aco2', 2, (-100, -6 + y), (60, -10 + y), ink=2); g.P((244, 226, 214), (-104, -26 + y), (-92, -26 + y), (-90, 8 + y), (-102, 8 + y)); g.P((250, 236, 220), (-60, -36 + y), (96, -52 + y), (104, -46 + y), (-40, -26 + y)); [g.l((222, 170, 150), 1, (-56 + k * 19, -35 - k * 2 + y), (-40 + k * 18, -27 - k * 2 + y)) for k in range(8)]; g.P((206, 232, 246), (-6, -30 + y), (32, -34 + y), (42, 8 + y), (26, 30 + y), (-2, 28 + y)); w = math.sin(t * 7)
    g.d(16, 14 + y, 7, 'aco'); g.o('sk2', (10, -20 + y, 6)); g.o('verm', (8, -10 + y, 7, 4, 6 + y, 6)); g.o('ink', (6, 8 + y, 4, 16 + 6 * w, 14 + 6 * math.cos(t * 7) + y, 3)); g.l('white', 2, (0, -26 + y), (2, 24 + y)); g.l('mad', 4, (62, -10 - 30 * w + y), (62, -10 + 30 * w + y), ink=2)
@obj('asas', 200, 110, 'asas cera', False, 'whoosh')
def _(g, t, u, derrete=0):
    """par de asas de pena e cera batendo; derrete=1 solta penas"""
    f = .5 * math.sin(t * 7); d = cl(u / 1.6) * derrete
    for s in (-1, 1):
        g.o((214, 168, 92), (s * 8, 0, 6, s * 50, -26 - 26 * f, 5), (s * 50, -26 - 26 * f, 5, s * 88, -8 - 40 * f, 4))
        for k in range(9):
            q = k / 8; x = s * (14 + 74 * q); y = -26 * math.sin(math.pi * min(1, q * 1.2)) * .9 - f * (20 + 26 * q) * q; c = d * 90 * ((k * 7) % 5) / 5; g.P('branco' if k % 2 else (226, 232, 244), (x - 6, y + c), (x + 6, y + c), (x + s * 7, y + 34 - 8 * q + c), (x + s * 2, y + 42 - 8 * q + c))
    derrete and [g.o((250, 214, 120), (x, 12 + 60 * q, 3, x, 16 + 60 * q, 4)) for x, q in ((-34, (t * .8) % 1), (20, (t * .8 + .4) % 1), (52, (t * .8 + .7) % 1))]
@obj('ima', 100, 110, 'ima imas magnetismo magnetico', False, 'holo')
def _(g, t, u, forte=1):
    """ímã de ferradura com linhas de campo"""
    [g.l((130, 200, 255), 2, *[((30 + 13 * k) * math.cos(a) * 1.05, 30 + (18 + 13 * k + 3 * math.sin(t * 5 + k)) * math.sin(a)) for a in np.linspace(.3, 2.84, 12)]) for k in range(1, 1 + int(3 * forte))]
    P_ = [(34 * math.cos(a), -8 + 34 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 12)]; g.l('verm', 23, (-34, 18), *P_, (34, 18), ink=3); [g.b(s * 34 - 12, 14, 24, 18, 'aco') for s in (-1, 1)]; g.t('N', -34, 17, 'ink', 1); g.t('S', 34, 17, 'ink', 1); g.l('white', 2, (-40, 4), (-38, -14), (-28, -30))
@obj('bobina', 130, 150, 'bobina', som='holo')
def _(g, t, u):
    """eletroímã de laboratório: tubo vertical, espiras de cobre, painel"""
    g.b(-54, -18, 108, 18, 'aco0'); g.b(-44, -136, 88, 120, 'aco'); [g.o((206, 120, 62), (-42, -126 + k * 13, 5, 42, -126 + k * 13, 5)) for k in range(9)]; g.e(0, -138, 40, 11, 'aco2'); g.e(0, -138, 24, 6, 'ink'); [g.f(-38 + k * 15, -9, 3, 'verde' if (int(t * 5) + k) % 3 else 'verm2') for k in range(6)]; [g.l((130, 200, 255), 2, (x, -146), (x * 1.5, -164 - 4 * math.sin(t * 5 + x))) for x in (-16, 0, 16)]
# --- corpo ---
@obj('dna', 90, 170, 'gene dna genetico genetica', False, 'holo')
def _(g, t, u, defeito=0):
    for k in range(17):
        y = -80 + k * 10; a = t * 2 + k * .48; x = 28 * math.sin(a); c = ('verm2', 'ouro2', 'verde', 'azul2')[k % 4]; q = defeito and k == 8
        q or g.l(c, 3, (-x, y), (x, y), ink=2); g.o('azul2', (x, y, 5)); g.o('roxo2', (-x, y, 5)); q and (g.d(0, y, 13, 'verm'), g.t('?', 0, y - 7, 'white', 2))
@obj('dedo-prego', 170, 100, 'machucado ferida machuca', False, 'stamp')
def _(g, t, u):
    """dedão enfaixado com faísca de dor que não chega"""
    g.o('sk2', (-80, 14, 24, 14, 10, 22), (14, 10, 22, 34, 6, 19)); g.o((250, 220, 200), (42, 0, 9, 46, 6, 9), borda=False); [g.b(-22 + k * 16, -13, 14, 47, 'white') for k in range(3)]; g.P('verm', (-1, 2), (7, 2), (7, -6), (13, -6), (13, 2), (21, 2), (21, 8), (13, 8), (13, 16), (7, 16), (7, 8), (-1, 8), borda=None); [g.l('ouro2', 3, (62 + 4 * math.sin(t * 9), y), (76, y * 1.3), ink=2) for y in (-26, 4, 34)]
@obj('nervo', 200, 70, 'nervo nervos sinal', False, 'zap')
def _(g, t, u, corta=0):
    """fio do nervo: pé, sinal correndo até a cabeça; corta=1 para no meio"""
    P_ = [(x, 8 * math.sin(x * .06)) for x in range(-94, 95, 8)]; g.l((250, 214, 110), 9, *P_, ink=2)
    corta and (g.b(-10, -20, 20, 40, 'verm'), g.r(-6, -3, 12, 6, 'white')); q = (t * .7) % 1; x = -90 + 180 * q
    (not corta or x < -12) and (g.d(x, 8 * math.sin(x * .06), 11, 'verm2'), g.f(x, 8 * math.sin(x * .06), 5, 'white')); g.d(-94, 0, 11, 'sk2'); g.d(94, 0, 15, (240, 150, 170))
# --- gelo ---
@obj('castelo-gelo', 170, 180, 'castelo', som='shatter')
def _(g, t, u):
    """castelo de gelo que sobe do chão, com torres, ameias, porta e brilhos"""
    k = eout(cl(u / 1.1)); c = (150, 206, 244); H = lambda h: -h * k
    for x, w, h in ((-60, 30, 96), (60, 30, 96), (-32, 28, 128), (32, 28, 128)): g.b(x - w / 2, H(h), w, h * k + .1, c); g.P((206, 236, 252), (x - w / 2 - 4, H(h)), (x, H(h + 38)), (x + w / 2 + 4, H(h))); g.b(x - 4, H(h - 18), 8, 13 * k + 1, (70, 110, 190))
    g.b(-22, H(146), 44, 146 * k + .1, (176, 222, 250)); g.P('white', (-28, H(146)), (0, H(184)), (28, H(146))); [g.l((226, 246, 255), 2, (x, H(20)), (x + 7, H(60)), (x, H(104))) for x in (-62, -34, 24, 54)]; g.P((70, 110, 190), (-13, 0), (-13, H(30)), (0, H(46)), (13, H(30)), (13, 0)); [g.f((j * 53) % 150 - 75, -20 - (j * 37) % 140, 1 + (int(t * 6) + j) % 3, 'white') for j in range(12)]
@obj('floco', 110, 110, 'floco neve', False, 'holo')
def _(g, t, u):
    a0 = t * .5
    for k in range(6): a = a0 + k * math.pi / 3; c, s = math.cos(a), math.sin(a); g.l((206, 238, 255), 5, (0, 0), (50 * c, 50 * s), ink=2); [g.l((206, 238, 255), 3, (r * c, r * s), (r * c + 15 * math.cos(a + b), r * s + 15 * math.sin(a + b)), ink=2) for r in (20, 34) for b in (.8, -.8)]
    g.d(0, 0, 9, 'white')
@obj('garrafa-gela', 70, 140, 'super-resfriada', som='shatter')
def _(g, t, u, gela=1):
    """água líquida abaixo de zero que congela de cima a baixo num instante"""
    k = cl((u - .7) / .7) * gela; g.P((92, 176, 232), (-10, -126), (10, -126), (12, -104), (28, -86), (28, -6), (20, 0), (-20, 0), (-28, -6), (-28, -86), (-12, -104)); y = -84 + 80 * k; k > 0 and g.P((226, 244, 252), (-26, -84), (26, -84), (26, y), (12, y + 5), (0, y - 3), (-12, y + 5), (-26, y), borda=None); [g.l('white', 1, (x, -80), (x + 5, -80 + 74 * k)) for x in (-16, -2, 10)]; g.b(-12, -138, 24, 13, 'azul'); g.l('white', 2, (-21, -80), (-21, -14))
@obj('medalha', 80, 120, 'premio nobel medalha', False, 'holo')
def _(g, t, u, tx='1'): g.P('azul', (-26, -58), (-8, -58), (8, -8), (-6, -4)); g.P('verm', (26, -58), (8, -58), (-8, -8), (6, -4)); g.d(0, 22, 30, 'ouro'); g.d(0, 22, 22, 'ouro2'); g.t(tx, 0, 13, 'ink', 3); g.l('white', 2, (-18, 10), (-10, 2))
# --- céu e queda ---
@obj('paraquedas', 130, 170, 'paraquedas', False, 'whoosh')
def _(g, t, u, gente=1):
    """paraquedas listrado que infla e balança"""
    k = eout(cl(u / .5)); b = 5 * math.sin(t * 1.8); w = 60 * k + 6
    for j in range(6): x0, x1 = -w + j * w / 3, -w + (j + 1) * w / 3; h = lambda x: -36 - 40 * k * math.sqrt(max(0, 1 - (x / w) ** 2)); g.P('laranja' if j % 2 else 'white', (x0 + b, -34), *[(x0 + (x1 - x0) * q / 5 + b, h(x0 + (x1 - x0) * q / 5)) for q in range(6)], (x1 + b, -34), ((x0 + x1) / 2 + b, -40))
    [g.l('ink', 1, (-w + j * w / 3 + b, -34), (0, 46)) for j in range(7)]; gente and (g.o('sk2', (0, 42, 8)), g.o('laranja', (0, 58, 10, 0, 68, 9)), [g.o('ink', (s * 5, 76, 4, s * 7, 90 + 2 * math.sin(t * 3 + s), 4)) for s in (-1, 1)])
@obj('aviao', 210, 90, 'aviao', False, 'whoosh')
def _(g, t, u, quebra=0):
    """avião de passageiros; quebra=1 perde a cauda"""
    d = 26 * cl(u / .8) * quebra; y = 2 * math.sin(t * 2); g.P('verm', (-92 - d, -44 + y + d), (-76 - d, -44 + y + d), (-52 - d, -8 + y + d), (-84 - d, -4 + y + d)); g.o('branco', (-80 - d, y + d, 9, -58 - d, y + d, 14)); g.o('branco', (-44, y, 17, 74, y, 17)); g.r(-48, 3 + y, 128, 3, 'verm'); [g.b(-38 + k * 13, -8 + y, 7, 8, 'ceu2') for k in range(8)]; g.P('ceu2', (70, -10 + y), (84, -10 + y), (90, -1 + y), (70, -1 + y)); g.P('aco2', (-6, 6 + y), (30, 6 + y), (-12, 42 + y), (-32, 42 + y)); g.o('aco', (-6, 25 + y, 6, 8, 25 + y, 6))
    if quebra and u > .1: [g.d(-60 - (t * 40 + j * 13) % 44, y + d * .6 + 9 * math.sin(j * 2 + t * 3), 5 + j % 3, (120, 124, 140)) for j in range(6)]
@obj('jato', 200, 80, 'jato blackbird', False, 'whoosh')
def _(g, t, u, partes=0):
    """avião-espião preto, fino e comprido; partes=1 se desfaz"""
    d = 30 * cl(u / .9) * partes; y = math.sin(t * 9); f = 14 + 6 * math.sin(t * 30); c = (40, 44, 62)
    if not partes: [g.P('ouro2', (-70, k + y), (-70 - f, k + 5 + y), (-70, k + 10 + y)) for k in (-20, 12)]
    g.P(c, (-72 - d, -24 + y - d), (-6 - d, -20 + y - d), (30 - d, -2 + y - d), (-60 - d, 2 + y - d)); g.P(c, (-72 - d, 26 + y + d), (-6 - d, 22 + y + d), (30 - d, 4 + y + d), (-60 - d, 0 + y + d)); [g.o((58, 62, 84), (-66 - d, k + y + s * d, 7, -8 - d, k + y + s * d, 6)) for k, s in ((-14, -1), (16, 1))]; g.o(c, (-74, 1 + y, 6, 60 + d, 1 + y, 8), (60 + d, 1 + y, 8, 94 + d, 1 + y, 2)); g.P('ceu2', (52 + d, -6 + y), (68 + d, -5 + y), (74 + d, 0 + y), (52 + d, 0 + y)); g.l((110, 116, 150), 1, (-60, -3 + y), (44 + d, -4 + y))
    partes and [g.P((74, 78, 100), (-20 + 60 * math.cos(j * 1.1) * cl(u), 40 * math.sin(j * 1.7) * cl(u)), (-14 + 60 * math.cos(j * 1.1) * cl(u), 5 + 40 * math.sin(j * 1.7) * cl(u)), (-24 + 60 * math.cos(j * 1.1) * cl(u), 8 + 40 * math.sin(j * 1.7) * cl(u))) for j in range(9)]
@obj('rede', 200, 90, 'rede', som='thud')
def _(g, t, u):
    """rede gigante presa em quatro guindastes"""
    [g.l('ouro', 5, (x, 0), (x * .96, -82), ink=2) for x in (-92, 92)]; s = 12 + 4 * math.sin(t * 3); Y = lambda x: -72 + s * 2 * (1 - (x / 90) ** 2); [g.l('white', 1, *[(x, Y(x) + k * 9 * (1 - (x / 90) ** 2) + k * 2) for x in range(-88, 89, 11)]) for k in range(4)]; [g.l('white', 1, (x, Y(x)), (x, Y(x) + 27 * (1 - (x / 90) ** 2) + 6)) for x in range(-88, 89, 11)]; [g.d(x, -84, 5, 'verm') for x in (-90, 90)]
# --- sangue e bichos ---
@obj('morcego', 150, 80, 'morcego vampiro', False, 'step')
def _(g, t, u, cheio=0):
    f = math.sin(t * 13); c = (88, 64, 92); c2 = (128, 88, 116)
    for s in (-1, 1): p = [(s * 8, -10), (s * 34, -34 - 16 * f), (s * 70, -18 - 24 * f), (s * 62, 4 - 12 * f), (s * 46, -2 - 6 * f), (s * 34, 14 - 4 * f), (s * 22, 6), (s * 8, 14)]; g.P(c2, *p); [g.l(c, 3, (s * 34, -34 - 16 * f), q) for q in (p[3], p[5], p[2])]
    g.o(c, (0, 0, 13, 0, 12 + 3 * cheio, 11 + 7 * cheio)); g.o(c, (0, -18, 13)); [g.P(c, (s * 5, -26), (s * 13, -44), (s * 14, -22)) for s in (-1, 1)]; [g.z(s * 5, -20, 4, 0) for s in (-1, 1)]; [g.P('white', (s * 2, -11), (s * 6, -11), (s * 4, -4)) for s in (-1, 1)]; cheio and g.o('verm', (0, 15, 9), borda=False)
@obj('taca', 60, 90, 'sangue taca', som='splash')
def _(g, t, u): w = 2 * math.sin(t * 3); g.P((210, 226, 240), (-26, -86), (26, -86), (20, -50), (6, -38), (-6, -38), (-20, -50)); g.P('verm', (-23, -70 + w), (0, -70 - w), (23, -70 + w), (18, -52), (5, -42), (-5, -42), (-18, -52), borda=None); g.b(-3, -39, 6, 33, 'aco2'); g.e(0, -4, 20, 5, 'aco2'); g.l('white', 2, (-19, -80), (-15, -58))
@obj('lula', 190, 170, 'lula tentaculo tentaculos kraken', False, 'whoosh')
def _(g, t, u):
    """lula-colossal: manto, barbatanas, olho enorme, braços ondulando"""
    c = (206, 74, 82); b = 4 * math.sin(t * 2)
    for j in range(8): x0 = -28 + j * 8; g.o(c, *[(x0 + (j - 3.5) * 4.4 * q + 9 * math.sin(t * 3 + q * 1.1 + j), 22 + q * 13 + b, 6.5 - q * .8, x0 + (j - 3.5) * 4.4 * (q + 1) + 9 * math.sin(t * 3 + (q + 1) * 1.1 + j), 35 + q * 13 + b, 5.7 - q * .8) for q in range(5)])
    [g.P((232, 108, 108), (s * 16, -72 + b), (s * 52, -50 + b + 5 * math.sin(t * 4)), (s * 20, -30 + b)) for s in (-1, 1)]; g.o(c, (0, -72 + b, 9, 0, -20 + b, 27), (0, -20 + b, 27, 0, 12 + b, 27)); [g.f(x, y + b, 3, tm(c, 0)) for x, y in ((-12, -46), (9, -56), (14, -30), (-6, -24), (2, -40))]; [(g.d(s * 15, 6 + b, 12, 'ouro2'), g.f(s * 15, 6 + b, 7, 'ink'), g.f(s * 15 - 3, 3 + b, 2, 'white')) for s in (-1, 1)]
@obj('bola-fut', 60, 60, 'bola', False, 'step')
def _(g, t, u): g.d(0, 0, 28, 'white'); a = t; g.P('ink', *[(10 * math.cos(a + k * 1.257), 10 * math.sin(a + k * 1.257)) for k in range(5)], borda=None); [(g.l('ink', 2, (10 * math.cos(a + k * 1.257), 10 * math.sin(a + k * 1.257)), (20 * math.cos(a + k * 1.257), 20 * math.sin(a + k * 1.257))), g.f(24 * math.cos(a + k * 1.257), 24 * math.sin(a + k * 1.257), 4, 'ink')) for k in range(5)]
# --- espaço ---
@obj('buraco-negro', 210, 170, 'buraco-negro', False, 'rumble')
def _(g, t, u):
    """disco de gás girando, anel de luz por cima e por baixo, centro preto"""
    [g.l(c, w, *[(r * math.cos(a), -r * .92 * math.sin(a) * q) for a in np.linspace(0, math.pi, 18)]) for r, c, w in ((60, (180, 70, 30), 9), (54, (255, 160, 60), 7), (48, (255, 226, 150), 4)) for q in (1, -.8)]; g.f(0, 0, 45, 'breu')
    for r, c, w in ((98, (150, 56, 28), 7), (84, (240, 130, 44), 9), (66, (255, 214, 120), 6)): g.l(c, w, *[(r * math.cos(a), 14 * r / 98 * math.sin(a)) for a in np.linspace(-.1, math.pi + .1, 20)])
    for j in range(22): a = (t * 1.6 + j * .77) % (2 * math.pi); r = 62 + (j * 17) % 40; x, y = r * math.cos(a), 14 * r / 98 * math.sin(a); (y > 0 or abs(x) > 46) and g.f(x, y, 1 + j % 2, 'white')
@obj('espaguete', 70, 170, 'macarrao esticado espaguete', False, 'whoosh')
def _(g, t, u, estica=1):
    """astronauta esticado como fio de macarrão, dos pés para baixo"""
    k = eout(cl(u / 1.4)) * estica; h = 20 + 66 * k; w = 10 - 5.5 * k; x = lambda q: 3 * math.sin(t * 4 + q * 3); g.o('branco', (x(0), -58, 15)); g.o('ceu2', (x(0) + 2, -58, 9)); g.o('branco', *[(x(q / 5), -44 + h * q / 5, w + 3 - q * .5, x((q + 1) / 5), -44 + h * (q + 1) / 5, w + 2.5 - q * .5) for q in range(5)]); [g.o('branco', (s * 8, -40, 4, s * (12 - 5 * k), -40 + (18 + 40 * k), 3)) for s in (-1, 1)]; [g.o('branco', (s * 3 + x(1), -44 + h, 3.5, s * 3 + x(1.3), -20 + h + 14 * k, 2.6)) for s in (-1, 1)]; g.b(x(.1) - 4, -40, 8, 6, 'verm')
@obj('planetinha', 180, 180, 'planetinha', False, 'holo')
def _(g, t, u, corre=1):
    """planeta minúsculo com árvore, casa, bandeira; alguém dando a volta correndo"""
    g.d(0, 0, 56, (96, 190, 92)); g.o((214, 170, 100), (-20, 20, 15, -8, 28, 12), borda=False); g.o((214, 170, 100), (24, -22, 12), borda=False); a0 = -t * .5
    def em(a, r): return ((56 + r) * math.cos(a), (56 + r) * math.sin(a))
    for k, a in enumerate((a0, a0 + 2.1, a0 + 4.2)):
        if k == 0: g.l('mad', 4, em(a, 0), em(a, 14), ink=2); g.o('verdes' if 0 else (60, 150, 70), (*em(a, 20), 10))
        elif k == 1: g.P('verm', em(a - .16, 12), em(a, 24), em(a + .16, 12)); g.P('branco', em(a - .11, -1), em(a - .11, 12), em(a + .11, 12), em(a + .11, -1))
        else: g.l('aco2', 2, em(a, 0), em(a, 26), ink=2); g.P('ouro', em(a, 26), em(a + .22, 21), em(a, 15))
    if corre: b = t * 2.2; g.o('laranja', (*em(b, 9), 6, *em(b, 15), 5)); g.o('sk2', (*em(b, 23), 6)); s = .13 * math.sin(t * 16); [g.l('ink', 3, em(b, 6), em(b + z * s, 0)) for z in (-1, 1)]
@obj('colher', 160, 60, 'colher', False, 'coin')
def _(g, t, u): g.o('aco2', (-10, 8, 4, 74, -8, 5)); g.o('aco2', (-44, 12, 22, -34, 12, 20)); g.o((120, 200, 240), (-44, 7, 15, -36, 7, 14), borda=False); [g.f(-54 + k * 8, 3 + 2 * math.sin(t * 4 + k), 2, 'white') for k in range(4)]
# --- máquinas e laboratório ---
@obj('bracos-mec', 210, 170, 'bracos', True, 'ratchet')
def _(g, t, u):
    """quatro braços mecânicos segmentados com garra, saindo de um colete"""
    for s in (-1, 1):
        for n, (h, r) in enumerate(((96, 78), (34, 86))):
            p = [(s * (10 + (r - 10) * q), -62 - (h - 40) * q - 26 * math.sin(q * 3.1 + .3 * math.sin(t * 2 + n + s)) + 5 * math.sin(t * 2.4 + q * 3 + n * 2) * q) for q in np.linspace(0, 1, 9)]; g.l('aco', 9, *p, ink=2); [g.f(x, y, 5.5, 'aco2') for x, y in p[1:]]; [g.f(x, y, 2, 'ink') for x, y in p[1:]]; X, Y = p[-1]; a = .5 + .35 * math.sin(t * 3 + n); [g.l('aco2', 4, (X, Y), (X + s * 13, Y + 13 * z * a), (X + s * 20, Y + 6 * z * a), ink=2) for z in (-1, 0, 1)]; g.f(X, Y, 3, 'verm2')
    g.P('ink', (-20, -84), (20, -84), (15, -40), (-15, -40)); g.b(-11, -76, 22, 14, 'aco'); g.f(0, -69, 4, 'ouro2' if int(t * 4) % 2 else 'verm2')
@obj('polegar-robo', 120, 130, 'polegar', False, 'ratchet')
def _(g, t, u):
    """mão com um segundo polegar de plástico ao lado do mindinho"""
    a = .35 * math.sin(t * 3); g.o('sk2', (0, 22, 25, 0, 40, 21)); [g.o('sk2', (-19 + k * 13, 8, 6.5, -23 + k * 15, -32 - (4, 13, 10, 0)[k], 6)) for k in range(4)]; g.o('sk2', (-22, 30, 8, -46, 6, 7)); g.b(20, 26, 16, 22, 'ink'); X, Y = 30 + 24 * math.cos(-.6 + a), 30 + 24 * math.sin(-.6 + a); g.l('azul2', 12, (30, 32), (X, Y), ink=2); g.l('azul2', 10, (X, Y), (X + 18 * math.cos(-1.4 + a * 2), Y + 18 * math.sin(-1.4 + a * 2)), ink=2); g.f(X, Y, 4, 'ouro2')
@obj('piano', 190, 80, 'piano pianista pianistas', som='holo')
def _(g, t, u):
    g.b(-92, -74, 184, 18, 'ink'); g.b(-92, -56, 184, 14, (70, 44, 36))
    for k in range(13): d = 3 if (int(t * 6) * 5 + k * 3) % 13 < 2 else 0; g.b(-88 + k * 13.5, -42 + d, 13, 36, 'white')
    [g.b(-79 + k * 13.5, -42, 8, 21, 'ink') for k in range(12) if k % 7 not in (2, 6)]; [g.t('♫' if 0 else 'o', -60 + k * 50, -96 - (t * 20 + k * 11) % 24, 'ouro2', 2) for k in range(0)]
@obj('carrinho-rato', 150, 90, 'carrinho carrinhos dirigir', som='engine')
def _(g, t, u):
    """rato dirigindo um carrinho de pote de plástico"""
    y = abs(math.sin(t * 9)); g.o((168, 160, 172), (-4, -46 + y, 17, 12, -42 + y, 13)); g.o((168, 160, 172), (22, -52 + y, 12, 36, -47 + y, 6)); [g.o((236, 170, 180), (x, -66 + y, 8)) for x in (14, 27)]; g.z(27, -53 + y, 3.5, 0); g.f(41, -47 + y, 3, (236, 120, 140)); g.l((236, 170, 180), 3, (-20, -42 + y), (-44, -56 + 5 * math.sin(t * 5)), (-58, -46)); g.P((150, 220, 240), (-34, -36 + y), (48, -36 + y), (40, -12 + y), (-28, -12 + y)); g.l('white', 2, (-26, -31 + y), (36, -31 + y)); g.l('ouro', 3, (34, -36 + y), (42, -50 + y), ink=2); [(g.d(x, -9, 9, 'ink'), g.d(x, -9, 4, 'aco')) for x in (-22, 34)]
@obj('cereal', 90, 90, 'cereal', som='coin')
def _(g, t, u): [g.l(c, 4, *[(x + 6 * math.cos(a), y + 5 * math.sin(a)) for a in np.linspace(0, 6.3, 9)], ink=1) for x, y, c in ((-24, -50, 'verm2'), (-6, -55, 'ouro2'), (12, -51, 'verde'), (26, -48, 'azul2'), (2, -46, 'laranja'))]; g.P('white', (-42, -44), (42, -44), (28, -6), (-28, -6)); g.r(-37, -32, 74, 4, 'azul'); g.b(-20, -6, 40, 6, 'white'); q = (t * .8) % 1; g.l('ouro2', 4, *[(8 + 6 * math.cos(a), -90 + 34 * q + 5 * math.sin(a)) for a in np.linspace(0, 6.3, 9)], ink=1)
@obj('controle', 200, 100, 'controle sala-de-controle painel', som='holo')
def _(g, t, u, cor='ouro2'):
    """mesa de controle da cabeça: alavancas, botões coloridos, telas"""
    g.P((70, 60, 110), (-96, 0), (-82, -48), (82, -48), (96, 0)); g.P((104, 92, 156), (-80, -45), (80, -45), (90, -10), (-90, -10), borda=None); [(g.d(-64 + k * 25, -20, 7, c), g.f(-66 + k * 25, -22, 2, 'white')) for k, c in enumerate(('ouro2', 'azul2', 'verm2', 'verde', 'roxo2'))]; g.b(56, -26, 24, 12, 'ink'); [g.r(58 + j * 4, -16 - 2 - 5 * abs(math.sin(t * 5 + j)), 3, 2 + 5 * abs(math.sin(t * 5 + j)), 'verde') for j in range(5)]
    for x, c in ((-44, 'verm2'), (0, cor), (44, 'azul2')): a = .5 * math.sin(t * 2.2 + x); X = x + 26 * math.sin(a); g.l('aco2', 4, (x, -42), (X, -42 - 28 * math.cos(a)), ink=2); g.d(X, -44 - 28 * math.cos(a), 7, c)
@obj('emocoes', 200, 70, 'emocoes emocao', False, 'coin')
def _(g, t, u, n=5):
    """bolinhas de emoção com cara; n = quantas"""
    C_ = ['ouro2', 'azul2', 'verm2', 'roxo2', 'verde', 'laranja', (240, 150, 190), (120, 220, 220), (190, 200, 90)]; por = 5 if n <= 5 else 9; r = 17 if n <= 5 else 9; m = min(n, int(1 + u * (8 if n > 5 else 6)))
    for k in range(m):
        l, c = divmod(k, por); nl = min(por, n - l * por); x = (c - (nl - 1) / 2) * (r * 2 + 4); y = (l - (n - 1) // por / 2) * (r * 2 + 4) + 2 * math.sin(t * 4 + k); g.d(x, y, r, C_[k % 9]); [g.f(x + s * r * .35, y - r * .15, max(1, r * .16), 'ink') for s in (-1, 1)]; b = (1, -1, -.4, .5, 0)[k % 5]; g.l('ink', 2 if r > 10 else 1, (x - r * .35, y + r * .4 - b * 2), (x, y + r * .4 + b * 2), (x + r * .35, y + r * .4 - b * 2))
@obj('falha', 220, 120, 'falha placas', som='rumble')
def _(g, t, u, anda=1):
    """dois blocos de terra deslizando de lado, com estrada partida, casas e fenda"""
    d = 26 * eout(cl((u - .3) / .8)) * anda; s = 1.5 * math.sin(t * 40) * (u < 1.4) * anda
    for q, y0, x0 in ((-1, -84, -d), (1, -44, d)):
        x0 += s * q; g.P((120, 176, 92), (-84 + x0, y0), (84 + x0, y0), (94 + x0, y0 + 34), (-94 + x0, y0 + 34)); g.P((72, 72, 88), (-12 + x0 - q * 2, y0), (12 + x0 - q * 2, y0), (14 + x0, y0 + 34), (-14 + x0, y0 + 34), borda=None); [g.r(x0 - 1, y0 + 4 + k * 11, 3, 6, 'ouro2') for k in range(3)]; g.b(-62 + x0, y0 - 6, 20, 18, 'branco'); g.P('verm', (-66 + x0, y0 - 6), (-52 + x0, y0 - 18), (-38 + x0, y0 - 6)); g.o((60, 140, 70), (54 + x0, y0 + 4, 9)); g.r(52 + x0, y0 + 11, 4, 7, 'mad')
    g.P((150, 98, 62), (-94 + d, -10), (94 + d, -10), (94 + d, 0), (-94 + d, 0)); [g.l('ouro2', 3, (z * 100, y), (z * 100 + k * 14, y), ink=2) for z, y, k in ((-.6, -96, -1), (.6, -52, 1)) if 0]
@obj('sismografo', 180, 110, 'magnitude sismografo', som='rumble')
def _(g, t, u, forca=1.):
    g.b(-88, -104, 176, 98, 'white'); [g.r(-86, -100 + k * 13, 172, 1, (190, 206, 226)) for k in range(8)]; x1 = -84 + 168 * cl(u / 1.8); X = np.arange(-84, x1, 3); g.l('verm', 2, *[(x, -56 + 40 * forca * math.sin(x * .9) * math.exp(-((x - 6) / 40) ** 2) * (.6 + .4 * math.sin(x * 2.3))) for x in X], (x1, -56)); g.l('aco', 4, (92, -90), (x1, -56), ink=2); g.d(x1, -56, 4, 'verm'); g.b(-92, -8, 184, 8, 'aco0')
@obj('tsunami', 230, 150, 'tsunami', som='splash')
def _(g, t, u): b = 4 * math.sin(t * 3); g.P('azul', (-112, 0), (-112, -50), (-60, -84 + b), (-10, -128 + b), (44, -136 + b), (76, -112 + b), (60, -112 + b), (34, -98 + b), (26, -58), (60, -20), (112, -8), (112, 0)); g.P('azul2', (-100, 0), (-60, -50), (0, -92 + b), (24, -92 + b), (14, -56), (40, -14), (80, 0), borda=None); [g.d(x, y + b, r, 'white') for x, y, r in ((44, -134, 9), (62, -124, 9), (74, -110, 7), (26, -132, 8), (8, -124, 6))]; [g.l('white', 2, (-80 + k * 22, -30 - k * 12), (-62 + k * 22, -40 - k * 12)) for k in range(4)]
@obj('apagador', 60, 120, 'flash caneta', False, 'zap')
def _(g, t, u, dispara=1):
    """bastão prateado que pisca luz vermelha"""
    g.b(-7, -34, 14, 84, 'aco2'); [g.b(-9, y, 18, 5, 'aco0') for y in (0, 26, 44)]; g.b(-6, -48, 12, 14, 'ink'); f = dispara and .8 < u % 2.4 < 1.05; g.d(0, -52, 7, 'verm2'); f and (g.f(0, -52, 46, (255, 180, 170)), g.f(0, -52, 28, 'white')); g.l('white', 2, (-3, -28), (-3, 40))
@obj('aranha', 130, 90, 'aranha tarantula', som='step')
def _(g, t, u):
    c = (92, 66, 58); [g.l(c, 5, (s * 10, -30), (s * (30 + 8 * k), -58 + 10 * k + 2 * math.sin(t * 6 + k * 2 + s)), (s * (42 + 7 * k), -2), ink=2) for s in (-1, 1) for k in range(4)]; g.o(c, (0, -38, 21)); g.o(c, (0, -24, 14)); [g.f(x, y, 3, tm(c, 1)) for x, y in ((-9, -46), (6, -50), (10, -38), (-3, -39))]; [g.z(s * 5, -24, 4, 0) for s in (-1, 1)]; [g.f(s * 11, -27, 2, 'verm2') for s in (-1, 1)]
@obj('hamburguer', 110, 90, 'hamburguer comida', som='thud')
def _(g, t, u, n=1):
    """n = quantos na pilha (até 4)"""
    for k in range(n): y = -k * 24 * (1 if n > 1 else 1); s = 1 if n == 1 else .8; w = 48 * s; g.b(-w, y - 14, 2 * w, 13, 'pao' if 'pao' in K else (222, 152, 74)); g.b(-w - 3, y - 24, 2 * w + 6, 10, (112, 62, 44)); g.P('ouro2', (-w, y - 27), (w, y - 27), (w * .5, y - 17), (w * .1, y - 25), (-w * .4, y - 16)); g.l((110, 200, 80), 4, *[(-w + j * w / 4, y - 28 - 2 * (j % 2)) for j in range(9)], ink=2)
    y -= 28; g.o((226, 156, 78), (-30 * s, y - 8, 15 * s, 30 * s, y - 8, 15 * s), (-14 * s, y - 15, 16 * s, 14 * s, y - 15, 16 * s)); [g.f(x * s, y - 20 + abs(x) * .2, 1.6, 'white') for x in (-24, -10, 4, 18, 28)]
# --- casa ---
@obj('ferro-passar', 110, 90, 'ferro-de-passar', False, 'stamp')
def _(g, t, u, cai=0): y = -70 * (1 - cl(u / .35)) * cai; g.P('aco2', (-46, 24 + y), (52, 24 + y), (30, 0 + y), (-46, 0 + y)); g.P('azul', (-44, 2 + y), (30, 2 + y), (14, -14 + y), (-44, -14 + y)); g.l('azul', 9, (-38, -12 + y), (-34, -32 + y), (8, -32 + y), (18, -14 + y), ink=2); g.f(-20, -6 + y, 4, 'verm2'); [g.l('white', 2, (-30 + k * 22, 34 + y), (-30 + k * 22 + 4 * math.sin(t * 6 + k), 44 + y)) for k in range(4)]
@obj('lata-tinta', 80, 110, 'lata tinta', False, 'stamp')
def _(g, t, u, balanca=1): a = .6 * math.sin(t * 3) * balanca; X, Y = 46 * math.sin(a), -60 + 88 * math.cos(a); g.l('areia', 2, (0, -64), (X, Y - 16), ink=1); g.b(X - 22, Y - 16, 44, 42, 'aco2'); g.r(X - 20, Y - 2, 40, 16, 'verm'); g.e(X, Y - 16, 22, 5, 'verm2'); g.o('verm2', (X - 12, Y - 10, 4, X - 12, Y - 2, 3)); g.l('white', 2, (X - 17, Y - 10), (X - 17, Y + 20))
@obj('arvore-natal', 110, 160, 'natal', som='coin')
def _(g, t, u):
    g.b(-8, -20, 16, 20, 'mad'); [g.P((52, 140, 78), (-w, y), (0, y - 50), (w, y), (w * .5, y - 4), (0, y + 3), (-w * .5, y - 4)) for w, y in ((50, -18), (40, -52), (28, -86))]; [g.d(x, y, 5, ('verm2', 'ouro2', 'azul2', 'roxo2')[(k + int(t * 3)) % 4]) for k, (x, y) in enumerate(((-28, -26), (0, -30), (26, -28), (-18, -58), (14, -62), (-6, -92), (10, -84)))]; g.P('ouro', *[((11 if k % 2 == 0 else 5) * math.sin(k * math.pi / 5), -142 - (11 if k % 2 == 0 else 5) * math.cos(k * math.pi / 5)) for k in range(10)]); [(g.b(x, -16, w, 16, c), g.r(x + w / 2 - 2, -16, 3, 16, 'ouro2')) for x, w, c in ((-52, 24, 'verm'), (28, 28, 'azul'))]
@obj('casa', 190, 150, 'casa', som='thud')
def _(g, t, u): g.b(-74, -92, 148, 92, (190, 92, 72)); [g.l((150, 66, 54), 1, (-72, -84 + k * 10), (72, -84 + k * 10)) for k in range(9)]; g.P((86, 74, 96), (-90, -90), (-58, -136), (58, -136), (90, -90)); g.b(40, -150, 16, 26, (150, 66, 54)); [g.d(48 + 6 * math.sin(t + k), -158 - ((t * 9 + k * 12) % 34), 5 + k, (220, 226, 240)) for k in range(3)]; [(g.b(x, -72, 28, 26, 'ouro2'), g.r(x + 13, -72, 2, 26, 'ink'), g.r(x, -60, 28, 2, 'ink')) for x in (-60, 32)]; g.b(-13, -48, 26, 48, 'verdes' if 0 else (58, 110, 90)); g.f(8, -24, 2, 'ouro2'); g.l((66, 150, 84), 5, (-10, -56), (0, -64), (10, -56), ink=1); [g.f(-86 + k * 13, -92, 3, ('verm2', 'ouro2', 'verde')[(k + int(t * 3)) % 3]) for k in range(14)]
# --- corpo ---
@obj('esqueleto', 90, 170, 'esqueleto ossos osso', som='step')
def _(g, t, u, metal=0):
    c = (176, 192, 216) if metal else (240, 234, 214); b = math.sin(t * 2); L_ = lambda w, *p: g.l(c, w, *p, ink=2); g.o(c, (0, -148 + b, 17), (0, -134 + b, 10, 0, -132 + b, 10)); [g.f(s * 7, -148 + b, 5, 'ink') for s in (-1, 1)]; g.l('ink', 1, (-7, -130 + b), (7, -130 + b)); L_(6, (0, -122), (0, -66)); [L_(4, (-20 + k * 2.4, -110 + k * 11), (0, -114 + k * 11), (20 - k * 2.4, -110 + k * 11)) for k in range(4)]; g.o(c, (-10, -60, 8, 10, -60, 8)); [(L_(5, (s * 24, -114), (s * 32, -84), (s * 34 + 2 * b, -56)), g.o(c, (s * 34 + 2 * b, -50, 5)), L_(6, (s * 11, -56), (s * 14, -28), (s * 13, -4)), g.o(c, (s * 13, -4, 5, s * 21, -3, 4))) for s in (-1, 1)]
    if metal: x = -30 + (t * 50) % 90; g.l('white', 3, (x, -150), (x - 24, -60)); [g.f((j * 37) % 60 - 30, -30 - (j * 53) % 110, 1 + (int(t * 6) + j) % 2, 'white') for j in range(6)]
@obj('garras', 120, 120, 'garras', False, 'whoosh')
def _(g, t, u):
    k = eout(cl((u - .25) / .2)); g.o('sk2', (-6, 40, 26, 8, 40, 26)); [g.o('sk2', (-20 + j * 14, 22, 8)) for j in range(4)]; [(g.P('aco2', (-17 + j * 14, 16), (-9 + j * 14, 16), (-2 + j * 16, 14 - 66 * k)), g.l('white', 1, (-14 + j * 14, 12), (-4 + j * 16, 18 - 60 * k))) for j in range(3)]; g.b(-24, 58, 48, 12, 'ouro')
@obj('medula', 150, 110, 'medula hemacias', False, 'squeak')
def _(g, t, u, tampa=0):
    """osso cortado: por dentro a fábrica de sangue, glóbulos saindo; tampa=1 metal fecha"""
    c = (240, 234, 214) if not tampa else (176, 192, 216); g.o(c, (-58, -14, 17), (-58, 14, 17), (-50, 0, 22, 20, 0, 22)); g.e(24, 0, 9, 22, c); g.e(25, 0, 6, 15, (200, 60, 70) if not tampa else 'aco0')
    [g.o((206, 70, 80), (-44 + k * 14, 4 * math.sin(t * 4 + k), 6), borda=False) for k in range(4) if not tampa]
    for k in range(7): q = (t * .55 + k / 7) % 1; X = 30 + 44 * q; Y = (-1) ** k * (6 + k * 3) * q; tampa or (g.d(X, Y, 7, 'verm'), g.f(X, Y, 3, (150, 30, 44)))
# --- luz e invisível ---
@obj('capa-inv', 110, 150, 'capa invisivel', som='whoosh')
def _(g, t, u, some=1):
    """capa pendurada que fica quadriculada e some"""
    k = cl((u - .5) / 1.) * some; c = (92, 52, 120); w = [3 * math.sin(t * 2 + j) for j in range(5)]
    if k < .95: g.P(c, (-14, -140), (14, -140), (30, -110), (44 + w[0], -4), (24 + w[1], 0), (4 + w[2], -5), (-18 + w[3], 0), (-42 + w[4], -4), (-30, -110)); [g.l(tm(c, 0), 2, (x * .4, -112), (x + w[j], -8)) for j, x in enumerate((-26, -8, 12, 30))]; g.o('ouro', (0, -122, 5)); g.o(c, (0, -134, 13)); g.f(0, -132, 8, 'ink')
    k > 0 and [g.f((j * 47) % 92 - 46, -6 - (j * 31) % 132, 2 + j % 2, 'white') for j in range(int(26 * k)) if (int(t * 6) + j) % 3]
@obj('desvio', 200, 120, 'micro-ondas desvia anel', False, 'holo')
def _(g, t, u, luz=1):
    """ondas contornando um cilindro escondido num anel"""
    for j in range(7):
        y0 = -48 + j * 16; F_ = lambda x: y0 + (1 if y0 >= 0 else -1) * max(0, 36 - abs(y0) * .55) * math.exp(-(x / 34) ** 2) if y0 else 34 * math.exp(-(x / 34) ** 2); g.l((110, 220, 250) if luz else 'verm2', 2, *[(x, F_(x)) for x in range(-96, 97, 12)]); x = -96 + (t * 70 + j * 23) % 192; g.f(x, F_(x), 3, 'white')
    [g.l((206, 120, 62), 2, *[(r * math.cos(a), r * math.sin(a)) for a in np.linspace(0, 6.29, 26)]) for r in (30, 25, 20)]; g.d(0, 0, 13, 'laranja')
@obj('cristal', 130, 90, 'cristal calcita', som='shatter')
def _(g, t, u): g.P((206, 232, 244), (-60, 0), (-30, -60), (30, -60), (60, 0)); g.P((236, 248, 252), (-30, -60), (0, -74), (52, -70), (30, -60)); g.P((160, 200, 226), (30, -60), (52, -70), (78, -12), (60, 0)); g.l('white', 2, (-40, -12), (-20, -50)); g.P('ink', (-18, 0), (0, -12), (18, 0), borda=None); [g.f(x, y, 1 + (int(t * 5) + k) % 3, 'white') for k, (x, y) in enumerate(((-30, -30), (20, -44), (44, -20), (0, -66)))]
@obj('antena', 90, 130, 'radar celular antena', som='holo')
def _(g, t, u): g.l('aco', 5, (-22, 0), (0, -70), (22, 0), ink=2); g.l('aco', 3, (-14, -24), (14, -24), ink=2); g.P('aco2', (-26, -104), (-14, -70), (22, -60), (34, -72)); g.l('ink', 2, (6, -84), (26, -106)); g.d(26, -106, 5, 'verm2'); [g.l((130, 210, 255), 2, *[(26 + r * math.cos(a), -106 + r * math.sin(a)) for a in np.linspace(-1.5, .1, 7)]) for k in range(3) for r in (8 + ((t * 24 + k * 12) % 36),)]
# --- insetos e som ---
@obj('vespa', 120, 90, 'vespa vespas', False, 'zap')
def _(g, t, u):
    y = 4 * math.sin(t * 7); f = math.sin(t * 50); c = (62, 48, 44); [g.o((206, 230, 240), (-4 - k * 8, -14 + y, 5, -22 - k * 16, -42 - 9 * f + y, 9)) for k in (0, 1)]; g.o('ouro', (-34, 8 + y, 13, -16, 2 + y, 10)); [g.l('ink', 4, (-40 + k * 9, -4 + y), (-38 + k * 9, 18 + y)) for k in range(3)]; g.o(c, (4, 0 + y, 13)); g.o('ouro', (28, -4 + y, 12)); g.z(32, -7 + y, 5, 0); [g.l('ink', 2, (32, -14 + y), (44 + k * 6, -28 + k * 5 + y)) for k in (0, 1)]; [g.l('ink', 2, (k * 7, 10 + y), (k * 9 - 4, 24 + y), (k * 9 + 2, 30 + y)) for k in range(3)]; g.l('ink', 3, (-46, 12 + y), (-58, 24 + y))
@obj('lagarta', 170, 70, 'lagarta', som='squeak')
def _(g, t, u, ovos=0, brava=0):
    """lagarta gorda; ovos=1 mostra os ovos por dentro; brava=1 sacode a cabeça"""
    c = (124, 196, 82); [g.o(c, (-66 + k * 17, -16 - 5 * math.sin(t * 5 - k * .9), 15)) for k in range(7)]; [g.l('ink', 3, (-66 + k * 17, -4), (-66 + k * 17, 0)) for k in range(7)]; h = 14 * math.sin(t * 16) * brava; g.o(c, (56 + h, -26, 17)); [g.z(62 + h + k, -30 - k * 2, 5, 0) for k in (0,)]; [g.l('ink', 2, (52 + h + k * 8, -41), (52 + h + k * 11, -52), ink=0) for k in (0, 1)]; brava and g.l('ink', 3, (54 + h, -40), (70 + h, -34)); [g.f(-66 + k * 17, -23 - 5 * math.sin(t * 5 - k * .9), 3, 'ouro2') for k in range(7)]
    ovos and [g.o('white', (-68 + (k * 29) % 104, -20 + (k * 11) % 14 - 5 * math.sin(t * 5), 3.6)) for k in range(16)]
@obj('casulos', 150, 60, 'casulo casulos', som='step')
def _(g, t, u): [(g.o((244, 238, 214), (-60 + k * 15, -10 - (k % 2) * 14, 7, -56 + k * 15, -20 - (k % 2) * 14, 6)), g.l((210, 196, 160), 1, (-65 + k * 15, -14 - (k % 2) * 14), (-51 + k * 15, -16 - (k % 2) * 14))) for k in range(9)]
@obj('mariposa', 150, 100, 'mariposa', False, 'step')
def _(g, t, u):
    f = .55 + .45 * abs(math.sin(t * 9)); c = (206, 184, 146)
    for s in (-1, 1): g.P(c, (s * 6, -14), (s * 66 * f, -44), (s * 70 * f, -12), (s * 40 * f, 8)); g.P((176, 148, 112), (s * 6, 0), (s * 46 * f, 6), (s * 34 * f, 36), (s * 10, 22)); g.d(s * 42 * f, -22, 7 * f + 1, (126, 92, 74)); g.l((236, 222, 190), 2, (s * 10, -14), (s * 58 * f, -34)); g.l(c, 3, (s * 4, -34), (s * 16, -50), (s * 26, -52), ink=2)
    g.o((150, 116, 88), (0, -14, 9, 0, 22, 6)); g.o((176, 148, 112), (0, -28, 9)); [g.f(s * 4, -30, 3, 'ink') for s in (-1, 1)]
@obj('orelha', 90, 120, 'ouvido ouvir orelha', False, 'holo')
def _(g, t, u): g.o('sk2', (0, -22, 30, 0, -10, 28), (-4, 10, 20, -8, 32, 13)); g.l((206, 130, 100), 5, (14, -4), (18, -24), (4, -38), (-12, -30), (-14, -12), ink=0); g.l((206, 130, 100), 4, (-2, -16), (6, -4), (-4, 8), ink=0); [g.l((130, 210, 255), 3, *[(54 + r * math.cos(a), -10 + r * math.sin(a)) for a in np.linspace(2.4, 3.9, 7)]) for k in range(3) for r in (30 - ((t * 20 + k * 10) % 30),)]
@obj('coelho', 100, 150, 'coelho pelucia', False, 'squeak')
def _(g, t, u, gira=0):
    """coelho de pelúcia remendado; gira=1 rodopia pela orelha"""
    a = t * 14 if gira else .12 * math.sin(t * 3); c = (110, 150, 214); R = lambda x, y: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)); o = lambda *q: g.o(c, *[(*R(x, y), r, *R(z, w), s) for x, y, r, z, w, s in q])
    if gira: [g.l('white', 2, *[(r * math.cos(b), r * math.sin(b)) for b in np.linspace(a + 1.2 + j, a + 1.9 + j, 6)]) for j, r in ((0, 60), (2.4, 66), (4.2, 56))]
    y0 = 14 if not gira else 40; o((-9, y0 - 44, 7, -13, y0 - 74, 6), (9, y0 - 44, 7, 15, y0 - 74, 6)); o((0, y0 - 26, 20, 0, y0 - 24, 20)); o((0, y0 + 14, 18, 0, y0 + 22, 20)); o((-16, y0 + 4, 7, -30, y0 + 14, 6), (16, y0 + 4, 7, 30, y0 + 14, 6)); o((-10, y0 + 36, 8, -14, y0 + 46, 9), (10, y0 + 36, 8, 14, y0 + 46, 9)); [g.f(*R(s * 7, y0 - 28), 3, 'ink') for s in (-1, 1)]; g.P('white', R(-5, y0 - 16), R(5, y0 - 16), R(4, y0 - 7), R(-4, y0 - 7)); g.f(*R(0, y0 - 20), 3, (240, 150, 170)); g.P((236, 200, 110), R(4, y0 + 10), R(14, y0 + 8), R(16, y0 + 18), R(5, y0 + 20)); g.l('ink', 1, R(2, y0 + 14), R(18, y0 + 13))
@obj('luva-boxe', 100, 90, 'boxe boxeador', False, 'stamp')
def _(g, t, u, bate=1): x = 14 * max(0, math.sin(t * 6)) * bate; g.o('verm', (6 + x, -6, 28, 20 + x, 2, 25)); g.o('verm', (-4 + x, 16, 12, 14 + x, 22, 11)); g.b(-44 + x, -16, 24, 36, 'white'); g.r(-40 + x, -4, 16, 5, 'verm'); g.l((250, 160, 150), 4, (6 + x, -26), (24 + x, -24)); x > 10 and [g.l('ouro2', 3, (56 + x, y), (68 + x, y * 1.4), ink=2) for y in (-26, 0, 24)]
@obj('axolote', 170, 80, 'axolote salamandra', False, 'bubble')
def _(g, t, u, cresce=0):
    """axolote rosa; cresce=1 a pata nasce de novo"""
    c = (244, 170, 186); y = 3 * math.sin(t * 2); w = 6 * math.sin(t * 4); g.P((250, 200, 208), (-30, -12 + y), (-84, -18 + w + y), (-84, 12 + w + y), (-30, 14 + y)); g.o(c, (-78, -2 + w + y, 5, -36, 2 + y, 14), (-36, 2 + y, 14, 22, 2 + y, 18)); g.o(c, (46, 0 + y, 24, 54, 2 + y, 22)); [g.l((214, 76, 112), 5, (36, -12 + y), (22 + k * 7, -38 + k * 3 + y + 2 * math.sin(t * 5 + k)), ink=2) for k in range(3)]; [g.f(x, -4 + y, 4, 'ink') for x in (46, 66)]; g.l('ink', 2, (48, 8 + y), (57, 12 + y), (66, 8 + y)); g.l(c, 7, (-30, 14 + y), (-38, 30 + y), ink=2)
    k = cl(u / 2.2) if cresce else 1; X, Y = 14 + 6 * k, 16 + 18 * k; g.l(c, 7, (14, 14 + y), (X, Y + y), ink=2); k > .85 and [g.l(c, 3, (X, Y + y), (X + j * 5, Y + 7 + y), ink=1) for j in (-1, 0, 1)]; cresce and k < 1 and g.l('ouro2', 2, *[(X + 14 * math.cos(a), Y + y + 14 * math.sin(a)) for a in np.linspace(0, 6.3, 12)])
@obj('espada-sol', 60, 180, 'nichirin espada lamina', False, 'whoosh')
def _(g, t, u):
    """lâmina que guarda sol: brasa correndo pelo fio, chamas"""
    P_ = [(8 * math.sin(q * 1.2), 40 - 112 * q) for q in np.linspace(0, 1, 9)]; [g.f(x + 8 * math.sin(t * 9 + k), y - 6, 7 + 2 * math.sin(t * 11 + k), ('laranja', 'ouro2')[k % 2]) for k, (x, y) in enumerate(P_)]; g.l('ink', 11, *P_); g.l((255, 236, 180), 7, *P_); g.l((255, 120, 60), 3, *[(x + 2, y) for x, y in P_]); q = (t * .9) % 1; g.f(8 * math.sin(q * 1.2), 40 - 112 * q, 5, 'white'); g.b(-15, 38, 30, 7, 'ouro'); g.b(-5, 45, 10, 38, 'verm'); [g.l('ink', 2, (-5, 50 + k * 8), (5, 54 + k * 8)) for k in range(4)]
@obj('oni', 110, 150, 'demonio oni', som='rumble')
def _(g, t, u, queima=0):
    """demônio original: chifres, quimono rasgado; queima=1 vira cinza no sol"""
    c = (120, 150, 176); b = 2 * math.sin(t * 3); d = cl((u - .4) / 1.6) * queima; g.P((86, 44, 78), (-30, -76 + b), (30, -76 + b), (42, 0), (20, -5), (0, 0), (-20, -5), (-42, 0)); g.P((226, 210, 190), (-8, -78 + b), (8, -78 + b), (2, -34), (-2, -34)); g.b(-26, -40, 52, 9, 'ouro'); [g.o(c, (s * 32, -70 + b, 9, s * 46, -44 + b + 3 * math.sin(t * 5 + s), 7)) for s in (-1, 1)]; [g.P('white', (s * 42, -40 + b), (s * 50, -40 + b), (s * 48, -28 + b)) for s in (-1, 1)]; g.o(c, (0, -100 + b, 22)); [g.P((240, 226, 190), (s * 8, -116 + b), (s * 18, -112 + b), (s * 20, -138 + b)) for s in (-1, 1)]; g.P('ink', (-22, -104 + b), (-16, -122 + b), (0, -116 + b), (16, -122 + b), (22, -104 + b), (0, -108 + b)); [(g.f(s * 9, -98 + b, 4.5, 'ouro2'), g.r(s * 9 - 1, -102 + b, 2, 8, 'ink')) for s in (-1, 1)]; g.l('ink', 2, (-8, -87 + b), (8, -87 + b)); [g.P('white', (s * 5 - 2, -87 + b), (s * 5 + 2, -87 + b), (s * 5, -81 + b)) for s in (-1, 1)]
    d and [g.f((j * 41) % 84 - 42 + 6 * math.sin(t * 5 + j), -(j * 29) % 130 - 6 - 14 * ((t + j * .3) % 1), 3 + j % 5, ('laranja', 'ouro2', (90, 84, 96), (60, 56, 68))[j % 4]) for j in range(int(60 * d))]
@obj('lampada-uv', 150, 70, 'ultravioleta uv', False, 'zap')
def _(g, t, u): g.b(-66, -24, 132, 16, 'aco0'); g.o((190, 140, 255), (-54, -2, 7, 54, -2, 7)); g.l('white', 2, (-50, -4), (50, -4)); [g.l((160, 110, 240), 3, (x, 10), (x * 1.15, 26 + 6 * math.sin(t * 8 + x))) for x in range(-48, 49, 16)]
# ================= onda 2: peças de apoio =================
@obj('vapor2', 1, 1, fixo=True, som='whoosh')
def _(g, t, u, X=118, Y=200):
    for k in range(9): q = (t * .6 + k / 9) % 1; ep.disc(g.i, X - 40 + (k * 31) % 80 + 8 * math.sin(t * 3 + k), Y + 10 - 48 * q, 4 + 9 * q, (232, 240, 248))
@obj('arvore-neve', 230, 160, som='shatter')
def _(g, t, u):
    for x, h in ((-80, 120), (-30, 150), (34, 138), (84, 112)):
        b = 3 * math.sin(t * 20 + x) * (u < 1); g.b(x - 5, -26, 10, 26, 'mad'); [(g.P((44, 110, 84), (x - w + b, y), (x + b, y - h * .36), (x + w + b, y)), g.P('white', (x - w * .5 + b, y - h * .18), (x + b, y - h * .36), (x + w * .5 + b, y - h * .18), (x + w * .15 + b, y - h * .2), (x - w * .1 + b, y - h * .13), borda=None)) for w, y in ((30, -20), (24, -20 - h * .26), (17, -20 - h * .52))]
    [g.d(-100 + k * 25, 4, 15, 'white') for k in range(9)]
@obj('ovo-macio', 190, 110, som='squeak')
def _(g, t, u):
    """ovo caindo no travesseiro e ovo caindo no chão duro"""
    y = -34 - 60 * abs(math.cos(t * 3)) * math.exp(-.0 * u) if u < 1.2 else -34; g.o('white', (-74, -14, 14, -24, -14, 14)); g.l((190, 206, 230), 2, (-70, -8), (-28, -8)); g.o((250, 226, 190), (-49, y - 6, 11, -49, y, 14)); g.f(-54, y - 10, 3, 'white'); g.b(16, -8, 76, 8, 'aco0')
    if u < .5: g.o((250, 226, 190), (54, -100 + 160 * u, 11, 54, -94 + 160 * u, 14))
    else: g.e(54, -10, 32, 6, 'white'); g.d(56, -13, 9, 'ouro'); [g.P((250, 226, 190), (54 + s * 16, -10), (54 + s * 34, -14), (54 + s * 30, -30), (54 + s * 22, -20)) for s in (-1, 1)]
@obj('vaca', 170, 110, 'vaca', som='step')
def _(g, t, u):
    b = math.sin(t * 2); [g.b(x, -34, 11, 34, 'branco') for x in (-46, -28, 14, 32)]; [g.r(x, -6, 11, 6, 'ink') for x in (-46, -28, 14, 32)]; g.o('branco', (-34, -56 + b, 26, 26, -56 + b, 26)); [g.f(x, y + b, r, 'ink') for x, y, r in ((-34, -64, 11), (-26, -58, 9), (8, -48, 10), (20, -68, 8))]; g.o('branco', (52, -78 + b, 16, 58, -70 + b, 13)); g.o((240, 170, 180), (64, -62 + b, 10)); [g.f(x, -62 + b, 2, 'ink') for x in (61, 67)]; g.l('ink', 2, (50, -80 + b), (58, -80 + b)); [g.P((226, 210, 180), (44 + k * 14, -92 + b), (42 + k * 18, -104 + b), (50 + k * 14, -94 + b)) for k in (0, 1)]; g.l('branco', 4, (-58, -62), (-72, -40 + 6 * math.sin(t * 3)), ink=2)
@obj('balde-sangue', 200, 100, som='splash')
def _(g, t, u):
    for k in range(4): x = -72 + k * 48; g.P('aco2', (x - 20, -46), (x + 20, -46), (x + 15, 0), (x - 15, 0)); g.e(x, -46, 20, 6, 'verm'); g.l('aco', 2, (x - 20, -46), (x, -66), (x + 20, -46), ink=0); g.t('10L', x, -26, 'ink', 1)
@obj('sangue-corpo', 150, 160, som='splash')
def _(g, t, u):
    """pessoa transparente enchendo de vermelho e 5 garrafas ao lado"""
    k = eout(cl(u / 1.2)); c = (196, 222, 240); F_ = lambda cor: (g.o(cor, (-40, -136, 14)), g.o(cor, (-40, -108, 15, -40, -74, 14)), [g.o(cor, (-40 + s * 16, -112, 6, -40 + s * 22, -74, 5)) for s in (-1, 1)], [g.o(cor, (-40 + s * 7, -62, 8, -40 + s * 9, -8, 7)) for s in (-1, 1)]); F_('verm' if k > .95 else c); k <= .95 and g.r(-60, -10 - 20 * k, 40, 2, 'verm')
    for j in range(5): x = 14 + (j % 3) * 22; y = -4 - (j // 3) * 66; u > .3 + j * .2 and (g.b(x - 8, y - 42, 16, 42, 'verm'), g.b(x - 4, y - 54, 8, 11, 'branco'), g.r(x - 7, y - 28, 14, 12, 'white'), g.t('1L', x, y - 26, 'ink', 1))
@obj('baleia', 220, 130, 'baleia', False, 'rumble')
def _(g, t, u):
    b = 3 * math.sin(t * 1.6); c = (84, 104, 140); w = 9 * math.sin(t * 2.4); g.P(c, (60, -8 + b), (98, -34 + w + b), (108, -26 + w + b), (94, -6 + b), (108, 12 + w + b), (98, 18 + w + b), (62, 10 + b)); g.o(c, (-62, -8 + b, 34, 10, -4 + b, 28), (10, -4 + b, 28, 72, 0 + b, 10)); g.P(c, (-98, -26 + b), (-60, -42 + b), (-60, 16 + b), (-98, 4 + b)); g.o((150, 170, 200), (-70, 16 + b, 8, -10, 20 + b, 8), borda=False); g.l('ink', 2, (-98, 8 + b), (-60, 12 + b), (-44, 6 + b)); [g.P('white', (-92 + k * 9, 9 + b), (-86 + k * 9, 9 + b), (-89 + k * 9, 16 + b)) for k in range(4)]; g.z(-34, -4 + b, 5, 0); [g.l(tm(c, 1), 2, (x, y + b), (x + 14, y + 4 + b)) for x, y in ((-60, -26), (-30, -24), (4, -16))]; g.P(c, (-20, 16 + b), (0, 16 + b), (6, 38 + b + w * .4))
@obj('elastico-puxa', 200, 80, som='ratchet')
def _(g, t, u):
    """chiclete esticado entre duas mãos"""
    d = 20 + 60 * eout(cl(u / 1.2)); y = -36; g.o((250, 140, 180), *[(-d + 2 * d * q / 8, y + 5 * math.sin(q / 8 * 3.14), 13 - 9 * math.sin(q / 8 * 3.14) * d / 80, -d + 2 * d * (q + 1) / 8, y + 5 * math.sin((q + 1) / 8 * 3.14), 13 - 9 * math.sin((q + 1) / 8 * 3.14) * d / 80) for q in range(8)]); [(g.o('sk2', (s * (d + 10), y, 13)), [g.o('sk2', (s * (d + 2), y - 9 + k * 8, 5)) for k in range(3)], g.b(s * (d + 24) - 8, y - 10, 16, 20, 'laranja')) for s in (-1, 1)]
@obj('escada-ruim', 190, 130, som='thud')
def _(g, t, u):
    """degrau enorme: a gravidade muda de repente"""
    g.b(-92, -100, 88, 100, 'aco'); g.b(-4, -12, 96, 12, 'aco0'); q = min(1, (u % 2.2) / 1.2); x = -60 + 90 * q; y = -112 if x < -2 else -112 + 90 * min(1, (x + 2) / 24) ** 2; g.d(x, y, 12, 'laranja'); g.z(x + 3, y - 2, 4, 0); g.l('verm2', 3, (18, -96), (18, -40), ink=2); g.P('verm2', (8, -44), (28, -44), (18, -26)); g.f(74, -26, 13, 'breu')
@obj('rampa-boa', 210, 110, som='whoosh')
def _(g, t, u): g.P('verde', (-100, -84), (100, -10), (100, 0), (-100, 0)); q = (u % 3) / 3; x = -90 + 160 * q; y = -84 + (x + 100) * .37 - 12; g.d(x, y, 12, 'laranja'); g.z(x + 3, y - 2, 4, 0); g.f(92, -26, 14, 'breu'); [g.l('white', 2, (-80 + k * 40, -62 + k * 15), (-66 + k * 40, -57 + k * 15)) for k in range(4)]
@obj('maquina-lavar', 100, 120, 'maquina-de-lavar', som='rumble')
def _(g, t, u):
    b = math.sin(t * 34); g.b(-44 + b, -112, 88, 112, 'branco'); g.b(-40 + b, -108, 80, 18, 'aco2'); [g.d(-28 + k * 16 + b, -99, 5, c) for k, c in enumerate(('azul2', 'ouro2', 'verde'))]; g.d(b, -46, 34, 'aco'); g.f(b, -46, 27, 'breu')
    for r, c in ((24, (180, 70, 30)), (18, 'laranja'), (12, (255, 226, 150))): g.l(c, 3, *[(b + r * math.cos(t * 5 + a), -46 + r * math.sin(t * 5 + a)) for a in np.linspace(0, 3.6, 10)])
    a = t * 5 + 1; g.o('verm2', (b + 15 * math.cos(a), -46 + 15 * math.sin(a), 5)); g.f(b, -46, 7, 'breu')
@obj('caixa-rato', 150, 110, som='squeak')
def _(g, t, u): y = -52 - 16 * abs(math.sin(t * 1.6)); g.o((168, 160, 172), (0, y, 20)); [g.o((236, 170, 180), (s * 17, y - 18, 10)) for s in (-1, 1)]; [g.z(s * 7, y - 4, 4, 0) for s in (-1, 1)]; g.f(0, y + 5, 3, (236, 120, 140)); g.b(-58, -52, 116, 52, 'pao' if 'pao' in K else (206, 154, 96)); g.P((226, 176, 116), (-58, -52), (-74, -70), (-32, -66), (-20, -52)); g.P((226, 176, 116), (58, -52), (74, -70), (32, -66), (20, -52)); g.r(-6, -52, 12, 52, (180, 130, 80))
@obj('pratos-ordem', 210, 80, som='coin')
def _(g, t, u):
    for k, c in enumerate(('verm2', 'ouro2', 'verde')):
        x = -68 + k * 68
        if u > k * .35: g.e(x, -10, 28, 8, 'white'); g.o(c, (x - 8, -18, 10, x + 8, -18, 10), (x, -26, 9)); g.t(str(k + 1), x, -58, 'white', 2); k < 2 and (g.l('white', 3, (x + 28, -22), (x + 40, -22), ink=2))
@obj('queijo', 140, 90, 'queijo', som='squeak')
def _(g, t, u): g.P('ouro2', (-62, -34), (50, -76), (66, -34)); g.P('ouro', (-62, -34), (66, -34), (66, 0), (-62, 0)); [g.d(x, y, r, (214, 150, 40)) for x, y, r in ((-34, -16, 8), (6, -20, 10), (42, -12, 7), (20, -48, 7), (-14, -8, 4))]; g.l('white', 2, (-48, -38), (40, -70))
@obj('bolinhas-mem', 210, 130, 'lembranca memorias', som='coin')
def _(g, t, u):
    """prateleira de bolinhas de memória; uma sai, brilha e volta"""
    [g.b(-100, y, 200, 6, 'mad') for y in (-84, -40, 4 - 8)]; C_ = ['ouro2', 'azul2', 'verm2', 'roxo2', 'verde']; q = .5 - .5 * math.cos(t * 1.8)
    for r in range(3):
        for k in range(8):
            x, y = -84 + k * 24, (-94, -50, -14)[r]; s = (r, k) == (1, 4); y -= 22 * q * s; s and g.f(x, y, 17, (255, 244, 200)); g.d(x, y, 10 + 2 * s, C_[(r * 3 + k * 2) % 5]); g.f(x - 3, y - 4, 2, 'white')
@obj('armario', 100, 150, 'armario', som='rumble')
def _(g, t, u, solta=0): b = 2 * math.sin(t * 30) * (solta == 0) + 26 * eout(cl(u / .3)) * solta; g.b(-44 + b, -140, 88, 136, 'mad'); g.b(-38 + b, -132, 36, 118, 'mad2'); g.b(2 + b, -132, 36, 118, 'mad2'); [g.d(s * 6 + b, -72, 3, 'ouro') for s in (-1, 1)]; [g.b(x + b, -5, 10, 5, 'mad0') for x in (-40, 30)]; solta and [g.l('white', 2, (-60 - k * 8, -110 + k * 34), (-46 - k * 2, -110 + k * 34)) for k in range(3)]
@obj('banheira', 190, 100, 'banheira', som='splash')
def _(g, t, u, mao=0):
    h = 16 * abs(math.sin(t * 3)) * mao; g.P('azul2', (-80, -52), *[(x, -52 - h * math.exp(-(x / 26) ** 2) + 2 * math.sin(t * 5 + x * .1)) for x in range(-72, 73, 12)], (80, -52), (70, -30), (-70, -30)); g.P('branco', (-90, -46), (90, -46), (72, -6), (-72, -6)); [g.o('ouro', (x, -4, 5)) for x in (-60, 60)]; g.l('aco', 5, (84, -46), (84, -82), (66, -82), (66, -74), ink=2); g.o('ouro2', (-40, -64 - h * .4, 10, -34, -62 - h * .4, 9), (-46, -76 - h * .4, 7)); g.f(-48, -78 - h * .4, 2, 'ink'); mao and g.l('white', 3, (0, -22), (0, -40), ink=2)
@obj('estante', 120, 150, 'estante', som='thud')
def _(g, t, u):
    a = -.32 * eout(cl((u - .4) / .4)); R = lambda x, y: (-50 + (x + 50) * math.cos(a) - y * math.sin(a), (x + 50) * math.sin(a) + y * math.cos(a)); Q_ = lambda c, x, y, w, h: g.P(c, R(x, y), R(x + w, y), R(x + w, y + h), R(x, y + h)); Q_('mad', -50, -140, 96, 140); [Q_('mad0', -44, y, 84, 34) for y in (-134, -92, -50)]; [Q_(('verm', 'azul', 'verde', 'ouro', 'roxo')[(k + r) % 5], -40 + k * 14, y + 8, 10, 26) for r, y in enumerate((-134, -92, -50)) for k in range(5) if u < .5 or (k + r) % 2]; u > .5 and [g.P(('verm', 'azul', 'ouro')[k], (-66 - k * 14, -20 + (t * 90 + k * 30) % 20), (-52 - k * 14, -26 + (t * 90 + k * 30) % 20), (-48 - k * 14, -10), (-62 - k * 14, -4)) for k in range(3)]
@obj('mesa-abrigo', 200, 130, som='rumble')
def _(g, t, u):
    """mesa firme com alguém agachado embaixo segurando a perna; coisas caindo em cima"""
    b = 1.5 * math.sin(t * 36); g.b(-88 + b, -92, 176, 12, 'mad'); [g.b(x + b, -80, 11, 80, 'mad2') for x in (-78, 67)]; g.o('laranja', (-10 + b, -26, 20, 14 + b, -18, 17)); g.o('sk2', (26 + b, -46, 15)); [g.z(26 + s * 5 + b, -48, 4, 0) for s in (-1, 1)]; g.l('sk2', 7, (22 + b, -24), (66 + b, -42), ink=2); g.o('ink', (-26 + b, -6, 7, 26 + b, -6, 7)); [g.b(-60 + k * 44, -104 - 34 * abs(math.sin(t * 4 + k * 1.3)), 16, 10, c) for k, c in enumerate(('verm', 'azul', 'ouro'))]
@obj('comprimido', 120, 70, 'comprimido remedio', False, 'coin')
def _(g, t, u): a = .3 * math.sin(t * 2); c, s = math.cos(a), math.sin(a); g.o('verm', (-28 * c, -28 * s, 19, 0, 0, 19)); g.o('white', (4 * c, 4 * s, 19, 30 * c, 30 * s, 19)); g.l((255, 170, 170), 4, (-32 * c - 2, -32 * s - 9), (-6, -10)); [g.f(-46 + k * 24, 30 + 3 * math.sin(t * 4 + k), 2, 'white') for k in range(5)]
@obj('pilha-hamb', 210, 150, som='coin')
def _(g, t, u):
    """montanha de hambúrgueres"""
    n = 0
    for r in range(5):
        for k in range(6 - r):
            n += 1
            if n * .05 > u: continue
            x, y = -88 + r * 17 + k * 35, -8 - r * 27; g.b(x - 15, y - 2, 30, 7, (222, 152, 74)); g.b(x - 16, y - 7, 32, 5, (112, 62, 44)); g.l((110, 200, 80), 3, (x - 15, y - 9), (x + 15, y - 9), ink=1); g.o((226, 156, 78), (x - 8, y - 14, 7, x + 8, y - 14, 7)); g.f(x - 4, y - 18, 1, 'white'); g.f(x + 5, y - 17, 1, 'white')
@obj('gas-plasma', 160, 160, som='zap')
def _(g, t, u):
    """silhueta que vira nuvem brilhante"""
    k = cl((u - .4) / 1.2); g.o((255, 220, 150), (0, -138, 14), (0, -112, 15, 0, -74, 14), *[(s * 17, -112, 6, s * 24, -74, 5) for s in (-1, 1)], *[(s * 7, -62, 8, s * 9, -10, 7) for s in (-1, 1)]) if k < .6 else 0
    for j in range(int(20 + 40 * k)): a = j * 2.4 + t; r = (10 + (j * 17) % 58) * (.4 + k); g.f(r * .9 * math.cos(a), -80 + r * 1.1 * math.sin(a), 3 + j % 5, ((200, 150, 255), 'white', (255, 170, 230), (150, 200, 255))[j % 4])
@obj('triangulo', 110, 100, som='holo')
def _(g, t, u): g.P('laranja', (0, -92), (48, -8), (-48, -8)); g.P('ink', (0, -62), (26, -20), (-26, -20)); g.o('ouro2', (0, -36, 9, 0, -30, 11)); g.f(0, -28, 6, 'white')
@obj('estadinho', 200, 110, 'estadinho', som='holo')
def _(g, t, u): g.e(0, -40, 96, 36, 'aco'); g.e(0, -44, 84, 28, 'verm'); g.e(0, -42, 66, 19, (96, 190, 92)); g.e(0, -42, 14, 6, (120, 210, 116)); g.l('white', 1, (0, -60), (0, -24)); [(g.l('aco2', 3, (x, -40), (x, -92), ink=2), g.b(x - 12, -102, 24, 12, 'ouro2')) for x in (-84, 84)]; [g.f(80 * math.cos(k * .39), -45 + 25 * math.sin(k * .39) - 2 * abs(math.sin(t * 6 + k)), 2, ('white', 'ouro2', 'azul2')[k % 3]) for k in range(16)]
@obj('mola-solta', 110, 150, som='ratchet')
def _(g, t, u):
    k = eout(cl((u - 1.) / .25)); h = 34 + 80 * k; g.l('aco2', 5, *[(28 * math.sin(q * 1.2), -10 - h * q / 26) for q in range(27)], ink=2); g.b(-40, -8, 80, 8, 'aco0'); y = -16 - h; g.b(-42, y - 10, 84, 10, 'aco0'); k < .1 and (g.b(-26, y - 40, 52, 30, 'verm'), g.t('PESO', 0, y - 28, 'white', 1))
@obj('janela-sol', 170, 150, 'janela', som='holo')
def _(g, t, u): g.b(-62, -140, 104, 104, 'mad'); g.r(-56, -134, 92, 92, (150, 214, 250)); g.f(-22, -104, 16, 'ouro2'); g.r(-12, -134, 4, 92, 'mad'); g.r(-56, -90, 92, 4, 'mad'); [g.P((255, 236, 150), (-40 + k * 26, -40), (-24 + k * 26, -40), (30 + k * 26 + 2 * math.sin(t * 2), 0), (8 + k * 26, 0), borda=None) for k in range(3)]; [g.P('roxo', (x, -146), (x + s * 26, -146), (x + s * 14 + math.sin(t * 2), -34), (x, -34)) for x, s in ((-66, 1), (46, -1))]
def _estrela(g, x, y, r, c, a=0): g.P(c, *[((r if k % 2 == 0 else r * .45) * math.sin(k * math.pi / 5 + a) + x, y - (r if k % 2 == 0 else r * .45) * math.cos(k * math.pi / 5 + a)) for k in range(10)])
@obj('plaquinha', 130, 130, som='holo')
def _(g, t, u): f = .5 + .5 * math.sin(t * 2); g.f(0, -62, 52 + 6 * f, (70, 150, 100)); _estrela(g, 0, -62, 46, (170, 255, 160)); _estrela(g, 0, -62, 28, (226, 255, 210)); [g.f(44 * math.cos(k + t), -62 + 44 * math.sin(k + t), 2, 'white') for k in range(6)]
@obj('estrelinhas', 220, 150, fixo=True, som='holo')
def _(g, t, u): g.i[140:GROUND] = (g.i[140:GROUND] * .4).astype(np.uint8); [_estrela(G(g.i, 26 + (k * 53) % 196, 176 + (k * 37) % 110, 1.), 0, 0, 8 + (k * 5) % 8 + math.sin(t * 3 + k), (170, 255, 160), .2 * k) for k in range(13)]; [ep.disc(g.i, 14 + (k * 71) % 212, 170 + (k * 29) % 140, 1, (200, 255, 190)) for k in range(20)]
@obj('pimentao', 100, 130, som='squeak')
def _(g, t, u): b = 2 * math.sin(t * 5); g.o('verm', (-16, -64 + b, 24, -10, -24, 20), (16, -64 + b, 24, 10, -24, 20), (0, -66 + b, 24, 0, -20, 19)); g.l((56, 140, 70), 9, (0, -86 + b), (4, -106 + b), (14, -112 + b), ink=2); g.o((70, 160, 80), (-12, -84 + b, 7, 12, -84 + b, 7)); [g.z(s * 12, -56 + b, 6, 0) for s in (-1, 1)]; g.l('ink', 2, (-10, -34 + b), (0, -39 + b), (10, -34 + b)); g.l((255, 190, 180), 4, (-30, -70 + b), (-28, -48 + b)); [g.l('white', 2, (-40 + k * 40, -100 - 6 * math.sin(t * 6 + k)), (-38 + k * 40, -114 - 6 * math.sin(t * 6 + k))) for k in (0, 2)]
@obj('chapeu-fogo', 120, 150, som='whoosh')
def _(g, t, u): [g.P(c, (-w + 5 * math.sin(t * 11), -74), (-w * .5, -100 - h * .4), (-w * .2 + 6 * math.sin(t * 13), -96 - h), (w * .3, -96 - h * .5), (w * .6 + 5 * math.sin(t * 9), -92 - h * .8), (w, -74)) for w, h, c in ((40, 44, 'verm2'), (30, 32, 'laranja'), (18, 18, 'ouro2'))]; g.o('ink', (-26, -70, 13, 26, -70, 13)); g.o((60, 54, 70), (-24, -58, 8, 24, -58, 8)); g.o('sk2', (0, -34, 25)); [g.z(s * 9, -38, 6, 0) for s in (-1, 1)]; g.o('ink', (0, -20, 7)); [g.l('ink', 3, (-14, -48), (-5, -46)), g.l('ink', 3, (14, -48), (5, -46))]
@obj('osso-queima', 200, 110, som='shatter')
def _(g, t, u):
    """camadas: cabelo, pele, osso; o fogo desce"""
    for k, (c, tx) in enumerate((('mad0', 'CABELO'), ('sk2', 'PELE'), ((240, 234, 214), 'OSSO'))): g.b(-92, -96 + k * 32, 184, 32, c); g.t(tx, -50, -86 + k * 32, 'ink' if k else 'white', 1)
    d = 78 * eout(cl(u / 1.8)); g.P((40, 30, 36), (10, -98), (84, -98), (62, -96 + d), (34, -96 + d), borda=None); [g.P(c, (48 - w, -96 + d), (48 + 5 * math.sin(t * 12 + w), -96 + d - h), (48 + w, -96 + d)) for w, h, c in ((22, 46, 'verm2'), (15, 32, 'laranja'), (8, 18, 'ouro2'))]
@obj('tinta-cara', 1, 1, fixo=True, som='splash')
def _(g, t, u): [ep.disc(g.i, 118 + 62 * math.cos(k * 1.3), 196 + 44 * math.sin(k * 1.3), 5 + k % 6, K['verm']) for k in range(9)]; [rect(g.i, 118 + 62 * math.cos(k * 1.3) - 2, 196 + 44 * math.sin(k * 1.3), 4, 10 + 26 * cl(u) * ((k * 7) % 5) / 5, K['verm']) for k in range(9)]
@obj('osso-vivo', 200, 80, '', False, 'ratchet')
def _(g, t, u):
    """osso rachado que se remenda com operários"""
    k = cl((u - .5) / 1.4); c = (240, 234, 214); [g.o(c, (s * 74, -13, 15), (s * 74, 13, 15)) for s in (-1, 1)]; g.o(c, (-66, 0, 15, 66, 0, 15)); d = 12 * (1 - k); d > 1 and g.l('ink', max(1, 5 * (1 - k)), (0, -15), (5, -5), (-4, 4), (3, 15)); k > .1 and [g.o((250, 210, 130), (x, 0, 7 * k + 1), borda=False) for x in (-6, 6)]
    for s in (-1, 1): x = s * 32; b = 4 * abs(math.sin(t * 8 + s)); g.o('ouro', (x, -34, 7)); g.o('sk2', (x, -29, 5)); g.o('azul', (x, -20, 6)); g.l('aco', 3, (x - s * 6, -22), (x - s * 16, -28 + b), ink=2)
@obj('raio-x', 150, 150, 'raio-x', som='holo')
def _(g, t, u): g.b(-70, -146, 140, 140, 'aco0'); g.r(-63, -139, 126, 126, (18, 40, 62)); c = (196, 226, 240); g.l(c, 15, (-6, -134), (0, -74), ink=0); g.o(c, (2, -72, 14, -2, -62, 13), borda=False); g.l(c, 11, (0, -54), (-4, -16), ink=0); g.l(c, 6, (16, -54), (18, -16), ink=0); g.l('white', 7, (-9, -122), (-1, -80), ink=0); [g.l('white', 3, (-18 + k * 3, -118 + k * 13), (8 + k * 2, -122 + k * 13), ink=0) for k in range(4)]; g.r(-63, -139 + (t * 40) % 124, 126, 2, (120, 240, 220))
@obj('detector', 120, 170, 'aeroporto', som='boing')
def _(g, t, u): f = int(t * 6) % 2; [g.b(x, -150, 18, 150, 'aco2') for x in (-54, 36)]; g.b(-58, -166, 116, 24, 'aco'); g.t('PIII' if 0 else 'METAL', 0, -160, 'verm2' if f else 'ink', 2); [g.f(x, -130 + k * 24, 4, 'verm2' if (f + k) % 2 else 'ink') for x in (-45, 45) for k in range(5)]
@obj('lanterna-olho', 210, 130, som='holo')
def _(g, t, u):
    """luz sai da lâmpada, bate na maçã e volta pro olho"""
    g.d(-78, -104, 15, 'ouro2'); g.b(-86, -92, 16, 10, 'aco'); q = (t * .5) % 1; A, B, C_ = (-64, -92), (64, -52), (-60, -18); [g.l('ouro2', 2, A, B), g.l((255, 130, 130), 2, B, C_)]; a, b, w = (A, B, q * 2) if q < .5 else (B, C_, q * 2 - 1); g.d(lerp(a[0], b[0], w), lerp(a[1], b[1], w), 6, 'white'); g.o('verm', (70, -48, 20, 80, -48, 20)); g.l('mad', 3, (75, -66), (79, -80), ink=2); g.o((90, 180, 90), (86, -76, 5)); g.o('white', (-84, -18, 13, -72, -18, 13)); g.d(-68, -18, 9, 'azul'); g.f(-66, -18, 5, 'ink')
@obj('pedra-rio', 210, 100, '', False, 'splash')
def _(g, t, u): [g.l((190, 230, 250), 3, *[(x, y0 + (1 if y0 > 0 else -1) * 30 * math.exp(-(x / 38) ** 2) * (1 - abs(y0) / 70) + 2 * math.sin(x * .08 + t * 5)) for x in range(-100, 101, 10)]) for y0 in (-44, -28, -12, 12, 28, 44)]; g.o('pedra', (-12, 2, 20, 12, 0, 22)); g.o((120, 120, 146), (-6, -8, 8), borda=False)
@obj('onda-tam', 130, 110, '', False, 'holo')
def _(g, t, u): [g.l(c, 3, *[(x, y + a * math.sin(x * f + t * 6)) for x in range(-60, 61, 3)]) for y, a, f, c in ((-28, 16, .1, 'azul2'), (28, 6, .8, 'ouro2'))]; g.t('MICRO-ONDA', 0, -58, 'white', 1); g.t('LUZ', 0, 10, 'white', 1)
@obj('clipe', 90, 40, 'clipe', False, 'coin')
def _(g, t, u): g.l('aco2', 4, (30, -8), (-26, -8), (-34, 0), (-26, 9), (30, 9), (37, 2), (30, -3), (-18, -3), ink=2)
@obj('ovo-alien', 90, 130, som='squeak')
def _(g, t, u):
    """ovo original: casca com veias, topo abrindo com brilho verde"""
    k = eout(cl((u - .3) / .8)); c = (110, 120, 84); g.f(0, -96, 30 * k, (150, 255, 130)); g.o(c, (0, -44, 32, 0, -66, 27)); [g.P(c, (s * 3, -78), (s * 24, -76), (s * (22 + 22 * k), -98 - 6 * k), (s * (6 + 18 * k), -106)) for s in (-1, 1)]; [g.l((156, 176, 110), 2, (x, -18), (x * 1.3 + 4 * math.sin(t * 2 + x), -44), (x * .8, -70)) for x in (-20, -4, 14)]; [g.l((80, 90, 64), 5, (s * 14, -14), (s * 40, 0), ink=2) for s in (-1, 1)]; k > .8 and [g.z(s * 7, -84, 4, 0) for s in (-1, 1)]
@obj('aquario-tub', 220, 130, som='splash')
def _(g, t, u): g.b(-104, -118, 208, 114, 'aco2'); g.r(-98, -112, 196, 102, (70, 160, 214)); x = 56 * math.sin(t * .9); s = 1 if math.cos(t * .9) > 0 else -1; w = 4 * math.sin(t * 8); c = (130, 150, 176); g.P(c, (x - s * 30, -58), (x - s * 52, -74 + w), (x - s * 46, -58), (x - s * 52, -44 + w)); g.o(c, (x - s * 26, -58, 6, x, -60, 15), (x, -60, 15, x + s * 28, -60, 9)); g.P(c, (x - 8, -72), (x - s * 8, -92), (x + 8, -73)); g.z(x + s * 24, -63, 3, 0); [g.f(80 - k * 9, -24 - (t * 30 + k * 26) % 80, 3, 'white') for k in range(4)]; g.l('verm', 3, (-70, -112), (-66 + 3 * math.sin(t * 3), -90), (-76, -76)); g.l('white', 2, (-92, -106), (-92, -30))
@obj('balde-azul', 110, 130, som='splash')
def _(g, t, u, rot='1 BI'): g.P('azul2', (-48, -84), (48, -84), (38, -4), (-38, -4)); g.e(0, -84, 48, 10, (120, 200, 246)); g.l('aco', 3, (-48, -84), (-20, -118), (20, -118), (48, -84), ink=0); g.f(10 * math.sin(t * 2), -84, 4, 'verm'); g.t(str(rot), 0, -50, 'white', 2)
@obj('peixe-areia', 220, 110, som='zap')
def _(g, t, u): g.P((236, 206, 140), (-110, -20), (-60, -30), (0, -26), (60, -32), (110, -20), (110, 0), (-110, 0)); g.o((206, 176, 120), (-14, -24, 9, 24, -24, 9)); [g.z(x, -38, 5, 0) for x in (-6, 10)]; [g.l((255, 236, 120), 2, *[(2 + r * math.cos(a), -30 + r * .8 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 10)]) for k in range(3) for r in (14 + (t * 26 + k * 14) % 42,)]; g.P((130, 150, 176), (-110, -110), (-60, -104), (-34, -84), (-62, -76), (-110, -74)); g.z(-62, -96, 4, 0); [g.f(-50 + k * 5, -84 - k % 2 * 4, 1, 'ink') for k in range(4)]
@obj('boia-pato', 120, 110, 'boia-de-pato', som='squeak')
def _(g, t, u): b = 3 * math.sin(t * 3); g.o('ouro2', (-22, -26 + b, 19, 22, -26 + b, 19)); g.o('ouro2', (28, -58 + b, 7, 30, -78 + b, 15)); g.P('laranja', (42, -82 + b), (58, -76 + b), (42, -70 + b)); g.z(34, -82 + b, 4, 0); g.P('aco0', (-26, -44 + b), (-2, -78 + b), (6, -42 + b)); g.l('azul2', 4, (-56, -6), (-30, -10), (0, -5), (30, -10), (56, -6), ink=0)
@obj('traje-bolha', 150, 150, '', False, 'whoosh')
def _(g, t, u):
    """traje de pressão que incha"""
    k = 1 + .5 * eout(cl((u - .3) / .5)); b = math.sin(t * 5); c = (236, 150, 60); [g.o(c, (s * 14, 22, 11 * k, s * 24, 54, 10 * k)) for s in (-1, 1)]; [g.o(c, (s * 26, -14, 9 * k, s * 52, 4 + 3 * b * s, 9 * k)) for s in (-1, 1)]; g.o(c, (0, -4, 25 * k, 0, 16, 23 * k)); g.o('white', (0, -46, 22)); g.o('ceu2', (3, -46, 14)); [g.f(-3 + 5 * j, -50 + 4 * (j % 2), 2, 'white') for j in range(3)]; g.b(-12, -8, 24, 14, 'aco0'); g.f(-5, -1, 3, 'verde'); g.f(5, -1, 3, 'verm2'); [g.l('white', 2, (s * 26 * k, -26), (s * 34 * k, -34)) for s in (-1, 1)]
@obj('botao', 110, 90, 'botao', som='stamp')
def _(g, t, u): d = 6 * (int(t * 2) % 2); g.b(-46, -26, 92, 26, 'aco0'); [g.P('ouro2' if k % 2 else 'ink', (-46 + k * 13, -26), (-33 + k * 13, -26), (-38 + k * 13, -18), (-51 + k * 13, -18), borda=None) for k in range(1, 7)]; g.o('verm', (-14, -36 + d, 15, 14, -36 + d, 15)); g.o('verm2', (-10, -42 + d, 8, 10, -42 + d, 8), borda=False); g.t('NÃO', 0, -13, 'white', 1)
@obj('apito', 100, 80, 'apito', False, 'holo')
def _(g, t, u): g.o('ouro', (-8, 8, 20)); g.b(-8, -12, 50, 16, 'ouro'); g.f(-8, 8, 7, 'ink'); g.b(8, -14, 10, 6, 'ink'); g.l('verm', 3, (-26, 4), (-40, -6), (-44, 12), ink=1); [g.l((130, 210, 255), 2, *[(12 + r * math.cos(a), -20 + r * math.sin(a)) for a in np.linspace(-2.3, -.8, 6)]) for k in range(3) for r in (10 + (t * 24 + k * 9) % 27,)]
@obj('cachoeira', 200, 170, 'cachoeira', som='splash')
def _(g, t, u):
    g.P('pedra', (-96, 0), (-96, -150), (-44, -164), (-38, 0)); g.P('pedra', (96, 0), (96, -146), (46, -164), (38, 0)); g.P('azul2', (-44, -162), (46, -162), (42, -4), (-42, -4)); [g.r(-36 + k * 11, -160 + (t * 150 + k * 47) % 140, 4, 18, 'white') for k in range(8)]; [g.f(-46 + k * 13 + 3 * math.sin(t * 6 + k), -5 - 4 * abs(math.sin(t * 7 + k)), 9, 'white') for k in range(8)]; [g.o((80, 170, 90), (x, y, 9)) for x, y in ((-80, -150), (-64, -160), (74, -152), (84, -144))]
@obj('pecinha', 80, 50, 'pecinha', som='boing')
def _(g, t, u): g.b(-32, -24, 64, 24, 'verm'); [g.b(-26 + k * 20, -33, 12, 9, 'verm2') for k in range(3)]; [g.l('ouro2', 3, (s * 40, -30), (s * 50, -40), ink=2) for s in (-1, 1)]
@obj('pendulo-giro', 170, 170, '', False, 'whoosh')
def _(g, t, u):
    """mão devagar no centro, ponta rápida longe"""
    a = t * 6; X, Y = 62 * math.cos(a), 62 * math.sin(a); [g.l('ouro2', 4, *[(62 * math.cos(a - q), 62 * math.sin(a - q)) for q in np.linspace(.2, 1.3, 8)]), g.l('azul2', 3, *[(18 * math.cos(a - q), 18 * math.sin(a - q)) for q in np.linspace(.3, 1.3, 5)])]; g.l('mad', 6, (0, 0), (X, Y), ink=2); g.d(18 * math.cos(a), 18 * math.sin(a), 7, 'sk2'); g.d(X, Y, 14, 'azul2'); g.d(0, 0, 6, 'ink')
# --- cenários ---
@cen('ceu-alto', 'ceu altura')
def _():
    im = _base('#101c44', (40, 70, 150), (150, 204, 246)); estrelas(im, 142, 190, 26, 4); [R_.nuvem(im, x, y, r) for x, y, r in ((40, 262, 18), (206, 238, 15), (128, 296, 22))]
    y1 = 318; im[y1:] = (120, 176, 214); m = (yy >= y1); n = R_.ruido(xx // 12, (yy - y1) // 5, 9); im[m & (n > .55)] = (104, 170, 120); im[m & (n > .78)] = (206, 190, 130); [R_.nuvem(im, x, y, r) for x, y, r in ((30, 346, 24), (240, 338, 22), (120, 372, 28))]; topo_(im, '#101c44'); return com_vida(im, 'poeira')
@cen('cozinha', 'cozinha')
def _():
    im = _base('#4c2418', (250, 226, 186), (254, 238, 208)); m = (yy >= 214) & (yy < GROUND); im[m] = (232, 170, 130); im[m & ((xx % 18 == 0) | (yy % 18 == 4))] = (206, 138, 100); [(bloco(im, x, 156, 44, 42, 'mad'), rect(im, x + 20, 158, 2, 38, K['ink']), ep.disc(im, x + 16, 178, 2, K['ouro']), ep.disc(im, x + 26, 178, 2, K['ouro'])) for x in (14, 62)]; bloco(im, 124, 150, 60, 34, 'aco2'); P2(im, [(116, 200), (192, 200), (180, 184), (128, 184)], 'aco'); line(im, 14, 224, 110, 224, K['aco'], 3); [(line(im, x, 224, x, 236, K['ink'], 1), ep.disc(im, x, 246, 10, c), rect(im, x - 5, 243, 10, 2, K['white'])) for x, c in ((30, K['aco2']), (56, k_('telh')), (84, K['aco']))]; bloco(im, 0, 290, 270, 8, 'branco'); bloco(im, 0, 298, 270, 42, 'mad2'); [(rect(im, x, 298, 2, 42, K['ink']), ep.disc(im, x + 12, 316, 2, K['ouro'])) for x in (54, 108, 162, 216)]; [(ep.disc(im, x, 280, 9, c), rect(im, x - 1, 268, 2, 5, (80, 160, 80))) for x, c in ((20, K['verm']), (232, K['verm']), (248, K['ouro2']))]; return _fim(im, '#4c2418', (196, 150, 120), 'piso', 'poeira')
@cen('sala-mente', 'mente')
def _():
    im = _base('#2c1c54', (92, 64, 150), (170, 110, 190)); [halo(im, x, y, 40, c, .3) for x, y, c in ((60, 200, (255, 200, 240)), (200, 230, (160, 220, 255)))]; C_ = ['ouro2', 'azul2', 'verm2', 'roxo2', 'verde']; [(bloco(im, x, y + 9, 60, 3, 'roxo'), [(ep.disc(im, x + 7 + k * 11, y + 3, 5, K[C_[(k * 2 + y + x) % 5]]), rect(im, x + 5 + k * 11, y, 2, 2, K['white'])) for k in range(5)]) for x in (4, 172) for y in (176, 200, 224, 248, 272)]; elipse(im, 118, 214, 50, 44, 'roxo'); elipse(im, 118, 214, 44, 38, (150, 214, 250)); [R_.nuvem(im, x, y, r) for x, y, r in ((98, 224, 9), (136, 206, 8))]; return _fim(im, '#2c1c54', (130, 90, 160), 'piso', 'poeira')
@cen('fundo-lago', '')
def _(): FUNDOS.get('lago') is None and garante('lago'); return CENARIOS['lago']()
@cen('noite-lua', 'demonio')
def _():
    im = _base('#1c1030', (30, 24, 72), (92, 60, 120)); estrelas(im, 142, 260, 70, 6); halo(im, 176, 196, 60, (255, 236, 200), .4); ep.disc(im, 176, 196, 27, (250, 238, 206)); [ep.disc(im, x, y, r, (228, 210, 176)) for x, y, r in ((168, 190, 5), (186, 204, 4), (180, 184, 3))]; R_.cadeia(im, 330, 40, (52, 40, 92), 4); R_.cadeia(im, 344, 24, (38, 30, 70), 8)
    for x in (18, 250): rect(im, x - 5, 176, 10, 164, k_('verm')); 
    rect(im, 0, 186, 270, 8, k_('verm')); P2(im, [(-4, 162), (274, 162), (264, 176), (6, 176)], 'verm'); [(line(im, x, 194, x, 212, K['ink'], 1), bloco(im, x - 7, 212, 14, 20, 'ouro2'), halo(im, x, 222, 24, (255, 200, 110), .45)) for x in (52, 222)]; return _fim(im, '#1c1030', (84, 74, 116), 'pedra', 'poeira')
@cen('sala-natal', 'natal')
def _():
    im = _base('#4c1420', (150, 60, 66), (186, 84, 80)); m = (yy >= 140) & (yy < GROUND); im[m & (xx % 22 < 3)] = (170, 76, 76); [(line(im, x, 150 + 8 * math.sin(x * .09), x + 12, 150 + 8 * math.sin((x + 12) * .09), (60, 140, 70), 3), ep.disc(im, x, 154 + 8 * math.sin(x * .09), 3, K[('ouro2', 'azul2', 'verm2', 'verde')[(x // 12) % 4]])) for x in range(0, 270, 12)]; bloco(im, 14, 250, 74, 90, 'tij'); bloco(im, 8, 242, 86, 9, 'mad'); rect(im, 28, 274, 46, 66, K['ink']); [P2(im, [(36 + k * 12, 340), (42 + k * 12, 312 - k % 2 * 10), (50 + k * 12, 340)], c) for k, c in enumerate(('laranja', 'ouro2', 'laranja'))]; halo(im, 50, 322, 40, (255, 170, 80), .4); [(bloco(im, x, 252, 11, 20, 'verm'), rect(im, x - 2, 251, 15, 5, K['white'])) for x in (18, 72)]
    bloco(im, 176, 170, 60, 66, 'branco'); rect(im, 181, 175, 50, 56, (40, 60, 120)); [rect(im, 183 + (k * 17) % 46, 178 + (k * 23) % 50, 2, 2, K['white']) for k in range(14)]; rect(im, 205, 175, 3, 56, K['white']); rect(im, 181, 202, 50, 3, K['white']); return _fim(im, '#4c1420', (140, 92, 70), 'mad', 'poeira')
@cen('nave-in', 'nave corredor')
def _():
    im = _base('#101c1c', (30, 48, 48), (56, 78, 72)); [(bloco(im, x, 140, 14, 200, 'aco0'), rect(im, x + 5, 146, 3, 188, (60, 76, 88))) for x in (0, 62, 194, 256)]; P2(im, [(92, 340), (92, 190), (110, 168), (160, 168), (178, 190), (178, 340)], 'aco0'); P2(im, [(100, 340), (100, 194), (114, 176), (156, 176), (170, 194), (170, 340)], 'breu'); [halo(im, x, y, r, c, .5) for x, y, r, c in ((134, 230, 46, (120, 255, 140)), (38, 176, 30, (255, 120, 90)), (228, 176, 30, (255, 120, 90)))]; [bloco(im, x, 170, 20, 9, 'verm2') for x in (28, 218)]; [line(im, 0, y, 270, y + 3, (76, 94, 100), 3) for y in (152, 159)]; [(bloco(im, x, 236, 34, 28, 'aco'), [rect(im, x + 4 + k * 7, 242, 4, 3, K[('verde', 'ouro2', 'verm2', 'verde')[k]]) for k in range(4)], rect(im, x + 4, 250, 26, 10, (16, 50, 40))) for x in (20, 214)]; return _fim(im, '#101c1c', (72, 88, 92), 'metal', 'poeira')
@cen('sala-muda', 'silencioso')
def _():
    im = _base('#1c1c2c', (92, 96, 120), (112, 116, 142))
    for y in range(144, 330, 24):
        for x in range(0, 270, 24):
            if (x // 24 + (y - 144) // 24) % 2: P2(im, [(x, y), (x + 12, y + 12), (x, y + 24)], (124, 130, 158)); P2(im, [(x + 24, y), (x + 12, y + 12), (x + 24, y + 24)], (78, 82, 106))
            else: P2(im, [(x, y), (x + 12, y + 12), (x + 24, y)], (138, 144, 172)); P2(im, [(x, y + 24), (x + 12, y + 12), (x + 24, y + 24)], (70, 74, 98))
    return _fim(im, '#1c1c2c', (104, 108, 130), 'metal')
@obj('geladeira', 130, 170, 'geladeira', som='holo')
def _(g, t, u):
    """geladeira vista de lado: frio na frente, grade quente atrás"""
    g.b(-44, -160, 72, 160, 'branco'); g.r(-44, -106, 72, 3, 'aco'); [g.b(-52, y, 6, 26, 'aco') for y in (-144, -88)]; g.b(-36, -152, 18, 12, 'verm'); [g.l('ink', 2, (32, y), (46, y)) for y in range(-146, -10, 16)]; g.l('verm2', 4, *[(46 if k % 2 else 34, -150 + k * 9) for k in range(16)], ink=0); [g.P(c, (54 + k * 4, -40 - ((t * 40 + k * 37) % 100)), (60 + k * 4, -52 - ((t * 40 + k * 37) % 100)), (66 + k * 4, -40 - ((t * 40 + k * 37) % 100))) for k, c in enumerate(('verm2', 'ouro2', 'laranja'))]; [g.f(-60 - (t * 14 + k * 9) % 14, -130 + k * 30, 2, 'white') for k in range(4)]; g.b(-44, -5, 72, 5, 'ink')
@obj('ressonancia', 200, 140, 'ressonancia', som='holo')
def _(g, t, u):
    """aparelho de ressonância com paciente entrando"""
    d = 24 * eout(cl(u / 1.5)); g.o('branco', (30, -70, 62)); g.d(30, -70, 40, 'aco2'); g.d(30, -70, 32, (30, 44, 70)); [g.l((130, 210, 255), 2, *[(30 + (36 + 0 * k) * math.cos(a), -70 + 36 * math.sin(a)) for a in np.linspace(t * 3 + k * 2.1, t * 3 + k * 2.1 + .8, 6)]) for k in range(3)]; g.b(-96, -46, 118, 9, 'aco'); g.b(-80, -37, 14, 37, 'aco0'); x = -84 + d; g.o('sk2', (x, -58, 10)); g.o('azul', (x + 18, -54, 9, x + 52, -53, 8)); g.o('sk2', (x + 58, -52, 6, x + 78, -52, 5)); g.b(66, -112, 14, 20, 'ink'); g.f(73, -106, 3, 'verde' if int(t * 4) % 2 else 'verm2')
@obj('navio-pirata', 210, 170, 'navio-pirata galeao', som='whoosh')
def _(g, t, u):
    """galeão: casco com canhões, três mastros, velas cheias, bandeira de caveira"""
    a = 2 * math.sin(t * 1.4); [g.l('mad0', 5, (x, -44 + a), (x, -y + a), ink=2) for x, y in ((-54, 136), (4, 160), (58, 128))]
    for x, y, w in ((-54, 128, 24), (4, 150, 30), (58, 120, 22)):
        for k, h in ((0, 34), (1, 38)):
            y0 = -y + k * 40 + a; W = w + k * 4; b = 7 + 2 * math.sin(t * 2 + x); g.P('branco', (x - W, y0), (x + W, y0), (x + W + b, y0 + h * .55), (x + W - 2, y0 + h - 3), (x - W + 2, y0 + h - 3), (x - W + b, y0 + h * .55)); g.l((214, 200, 176), 1, (x - W * .3 + b, y0 + 3), (x - W * .3 + b, y0 + h - 6)); g.l('mad', 3, (x - W - 4, y0), (x + W + 4, y0), ink=1)
    f = 4 * math.sin(t * 7); g.P('ink', (4, -168 + a), (34, -166 + a + f), (32, -150 + a - f), (4, -150 + a)); g.f(17, -161 + a, 4, 'white'); g.l('white', 1, (11, -154 + a), (23, -152 + a))
    g.P('mad', (-92, -58 + a), (-62, -56 + a), (-56, -42 + a), (54, -42 + a), (66, -62 + a), (92, -66 + a), (76, -6 + a), (-70, -6 + a)); g.l('ouro', 3, (-88, -48 + a), (-58, -34 + a), (56, -34 + a), (88, -54 + a), ink=1); [(g.b(-46 + k * 24, -28 + a, 11, 10, 'ink'), g.l('aco', 4, (-40 + k * 24, -23 + a), (-32 + k * 24, -23 + a), ink=1)) for k in range(5)]; g.l('mad', 4, (90, -64 + a), (108, -78 + a), ink=2); [g.l('white', 2, (-90 + k * 38, -3 + 2 * math.sin(t * 3 + k)), (-68 + k * 38, -5 + 2 * math.sin(t * 3 + k + 1))) for k in range(5)]
@obj('naveta', 170, 90, 'espaconave', False, 'whoosh')
def _(g, t, u):
    """nave pequena: nariz de vidro, asas, dois motores acesos"""
    y = 2 * math.sin(t * 2); f = 12 + 6 * math.sin(t * 28); [(g.P('laranja', (-58, k - 6 + y), (-58 - f, k + y), (-58, k + 6 + y)), g.P('ouro2', (-58, k - 3 + y), (-58 - f * .6, k + y), (-58, k + 3 + y), borda=None), g.b(-60, k - 7 + y, 14, 14, 'aco0')) for k in (-14, 14)]; g.P('aco', (-40, -12 + y), (-14, -12 + y), (-34, -40 + y), (-56, -40 + y)); g.P('aco', (-40, 12 + y), (-14, 12 + y), (-34, 40 + y), (-56, 40 + y)); g.o('branco', (-36, y, 18, 26, y, 17), (26, y, 17, 60, 2 + y, 7)); g.P('ceu2', (22, -14 + y), (44, -10 + y), (56, 0 + y), (24, -1 + y)); g.r(-44, 4 + y, 72, 3, 'laranja'); [g.d(-28 + k * 16, -5 + y, 4, 'ink') for k in range(3)]; g.l('white', 2, (28, -11 + y), (38, -8 + y)); g.f(-46, -40 + y, 2, 'verm2')
@obj('ratinho', 130, 90, 'ratinho', som='squeak')
def _(g, t, u, atento=0):
    """ratinho cinza de laboratório que fareja"""
    c = (172, 164, 176); b = 2 * math.sin(t * 5); g.l((236, 170, 180), 4, (-40, -16), (-58, -26 + 5 * math.sin(t * 3)), (-62, -44), (-52, -54), ink=1); g.o(c, (-22, -26, 25, 8, -28, 21)); g.o(c, (28, -42 + b, 17, 46, -34 + b, 9)); g.o((236, 170, 180), (18, -60 + b, 11)); g.o((236, 170, 180), (36, -62 + b, 9)); g.z(36, -46 + b, 4.5 + atento, 0); g.f(56, -35 + b, 4, (236, 120, 140)); [g.l('white', 1, (48, -31 + b), (64, -34 + k * 6 + b)) for k in range(3)]; g.o((224, 218, 224), (-14, -16, 12, 4, -16, 10), borda=False); [g.o((236, 170, 180), (x, -3, 5, x + 6, -3, 4)) for x in (-28, 6)]; atento and [g.l('ouro2', 3, (62, y), (72, y - 5), ink=2) for y in (-60, -72)]
@obj('dedao', 170, 110, 'dedao', som='stamp')
def _(g, t, u):
    """pé apertando um botão com o dedão"""
    a = 7 * abs(math.sin(t * 3)); g.b(24, -12, 52, 12, 'aco0'); g.b(32, -20 + a * .8, 34, 9, 'verm'); g.o('sk2', (-62, -88, 17, -56, -36, 18), (-56, -30, 18, 6, -28, 15)); [g.o('sk2', (14 + k * 5, -26 + k * 1.2, 9 - k)) for k in (3, 2, 1)]; g.o('sk2', (20, -30, 12, 44, -34 + a, 11)); g.o((250, 220, 200), (49, -38 + a, 6), borda=False); [g.l('ouro2', 3, (80, y), (92, y * 1.15), ink=2) for y in (-44, -24)]
@obj('travesseiro', 110, 90, 'travesseiro almofada', False, 'whoosh')
def _(g, t, u):
    """travesseiro voando, com penas soltas"""
    a = 5 * math.sin(t * 5); g.P('branco', (-46, -24 + a), (-20, -28), (20, -28), (46, -26 - a), (42, 0), (46, 26 + a), (18, 28), (-20, 28), (-46, 24 - a), (-42, 0)); g.l((196, 206, 226), 2, (-30, 16), (0, 20), (30, 15)); [g.l((130, 170, 230), 2, (-30 + k * 15, -22), (-30 + k * 15, 22)) for k in range(5)]
    for k in range(6): p = (t * .5 + k / 6) % 1; g.l('white', 3, (-60 + k * 23 + 8 * math.sin(t * 2 + k), -30 + 80 * p), (-54 + k * 23 + 8 * math.sin(t * 2 + k), -34 + 80 * p), ink=1)
@obj('laudo', 110, 140, 'laudo ficha-medica', som='stamp')
def _(g, t, u, n=3):
    """prancheta de hospital com boneco e marcas nos lugares das pancadas"""
    g.b(-52, -136, 104, 136, 'mad'); g.b(-44, -124, 88, 118, 'branco'); g.b(-18, -142, 36, 14, 'aco'); g.o('ceu2', (0, -100, 11)); g.o('ceu2', (0, -78, 11, 0, -58, 10)); [g.o('ceu2', (z * 12, -80, 5, z * 22, -56, 4)) for z in (-1, 1)]; [g.o('ceu2', (z * 6, -48, 6, z * 8, -20, 5)) for z in (-1, 1)]
    for k, (x, y) in enumerate(((3, -98), (-5, -110), (0, -72), (20, -58))[:int(n)]):
        if u > .4 + k * .5: r = 6 + 1.5 * math.sin(t * 6 + k); g.l('verm2', 3, (x - r, y - r), (x + r, y + r)); g.l('verm2', 3, (x - r, y + r), (x + r, y - r))
    [g.l((180, 188, 204), 2, (x, y), (x + 16, y)) for x in (-38, 24) for y in (-112, -34, -24, -14)]
