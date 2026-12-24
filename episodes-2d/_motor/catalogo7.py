"""Catálogo da onda 7: mesmos lápis e regras de catalogo.py"""
import catalogo6 as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
RX, RX2, RS, RS2, AM, PEDRA, PEDRA2, GELO_ = (140, 90, 200), (190, 150, 240), (244, 140, 180), (255, 190, 214), (255, 214, 60), (150, 146, 156), (190, 188, 198), (232, 244, 252)
# ================= espada, voo, tetris =================
@obj('espadona', 170, 210, 'espada-negra', som='clank')
def _(g, t, u):
    """espadona negra em forma de cruz, com brilho correndo no fio"""
    y = 3 * sn(t * 2); g.h(0, -90 + y, 80, RX, .4); g.P((44, 40, 62), (-17, -60 + y), (17, -60 + y), (21, -172 + y), (0, -204 + y), (-21, -172 + y)); g.P((96, 92, 130), (0, -62 + y), (15, -62 + y), (18, -172 + y), (0, -200 + y), borda=None); k = (t * .7) % 1; g.P('white', (-15, -70 - 90 * k + y), (16, -80 - 90 * k + y), (16, -88 - 90 * k + y), (-15, -78 - 90 * k + y), borda=None)
    g.b(-62, -62 + y, 124, 15, 'ouro'); [g.d(s * 62, -54 + y, 11, 'ouro2') for s in (-1, 1)]; g.d(0, -54 + y, 12, 'verm'); g.f(-3, -57 + y, 3, 'white'); g.b(-8, -46 + y, 16, 36, 'mad2'); [g.l('ouro', 2, (-7, -40 + j * 8 + y), (7, -36 + j * 8 + y)) for j in range(4)]; g.d(0, -6 + y, 10, 'ouro')
@obj('corta-viga', 210, 170, 'espada-na-viga', som='crash')
def _(g, t, u):
    """espada bate numa viga de aço: faísca, e o fio é que lasca"""
    k = (t * .9) % 1; a = -1.1 + 1.0 * min(1, k * 3.2) - .2 * max(0, k - .5); bate = .3 < k < .6; g.b(-34, -20, 130, 20, 'aco'); g.b(-26, -54, 114, 34, 'aco2'); g.b(-34, -70, 130, 18, 'aco'); [g.d(-16 + j * 24, -61, 3, 'aco2') for j in range(5)]; [g.d(-16 + j * 24, -10, 3, 'aco2') for j in range(5)]
    x0, y0 = -88, -76; f = lambda r, w=0: (x0 + r * cs(a) - w * sn(a), y0 + r * sn(a) + w * cs(a)); g.P('white', f(20, -7), f(118, -5), f(130, 4), f(20, 7)); g.l('aco2', 2, f(24, 2), f(116, 2)); k > .32 and g.P((52, 82, 146), f(84, 8), f(92, -1), f(100, 8), borda=None); g.l('mad2', 10, f(-14), f(14), ink=3); g.l('ouro', 8, f(18, -15), f(18, 15), ink=3)
    bate and [g.l(('ouro2', 'white', 'laranja')[j % 3], 3, (8 + 12 * cs(j * .8), -76 + 12 * sn(j * .8)), (8 + (26 + 20 * (k - .3)) * cs(j * .8), -76 + (26 + 20 * (k - .3)) * sn(j * .8))) for j in range(8)]
@obj('jato-corta', 210, 190, 'jato-de-agua', som='whoosh')
def _(g, t, u):
    """bico de água finíssimo abrindo uma chapa grossa de aço"""
    x = -60 + 100 * ((t * .22) % 1); g.b(-96, -40, 192, 30, 'aco2'); g.P('aco', (-96, -40), (-80, -54), (112, -54), (96, -40)); g.b(-96, -10, 20, 10, 'aco'); g.b(76, -10, 20, 10, 'aco'); g.b(-76, -44, max(3, x + 76), 6, (40, 50, 80)); g.b(-100, -178, 200, 12, 'ouro'); g.b(x - 22, -184, 44, 34, 'aco'); g.b(x - 13, -150, 26, 34, 'aco2'); g.P('ouro', (x - 11, -116), (x + 11, -116), (x + 4, -98), (x - 4, -98)); g.r(x - 2, -98, 4, 92, (150, 220, 255)); g.r(x - 1, -98, 2, 92, 'white')
    [g.f(x + (8 + (j * 13 + t * 90) % 30) * (1 if j % 2 else -1), -52 - ((j * 17 + t * 110) % 34), 2.4, ('white', (150, 220, 255), 'ouro2')[j % 3]) for j in range(14)]; g.d(x + 14, -168, 5, 'verm' if int(t * 4) % 2 else 'ouro2')
@obj('aviao-ion', 220, 130, 'aviao-de-vento', False, 'zap')
def _(g, t, u):
    """avião sem hélice: fios elétricos na frente e vento azul saindo"""
    y = 4 * sn(t * 1.6); g.P((250, 246, 224), (-104, -32 + y), (104, -32 + y), (92, -14 + y), (-92, -14 + y)); [g.r(-84 + j * 24, -30 + y, 2, 14, (200, 190, 160)) for j in range(8)]; g.b(-7, -28 + y, 14, 70, 'aco2'); g.b(-30, 34 + y, 60, 12, (250, 246, 224)); g.b(-3, 18 + y, 6, 24, 'verm')
    for j in range(4):
        z = 0 + j * 12; g.l('ouro', 2, (-86, z + y), (86, z + y)); g.l('aco2', 4, (-86, z + 5 + y), (86, z + 5 + y))
    [g.b(s * 86 - 3, -14 + y, 6, 60, 'aco') for s in (-1, 1)]; [g.f(-78 + (j * 31) % 158, 6 + ((j * 19 + t * 70) % 62) + y, 2.2, ((120, 190, 255), 'white', RX2)[j % 3]) for j in range(20)]; int(t * 7) % 3 == 0 and g.l('white', 2, (-40, -2 + y), (-34, 5 + y), (-38, 8 + y), (-30, 14 + y))
@obj('forca-voo', 200, 200, 'quem-segura', False, 'whoosh')
def _(g, t, u):
    """pessoa no ar com a seta do peso para baixo e a do empurrão para cima"""
    y = 5 * sn(t * 2); _pessoa(g, 0, 58 + y, 1.15, 'azul', 'verm', 'ink', ((-1, 10), (1, -26)), .1, 'sk2'); g.b(-17, -16 + y, 34, 7, 'ouro2'); _seta(g, 'verm', 66, -30, 66, 52, 12); g.t('PESO', 66, 62, 'white', 1, True); k = 40 + 34 * abs(sn(t * 1.4)); _seta(g, 'ouro2', -66, 52, -66, 52 - k, 12); g.t('E AQUI?', -66, 62, 'white', 1, True); [g.l('white', 2, (-30 + j * 20, 74 + (j % 2) * 5), (-30 + j * 20, 84 + (j % 2) * 5)) for j in range(4)]
TT = [('ciano', [(0, 0), (1, 0), (2, 0), (3, 0)]), ('ouro', [(0, 0), (1, 0), (0, 1), (1, 1)]), ('roxo', [(0, 0), (1, 0), (2, 0), (1, 1)]), ('verde', [(1, 0), (2, 0), (0, 1), (1, 1)]), ('verm', [(0, 0), (1, 0), (1, 1), (2, 1)]), ('laranja', [(0, 0), (0, 1), (1, 1), (2, 1)])]
TC = dict(ciano=(80, 210, 230), ouro='ouro', roxo=RX, verde='verde', verm='verm', laranja='laranja')
@obj('tela-blocos', 150, 210, 'blocos-que-caem', som='beep')
def _(g, t, u, trava=0):
    """telinha de blocos que caem; tela-blocos(1) = travou"""
    trava = str(trava) not in ('0', ''); g.b(-72, -206, 144, 206, (70, 74, 100)); g.b(-62, -196, 124, 178, 'ink'); [g.r(-60 + j * 12, -194, 1, 174, (34, 38, 66)) for j in range(1, 10)]; [(g.b(-60 + x * 12, -30 - r * 12, 12, 12, ('verm', 'azul', 'verde', 'ouro', RX)[(x * 3 + r * 5) % 5])) for r in range(5) for x in range(10) if (x * 7 + r * 3) % 9 != 4 or r == 0 and x != 4]
    if trava: [g.r(-60 + (j * 37) % 110, -192 + (j * 29) % 170, 8 + (j * 13) % 22, 4, ('verm', 'white', 'verde', RX2, 'ouro2')[(j + int(t * 6)) % 5]) for j in range(46)]; g.b(-52, -126, 104, 26, 'verm'); g.t('TRAVOU', 0, -118, 'white', 2)
    else:
        n = int(t * .7) % 6; c, B = TT[n]; q = int(((t * .7) % 1) * 8); [g.b(-24 + x * 12, -190 + (y + q) * 12, 12, 12, TC[c]) for x, y in B]
    g.d(48, -9, 4, 'verm'); g.b(-56, -13, 30, 7, 'aco')
@obj('sono-blocos', 210, 190, 'sonha-com-blocos', som='pop')
def _(g, t, u):
    """pessoa dormindo e o balão do sonho cheio de blocos caindo"""
    g.b(-98, -26, 170, 18, 'mad'); g.b(-92, -8, 9, 8, 'mad2'); g.b(56, -8, 9, 8, 'mad2'); g.b(-102, -62, 10, 54, 'mad2'); g.o('white', (-74, -36, 14, -58, -36, 14)); g.o('sk2', (-60, -44, 15)); g.o('mad2', (-68, -54, 9, -56, -58, 8)); g.l('ink', 2, (-60, -42), (-54, -41)); y = 3 * sn(t * 2); g.o('azul', (-34, -34 - y * .5, 15, 50, -32, 15)); [g.o('white', (-40 + j * 14, -72 - j * 10, 4 + j * 2)) for j in range(3)]; g.o('white', (24, -138, 44, 58, -134, 42)); q = (t * .5) % 1
    for n, (x, z) in enumerate(((-2, 0), (34, .35), (62, .7))):
        c, B = TT[(n * 2 + int(t * .5 + z)) % 6]; k = (q + z) % 1; [g.b(x + a * 9 - 8, -174 + 58 * k + b * 9, 9, 9, TC[c]) for a, b in B]
# ================= labirinto, usina, pedra, ogro =================
@obj('come-tudo', 210, 170, 'bola-amarela', False, 'pop')
def _(g, t, u):
    """bola amarela nossa mastigando bolinhas num corredor, com fantasminha fugindo"""
    [g.l((60, 90, 230), 5, (-104, y), (104, y), ink=2) for y in (-62, 62)]; k = abs(sn(t * 5)); a = .08 + .62 * k; g.P(AM, (-40, 0), *[(-40 + 46 * cs(a + j * (2 * pi - 2 * a) / 26), 46 * sn(a + j * (2 * pi - 2 * a) / 26)) for j in range(27)]); g.d(-34, -24, 5, 'ink'); g.e(-54, -26, 12, 6, 'white', None); q = (t * 40) % 24; [g.d(24 + j * 24 - q, 0, 5, 'ouro2') for j in range(4) if 24 + j * 24 - q > -20]
    y = 3 * sn(t * 6); g.o(RS, (80, -8 + y, 18)); g.b(62, -8 + y, 36, 24, RS); [g.P(RS, (62 + j * 12, 14 + y), (74 + j * 12, 14 + y), (68 + j * 12, 24 + y)) for j in range(3)]; g.r(64, -10 + y, 32, 24, RS); [g.z(80 + s * 7, -10 + y, 5, -.4) for s in (-1, 1)]
LAB = [(-90, -70, 60, 6), (-10, -70, 100, 6), (-90, 64, 100, 6), (30, 64, 60, 6), (-90, -70, 6, 140), (84, -70, 6, 140), (-56, -40, 6, 72), (-56, -40, 50, 6), (-24, -10, 6, 80), (8, -70, 6, 50), (8, 10, 50, 6), (38, -40, 6, 56), (38, -40, 24, 6), (56, 10, 6, 32)]
@obj('fungo-labirinto', 210, 170, 'fungo-gelatinoso', False, 'reveal')
def _(g, t, u):
    """labirinto visto de cima: a gosma amarela liga a comida pelo caminho mais curto"""
    g.b(-98, -78, 196, 156, (236, 232, 214)); k = min(1, u * .35); C = [(-20, -84), (-20, -54), (-72, -54), (-72, 48), (-40, 48), (-40, -24), (-4, -24), (-4, 40), (20, 40), (20, 84)]; som = max(0, 1 - max(0, k - .55) * 4)
    if som > .05: [g.o((250, 226, 110), (x, y, 7 * som)) for x, y in ((-72, 20), (-40, 20), (24, -20), (24, -50), (60, -56), (70, 0), (70, 40), (46, 30), (-4, 50), (60, 50))]
    n = max(2, int(len(C) * min(1, k * 1.8))); g.l(AM, 9 + 1.5 * sn(t * 4), *C[:n], ink=2); [g.b(x, y, w, h, (90, 100, 150)) for x, y, w, h in LAB]; [(g.d(x, y, 11, 'mad2'), [g.f(x + 5 * cs(j * 2), y + 5 * sn(j * 2), 2, 'ouro2') for j in range(4)]) for x, y in ((-20, -80), (20, 80))]
