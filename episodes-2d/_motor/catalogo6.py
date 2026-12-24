"""Catálogo da onda 6 em diante: mesmos lápis e regras de catalogo.py"""
import catalogo5 as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
SB, FOLHA, FOLHA2, CEU, TERRA_, TERRA2 = (214, 150, 108), (92, 184, 96), (56, 132, 72), (120, 196, 240), (120, 80, 56), (88, 56, 42)
def _pessoa(g, x, y, k=1, c='azul', cal='ink', cab='mad2', br=((-1, 10), (1, 10)), olho=.2, pele='sk2'):
    """gente em pé: y é o chão, k é a escala (100 px de altura com k=1); br = altura das mãos"""
    [(g.l(cal, 11 * k, (x + s * 7 * k, y - 36 * k), (x + s * 9 * k, y - 6 * k)), g.o('ink', (x + s * 9 * k, y - 3 * k, 5 * k, x + s * 15 * k, y - 3 * k, 4 * k))) for s in (-1, 1)]
    g.b(x - 15 * k, y - 68 * k, 30 * k, 34 * k, c); [g.l(c, 9 * k, (x + s * 14 * k, y - 63 * k), (x + s * 25 * k, y - (63 - q) * k)) or g.o(pele, (x + s * 27 * k, y - (63 - q * 1.5) * k, 5 * k)) for s, q in br]
    g.o(pele, (x, y - 83 * k, 15 * k)); g.o(cab, (x - 8 * k, y - 94 * k, 7 * k, x + 8 * k, y - 95 * k, 7 * k)); [g.z(x + s * 6 * k, y - 82 * k, 3.4 * k, olho) for s in (-1, 1)]; g.l('ink', 2, (x - 4 * k, y - 74 * k), (x + 4 * k, y - 74 * k))
def _seta(g, c, x0, y0, x1, y1, w=5):
    a = math.atan2(y1 - y0, x1 - x0); g.l(c, w, (x0, y0), (x1 - 8 * cs(a), y1 - 8 * sn(a)), ink=2); g.P(c, (x1, y1), (x1 - 15 * cs(a - .5), y1 - 15 * sn(a - .5)), (x1 - 15 * cs(a + .5), y1 - 15 * sn(a + .5)))
# ================= força =================
@obj('atlas-ceu', 200, 210, 'segura-o-ceu', som='rumble')
def _(g, t, u):
    """homem de túnica segurando a bola do céu com estrelas"""
    y = 2 * sn(t * 9); g.d(0, -146 + y, 58, (38, 60, 130)); g.e(-18, -166 + y, 26, 16, (64, 96, 180), None); [g.f(46 * cs(k * 2.4) * (k % 5 + 1) / 5, -146 + y + 46 * sn(k * 2.4) * (k % 5 + 1) / 5, 1.6 + (k + int(t * 4)) % 2, 'white') for k in range(16)]; g.l('ouro', 3, *arco(0, -146 + y, 58, 2.6, 6.8, 14))
    [g.l('sk2', 13, (s * 16, -60), (s * 38, -76), (s * 34, -98 + y), ink=3) for s in (-1, 1)]; [g.l('sk2', 14, (s * 12, -30), (s * 26, -18), (s * 22, -3), ink=3) for s in (-1, 1)]; g.P('white', (-22, -66), (22, -66), (26, -20), (-26, -20)); g.b(-24, -40, 48, 7, 'ouro'); g.o('sk2', (0, -76, 14)); g.o('mad2', (0, -64, 9), (-9, -86, 6, 9, -86, 6)); [g.z(s * 5, -77, 3, .5) for s in (-1, 1)]; [g.f(s * (34 + (t * 20) % 14), -70 + (t * 30) % 20, 3, CEU) for s in (-1, 1)]
@obj('barra-verga', 220, 170, 'levantamento-terra', som='clank')
def _(g, t, u):
    """homem forte erguendo a barra que enverga com anilhas enormes"""
    k = min(1, u * .9); y = -52 * k + 1.5 * sn(t * 14); g.b(-104, -4, 208, 6, 'mad'); [g.l('ink', 18, (s * 12, -44), (s * 20, -6)) for s in (-1, 1)]; g.o('verm', (-16, -84, 14, 16, -84, 14), (0, -58, 18)); g.b(-20, -54, 40, 9, 'mad2'); [g.l('sk2', 12, (s * 26, -88), (s * 32, y - 8), ink=3) for s in (-1, 1)]; g.o('sk2', (0, -112, 15)); g.o('mad2', (0, -100, 9)); [g.z(s * 6, -114, 3, .6) for s in (-1, 1)]; g.l('ink', 3, (-9, -121), (-3, -118)); g.l('ink', 3, (9, -121), (3, -118))
    g.l('aco', 6, *[(x, y + 16 * k * (abs(x) / 92) ** 2) for x in range(-92, 93, 23)], ink=2); [(g.b(s * (58 + j * 13) - 6, y + 10 * k - 34, 12, 68, ['verm', 'azul', 'ouro'][j]), g.r(s * (58 + j * 13) - 3, y + 10 * k - 28, 3, 56, 'white')) for s in (-1, 1) for j in range(3)]; [g.o('sk2', (s * 32, y, 7)) for s in (-1, 1)]
@obj('coluna-ar', 180, 210, 'peso-do-ar', som='stamp')
def _(g, t, u):
    """um quadrado no chão com uma torre de ar em cima, igual a dois elefantes"""
    g.P((130, 200, 240), (-44, -22), (-44, -204), (30, -204), (30, -22)); g.P((94, 160, 214), (30, -22), (30, -204), (54, -214), (54, -36)); [g.o('white', (-20 + (j * 19) % 40, -190 + ((j * 47 + t * 30) % 156), 5, -8 + (j * 19) % 40, -190 + ((j * 47 + t * 30) % 156), 7)) for j in range(4)]; g.P('ouro', (-54, -8), (32, -8), (64, -30), (-22, -30)); g.t('1 M', -14, -18, 'ink', 1); [_seta(g, 'verm', x, -76 + 5 * sn(t * 5), x, -34 + 5 * sn(t * 5)) for x in (-26, 10)]; g.b(-88, -140, 176, 26, 'ink'); g.t('10 TON', 0, -137, 'ouro2', 3)
# ================= mente no computador =================
@obj('cabeca-tela', 190, 180, 'mente-copiada', som='robo')
def _(g, t, u):
    """monitor com um rosto digital olhando para fora, cabos e luzes"""
    g.b(-84, -170, 168, 124, (54, 60, 86)); g.b(-74, -160, 148, 104, (12, 40, 60)); C, C2 = (90, 230, 220), (40, 130, 150); g.d(0, -106, 40, C2); [g.r(-40, -146 + j * 8, 80, 2, (12, 40, 60)) for j in range(11)]; [g.o(C, (s * 15, -112, 7)) for s in (-1, 1)]; [g.f(s * 15 + 3 * sn(t * 1.6), -112, 3, 'ink') for s in (-1, 1)]; a = 4 + 5 * abs(sn(t * 7)); g.e(0, -88, 12, a, C); [g.r(-70 + j * 9, -72 - (j * 7 + int(t * 8) * 5) % 14, 5, 12, C2) for j in range(3)]; [g.r(48 + j * 9, -72 - (j * 5 + int(t * 8) * 3) % 14, 5, 12, C2) for j in range(3)]; g.b(-16, -46, 32, 22, 'aco2'); g.b(-52, -24, 104, 12, 'aco'); g.b(-76, -12, 152, 12, (54, 60, 86)); [g.r(-68 + j * 11, -9, 7, 5, 'white') for j in range(13)]; g.l('verm', 4, (84, -120), (96, -100), (92, -20), (76, -6), ink=2); g.f(72, -52, 3, 'verm' if int(t * 3) % 2 else 'ouro')
@obj('mosca-pessoa', 200, 160, 'mosca-ou-gente', False, 'pop')
def _(g, t, u):
    """um grãozinho (mosca) do lado de um cérebro enorme cheio de ligações"""
    g.d(-72, 24, 4, 'ouro'); g.h(-72, 24, 16, 'ouro', .5); g.t('MOSCA', -68, 40, 'white', 1, True); P_ = (240, 150, 170); g.o(P_, (0, -26, 26, 60, -34, 28), (-8, 6, 24, 66, 2, 26), (30, -44, 26)); [g.l((186, 96, 126), 3, *[(a + q * 5, b + 5 * sn(q * 1.3 + a)) for q in range(7)]) for a, b in ((-14, -30), (24, -46), (40, -14), (-12, 4), (30, 10))]; g.b(24, 26, 18, 20, (214, 120, 142)); [g.f(-10 + (j * 29) % 76, -50 + (j * 37) % 66, 2.5, 'ouro2') for j in range(18) if (j + int(t * 6)) % 3]; g.t('VOCÊ', 30, 54, 'white', 1, True)