@obj('rede-trem', 210, 170, 'mapa-do-trem', False, 'beep')
def _(g, t, u):
    """aveia nas cidades e a gosma desenhando a rede de trens"""
    g.b(-100, -80, 200, 160, (40, 58, 104)); P_ = [(0, 0), (-52, -36), (-70, 14), (-34, 48), (24, 52), (62, 22), (52, -34), (8, -56), (-20, -22), (30, 12)]; E_ = [(0, 8), (8, 1), (1, 2), (2, 3), (3, 4), (4, 9), (9, 0), (9, 5), (5, 6), (6, 7), (7, 8), (0, 6), (0, 3)]; k = min(1, u * .4) * len(E_)
    [g.l(AM, 5, P_[a], (P_[a][0] + (P_[b][0] - P_[a][0]) * min(1, k - j), P_[a][1] + (P_[b][1] - P_[a][1]) * min(1, k - j)), ink=1) for j, (a, b) in enumerate(E_) if k > j]; [(g.d(x, y, 8 if j else 12, 'white'), g.d(x, y, 4 if j else 7, 'verm')) for j, (x, y) in enumerate(P_)]; a, b = E_[int(t * 1.2) % len(E_)]; q = (t * 1.2) % 1; k >= len(E_) and g.b(P_[a][0] + (P_[b][0] - P_[a][0]) * q - 7, P_[a][1] + (P_[b][1] - P_[a][1]) * q - 4, 14, 8, 'verde'); g.t('TÓQUIO', 2, 18, 'white', 1, True)
@obj('barra-verde', 180, 150, 'barra-radioativa', False, 'zap')
def _(g, t, u):
    """barra que brilha verde presa numa pinça, com gotas caindo"""
    V_ = (110, 240, 90); g.h(0, 10, 80, V_, .7 + .2 * sn(t * 4)); [g.l('aco', 8, (s * 6 - 60, -70), (s * 16 - 26, -20), (s * 8 - 6, 6), ink=3) for s in (-1, 1)]; g.d(-46, -44, 6, 'aco2'); g.b(-26, 0, 70, 24, V_); g.b(-20, 4, 58, 7, (210, 255, 190)); k = (t * .8) % 1; g.o(V_, (20, 28 + 40 * k, 5 * (1 - k * .4), 20, 34 + 40 * k, 6 * (1 - k * .4))); [g.f(8 + 60 * cs(j * 1.1 + t), 10 + 40 * sn(j * 1.1 + t), 2, (210, 255, 190)) for j in range(6)]
@obj('relogio-radio', 170, 170, 'relogio-que-brilha', False, 'tap')
def _(g, t, u):
    """relógio antigo no escuro, com números e ponteiros pintados de verde que brilha"""
    V_ = (130, 250, 130); g.b(-20, -84, 40, 24, 'mad2'); g.b(-20, 60, 40, 24, 'mad2'); g.d(0, 0, 66, 'ouro'); g.d(0, 0, 57, (20, 24, 32)); g.h(0, 0, 60, V_, .35 + .12 * sn(t * 3)); [g.d(47 * cs(j * pi / 6), 47 * sn(j * pi / 6), 5 if j % 3 == 0 else 3, V_, None) for j in range(12)]; g.t('12', 0, -40, V_, 2); g.t('6', 0, 28, V_, 2); a = t * .8; g.l(V_, 7, (0, 0), (26 * cs(a / 6 - 1), 26 * sn(a / 6 - 1))); g.l(V_, 5, (0, 0), (40 * cs(a), 40 * sn(a))); g.d(0, 0, 5, 'ouro'); g.l('mad', 4, (78, 60), (50, 34), ink=2); g.o(V_, (48, 32, 5))
@obj('reator-azul', 210, 190, 'piscina-do-reator', som='rumble')
def _(g, t, u):
    """piscina funda de reator com varetas e brilho azul"""
    A_ = (90, 180, 255); g.b(-100, -186, 200, 186, 'aco'); g.b(-88, -160, 176, 150, (14, 40, 110)); g.r(-86, -158, 172, 6, (120, 200, 250)); [g.r(-80 + (j * 41 + t * 12) % 150, -150 + j * 9, 20, 2, (40, 90, 180)) for j in range(6)]; g.h(0, -48, 84, A_, .85 + .1 * sn(t * 3)); g.b(-46, -84, 92, 8, 'aco2'); [(g.b(-40 + j * 16, -78, 10, 58, (200, 236, 255)), g.r(-38 + j * 16, -76, 3, 54, 'white')) for j in range(5)]; g.b(-46, -22, 92, 8, 'aco2'); [g.f(-60 + (j * 29) % 122, -20 - (j * 23 + t * 40) % 126, 2.5, (190, 230, 255)) for j in range(12)]; g.b(-104, -190, 208, 12, 'ouro'); [g.P('ink', (-100 + j * 26, -190), (-90 + j * 26, -190), (-98 + j * 26, -178), (-104 + j * 26 + 0, -178), borda=None) for j in range(1, 8)]
@obj('peixe-olhos', 200, 130, 'peixe-de-tres-olhos', False, 'pop')
def _(g, t, u):
    """traíra laranja-escura com três olhos nadando"""
    C, C2 = (190, 140, 70), (236, 200, 130); s = 10 * sn(t * 6); g.P(C, (62, 0), (98, -28 + s), (90, s * .5), (98, 28 + s)); g.P(C, (-10, -34), (16, -60), (44, -28)); g.o(C, (-34, 0, 38, 34, 0, 26)); g.o(C2, (-30, 14, 20, 20, 12, 14)); [g.l((150, 104, 48), 3, *arco(-2 + j * 18, 0, 14, -1, 1, 6)) for j in range(4)]; g.P(C, (-10, 22), (8, 48 + s * .5), (18, 20)); [g.z(x, y, r, -.3, int(t * 1.3 + x) % 7 == 0) for x, y, r in ((-56, -10, 9), (-36, -18, 9), (-50, -32, 8))]; g.l('ink', 3, (-72, 10), (-58, 14), (-48, 11)); [g.P('white', (-70 + j * 7, 10), (-65 + j * 7, 11), (-68 + j * 7, 17)) for j in range(3)]; [g.d(-84 - 5 * j, -20 - ((t * 24 + j * 16) % 46), 3 + j, (190, 230, 255)) for j in range(3)]
@obj('carro-pedra', 220, 160, 'carro-de-pedra', som='rumble')
def _(g, t, u):
    """carro de pedra e madeira com teto de palha, tocado com os pés"""
    y = 2 * abs(sn(t * 9)); [(g.d(x, -26, 27, PEDRA), g.d(x, -26, 9, PEDRA2), [g.f(x + 17 * cs(t * 5 + j * 1.6), -26 + 17 * sn(t * 5 + j * 1.6), 3, (110, 106, 118)) for j in range(4)]) for x in (-66, 66)]; g.b(-82, -62 - y, 164, 16, 'mad'); g.b(-82, -78 - y, 164, 14, 'mad2'); [g.l('mad', 6, (x, -78 - y), (x, -132 - y), ink=2) for x in (-60, 60)]; g.P(AM, (-84, -130 - y), (84, -130 - y), (70, -154 - y), (-70, -154 - y)); [g.l('ouro', 2, (-76 + j * 16, -130 - y), (-68 + j * 15, -152 - y)) for j in range(10)]; g.b(-24, -114 - y, 34, 36, 'laranja'); [g.P('ink', (-20 + j * 13, -106 - y + (j % 2) * 10), (-12 + j * 13, -108 - y + (j % 2) * 10), (-16 + j * 13, -98 - y + (j % 2) * 10), borda=None) for j in range(3)]; g.o('sk2', (-6, -120 - y, 12)); g.o('ink', (-12, -130 - y, 6, 0, -131 - y, 6)); [g.z(-2 + s * 5, -121 - y, 3, .4) for s in (-1, 1)]
    a = sn(t * 14); [g.l('sk2', 8, (-8 + s * 6, -48), (-8 + s * 20 * a, -8), (2 + s * 20 * a, -5), ink=2) for s in (-1, 1)]; [g.l('white', 2, (-104, -20 - j * 18), (-118 - 6 * (int(t * 9 + j) % 2), -20 - j * 18)) for j in range(3)]
@obj('linha-dino', 220, 150, 'linha-do-tempo', False, 'scan')
def _(g, t, u):
    """linha do tempo: um dino de placas, o tiranossauro e você, em escala"""
    k = min(1, u * .6); X = (-92, 14, 96); g.l('white', 5, (-100, 34), (-100 + 200 * k, 34), ink=2); [g.d(x, 34, 8, c) for x, c in zip(X, ('verde', 'laranja', 'verm')) if -100 + 200 * k > x - 6]; V_ = (110, 170, 90)
    g.o(V_, (-84, -2, 17, -62, 2, 9)); g.o(V_, (-104, 8, 7)); [g.P('laranja', (-100 + j * 11, -14), (-92 + j * 11, -14), (-96 + j * 11, -30)) for j in range(4)]; [g.b(x, 10, 6, 14, V_) for x in (-90, -72)]; g.f(-106, 6, 2, 'ink')
    if k > .5: L = (206, 130, 70); g.o(L, (14, -4, 14, 20, -18, 9)); g.o(L, (28, -34, 11, 40, -32, 7)); g.l(L, 7, (4, -2), (-18, 6), ink=2); g.l(L, 7, (14, 8), (14, 24), ink=2); g.l(L, 7, (22, 6), (24, 24), ink=2); g.f(30, -38, 2, 'ink'); [g.P('white', (32 + j * 5, -28), (36 + j * 5, -28), (34 + j * 5, -23), borda=None) for j in range(3)]
    k > .95 and _pessoa(g, 94, 26, .5, 'azul', 'ink', 'mad2'); k > .5 and g.t('80 MILHÕES', -38, 48, 'ouro2', 1, True); k > .95 and g.t('66 MILHÕES', 56, 62, 'white', 1, True)
@obj('tiranossauro', 210, 200, 't-rex', som='crash')
def _(g, t, u):
    """tiranossauro inteiro, com bracinho e boca abrindo"""
    L, L2 = (120, 150, 80), (190, 206, 130); y = 3 * abs(sn(t * 3)); m = 8 * abs(sn(t * 2.4)); g.l(L, 24, (-20, -82 - y), (-62, -74 - y), ink=3); g.l(L, 13, (-60, -74 - y), (-104, -88 - y + 6 * sn(t * 3)), ink=3); g.o(L, (-18, -84 - y, 32, 16, -106 - y, 26)); g.o(L2, (2, -80 - y, 20, 24, -100 - y, 15)); [(g.o(L, (x, -52, 17)), g.l(L, 14, (x, -46), (x + 8, -26), (x, -8), ink=3), g.b(x - 6, -10, 28, 10, L), [g.P('white', (x + 10 + j * 6, -6), (x + 16 + j * 6, -6), (x + 14 + j * 6, 0)) for j in range(2)]) for x in (-30, 4)]
    g.o(L, (34, -138 - y, 24)); g.b(38, -164 - y, 58, 26, L); g.b(40, -134 - y + m, 48, 13, L); g.r(38, -140 - y, 48, 5 + m, (120, 30, 40)); [g.P('white', (46 + j * 8, -139 - y), (53 + j * 8, -139 - y), (50 + j * 8, -129 - y)) for j in range(6)]; g.d(90, -158 - y, 2, 'ink'); g.z(50, -160 - y, 6, .5); g.l('ink', 4, (42, -170 - y), (58, -166 - y)); g.l(L, 8, (36, -98 - y), (50, -88 - y), (46, -78 - y), ink=2); [g.e(-26 + j * 14, -112 - y + (j % 2) * 6, 5, 3, (84, 112, 56), None) for j in range(4)]
@obj('ogro-cera', 190, 200, 'ogro-verde', som='pop')
def _(g, t, u):
    """ogro verde nosso tirando uma velinha da orelha"""
    V_, V2 = (132, 190, 70), (176, 220, 110); y = 2 * sn(t * 3); g.b(-44, -58, 88, 58, (236, 226, 200)); g.b(-26, -58, 52, 58, 'mad'); [g.l((90, 60, 40), 2, (-18 + j * 12, -56), (-18 + j * 12, -4)) for j in range(4)]; g.o(V_, (0, -104 + y, 50, 0, -92 + y, 52)); g.o(V2, (0, -84 + y, 28)); [(g.l(V_, 10, (s * 40, -134 + y), (s * 58, -150 + y), ink=3), g.o(V_, (s * 62, -153 + y, 10)), g.f(s * 63, -153 + y, 5, (90, 130, 50))) for s in (-1, 1)]; [g.z(s * 18, -116 + y, 9, .3, int(t * 1.7) % 6 == 0) for s in (-1, 1)]; [g.l((80, 110, 40), 5, (s * 8, -130 + y), (s * 28, -134 + y)) for s in (-1, 1)]; g.o(V_, (0, -98 + y, 12)); g.l('ink', 3, (-22, -76 + y), (0, -70 + y), (22, -76 + y)); g.b(-12, -76 + y, 7, 8, 'white')
    g.l(V_, 14, (44, -52), (84, -86 + y), (84, -128 + y), ink=3); g.b(78, -172 + y, 13, 36, (240, 206, 110)); g.f(84, -182 + y, 9, 'laranja'); g.f(84, -181 + y, 5 + sn(t * 12), 'ouro2'); g.h(84, -182 + y, 26, 'ouro2', .5); g.o(V_, (84, -134 + y, 11))