# ================= olho de águia =================
@obj('cabeca-aguia', 200, 180, 'olho-de-aguia', False, 'boop')
def _(g, t, u):
    """cabeça de águia de perto, olho amarelo que foca"""
    [g.P((110, 74, 52), (-92 + j * 14, 86), (-84 + j * 15, 44 + (j % 2) * 8), (-68 + j * 14, 86)) for j in range(9)]; g.o((250, 246, 238), (-26, -14, 56), (-30, 34, 48)); [g.P((222, 214, 206), (-70 + (j % 4) * 20, 14 + (j // 4) * 20), (-62 + (j % 4) * 20, 30 + (j // 4) * 20), (-54 + (j % 4) * 20, 14 + (j // 4) * 20), borda=None) for j in range(12)]
    g.P('ouro', (18, -34), (58, -36), (88, -14), (92, 22), (78, 34), (74, 10), (22, 12)); g.l('mad', 3, (24, 2), (60, 0), (76, 8)); g.e(44, -18, 5, 3, 'mad2', None); g.d(-2, -26, 19, 'ouro2'); r = 9 + 3 * sn(t * 3); g.d(-2, -26, r, 'ink'); g.f(2, -31, 3.5, 'white'); g.P((250, 246, 238), (-30, -58), (28, -42), (26, -34), (-28, -44))
@obj('tabela-letras', 180, 190, 'exame-de-vista', som='pop')
def _(g, t, u):
    """quadro de letras do oculista com fileira minúscula que só a águia lê"""
    g.b(-64, -186, 128, 176, 'white'); g.b(-70, -192, 140, 10, 'aco2'); g.b(-70, -14, 140, 10, 'aco2'); g.t('E', 0, -174, 'ink', 6); g.t('F P', 0, -122, 'ink', 3); g.t('T O Z', 0, -92, 'ink', 2); g.t('L P E D', 0, -70, 'ink', 1); [g.r(-26 + j * 9, -52, 4, 4, (120, 120, 140)) for j in range(6)]; [g.r(-28 + j * 5, -38, 2, 2, (120, 120, 140)) for j in range(12)]; x = 48 * sn(t * 1.4); g.d(x, -36, 15, (210, 236, 250)); g.t('RATO', x, -39, 'ink', 1); g.l('mad', 6, (x + 11, -26), (x + 24, -12), ink=2)
@obj('longe-rato', 220, 160, 'ver-de-longe', som='whoosh')
def _(g, t, u):
    """águia no galho à esquerda e o ratinho longe, com a linha do olhar"""
    g.b(-106, -92, 58, 12, 'mad'); g.o((110, 74, 52), (-80, -116, 18, -84, -100, 14)); g.P((84, 54, 40), (-98, -120), (-78, -112), (-92, -78), (-104, -88)); g.o((250, 246, 238), (-70, -138, 13)); g.P('ouro', (-60, -142), (-44, -134), (-58, -130)); g.z(-66, -140, 3, .2); [g.l('ouro', 4, (-84 + s * 5, -90), (-84 + s * 5, -82)) for s in (0, 1)]; k = (t * .8) % 1; [g.r(-46 + 126 * q, -132 + 106 * q, 7, 3, 'ouro2') for q in [(j / 9 + k / 9) for j in range(9)]]; [g.P(FOLHA, (30 + j * 11, 0), (34 + j * 11 + 3 * sn(t * 3 + j), -20 - (j % 3) * 6), (40 + j * 11, 0)) for j in range(7)]; g.o((160, 150, 160), (84, -8, 9)); g.o((160, 150, 160), (94, -12, 6)); g.d(90, -20, 4, (240, 170, 180)); g.f(97, -13, 1.6, 'ink'); g.l((240, 170, 180), 2, (76, -6), (64, -2))
@obj('arco-flecha', 170, 190, 'arqueiro', som='whoosh')
def _(g, t, u):
    """arco composto com flecha puxada"""
    k = 26 * (.5 + .5 * sn(t * 2.2)); g.l('mad', 10, *arco(-34, -96, 84, -1.35, 1.35, 13), ink=3); g.b(40, -116, 14, 40, 'ink'); [g.d(-16, -96 + s * 82, 9, 'aco') for s in (-1, 1)]; g.l('white', 2, (-16, -178), (-16 - k, -96), (-16, -14)); g.l('ouro', 4, (-22 - k, -96), (76 - k, -96), ink=2); g.P('aco', (74 - k, -106), (94 - k, -96), (74 - k, -86)); [g.P('verm', (-24 - k, -96), (-38 - k, -96 + s * 11), (-14 - k, -96)) for s in (-1, 1)]
# ================= cores =================
@obj('camarao-cor', 220, 150, 'louva-a-deus tamarutaca', False, 'pop')
def _(g, t, u):
    """tamarutaca colorida: olhos em haste, casco em faixas, patas e cauda"""
    C = [(40, 170, 130), (60, 200, 150), (240, 130, 60), (230, 80, 80), (80, 120, 220), (60, 190, 210)]; w = lambda k: 4 * sn(t * 3 - k * .7)
    [g.l((240, 110, 70), 5, (-70 + k * 16, 22 + w(k)), (-76 + k * 16 + 5 * sn(t * 6 + k), 46)) for k in range(8)]; [g.P(C[k], (-92, 4 + w(0)), (-108, -24 + k * 13), (-94, -16 + k * 13)) for k in range(5)]; [g.o(C[k % 6], (-82 + k * 17, 4 + w(k), 17 + k * .9)) for k in range(9)]; [g.l((250, 230, 160), 2, (-82 + k * 17, -8 + w(k)), (-82 + k * 17, 14 + w(k))) for k in range(9)]; y = w(8); g.o((60, 200, 150), (68, 0 + y, 22)); g.P((240, 130, 60), (60, 12 + y), (92, 20 + y), (84, 38 + y), (60, 28 + y)); g.d(92, 28 + y, 8, 'verm')
    [(g.l((230, 80, 80), 5, (74, -14 + y), (72 + s * 16 + 4, -36 + y)), g.o((130, 210, 240), (72 + s * 16 + 4, -46 + y, 12)), g.r(60 + s * 16 + 6, -49 + y, 22, 6, (180, 90, 200)), g.f(77 + s * 16 + 4 * sn(t * 2 + s), -46 + y, 3, 'ink')) for s in (-1, 1)]; [g.l((250, 150, 90), 2, (86, -10 + y), (104, -26 + y + s * 8 + 4 * sn(t * 4 + s))) for s in (0, 1)]
@obj('cones-cor', 210, 150, 'sensores-de-cor', som='pop')
def _(g, t, u):
    """3 sensores de cor nossos contra 12 do bicho"""
    P_ = ['verm', (90, 200, 110), 'azul', 'ouro', (240, 130, 60), (170, 90, 210), (60, 200, 210), (240, 120, 180), (130, 210, 80), (90, 100, 230), (250, 220, 120), (180, 60, 90)]
    for y, n, r in ((-86, 3, 'VOCÊ'), (-8, 12, 'O BICHO')):
        g.t(r, 0, y - 58, 'white', 1, True); L_ = 15 * n
        for j in range(n): x = -L_ / 2 + 7.5 + j * 15; q = min(1, max(0, u * 3 - j * .2)); h = 38 * q; g.P(P_[j], (x - 6, y), (x - 4, y - h), (x + 4, y - h), (x + 6, y)); g.f(x, y - h, 2 + (j + int(t * 5)) % 2, 'white')
@obj('cor-nova', 180, 170, 'cor-olo', False, 'reveal')
def _(g, t, u):
    """quadro com um verde-azulado que pulsa e o raio de luz entrando num olho"""
    k = .5 + .5 * sn(t * 3); g.b(6, -72, 80, 80, 'mad'); g.r(13, -65, 66, 66, (0, 200 + int(40 * k), 190 + int(30 * k))); g.h(46, -32, 60, (0, 240, 220), .35 + .2 * k); g.e(-48, 36, 38, 25, 'white'); g.d(-40, 36, 15, (90, 160, 120)); g.d(-38, 36, 7, 'ink'); g.l((0, 240, 220), 4, (88, 36), (-30, 36)); [g.f(80 - ((t * 80 + j * 30) % 110), 36, 3, 'white') for j in range(4)]; g.b(68, 24, 26, 24, 'aco2'); g.t('OLO', -48, -12, 'white', 2, True)
@obj('duas-cores', 200, 130, 'tons-iguais', som='pop')
def _(g, t, u):
    """dois tons quase iguais: uma pessoa vê um, a outra vê dois"""
    [(g.b(x, -124, 76, 60, 'mad2'), g.r(x + 6, -118, 32, 48, (214, 110, 70)), g.r(x + 38, -118, 32, 48, c)) for x, c in ((-90, (214, 110, 70)), (14, (214, 150, 70)))]; [_pessoa(g, x, 0, .56, c, cab=h) for x, c, h in ((-52, 'azul', 'mad2'), (52, 'verm', 'ink'))]; g.l('ink', 7, (40, -52), (38, -30), ink=1); g.l('ink', 7, (64, -52), (66, -30), ink=1)
# ================= brilho =================
@obj('corpo-brilha', 180, 200, 'gente-brilha', som='reveal')
def _(g, t, u):
    """pessoa no escuro com um brilho fraquinho e a câmera superssensível"""
    k = .5 + .4 * sn(t * 1.6); g.b(-88, -198, 176, 198, (12, 12, 30)); g.h(-24, -84, 76, (110, 230, 160), .3 * k + .12); C = tuple(int(a * (.45 + .3 * k)) for a in (120, 240, 170)); C2 = tuple(int(a * .55) for a in C); _pessoa(g, -24, -8, 1.5, C2, C2, C2, olho=.2, pele=C); [g.f(-60 + (j * 31) % 76, -40 - (j * 41 + t * 14) % 130, 1.4, (150, 250, 190)) for j in range(9)]; g.l('aco2', 5, (62, -58), (50, -4), ink=2); g.l('aco2', 5, (62, -58), (78, -4), ink=2); g.b(42, -90, 40, 30, 'aco'); g.b(30, -84, 14, 18, 'ink'); g.f(74, -82, 3, 'verm' if int(t * 2) % 2 else 'ink')
@obj('petunia-luz', 160, 180, 'planta-que-brilha', som='reveal')
def _(g, t, u):
    """vaso com flores que brilham verde no escuro"""
    k = .5 + .5 * sn(t * 2); V = (150, 255, 170); g.h(0, -110, 80, V, .35 + .2 * k); [g.l(FOLHA2, 5, (0, -46), (x * .5, y * .6 - 20), (x, y)) for x, y in ((-46, -112), (0, -144), (46, -108), (-24, -84), (26, -78))]; [g.P(FOLHA, (x * .4, y * .6), (x * .4 + s * 24, y * .6 - 12), (x * .4 + s * 8, y * .6 + 8)) for x, y, s in ((-40, -90, -1), (40, -90, 1), (0, -120, 1))]
    for x, y in ((-46, -112), (0, -144), (46, -108), (-24, -80), (26, -76)): [g.d(x + 11 * cs(b), y + 11 * sn(b), 9, V) for b in np.linspace(0, 5.03, 5)]; g.d(x, y, 5, (240, 255, 200), None)
    g.P((190, 100, 70), (-34, -46), (34, -46), (24, 0), (-24, 0)); g.b(-40, -54, 80, 14, (220, 130, 90))
# ================= urso =================
PU, PU2, PU3 = (132, 88, 58), (176, 124, 84), (94, 60, 42)
@obj('urso-dorme', 230, 140, 'urso-hibernando', som='snore')
def _(g, t, u):
    """urso enorme deitado respirando devagar dentro da toca"""
    y = 4 * sn(t * 1.1); g.P((70, 62, 78), (-114, 0), (-106, -90), (-60, -134), (40, -138), (100, -98), (114, 0)); g.P((34, 28, 44), (-100, 0), (-92, -80), (-50, -116), (34, -120), (88, -84), (100, 0)); g.o(PU, (24, -44 - y, 40 + y), (54, -32, 32)); g.o(PU, (-30, -26, 24)); g.o(PU3, (82, -14, 14)); [g.d(x, -58, 9, PU) or g.d(x, -58, 4, PU2) for x in (-50, -14)]; g.o(PU, (-34, -36, 28)); g.o(PU2, (-52, -26, 13)); g.o('ink', (-60, -32, 5)); [g.l('ink', 3, *arco(x, -42, 6, .3, 2.8, 6)) for x in (-46, -24)]; g.o(PU, (-14, -8, 11, 16, -8, 11)); [g.l('ink', 2, (-22 + j * 6, -4), (-22 + j * 6, 2)) for j in range(3)]; [g.t('Z', -66 - j * 10, -78 - j * 18 - (t * 8) % 8, 'white', 1 + j % 2, True) for j in range(2)]
@obj('urso-cesta', 190, 200, 'urso-piquenique', som='pop')
def _(g, t, u):
    """urso em pé, de gravata, com uma cesta de piquenique"""
    y = 3 * abs(sn(t * 3)); [g.o(PU3, (s * 20, -10, 17)) for s in (-1, 1)]; g.o(PU, (-6, -60 - y, 42, 6, -60 - y, 42)); g.o(PU2, (0, -54 - y, 28)); [g.d(s * 28, -150 - y, 13, PU) or g.d(s * 28, -150 - y, 6, PU2) for s in (-1, 1)]; g.o(PU, (0, -128 - y, 36)); g.o(PU2, (0, -114 - y, 17)); g.o('ink', (0, -122 - y, 6)); [g.z(s * 13, -136 - y, 5, .2) for s in (-1, 1)]; g.l('ink', 3, (-9, -108 - y), (0, -104 - y), (9, -108 - y)); g.P('azul', (-10, -94 - y), (10, -94 - y), (5, -84 - y), (12, -52 - y), (0, -44 - y), (-12, -52 - y), (-5, -84 - y)); g.l(PU, 18, (-36, -76 - y), (-58, -46 - y), ink=3); g.l(PU, 18, (36, -76 - y), (62, -62 - y), ink=3); g.l('mad', 4, *arco(66, -52 - y, 22, pi, 2 * pi, 9), ink=2); g.b(38, -52 - y, 56, 34, 'ouro'); [g.l('mad', 2, (38, -44 - y + j * 9), (94, -44 - y + j * 9)) for j in range(3)]; g.P('verm', (40, -52 - y), (62, -52 - y), (52, -38 - y)); g.P('white', (62, -52 - y), (86, -52 - y), (74, -38 - y))
@obj('osso-tempo', 200, 150, 'osso-some', som='pop')
def _(g, t, u, a='URSO'):
    """osso inteiro (urso, ou o nome dado) e osso do astronauta furado"""
    k = min(1, u * .7)
    for x, r, ruim in ((-50, str(a), 0), (50, 'ASTRONAUTA', 1)):
        g.b(x - 46, -142, 92, 142, (60, 70, 110)); C = (244, 232, 208); g.o(C, (x - 10, -112, 13), (x + 10, -112, 13), (x - 10, -34, 13), (x + 10, -34, 13)); g.b(x - 11, -108, 22, 72, C); g.r(x - 9, -108, 18, 74, C)
        [g.d(x - 8 + (j * 7) % 17, -110 + j * 9, (2 + j % 3) * k, (120, 80, 90), None) for j in range(9)] if ruim else g.l('white', 3, (x - 4, -100), (x - 4, -44)); g.t(r, x, -14, 'white', 1, True)
# ================= norte =================
@obj('bussola-jack', 170, 190, 'bussola', som='clank')
def _(g, t, u):
    """bússola antiga aberta com ponteiro doido"""
    a = t * 2.2 + 2 * sn(t * 1.3); g.b(-60, -186, 120, 66, 'mad2'); g.r(-50, -178, 100, 50, (36, 50, 96)); [g.f(-40 + (j * 23) % 84, -172 + (j * 17) % 40, 1.8, 'ouro2') for j in range(10)]; g.l('ouro', 3, *arco(0, -128, 34, pi, 2 * pi, 10)); g.b(-66, -120, 132, 14, 'ouro'); g.b(-66, -108, 132, 108, 'mad'); g.d(0, -54, 46, 'ouro'); g.d(0, -54, 38, (240, 226, 190)); [g.t(s, 29 * cs(b), -57 + 29 * sn(b), 'ink', 1) for s, b in (('N', -pi / 2), ('S', pi / 2), ('L', 0), ('O', pi))]; g.P('verm', (24 * cs(a), -54 + 24 * sn(a)), (6 * cs(a + 1.57), -54 + 6 * sn(a + 1.57)), (6 * cs(a - 1.57), -54 + 6 * sn(a - 1.57))); g.P('azul', (-24 * cs(a), -54 - 24 * sn(a)), (6 * cs(a + 1.57), -54 + 6 * sn(a + 1.57)), (6 * cs(a - 1.57), -54 + 6 * sn(a - 1.57))); g.d(0, -54, 4, 'ouro')
@obj('passaro-norte', 220, 170, 'ave-migra', False, 'whoosh')
def _(g, t, u):
    """passarinho de peito laranja voando sobre as linhas do ímã da Terra"""
    [g.l((110, 170, 250), 3, *[(-104 + q * 21, -56 + j * 32 - 16 * sn(q / 10 * pi)) for q in range(11)]) for j in range(5)]; y = 6 * sn(t * 3); a = sn(t * 9); g.P((120, 96, 80), (-58, -4 + y), (-92, -16 + y), (-88, 8 + y)); g.o((140, 112, 92), (-22, y, 28, 14, -2 + y, 26)); g.o((244, 132, 60), (22, 8 + y, 20)); g.o((140, 112, 92), (36, -18 + y, 19)); g.o((244, 132, 60), (44, -12 + y, 11)); g.P('ouro', (54, -20 + y), (72, -14 + y), (54, -8 + y)); g.z(42, -22 + y, 5, .1); g.h(42, -22 + y, 18, (110, 170, 250), .6); g.P((104, 82, 68), (-26, -8 + y), (14, -8 + y), (-16, -8 + y - 54 * a), (-40, -8 + y - 46 * a)); g.P('verm', (78, -70), (98, -70), (88, -86)); g.t('N', 88, -62, 'white', 2, True)
@obj('caixa-ima', 200, 190, 'teste-do-norte', som='robo')
def _(g, t, u):
    """voluntário sentado no escuro numa caixa com bobinas e touca de fios"""
    g.b(-92, -186, 184, 186, (70, 78, 104)); g.r(-82, -176, 164, 166, (16, 18, 38)); [g.b(x - 5, -176, 10, 166, (214, 130, 70)) for x in (-66, 66)]; [g.b(-82, y, 164, 9, (214, 130, 70)) for y in (-160, -34)]; _pessoa(g, 0, -28, .98, 'azul2', olho=.9); g.o('white', (-8, -122, 8, 8, -122, 8)); [g.l(['verm', 'ouro', 'azul', (90, 200, 110)][j], 2, (-12 + j * 8, -126), (-20 + j * 14, -150)) for j in range(4)]; a = t * 1.5; [_seta(g, (110, 170, 250), 48 * s - 14 * cs(a), -84 - 14 * sn(a), 48 * s + 18 * cs(a), -84 + 18 * sn(a), 4) for s in (-1, 1)]
# ================= polvo =================
PO, PO2 = (226, 112, 76), (250, 176, 136)
@obj('polvo-pensa', 220, 210, 'polvo', False, 'boop')
def _(g, t, u):
    """polvo laranja de frente, com braços cheios de pontinhos acesos"""
    for j in range(8):
        s = -1 if j < 4 else 1; q = j % 4; P_ = [(s * (14 + q * 8 + k * (5 + q * 3.1)), 14 + k * (13 - q * 3.4) + 7 * sn(t * 2.2 + k * .8 + j * 1.3) * k / 7) for k in range(8)]; [g.d(x, y, 12 - k * 1.15, PO) for k, (x, y) in enumerate(P_)]; g.l(PO, 12, *P_[:6], ink=0); [g.f(x, y, 3.4 - k * .25, 'ouro2' if (k + j + int(t * 7)) % 3 else 'white') for k, (x, y) in enumerate(P_)]
    g.o(PO, (0, -56, 44), (0, -4, 32)); g.e(-16, -76, 14, 10, PO2, None); [g.f(-20 + (j * 17) % 46, -84 + (j * 11) % 30, 2.6, (190, 84, 56)) for j in range(8)]; [(g.o('white', (s * 17, -20, 11)), g.r(s * 17 - 7 + 2 * sn(t), -22, 14, 5, 'ink')) for s in (-1, 1)]; g.l('ink', 3, (-8, 6), (0, 9), (8, 6))
@obj('braco-polvo', 210, 170, 'braco-sozinho', som='pop')
def _(g, t, u):
    """um braço de polvo sozinho levando comida para uma boca que não está lá"""
    P_ = [(-88 + k * 13, -12 - 62 * sn(min(1, k / 9) * 1.5) + 5 * sn(t * 3 - k * .6)) for k in range(12)]; [g.d(x, y, 17 - k * .95, PO) for k, (x, y) in enumerate(P_)]; g.l(PO, 17, *P_[:9], ink=0); [g.o(PO2, (x + 2, y + 9 - k * .5, 4.6 - k * .22)) for k, (x, y) in enumerate(P_[:-1])]; x, y = P_[-1]; g.o((250, 130, 110), (x + 8, y - 12, 10)); [g.l((250, 130, 110), 3, (x + 12, y - 16), (x + 22 + j * 3, y - 26 + j * 7)) for j in range(3)]; g.f(x + 6, y - 14, 1.8, 'ink'); [g.r(82 + 14 * cs(b) - 2, -128 + 14 * sn(b) - 2, 5, 5, 'white') for b in np.linspace(0, 5.7, 10)]; g.t('?', 83, -134, 'white', 2, True); _seta(g, 'ouro', x + 14, y - 28, 74, -112, 4)
@obj('neuronios-braco', 200, 160, 'dois-tercos', som='pop')
def _(g, t, u):
    """de cada três neurônios, dois nos braços e um na cabeça"""
    [(g.d(x, -112, 26, c), g.f(x, -112, 9, 'ink'), [g.l(c, 5, (x + 24 * cs(b), -112 + 24 * sn(b)), (x + (36 + 3 * sn(t * 4 + b)) * cs(b), -112 + 36 * sn(b))) for b in np.linspace(.4, 5.6, 6)]) for x, c in ((-66, (240, 150, 170)), (0, PO), (66, PO))]; g.b(-94, -56, 56, 30, (240, 150, 170)); g.t('CABEÇA', -66, -45, 'ink', 1); g.b(-32, -56, 126, 30, PO); g.t('BRAÇOS', 31, -49, 'ink', 2)
# ================= luz e tempo =================
@obj('sol-terra', 220, 130, 'luz-do-sol', False, 'whoosh')
def _(g, t, u):
    """a luz saindo do Sol e chegando na Terra com o relógio de 8 minutos"""
    g.h(-78, 0, 50, 'ouro', .6); [g.l('ouro', 5, (-78 + 38 * cs(b + t * .3), 38 * sn(b + t * .3)), (-78 + 50 * cs(b + t * .3), 50 * sn(b + t * .3))) for b in np.linspace(0, 5.5, 8)]; g.d(-78, 0, 32, 'ouro2'); g.e(-88, -10, 10, 7, 'white', None); g.d(86, 0, 19, 'azul'); g.o(FOLHA, (80, -6, 6), (92, 6, 6)); [g.o('ouro2', (-36 + 98 * ((t * .35 + j / 5) % 1), 6 * sn(j * 2 + t * 5), 4)) for j in range(5)]; g.t('8 MINUTOS', 14, -34, 'white', 2, True)
@obj('galaxia', 210, 170, 'galaxia-antiga', False, 'reveal')
def _(g, t, u):
    """galáxia espiral girando"""
    g.h(0, 0, 90, (150, 130, 250), .45)
    for j in range(110): r = 8 + j * .8; b = j * .22 + (pi if j % 2 else 0) - t * .5; x, y = r * cs(b), r * .55 * sn(b); g.f(x, y, 1.6 + (j * 7) % 3, [(200, 180, 255), (140, 170, 255), 'white', (250, 170, 210)][j % 4])
    g.h(0, 0, 32, 'ouro2', .8); g.e(0, 0, 18, 12, 'ouro2', None); g.e(0, 0, 9, 6, 'white', None)
@obj('estrela-apaga', 210, 150, 'estrela-morta', False, 'boop')
def _(g, t, u):
    """a estrela já explodiu lá, e a luz antiga ainda chega no olho de cá"""
    [g.l((190, 110, 110), 3, (-72 + 14 * cs(b), -20 + 14 * sn(b)), (-72 + (30 + 4 * sn(t * 2 + b)) * cs(b), -20 + 30 * sn(b))) for b in np.linspace(0, 5.7, 10)]; g.d(-72, -20, 9, (90, 70, 100)); g.t('JÁ ERA', -68, 22, 'white', 1, True); [g.P('ouro2', (x, -20 - 8), (x + 3, -23), (x + 9, -20), (x + 3, -17), (x, -12), (x - 3, -17), (x - 9, -20), (x - 3, -23)) for x in [-34 + 78 * ((t * .25 + j / 3) % 1) for j in range(3)]]; g.e(78, -20, 26, 17, 'white'); g.d(74, -20, 10, 'azul'); g.d(73, -20, 5, 'ink'); g.f(70, -24, 2, 'white'); g.t('VOCÊ', 78, 8, 'white', 1, True)
# ================= memória =================
@obj('palacio-memoria', 220, 190, 'palacio', som='reveal')
def _(g, t, u):
    """casa cortada com uma coisa absurda guardada em cada cômodo"""
    g.P('verm', (-108, -132), (0, -188), (108, -132)); g.b(-98, -132, 196, 132, (240, 222, 190)); g.r(-98, -70, 196, 6, 'mad'); g.r(-3, -132, 6, 132, 'mad'); C = [(120, 170, 230), (240, 180, 120), (150, 210, 150), (220, 150, 210)]; [g.r(x, y, 90, 56, c) for x, y, c in ((-94, -128, C[0]), (4, -128, C[1]), (-94, -62, C[2]), (4, -62, C[3]))]; y = 4 * sn(t * 4)
    g.o('ouro', (-50, -92 + y, 15)); g.o('ouro', (-36, -106 + y, 9)); g.P('laranja', (-28, -108 + y), (-16, -104 + y), (-28, -100 + y)); g.f(-34, -108 + y, 1.6, 'ink'); g.b(34, -114, 32, 40, 'white'); g.t('A', 50, -108, 'verm', 3); g.o('aco2', (-58, -26, 18, -40, -26, 18)); g.o('aco2', (-76, -32, 11)); g.l('aco2', 6, (-84, -28), (-88, -12 + y)); g.f(-78, -36, 1.6, 'ink'); g.d(50, -34 + y, 19, (240, 220, 90)); [g.d(50 + q, -34 + y + w, 3.4, (214, 180, 60), None) for q, w in ((-7, -6), (6, 2), (-4, 8))]
@obj('baralho', 190, 150, 'cartas', som='pop')
def _(g, t, u):
    """leque de cartas grandes"""
    for j in range(5):
        a = -.62 + j * .31; k = min(1, u * 2.5 - j * .12); a *= max(0, k); cx, cy = 118 * sn(a), -8 - 118 * cs(a) + 40; R = lambda p, q: (cx + p * cs(a) - q * sn(a), cy + p * sn(a) + q * cs(a) + 2 * sn(t * 3 + j)); g.P('white', *[R(p, q) for p, q in ((-23, -34), (23, -34), (23, 34), (-23, 34))]); x, y = R(0, -8); c = 'verm' if j % 2 else 'ink'; g.t(['A', 'K', '7', 'J', '10'][j], x, y - 14, c, 2); x, y = R(0, 14); g.P(c, (x, y - 9), (x + 8, y), (x, y + 9), (x - 8, y))
@obj('foto-mente', 200, 170, 'memoria-foto', False, 'pop')
def _(g, t, u):
    """cabeça com uma foto dentro que vai borrando"""
    g.o('sk2', (-6, -16, 62), (-2, 36, 34)); g.o('sk2', (56, 2, 10)); g.o('mad2', (-44, -58, 22, 20, -70, 20)); g.b(-40, -54, 78, 60, 'white'); k = min(1, u * .4); g.r(-34, -48, 66, 40, CEU); g.d(18, -36, 7, 'ouro'); g.P(FOLHA, (-34, -8), (-14, -34), (8, -8)); g.P(FOLHA2, (-4, -8), (14, -28), (32, -8)); [g.r(-34 + (j * 13) % 60, -48 + (j * 7) % 36, 10, 6, [(190, 200, 210), CEU, FOLHA, (220, 220, 200)][(j + int(t * 3)) % 4]) for j in range(int(26 * k))]; g.z(46, -14, 5, .2); g.l('ink', 3, (28, 24), (40, 22))
@obj('lupa', 160, 170, 'lupa-detetive', False, 'pop')
def _(g, t, u):
    """lupa grande sobre pegadas"""
    x, y = 14 * sn(t * 1.2), -20 + 5 * cs(t * 1.2); [g.o((90, 70, 60), (-60 + j * 30, 52 - (j % 2) * 18, 5, -52 + j * 30, 52 - (j % 2) * 18, 6)) for j in range(5)]; g.l('mad2', 15, (x + 34, y + 34), (x + 62, y + 64), ink=3); g.d(x, y, 50, 'ouro'); g.d(x, y, 41, (206, 236, 250)); g.o((90, 70, 60), (x - 8, y + 6, 12, x + 10, y + 4, 14)); [g.d(x - 16 + j * 9, y - 16 - 3 * abs(2 - j) * -1, 4.5, (90, 70, 60)) for j in range(5)]; g.e(x - 20, y - 22, 9, 5, 'white', None)
# ================= robô e planta =================
@obj('robo-lixeiro', 190, 180, 'robo-compactador', som='robo')
def _(g, t, u):
    """robô quadrado nosso, com esteiras, olhos de binóculo e um cubo de lixo"""
    C, C2 = (226, 160, 60), (170, 108, 44); y = 2 * abs(sn(t * 6)); [(g.o('ink', (s * 44, -30, 15, s * 44, -13, 13)), [g.d(s * 44, -30 + j * 9, 4, 'aco') for j in range(3)], [g.r(s * 44 - 16, -40 + ((j * 10 + t * 30) % 38), 4, 5, 'aco2') for j in range(4)]) for s in (-1, 1)]; g.b(-34, -86 - y, 68, 62, C); g.r(-30, -82 - y, 60, 6, (250, 200, 110)); g.b(-26, -64 - y, 52, 32, C2); [g.r(-22, -60 - y + j * 9, 44, 3, C) for j in range(3)]; [g.f(-20 + j * 10, -72 - y, 2.4, ['verm', 'ouro2', FOLHA, 'white', 'azul2'][j]) for j in range(5)]; g.l('aco2', 8, (0, -88 - y), (4, -108 - y), ink=3); a = 4 * sn(t * 1.5); [(g.o('aco', (s * 19, -126 - y + s * a * .5, 18)), g.d(s * 19, -126 - y + s * a * .5, 11, 'ink'), g.d(s * 19 + a * .6, -126 - y + s * a * .5, 5, 'azul2'), g.f(s * 19 - 3, -131 - y, 2.4, 'white')) for s in (-1, 1)]; g.l('aco', 7, (-34, -66 - y), (-62, -54 - y), ink=2); g.l('aco', 7, (34, -66 - y), (62, -60 - y), ink=2); g.b(54, -58 - y, 34, 34, (150, 140, 130)); [g.r(57 + (j * 9) % 24, -55 - y + (j * 7) % 24, 7, 4, ['verm', 'azul', 'ouro', FOLHA][j % 4]) for j in range(7)]
@obj('bota-planta', 150, 170, 'planta-na-bota', som='reveal')
def _(g, t, u):
    """bota velha com um broto verde nascendo"""
    k = min(1, u * .8); a = 4 * sn(t * 2); g.P('mad', (-44, -84), (10, -84), (12, -34), (52, -26), (58, -4), (-48, -4)); g.b(-52, -8, 114, 10, 'mad2'); g.b(-48, -92, 62, 13, (170, 116, 76)); [g.l('ouro2', 3, (-2, -72 + j * 13), (14, -70 + j * 13)) for j in range(3)]; g.o(TERRA2, (-32, -92, 6, 0, -92, 6)); h = 58 * k; g.l(FOLHA2, 5, (-16, -92), (-16 + a * .4, -92 - h * .6), (-16 + a, -92 - h)); [g.P(FOLHA, (-16 + a, -92 - h), (-16 + a + s * 30 * k, -108 - h), (-16 + a + s * 24 * k, -90 - h)) for s in (-1, 1)]; g.P((140, 220, 120), (-16 + a * .4, -92 - h * .5), (4, -100 - h * .5), (2, -88 - h * .5)); g.h(-16, -140, 40, 'ouro2', .3)
@obj('vasos-lua', 210, 150, 'solo-da-lua', som='pop')
def _(g, t, u):
    """vasinho com terra da Terra (planta grande) e com poeira da Lua (planta fraca e roxa)"""
    k = min(1, u * .8)
    for x, c, f, h, r in ((-52, TERRA_, FOLHA, 62, 'TERRA'), (52, (160, 162, 176), (150, 110, 160), 26, 'LUA')):
        a = 3 * sn(t * 2 + x); h *= k; g.l(FOLHA2, 4, (x, -58), (x + a, -58 - h)); [g.P(f, (x + a * q, -58 - h * q), (x + a * q + s * h * .5, -58 - h * q - h * .22), (x + a * q + s * h * .36, -58 - h * q + h * .1)) for q in (.45, 1) for s in (-1, 1)]; g.P('white', (x - 34, -58), (x + 34, -58), (x + 26, -14), (x - 26, -14)); g.r(x - 30, -56, 60, 12, c); g.t(r, x, -36, 'ink', 1)
    g.b(-98, -14, 196, 12, 'mad')
# ================= gelo =================
@obj('esquilo-noz', 170, 180, 'esquilo', som='pop')
def _(g, t, u):
    """esquilo magrelo nosso, olhudo, agarrado numa noz"""
    C, C2 = (150, 110, 80), (200, 160, 120); y = 3 * abs(sn(t * 7)); a = 5 * sn(t * 5); [g.o(C2, (46 + 16 * sn(k * .5), -20 - k * 15, 15 + k * 1.3)) for k in range(8)]; [g.o(C, (s * 14, -8, 9, s * 22, -5, 6)) for s in (-1, 1)]; g.o(C, (0, -38 - y, 23, 0, -58 - y, 18)); g.o(C2, (0, -36 - y, 13)); g.o(C, (0, -98 - y, 23)); g.o(C2, (-10, -88 - y, 14)); g.o('ink', (-22, -92 - y, 5)); [(g.o('white', (s * 10 - 3, -110 - y, 12)), g.f(s * 10 - 5 + a * .4, -110 - y, 3, 'ink')) for s in (-1, 1)]; [g.P(C, (s * 12, -118 - y), (s * 20, -138 - y), (s * 24, -112 - y)) for s in (-1, 1)]; g.b(-12, -78 - y, 5, 9, 'white'); g.P('ouro', (-40, -56 - y), (-8, -56 - y), (-12, -40 - y), (-24, -26 - y), (-36, -40 - y)); g.e(-32, -47 - y, 3, 6, 'ouro2', None); g.o('mad2', (-34, -59 - y, 8, -14, -59 - y, 8)); g.l('mad2', 4, (-24, -66 - y), (-22, -74 - y)); g.l(C, 7, (10, -62 - y), (-12, -40 - y), ink=2)
@obj('verme-gelo', 200, 150, 'verme-congelado', False, 'reveal')
def _(g, t, u):
    """círculo do microscópio com o vermezinho transparente acordando"""
    k = min(1, u * .6); g.d(0, 0, 72, 'aco2'); g.d(0, 0, 64, (190, 226, 244)); [g.P('white', (x, y - 8), (x + 6, y), (x, y + 8), (x - 6, y), borda=None) for x, y in ((-40, -28), (38, -36), (-34, 36), (30, 40), (0, -50))]; P_ = [(-46 + j * 8, 17 * k * sn(j * .65 + t * 4 * k)) for j in range(12)]; g.l((250, 214, 180), 13, *P_, ink=3); g.l((226, 150, 130), 4, *P_[1:-1]); g.f(P_[-1][0], P_[-1][1] - 1, 2, 'ink'); g.e(-28, -44, 16, 8, 'white', None)
@obj('chao-gelado', 210, 190, 'gelo-siberia', som='boop')
def _(g, t, u):
    """corte do chão gelado da Sibéria com a toca lá no fundo e a régua de 40 metros"""
    k = min(1, u * .8); g.b(-100, -166, 200, 166, (120, 150, 180)); g.r(-100, -166, 200, 13, 'white'); g.r(-100, -153, 200, 15, TERRA_); [g.P((160, 196, 222), (-90 + (j * 37) % 170, -128 + (j * 29) % 112), (-76 + (j * 37) % 170, -134 + (j * 29) % 112), (-70 + (j * 37) % 170, -122 + (j * 29) % 112), borda=None) for j in range(12)]; [g.l('white', 2, (x, -138), (x + 10, -90), (x - 4, -40)) for x in (-60, 50)]; g.o(TERRA2, (-20, -26, 16, 22, -26, 16)); [g.o('ouro', (-14 + j * 11, -20, 4)) for j in range(4)]; g.l((250, 214, 180), 4, (-10, -32), (-2, -35), (6, -31), (14, -34)); h = 112 * k; g.b(66, -150, 11, h + 6, 'verm'); g.P('verm', (58, -146 + h), (86, -146 + h), (72, -130 + h)); g.t('40 M', 40, -112, 'white', 2, True); [g.P(FOLHA2, (x - 9, -166), (x, -188), (x + 9, -166)) for x in (-70, -40, 20)]
# ================= boneca =================
@obj('boneca', 160, 200, 'boneca-robo', som='robo')
def _(g, t, u):
    """boneca robô nossa: vestido verde, laço, juntas e um olho que acende"""
    a = 5 * sn(t * 1.2); [g.l('white', 11, (s * 12, -48), (s * 13, -12)) or g.o('ink', (s * 14, -6, 8)) for s in (-1, 1)]; g.P(FOLHA2, (-20, -104), (20, -104), (42, -42), (-42, -42)); [g.r(-36 + j * 14, -50, 7, 5, 'ouro2') for j in range(6)]; g.b(-22, -88, 44, 8, 'white'); [(g.l((240, 208, 184), 9, (s * 20, -98), (s * 40, -74), ink=2), g.d(s * 40, -74, 5, 'aco'), g.l((240, 208, 184), 9, (s * 40, -74), (s * 32, -54), ink=2)) for s in (-1, 1)]; g.o((206, 160, 90), (a - 26, -140, 20, a - 28, -112, 13), (a + 26, -140, 20, a + 28, -112, 13)); g.o((240, 208, 184), (a, -134, 30)); g.o((206, 160, 90), (a - 18, -160, 12, a + 18, -160, 12)); [g.o('white', (a + s * 12, -134, 8)) for s in (-1, 1)]; g.d(a - 12, -134, 5, 'azul'); g.d(a + 12, -134, 5, 'verm'); g.h(a + 12, -134, 16, 'verm', .4 + .3 * sn(t * 4)); g.l('ink', 2, (a - 7, -116), (a, -113), (a + 7, -116)); g.l('aco2', 2, (a + 24, -124), (a + 16, -114), (a + 20, -106)); g.P('verm', (a, -170), (a - 18, -182), (a - 18, -160)); g.P('verm', (a, -170), (a + 18, -182), (a + 18, -160)); g.d(a, -170, 5, 'verm')
@obj('urso-ia', 170, 180, 'ursinho-falante', som='robo')
def _(g, t, u):
    """urso de pelúcia com alto-falante na barriga falando"""
    P1, P2_ = (222, 176, 130), (250, 220, 180); y = 2 * abs(sn(t * 6)); [g.o(P1, (s * 28, -14, 17)) or g.o(P2_, (s * 30, -12, 9)) for s in (-1, 1)]; g.o(P1, (0, -54, 36)); [g.o(P1, (s * 40, -66, 14)) for s in (-1, 1)]; [g.d(s * 30, -140 - y, 14, P1) or g.d(s * 30, -140 - y, 7, P2_) for s in (-1, 1)]; g.o(P1, (0, -114 - y, 37)); g.o(P2_, (0, -102 - y, 16)); g.o('ink', (0, -109 - y, 5)); [g.d(s * 15, -122 - y, 5, 'ink') for s in (-1, 1)]; g.d(0, -52, 20, 'aco2'); [g.f(-10 + (j % 4) * 7, -62 + (j // 4) * 7, 2, 'ink') for j in range(16)]; [g.l('ouro2', 3, *arco(0, -52, 34 + j * 13 + (t * 14) % 12, -.5, .5, 6)) for j in range(2)]; g.P('verm', (0, -80 - y), (-16, -88 - y), (-16, -72 - y)); g.P('verm', (0, -80 - y), (16, -88 - y), (16, -72 - y)); g.f(28, -36, 3, FOLHA if int(t * 3) % 2 else 'ink')
@obj('botao-desliga', 160, 160, 'desligar', som='boop')
def _(g, t, u):
    """chave geral grande que desce de liga para desliga"""
    k = min(1, max(0, u - .5) * 2.5); g.b(-52, -156, 104, 156, 'aco'); g.b(-42, -146, 84, 136, (70, 78, 104)); g.t('LIGA', 0, -138, FOLHA, 1); g.t('DESLIGA', 0, -22, 'verm', 1); g.b(-8, -116, 16, 84, 'ink'); y = -104 + 60 * k; g.l('aco2', 12, (0, -74), (0, y), ink=3); g.b(-26, y - 10, 52, 21, 'verm'); g.r(-22, y - 7, 44, 4, (255, 150, 140)); g.d(34, -92, 6, 'verm' if k >= 1 else FOLHA)
# ================= laser =================
@obj('visor-laser', 220, 150, 'raio-dos-olhos', False, 'zap')
def _(g, t, u):
    """homem de perfil com visor disparando o raio vermelho"""
    j = 3 * sn(t * 40); [g.r(-2, -30 - w + j * .3, 110, 2 * w, c) for w, c in ((15, (150, 20, 30)), (10, 'verm'), (4, (255, 220, 210)))]; g.h(6, -30, 36, 'verm', .7); g.b(-84, 34, 78, 40, (34, 60, 150)); g.P('ouro', (-70, 34), (-20, 34), (-34, 60), (-56, 60)); g.b(-54, 16, 26, 24, SB); g.o('sk2', (-42, -18, 37)); g.o('sk2', (-10, 0, 7)); g.o('mad2', (-66, -40, 17, -34, -56, 16)); g.o('mad2', (-70, -20, 12)); g.b(-52, -42, 54, 23, 'ouro'); g.b(-32, -36, 36, 11, 'verm'); g.d(-50, -30, 9, 'aco'); g.l('ink', 3, (-26, 10), (-12, 8)); [g.f(100 - (k * 17) % 30, -30 + ((k * 29 + t * 60) % 44) - 22, 2.4, 'ouro2') for k in range(7)]
@obj('ponteira-laser', 200, 120, 'laser-ponteira', False, 'zap')
def _(g, t, u):
    """canetinha de laser com o aviso de 5 miliwatts e o olho"""
    g.b(-94, -14, 76, 24, 'aco2'); g.b(-94, -14, 14, 24, 'ouro'); g.b(-24, -11, 12, 18, 'aco'); g.o('verm', (-52, -14, 5)); g.l('verm', 4, (-12, -2), (52, -2)); g.h(54, -2, 22, 'verm', .6); g.e(70, -2, 30, 20, 'white'); g.d(62, -2, 11, (100, 160, 110)); g.d(60, -2, 5, 'verm'); g.b(-94, 24, 98, 26, 'ouro'); g.t('0,005 WATT', -45, 34, 'ink', 1); g.P('verm', (24, -54), (42, -24), (6, -24)); g.t('!', 24, -45, 'white', 2)
@obj('laser-navio', 220, 160, 'canhao-laser', som='zap')
def _(g, t, u):
    """navio com canhão de laser acertando um drone que pega fogo"""
    g.b(-108, -20, 216, 20, (40, 110, 170)); g.P('aco2', (-104, -46), (34, -46), (18, -14), (-92, -14)); g.b(-76, -74, 52, 28, 'aco'); [g.r(-70 + j * 12, -66, 7, 7, CEU) for j in range(4)]; g.b(-62, -94, 12, 20, 'aco2'); g.o('aco', (-6, -58, 13)); x, y = 72, -132 + 3 * sn(t * 4); g.l('verm', 9, (2, -66), (x - 6, y + 6)); g.l('white', 3, (2, -66), (x - 6, y + 6)); g.h(x, y, 28, 'laranja', .7); g.b(x - 14, y - 6, 28, 12, 'ink'); [(g.l('ink', 3, (x, y), (x + s * 26, y - 10)), g.e(x + s * 26, y - 13, 11, 3, 'aco')) for s in (-1, 1)]; [g.o(('laranja', 'ouro2')[j % 2], (x - 8 + j * 5, y - 8 - (t * 50 + j * 9) % 20, 6 - j)) for j in range(4)]; [g.l('white', 2, (-100 + j * 44, -9 + 2 * sn(t * 3 + j)), (-80 + j * 44, -9 + 2 * sn(t * 3 + j))) for j in range(5)]
@obj('cabeca-quente', 180, 180, 'calor-na-cabeca', False, 'boop')
def _(g, t, u):
    """de cada raio, metade vira calor dentro da cabeça: rosto fervendo com termômetro"""
    k = .5 - .5 * cs(min(u * 1.3, 3.14)); C = tuple(int(a + (b - a) * k) for a, b in zip((232, 176, 130), (240, 74, 50))); g.o(C, (-22, 6, 50)); [g.o(C, (-22 + s * 50, 8, 9)) for s in (-1, 1)]; g.o('mad2', (-50, -34, 14, 6, -34, 14)); g.b(-60, -12, 76, 20, 'ouro'); g.b(-54, -7, 64, 10, 'verm'); g.l('ink', 4, (-36, 34), (-28, 30), (-18, 35), (-8, 30)); [g.o('white', (-60 + j * 26, -54 - (t * 26 + j * 11) % 28, 8 - j % 3)) for j in range(4)]; g.o('white', (62, -60, 11, 62, 40, 11)); g.d(62, 44, 14, 'verm'); g.b(57, 40 - 92 * k, 10, 92 * k + 2, 'verm'); [g.l('ink', 2, (74, -50 + j * 18), (82, -50 + j * 18)) for j in range(5)]
# ================= telecinese =================
@obj('braco-cafe', 220, 180, 'braco-robo', som='robo')
def _(g, t, u):
    """mulher na cadeira de rodas com fio na cabeça e o braço robô trazendo o café"""
    k = min(1, u * .7); g.d(-52, -28, 27, 'aco2'); g.d(-52, -28, 20, (70, 78, 104)); [g.l('aco', 2, (-52, -28), (-52 + 20 * cs(b + t * .3), -28 + 20 * sn(b + t * .3))) for b in np.linspace(0, 5.2, 6)]; g.b(-86, -96, 10, 60, 'ink'); g.b(-80, -52, 58, 10, 'ink'); g.o('azul', (-60, -80, 17, -58, -60, 15)); g.l((60, 70, 110), 13, (-56, -52), (-22, -50), (-18, -14), ink=3); g.l('azul', 9, (-56, -80), (-38, -58), ink=2); g.o('mad2', (-64, -118, 20, -74, -98, 10)); g.o('sk2', (-56, -114, 17)); g.z(-48, -116, 4, .1); g.l('ink', 2, (-48, -104), (-42, -106)); g.b(-68, -142, 16, 9, 'aco'); g.l('ouro', 3, (-60, -142), (-40, -172), (40, -172), (84, -120)); [g.f(-40 + 80 * ((t * .7 + j / 3) % 1), -172, 4, 'ouro2') for j in range(3)]; g.b(66, -18, 36, 18, 'aco2'); x, y = 34 - 52 * k, -84 - 18 * k; g.l('aco', 12, (84, -18), (90, -78), (x + 26, y + 2), ink=3); [g.d(a, b, 8, 'verm') for a, b in ((84, -20), (90, -78))]; g.b(x - 6, y - 14, 20, 30, 'white'); g.r(x - 6, y - 4, 20, 9, 'mad'); g.l('white', 2, (x + 4, y - 18), (x + 2, y - 28 - 3 * sn(t * 4))); [g.l('aco2', 6, (x + 28, y + 2), (x + 15, y + q), ink=2) for q in (-10, 12)]
@obj('campo-fraco', 200, 170, 'cabeca-contra-ima', False, 'boop')
def _(g, t, u):
    """cabeça com ondinhas minúsculas contra um ímã enorme"""
    g.o('sk2', (-62, 10, 27)); g.o('mad2', (-74, -12, 10, -52, -14, 10)); [g.z(-62 + s * 9, 10, 4, .4) for s in (-1, 1)]; [g.l('ouro2', 2, *arco(-62, 10, 34 + j * 6, -2.2, -.9, 6)) for j in range(2)]; g.t('CÉREBRO', -62, 48, 'white', 1, True); [g.l((110, 170, 250), 3, *arco(44, -8, 56 + j * 12 + (t * 12) % 12, -2.6, -.5, 9)) for j in range(3)]; g.l('verm', 26, *arco(44, -4, 30, pi, 2 * pi, 10), (74, 26), ink=4); g.l('verm', 26, (14, -4), (14, 26), ink=4); [g.b(x - 13, 22, 26, 17, 'white') for x in (14, 74)]; g.t('TERRA', 44, 48, 'white', 1, True)
# ================= dois sóis =================
@cen('dois-sois', 'tatooine deserto-dois-sois')
def _():
    im = _base('#2a1c40', (238, 140, 96), (255, 206, 150)); [ep.disc(im, x, y, r + 5, (255, 206, 140)) or ep.disc(im, x, y, r, c) for x, y, r, c in ((92, 172, 18, (255, 244, 214)), (138, 196, 13, (255, 150, 96)))]
    [P2(im, [(x, 240), (x + 10, 240 - h), (x + w - 14, 240 - h + 3), (x + w, 240)], (150, 86, 86)) for x, w, h in ((176, 62, 36), (-16, 58, 26), (228, 60, 52))]
    for y, a, c in ((236, 10, (214, 146, 92)), (256, 14, (232, 170, 108)), (280, 8, (206, 138, 82))): P2(im, [(x, y + a * math.sin(x * .023 + y * .7)) for x in range(0, 271, 9)] + [(270, 340), (0, 340)], c, None); [rect(im, (k * 47 + y) % 250, y + 14 + (k * 7) % 14, 20, 1, tuple(int(v * .86) for v in c)) for k in range(8)]
    C, C2 = (240, 222, 190), (204, 180, 146); ep.disc(im, 204, 262, 27, K['ink']); ep.disc(im, 204, 262, 25, C); rect(im, 176, 262, 58, 28, C); rect(im, 176, 284, 58, 4, C2); rect(im, 197, 264, 15, 24, (70, 50, 60)); rect(im, 181, 268, 9, 7, (70, 50, 60)); ep.disc(im, 48, 270, 14, C2); rect(im, 32, 270, 32, 14, C2); [rect(im, x, 232, 3, 58, (110, 96, 100)) for x in (246, 252)]; rect(im, 240, 236, 20, 6, (110, 96, 100))
    return _fim(im, '#2a1c40', AREIA, 'areia', 'poeira')
@obj('dois-sois-gira', 210, 170, 'orbita-dupla', False, 'whoosh')
def _(g, t, u):
    """duas estrelas girando uma na outra e o planeta em volta"""
    [g.f(98 * cs(b), 70 * sn(b), 1.6, 'white') for b in np.linspace(0, 6.2, 40)]; a = t * 1.4; L = [(22 * cs(a), 12 * sn(a), 23, 'ouro2', 'ouro'), (-34 * cs(a), -19 * sn(a), 12, 'laranja', 'verm')]; [(g.h(x, y, r * 1.8, h, .5), g.d(x, y, r, c)) for x, y, r, c, h in sorted(L, key=lambda q: q[1])]; b = t * .5 + .6; x, y = 98 * cs(b), 70 * sn(b); g.d(x, y, 13, (210, 170, 120)); g.r(x - 11, y - 3, 22, 4, (240, 210, 160)); g.l((240, 220, 180), 3, (x - 20, y + 5), (x + 20, y - 5))
@obj('sombras-duas', 200, 160, 'duas-sombras', som='pop')
def _(g, t, u):
    """pessoa com duas sombras no chão e dois sóis"""
    g.d(-62, -138, 17, 'ouro2'); g.d(-26, -146, 11, 'laranja'); g.h(-62, -138, 28, 'ouro', .5); g.o(AREIA, (-86, -10, 18, 86, -10, 18)); [g.P(c, (-6, -14), (14, -14), (x + 8, -1), (x - 6, -9), borda=None) or g.e(x, -6, 12, 6, c, None) for x, c in ((84, (120, 80, 60)), (-60, (150, 100, 70)))]; _pessoa(g, 4, -8, 1.05, 'white', (190, 160, 120), (206, 160, 90))
# ================= crescer =================
@obj('cogumelo-poder', 170, 170, 'cogumelo', som='pop')
def _(g, t, u):
    """cogumelo grande nosso: chapéu vermelho em gomos claros, lamelas e carinha"""
    k = 1 + .05 * sn(t * 5); g.o((250, 232, 204), (-16, -34, 22, 16, -34, 22), (0, -18, 26)); [g.z(s * 10, -34, 5, .1) for s in (-1, 1)]; g.l('ink', 3, *arco(0, -26, 8, .3, 2.8, 6)); g.P('verm', *[(76 * k * cs(b), -62 + 84 * k * sn(b)) for b in np.linspace(pi, 2 * pi, 18)], (62, -48), (-62, -48)); g.P((190, 40, 50), (-76, -62), (76, -62), (62, -48), (-62, -48), borda=None); [g.o('white', (x, y, r)) for x, y, r in ((0, -112, 17), (-46, -86, 12), (46, -86, 12), (-22, -72, 6), (24, -74, 6))]; g.e(-34, -122, 12, 5, (255, 150, 140), None)
@obj('homem-alto', 200, 220, 'mais-alto-do-mundo', som='pop')
def _(g, t, u):
    """homem de 2,72 m do lado de uma pessoa comum e de uma porta"""
    g.b(-94, -136, 62, 136, 'mad'); g.b(-87, -129, 48, 129, (170, 110, 70)); g.d(-46, -64, 4, 'ouro'); _pessoa(g, 2, 0, 1.12, 'verm'); k = 1.86; x = 56; [(g.l((50, 56, 90), 14, (x + s * 9, -84), (x + s * 11, -8), ink=3), g.o('ink', (x + s * 12, -4, 7, x + s * 20, -4, 6))) for s in (-1, 1)]; g.b(x - 21, -152, 42, 72, (90, 100, 140)); g.P('white', (x - 8, -152), (x + 8, -152), (x, -128)); g.l('verm', 4, (x, -148), (x, -122)); [g.l((90, 100, 140), 10, (x + s * 21, -144), (x + s * 29, -90), ink=3) or g.o('sk2', (x + s * 29, -84, 6)) for s in (-1, 1)]; g.o('sk2', (x, -172, 17)); g.o('mad2', (x - 10, -185, 7, x + 10, -186, 7)); [g.z(x + s * 6, -172, 3.6, .2) for s in (-1, 1)]; g.l('ink', 2, (x - 5, -162), (x + 5, -162)); g.t('2,72 M', x - 4, -208, 'ouro2', 2, True)
@obj('cogumelo-noite', 210, 150, 'cogumelo-cresce', som='boing')
def _(g, t, u):
    """botãozinho no chão que incha com água até virar cogumelo"""
    k = .18 + .82 * (1 - math.exp(-1.1 * u)); g.o(TERRA_, (-90, -4, 12, 90, -4, 12)); [g.l(TERRA2, 2, (x, 2), (x + 9 * s, 8)) for x in range(-80, 90, 20) for s in (-1, 1)]; [(g.b(x - 9 * q, -12 - 62 * q, 18 * q, 64 * q, (240, 226, 204)), g.P((214, 150, 104), *[(x + 36 * q * cs(b), -12 - 58 * q + 34 * q * sn(b)) for b in np.linspace(pi, 2 * pi, 12)]), [g.f(x - 16 * q + j * 14 * q, -12 - 74 * q, 4 * q, (244, 206, 166)) for j in range(3)]) for x, q in ((-56, k * .8), (4, k * 1.35), (64, k))]; [g.o('azul2', (-70 + j * 34, -2 - (t * 24 + j * 9) % 34, 4)) for j in range(5)]
# ================= diamante =================
@obj('picareta', 170, 170, 'picareta-diamante', som='clank')
def _(g, t, u):
    """picareta com cabeça de diamante azul batendo na pedra"""
    a = -.9 + .8 * abs(sn(t * 3)); R = lambda p, q: (-34 + p * cs(a) - q * sn(a), -18 + p * sn(a) + q * cs(a)); A, A2 = (90, 220, 226), (180, 250, 250); g.o((130, 130, 144), (52, -14, 22, 30, -10, 16)); [g.l('ink', 2, (44, -30), (50, -16), (42, -6)) for _q in (0,)]; g.l('mad', 13, R(0, 0), R(96, 0), ink=3); g.P(A, *[R(*p) for p in ((84, -12), (84, -34), (70, -52), (58, -60), (76, -62), (98, -44), (106, -14), (106, 14), (98, 44), (76, 62), (58, 60), (70, 52), (84, 34), (84, 12))]); g.l(A2, 4, R(98, -30), R(101, 0), R(98, 30)); [g.f(*R(90, q), 2.4, 'white') for q in (-28, 0, 28)]; abs(sn(t * 3)) > .8 and [g.l('ouro2', 3, (44 + 12 * cs(b), -44 + 12 * sn(b)), (44 + 24 * cs(b), -44 + 24 * sn(b))) for b in (-2.4, -1.6, -.8, 0)]
@obj('diamante-quebra', 190, 170, 'martelo-no-diamante', som='crack')
def _(g, t, u):
    """martelo comum acertando um diamante, que racha em cacos"""
    k = (u * .5) % 1; a = -1.0 * max(0, 1 - k / .25) if k < .25 else -.14 * max(0, 1 - (k - .25) * 4); q = max(0, k - .25) * 1.6; A, A2, A3 = (120, 220, 240), (200, 246, 255), (70, 160, 200); g.b(-88, -14, 176, 14, 'aco2'); T = [((-30, -56), (-10, -56), (-4, -16)), ((-10, -56), (14, -56), (-4, -16)), ((14, -56), (32, -42), (-4, -16)), ((-30, -56), (-42, -42), (-4, -16))]
    [g.P((A, A2, A3, A)[j], *[(x - 10 + (-22, -6, 24, -34)[j] * q, min(-14, y - (10, 26, 14, 6)[j] * q + 30 * q * q)) for x, y in P_]) for j, P_ in enumerate(T)]; R = lambda p, w: (84 + p * cs(a) - w * sn(a), -64 + p * sn(a) + w * cs(a)); g.l('mad', 11, R(0, 0), R(-86, 0), ink=3); g.P('aco', *[R(*p) for p in ((-104, -24), (-78, -24), (-78, 8), (-104, 8))]); q > 0 and q < .5 and [g.l('white', 3, (-12 + 26 * cs(b), -52 + 26 * sn(b)), (-12 + 44 * cs(b), -52 + 44 * sn(b))) for b in (-2.6, -2, -1.2, -.4)]
@obj('serra-diamante', 190, 170, 'disco-diamantado', som='clank')
def _(g, t, u):
    """disco de corte com pontinhos de diamante serrando concreto"""
    g.b(-92, -46, 184, 46, (150, 146, 150)); [g.f(-84 + (j * 31) % 168, -38 + (j * 13) % 32, 2.4, (120, 116, 122)) for j in range(20)]; g.r(-10, -48, 20, 34, (70, 66, 76)); x, y = 0, -78; g.d(x, y, 56, 'aco'); [g.P((120, 220, 240), (x + 56 * cs(b), y + 56 * sn(b)), (x + 63 * cs(b + .1), y + 63 * sn(b + .1)), (x + 56 * cs(b + .22), y + 56 * sn(b + .22))) for b in np.linspace(0, 5.9, 16) + t * 5]; g.d(x, y, 40, (186, 194, 210)); [g.d(x + 26 * cs(b), y + 26 * sn(b), 5, 'aco2') for b in np.linspace(0, 4.7, 4) + t * 5]; g.d(x, y, 12, 'verm'); [g.f(12 + (t * 90 + j * 13) % 60, -50 - ((t * 70 + j * 23) % 40), 2.4, 'ouro2' if j % 2 else 'white') for j in range(9)]
@obj('terra-funda', 200, 210, 'diamante-fundo', som='rumble')
def _(g, t, u):
    """corte da Terra: cidade em cima, camadas e o diamante a 150 km"""
    k = min(1, u * .7); [g.b(-96, y, 192, h, c) for y, h, c in ((-160, 34, TERRA_), (-126, 44, (150, 84, 58)), (-82, 82, (196, 84, 48)))]; [g.f(-86 + (j * 43) % 172, -74 + (j * 31) % 66, 4 + j % 3, (240, 130, 60)) for j in range(13)]; [g.b(-88 + j * 15, -160 - h, 13, h, ('aco2', 'azul2', 'aco')[j % 3]) for j, h in enumerate((22, 36, 16, 30, 24))]; g.P(FOLHA, (30, -160), (42, -184), (54, -160)); x = 52; g.b(x - 5, -158, 10, 118 * k, 'white'); g.P('white', (x - 13, -42 - 118 * (1 - k)), (x + 13, -42 - 118 * (1 - k)), (x, -26 - 118 * (1 - k))); g.P((120, 220, 240), (-34, -52), (-12, -52), (-2, -40), (-23, -16), (-44, -40)); g.l('white', 2, (-44, -40), (-2, -40)); g.h(-23, -36, 34, (150, 240, 255), .4 + .2 * sn(t * 3)); g.t('150 KM', 4, -114, 'white', 2, True)
# ================= feno =================
@obj('monte-feno', 200, 150, 'feno palha', som='thud')
def _(g, t, u):
    """monte de feno alto com fios espetados"""
    F, F2, F3 = (232, 190, 88), (250, 220, 130), (186, 140, 56); g.o(F, (-62, -22, 26, 62, -22, 26), (-34, -58, 30, 34, -58, 30), (0, -92, 28)); [g.l((F2, F3)[j % 2], 3, (x, y), (x + 14 * cs(j * 1.9), y + 9 * sn(j * 1.9))) for j in range(46) for x, y in [(-70 * (1 - ((j * 37) % 100) / 135) + ((j * 53) % 100) / 100 * 140 * (1 - ((j * 37) % 100) / 135), -8 - ((j * 37) % 100) * 1.0)]]; [g.l(F2, 3, (s * (74 - j * 18), -36 - j * 22), (s * (88 - j * 17), -48 - j * 24 + 2 * sn(t * 3 + j)), ink=1) for s in (-1, 1) for j in range(4)]; g.l('mad', 7, (66, -4), (90, -118), ink=2); [g.l('aco', 4, (90 + q * 8 - 1, -116), (92 + q * 8, -140), ink=1) for q in (-1, 0, 1)]
@obj('torre-pulo', 180, 230, 'torre-e-feno', som='whoosh')
def _(g, t, u):
    """torre alta de pedra, alguém em queda e um montinho de feno lá embaixo"""
    P_, P2_ = (176, 160, 150), (140, 124, 120); g.b(-86, -196, 62, 196, P_); [g.r(-82 + (j % 2) * 14 + q * 28, -190 + j * 14, 16, 3, P2_) for j in range(13) for q in range(2)]; [g.b(-92 + j * 20, -212, 14, 18, P_) for j in range(4)]; g.b(-64, -168, 18, 28, 'ink'); k = (t * .55) % 1; y = -200 + 176 * k * k; x = -6 + 46 * min(1, k * 1.3); g.o('white', (x, y, 9)); g.o((150, 40, 50), (x - 12, y - 3, 6)); g.d(x + 11, y + 4, 7, 'sk2'); [g.l('white', 7, (x + 2, y), (x + 8, y + s * 17), ink=2) for s in (-1, 1)]; [g.l('white', 6, (x - 8, y), (x - 24, y + s * 7), ink=2) for s in (-1, 1)]; g.o((232, 190, 88), (30, -10, 14, 72, -10, 14), (50, -24, 14)); [g.l((186, 140, 56), 2, (28 + j * 9, -8 - (j % 3) * 8), (36 + j * 9, -14 - (j % 3) * 8)) for j in range(6)]; [g.l('white', 2, (x - 6 + j * 8, y - 40), (x - 6 + j * 8, y - 22)) for j in range(3)]
@obj('metros-feno', 200, 170, 'altura-feno', som='pop')
def _(g, t, u):
    """prédio de quatro andares com a marca de 12 metros do lado do feno"""
    g.b(-90, -164, 84, 164, (200, 120, 90)); [g.b(-80 + (j % 3) * 24, -152 + (j // 3) * 40, 17, 24, CEU if (j + 1) % 4 else 'ouro2') for j in range(12)]; [g.r(-90, -126 + j * 40, 84, 3, (150, 84, 66)) for j in range(3)]; k = min(1, u); g.b(12, -164 * k, 9, 164 * k, 'verm'); [g.l('verm', 3, (6, -j * 40), (28, -j * 40), ink=1) for j in range(1, 5) if j * 40 <= 164 * k]; g.t('12 M', 58, -150, 'white', 2, True); g.o((232, 190, 88), (46, -10, 13, 86, -10, 13), (66, -22, 13)); [g.l((186, 140, 56), 2, (42 + j * 9, -8 - (j % 3) * 8), (50 + j * 9, -14 - (j % 3) * 8)) for j in range(6)]
# ================= banho =================
@obj('bacteria-suor', 200, 160, 'bacterias-do-suor', False, 'pop')
def _(g, t, u):
    """gota de suor sendo devorada por bactérias sorridentes, com o cheiro subindo"""
    g.P(CEU, (0, -52), (26, -6), *arco(0, 8, 30, 0, pi, 10), (-26, -6)); g.e(-10, 4, 6, 11, 'white', None); [(g.o(c, (x + 4 * sn(t * 4 + j), y, 14, x + 14 + 4 * sn(t * 4 + j), y, 14)), [g.l(c, 3, (x - 6 + q * 9, y - 12), (x - 8 + q * 10, y - 22 + 3 * sn(t * 8 + q))) for q in range(4)], [g.z(x + 2 + q * 11 + 4 * sn(t * 4 + j), y - 3, 3.6, .1) for q in (0, 1)], g.e(x + 7 + 4 * sn(t * 4 + j), y + 6, 6, 2 + 3 * abs(sn(t * 7 + j)), 'ink')) for j, (x, y, c) in enumerate(((-70, 14, (130, 200, 90)), (44, 20, (200, 120, 200)), (-26, 54, (240, 160, 80))))]; [g.l((170, 200, 90), 4, *[(-60 + j * 56 + 7 * sn(q + t * 4), -34 - q * 9) for q in range(5)], ink=1) for j in range(3)]
@obj('sujo-banho', 180, 200, 'homem-sujo', som='pop')
def _(g, t, u):
    """homem com crosta de sujeira, moscas e nuvem de cheiro"""
    _pessoa(g, 0, 0, 1.62, 'ouro', (70, 90, 60), 'ink'); [g.o((110, 80, 54), (x, y, r)) for x, y, r in ((-12, -128, 6), (13, -140, 5), (-18, -86, 7), (14, -72, 8), (-10, -30, 6), (16, -20, 5))]; [g.l((170, 200, 90), 4, *[(s * 58 + 7 * sn(q + t * 4 + s), -70 - q * 15) for q in range(6)], ink=1) for s in (-1, 1)]; [(g.d(44 * cs(t * 3 + j * 2.1), -166 + 16 * sn(t * 4 + j), 3.4, 'ink'), g.e(44 * cs(t * 3 + j * 2.1), -171 + 16 * sn(t * 4 + j), 4, 2, 'white', None)) for j in range(3)]
@obj('sabonete', 170, 110, 'sabao', False, 'pop')
def _(g, t, u):
    """sabonete com espuma e bolhas"""
    g.o((250, 190, 210), (-44, 8, 24, 44, 8, 24)); g.o((255, 220, 232), (-40, 0, 14, 40, 0, 14)); g.t('SABÃO', 0, 0, (150, 40, 90), 2); [g.d(-66 + j * 22, 30 + 4 * sn(j * 2), 11, 'white') for j in range(7)]; [g.d(-60 + j * 28, -24 - (t * 22 + j * 13) % 34, 5 + j % 3 * 2, (206, 236, 250)) for j in range(5)]
# ================= curupira e saci =================
@obj('pe-virado', 190, 180, 'pes-para-tras', som='pop')
def _(g, t, u):
    """pernas de lado: calcanhar na frente e dedos para trás, com seta para onde ele vai"""
    a = 3 * sn(t * 3); S = SB; [(g.l(S, 24, (x + a, -168), (x, -96), (x + 3, -26), ink=4), g.o(S, (x + 8, -12, 13), (x - 14, -9, 11, x - 40, -8, 9)), [g.o(S, (x - 48, -14 + q * 4, 4)) for q in range(3)], g.l((160, 104, 74), 3, (x + 3, -98), (x + 11, -92))) for x in (-20, 34)]; [g.P(FOLHA if j % 2 else FOLHA2, (-46 + j * 15, -178), (-30 + j * 15, -178), (-38 + j * 15, -146)) for j in range(7)]; _seta(g, 'ouro', 58, -130, 92, -130, 6)
@obj('pegadas-falsas', 220, 130, 'pegadas', som='pop')
def _(g, t, u):
    """pegadas apontando para um lado e ele indo para o outro"""
    g.o(TERRA_, (-90, -22, 20, 90, -22, 20)); [(g.o(TERRA2, (x, -26 + (j % 2) * 12, 7, x - 12, -26 + (j % 2) * 12, 5)), [g.f(x - 20, -30 + (j % 2) * 12 + q * 4, 2, TERRA2) for q in range(3)]) for j, x in enumerate(range(-66, 100, 27)) if j * .2 < u * 1.2]; _seta(g, 'verm', 10, -62, -84, -62, 7); g.t('O RASTRO', -40, -86, 'white', 1, True); _seta(g, FOLHA, 24, -112, 92, -112, 7); g.t('ELE', 58, -98, 'white', 1, True)
@obj('alavanca-pe', 200, 160, 'pe-alavanca', som='pop')
def _(g, t, u):
    """pé normal empurrando o chão com os dedos, com a força no calcanhar"""
    k = .5 + .5 * sn(t * 3); h = 26 * k; g.b(-96, -8, 192, 8, 'mad'); g.l('sk2', 34, (-34, -148), (-40, -46 - h), ink=4); g.P('sk2', (-62, -30 - h), (-50, -58 - h), (-14, -52 - h * .7), (40, -28), (70, -22), (72, -8), (34, -8), (-54, -12 - h)); [g.o('sk2', (70 + j * 4, -13, 6)) for j in range(2)]; g.l('verm', 6, (-56, -122), (-58, -36 - h), ink=2); _seta(g, 'ouro', -78, -14, -78, -46 - h * .6, 6); _seta(g, FOLHA, 30, -92, 84, -92, 7)
@obj('canguru', 210, 200, 'canguru-pula', som='boing')
def _(g, t, u):
    """canguru no ar com mola desenhada no tendão"""
    q = abs(sn(t * 3)); y = -26 * q; C, C2 = (196, 128, 84), (236, 190, 148); g.l(C, 15, (-26, -52 + y), (-62, -30 + y), (-98, -34 + y - 10 * q), ink=3); g.o(C, (-14, -66 + y, 32), (18, -96 + y, 22)); g.o(C2, (4, -62 + y, 17)); g.l(C, 13, (28, -112 + y), (42, -140 + y), ink=3); [g.o(C, (38 + s * 7, -174 + y, 6, 42 + s * 5, -154 + y, 6)) for s in (-1, 1)]; g.o(C, (48, -146 + y, 16)); g.o(C2, (62, -140 + y, 9)); g.d(70, -143 + y, 3, 'ink'); g.z(52, -150 + y, 4, .1); g.l(C, 8, (28, -92 + y), (46, -78 + y), ink=2); f = -8 + y * .55; g.l(C, 18, (-10, -56 + y), (14, -38 + y), ink=3); g.l(C, 11, (14, -38 + y), (-14, f - 8), ink=3); g.l(C, 11, (-14, f - 6), (28, f), ink=3); [g.l('ouro2', 4, (-20 + (j % 2) * 9 + j * 1.2, f - 6 - j * 4.6), (-20 + ((j + 1) % 2) * 9 + (j + 1) * 1.2, f - 10.6 - j * 4.6), ink=1) for j in range(6)]
@obj('redemoinho-po', 160, 200, 'redemoinho', som='whoosh')
def _(g, t, u):
    """redemoinho de poeira com folhas"""
    C = [(222, 178, 122), (196, 146, 96), (240, 206, 156)]; [g.e(9 * sn(t * 3 + j * .5), -6 - j * 14, 14 + j * 4.4, 8 + j * .5, C[j % 3]) for j in range(13)]; [g.l('white', 2, *arco(9 * sn(t * 3 + j * .5), -6 - j * 14, 12 + j * 4, .4 + t * 6 + j, 1.6 + t * 6 + j, 5)) for j in range(1, 13, 2)]; [g.P((FOLHA, 'laranja')[j % 2], (x, y), (x + 9, y - 6), (x + 14, y + 2)) for j in range(7) for x, y in [((26 + j * 6) * cs(t * 5 + j * 1.7), -20 - j * 24)]]
@obj('pula-um-pe', 160, 200, 'saci uma-perna', som='boing')
def _(g, t, u):
    """homem de gorro vermelho equilibrado numa perna só, pulando"""
    q = abs(sn(t * 4)); y = -22 * q; S = (120, 76, 54); g.e(0, 0, 26 - 8 * q, 4, (60, 50, 60), None); g.l(S, 17, (0, -66 + y), (6 - 5 * q, -38 + y), (0, -10 + y), ink=3); g.o(S, (2, -7 + y, 8, 15, -5 + y, 6)); g.P('verm', (-20, -90 + y), (20, -90 + y), (22, -58 + y), (-22, -58 + y)); g.b(-20, -126 + y, 40, 40, 'ouro'); g.r(-20, -104 + y, 40, 5, 'verm'); [g.l(S, 10, (s * 17, -114 + y), (s * 42, -122 + y + s * 8 * sn(t * 4)), ink=3) for s in (-1, 1)]; g.o(S, (0, -144 + y, 22)); [g.z(s * 8, -144 + y, 5, .1) for s in (-1, 1)]; g.l('ink', 3, *arco(0, -140 + y, 8, .5, 2.6, 6)); g.o((146, 96, 70), (0, -141 + y, 4)); g.P('verm', (-24, -152 + y), (24, -152 + y), (12, -186 + y), (-24 - 6 * q, -192 + y + 14 * q), (-14, -176 + y)); g.b(-26, -158 + y, 52, 9, (200, 40, 50))
# ================= nanorrobô =================
@obj('submarino-veia', 220, 150, 'mini-submarino', False, 'sonar')
def _(g, t, u):
    """submarino minúsculo dentro da veia com glóbulos vermelhos passando"""
    g.b(-108, -72, 216, 144, (150, 40, 56)); g.r(-108, -56, 216, 112, (206, 74, 82)); [g.o((236, 120, 118), (-100 + j * 34, s * 62, 12)) for j in range(7) for s in (-1, 1)]; [(g.e(x, y, 15, 11, (232, 40, 50)), g.e(x, y, 7, 4, (180, 24, 40), None)) for j in range(6) for x, y in [(108 - (t * 50 + j * 41) % 216, -42 + (j * 37) % 86)] if abs(y) > 24 or abs(x) > 62]; y = 4 * sn(t * 2); g.o('white', (-34, y, 22, 34, y, 22)); g.b(-14, -36 + y, 26, 18, 'white'); g.l('aco', 4, (4, -36 + y), (4, -50 + y), (14, -50 + y)); [g.d(x, y, 9, CEU) for x in (-22, 4)]; g.d(38, y, 13, CEU); g.d(38, y, 5, 'sk2'); g.r(-50, 12 + y, 98, 4, 'verm'); [g.P('ouro', (-54, y), (-66, y + s * 15 * sn(t * 14)), (-60, y)) for s in (-1, 1)]; g.h(66, y, 18, 'ouro2', .4)
@obj('capsula-guiada', 210, 160, 'robozinho-ima', False, 'boop')
def _(g, t, u):
    """bolinha com ímã andando na veia, puxada por um ímã de fora, até o entupimento"""
    g.b(-104, -2, 208, 58, (206, 74, 82)); [g.r(-104, y, 208, 7, (150, 40, 56)) for y in (-4, 50)]; k = min(1, u * .4); x = -76 + 104 * k; g.o((120, 24, 40), (74, 16, 17, 78, 38, 17)); g.t('COÁGULO', 60, 64, 'white', 1, True); g.d(x, 26, 12, 'aco'); g.d(x, 26, 6, 'ouro'); g.f(x - 4, 21, 2.4, 'white'); g.h(x, 26, 22, 'ouro2', .4); g.l('verm', 15, (x - 18, -36), (x - 18, -58), *arco(x, -58, 18, pi, 2 * pi, 8), (x + 18, -36), ink=3); [g.b(x + s * 18 - 8, -38, 16, 11, 'white') for s in (-1, 1)]; [g.l((110, 170, 250), 2, (x + s * 10, -20 + (t * 20) % 8), (x + s * 5, 4 + (t * 20) % 8)) for s in (-1, 0, 1)]
# ================= nave que gira =================
@obj('nave-roda', 210, 210, 'estacao-giratoria', False, 'whoosh')
def _(g, t, u):
    """estação em forma de roda girando no espaço, janelas e gente andando na borda"""
    a = t * .7; g.l('white', 24, *[(80 * cs(b), 80 * sn(b)) for b in np.linspace(0, 2 * pi, 33)], ink=4); [g.b(80 * cs(b) - 4, 80 * sn(b) - 4, 8, 8, 'ouro2' if j % 3 else 'azul') for j, b in enumerate(np.linspace(0, 2 * pi, 19)[:-1] + a)]; [g.l('aco', 11, (18 * cs(b), 18 * sn(b)), (68 * cs(b), 68 * sn(b)), ink=3) for b in np.linspace(0, 2 * pi, 5)[:-1] + a]; g.d(0, 0, 23, 'aco2'); g.d(0, 0, 14, 'white'); g.d(0, 0, 5, 'verm'); _seta(g, 'ouro', 34, -100, 62, -88, 5)
@obj('balde-gira', 180, 190, 'balde-de-agua', som='whoosh')
def _(g, t, u):
    """pessoa girando um balde de água de cabeça para baixo sem derramar"""
    _pessoa(g, 0, 0, .98, 'verm', br=((-1, 10),)); a = t * 5; x, y = 15 + 0, -62; bx, by = x + 62 * cs(a), y + 62 * sn(a); g.l('sk2', 9, (x, y), (x + 26 * cs(a), y + 26 * sn(a)), ink=2); g.l('white', 2, (x + 26 * cs(a), y + 26 * sn(a)), (bx, by)); R = lambda p, q: (bx + p * cs(a) - q * sn(a), by + p * sn(a) + q * cs(a)); g.P('aco', *[R(*p) for p in ((-4, -17), (28, -13), (28, 13), (-4, 17))]); g.P('azul2', *[R(*p) for p in ((4, -14), (25, -11), (25, 11), (4, 14))]); [g.f(x + 88 * cs(b), y + 88 * sn(b), 1.7, 'white') for b in np.linspace(0, 6, 22)]
@obj('dentro-roda', 210, 170, 'chao-curvo', som='robo')
def _(g, t, u):
    """por dentro da roda: chão curvo que sobe, alguém correndo com os pés para fora"""
    P_ = [(136 * cs(b), -140 + 136 * sn(b)) for b in np.linspace(.42, pi - .42, 18)]; Q = [(118 * cs(b), -140 + 118 * sn(b)) for b in np.linspace(.42, pi - .42, 18)]; g.P((214, 220, 236), *P_, *Q[::-1]); [g.b(110 * cs(b) - 7, -140 + 110 * sn(b) - 16, 14, 18, ('verm', 'azul', 'ouro')[j % 3]) for j, b in enumerate((.62, .86, 2.3, 2.54))]; [g.f(127 * cs(b), -140 + 127 * sn(b), 3, 'ouro2') for b in np.linspace(.5, 2.64, 12)]; y = 3 * abs(sn(t * 8)); _pessoa(g, 0, -23 - y, .86, 'white', 'white'); _seta(g, 'verm', 46, -86, 46, -44, 6); g.t('PRA FORA', 60, -104, 'white', 1, True)
@obj('campo-estadios', 200, 180, 'raio-224', False, 'pop')
def _(g, t, u):
    """roda de 448 metros de largura com quatro campos de futebol dentro"""
    g.d(0, 0, 86, 'aco'); g.d(0, 0, 77, (30, 34, 66)); [(g.b(-76 + j * 38, -13, 37, 26, (70, 160, 80)), g.l('white', 2, (-57 + j * 38, -11), (-57 + j * 38, 11)), g.l('white', 1, *arco(-57 + j * 38, 0, 6, 0, 6.3, 9))) for j in range(4) if u * 2 > j * .4]; g.t('448 METROS', 0, 26, 'white', 1, True); [g.f(82 * cs(b), 82 * sn(b), 3, 'ouro2') for b in np.linspace(0, 6, 14) + t * .4]
# ================= guarda-chuva =================
def _guarda(g, x, y, r, c='ink', c2=(70, 70, 96)):
    g.l('mad', 5, (x, y), (x, y + r * 1.25), *arco(x + 7, y + r * 1.25, 7, pi, 0, 6), ink=2); g.P(c, *[(x + r * cs(b), y + r * .72 * sn(b)) for b in np.linspace(pi, 2 * pi, 16)], *[(x + r - (j + 1) * r / 4, y - (7 if j % 2 == 0 else 0)) for j in range(7)]); [g.l(c2, 2, (x, y - r * .72), (x + s * r * .5, y - 3)) for s in (-1, 0, 1)]; g.l('ouro', 4, (x, y - r * .72), (x, y - r * .72 - 9), ink=1)
@obj('guarda-chuva', 170, 200, 'sombrinha', False, 'pop')
def _(g, t, u):
    """guarda-chuva preto de cabo de papagaio, balançando"""
    x = 5 * sn(t * 2); _guarda(g, x, -14, 72); g.o(FOLHA, (x, 78, 9)); g.P('ouro', (x - 7, 74), (x - 19, 80), (x - 6, 84)); g.f(x - 1, 76, 2, 'ink')
@obj('guarda-vira', 180, 200, 'guarda-chuva-vira', som='whoosh')
def _(g, t, u):
    """o vento de baixo vira o guarda-chuva do avesso e a pessoa despenca"""
    y = 4 * sn(t * 12); g.l('mad', 5, (22, -96 + y), (22, -158 + y), ink=2); g.P('ink', *[(22 + 62 * cs(b), -196 + y + 40 * sn(b)) for b in np.linspace(0, pi, 14)]); [g.l('aco', 2, (22, -158 + y), (22 + q * 30, -196 + y)) for q in (-2, -1, 0, 1, 2)]; _pessoa(g, 0, -8 + y, .98, (60, 70, 120), br=((-1, -24), (1, -22)), olho=0); [_seta(g, CEU, x, -8 - (t * 60 + x) % 20, x, -46 - (t * 60 + x) % 20, 4) for x in (-66, -44, 58, 80)]
@obj('para-tamanho', 220, 200, 'guarda-chuva-gigante', som='reveal')
def _(g, t, u):
    """guarda-chuva de 7 metros do lado de um carro e de uma pessoa"""
    k = min(1, u * .9); y = 3 * sn(t * 2); r = 36 + 66 * k; g.P('ink', *[(r * cs(b), -110 + y + r * .72 * sn(b)) for b in np.linspace(pi, 2 * pi, 18)], *[(r - (j + 1) * r / 5, -110 + y - (9 if j % 2 == 0 else 0)) for j in range(9)]); [g.l((70, 70, 96), 3, (0, -110 + y - r * .72), (q * r / 5, -113 + y)) for q in (-3, -1, 1, 3)]; g.l('mad', 5, (0, -110 + y), (0, -46 + y), ink=2); _pessoa(g, -8, -4 + y, .5, 'verm', br=((-1, 10), (1, -14))); k > .9 and (g.l('ouro', 3, (-102, -96), (102, -96), ink=1), [g.l('ouro', 3, (x, -103), (x, -89), ink=1) for x in (-102, 102)], g.b(40, -90, 58, 22, 'ouro'), g.t('7 METROS', 69, -82, 'ink', 1))
# ================= sombra =================
@obj('sombra-foge', 200, 190, 'sombra-solta', som='whoosh')
def _(g, t, u):
    """pessoa de verde e a sombra acenando do outro lado, solta"""
    a = 8 * sn(t * 5); C = (44, 38, 70); g.b(-98, -186, 196, 176, (236, 206, 160)); g.b(-98, -12, 196, 12, 'mad'); x = 46; [g.l(C, 15, (x + s * 9, -66), (x + s * 20, -16), ink=0) for s in (-1, 1)]; g.r(x - 20, -112, 40, 50, C); g.d(x, -134, 23, C, None); g.l(C, 12, (x + 16, -106), (x + 40, -136 + a), ink=0); g.l(C, 12, (x - 16, -106), (x - 34, -84), ink=0); g.P(C, (x - 24, -144), (x + 30, -144), (x - 2, -178), borda=None); [g.f(x + s * 8, -136, 3.4, 'white') for s in (-1, 1)]; _pessoa(g, -48, -10, 1.25, FOLHA2, FOLHA, 'laranja', br=((-1, -10), (1, 4)), olho=0); g.P(FOLHA, (-72, -120), (-22, -120), (-52, -150)); g.l('verm', 4, (-46, -134), (-32, -152), ink=1)
@obj('sombra-luz', 210, 160, 'luz-e-sombra', som='pop')
def _(g, t, u):
    """lanterna, boneco no meio e a falta de luz na parede"""
    g.b(82, -156, 18, 156, (236, 206, 160)); g.P((255, 240, 170), (-62, -72), (84, -150), (84, -8), (-62, -60), borda=None); g.P((90, 78, 96), (6, -100), (84, -128), (84, -12), (6, -30), borda=None); g.b(-100, -80, 32, 28, 'verm'); g.b(-70, -86, 14, 40, 'aco'); g.h(-56, -66, 22, 'ouro2', .8); _pessoa(g, 4 + 2 * sn(t * 2), -14, .86, 'azul'); g.b(-104, -14, 208, 14, 'mad')
@obj('sapo-levita', 180, 200, 'sapo-ima', False, 'reveal')
def _(g, t, u):
    """sapinho flutuando dentro do tubo de um ímã forte"""
    [g.b(s * 66 - 20, -92, 40, 184, (214, 130, 70)) for s in (-1, 1)]; [g.r(s * 66 - 20, -86 + j * 13, 40, 4, (160, 84, 48)) for s in (-1, 1) for j in range(14)]; g.r(-46, -92, 92, 184, (30, 36, 70)); [g.l((110, 170, 250), 2, (x, 88 - (t * 40 + j * 45) % 176), (x, 72 - (t * 40 + j * 45) % 176)) for j, x in enumerate((-34, -12, 12, 34))]; y = 8 * sn(t * 1.8); a = .3 * sn(t * 1.1); V, V2 = (110, 190, 80), (190, 226, 130); [g.l(V, 7, (s * 16, 10 + y), (s * 32, 20 + y), (s * 24, 32 + y + 3 * a), ink=2) for s in (-1, 1)]; g.o(V, (0, y, 22), (0, -12 + y, 20)); g.o(V2, (0, 8 + y, 14)); [(g.d(s * 12, -29 + y, 8, V), g.d(s * 12, -29 + y, 4, 'ink')) for s in (-1, 1)]; g.l('ink', 2, *arco(0, -14 + y, 10, .3, 2.8, 6)); g.h(0, y, 44, 'ouro2', .25)
# ================= extras =================
@obj('binoculo', 190, 150, 'binoculos', som='pop')
def _(g, t, u):
    """binóculo grande com reflexo nas lentes"""
    [(g.P('ink', (s * 14, -128), (s * 52, -128), (s * 70, -40), (s * 8, -40)), g.b(s * 33 - 20, -142, 40, 16, 'aco2'), g.d(s * 40, -34, 35, 'aco2'), g.d(s * 40, -34, 27, (90, 150, 210)), g.P((190, 230, 250), (s * 40 - 18 + 6 * sn(t), -30), (s * 40 + 4 + 6 * sn(t), -56), (s * 40 + 12 + 6 * sn(t), -52), (s * 40 - 10 + 6 * sn(t), -20), borda=None), [g.r(s * 33 - 16, -118 + j * 9, 32, 3, (70, 74, 96)) for j in range(4)]) for s in (-1, 1)]; g.b(-13, -112, 26, 40, 'aco2'); g.d(0, -104, 9, 'ouro'); g.t('8X', 0, -86, 'ouro2', 1)
@obj('relogio-hora', 150, 150, 'hora-certa', False, 'tap')
def _(g, t, u, h=10):
    """relógio de parede na hora certa: relogio-hora(10)"""
    h = float(h); g.d(0, 0, 70, 'mad'); g.d(0, 0, 60, 'white'); [g.l('ink', 4 if k % 3 == 0 else 2, (50 * cs(k * pi / 6), 50 * sn(k * pi / 6)), (57 * cs(k * pi / 6), 57 * sn(k * pi / 6))) for k in range(12)]; [g.t(n, x, y, 'ink', 2) for n, x, y in (('12', 0, -46), ('3', 42, -6), ('6', 0, 32), ('9', -42, -6))]; k = min(1, u * 1.4); a = (h - 3) * pi / 6 - (1 - k) * 2; g.l('ink', 7, (0, 0), (30 * cs(a), 30 * sn(a))); a = -pi / 2 - (1 - k) * 9; g.l('ink', 4, (0, 0), (46 * cs(a), 46 * sn(a))); g.l('verm', 2, (0, 0), (48 * cs(t * 1.2), 48 * sn(t * 1.2))); g.d(0, 0, 5, 'verm')
@obj('reflexo', 220, 170, 'arco-reflexo', som='zap')
def _(g, t, u):
    """mão saindo do fogo: o sinal vai até a coluna e volta, sem passar pela cabeça"""
    k = (t * .5) % 1; f = k > .55; y = -26 * min(1, max(0, k - .55) * 6); g.o('sk2', (-70, -132, 20)); g.o('mad2', (-80, -147, 9, -64, -150, 9)); [g.z(-70 + s * 7, -132, 4, 0 if f else .4) for s in (-1, 1)]; g.b(-92, -110, 44, 72, 'azul'); [g.b(-77, -104 + j * 11, 14, 8, 'white') for j in range(6)]; g.b(-90, -38, 17, 38, 'ink'); g.b(-67, -38, 17, 38, 'ink'); g.l('sk2', 13, (-50, -98), (0, -78 + y * .6), (54, -58 + y), ink=3); g.o('sk2', (62, -56 + y, 10)); [g.l('sk2', 5, (66, -54 + y), (78, -58 + y + j * 6), ink=1) for j in range(3)]; g.b(44, -8, 58, 8, 'aco2'); [g.o(('laranja', 'ouro2', 'verm')[j % 3], (54 + j * 9, -14 - 5 * abs(sn(t * 9 + j)), 8)) for j in range(5)]
    P_ = [(62, -56), (0, -80), (-50, -98), (-70, -78)]; q = min(1, k / .27) if k < .27 else max(0, 1 - (k - .27) / .27); n = min(2, int(q * 3)); w = q * 3 - n; x0, y0 = P_[n]; x1, y1 = P_[n + 1]; k < .55 and (g.h(x0 + (x1 - x0) * w, y0 + (y1 - y0) * w, 18, 'ouro2', .8), g.d(x0 + (x1 - x0) * w, y0 + (y1 - y0) * w, 6, 'ouro2')); g.t('A CABEÇA NEM VIU', 26, -152, 'white', 1, True)
@obj('eeg', 210, 150, 'ondas-do-cerebro', som='scan')
def _(g, t, u):
    """papel de exame com quatro ondas do cérebro; a marcada cai no meio"""
    g.b(-100, -146, 200, 146, (244, 240, 226)); [g.r(-96 + j * 16, -142, 1, 138, (222, 200, 196)) for j in range(13)]; C = ['azul', (70, 150, 90), 'verm', (150, 90, 190)]; k = min(1, u * .6)
    for j in range(4):
        n = max(2, int(48 * k)); y = -122 + j * 32; g.l(C[j], 3 if j == 2 else 2, *[(-92 + q * 3.9, y + (11 * (.18 if j == 2 and 20 < q < 38 else 1)) * sn(q * (.9 if j == 2 else .6 + j * .3) + j) * (.7 + .3 * sn(q * .37 + j))) for q in range(n)])
    k > .8 and (g.r(-16, -74, 3, 34, 'verm'), g.r(58, -74, 3, 34, 'verm'), g.b(-4, -92, 50, 15, 'verm'), g.t('CAIU', 21, -88, 'white', 1))
@obj('coisas-flutuam', 190, 200, 'telecinese-real', False, 'reveal')
def _(g, t, u):
    """livro, xícara, cadeira e vaso flutuando com brilho roxo em volta"""
    R = (200, 140, 255); L = [(-52, -58), (44, -66), (-40, 30), (50, 38)]; [(g.h(x, y + 7 * sn(t * 2 + j), 40, R, .45), [g.f(x + 40 * cs(b), y + 7 * sn(t * 2 + j) + 34 * sn(b), 2, 'white') for b in np.linspace(0, 5, 5) + t * 1.5]) for j, (x, y) in enumerate(L)]; Y = [y + 7 * sn(t * 2 + j) for j, (x, y) in enumerate(L)]
    y = Y[0]; g.P('verm', (-80, y - 8), (-52, y - 2), (-24, y - 10), (-24, y + 16), (-52, y + 24), (-80, y + 18)); g.P('white', (-76, y - 10), (-52, y - 4), (-28, y - 12), (-28, y + 10), (-52, y + 18), (-76, y + 12)); [g.l('aco2', 2, (-72, y - 3 + q * 6), (-56, y + 1 + q * 6)) or g.l('aco2', 2, (-48, y + 1 + q * 6), (-32, y - 4 + q * 6)) for q in range(2)]
    y = Y[1]; g.b(28, y - 16, 30, 32, 'azul'); g.l('azul', 5, *arco(62, y, 9, -1.5, 1.5, 7), ink=2); g.r(32, y - 12, 4, 24, 'azul2'); [g.f(38 + j * 9, y - 24 - j * 4, 4, (120, 72, 46)) for j in range(3)]
    y = Y[2]; g.b(-62, y - 34, 8, 66, 'mad'); g.b(-62, y - 34, 40, 9, 'mad'); g.b(-28, y - 34, 8, 40, 'mad'); g.b(-64, y, 48, 10, 'mad2'); g.b(-24, y + 8, 8, 26, 'mad')
    y = Y[3]; [g.l(FOLHA2, 4, (50, y - 6), (50 + s * 20, y - 34 - abs(s) * -4)) or g.o(FOLHA, (50 + s * 20, y - 34, 8)) for s in (-1, 0, 1)]; g.P((214, 116, 76), (30, y - 8), (70, y - 8), (62, y + 26), (38, y + 26)); g.b(26, y - 14, 48, 10, (236, 140, 96))
@obj('colchao-ar', 210, 180, 'colchao-de-ar', som='whoosh')
def _(g, t, u):
    """dublê caindo de costas num colchão de ar gigante, que murcha e solta ar dos lados"""
    k = (t * .45) % 1; q = min(1, k / .35); y = -168 + 100 * q * q if k < .35 else -68 + 14 * min(1, (k - .35) * 6); af = 0 if k < .35 else 16 * max(0, 1 - (k - .35) * 1.4)
    g.b(-98, -52, 196, 52, 'azul'); [g.r(-98 + j * 28, -50, 3, 48, 'azul2') for j in range(1, 7)]; g.b(-98, -14, 196, 14, 'ouro2'); g.P('verm', (-98, -52), (-60, -58), (-34, -58 + af), (34, -58 + af), (60, -58), (98, -52), (98, -42), (-98, -42)); g.P((255, 236, 200), (-26, -50 + af * .6), (26, -50 + af * .6), (20, -44 + af * .5), (-20, -44 + af * .5), borda=None)
    k > .35 and [g.l('white', 3, (s * (102 + j * 4 + 14 * (k - .35)), -34 + j * 12), (s * (108 + j * 4 + 22 * (k - .35)), -36 + j * 12)) for s in (-1, 1) for j in range(2)]
    g.l('sk2', 6, (-16, y), (-30, y - 16), ink=2); g.l('sk2', 6, (-12, y), (2, y - 20), ink=2); g.l('ink', 8, (14, y), (30, y - 10), (38, y - 24), ink=2); g.l('ink', 8, (14, y + 2), (32, y - 4), (46, y - 16), ink=2); g.b(-20, y - 7, 38, 14, 'verm'); g.o('sk2', (-30, y, 10)); g.o('mad2', (-35, y + 2, 9)); g.z(-28, y - 3, 3)
    k < .35 and [g.l('white', 2, (x, y - 34), (x, y - 50)) for x in (-24, 0, 24)]
    g.l('aco', 5, (84, -58), (84, -172), ink=2); g.b(62, -178, 40, 8, 'aco2')
@obj('marte', 150, 150, 'planeta-marte', False, 'holo')
def _(g, t, u):
    """Marte com crateras, calota de gelo e poeira"""
    V_ = (206, 96, 58); g.h(0, 0, 78, V_, .35); g.d(0, 0, 62, V_); [g.e(x, y, a, b, (168, 70, 46), None) for x, y, a, b in ((-18, 14, 30, 9), (22, -10, 24, 7), (6, 34, 26, 7))]; [(g.e(x, y, r, r * .8, (150, 62, 42), None), g.e(x + 1, y + 2, r * .7, r * .5, (226, 130, 84), None)) for x, y, r in ((-30, -14, 10), (18, 16, 12), (-6, -30, 6), (34, 2, 6), (-14, 40, 7))]; g.e(0, -54, 24, 7, 'white', None); g.P((240, 160, 110), (-52, -22), (-40, -42), (-30, -48), (-42, -30), borda=None); [g.f(74 * cs(t * .6 + j * 1.3), 22 * sn(t * .6 + j * 1.3), 2, (240, 180, 130)) for j in range(5)]
@obj('estacao-iss', 210, 150, 'estacao-espacial', False, 'sonar')
def _(g, t, u):
    """estação espacial: módulos no meio e oito painéis dourados"""
    y = 3 * sn(t); g.b(-96, -4 + y, 192, 8, 'aco'); [(g.b(s * x - 13, (-62 if q else 8) + y, 26, 54, (196, 140, 50)), [g.r(s * x - 11, (-58 if q else 12) + y + j * 9, 22, 1, (120, 80, 30)) for j in range(6)], g.r(s * x - 1, (-60 if q else 10) + y, 2, 50, (120, 80, 30))) for s in (-1, 1) for x in (84, 54) for q in (0, 1)]; g.b(-12, -56 + y, 24, 112, 'branco'); [g.r(-10, -40 + j * 20 + y, 20, 2, 'aco') for j in range(5)]; g.b(-34, -12 + y, 68, 22, 'branco'); g.d(-26, y, 6, 'azul'); g.d(26, y, 6, 'azul'); g.d(0, 58 + y, 8, 'aco2'); int(t * 2) % 2 and g.f(0, -60 + y, 4, 'verm')
@obj('eclipse', 230, 150, 'sombra-da-lua', False, 'whoosh')
def _(g, t, u):
    """Sol, Lua e o cone de sombra que corre pela Terra"""
    k = (t * .3) % 1; y = -24 + 48 * k; g.h(-100, 0, 50, 'ouro2', .7); g.d(-100, 0, 32, 'ouro2'); g.d(66, 0, 48, (56, 120, 210)); [g.o((84, 170, 90), (x, z, r)) for x, z, r in ((56, -20, 13), (76, 14, 15), (88, -22, 8), (48, 24, 8))]; g.P((26, 24, 48), (-12, y * .5 - 11), (-12, y * .5 + 11), (52, y + 5), (52, y - 5), borda=None); g.e(54, y, 9, 11, (20, 20, 40), None); g.d(-12, y * .5, 13, (190, 192, 204)); g.f(-16, y * .5 - 3, 3, (150, 152, 170)); g.t('LUA', -12, y * .5 - 30, 'white', 1, True); g.t('TERRA', 66, 54, 'white', 1, True)
@obj('pulo-sombra', 190, 200, 'sombra-solta', som='pop')
def _(g, t, u):
    """pessoa pulando: o pé sai do chão e a sombra fica lá, sozinha"""
    h = 46 * abs(sn(t * 2.6)); q = 1 - h / 90; g.e(0, -5, 52 * q, 8 * q, (24, 26, 40), None); _pessoa(g, 0, -16 - h, 1.25, 'verde', 'ink', 'mad2', ((-1, -24), (1, -24)), 0, 'sk2'); h > 12 and (_seta(g, 'ouro2', 66, -12, 66, -12 - h, 5), _seta(g, 'ouro2', 66, -12 - h, 66, -12, 5)); g.t('SOLTA!', -62, -30, 'white', 1, True)