@obj('baleia-cera', 220, 140, 'baleia-azul', False, 'sonar')
def _(g, t, u):
    """baleia-azul de perfil com o tampão de cera marcado no ouvido"""
    A_, A2 = (74, 112, 170), (180, 206, 230); y = 4 * sn(t * 1.4); g.o(A_, (-56, y, 36, 24, -2 + y, 30, )); g.o(A_, (24, -2 + y, 30, 74, -8 + y, 12)); g.P(A_, (80, -14 + y), (108, -36 + y + 8 * sn(t * 2)), (100, -8 + y), (110, 14 + y + 8 * sn(t * 2)), (80, 0 + y)); g.P(A2, (-92, 6 + y), (-10, 14 + y), (10, 26 + y), (-40, 34 + y), (-80, 26 + y)); [g.l(A_, 2, (-84 + j * 3, 12 + y + j * 4), (-6 - j * 4, 18 + y + j * 4)) for j in range(4)]; g.P(A_, (-10, 24 + y), (18, 54 + y), (18, 22 + y)); g.d(-58, -2 + y, 4, 'ink'); k = abs(sn(t * 3)); g.h(-30, -6 + y, 20, 'ouro2', .4 + .4 * k); g.P('ouro', (-40, -10 + y), (-18, -8 + y), (-18, -2 + y), (-40, 0 + y)); g.l('ouro2', 2, (-29, -12 + y), (-20, -56)); g.t('CERA', -10, -68, 'ouro2', 2, True); [g.f(-66 + j * 5, -44 - ((t * 30 + j * 9) % 26) + y, 3, 'white') for j in range(5)]
@obj('tampao-cera', 210, 130, 'tampao-de-cera', False, 'reveal')
def _(g, t, u):
    """tampão de cera cortado ao meio, com camadas claras e escuras e a régua"""
    k = min(1, u * .7); n = 13; [g.P(((236, 200, 110), (170, 116, 56))[j % 2], (-88 + j * 13, -16 - 14 * sn(.4 + j * .2)), (-75 + j * 13, -16 - 14 * sn(.6 + j * .2)), (-75 + j * 13, 16 + 12 * sn(.6 + j * .2)), (-88 + j * 13, 16 + 12 * sn(.4 + j * .2))) for j in range(int(n * k))]; g.b(-90, 40, 172, 16, 'ouro2'); [g.r(-88 + j * 8.4, 42, 1, 10 if j % 5 == 0 else 5, 'ink') for j in range(21)]; g.t('25 CM', -4, 60, 'white', 2, True); q = int(t * 1.2) % 12; k == 1 and (g.P('verm', (-82 + q * 13, -36), (-70 + q * 13, -36), (-76 + q * 13, -26)), g.t('6 MESES', -76 + max(2, min(10, q)) * 13, -52, 'white', 1, True))
@obj('brinquedo-astro', 160, 200, 'boneco-astronauta', som='pop')
def _(g, t, u):
    """boneco de astronauta de plástico, com asinhas que abrem e botão no peito"""
    k = abs(sn(t * 1.6)); y = 2 * abs(sn(t * 5)); [g.P('white', (s * 24, -112 - y), (s * (30 + 46 * k), -138 - y - 8 * k), (s * (30 + 46 * k), -118 - y), (s * 24, -84 - y)) for s in (-1, 1)]; [g.P('verm', (s * (24 + 46 * k), -136 - y - 7 * k), (s * (30 + 46 * k), -138 - y - 8 * k), (s * (30 + 46 * k), -118 - y), (s * (24 + 46 * k), -116 - y)) for s in (-1, 1)]; [(g.b(s * 17 - 11, -54, 22, 40, 'white'), g.b(s * 17 - 14, -18, 28, 18, 'laranja'), g.d(s * 17, -42, 8, 'aco2')) for s in (-1, 1)]; g.b(-30, -116 - y, 60, 62, 'white'); g.b(-30, -66 - y, 60, 12, 'laranja'); g.b(-20, -104 - y, 40, 24, 'azul'); [g.d(-12 + j * 12, -92 - y, 5, ('verm', 'ouro2', 'verde')[(j + int(t * 4)) % 3]) for j in range(3)]; [(g.l('white', 14, (s * 34, -106 - y), (s * 50, -80 - y), ink=3), g.o('laranja', (s * 52, -72 - y, 9))) for s in (-1, 1)]; g.d(0, -146 - y, 36, (200, 226, 246)); g.o('sk2', (0, -142 - y, 23)); g.P('verm', (-23, -148 - y), (-20, -166 - y), (0, -172 - y), (20, -166 - y), (23, -148 - y), (12, -158 - y), (-12, -158 - y)); [g.z(s * 9, -144 - y, 5, .2) for s in (-1, 1)]; g.l('ink', 3, (-8, -131 - y), (0, -128 - y), (8, -131 - y)); g.l('white', 3, *arco(0, -146 - y, 30, 3.5, 4.4, 5))
@obj('peca-mar', 210, 180, 'brinquedo-no-mar', som='bubble')
def _(g, t, u):
    """bloquinho de plástico no fundo do mar, com craca e conta de anos"""
    V_ = 'verm'; g.b(-46, -52, 92, 46, V_); g.P((230, 100, 90), (-46, -52), (-28, -70), (64, -70), (46, -52)); g.P((150, 36, 34), (46, -52), (64, -70), (64, -24), (46, -6)); [(g.b(-30 + j * 30, -78, 20, 12, V_), g.e(-20 + j * 30, -78, 10, 4, (230, 100, 90))) for j in range(3)]; [(g.o((214, 206, 190), (x, y, 7)), g.f(x, y, 3, 'ink')) for x, y in ((-34, -20), (-22, -12), (30, -40), (36, -28))]; [g.l(FOLHA2, 5, (x, 0), (x + 5 * sn(t * 2 + x), -20), (x + 9 * sn(t * 2 + x + 1), -44 - x % 9), ink=1) for x in (-76, -66, 78)]; [g.d(56 + j * 8, -80 - (t * 26 + j * 24) % 80, 3 + j % 2, (190, 230, 255)) for j in range(4)]; k = min(1, u * .4); g.b(-62, -166, 124, 36, 'ink'); g.t(f'{int(100 + 1200 * k):,} ANOS'.replace(',', '.'), 0, -156, 'ouro2', 2)
# ================= areia, água, múmia, riso =================
AR, AR2, AR0 = (222, 186, 120), (246, 222, 168), (178, 138, 82)
@obj('homem-areia', 190, 210, 'homem-de-areia', som='rumble')
def _(g, t, u):
    """homem de areia saindo do chão, com punhão e grãos caindo"""
    y = 4 * sn(t * 2); g.o(AR, (0, -14, 52, 0, -30, 40), (0, -80 + y * .4, 38, 0, -108 + y, 40)); g.o(AR2, (-10, -104 + y, 22)); g.o(AR, (0, -160 + y, 25)); [g.o((60, 40, 30), (s * 9, -164 + y, 4)) for s in (-1, 1)]; g.l((60, 40, 30), 4, (-9, -148 + y), (9, -146 + y)); g.o(AR, (-52, -112 + y, 17, -70, -82 + y, 15)); g.o(AR2, (-74, -66 + y, 18)); a = -30 * abs(sn(t * 1.5)); g.o(AR, (50, -118 + y, 18, 72, -110 + y + a, 18)); g.o(AR2, (78, -128 + y + a, 26)); [g.l(AR0, 3, (62 + j * 9, -140 + y + a), (62 + j * 9, -126 + y + a)) for j in range(4)]; [g.l(AR0, 2, *arco(-6 + j * 5, -40 - j * 22 + y * .5, 20, .3, 2.4, 6)) for j in range(4)]
    [g.f(-84 + (j * 37) % 168, -((j * 53 - t * 60) % 150), 2, (AR2, AR0)[j % 2]) for j in range(26)]
@obj('castelo-areia', 210, 200, 'castelo-de-areia', som='step')
def _(g, t, u):
    """castelo de areia com torres, porta, bandeira e balde"""
    k = min(1, u * .8); T_ = lambda x, w, h: (g.b(x - w / 2, -h * k, w, h * k, AR), g.r(x - w / 2 + 2, -h * k + 2, w * .28, h * k - 4, AR2), [g.b(x - w / 2 - 3 + j * (w + 6) / 3, -h * k - 9, (w + 6) / 4.4, 11, AR) for j in range(3)], [g.r(x - w / 2 + 3, -h * k * q, w - 6, 2, AR0) for q in (.3, .6)])
    g.o(AR0, (-70, -4, 12, 70, -4, 12)); T_(0, 54, 146); T_(-56, 36, 104); T_(56, 36, 104); g.b(-78, -58 * k, 156, 58 * k, AR); [g.b(-78 + j * 23, -66 * k, 14, 10, AR) for j in range(7)]; g.P((86, 58, 40), (-15, 0), (-15, -26 * k), (0, -40 * k), (15, -26 * k), (15, 0)); [g.b(x, -88 * k, 9, 15, (86, 58, 40)) for x in (-60, 51)]; g.b(-6, -122 * k, 12, 18, (86, 58, 40)); g.l('mad', 4, (0, -156 * k), (0, -192 * k), ink=2); w = 4 * sn(t * 6); g.P('verm', (2, -192 * k), (34, -184 * k + w), (2, -172 * k)); g.P('azul', (78, -34), (104, -34), (100, 0), (82, 0)); g.l('white', 2, *arco(91, -34, 11, pi, 2 * pi, 6))
@obj('graos-ponte', 210, 170, 'graos-com-agua', False, 'pop')
def _(g, t, u):
    """grãos de areia de perto, colados por pontinhas de água"""
    k = min(1, u * .8); P_ = [(-62, 30), (0, 40), (62, 30), (-32, -22), (32, -20), (0, -70)]; Q = [(0, 1), (1, 2), (0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (3, 5), (4, 5)]; [g.l((110, 190, 250), 20 * k, P_[a], P_[b], ink=2) for a, b in Q]; [(g.d(x, y, 30, AR), g.e(x - 9, y - 10, 9, 6, AR2, None), [g.f(x + 14 * cs(j * 2.1 + x), y + 13 * sn(j * 2.1 + y), 2.4, AR0) for j in range(4)]) for x, y in P_]; [g.l('white', 2, ((P_[a][0] + P_[b][0]) / 2 - 3, (P_[a][1] + P_[b][1]) / 2 - 3 + sn(t * 3 + a)), ((P_[a][0] + P_[b][0]) / 2 + 3, (P_[a][1] + P_[b][1]) / 2 - 5 + sn(t * 3 + a))) for a, b in Q]
@obj('lagarto-agua', 220, 160, 'lagarto-corre-na-agua', som='splash')
def _(g, t, u):
    """basilisco verde de pé, correndo em cima da água, com respingo"""
    V_, V2 = (84, 180, 90), (170, 220, 130); a = sn(t * 13); y = -4 * abs(a); g.r(-108, -14, 216, 14, (40, 110, 180)); [g.r(-108 + (j * 47 - t * 120) % 210, -12 + (j % 3) * 4, 16, 2, (170, 220, 250)) for j in range(8)]; g.l(V_, 9, (-14, -60 + y), (-50, -50 + y), (-96, -76 + y + 8 * sn(t * 8)), ink=3); g.o(V_, (-10, -64 + y, 14, 20, -98 + y, 13)); g.o(V2, (0, -66 + y, 8, 26, -94 + y, 7)); g.P(V_, (-14, -76 + y), (-6, -102 + y), (8, -108 + y), (10, -90 + y)); g.o(V_, (32, -118 + y, 13, 52, -112 + y, 8)); g.P(V_, (20, -122 + y), (14, -148 + y), (36, -130 + y)); g.z(36, -122 + y, 5, .5); g.l('ink', 2, (42, -108 + y), (58, -108 + y)); g.l(V_, 6, (22, -90 + y), (42, -84 + y + 6 * a), ink=2)
    for s in (-1, 1): q = s * a; x = 4 + 34 * q; g.l(V_, 9, (-4, -58 + y), (10 + 10 * q, -36 + y), (x - 6, -14), ink=3); g.l(V_, 5, (x - 10, -12), (x + 16, -12), ink=2)
    [g.f(-10 - j * 9, -16 - ((t * 90 + j * 21) % 34), 3, ('white', (170, 220, 250))[j % 2]) for j in range(9)]
@obj('passo-agua', 220, 170, 'pe-na-agua', False, 'splash')
def _(g, t, u):
    """três quadros: tapa, empurrão com bolsa de ar, e o pé sai antes de fechar"""
    q = int(t * 1.1) % 3
    for j, n in enumerate(('1 TAPA', '2 EMPURRA', '3 SAI')):
        x = -74 + j * 74; on = j == q; g.b(x - 34, -76, 68, 140, (60, 80, 130) if on else (40, 56, 100)); g.r(x - 32, 0, 64, 62, (60, 140, 210)); V_ = (84, 180, 90); y = (-6, 26, -22)[j] + (2 * sn(t * 10) if on else 0); j and g.P((226, 242, 252), (x - 24, 0), (x + 24, 0), (x + 16, 30 if j == 1 else 22), (x - 16, 30 if j == 1 else 22)); g.l(V_, 8, (x - 6, y - 40), (x, y), ink=3); g.l(V_, 6, (x - 14, y + 2), (x + 20, y + 2), ink=2); j == 0 and [g.l('white', 3, (x + s * 22, -4), (x + s * 30, -18)) for s in (-1, 1)]; j == 2 and _seta(g, 'ouro2', x + 24, -10, x + 24, -44, 5); g.t(n, x, 68, 'ouro2' if on else 'white', 1, True)
FX, FX2 = (226, 212, 172), (186, 168, 124)
@obj('mumia', 150, 210, 'mumia', som='rumble')
def _(g, t, u):
    """múmia enfaixada, de braços pra frente, com uma tira solta"""
    y = 3 * sn(t * 3); a = 5 * sn(t * 2); [g.b(s * 15 - 11, -58, 22, 58, FX) for s in (-1, 1)]; g.b(-32, -128 + y, 64, 76, FX); g.o(FX, (0, -156 + y, 28)); [g.l(FX2, 2, (-30, -122 + j * 12 + y), (30, -116 + j * 12 + y - (j % 2) * 8)) for j in range(6)]; [g.l(FX2, 2, (s * 15 - 10, -50 + j * 12), (s * 15 + 10, -46 + j * 12)) for s in (-1, 1) for j in range(4)]; [g.l(FX2, 2, (-24, -172 + j * 11 + y), (24, -176 + j * 13 + y)) for j in range(4) if j != 1]; g.b(-24, -164 + y, 48, 13, (50, 38, 34)); [g.d(s * 10, -158 + y, 5, 'ouro2') for s in (-1, 1)]; [g.f(s * 10 + 1, -158 + y, 2, 'ink') for s in (-1, 1)]; [(g.l(FX, 15, (s * 28, -114 + y), (s * 34 + 30, -104 + y + a * s), ink=3), g.l(FX2, 2, (s * 34 + 12, -114 + y + a * s), (s * 34 + 14, -98 + y + a * s))) for s in (-1, 1)]; g.l(FX, 5, (-32, -70 + y), (-52, -52 + y), (-48 + a, -26 + y), (-60 + a, -8), ink=2)
@obj('garganta-3d', 210, 180, 'garganta-impressa', som='robo')
def _(g, t, u):
    """tubo da garganta impresso em plástico, com caixinha de som embaixo e a onda saindo"""
    g.b(-60, -40, 76, 40, 'aco'); g.d(-22, -20, 14, 'ink'); g.d(-22, -20, 7 + 2 * abs(sn(t * 12)), 'aco2'); C, C2 = (240, 236, 226), (206, 200, 188); g.l(C, 30, (-22, -42), (-26, -80), (-8, -112), (28, -122), (54, -118), ink=4); g.l(C2, 9, (-22, -44), (-26, -80), (-8, -110), (28, -120), (60, -116)); [g.l((214, 210, 200), 1, (-38, -52 - j * 7), (-10, -52 - j * 7)) for j in range(5)]; g.d(58, -117, 13, (120, 50, 60)); k = (t * .9) % 1; [g.l('ouro2', 4, *arco(58, -117, 20 + (j + k) * 13, -.7, .7, 8)) for j in range(3)]; g.b(-96, -146, 44, 34, 'ouro'); g.t('ÉÉÉ', -74, -136, 'ink', 2); g.l('ink', 3, (-60, -20), (-84, -20), (-84, -112))
@obj('turma-ri', 220, 150, 'gente-rindo', som='pop')
def _(g, t, u, n=3):
    """grupo rindo sem parar, com HA HA subindo; turma-ri(5) = mais gente"""
    n = int(n); X = [0, -46, 46, -84, 84][:n]
    for j, x in reversed(list(enumerate(X))):
        k = 1.05 if j == 0 else .92 if j < 3 else .78; y = -5 * abs(sn(t * 8 + j)); _pessoa(g, x, -2 + y, k, ('verm', 'azul', 'verde', 'ouro', RX)[j], 'ink', ('mad2', 'ink', 'laranja', 'ink', 'mad2')[j], ((-1, 34), (1, 34)), 0, ('sk2', SB, 'sk2', SB, 'sk2')[j]); g.P('white', (x - 5 * k, y - 78 * k), (x + 5 * k, y - 78 * k), (x + 3 * k, y - 72 * k), (x - 3 * k, y - 72 * k)); [g.l((120, 200, 250), 2, (x + s * 11 * k, y - 82 * k), (x + s * 15 * k, y - 76 * k)) for s in (-1, 1)]
    [g.t('HA', -80 + (j * 53) % 164, -122 - ((t * 24 + j * 17) % 28), ('ouro2', 'white')[j % 2], 2, True) for j in range(5)]
@obj('riso-espalha', 210, 170, 'riso-que-pega', False, 'pop')
def _(g, t, u):
    """rede de rostos: o riso começa em três e pula de um para o outro"""
    P_ = [(0, 0), (-26, 14), (22, 18)] + [((44 + 18 * (j % 2)) * 1.25 * cs(j * .57), (44 + 14 * (j % 2)) * sn(j * .57)) for j in range(11)]; k = 3 + int(min(11, max(0, u - .4) * 7)); [g.l('ouro2' if j < k else (90, 104, 150), 2, P_[j % 3], P_[j]) for j in range(3, 14)]
    for j, (x, y) in enumerate(P_): on = j < k; z = 2 * abs(sn(t * 9 + j)) if on else 0; g.d(x, y - z, 13, 'ouro' if on else 'aco'); [g.f(x + s * 5, y - 3 - z, 2, 'ink') for s in (-1, 1)]; g.P('ink', (x - 6, y + 2 - z), (x + 6, y + 2 - z), (x + 3, y + 8 - z), (x - 3, y + 8 - z), borda=None) if on else g.l('ink', 2, (x - 5, y + 5), (x + 5, y + 5))
# ================= alice, moana, kirby, magali =================
@obj('sala-gigante', 220, 200, 'cresceu-na-sala', som='boing')
def _(g, t, u):
    """pessoa que cresce e encolhe dentro de uma salinha"""
    k = .45 + .95 * (.5 - .5 * cs(t * 1.3)); g.b(-104, -196, 208, 196, (150, 110, 160)); [g.b(-98 + (x * 34) + (y % 2) * 0, -38 + y * 18 - 0, 34, 18, ('white', (70, 50, 90))[(x + y) % 2]) for x in range(6) for y in range(2)]; [g.r(-94 + j * 26, -190, 12, 150, (166, 126, 176)) for j in range(8)]; g.b(66, -84, 32, 46, 'mad'); g.d(73, -60, 2, 'ouro'); g.b(-92, -78, 34, 40, 'mad2'); g.b(-98, -84, 46, 8, 'mad'); g.b(-80, -108, 12, 24, (120, 200, 240)); g.b(-78, -114, 8, 7, 'mad2'); _pessoa(g, 6, -8, 1.32 * k, 'azul', 'white', 'ouro2', ((-1, 6), (1, 6)), .1, 'sk2'); [g.l('ouro2', 3, (s * (40 + 14 * k), -100 * k), (s * (52 + 14 * k), -106 * k)) for s in (-1, 1)]
@obj('mao-cresce', 210, 170, 'mao-que-muda', False, 'boing')
def _(g, t, u):
    """a pessoa olha a própria mão, que parece enorme e depois miúda"""
    k = .55 + .75 * (.5 - .5 * cs(t * 1.6)); g.o('sk2', (-66, -8, 30)); g.o('ouro2', (-82, -34, 16, -58, -40, 15)); [g.z(-56 + s * 9, -10, 7, .7) for s in (-1, 1)]; g.o('ink', (-54, 12, 5)); g.b(-90, 26, 48, 40, 'azul'); g.l('azul', 14, (-50, 44), (6, 48), (28, 40 - 10 * k), ink=3); x, y = 46, 14 - 22 * k; g.o('sk2', (x, y, 25 * k)); [g.o('sk2', (x - 16 * k + j * 11 * k, y - 20 * k, 6.5 * k, x - 20 * k + j * 13.5 * k, y - (46 + (j in (1, 2)) * 7) * k, 6 * k)) for j in range(4)]; g.o('sk2', (x - 24 * k, y + 2, 7 * k, x - 38 * k, y - 14 * k, 6 * k)); g.l((190, 120, 86), 2, (x - 12 * k, y + 2), (x + 12 * k, y - 3)); g.l('white', 2, *arco(x, y - 14 * k, 60 * k + 6, -.9, .4, 8))
@obj('canoa-vela', 220, 200, 'canoa-polinesia', som='splash')
def _(g, t, u):
    """canoa dupla com vela vermelha em garra e casinha de palha"""
    y = 4 * sn(t * 1.8); [g.P('mad' if s else 'mad2', (-96 + s * 12, -26 + y - s * 6), (-72 + s * 12, -14 + y - s * 6), (74 + s * 12, -14 + y - s * 6), (100 + s * 8, -34 + y - s * 6), (80 + s * 10, -4 + y - s * 6), (-74 + s * 12, -4 + y - s * 6)) for s in (1, 0)]; g.b(-60, -30 + y, 128, 9, 'mad2'); [g.l('ouro', 2, (-58 + j * 16, -30 + y), (-52 + j * 16, -22 + y)) for j in range(8)]; g.b(26, -56 + y, 34, 26, AM); g.P('ouro', (20, -54 + y), (43, -74 + y), (66, -54 + y)); g.l('mad', 6, (-10, -30 + y), (0, -180 + y), ink=2); w = 5 * sn(t * 2.3); g.P('laranja', (-8, -44 + y), (-74, -128 + y), (-62, -186 + y), (-34 + w, -146 + y), (10 + w, -128 + y), (52 + w, -178 + y), (58, -132 + y)); [g.l('verm', 3, (-6, -60 + y - j * 4), (-60 + j * 34, -160 + y + abs(j - 1.5) * 4)) for j in range(4)]; _pessoa(g, -44, -28 + y, .5, 'verm', 'ink', 'ink', ((-1, 10), (1, -14)), .6, SB); [g.r(-108 + (j * 43 - t * 40) % 210, -4 + (j % 2) * 3, 20, 2, 'white') for j in range(6)]
@obj('bussola-estrelas', 200, 180, 'ceu-de-estrelas', False, 'reveal')
def _(g, t, u):
    """roda de estrelas: cada uma nasce sempre no mesmo ponto do horizonte"""
    g.d(0, 0, 84, 'mad'); g.d(0, 0, 76, (22, 34, 84)); [g.l((70, 90, 160), 1, (0, 0), (74 * cs(j * pi / 8), 74 * sn(j * pi / 8))) for j in range(16)]; [g.P('ouro2', *[(64 * cs(j * pi / 8) + (7 if q % 2 == 0 else 3) * (1 + .3 * sn(t * 4 + j)) * cs(q * pi / 4), 64 * sn(j * pi / 8) + (7 if q % 2 == 0 else 3) * (1 + .3 * sn(t * 4 + j)) * sn(q * pi / 4)) for q in range(8)], borda=None) for j in range(16)]; [g.t(n, x, y, 'white', 2, True) for n, x, y in (('N', 0, -54), ('S', 0, 40), ('L', 46, -6), ('O', -46, -6))]; k = (t * .35) % 1; g.l('ouro2', 2, *[(-30 + 60 * q / 8, 16 - 34 * sn(q / 8 * pi)) for q in range(int(8 * k) + 2)][:9]); g.P('mad2', (-14, 6), (14, 6), (8, 14), (-8, 14)); g.P('laranja', (0, 4), (0, -18), (12, 4))
@obj('ondas-cruzam', 210, 160, 'ilha-e-ondas', False, 'sonar')
def _(g, t, u):
    """vista de cima: as ondas batem na ilha e voltam, e a canoa sente"""
    g.b(-100, -76, 200, 152, (36, 104, 176)); [g.l((130, 196, 240), 2, *[(-98 + ((j * 24 + t * 16) % 196), -72 + q * 18 + 0) for q in range(9)]) for j in range(8)]; [g.l('white', 2, *arco(52, -4, 28 + ((j * 22 + t * 16) % 88), 2.2, 4.1, 10)) for j in range(4)]; g.o(AR2, (54, -4, 24)); g.o(FOLHA2, (56, -8, 14)); [g.l(FOLHA, 4, (56, -14), (56 + 13 * cs(a), -14 + 11 * sn(a) - 4), ink=1) for a in (0, .9, 2.2, 3.1, 4.2, 5.3)]; y = 3 * sn(t * 3); g.P('mad2', (-60, 8 + y), (-28, 8 + y), (-36, 18 + y), (-52, 18 + y)); g.P('laranja', (-44, 5 + y), (-44, -18 + y), (-30, 5 + y))
@obj('bolota-rosa', 210, 170, 'bola-que-engole', som='whoosh')
def _(g, t, u):
    """bolota rosa nossa sugando tudo com a boca aberta"""
    y = 2 * sn(t * 20); [(g.l(RX, 5, (-58 + x, -100 + y), (-64 + x * 1.5, -126 + y), ink=2), g.d(-64 + x * 1.5, -130 + y, 7, 'ouro2')) for x in (-8, 16)]; [g.o(RX, (-52 + s * 26, -10, 15, -40 + s * 26, -8, 12)) for s in (-1, 1)]; g.o(RS, (-86, -62 + y, 13)); g.o(RS, (-46, -64 + y, 50)); g.o((255, 176, 206), (-58, -82 + y, 20)); g.o((90, 20, 40), (-18, -54 + y, 24)); g.o((230, 90, 110), (-14, -42 + y, 11)); [g.P('ink', (-46 + s * 9, -102 + y), (-40 + s * 9, -102 + y), (-40 + s * 9, -82 + y), (-46 + s * 9, -82 + y)) for s in (-1, 1)]; [g.f(-43 + s * 9, -97 + y, 2, 'white') for s in (-1, 1)]; [g.o(RX2, (x, z + y, 6)) for x, z in ((-80, -40), (-64, -28), (-46, -24))]
    for j in range(4): q = (t * .8 + j * .25) % 1; x = 104 - 108 * q; z = -54 + (30 * (j - 1.5)) * (1 - q); s_ = 1.1 - .8 * q; (g.d(x, z, 11 * s_, 'verm'), g.l(FOLHA2, 3, (x, z - 10 * s_), (x + 5 * s_, z - 17 * s_))) if j % 2 else (g.b(x - 10 * s_, z - 10 * s_, 20 * s_, 20 * s_, 'mad2'), g.l('mad', 2, (x - 8 * s_, z - 8 * s_), (x + 8 * s_, z + 8 * s_)))
    [g.l('white', 2, (100 - (t * 130 + j * 30) % 90, -54 + (j - 2.5) * 17), (112 - (t * 130 + j * 30) % 90, -54 + (j - 2.5) * 19)) for j in range(6)]
@obj('engolidor', 220, 170, 'engolidor-negro', False, 'reveal')
def _(g, t, u):
    """peixe preto do fundo do mar com a barriga de balão transparente e um peixão dobrado dentro"""
    C = (54, 46, 78); y = 3 * sn(t * 1.8); k = min(1, u * .7); g.o((176, 160, 200), (6, 34 + y, 26 + 22 * k, 28, 36 + y, 22 + 20 * k)); g.o((150, 180, 190), (-6, 26 + y, 16 * k, 34, 22 + y, 16 * k)); g.o((150, 180, 190), (42, 44 + y, 14 * k, 4, 56 + y, 13 * k)); g.d(-10, 22 + y, 4 * k, 'white'); g.l((110, 140, 150), 2, (4, 24 + y), (34, 22 + y)); g.o(C, (-56, -22 + y, 26, 40, -24 + y, 15)); g.P(C, (46, -36 + y), (88, -52 + y + 6 * sn(t * 4)), (78, -24 + y), (90, 0 + y + 6 * sn(t * 4)), (46, -12 + y)); g.P(C, (-10, -36 + y), (8, -62 + y), (26, -34 + y)); g.P(C, (-84, -12 + y), (-28, -4 + y), (-40, 10 + y), (-76, 4 + y)); g.l((120, 30, 40), 4, (-82, -13 + y), (-34, -8 + y)); [g.P('white', (-80 + j * 8, -15 + y), (-75 + j * 8, -14 + y), (-78 + j * 8, -3 + y), borda=None) for j in range(6)]; g.d(-60, -32 + y, 8, 'ouro2'); g.d(-61, -32 + y, 4, 'ink'); [g.d(-94 - j * 4, -30 - (t * 22 + j * 18) % 44, 2 + j, (190, 230, 255)) for j in range(3)]
@obj('melancia', 210, 170, 'melancia', som='pop')
def _(g, t, u):
    """melancia inteira e fatia grande com mordidas aparecendo"""
    k = int(u * 1.6) % 6; V_ = (60, 150, 80); g.o(V_, (-50, -48, 44, -36, -48, 44)); [g.l((36, 100, 54), 7, *arco(-44, -48, 44, -1.2 + j * .52 + pi / 2 - .5, -1.2 + j * .52 + pi / 2 - .1, 3)) for j in range(0)]; [g.l((34, 96, 52), 6, (-76 + j * 16, -78 + abs(j - 2) * 6), (-80 + j * 18 + 4 * sn(j), -48), (-76 + j * 16, -16 - abs(j - 2) * 6)) for j in range(5)]; g.l('mad', 5, (-44, -90), (-36, -106), ink=2); g.e(-62, -72, 12, 7, (120, 200, 130), None)
    g.P(V_, (2, -30), (104, -30), (92, 0), (14, 0)); g.P('white', (6, -34), (100, -34), (90, -8), (16, -8)); g.P((236, 72, 84), (12, -38), (94, -38), (53, -132)); [g.e(x, y, 3, 5, 'ink', None) for x, y in ((36, -54), (54, -58), (72, -54), (46, -78), (62, -80), (54, -102))]
@obj('estomago', 200, 200, 'estomago-enche', som='bubble')
def _(g, t, u, l=2):
    """estômago que estica com a comida, com os litros marcados: estomago(4)"""
    l = float(str(l).replace(',', '.')); k = .62 + .11 * l * min(1, u * .7) * 1.0; y = 2 * sn(t * 3); C, C2 = (232, 130, 120), (250, 176, 160); g.l(C, 15, (12, -196), (14, -160 + y), ink=3); g.o(C, (22 - 10 * k, -110 + y, 52 * k, -6 - 24 * k, -70 + y, 44 * k)); g.l(C, 15, (-34 * k - 14, -52 + y), (-74 * k - 4, -44 + y), (-72 * k - 6, -8), ink=3); g.o(C2, (30 - 6 * k, -126 + y, 22 * k)); N = int(3 + l * 4 * min(1, u * .7)); [(g.o((236, 72, 84), (10 + 34 * k * cs(j * 2.4) * (.4 + (j % 3) * .28) - 8, -84 + 30 * k * sn(j * 2.4) * (.4 + (j % 3) * .28) + y + 2 * sn(t * 4 + j), 8)), g.f(8 + 34 * k * cs(j * 2.4) * (.4 + (j % 3) * .28) - 8, -84 + 30 * k * sn(j * 2.4) * (.4 + (j % 3) * .28) + y + 2 * sn(t * 4 + j), 2, 'ink')) for j in range(N)]; g.b(44, -40, 54, 28, 'ink'); g.t(f'{l:g} L'.replace('.', ','), 71, -33, 'ouro2', 2)

# ================= sereia, yeti, ness, anaconda =================
@obj('sereia-lenda', 200, 200, 'sereia-na-pedra', som='splash')
def _(g, t, u):
    """sereia sentada na pedra, penteando o cabelo, com cauda de escamas"""
    V_, V2 = (50, 170, 150), (130, 230, 200); g.o(PEDRA, (-30, -22, 30, 30, -18, 26)); g.o(PEDRA2, (-34, -34, 12)); [g.r(-104 + (j * 43 + t * 20) % 200, -4 + (j % 2) * 2, 22, 2, 'white') for j in range(7)]; w = 8 * sn(t * 2); C = (190, 60, 50); g.o(C, (-14, -136, 24, -24, -84, 16)); g.o('sk2', (0, -96, 17, -2, -72, 14)); g.l(V_, 27, (-2, -62), (28, -50), (54, -30), (78, -44 + w), ink=3); [g.l(V2, 2, *arco(10 + j * 14, -56 + j * 8, 9, .2, 2.4, 5)) for j in range(4)]; g.P(V2, (76, -42 + w), (82, -84 + w), (92, -64 + w), (106, -74 + w), (100, -36 + w)); g.o(RX, (-7, -92, 7)); g.o(RX, (8, -92, 7)); g.o('sk2', (0, -132, 20)); g.o(C, (-10, -148, 13, 8, -150, 11)); [g.z(s * 8, -132, 5, .3, int(t * 1.6) % 6 == 0) for s in (-1, 1)]; g.l('ink', 2, (-5, -121), (0, -119), (5, -121)); g.l('sk2', 8, (14, -100), (38, -110), (26, -140 + 6 * sn(t * 4)), ink=2); g.b(16, -150 + 6 * sn(t * 4), 20, 6, 'ouro2'); [g.l('ouro2', 1, (18 + j * 4, -145 + 6 * sn(t * 4)), (18 + j * 4, -137 + 6 * sn(t * 4))) for j in range(5)]; g.l('sk2', 8, (-14, -100), (-32, -78), (-34, -48), ink=2)
@obj('peixe-boi', 220, 140, 'peixe-boi', False, 'bubble')
def _(g, t, u):
    """peixe-boi gordinho de frente e de lado, com focinho de bigode e cauda redonda"""
    C, C2 = (138, 140, 150), (184, 184, 190); y = 5 * sn(t * 1.5); g.o(C, (60, 4 + y, 16, 88, -2 + y + 8 * sn(t * 2), 18)); g.o(C, (-30, y, 42, 28, 2 + y, 34)); g.o(C, (-68, -4 + y, 27)); g.o(C2, (-86, 8 + y, 18)); [g.f(-94 + (j % 3) * 7, 4 + (j // 3) * 7 + y, 1.6, 'ink') for j in range(6)]; [g.e(-92 + s * 5, -4 + y, 3, 2, 'ink', None) for s in (-1, 1)]; g.z(-64, -14 + y, 5, -.3, int(t * 1.2) % 5 == 0); g.l('ink', 2, (-98, 19 + y), (-84, 23 + y), (-74, 18 + y)); g.o(C, (-34, 34 + y, 11, -48 + 5 * sn(t * 2), 58 + y, 9)); [g.l(C2, 2, *arco(-20 + j * 20, 0 + y, 24, -.6, .6, 5)) for j in range(4)]; [g.o(FOLHA, (6 + j * 14, -36 + y, 5)) for j in range(3)]; [g.d(-106, -20 - (t * 24 + j * 18) % 50, 2 + j, (190, 230, 255)) for j in range(3)]
@obj('mergulha-povo', 210, 200, 'mergulhador-bajau', False, 'bubble')
def _(g, t, u):
    """mergulhador de oculinhos de madeira descendo com arpão até o recife"""
    y = 6 * sn(t * 1.4); a = 8 * sn(t * 5); [g.l((90, 150, 210), 2, (-90 + j * 40, -96), (-104 + j * 40, 70)) for j in range(5)]; g.o((230, 110, 120), (-70, 82, 16, -46, 86, 12)); g.o(FOLHA, (70, 84, 15, 88, 88, 11)); g.o('ouro', (24, 88, 12)); g.l(SB, 13, (32, -50 + y), (52, -70 + y + a), (74, -84 + y - a), ink=3); g.l(SB, 13, (28, -44 + y), (56, -52 + y - a), (84, -58 + y + a), ink=3); g.b(12, -62 + y, 26, 26, 'verm'); g.l(SB, 26, (20, -44 + y), (-14, -8 + y), ink=3); g.o(SB, (-32, 14 + y, 17)); g.o('ink', (-24, 4 + y, 13)); g.b(-48, 12 + y, 24, 11, 'mad2'); [g.f(-42 + j * 11, 17 + y, 4, (150, 220, 250)) for j in range(2)]; g.l(SB, 10, (-16, 0 + y), (-46, 34 + y), (-64, 40 + y), ink=2); g.l('mad2', 4, (-36, 22 + y), (-94, 60 + y), ink=2); g.P('aco2', (-94, 54 + y), (-90, 66 + y), (-104, 68 + y)); [g.d(-40 + 4 * sn(j + t), 0 - (t * 30 + j * 20) % 70, 2 + j % 3, (200, 236, 255)) for j in range(4)]
@obj('baco-bajau', 210, 160, 'baco-maior', False, 'heart')
def _(g, t, u):
    """dois baços lado a lado: o comum e o 50% maior de quem mergulha"""
    for x, k, n, c in ((-58, .8, 'COMUM', 'white'), (48, 1.2, '50% MAIOR', 'ouro2')): q = 1 - .1 * abs(sn(t * 3)); g.o((150, 50, 80), (x - 6 * k, -28 * k * q, 24 * k * q, x + 8 * k, 14 * k * q, 22 * k * q)); g.o((196, 90, 116), (x - 12 * k, -30 * k * q, 9 * k)); g.l('verm', 4, (x + 26 * k, -6), (x + 40 * k, -14), ink=2); g.l('azul', 4, (x + 26 * k, 2), (x + 40 * k, 6), ink=2); g.t(n, x, 58, c, 1, True)
    [g.d(80 + (t * 26 + j * 9) % 24, -30 - j * 8, 3, 'verm') for j in range(3)]
@obj('pe-grande', 190, 210, 'abominavel', som='rumble')
def _(g, t, u):
    """homem das neves peludo, de braços compridos, andando na neve"""
    C, C2 = (226, 232, 242), (176, 190, 214); a = 8 * sn(t * 3); y = 3 * abs(sn(t * 3)); [g.o(C, (s * 24 + s * a * .3, -44 - y, 18, s * 26 + a * s, -14, 16)) for s in (-1, 1)]; [g.o((90, 110, 150), (s * 26 + a * s + 6, -5, 14, s * 26 + a * s + 14, -5, 9)) for s in (-1, 1)]; [(g.o(C, (s * 50, -128 - y, 19, s * 66 - a, -70 - y, 15)), g.o((90, 110, 150), (s * 68 - a, -50 - y, 12))) for s in (-1, 1)]; g.o(C, (0, -78 - y, 40, 0, -124 - y, 46)); g.o(C, (0, -172 - y, 30)); g.o((120, 140, 180), (2, -166 - y, 20)); [g.z(2 + s * 9, -172 - y, 6, .4) for s in (-1, 1)]; g.o('ink', (2, -156 - y, 7)); [g.P('white', (-2 + j * 5, -162 - y), (2 + j * 5, -162 - y), (0 + j * 5, -156 - y), borda=None) for j in range(2)]; [g.l(C2, 2, (-34 + (j * 23) % 68, -140 + (j * 31) % 90 - y), (-37 + (j * 23) % 68, -130 + (j * 31) % 90 - y)) for j in range(16)]; [g.P(C, (s * 18, -196 - y), (s * 26, -212 - y), (s * 30, -186 - y)) for s in (-1, 1)]; [g.f(-90 + (j * 41) % 180 + 6 * sn(t + j), -((j * 47 - t * 34) % 190), 2, 'white') for j in range(18)]
@obj('pistas-lab', 210, 170, 'amostras-do-yeti', som='pop')
def _(g, t, u):
    """nove potinhos: oito viram urso, um vira cachorro"""
    k = int(max(0, u - .3) * 5)
    for j in range(9):
        x, y = -72 + (j % 5) * 36 + (18 if j > 4 else 0), -100 + (j // 5) * 66; g.b(x - 14, y - 26, 28, 44, (190, 220, 236)); g.b(x - 15, y - 34, 30, 10, 'azul'); C = PU if j < 8 else (240, 220, 180)
        if j < k: g.o(C, (x, y - 4, 10)); [g.o(C, (x + s * 8, y - 13, 4)) if j < 8 else g.o('mad2', (x + s * 10, y - 6, 4, x + s * 11, y + 2, 4)) for s in (-1, 1)]; g.o('white', (x, y, 5)); g.f(x, y - 2, 2, 'ink'); [g.f(x + s * 4, y - 7, 1.4, 'ink') for s in (-1, 1)]
        else: [g.l('mad', 1, (x - 6 + q * 4, y + 12), (x - 8 + q * 5, y - 10)) for q in range(4)]
    g.b(-96, -8, 192, 8, 'mad2')
@obj('monstro-lago', 220, 180, 'pescocudo', som='splash')
def _(g, t, u):
    """bicho de pescoço comprido saindo do lago, com corcovas e neblina"""
    C, C2 = (62, 110, 100), (140, 186, 150); y = 5 * sn(t * 1.4); g.o(C, (34, 6 + y, 34, 34, -8 + y, 32)); g.o(C, (84, 8 + y, 22)); g.l(C, 23, (-10, 0 + y), (-30, -52 + y), (-24, -100 + y), (-34, -130 + y), ink=4); [g.l(C2, 3, (-34 + j * 1.5, -30 - j * 17 + y), (-22 + j * 1.5, -27 - j * 17 + y)) for j in range(5)]; g.o(C, (-40, -138 + y, 17, -62, -132 + y, 11)); g.z(-44, -144 + y, 6, -.4, int(t * 1.3) % 6 == 0); g.l('ink', 2, (-72, -128 + y), (-52, -126 + y)); [g.e(26 + j * 14, -30 + y + (j % 2) * 7, 5, 3, C2, None) for j in range(4)]; g.r(-108, -6, 216, 12, (30, 70, 96)); [g.r(-106 + (j * 41 + t * 18) % 200, -5 + (j % 3) * 3, 24, 2, (150, 190, 210)) for j in range(9)]
@obj('copo-dna', 200, 190, 'dna-na-agua', som='bubble')
def _(g, t, u):
    """frasco de água do lago e, na lupa, fitas de DNA de cada bicho"""
    g.P((180, 220, 240), (-84, -160), (-44, -160), (-44, -120), (-22, -10), (-106, -10), (-84, -120)); g.P((60, 130, 170), (-80, -92 + 2 * sn(t * 3)), (-46, -92 - 2 * sn(t * 3)), (-26, -14), (-102, -14), borda=None); g.b(-90, -170, 52, 13, 'mad2'); [g.f(-84 + (j * 19) % 42, -24 - (j * 23 + t * 14) % 58, 2, ('ouro2', 'white', 'verde')[j % 3]) for j in range(12)]; g.l('mad', 9, (70, -40), (98, -4), ink=3); g.d(38, -94, 58, 'ouro'); g.d(38, -94, 50, (24, 50, 90))
    for q, c in ((-26, 'verde'), (2, 'ouro2'), (30, 'laranja')): [(g.l('white', 1, (38 + q + 8 * sn(j * .8 + t * 2), -128 + j * 8), (38 + q - 8 * sn(j * .8 + t * 2), -128 + j * 8)), g.f(38 + q + 8 * sn(j * .8 + t * 2), -128 + j * 8, 2.6, c), g.f(38 + q - 8 * sn(j * .8 + t * 2), -128 + j * 8, 2.6, 'white')) for j in range(9)]
@obj('enguia', 220, 130, 'enguia', False, 'bubble')
def _(g, t, u):
    """enguia comprida ondulando"""
    C, C2 = (92, 100, 60), (196, 190, 120); P_ = [(-78 + j * 17, 20 * sn(j * .75 - t * 4)) for j in range(11)]; [g.l((60, 68, 40), 25 - j * 1.4, P_[j], P_[j + 1]) for j in range(10)]; [g.l(C, 19 - j * 1.3, P_[j], P_[j + 1]) for j in range(10)]; [g.l(C2, max(1, 6 - j * .5), (P_[j][0], P_[j][1] + 5), (P_[j + 1][0], P_[j + 1][1] + 5)) for j in range(9)]; x, y = P_[0]; g.o(C, (x - 6, y, 14, x - 20, y + 2, 9)); g.z(x - 10, y - 5, 5, -.3); g.l('ink', 2, (x - 30, y + 5), (x - 14, y + 7)); [g.d(x - 32 - j * 3, y - 14 - (t * 22 + j * 14) % 40, 2 + j, (190, 230, 255)) for j in range(3)]
@obj('sucuri', 220, 200, 'cobra-gigante', som='rumble')
def _(g, t, u):
    """sucuri enrolada, com manchas e cabeça erguida mostrando a língua"""
    C, C2 = (112, 138, 62), (206, 196, 112); 
    for j, (rx, y) in enumerate(((92, -22), (76, -52), (58, -80))): b = sn(t * 1.6 + j) * 2; g.o(C, (-rx + 22, y + b, 21, rx - 22, y + b, 21)); [g.e(-rx + 26 + q * 24, y - 4 + b, 8, 7, (44, 52, 30), None) for q in range(int((rx * 2 - 40) / 24) + 1)]; g.r(-rx + 20, y + 12 + b, rx * 2 - 40, 5, C2)
    a = 6 * sn(t * 1.8); g.l(C, 26, (30, -96), (46 + a * .4, -132), (14 + a, -156), ink=4); g.o(C, (4 + a, -164, 20, -26 + a, -156, 14)); g.l((44, 52, 30), 4, (-30 + a, -158), (12 + a, -170)); g.z(-6 + a, -170, 6, -.4); g.l('ink', 3, (-40 + a, -150), (-10 + a, -148)); int(t * 3) % 3 and g.l('verm', 3, (-40 + a, -152), (-58 + a, -150), (-66 + a, -156)) ; int(t * 3) % 3 and g.l('verm', 3, (-58 + a, -150), (-66 + a, -144))
@obj('cobra-aperta', 210, 170, 'aperto-da-cobra', False, 'heart')
def _(g, t, u):
    """anéis da cobra apertando e o sangue parando no vaso"""
    k = min(1, u * .6); C = (112, 138, 62); h = 26 - 18 * k; g.b(-104, -h - 5, 208, h * 2 + 10, (190, 60, 70)); g.r(-104, -h, 208, h * 2, (110, 20, 36)); v = 60 * (1 - k); [g.d(-98 + (j * 27 + t * v) % 196, (-1) ** j * h * .4, 7, 'verm') for j in range(7)]
    for x in (-64, -8, 48): y = h + 26; g.o(C, (x, -y - 6, 21)); g.o(C, (x, y + 6, 21)); [(g.e(x, s * (y + 4), 8, 7, (44, 52, 30), None), _seta(g, 'ouro2', x + 28, s * (y + 26), x + 28, s * (h + 12), 6)) for s in (-1, 1)]
    k > .9 and g.t('PAROU', 0, -8, 'white', 2, True)
@obj('cobras-regua', 220, 160, 'maiores-cobras', False, 'reveal')
def _(g, t, u):
    """sucuri recorde e a cobra pré-histórica na mesma escala de uma pessoa"""
    k = min(1, u * .8); s_ = 15; 
    for y, L, c, w in ((-26, 8.4, (112, 138, 62), 9), (34, 13, (150, 90, 60), 15)): n = int(24 * k) + 2; P_ = [(-100 + L * s_ * j / 25, y + 5 * sn(j * .7 - t * 3)) for j in range(n)]; [g.l('ink', w + 3, P_[j], P_[j + 1]) for j in range(n - 1)]; [g.l(c, w, P_[j], P_[j + 1]) for j in range(n - 1)]; g.o(c, (P_[-1][0] + 4, P_[-1][1], w * .75)); g.f(P_[-1][0] + 7, P_[-1][1] - 3, 2, 'white')
    g.t('SUCURI: 8,4 M', -46, -54, 'white', 1, True); g.t('PRÉ-HISTÓRICA: 13 M', -30, 8, 'ouro2', 1, True); g.b(-100, 66, 1.7 * s_, 7, 'azul'); g.o('sk2', (-100 + 1.7 * s_, 69, 5)); g.t('VOCÊ', -46, 66, 'white', 1, True)
@obj('titanoboa', 220, 190, 'cobra-pre-historica', som='rumble')
def _(g, t, u):
    """cobra enorme passando por uma porta, com o corpo da altura da cintura"""
    C, C2 = (150, 90, 60), (226, 180, 120); g.b(-34, -178, 100, 178, 'mad'); g.b(-24, -168, 80, 168, (30, 26, 50)); a = 4 * sn(t * 2); g.o(C, (36, -34, 34, 10, -34 + a * .3, 35)); g.o(C, (-30, -36 + a, 34, -58, -40 + a, 28)); [g.e(-20 + j * 20, -44, 9, 12, (90, 48, 36), None) for j in range(4)]; g.r(-40, -10 + a * .3, 90, 5, C2); g.z(-58, -54 + a, 9, -.4); g.l('ink', 4, (-86, -30 + a), (-52, -24 + a)); int(t * 3) % 3 and g.l('verm', 4, (-86, -32 + a), (-104, -30 + a)); _pessoa(g, 88, 0, .92, 'azul', 'ink', 'mad2', ((-1, -24), (1, -24)), -.5)
# ================= fantasma, pinguim, arara =================
@obj('fantasminha', 160, 200, 'assombracao', False, 'whoosh')
def _(g, t, u):
    """fantasma nosso de lençol flutuando, com brilho"""
    y = 7 * sn(t * 2); g.h(0, y, 88, (150, 220, 255), .45); C = (236, 244, 255); g.o(C, (0, -40 + y, 44, 0, 14 + y, 52)); g.b(-51, 12 + y, 102, 40, C); g.r(-49, 0 + y, 98, 46, C); [g.P(C, (-51 + j * 20.4, 48 + y), (-30.6 + j * 20.4, 48 + y), (-41 + j * 20.4, 72 + y + 5 * sn(t * 5 + j))) for j in range(5)]; g.r(-49, 40 + y, 98, 10, C); [g.o('ink', (s * 17, -40 + y, 9, s * 17, -34 + y, 9)) for s in (-1, 1)]; [g.f(s * 17 - 3, -44 + y, 3, 'white') for s in (-1, 1)]; g.o('ink', (0, -8 + y, 9, 0, 0 + y, 9)); [g.o(C, (s * 52, -10 + y, 13, s * 72, -26 + y - 6 * sn(t * 4), 10)) for s in (-1, 1)]; [g.l((180, 206, 236), 2, (-28 + j * 18, 16 + y), (-30 + j * 18, 44 + y)) for j in range(4)]
@obj('ventilador-som', 210, 180, 'ventilador-que-treme', som='rumble')
def _(g, t, u):
    """ventilador antigo soltando ondas largas que ninguém ouve"""
    g.b(-88, -12, 60, 12, 'aco'); g.b(-64, -60, 12, 50, 'aco2'); g.d(-58, -104, 46, 'aco'); g.d(-58, -104, 40, (40, 48, 74)); [g.P('aco2', (-58, -104), *[(-58 + 36 * cs(t * 9 + j * 2 * pi / 3 + q), -104 + 36 * sn(t * 9 + j * 2 * pi / 3 + q)) for q in (0, .35, .7)]) for j in range(3)]; g.d(-58, -104, 9, 'ouro'); [g.d(-58, -104, r, None, 'aco2') if 0 else g.l('aco2', 1, *arco(-58, -104, r, 0, 2 * pi, 18)) for r in (22, 32)]; k = (t * .5) % 1; [g.l('ouro2', 4, *arco(-58, -104, 60 + (j + k) * 32, -.65, .65, 9)) for j in range(3)]; g.t('19 HZ', 56, -28, 'ouro2', 2, True); g.t('VOCÊ NÃO OUVE', 46, -8, 'white', 1, True)
@obj('fornalha', 200, 200, 'fornalha-velha', som='rumble')
def _(g, t, u):
    """fornalha de porão com cano rachado vazando gás para o quarto de cima"""
    g.b(-100, -104, 200, 8, 'mad'); g.b(-78, -70, 74, 70, 'aco'); g.b(-64, -50, 46, 32, (60, 30, 30)); [g.o(('laranja', 'ouro2')[j % 2], (-54 + j * 12, -26 - 4 * abs(sn(t * 7 + j)), 7 - (j % 2) * 2)) for j in range(4)]; [g.l('aco2', 3, (-60 + j * 12, -50), (-60 + j * 12, -18)) for j in range(4)]; g.l('aco2', 15, (-20, -70), (-20, -88), (40, -88), (40, -196), ink=3); g.P('ink', (34, -128), (46, -140), (38, -148), (47, -156), (42, -138), (36, -122), borda=None); [g.o((150, 160, 130), (54 + ((t * 18 + j * 13) % 40), -140 - ((t * 12 + j * 9) % 34), 6 + j % 3)) for j in range(5)]; g.b(-96, -132, 84, 14, 'mad2'); g.b(-96, -146, 78, 16, 'azul'); g.o('sk2', (-82, -152, 10)); g.o('mad2', (-86, -160, 7)); g.l('ink', 2, (-82, -151), (-76, -150)); g.t('GÁS', 74, -190, 'ouro2', 2, True)
@obj('ve-no-canto', 210, 170, 'vulto-no-canto', False, 'reveal')
def _(g, t, u):
    """olho de perto tremendo e um vulto cinza no canto da vista"""
    a = 1.6 * sn(t * 40); g.P('white', (-70 + a, 0), (-30 + a, -38), (20 + a, -40), (56 + a, 0), (18 + a, 34), (-32 + a, 32)); g.d(-6 + a, -2, 27, (70, 130, 190)); [g.l((40, 80, 140), 2, (-6 + a + 13 * cs(j * .7), -2 + 13 * sn(j * .7)), (-6 + a + 24 * cs(j * .7), -2 + 24 * sn(j * .7))) for j in range(9)]; g.d(-6 + a, -2, 13, 'ink'); g.d(-13 + a, -9, 5, 'white'); g.l('sk2', 10, (-78, -14), (-30, -54), (22, -56), (64, -14), ink=2); [g.l('ink', 3, (-40 + j * 18, -56 - (j in (1, 2, 3)) * 3), (-46 + j * 20, -70 - (j in (1, 2, 3)) * 4)) for j in range(5)]; k = .5 + .5 * sn(t * 2); g.o((120, 126, 146), (86, -22, 12 + 3 * k)); g.o((120, 126, 146), (86, 14, 16 + 3 * k, 86, 34, 18)); [g.l('ouro2', 2, (62, -40 + j * 20), (70, -42 + j * 20)) for j in range(4)]
@obj('pinguim-cochila', 200, 200, 'pinguim-piscando', som='pop')
def _(g, t, u):
    """pinguim no ninho de pedrinhas, cabeceando de sono, com contador de 4 s"""
    P_ = (36, 40, 62); d = (t * .45) % 1; dorme = d < .5; y = 10 * (abs(sn(d * 2 * pi)) if dorme else 0); [g.o((PEDRA, PEDRA2)[j % 2], (-52 + j * 13, -6 - (j % 2) * 5, 9)) for j in range(9)]; g.o(P_, (0, -56, 38, 0, -92, 33)); g.o('white', (2, -52, 28, 2, -82, 22)); [g.o(P_, (s * 38, -92, 9, s * 48, -52 - (0 if dorme else 6 * sn(t * 8)), 8)) for s in (-1, 1)]; [g.o('laranja', (s * 15, -14, 9)) for s in (-1, 1)]; g.o(P_, (0, -142 + y, 28)); g.o('white', (6, -136 + y, 20)); g.l(P_, 3, (-14, -128 + y), (6, -118 + y), (24, -130 + y)); g.P('laranja', (20, -140 + y), (44, -132 + y), (20, -128 + y)); g.z(8, -144 + y, 7, .3, dorme); dorme and [g.t('Z', 46 + j * 14, -164 - j * 14 - 4 * sn(t * 3 + j), 'white', 1 + j, True) for j in range(3)]; g.b(-98, -184, 62, 30, 'ink'); g.t(f'{1 + int(d * 8) % 4} S' if dorme else 'ACORDA', -67, -176, 'ouro2', 2 if dorme else 1)
@obj('colonia', 220, 180, 'colonia-de-pinguins', som='pop')
def _(g, t, u):
    """colônia de pinguins vista de frente e a ave ladra rondando"""
    P_ = (36, 40, 62)
    for r in range(3):
        for j in range(6 - r): x = -86 + r * 17 + j * 34; y = -14 - (2 - r) * 0 - r * 38 + 60 - 60; k = .8 - r * .08; q = 2 * sn(t * 4 + j * 2 + r); y = -r * 38; dorme = int(t * 2 + j * 1.7 + r) % 3 == 0; g.o(P_, (x, y - 24 * k, 17 * k)); g.o('white', (x + 1, y - 22 * k, 12 * k)); g.o(P_, (x, y - 50 * k + q, 13 * k)); g.o('white', (x + 3, y - 48 * k + q, 9 * k)); g.P('laranja', (x + 9 * k, y - 50 * k + q), (x + 20 * k, y - 47 * k + q), (x + 9 * k, y - 44 * k + q)); g.l('ink', 2, (x + 1, y - 51 * k + q), (x + 6, y - 51 * k + q)) if dorme else g.f(x + 4, y - 51 * k + q, 2, 'ink')
    x = 60 * sn(t * .8); y = -160 + 6 * sn(t * 3); f = 14 * sn(t * 7); C = (110, 84, 64); [g.P(C, (x, y - 6), (x + s * 30, y - 18 - f), (x + s * 56, y - 4 - f), (x + s * 28, y + 6)) for s in (-1, 1)]; g.o(C, (x, y, 11)); g.o(C, (x + 13, y - 5, 8)); g.P('ink', (x + 20, y - 7), (x + 30, y - 1), (x + 20, y - 1))
@obj('arara-azul', 190, 210, 'ararinha-azul', som='pop')
def _(g, t, u):
    """ararinha azul nossa num galho, abrindo as asas"""
    A_, A2, A0 = (60, 120, 210), (130, 180, 236), (36, 76, 156); y = 2 * sn(t * 3); k = max(0, sn(t * 1.5)); g.l('mad', 13, (-98, -40), (98, -32), ink=3); [g.o(FOLHA, (x, z, 8, x + 9, z - 6, 6)) for x, z in ((-84, -52), (78, -46), (60, -22))]; g.P(A0, (-12, -50), (14, -48), (8, 4), (-2, 14), (-10, 2)); [g.P((A_, A0)[j % 2], (s * 24, -120 + y + j * 8), (s * (34 + 52 * k - j * 7), -128 + y - 34 * k + j * 22), (s * (26 + 34 * k - j * 5), -84 + y + j * 14), (s * 20, -74 + y)) for s in (-1, 1) for j in range(3)]; g.o(A_, (0, -92 + y, 28, 0, -66 + y, 21)); g.o(A2, (0, -86 + y, 17)); g.o(A_, (0, -136 + y, 27)); g.o(A2, (0, -150 + y, 16)); g.o((60, 60, 84), (4, -134 + y, 14)); g.z(-6, -142 + y, 7, .3, int(t * 1.4) % 6 == 0); g.P('ink', (8, -146 + y), (34, -136 + y), (24, -114 + y), (12, -124 + y)); [g.l('aco', 5, (s * 9, -48), (s * 9, -34), ink=2) for s in (-1, 1)]
@obj('pena-azul', 210, 180, 'pena-por-dentro', False, 'reveal')
def _(g, t, u):
    """pena azul e o zoom: bolhinhas de ar que só devolvem a luz azul"""
    A_ = (60, 120, 210); g.P(A_, (-94, 62), (-100, 10), (-74, -56), (-52, -76), (-46, -40), (-62, 24)); g.l('white', 3, (-92, 76), (-84, 20), (-54, -72)); [g.l((130, 180, 236), 1, (-88 + j * 6, 34 - j * 18), (-100 + j * 8, 16 - j * 18)) for j in range(6)]; g.d(36, 0, 62, 'ouro'); g.d(36, 0, 55, (70, 48, 40)); [g.d(8 + (j % 4) * 18 + (j // 4 % 2) * 8, 2 + (j // 4) * 15, 7, (214, 190, 150)) for j in range(12) if (8 + (j % 4) * 18 + (j // 4 % 2) * 8 - 36) ** 2 + (2 + (j // 4) * 15) ** 2 < 2500]; k = (t * .6) % 1
    for j, c in enumerate(('verm', 'verde', (90, 160, 255))): x = 12 + j * 22; g.l(c, 4, (x, -48), (x, -48 + 46 * min(1, k * 2)), ink=1); (j == 2 and k > .5) and _seta(g, c, x + 6, -4, x + 26, -4 - 60 * (k - .5) * 2, 6); (j < 2 and k > .5) and g.l((130, 90, 60), 3, (x, 4), (x, 4 + 40 * (k - .5) * 2))
@obj('pena-contraluz', 200, 180, 'pena-contra-luz', False, 'reveal')
def _(g, t, u):
    """a mesma pena: de frente azul, contra a luz marrom"""
    for x, c, c2 in ((-52, (60, 120, 210), (130, 180, 236)), (52, (120, 86, 62), (170, 130, 96))): x == 52 and (g.h(x, -10, 66, 'ouro2', .7), g.d(x, -10, 48, (255, 236, 160), None)); g.P(c, (x - 12, 56), (x - 24, 6), (x - 8, -58), (x + 8, -76), (x + 20, -40), (x + 12, 26)); g.l('white', 3, (x - 6, 72), (x - 2, 0), (x + 7, -70)); [g.l(c2, 2, (x - 3 + j, 34 - j * 18), (x - 18 + j * 2, 20 - j * 18)) for j in range(5)]; [g.l(c2, 2, (x + j, 30 - j * 18), (x + 14 + j * .5, 16 - j * 18)) for j in range(4)]
    g.t('DE FRENTE', -52, 78, 'white', 1, True); g.t('CONTRA A LUZ', 50, 78, 'ouro2', 1, True)
# ================= mandrágora, borboleta, infinito =================
@obj('mandragora', 180, 200, 'raiz-que-grita', som='crash')
def _(g, t, u):
    """raiz com cara de bebê bravo berrando, com folhas na cabeça, saindo do vaso"""
    C, C2 = (186, 140, 92), (222, 184, 130); y = -8 + 3 * sn(t * 18); [g.l(FOLHA2, 5, (0, -150 + y), (x * .6, -178 + y), (x, -172 + y + abs(x) * .3), ink=2) for x in (-44, -20, 20, 44)]; [g.o(FOLHA, (x, -176 + y + abs(x) * .3, 12, x * 1.3, -170 + y + abs(x) * .4, 8)) for x in (-42, -16, 16, 42)]; g.o(C, (0, -112 + y, 38, 0, -70 + y, 27)); g.l(C, 11, (-28, -84 + y), (-54, -100 + y + 6 * sn(t * 9)), (-64, -122 + y), ink=3); g.l(C, 11, (28, -84 + y), (54, -100 + y - 6 * sn(t * 9)), (66, -120 + y), ink=3); [g.l('ink', 4, (s * 24, -134 + y), (s * 8, -126 + y)) for s in (-1, 1)]; [g.f(s * 15, -120 + y, 4, 'ink') for s in (-1, 1)]; m = 12 + 3 * abs(sn(t * 9)); g.o((100, 30, 30), (0, -96 + y, m, 0, -92 + y, m)); g.r(-6, -104 + y, 12, 4, 'white'); [g.l(C2, 2, *arco(0, -66 + y + j * 9, 18, .4, 2.7, 6)) for j in range(2)]; g.P('laranja', (-44, -50), (44, -50), (34, 0), (-34, 0)); g.b(-50, -60, 100, 14, 'laranja'); [g.l('ouro2', 4, *arco(0, -96 + y, 56 + ((t * 40 + j * 16) % 40), a - .3, a + .3, 5)) for j in range(2) for a in (.15, pi - .15)]
@obj('tomate-som', 210, 200, 'planta-com-sede', som='tap')
def _(g, t, u):
    """tomateiro murcho num vaso, com microfone e estalinhos na tela"""
    a = 4 * sn(t * 1.5); g.P('laranja', (-84, -44), (-20, -44), (-28, 0), (-76, 0)); g.b(-90, -54, 76, 14, 'laranja'); g.o((110, 76, 50), (-72, -54, 5, -34, -54, 5)); g.l(FOLHA2, 7, (-52, -56), (-50, -110), (-40 + a, -148), ink=2); [g.o((150, 170, 80), (x + a * .5, z, 9, x + d + a, z + 22, 7)) for x, z, d in ((-64, -108, -14), (-36, -100, 14), (-58, -138, -20), (-28, -146, 18))]; [g.d(x + a * .4, z, 9, 'verm') for x, z in ((-70, -82), (-34, -76))]; g.l('aco', 6, (18, -12), (18, -92), (0, -108), ink=2); g.d(-6, -112, 10, 'aco2'); g.b(6, -14, 26, 14, 'aco'); g.b(36, -146, 68, 70, 'ink'); g.b(42, -140, 56, 50, (20, 60, 50)); k = (t * 1.2) % 1; P_ = [(44 + j * 4, -115 + (18 * (-1) ** j * (1 - abs(j - 2 - k * 9) / 2) if abs(j - 2 - k * 9) < 2 else 0)) for j in range(14)]; g.l((130, 250, 150), 2, *P_); g.t('TEC!', 70, -164, 'ouro2', 2, True) if k < .5 else None
@obj('faixa-som', 220, 150, 'o-que-voce-ouve', False, 'scan')
def _(g, t, u):
    """barra de frequência: até onde você, o rato e a mariposa ouvem, e onde a planta estala"""
    for y, w, c, n in ((-54, 40, 'azul', 'VOCÊ'), (-14, 170, 'aco2', 'RATO'), (26, 160, RX, 'MARIPOSA')): k = min(1, u * .9); g.b(-90, y, 184, 18, 'ink'); g.b(-90, y, max(3, w * k), 18, c); g.t(n, -68 if n != 'MARIPOSA' else -56, y + 6, 'white', 1, True)
    q = .5 + .5 * sn(t * 5); g.l('ouro2', 3, (0, -66), (0, 54), ink=0); g.l('ouro2', 3, (72, -66), (72, 54), ink=0); g.h(36, -6, 44, 'ouro2', .25 + .25 * q); g.t('A PLANTA', 36, 60, 'ouro2', 1, True)
@obj('borboleta-caos', 200, 180, 'borboleta-do-tempo', False, 'whoosh')
def _(g, t, u):
    """a curva de Lorenz, em forma de borboleta, sendo desenhada"""
    global _LZ
    if '_LZ' not in globals():
        x, y, z = .1, 0, 20; _LZ = []
        for j in range(5200):
            dx, dy, dz = 10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z; x += dx * .006; y += dy * .006; z += dz * .006; j > 300 and j % 4 == 0 and _LZ.append((x * 4.4, 84 - z * 3.6))
    n = min(len(_LZ) - 1, int(60 + u * 330)); [g.l((RX2, 'ouro2', (120, 210, 250))[(j // 140) % 3], 2, _LZ[j], _LZ[j + 1]) for j in range(max(0, n - 760), n)]; g.d(*_LZ[n], 5, 'white')
@obj('duas-curvas', 220, 160, 'previsoes-que-se-separam', False, 'scan')
def _(g, t, u):
    """duas previsões quase iguais que começam juntas e se separam"""
    g.b(-104, -70, 208, 130, (20, 30, 62)); [g.r(-102, -44 + j * 26, 204, 1, (50, 64, 110)) for j in range(4)]; n = int(min(1, u * .5) * 50) + 2; A = [(-98 + j * 4, -4 + 30 * sn(j * .32) + 10 * sn(j * .9)) for j in range(n)]; B = [(-98 + j * 4, -4 + 30 * sn(j * .32 + max(0, j - 18) ** 1.5 * .014) + 10 * sn(j * .9 + max(0, j - 18) * .05)) for j in range(n)]; g.l('ouro2', 3, *A); g.l((120, 210, 250), 3, *B); [g.d(*c[-1], 5, k) for c, k in ((A, 'ouro2'), (B, (120, 210, 250)))]; g.t('IGUAIS', -66, 44, 'white', 1, True); n > 36 and g.t('NADA A VER', 56, 44, 'verm', 1, True)
@obj('impressora-64', 210, 180, 'computador-de-1961', som='tap')
def _(g, t, u):
    """computador antigo com papel mostrando 0,506 no lugar de 0,506127"""
    g.b(-100, -76, 200, 76, (120, 150, 140)); g.b(-92, -66, 70, 34, (40, 56, 60)); [g.d(-84 + (j % 6) * 11, -58 + (j // 6) * 14, 3, ('ouro2', 'verm', 'aco')[(j + int(t * 5)) % 3]) for j in range(12)]; [g.b(-88 + j * 13, -22, 9, 8, 'white') for j in range(5)]; g.b(-10, -70, 104, 12, 'ink'); w = min(1, u); g.b(-4, -70 - 100 * w, 92, 100 * w, 'white')
    if w > .9: g.t('ERA', 42, -160, 'aco'); g.t('0,506127', 42, -146, 'ink', 1); g.t('DIGITOU', 42, -124, 'aco'); g.t('0,506', 42, -108, 'verm', 2)
    [g.d(-4 + s * 92 if s else 0, -80 - j * 18, 2, 'aco', None) for s in (0, 1) for j in range(5) if j * 18 < 100 * w - 10]
@obj('parede-infinito', 210, 190, 'mao-que-nao-chega', som='reveal')
def _(g, t, u):
    """mão que avança e desacelera, sem nunca encostar na palma aberta"""
    k = 1 - .5 ** ((t * 1.1) % 6); x = -96 + 86 * k; g.h(22, -96, 60, (120, 190, 255), .5); [g.l((160, 220, 255), 2, *arco(40, -96, 34 + j * 9 + 2 * sn(t * 3 + j), 2.2, 4.1, 9)) for j in range(4)]; g.l('verm', 20, (-108, -96), (x - 22, -96), ink=3); g.o('sk2', (x - 8, -96, 16)); [g.o('sk2', (x + 2, -110 + j * 9, 6)) for j in range(4)]; g.l('ink', 2, (x - 2, -100), (x + 6, -100)); g.l((40, 48, 90), 20, (108, -60), (74, -84), ink=3); g.o('sk2', (58, -96, 17)); [g.o('sk2', (50, -108 + j * 8, 5, 32, -122 + j * 17, 5)) for j in range(4)]; g.b(-96, -40, 192, 30, 'ink'); n = int((t * 1.1) % 6); g.t(('FALTA 1 M', 'FALTA 50 CM', 'FALTA 25 CM', 'FALTA 12 CM', 'FALTA 6 CM', 'FALTA 3 CM')[n], 0, -30, 'ouro2', 2)
@obj('metade-metade', 210, 170, 'pizza-das-metades', False, 'pop')
def _(g, t, u):
    """barra que se enche pela metade do que falta, até completar o inteiro"""
    n = min(7, int(u * 1.6)); x = -100.; W = 200.; C = ('verm', 'laranja', 'ouro', 'verde', (80, 210, 230), 'azul', RX, 'white'); g.b(-100, -34, 200, 60, 'ink')
    for j in range(n + 1): w = W / 2; g.b(x, -34, max(3, w), 60, C[j]); j < 4 and g.t(('METADE', '1/4', '1/8', '1/16')[j], x + w / 2, -8, 'ink', 2 if j == 0 and 0 else 1); x += w; W -= w
    g.t('SOMA TUDO = 1', 0, 42, 'ouro2', 2, True) if n > 4 else g.t('E MAIS METADE...', 0, 42, 'white', 1, True); _seta(g, 'ouro2', x, -70, x, -40, 7)
@obj('atomos-mao', 210, 180, 'atomos-de-perto', False, 'reveal')
def _(g, t, u):
    """dedo e mesa bem de perto: as nuvens dos átomos se apertam e empurram"""
    k = 6 * abs(sn(t * 2)); [(g.h(-72 + j * 36, -34 + k, 25, (255, 180, 150), .7), g.d(-72 + j * 36, -34 + k, 6, 'verm'), g.f(-72 + j * 36 + 15 * cs(t * 5 + j), -34 + k + 13 * sn(t * 5 + j), 3, 'white')) for j in range(5)]; [(g.h(-54 + j * 36, 22, 25, (130, 190, 255), .7), g.d(-54 + j * 36, 22, 6, 'azul'), g.f(-54 + j * 36 + 15 * cs(-t * 5 + j), 22 + 13 * sn(-t * 5 + j), 3, 'white')) for j in range(4)]; g.o('sk2', (-80, -78 + k, 15, 80, -78 + k, 15)); g.b(-98, 54, 196, 20, 'mad'); g.t('DEDO', 0, -80 + k, 'ink', 2); g.t('MESA', 0, 60, 'white', 2); [_seta(g, 'ouro2', x, 4, x, -16 + k, 5) for x in (-90, 92)]
# ================= remendos =================
@obj('sub-brinquedo', 200, 180, 'submarino-de-brinquedo', som='splash')
def _(g, t, u):
    """submarino de corda com pescoço de massinha, boiando"""
    y = 4 * sn(t * 2); g.o('ouro', (-46, -40 + y, 24, 44, -40 + y, 24)); g.b(-22, -78 + y, 48, 20, 'ouro2'); [g.d(-34 + j * 26, -42 + y, 8, (150, 220, 250)) for j in range(4)]; g.P('verm', (64, -44 + y), (86, -60 + y), (86, -22 + y)); a = t * 5; g.l('aco', 5, (-70, -40 + y), (-86, -40 + y), ink=2); g.e(-92, -40 + y, 5, 13 * abs(sn(a)) + 2, 'aco2'); g.l((110, 130, 110), 15, (0, -76 + y), (-6, -112 + y), (4, -146 + y), ink=3); g.o((110, 130, 110), (0, -152 + y, 12, -22, -146 + y, 8)); g.f(-6, -155 + y, 2, 'ink'); [g.f(-3 + (j % 2) * 7, -88 - j * 11 + y, 2, (150, 170, 146)) for j in range(5)]; g.r(-100, -16, 200, 16, (60, 140, 210)); [g.r(-98 + (j * 47 + t * 22) % 180, -13 + (j % 3) * 4, 20, 2, 'white') for j in range(7)]
@obj('pegada-dupla', 220, 170, 'duas-patas-viram-uma', False, 'step')
def _(g, t, u):
    """duas patas de urso que se juntam e viram uma pegada comprida que cresce"""
    k = min(1, max(0, u * .55 - .2)); C, C2 = (150, 176, 206), (112, 140, 178); d = 44 * (1 - k); s_ = 1 + .16 * k * (.5 + .5 * sn(t * 2)); g.b(-104, -76, 208, 150, (236, 244, 252))
    def pata(x, y, r): g.o(C, (x, y, r, x, y + r * .7, r * .85)); g.o(C2, (x, y + r * .3, r * .62)); [(g.o(C, (x - r * .9 + j * r * .45, y - r * 1.15 - (j in (1, 2, 3)) * 4, r * .27)), g.l('ink', 2, (x - r * .9 + j * r * .45, y - r * 1.55 - (j in (1, 2, 3)) * 4), (x - r * .9 + j * r * .45, y - r * 1.75 - (j in (1, 2, 3)) * 4))) for j in range(5)]
    pata(-d * 1.1, -14 * k, 22 * s_); pata(d * 1.1, 24 * k, 24 * s_); g.t('UMA PISA NA OUTRA' if k < 1 else 'PARECE UM PÉ SÓ', 0, 80, 'ouro2', 1, True)
@obj('ninho-arara', 200, 190, 'filhote-de-arara', som='pop')
def _(g, t, u):
    """ninho no oco da árvore com dois filhotes azuis de bico aberto"""
    A_, A2 = (60, 120, 210), (130, 180, 236); g.P('mad', (-74, 0), (-62, -186), (62, -186), (78, 0)); [g.l((90, 60, 40), 3, (x, -10), (x * .85, -176)) for x in (-54, 48, 62)]; g.o((50, 34, 30), (0, -92, 48)); [g.o('ouro', (-34 + j * 12, -52 + (j % 2) * 5, 9)) for j in range(7)]; g.o(FOLHA, (-76, -150, 14, -92, -140, 10)); g.o(FOLHA, (78, -120, 13, 92, -110, 9))
    for s in (-1, 1): y = -5 * abs(sn(t * 5 + s)); x = s * 20; m = 4 + 5 * abs(sn(t * 7 + s)); g.o(A2, (x, -66 + y, 16)); g.o(A_, (x, -92 + y, 15)); g.z(x - 5 * s, -96 + y, 5, .2 * -s); g.P('ink', (x - 6, -90 + y), (x + 6, -90 + y), (x, -84 + y - m)); g.P('ink', (x - 5, -84 + y), (x + 5, -84 + y), (x, -76 + y + m * .4)); [g.l(A2, 2, (x + q * 4, -106 + y), (x + q * 6, -114 + y)) for q in (-1, 0, 1)]
@obj('caule-bolha', 210, 180, 'bolha-no-caule', False, 'pop')
def _(g, t, u):
    """caule cortado: água subindo nos canudinhos, e uma bolha de ar que estoura"""
    g.b(-84, -84, 168, 168, FOLHA2); k = (t * .7) % 1
    for j in range(4): x = -66 + j * 38; g.b(x, -80, 24, 160, (120, 190, 240)); [g.r(x + 5 + (q % 2) * 8, 70 - ((q * 34 + t * 46) % 146), 5, 9, 'white') for q in range(4)]
    x = -66 + 38 + 12; r = 5 + 13 * k * 1.2
    if k < .8: g.d(x, -6, min(18, r), (244, 250, 255)); g.f(x - 5, -11, 3, 'white')
    else: [g.l('ouro2', 4, (x + 14 * cs(a * .785), -6 + 14 * sn(a * .785)), (x + 32 * cs(a * .785), -6 + 32 * sn(a * .785)), ink=1) for a in range(8)]; g.t('TEC!', x, -48, 'ouro2', 2, True)
