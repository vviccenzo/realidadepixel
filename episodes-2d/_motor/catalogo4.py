"""Catálogo da onda 4 em diante: mesmos lápis e regras de catalogo.py"""
import catalogo3 as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
VD, VD2, VD3 = (66, 150, 78), (110, 196, 104), (38, 96, 58)
CHOC, CHOC2, CHOC3 = (122, 70, 40), (168, 104, 62), (84, 46, 28)
def pecas(g, L): [g.b(*p) for p in L]
# ================= água e fôlego =================
@obj('bochecha', 150, 150, 'folego apneia', False, 'boop')
def _(g, t, u):
    """rosto de mergulhador prendendo o ar: bochecha estufada, touca e óculos"""
    k = 1 + .06 * sn(t * 4); g.o('azul2', (0, 62, 40)); g.o('sk2', (0, 0, 50)); [g.o('sk2', (s * 34, 16, 24 * k)) for s in (-1, 1)]; [g.e(s * 40, 18, 9, 6, (240, 140, 130), None) for s in (-1, 1)]
    g.P('ink', *arco(0, -8, 53, pi, 2 * pi, 14), (50, 4), (-50, 4)); g.P('azul', *arco(0, -14, 47, pi, 2 * pi, 14), (44, -6), (-44, -6)); g.l('azul2', 3, (0, -60), (0, -10))
    g.b(-46, -18, 92, 24, 'ink'); [(g.b(s * 22 - 17, -15, 34, 18, (150, 220, 240)), g.z(s * 20, -6, 6, 0), g.l('white', 2, (s * 22 - 12, -12), (s * 22 - 4, -12))) for s in (-1, 1)]; g.o('sk2', (0, 10, 8)); g.o((200, 90, 80), (-5, 30, 5, 5, 30, 5))
    [g.d(30 + 8 * sn(t * 3 + j), -40 - (t * 30 + j * 22) % 66, 3 + j % 3, (190, 230, 250)) for j in range(3)]
@obj('cofre-agua', 200, 160, 'cofre tanque-agua', som='splash')
def _(g, t, u):
    """anel de água giratório com alavanca e cartão, como numa missão de filme"""
    g.o('aco', (0, -78, 78)); g.e(0, -78, 64, 64, (40, 104, 160)); g.e(0, -78, 58, 58, (62, 140, 196), None); [g.l((150, 214, 240), 2, *arco(0, -78, 20 + j * 13, t * (1.2 + j * .2) + j, t * (1.2 + j * .2) + j + 1.7, 9)) for j in range(3)]
    [g.d(71 * cs(a), -78 + 71 * sn(a), 4, 'ouro') for a in np.linspace(0, 5.76, 12)]; a = t * .9; g.l('aco2', 9, (0, -78), (50 * cs(a), -78 + 50 * sn(a)), ink=3); g.d(0, -78, 13, 'ouro'); g.d(50 * cs(a), -78 + 50 * sn(a), 8, 'verm'); [g.f(-40 + (j * 29) % 80, -40 - (t * 24 + j * 17) % 80, 2.5, 'white') for j in range(7)]; g.b(-88, -10, 176, 10, 'aco0')
# ================= ringue =================
@obj('robo-boxe', 150, 170, 'robo-boxe pugilista', som='tap')
def _(g, t, u, cor=0, lado=1):
    """robô de boxe de aço rebitado: cor=1 azul; lado=-1 olha para a esquerda"""
    C1, C2 = ((70, 120, 210), (40, 70, 140)) if cor else ((206, 70, 60), (130, 40, 44)); s = lado; p = max(0, sn(t * 5 + cor * 2)); y = 3 * abs(sn(t * 5)); q = lambda *L: [(s * a, b - y) for a, b in L]
    for k in (-1, 1): g.l('aco2', 13, (k * 14, -62 - y), (k * 22, -34 - y / 2), (k * 18, -8), ink=3); g.d(k * 22, -34 - y / 2, 8, C2); g.P(C1, (k * 20 - 15, 0), (k * 20 + 15, 0), (k * 20 + 11, -12), (k * 20 - 11, -12))
    g.l('aco2', 11, *q((-26, -112), (-34, -84), (-4, -84)), ink=3); g.o(C2, *[(s * 4, -86 - y, 13)]); g.P('aco', *q((-30, -122), (30, -122), (22, -62), (-22, -62))); g.P(C1, *q((-22, -116), (22, -116), (14, -90), (-14, -90))); g.d(0, -102 - y, 8, 'ouro2'); g.f(0, -102 - y, 4 + sn(t * 7), 'white'); [g.f(a * s, b - y, 2, 'aco0') for a, b in ((-24, -76), (24, -76), (-20, -68), (20, -68), (0, -70))]; g.b(-20, -68 - y, 40, 8, 'ink')
    g.o('aco', (0, -138 - y, 19)); g.P(C1, *q((-20, -142), (-14, -160), (14, -160), (20, -142))); g.b(-4 if s > 0 else -18, -146 - y, 22, 9, 'ink'); g.f(s * 7, -141 - y, 3.5, 'ouro2'); g.l('aco0', 2, *q((-2, -128), (14, -128))); [g.o(C2, (k * 30, -116 - y, 11)) for k in (-1, 1)]
    x = 34 + 34 * p; g.l('aco2', 11, *q((30, -112), (40, -92 - 10 * p), (x, -110)), ink=3); g.o(C1, (s * (x + 10), -112 - y, 16)); g.l('white', 3, *q((x + 2, -122), (x + 10, -124))); p > .85 and [g.l('ouro2', 3, *q((x + 28, -112 + d), (x + 40, -112 + d * 2))) for d in (-10, 0, 10)]
@cen('ringue', 'ringue luta boxe')
def _():
    im = C.novo_fundo('#2c1a36'); rect(im, 0, 140, 270, 206, (30, 22, 48)); [ep.disc(im, 8 + k * 15 + (r % 2) * 7, 196 + r * 14, 6, [(70, 56, 96), (84, 66, 108), (60, 48, 84)][(k + r) % 3]) for r in range(5) for k in range(19)]
    [P2(im, [(x - 9, 140), (x + 9, 140), (x + 58, 262), (x - 58, 262)], (62, 54, 92), None) for x in (60, 210)]; [bloco(im, x - 14, 140, 28, 11, K['aco0']) for x in (60, 210)]; R_.solo(im, 290, (206, 210, 224), 'piso'); rect(im, 0, 330, 270, 10, (70, 90, 170)); rect(im, 0, 340, 270, 140, (52, 40, 70)); [rect(im, x, 346, 2, 134, (70, 56, 92)) for x in range(6, 270, 24)]
    [(rect(im, 0, y, 270, 4, c), rect(im, 0, y + 4, 270, 1, K['ink'])) for y, c in ((236, K['verm']), (254, K['white']), (272, K['azul']))]; [(bloco(im, x, 222, 12, 74, K['aco0']), bloco(im, x - 3, 230, 18, 52, K['verm' if x < 100 else 'azul'])) for x in (6, 252)]; return im
# ================= natal =================
@obj('treno', 220, 120, 'treno renas', False, 'chime')
def _(g, t, u, vel=0, verde=0):
    """trenó cheio de presentes com renas; vel=1 deixa rastro de luz"""
    y = 5 * sn(t * 3); vel and [g.l(c, 3, (-150 - 20 * j, -20 + j * 12 + y), (-60, -20 + j * 12 + y)) for j, c in enumerate(('ouro2', 'white', 'verm2', 'ouro2'))]
    for k in range(2):
        x = 38 + k * 40; w = 9 * sn(t * 12 + k * 2); M = (150, 98, 58); [g.l(M, 4, (x + a, 6 + y), (x + a + w * b, 26 + y), ink=2) for a, b in ((-9, 1), (-5, -1), (9, 1), (13, -1))]; g.o(M, (x - 8, -2 + y, 11, x + 12, -4 + y, 10)); g.o(M, (x + 16, -12 + y, 6, x + 22, -26 + y, 8)); g.o((196, 150, 104), (x + 30, -23 + y, 5)); g.d(x + 35, -24 + y, 4, 'verm'); g.f(x + 24, -29 + y, 2, 'ink'); [g.l((90, 60, 36), 2, (x + 19 + a, -33 + y), (x + 15 + a * 1.8, -46 + y), (x + 21 + a * 2, -52 + y)) for a in (-2, 4)]; g.l((90, 60, 36), 2, (x + 14, -43 + y), (x + 8, -47 + y)); g.b(x - 4, -14 + y, 6, 22, 'verm')
    g.l('ouro', 2, (-16, -4 + y), (30, -4 + y), (90, -8 + y)); [g.b(a, b + y, w_, h_, c) for a, b, w_, h_, c in ((-84, -46, 24, 26, 'azul'), (-62, -58, 26, 36, 'ouro'), (-38, -42, 20, 22, VD), (-76, -66, 18, 20, 'rosa'))]; [g.r(a, b + y, 4, h_, 'white') for a, b, h_ in ((-74, -46, 26), (-51, -58, 36), (-30, -42, 22), (-69, -66, 20))]
    g.P((60, 190, 90) if verde and u > 1.2 else 'verm', (-98, -34 + y), (-86, -24 + y), (-24, -24 + y), (-12, -40 + y), (-4, -34 + y), (-14, 12 + y), (-84, 12 + y)); g.l('ouro2', 3, (-96, -32 + y), (-86, -21 + y), (-24, -21 + y), (-10, -36 + y)); g.l('ouro', 4, (-92, 26 + y), (-6, 26 + y), (6, 14 + y), ink=2); [g.l('ouro', 3, (a, 12 + y), (a, 26 + y)) for a in (-72, -26)]; g.P('ouro2', *[((-48 + (9 if k % 2 else 4) * cs(k * pi / 5 - pi / 2)), -4 + y + (9 if k % 2 else 4) * sn(k * pi / 5 - pi / 2)) for k in range(10)])
@obj('saco-presentes', 170, 160, 'presentes saco brinquedos', som='pop')
def _(g, t, u):
    [(g.b(a, b, 30, 28, c), g.r(a + 13, b, 5, 28, 'white'), g.r(a, b + 11, 30, 4, 'white')) for a, b, c in ((-34, -136, 'azul'), (2, -144, VD), (28, -128, 'ouro'), (-8, -122, 'rosa'))]; g.o((190, 48, 50), (0, -46, 48), (-24, -34, 36), (26, -34, 36), (0, -92, 32)); g.o('white', (-32, -104, 10, 32, -104, 10)); g.l('ouro', 4, (-28, -94), (28, -94)); [g.l((140, 32, 40), 2, (x, -86), (x * 1.4, -30)) for x in (-22, 0, 24)]; [(g.b(a, -28, 32, 28, c), g.r(a + 14, -28, 5, 28, 'ouro2'), g.o('ouro2', (a + 10, -32, 5)), g.o('ouro2', (a + 22, -32, 5))) for a, c in ((-84, 'verm'), (54, 'azul2'))]
@obj('mapa-fusos', 210, 140, 'fusos fuso-horario', False, 'holo')
def _(g, t, u):
    """mapa do mundo com faixa de noite passando e relógios"""
    g.b(-104, -66, 208, 126, 'aco0'); g.r(-98, -60, 196, 114, MAR_); [g.P(VD, *[(a, b) for a, b in L]) for L in (((-86, -46), (-54, -50), (-40, -36), (-54, -16), (-66, -10), (-80, -28)), ((-60, -6), (-42, -2), (-36, 12), (-50, 40), (-58, 20)), ((-14, -44), (10, -48), (14, -30), (-8, -26)), ((-14, -18), (14, -18), (22, 2), (8, 34), (-4, 14)), ((18, -50), (74, -50), (84, -30), (62, -12), (44, 2), (30, -14), (18, -26)), ((58, 18), (82, 16), (86, 32), (64, 36)))]
    X = -98 + (t * 34) % 196; [g.r(-98 + (X + 98 + k) % 192, -60, 5, 114, (30, 40, 84)) for k in range(0, 80, 5) if 0]; [g.l((160, 200, 236), 1, (-98 + k * 16.3, -60), (-98 + k * 16.3, 54)) for k in range(1, 12)]
    w = min(60, 98 - X); g.r(X, -60, w, 114, (26, 34, 76)); [g.f(X + (j * 17) % max(4, int(w)), -54 + (j * 29) % 100, 1.5, 'ouro2') for j in range(9)]; g.l('ouro2', 3, (X, -60), (X, 54))
@obj('chamine', 150, 170, 'chamine', som='tap')
def _(g, t, u):
    """chaminé no telhado nevado: o corpo achatado cabe"""
    k = .5 + .5 * sn(t * 2.4); g.P((120, 62, 58), (-75, 0), (75, 0), (52, -44), (-52, -44)); [g.l((90, 44, 46), 2, (-70 + j * 6, -j * 11 - 4), (70 - j * 6, -j * 11 - 4)) for j in range(4)]; w = 20 - 11 * k; yy = -138 + 26 * k; g.o('verm', (-w, yy, 13, w, yy, 13)); g.o('sk2', (0, yy - 20, 12)); g.o('white', (-5, yy - 11, 7, 5, yy - 11, 7)); g.P('verm', (-13, yy - 26), (13, yy - 26), (15, yy - 46)); g.d(16, yy - 47, 5, 'white'); g.b(-15, yy - 30, 30, 6, 'white'); [g.z(s * 5, yy - 21, 2.5, 0) for s in (-1, 1)]
    g.b(-32, -110, 64, 82, 'tij'); [g.r(-30 + (r % 2) * 9 + c * 18, -102 + r * 12, 13, 2, (120, 60, 50)) for r in range(6) for c in range(3)]; g.b(-38, -116, 76, 12, 'white'); [g.o('white', (x, -43, 9)) for x in range(-46, 50, 15)]
@cen('telhado-natal', 'telhado natal chamine noel')
def _():
    im = _base('#14183a', (24, 30, 74), (74, 84, 140)); ep.disc(im, 214, 178, 20, (246, 240, 214)); [ep.disc(im, (k * 47) % 270, 146 + (k * 31) % 120, 1, (236, 240, 255)) for k in range(40)]
    for k, (x, w, h) in enumerate(((-10, 70, 66), (58, 54, 48), (112, 74, 80), (184, 54, 54), (236, 60, 70))):
        y = GROUND - h; bloco(im, x, y, w, h, [(96, 74, 104), (112, 84, 96), (86, 80, 120)][k % 3]); P2(im, [(x - 6, y), (x + w + 6, y), (x + w / 2, y - 30)], (236, 242, 252)); [bloco(im, x + 8 + c * 20, y + 12 + r * 22, 10, 12, (255, 214, 110) if (c + r + k) % 3 else (60, 60, 96)) for c in range(int(w // 22)) for r in range(int(h // 26))]
        [ep.disc(im, x + q, y + 2 + 3 * (q // 10 % 2), 2, [K['verm'], K['ouro2'], VD2][q // 10 % 3]) for q in range(0, w, 10)]
    return _fim(im, '#14183a', (222, 232, 246), 'piso')
# ================= celular =================
@obj('celular-chat', 120, 190, 'celular mensagem conversa chat', False, 'boop')
def _(g, t, u):
    """celular com conversa: balões aparecem e um coração sobe"""
    g.b(-46, -92, 92, 180, 'ink'); g.r(-40, -82, 80, 156, (44, 40, 84)); g.r(-40, -82, 80, 18, (232, 96, 120)); g.d(-28, -73, 6, 'ouro2'); g.r(-18, -77, 34, 3, 'white'); g.r(-18, -71, 20, 2, (250, 190, 200)); g.f(30, -73, 3, VD2)
    n = int(1 + u * 2.2)
    for k in range(min(6, n)):
        s = k % 2; w = (50, 42, 56, 34, 48, 58)[k]; x = -36 if not s else 36 - w; y = -56 + k * 20; g.b(x, y, w, 15, (240, 240, 248) if not s else (250, 150, 168)); g.r(x + 5, y + 4, w - 14, 2, (130, 120, 160) if not s else 'white'); g.r(x + 5, y + 9, w - 24, 2, (130, 120, 160) if not s else 'white')
    for j in range(3): yy = 60 - (t * 34 + j * 46) % 150; x = 52 + 6 * sn(t * 3 + j); g.o('verm2', (x - 4, yy, 5), (x + 4, yy, 5), (x, yy + 6, 4))
    g.d(0, 80, 4, 'aco')
@obj('coracao-chip', 150, 150, 'coracao-chip ia', False, 'holo')
def _(g, t, u):
    """coração feito de circuito: trilhas douradas e um chip no meio"""
    k = 1 + .05 * sn(t * 6); g.h(0, 0, 76, 'rosa', .4); g.o((214, 70, 100), (-25 * k, -22 * k, 30 * k), (25 * k, -22 * k, 30 * k), (-18, -10, 34 * k, 0, 34, 16), (18, -10, 34 * k, 0, 34, 16), (0, 20, 26, 0, 56, 6)); g.b(-19, -20, 38, 34, 'ink'); g.t('IA', 0, -8, 'ouro2', 2)
    for s in (-1, 1): [(g.l('ouro2', 2, (s * 19, y), (s * 34, y), (s * 42, y + d)), g.f(s * 42, y + d, 3, 'ouro')) for y, d in ((-14, -14), (-4, -2), (8, 10))]
    j = (t * 1.4) % 1; [g.f(s * (20 + 24 * j), -4, 3, 'white') for s in (-1, 1)]; g.l('ouro2', 2, (-6, 14), (-6, 30), (0, 40)); g.l('ouro2', 2, (6, 14), (6, 26))
# ================= martelo e estrela =================
@obj('martelo-raio', 170, 180, 'martelo-raio', som='crash')
def _(g, t, u, solo=1):
    """martelo de pedra e ouro com runas, cravado no chão rachado"""
    solo and [g.l('ink', 2, (0, -4), (x, y), (x * 1.6, y + 3)) for x, y in ((-34, -8), (-22, 2), (26, -7), (38, 1))]; g.h(0, -52, 82, AZ, .35); g.l('couro2' if 'couro2' in K else 'mad2', 13, (0, -92), (0, -164), ink=3); [g.l('ouro', 3, (-7, -100 - k * 13), (7, -108 - k * 13)) for k in range(5)]; g.d(0, -168, 9, 'ouro2'); g.l('mad2', 3, *arco(12, -168, 9, -1.5, 1.8, 7))
    g.P('aco2', (-56, -86), (-46, -96), (46, -96), (56, -86), (56, -18), (46, -6), (-46, -6), (-56, -18)); g.b(-40, -96, 80, 90, 'aco'); [g.b(s * 48 - 5, -84, 10, 66, 'ouro') for s in (-1, 1)]; g.d(0, -52, 25, 'aco0'); g.l('ouro2', 3, *arco(0, -52, 19, 0, 6.28, 18)); g.P('ouro2', (4, -68), (-9, -50), (-1, -50), (-5, -36), (9, -55), (1, -55)); [g.l(AZ, 2, (x, -88), (x + 5, -80), (x, -74)) for x in (-32, 26)]; [g.l(AZ, 2, (x, -28), (x + 6, -20), (x + 1, -13)) for x in (-32, 26)]
    if int(t * 5) % 3 == 0: [g.l('white', 2, (s * 56, -60), (s * 68, -70), (s * 64, -84), (s * 80, -98)) for s in (-1, 1)]
@obj('colher-estrela', 200, 150, 'colher-estrela', False, 'boom')
def _(g, t, u):
    """colher de chá com um pedacinho de estrela, entortando de tanto peso"""
    b = 16 * min(1, u); g.l('aco2', 8, (92, -30), (40, -14), (0, 6 + b), ink=3); g.e(-34, 14 + b, 40, 20, 'aco'); g.e(-34, 10 + b, 33, 14, 'aco2', None); g.h(-34, -6 + b, 54, 'azul', .7); g.o((214, 236, 255), (-34, -4 + b, 19)); g.f(-40, -11 + b, 6, 'white'); [g.l('white', 2, (-34 + 25 * cs(a + t), -4 + b + 25 * sn(a + t)), (-34 + 36 * cs(a + t), -4 + b + 36 * sn(a + t))) for a in np.linspace(0, 5.5, 8)]; [g.P('verm', (x - 6, 44 + b), (x + 6, 44 + b), (x, 56 + b)) for x in (-56, -34, -12)]
@obj('campo-ima', 210, 160, 'magnetosfera', False, 'holo')
def _(g, t, u):
    """Terra com o campo magnético desviando o vento solar"""
    [g.l((250, 210, 100), 2, *[(-104 + q * 14, y + (0 if q < 4 else s * (q - 3) ** 1.7 * 2.1)) for q in range(11)]) for s in (-1, 1) for y in (s * 6, s * 24, s * 42)]; [g.f(-104 + (t * 60 + j * 31) % 58, -50 + (j * 23) % 100, 2.5, 'laranja') for j in range(9)]
    [g.l((130, 190, 255), 2, *[(20 + s * r * abs(sn(a)) ** 1.3 * (1 if s > 0 else .72), -r * .72 * cs(a)) for a in np.linspace(.15, pi - .15, 13)]) for s in (-1, 1) for r in (36, 54, 74)]; g.h(20, 0, 40, AZ, .4); g.d(20, 0, 24, MAR_); g.P(VD, (8, -14), (22, -20), (28, -8), (16, 0)); g.P(VD, (20, 4), (36, 2), (32, 14), (24, 16)); [g.e(20, s * 22, 9, 3, 'white', None) for s in (-1, 1)]
@obj('bolha-escudo', 190, 180, 'campo-de-forca escudo-de-luz', som='holo')
def _(g, t, u):
    """bolha hexagonal translúcida; coisas batem e ricocheteiam"""
    R = 82; g.h(0, -84, 100, AZ, .45); [g.l((150, 220, 255), 2, *arco(0, -84, R - j * 3, 0, 6.28, 30)) for j in range(2)]
    for r in range(-3, 4):
        for c in range(-3, 4):
            x, y = c * 24 + (r % 2) * 12, r * 21
            if x * x + y * y < 66 ** 2: g.l((120, 190, 240) if (r + c + int(t * 4)) % 5 else 'white', 1, *[(x + 13 * cs(a), -84 + y + 13 * sn(a)) for a in np.linspace(pi / 6, pi / 6 + 2 * pi, 7)])
    p = (t * .9) % 1; q = p * 2 if p < .5 else 2 - p * 2; x = -104 + 24 * q; g.o('mad', (x, -110 + (p > .5) * 40 * (p - .5) * 2, 7)); .42 < p < .62 and [g.l('white', 2, (-78, -108), (-78 + 12 * cs(a), -108 + 14 * sn(a))) for a in np.linspace(2, 4.4, 4)]; g.l('white', 3, *arco(0, -84, 72, 3.6, 4.4, 8))
# ================= plantas =================
@obj('arvore-gente', 170, 228, 'homem-arvore', som='rumble')
def _(g, t, u):
    """gigante de casca de árvore, original: galhos, musgo, cogumelos e olhos doces"""
    M, M2 = (134, 94, 58), (96, 64, 42); a = 5 * sn(t * 1.6); [g.o(M, (s * 18, -66, 14, s * 24, -10, 13)) for s in (-1, 1)]; [g.l(M2, 4, (s * 24, -4), (s * 24 + q, 0), ink=2) for s in (-1, 1) for q in (-16, 0, 16)]
    [g.o(M, (s * 38, -138, 13, s * 62, -98 + a * s, 11), (s * 62, -98 + a * s, 11, s * 56, -60 + a * s, 9)) for s in (-1, 1)]; [g.l(M2, 4, (s * 56, -56 + a * s), (s * 56 + q, -38 + a * s), ink=2) for s in (-1, 1) for q in (-8, 0, 8)]
    g.o(M, (0, -140, 34, 0, -84, 28)); [g.l(M2, 2, (x, -164 + abs(x) * .3), (x * .8 + 3, -120), (x * .9, -72)) for x in (-24, -14, -3, 8, 19)]; g.o(M, (0, -178, 21)); [g.l(M2, 5, (x, -192), (x * 1.6, -210 + abs(x) * .4), ink=2) for x in (-16, -6, 6, 16)]; [g.o((90, 160, 80), (x, y, r)) for x, y, r in ((-28, -214, 9), (-10, -220, 10), (10, -221, 9), (28, -212, 10))]
    [g.e(s * 8, -180, 6, 7, 'ink', None) for s in (-1, 1)]; [g.f(s * 8 + 1, -182, 2.5, 'white') for s in (-1, 1)]; g.l('ink', 2, *arco(0, -172, 7, .3, 2.8, 7)); [g.o((90, 160, 80), (s * 40, -150, 10)) for s in (-1, 1)]; [g.P('verm', (x - 7, y), (x + 7, y), (x, y - 8)) for x, y in ((30, -92), (-34, -112))]; g.l(VD, 2, (24, -148), (18, -120), (24, -98)); [g.f(x, y, 3, VD2) for x, y in ((20, -132), (23, -110))]
@obj('lesma-sol', 190, 110, 'lesma-do-mar', False, 'splash')
def _(g, t, u):
    """lesma-do-mar em forma de folha, verde, com nervuras"""
    y = 4 * sn(t * 1.8); g.h(0, 0, 80, VD2, .35); w = 5 * sn(t * 2.4); g.P((74, 170, 84), (-78, 8 + y), (-50, -30 + y + w), (-8, -42 + y - w), (36, -34 + y + w), (62, -8 + y), (58, 12 + y), (20, 34 + y - w), (-30, 32 + y + w)); g.P((112, 206, 104), (-68, 4 + y), (-42, -20 + y + w), (-6, -30 + y), (32, -22 + y), (52, -4 + y), (20, 4 + y), (-30, 6 + y), borda=None)
    g.l(VD3, 3, (-72, 6 + y), (54, 2 + y)); [(g.l(VD3, 2, (x, 5 + y), (x + 14, -22 + y)), g.l(VD3, 2, (x, 5 + y), (x + 14, 24 + y))) for x in range(-54, 34, 17)]; g.o((120, 210, 110), (64, 0 + y, 15)); [g.l((120, 210, 110), 6, (70, -8 + y), (78 + s * 4, -26 + y + 3 * sn(t * 3 + s)), ink=2) for s in (-1, 1)]; [g.f(70, s * 5 + y - 1, 2.2, 'ink') for s in (-1, 1)]; [g.f(-50 + (j * 31) % 96, -18 + (j * 17) % 38 + y, 1.8, 'ouro2') for j in range(12)]
@obj('planta-tiro', 160, 180, 'planta-atira', som='pop')
def _(g, t, u, feliz=0):
    """planta original que cospe ervilha: cabeça com bico de corneta, folhas e vaso"""
    p = (t * 1.3) % 1; k = 6 * max(0, 1 - p * 5); g.P('tij', (-34, -34), (34, -34), (26, 0), (-26, 0)); g.b(-38, -44, 76, 12, 'tij'); [g.P(VD, (0, -46), (s * 34, -72 + 3 * sn(t * 2)), (s * 60, -58), (s * 30, -46)) for s in (-1, 1)]; [g.l(VD3, 2, (s * 6, -50), (s * 48, -60)) for s in (-1, 1)]; g.l(VD, 9, (0, -44), (-6, -76), (-4 - k, -104), ink=3)
    x = -10 - k; g.P((250, 170, 60), *[(x + (34 if q % 2 else 44) * cs(q * pi / 9), -128 + (34 if q % 2 else 44) * sn(q * pi / 9)) for q in range(18)]); g.o(VD2, (x, -128, 32)); g.l(VD2, 24, (x + 20, -126), (x + 42, -126), ink=3); g.e(x + 54, -126, 8, 17, VD); g.e(x + 55, -126, 5, 11, 'ink', None); [g.z(x + 6 + s * 9, -142, 7, .5) for s in (-1, 1)]; g.l(VD3, 3, (x - 8, -154), (x + 2, -150)); g.l(VD3, 3, (x + 12, -150), (x + 22, -154)); g.d(x + 70 + p * 90, -126 + 20 * p * p, 9, (150, 226, 100)); g.f(x + 67 + p * 90, -129 + 20 * p * p, 3, 'white')
@obj('pepino-esguicho', 200, 140, 'pepino-de-sao-gregorio pepino', som='splash')
def _(g, t, u):
    """pepininho peludo que se solta do cabo e esguicha sementes"""
    p = (t * .55) % 1; f = p > .3; g.l(VD, 5, (-84, 0), (-76, -60), (-40, -104), ink=3); g.P(VD2, (-84, -20), (-110, -44), (-84, -58)); g.P(VD2, (-78, -40), (-52, -46), (-50, -26)); d = (p - .3) * 60 if f else 0; x, y = -22 - d * .4, -88 + d * .5
    g.o((150, 196, 96), (x - 12, y - 10, 17, x + 22, y + 18, 17)); [g.l((214, 236, 170), 2, (x - 20 + j * 8, y - 18 + j * 7), (x - 26 + j * 8, y - 26 + j * 7)) for j in range(7)]; [g.l((214, 236, 170), 2, (x - 14 + j * 7, y + 6 + j * 5), (x - 22 + j * 7, y + 14 + j * 5)) for j in range(5)]
    if f: q = (p - .3) / .7; [(g.l((206, 236, 220), 2, (x - 26, y - 20), (x - 26 + 118 * q * (.7 + .1 * j), y - 20 - 60 * q * (1.2 - .1 * j) + 80 * q * q)), g.o((90, 56, 40), (x - 26 + 128 * q * (.7 + .1 * j), y - 24 - 64 * q * (1.2 - .12 * j) + 80 * q * q, 4))) for j in range(6)]
@obj('arvore-dinamite', 180, 180, 'arvore-dinamite arvore-explode', som='boom')
def _(g, t, u):
    """tronco cheio de espinhos e fruto em gomos que estoura"""
    g.b(-66, -170, 44, 170, (140, 122, 104)); [g.P((92, 78, 66), (-60 + (j % 3) * 14 - 5, -158 + j * 10), (-60 + (j % 3) * 14 + 5, -158 + j * 10), (-60 + (j % 3) * 14, -168 + j * 10)) for j in range(15)]; g.l((140, 122, 104), 9, (-24, -146), (28, -158), ink=3); [g.o(VD, (x, y, 17)) for x, y in ((-70, -176), (-44, -186), (-16, -178), (14, -172))]; p = (t * .5) % 1; g.l(VD3, 3, (28, -156), (30, -128))
    if p < .4: s = 1 + .05 * sn(t * 40) * p; [g.e(30, -102, (30 - j * 8) * s, 25 * s, (150, 96, 60)) for j in range(4)]; g.e(30, -126, 8, 4, VD)
    else: q = (p - .4) / .6; g.h(30, -102, 60 * (1 - q), 'ouro2', .7); [(g.P((150, 96, 60), (30 + 92 * q * cs(a) - 8, -102 + 80 * q * sn(a) + 50 * q * q), (30 + 92 * q * cs(a) + 8, -102 + 80 * q * sn(a) - 6 + 50 * q * q), (30 + 92 * q * cs(a) + 3, -102 + 80 * q * sn(a) + 10 + 50 * q * q)), g.d(30 + 112 * q * cs(a + .3), -102 + 92 * q * sn(a + .3) + 40 * q * q, 5, (206, 180, 130))) for a in np.linspace(0, 5.6, 9)]
@obj('zumbi', 110, 180, 'zumbi', som='pop')
def _(g, t, u):
    """zumbi de gravata, original e bobo"""
    P_, a = (150, 176, 130), 4 * sn(t * 2); [g.l((84, 74, 96), 13, (s * 10, -62), (s * 13 + a * s, -10), ink=3) for s in (-1, 1)]; [g.b(s * 14 - 10 + a * s, -12, 22, 12, 'mad2') for s in (-1, 1)]; g.P((104, 84, 70), (-26, -120), (26, -120), (24, -56), (-24, -56)); g.P('white', (-8, -120), (8, -120), (0, -92)); g.P('verm', (-4, -116), (4, -116), (6, -90), (0, -82), (-6, -90)); [g.l((104, 84, 70), 11, (s * 22, -112), (34 + s * 4, -104 + a + s * 5), ink=3) for s in (-1, 1)]; [g.o(P_, (46 + s * 5, -102 + a + s * 5, 8)) for s in (-1, 1)]
    g.o(P_, (0, -144, 24)); g.o(P_, (0, -128, 14)); [g.z(s * 9, -148, 8 if s > 0 else 6, .1 * s) for s in (-1, 1)]; g.b(-12, -131, 24, 9, 'ink'); [g.r(x, -131, 4, 4, 'white') for x in (-9, 0, 7)]; [g.l('ink', 2, (x, -166), (x + 4 * sn(t + x), -176)) for x in (-8, 0, 7)]; g.l((104, 130, 90), 2, (12, -162), (20, -154))
# ================= bala e proteção =================
@obj('colete', 140, 160, 'colete terno-blindado', False, 'tap')
def _(g, t, u, terno=0):
    """colete aberto mostrando camadas; terno=1: paletó fino com a placa escondida"""
    C1, C2 = ((44, 46, 62), (72, 76, 98)) if terno else ((62, 74, 84), (92, 108, 118)); g.P(C1, (-54, -58), (-28, -74), (-14, -56), (14, -56), (28, -74), (54, -58), (50, 72), (-50, 72))
    if terno:
        [g.o(C1, (s * 60, -40, 14, s * 66, 34, 11)) for s in (-1, 1)]; [g.d(s * 66, 48, 8, 'white') for s in (-1, 1)]; g.P('white', (-15, -58), (15, -58), (0, 14)); g.P('verm', (-5, -52), (5, -52), (7, 2), (0, 12), (-7, 2)); [g.P(C2, (s * 16, -62), (s * 34, -50), (s * 22, -30), (0, 20)) for s in (-1, 1)]; [g.d(5, 32 + k * 16, 3, 'ouro') for k in range(2)]; g.b(20, -14, 20, 5, 'white'); g.l('ink', 2, (0, 20), (0, 70)); k = cresce(u, .5, .7)
        g.P((90, 100, 110), (-50, 70), (-50, -30 + 100 * (1 - k)), (-12, -20 + 90 * (1 - k)), (-8, 70)); [g.l((140, 152, 160), 1, (-48, 66 - j * 9), (-12, 68 - j * 9)) for j in range(int(9 * k))]
    else:
        g.P(C2, (-42, -44), (42, -44), (38, 24), (-38, 24)); [g.l(C1, 2, (-40, -36 + j * 12), (40, -36 + j * 12)) for j in range(5)]; [g.b(-40 + k * 28, 32, 24, 30, C2) for k in range(3)]; [g.r(-34 + k * 28, 36, 12, 4, 'ouro') for k in range(3)]; g.b(-46, -66, 13, 28, C2); g.b(33, -66, 13, 28, C2); g.t('+', 0, -14, 'ouro2', 2)
@obj('bala-pele', 200, 150, 'bala-pele', False, 'zap')
def _(g, t, u, para=1):
    """corte da pele com teia: a bala chega e a camada afunda sem rasgar (para=0 atravessa)"""
    q = min(1, u * 1.1); x = -96 + 92 * eout(q); a = 26 * max(0, (q - .5) * 2) if para else 8
    for j, c in enumerate(((236, 180, 146), (214, 150, 120), (190, 110, 100))): X = 6 + j * 24; g.P(c, *[(X + a * math.exp(-(y / 26.) ** 2), y) for y in range(-70, 71, 10)], (X + 26, 70), (X + 26, -70))
    [g.l('white', 1, (8 + a * math.exp(-(y / 26.) ** 2), y), (30 + a * .5 * math.exp(-(y / 26.) ** 2), y + s * 16)) for y in range(-64, 66, 10) for s in (-1, 1)]; X = x if para else min(110, -96 + 210 * q); [g.l('aco2', 2, (X - 30 - k * 8, -6 + k * 6), (X - 14, -6 + k * 6)) for k in range(3)]; g.P('ouro', (X - 10, -9), (X + 6, -9), (X + 18, 0), (X + 6, 9), (X - 10, 9)); g.r(X - 10, -7, 5, 14, 'ouro2')
@obj('tatu', 180, 110, 'tatu', som='pop')
def _(g, t, u):
    M = (170, 140, 110); y = 2 * abs(sn(t * 5)); [g.o((140, 110, 88), (x, -12, 9)) for x in (-36, -14, 22, 40)]; g.o(M, (-20, -44 - y, 34, 24, -42 - y, 32)); g.o((206, 172, 134), (-20, -52 - y, 30, 26, -50 - y, 27)); [g.l((110, 84, 66), 3, (x, -80 - y + abs(x) * .12), (x + 5, -52 - y), (x, -28 - y)) for x in (-36, -24, -12, 0, 12, 24, 36)]; [g.f(-46 + k * 9, -62 - y + 5 * sn(k * 2.), 2, (206, 178, 144)) for k in range(11)]; g.o((196, 164, 132), (58, -34 - y, 15, 80, -22 - y, 7)); g.d(86, -20 - y, 4, 'ink'); [g.P((196, 164, 132), (50 + k * 8, -46 - y), (58 + k * 8, -46 - y), (52 + k * 8, -68 - y)) for k in range(2)]; g.z(64, -38 - y, 4, .3); g.l(M, 6, (-52, -30), (-74, -14), (-92, -10), ink=2)
@obj('argila', 180, 140, 'argila manequim', som='tap')
def _(g, t, u):
    """bloco de argila atrás do colete: a bala para, mas deixa a cova funda"""
    g.P((172, 112, 84), (-10, -120), (76, -120), (76, 0), (-10, 0)); k = 34 * min(1, u * 1.4); g.P((120, 72, 56), *[(-10 + k * math.exp(-((y + 62) / 20.) ** 2), y) for y in range(-112, -6, 7)]); g.P((62, 74, 84), *[(-26 + k * math.exp(-((y + 62) / 22.) ** 2), y) for y in range(-122, 3, 8)], *[(-12 + k * math.exp(-((y + 62) / 20.) ** 2), y) for y in range(-2, -124, -8)]); g.d(-26 + k, -62, 8, 'ouro'); g.l('verm', 3, (-10, -132), (24, -132), ink=1); g.l('verm', 2, (-10, -138), (-10, -126)); g.l('verm', 2, (24, -138), (24, -126)); g.t('4 CM', 44, -132, 'white', 1); [g.l((206, 146, 112), 2, (40 + j * 11, -100 + j * 26), (56 + j * 7, -96 + j * 26)) for j in range(3)]
# ================= cabeça e mente =================
@obj('cabo-nuca', 200, 170, 'cabo-nuca matrix plugue', False, 'zap')
def _(g, t, u):
    """perfil deitado para trás numa cadeira com cabo ligado na nuca e código verde correndo"""
    V = (90, 230, 120); [g.t('01'[(j * 7 + int(t * 6) + r) % 2], -92 + j * 12, -76 + ((r * 17 + t * 40 + j * 23) % 150), V if (j + r) % 3 else (40, 130, 70), 1) for j in range(5) for r in range(5)]
    g.o('azul2', (54, 66, 34)); g.o('sk2', (40, 34, 14, 36, 12, 14)); g.o('sk2', (34, -12, 40)); g.P('sk2', (68, -14), (84, 0), (68, 6)); g.P('ink', (0, 2), (-4, -30), (12, -54), (46, -56), (66, -38), (44, -36), (30, -20), (14, 6)); g.d(30, -4, 7, 'sk2'); g.l('ink', 3, (54, -14), (66, -13)); g.l((180, 80, 70), 3, (62, 16), (74, 15)); g.b(-18, 10, 26, 16, 'aco0'); g.b(-26, 13, 10, 10, 'ouro'); g.l('ink', 6, (-26, 18), (-50, 30), (-70, 54), (-96, 60)); q = (t * 1.6) % 1; [g.f(-96 + 70 * ((q + k / 3) % 1), 60 - 42 * ((q + k / 3) % 1) ** 2, 4, V) for k in range(3)]; g.h(34, -20, 60, V, .25)
@obj('mosca', 170, 130, 'mosca', False, 'zap')
def _(g, t, u):
    y = 4 * sn(t * 7); f = sn(t * 40); [g.P((206, 226, 240), (-4, -12 + y), (-52 - s * 8, -44 - 10 * f * s + y), (-76, -20 + y), (-46, -2 + y)) for s in (-1, 1)]; [g.l('ink', 3, (x, 12 + y), (x + d, 34 + y), (x + d * 1.6, 46 + y)) for x, d in ((-20, -14), (0, 0), (18, 12))]; g.o((74, 74, 92), (-34, 8 + y, 23, -8, 2 + y, 22)); [g.l((120, 120, 146), 3, *arco(x, 6 + y, 21, -1.2, 1.2, 7)) for x in (-52, -40, -28)]; g.o((90, 90, 112), (18, -2 + y, 24)); g.o((60, 60, 76), (46, 0 + y, 17)); g.o((206, 62, 52), (52, -8 + y, 14)); [g.f(46 + (k % 3) * 6, -14 + (k // 3) * 6 + y, 1.5, (250, 150, 130)) for k in range(9)]; g.l('ink', 3, (58, 10 + y), (66, 22 + y)); [g.l('ink', 2, (54, -20 + y), (62, -32 + y + 2 * s)) for s in (0, 1)]
@obj('mapa-cerebro', 200, 160, 'mapa-cerebro fiacao', False, 'holo')
def _(g, t, u, gente=0):
    """emaranhado colorido de fios; gente=1 não cabe na tela"""
    n = 46 if gente else 22; R = 92 if gente else 56; C_ = ('verm2', 'ouro2', AZ, VD2, 'rosa', 'laranja'); g.h(0, 0, R, AZ, .3); L = [((R * (.35 + .6 * ((k * 37) % 100) / 100)) * cs(k * 2.4), .78 * (R * (.35 + .6 * ((k * 37) % 100) / 100)) * sn(k * 2.4)) for k in range(int(n * min(1, .25 + u)))]
    for k in range(1, len(L)): a, b = L[k], L[(k * 5) % k]; g.l(C_[k % 6], 2, a, ((a[0] + b[0]) / 2 + 12 * sn(k), (a[1] + b[1]) / 2 + 12 * cs(k)), b)
    [g.d(*p, 5, C_[k % 6]) for k, p in enumerate(L)]; k = int(t * 9) % max(1, len(L)); L and g.h(*L[k], 16, 'white', .9)
@cen('dojo', 'dojo luta kungfu')
def _():
    im = _base('#3a2620', (214, 186, 140), (236, 214, 172)); [bloco(im, x, 140, 9, 146, K['mad2']) for x in (2, 88, 172, 258)]; [bloco(im, 0, y, 270, 7, K['mad2']) for y in (150, 280)]
    for x in (14, 100, 184): bloco(im, x, 162, 66, 112, (246, 240, 222)); [rect(im, x + k * 16, 162, 2, 112, (150, 110, 76)) for k in range(1, 4)]; [rect(im, x, 162 + k * 28, 66, 2, (150, 110, 76)) for k in range(1, 4)]
    ep.disc(im, 134, 206, 22, K['verm']); ep.disc(im, 134, 206, 17, (246, 240, 222)); P2(im, [(128, 194), (140, 200), (134, 220), (126, 212)], K['ink']); rect(im, 0, 288, 270, 52, (176, 128, 84)); [rect(im, 0, 288 + k * 13, 270, 1, (140, 98, 62)) for k in range(4)]; return _fim(im, '#3a2620', (206, 176, 116), 'piso', 'poeira')
# ================= bichos grandes =================
@obj('gorila', 220, 200, 'gorila kong macaco-gigante', som='rumble')
def _(g, t, u):
    """gorila enorme batendo no peito"""
    M, M2, Q = (74, 66, 80), (104, 94, 112), (142, 126, 134); b = sn(t * 7); [g.o(M, (s * 34, -44, 26, s * 40, -14, 18)) for s in (-1, 1)]; [g.o(Q, (s * 44, -6, 12, s * 54, -6, 9)) for s in (-1, 1)]; g.o(M, (0, -112, 56, 0, -58, 44)); g.o(M2, (-22, -112, 24), (22, -112, 24)); g.o(M2, (0, -70, 26)); [g.l(M, 2, (x, -86), (x * 1.1, -74)) for x in (-16, 0, 16)]
    for s in (-1, 1): h = max(0, s * b); g.o(M, (s * 60, -134, 27, s * (88 - 8 * h), -96, 21), (s * (88 - 8 * h), -96, 21, s * (74 - 36 * h), -70 - 42 * h, 17)); g.o(Q, (s * (68 - 40 * h), -62 - 48 * h, 17)); [g.l('ink', 2, (s * (62 - 40 * h) + q, -60 - 48 * h), (s * (62 - 40 * h) + q, -52 - 48 * h)) for q in (0, 7)]
    g.o(M, (0, -168, 34)); g.o(M, (0, -192, 20)); g.o(Q, (0, -162, 25), (0, -152, 24)); g.l(M, 9, (-20, -176), (0, -172), (20, -176)); [g.z(s * 11, -168, 5, 0) for s in (-1, 1)]; [g.f(s * 5, -156, 3.5, 'ink') for s in (-1, 1)]; g.b(-15, -146, 30, 9, 'ink'); [g.r(x, -146, 4, 4, 'white') for x in (-13, -5, 2, 9)]; [g.o(Q, (s * 34, -166, 8)) for s in (-1, 1)]
@obj('dente-gigante', 180, 130, 'dente-fossil molar', som='tap')
def _(g, t, u):
    """molar gigante ao lado de um dente humano"""
    g.o((236, 220, 184), (-52, -76, 25, -14, -76, 25)); g.P((214, 190, 146), (-74, -62), (8, -62), (0, -8), (-14, -8), (-26, -40), (-42, -40), (-54, -8), (-68, -8)); [g.o((248, 236, 206), (x, -96, 13)) for x in (-60, -34, -8)]; [g.l((160, 130, 92), 2, (x, -86), (x + 6, -74)) for x in (-48, -22)]; g.o((250, 246, 236), (50, -30, 9, 62, -30, 9)); g.P((236, 226, 206), (42, -24), (70, -24), (67, -4), (61, -4), (57, -16), (50, -4), (45, -4)); g.t('ELE', -34, -124, 'white', 2); g.t('VOCÊ', 56, -58, 'white', 1)
@obj('bambus', 170, 180, 'bambuzal', som='pop')
def _(g, t, u, seco=0):
    C1 = (190, 160, 96) if seco else (112, 176, 84)
    for k in range(6): x = -64 + k * 26; w = 4 * sn(t * 1.6 + k); H = 170 - (k * 29) % 50; [g.b(x - 6 + w * j / 6, -H + j * H / 6, 13, H / 6, C1) for j in range(6)]; [None if seco else g.P(VD2, (x + w, -H + 14 + j * 34), (x + s * 26 + w, -H + 4 + j * 34), (x + s * 14 + w, -H + 20 + j * 34)) for j, s in ((0, 1), (1, -1), (2, 1))]
@obj('chimpanze', 150, 170, 'chimpanze bonobo macaco', som='pop')
def _(g, t, u, fala=0):
    """bonobo sentado, com cara simpática; fala=1 abre a boca e sai um chiado"""
    M, Q = (70, 60, 70), (206, 160, 130); g.o(M, (0, -56, 38, 0, -30, 36)); [g.o(M, (s * 26, -18, 17, s * 48, -12, 13)) for s in (-1, 1)]; [g.o(Q, (s * 60, -8, 9)) for s in (-1, 1)]; a = 14 * abs(sn(t * 3)); g.o(M, (-34, -72, 13, -52, -40, 11)); g.o(Q, (-54, -28, 9)); g.o(M, (34, -72, 13, 54, -58 - a, 11)); g.o(Q, (62, -66 - a, 9)); g.l(Q, 4, (64, -70 - a), (70, -84 - a), ink=2)
    g.o(M, (0, -118, 33)); [g.o(Q, (s * 34, -118, 11)) for s in (-1, 1)]; g.o(Q, (-11, -122, 15), (11, -122, 15), (0, -106, 21)); [g.z(s * 11, -124, 6, .2) for s in (-1, 1)]; [g.f(s * 3, -112, 2, 'ink') for s in (-1, 1)]; k = (4 + 6 * abs(sn(t * 8))) if fala else 1.5; g.e(0, -100, 11, k, 'ink', None); fala and [g.l('white', 2, (30 + j * 10, -112), (36 + j * 10, -100), (30 + j * 10, -92)) for j in range(3)]; [g.l(M, 3, (x, -146), (x * 1.3, -156)) for x in (-10, 0, 10)]
@obj('teclado-simbolos', 190, 130, 'simbolos teclado-simbolos', som='click')
def _(g, t, u):
    """painel com símbolos coloridos; um acende por vez"""
    g.b(-92, -124, 184, 116, 'aco0'); C_ = ('verm', 'azul', VD, 'ouro', 'rosa', 'laranja'); s = int(t * 1.6) % 24
    for k in range(24):
        x, y = -84 + (k % 6) * 29, -116 + (k // 6) * 26; g.b(x, y, 25, 22, C_[(k * 5) % 6] if k != s else 'white'); c = 'white' if k != s else 'ink'; X, Y = x + 12, y + 11; [lambda: g.f(X, Y, 5, c), lambda: g.r(X - 5, Y - 5, 10, 10, c), lambda: g.P(c, (X - 6, Y + 5), (X + 6, Y + 5), (X, Y - 6), borda=None), lambda: g.l(c, 3, (X - 6, Y - 5), (X + 6, Y + 5)), lambda: (g.l(c, 2, (X - 6, Y), (X + 6, Y)), g.l(c, 2, (X, Y - 6), (X, Y + 6))), lambda: g.l(c, 2, *arco(X, Y, 6, 0, 5, 9))][k % 6]()
    g.b(-60, -8, 120, 8, 'aco2')
@obj('garganta', 170, 170, 'garganta corda-vocal', False, 'boop')
def _(g, t, u, macaco=0):
    """corte da garganta com cordas vocais; macaco=1 mostra a fitinha extra que atrapalha"""
    g.P((226, 130, 120), (-46, -80), (46, -80), (36, -20), (40, 80), (-40, 80), (-36, -20)); g.P((120, 44, 56), (-26, -80), (26, -80), (20, -14), (22, 80), (-22, 80), (-20, -14)); k = 6 + 5 * sn(t * 22); [g.P((250, 226, 206), (s * 34, -12), (s * k, -2), (s * 34, 14)) for s in (-1, 1)]; [g.l((250, 200, 190), 3, (s * 33, 28 + j * 14), (s * 24, 28 + j * 14)) for s in (-1, 1) for j in range(4)]
    macaco and [g.l('ouro2', 3, (s * 26, -16), (s * (4 + 4 * sn(t * 31 + s)), -14 + 4 * sn(t * 27)), ink=1) for s in (-1, 1)]; [g.l('white', 2, *arco(0, -84, 14 + j * 12 + (t * 14) % 12, 3.7 + (.2 * sn(t * 30 + j) if macaco else 0), 5.7, 8)) for j in range(3)]
# ================= monstros e laboratório =================
@obj('monstro-parafuso', 130, 190, 'criatura frankenstein', som='zap')
def _(g, t, u, vivo=1):
    """criatura costurada, original: cabeça quadrada, topete, parafusos e paletó curto"""
    P_ = (134, 170, 120); a = 5 * sn(t * 2) * vivo; [g.l((58, 56, 76), 17, (s * 15, -70), (s * 17, -14), ink=3) for s in (-1, 1)]; [g.b(s * 18 - 15, -16, 30, 16, 'ink') for s in (-1, 1)]; g.P((74, 66, 92), (-38, -132), (38, -132), (32, -62), (-32, -62)); g.P((200, 196, 210), (-12, -132), (12, -132), (0, -76)); g.l('ink', 2, (0, -84), (0, -62)); [g.l((74, 66, 92), 17, (s * 38, -122), (s * 50, -86 + a * s), ink=3) for s in (-1, 1)]; [(g.l(P_, 12, (s * 50, -84 + a * s), (s * 52, -66 + a * s), ink=3), g.o(P_, (s * 53, -58 + a * s, 11)), g.l('ink', 1, (s * 46, -74 + a * s), (s * 58, -72 + a * s))) for s in (-1, 1)]
    g.b(-14, -142, 28, 14, P_); [g.b(s * 22 - 6, -142, 12, 8, 'aco') for s in (-1, 1)]; g.b(-25, -186, 50, 46, P_); g.P('ink', (-27, -174), (-27, -190), (27, -190), (27, -174), (18, -178), (10, -170), (0, -178), (-10, -170), (-18, -178)); g.b(-23, -168, 46, 6, (110, 144, 98)); [g.z(s * 11, -158, 5.5, .15) for s in (-1, 1)]; g.l('ink', 2, (-9, -146), (9, -147)); g.l((170, 60, 60), 2, (12, -174), (20, -160)); [g.l((170, 60, 60), 1, (11 + k * 3, -168 + k * 4), (18 + k * 2, -172 + k * 4)) for k in range(3)]
    vivo and int(t * 6) % 3 == 0 and [g.l('ouro2', 2, (s * 28, -140), (s * 36, -150), (s * 33, -158), (s * 44, -168)) for s in (-1, 1)]
@obj('desfibrilador', 180, 150, 'desfibrilador', som='zap')
def _(g, t, u, reto=0):
    """aparelho de choque com tela: o traço bagunçado volta ao ritmo (reto=1: linha reta, choque negado)"""
    g.b(-74, -124, 148, 118, 'ouro'); g.b(-64, -114, 94, 62, 'ink'); V = (110, 236, 130); k = t * 46 % 88; ok_ = u > 1.6
    pts = [(-62 + x, -84 + (0 if reto else (-24 if x % 28 == 14 else 10 if x % 28 == 18 else 0) if ok_ else 15 * sn(x * .9 + t * 9) * sn(x * .31 + t * 5))) for x in range(0, 90, 2)]; g.l('verm2' if reto else V, 3, *pts); g.f(-62 + k, pts[int(k // 2)][1], 4, 'white')
    g.d(52, -98, 13, 'verm'); g.P('ouro2', (55, -108), (46, -96), (52, -96), (49, -88), (59, -100), (53, -100)); [g.b(40, -76 + j * 14, 24, 9, 'aco') for j in range(2)]; [g.b(-60 + s * 58, -44, 46, 28, 'aco0') for s in (0, 1)]; [g.b(-48 + s * 58, -54, 22, 12, 'verm') for s in (0, 1)]; g.l('ink', 3, (44, -30), (72, -24), (88, -48), ink=0); not reto and 1.3 < u < 1.7 and g.h(0, -70, 100, 'white', .9)
@obj('porco', 170, 120, 'porco', som='pop')
def _(g, t, u):
    R, R2 = (244, 166, 170), (220, 124, 136); y = 2 * abs(sn(t * 4)); [g.b(x, -22, 15, 22, R2) for x in (-46, -24, 18, 38)]; g.o(R, (-22, -52 - y, 33, 24, -50 - y, 31)); g.o(R, (56, -62 - y, 26)); [g.P(R2, (46 + s * 14, -80 - y), (58 + s * 14, -80 - y), (50 + s * 18, -98 - y)) for s in (-1, 1)]; g.e(76, -56 - y, 11, 12, R2); [g.f(74 + s * 4, -56 - y, 2.4, 'ink') for s in (-1, 1)]; [g.z(56 + s * 10, -70 - y, 4, .3) for s in (-1, 1)]; g.l(R2, 4, *[(-56 - 5 * k * .5 + 5 * cs(k * 1.6), -60 - y + 5 * sn(k * 1.6)) for k in range(8)]); g.l(R2, 2, (62, -42 - y), (72, -41 - y))
@cen('lab-raio', 'laboratorio-raio frankenstein')
def _():
    im = _base('#1a1a30', (34, 32, 60), (54, 50, 84)); [bloco(im, (x * 34 + (y % 2) * 17) - 20, 140 + y * 17, 32, 15, [(64, 60, 88), (74, 68, 98), (56, 52, 80)][(x * 3 + y) % 3]) for y in range(12) for x in range(10)]
    P2(im, [(92, 140), (146, 140), (146, 226), (92, 226)], (24, 26, 56)); [ep.line(im, a, b, c, d, (210, 220, 255), 2) for a, b, c, d in ((118, 142, 108, 166), (108, 166, 124, 176), (124, 176, 112, 212))]; [bloco(im, 90 + k * 27, 140, 4, 88, K['aco0']) for k in range(3)]
    for x in (26, 226): bloco(im, x - 13, 300, 26, 40, K['aco0']); [bloco(im, x - 9, 292 - k * 9, 18, 6, (206, 130, 70)) for k in range(7)]; ep.disc(im, x, 226, 13, K['ink']); ep.disc(im, x, 226, 11, (206, 214, 236)); ep.disc(im, x - 3, 222, 3, K['white'])
    return _fim(im, '#1a1a30', (74, 70, 100), 'piso', 'brilho' if 0 else 'poeira')
@obj('cabeca-cobras', 180, 180, 'medusa cobras', False, 'whoosh')
def _(g, t, u):
    """rosto verde com cobras no lugar do cabelo e olhos acesos"""
    P_ = (140, 186, 130)
    for k, a in enumerate(np.linspace(pi * .92, pi * 2.08, 9)): L = [((26 + j * 11) * cs(a + .16 * sn(t * 2.4 + k + j * .8)), -14 + (26 + j * 11) * sn(a + .16 * sn(t * 2.4 + k + j * .8))) for j in range(6)]; C_ = (VD, (86, 130, 60), VD2)[k % 3]; g.l(C_, 11, *L, ink=3); x, y = L[-1]; g.o(C_, (x, y, 9)); g.f(x - 3, y - 2, 2, 'ouro2'); g.f(x + 3, y - 2, 2, 'ouro2'); int(t * 3 + k) % 3 == 0 and g.l('verm', 2, (x, y), (x + 13 * cs(a), y + 13 * sn(a)))
    g.b(-13, 34, 26, 26, P_); g.o(P_, (0, -10, 37), (0, 12, 28)); [g.h(s * 14, -8, 18, 'ouro2', .7) for s in (-1, 1)]; [(g.e(s * 14, -8, 10, 7, 'ouro2'), g.r(s * 14 - 1.5, -14, 3, 12, 'ink'), g.l('ink', 3, (s * 26, -20), (s * 5, -14))) for s in (-1, 1)]; g.l((100, 140, 96), 2, (0, -4), (-3, 8), (3, 9)); g.P((170, 60, 80), (-11, 20), (0, 16), (11, 20), (0, 26)); g.b(-34, 58, 68, 14, 'ouro')
@obj('fossil', 210, 120, 'fossil', som='tap')
def _(g, t, u):
    """osso virando pedra: a cor muda pedacinho por pedacinho"""
    g.P((168, 136, 100), (-104, 0), (-96, -92), (-30, -104), (50, -98), (104, -80), (104, 0)); [g.f(-90 + (j * 47) % 184, -8 - (j * 29) % 78, 2, (140, 108, 78)) for j in range(20)]; k = int(12 * min(1, u * .45)); O, S = (244, 234, 206), (126, 128, 142); g.o(O, (-62, -62, 13), (-62, -40, 13), (62, -62, 13), (62, -40, 13), (-60, -51, 10, 60, -51, 10))
    [g.b(-60 + j * 10, -61, 10, 20, S) for j in range(k)]; k > 1 and g.o(S, (-62, -62, 11), (-62, -40, 11)); k > 11 and g.o(S, (62, -62, 11), (62, -40, 11)); [g.l(AZ, 2, (-80 + j * 40, -94 + (t * 22 + j * 9) % 20), (-80 + j * 40, -84 + (t * 22 + j * 9) % 20)) for j in range(5)]
@obj('espelho-mao', 110, 170, 'espelho', False, 'chime')
def _(g, t, u): g.b(-7, 34, 14, 50, 'ouro'); g.d(0, 86, 8, 'ouro2'); g.e(0, -14, 46, 54, 'ouro'); g.e(0, -14, 38, 46, (170, 214, 236)); g.l('white', 5, (-20, -8), (4, -44)); g.l('white', 3, (-8, 4), (16, -32)); [g.d(46 * cs(a), -14 + 54 * sn(a), 4, 'verm') for a in np.linspace(0, 5.5, 8)]
# ================= espaço e subida =================
@obj('elevador-espaco', 200, 200, 'elevador-espacial', som='rumble')
def _(g, t, u, longe=0):
    """Terra embaixo, cabo até o contrapeso; a cabine sobe"""
    g.h(0, 34, 110, AZ, .35); g.P(MAR_, *arco(0, 60, 104, pi * 1.17, pi * 1.83, 18)); g.P(VD, (-54, -22), (-22, -38), (-6, -24), (-30, -10)); g.P(VD, (20, -36), (58, -24), (44, -6), (24, -14)); g.l('aco2', 4, (0, -40), (0, -192), ink=2); [g.f(0, -44 - (t * 40 + j * 24) % 144, 2, 'ouro2') for j in range(6)]; g.b(-17, -48, 34, 13, 'aco0'); y = -56 - 116 * ((u * .3) % 1)
    g.b(-15, y - 26, 30, 30, 'verm'); [g.b(-11 + k * 12, y - 20, 9, 11, (170, 226, 246)) for k in range(2)]; g.b(-18, y - 30, 36, 6, 'ouro'); g.b(-18, y + 3, 36, 5, 'ouro'); g.o('aco', (0, -196, 17)); g.b(-44, -200, 24, 9, 'azul'); g.b(20, -200, 24, 9, 'azul')
@obj('nanotubo', 210, 110, 'nanotubo carbono-tubo', False, 'holo')
def _(g, t, u):
    """tubinho de malha hexagonal girando"""
    P_ = []
    for i in range(9):
        for j in range(8): a = j * pi / 4 + (i % 2) * pi / 8 + t * .8; P_.append((-92 + i * 23, 34 * sn(a), cs(a)))
    for i in range(8):
        for j in range(8):
            x, y, z = P_[i * 8 + j]
            for q in (0, 1): X, Y, Z = P_[(i + 1) * 8 + (j + (q if i % 2 else -q)) % 8]; g.l((90, 100, 130) if z + Z < 0 else (190, 206, 230), 2 if z + Z < 0 else 3, (x, y), (X, Y))
    [g.d(x, y, 4 if z < 0 else 6, (80, 84, 104) if z < 0 else (56, 60, 76)) for x, y, z in sorted(P_, key=lambda p: p[2])]
@obj('disco-voador', 210, 200, 'disco-voador ovni', som='holo')
def _(g, t, u, leva=1):
    """disco voador puxando uma vaca com um facho de luz"""
    y = 4 * sn(t * 2); [g.P((190, 250, 200) if j % 2 else (150, 232, 176), (-34 + j * 8, -146 + y), (34 - j * 8, -146 + y), (72 - j * 16, 0), (-72 + j * 16, 0), borda=None) for j in range(3)]; q = min(1, u * .45) * leva; vy = -18 - 74 * q; vx = 6 * sn(t * 3) * q
    g.o('white', (vx - 14, vy, 17, vx + 15, vy, 16)); [g.o('ink', (vx + a, vy + b, r)) for a, b, r in ((-16, -5, 7), (8, 4, 6), (20, -8, 5))]; [g.l('white', 5, (vx + a, vy + 12), (vx + a + 5 * sn(t * 8 + a) * q, vy + 26), ink=2) for a in (-22, -10, 12, 24)]; g.o('white', (vx + 36, vy - 10, 11)); g.o('rosa', (vx + 43, vy - 6, 7)); g.z(vx + 35, vy - 15, 3.5, 0); g.l('ink', 2, (vx - 30, vy - 4), (vx - 40, vy + 8)); g.o('rosa', (vx + 2, vy + 15, 5))
    g.o((120, 226, 214), (0, -172 + y, 27)); g.f(-9, -184 + y, 6, 'white'); g.P('aco', (-88, -154 + y), (-50, -168 + y), (50, -168 + y), (88, -154 + y), (50, -140 + y), (-50, -140 + y)); g.P('aco0', (-50, -143 + y), (50, -143 + y), (30, -134 + y), (-30, -134 + y)); [g.d(-66 + k * 22, -154 + y, 5, ('verm2', 'ouro2', VD2)[(k + int(t * 5)) % 3]) for k in range(7)]
@obj('pinca-luz', 190, 150, 'pinca-de-luz laser-pinca', False, 'holo')
def _(g, t, u):
    """dois feixes afinam e seguram uma célula no foco"""
    x = 14 * sn(t * 1.5); [g.P((250, 110, 120), (x + s * 84, -34), (x + s * 84, 34), (x + s * 6, 5), (x + s * 6, -5), borda=None) for s in (-1, 1)]; [g.P((255, 190, 190), (x + s * 84, -14), (x + s * 84, 14), (x, 2), (x, -2), borda=None) for s in (-1, 1)]; g.h(x, 0, 40, 'white', .6); g.o(VD2, (x, 0, 19)); g.d(x + 4, 2, 8, VD3); g.f(x - 7, -8, 4, 'white'); [g.b(s * 90 - 6, -42, 12, 84, 'aco') for s in (-1, 1)]; [g.f(-70 + (j * 41) % 140, -60 + (j * 27) % 120, 2.5, (150, 220, 200)) for j in range(9)]
@obj('caixas-flutua', 180, 170, 'levitacao-som', som='boop')
def _(g, t, u):
    """anel de alto-falantes: bolinhas presas nas ondas de som"""
    [g.b(-64, y, 128, 22, 'ink') for y in (-170, -22)]; [(g.d(-52 + k * 21, y, 8, 'aco'), g.d(-52 + k * 21, y, 4, 'aco0')) for k in range(6) for y in (-154, -10)]; [g.l('aco2', 5, (s * 74, -166), (s * 74, -4), ink=2) for s in (-1, 1)]; q = (t * 18) % 12; [g.l((130, 200, 250), 2, *[(x, -140 + j * 12 + q + 5 * sn(x * .07)) for x in range(-46, 50, 12)]) for j in range(9)]; [g.o('white', (0, -122 + k * 34 + 2 * sn(t * 12 + k), 9)) for k in range(3)]
@obj('lua-racha', 200, 170, 'lua-quebra', False, 'boom')
def _(g, t, u):
    """Lua se desmanchando perto da Terra e virando anel"""
    k = min(1, u * .5); g.h(-46, 10, 84, AZ, .35); [g.o((206, 204, 214), (-46 + 92 * cs(a + t * .5), 10 + 24 * sn(a + t * .5), 3 + j % 4)) for j, a in enumerate(np.linspace(0, 6.1, 26)) if sn(a + t * .5) < 0 and j < 26 * k]; g.d(-46, 10, 48, MAR_); g.P(VD, (-78, -8), (-54, -26), (-40, -8), (-62, 10)); g.P(VD, (-34, 14), (-10, 10), (-18, 36), (-36, 40)); [g.o((226, 224, 232), (-46 + 92 * cs(a + t * .5), 10 + 24 * sn(a + t * .5), 3 + j % 4)) for j, a in enumerate(np.linspace(0, 6.1, 26)) if sn(a + t * .5) >= 0 and j < 26 * k]
    for j, a in enumerate(np.linspace(0, 5.5, 8)): d = 6 + 26 * k * (1 + j % 3 * .4); g.o((226, 224, 232), (66 + d * cs(a), -30 + d * sn(a), 17 - 7 * k)); k < .8 and g.f(66 + d * cs(a) + 3, -28 + d * sn(a), 3, (180, 178, 192))
@obj('lixo-espacial', 210, 160, 'lixo-espacial detrito', False, 'crash')
def _(g, t, u, n=9):
    """nuvem de sucata em volta da Terra"""
    g.h(0, 0, 60, AZ, .4); L = [(a + t * (.7 + .1 * (j % 3)), 66 + (j * 13) % 34, j) for j, a in enumerate(np.linspace(0, 6.0, int(n) + 9))]
    def peca(x, y, j): r = t * 3 + j; [lambda: g.P('aco', *[(x + 8 * cs(r + q), y + 6 * sn(r + q)) for q in (0, 1.8, 3.4, 4.6)]), lambda: g.P('azul', *[(x + 10 * cs(r + q), y + 10 * sn(r + q)) for q in (.4, 2.7, 3.5, 5.9)]), lambda: g.d(x, y, 4, 'ouro'), lambda: g.l('aco2', 3, (x - 6 * cs(r), y - 6 * sn(r)), (x + 6 * cs(r), y + 6 * sn(r)), ink=1)][j % 4]()
    [peca(R * cs(a), .55 * R * sn(a), j) for a, R, j in L if sn(a) < 0]; g.d(0, 0, 40, MAR_); g.P(VD, (-28, -14), (-6, -30), (6, -12), (-12, 8)); g.P(VD, (8, 6), (30, 0), (24, 24), (10, 26)); g.l('white', 3, *arco(0, 0, 30, 3.6, 4.5, 6)); [peca(R * cs(a), .55 * R * sn(a), j) for a, R, j in L if sn(a) >= 0]
@obj('janela-trinca', 170, 170, 'vidro-trincado janela-nave', False, 'crash')
def _(g, t, u):
    """janela da estação: uma lasquinha de tinta faz a trinca crescer"""
    g.d(0, 0, 82, 'aco'); [g.d(74 * cs(a), 74 * sn(a), 5, 'aco0') for a in np.linspace(0, 5.76, 12)]; g.d(0, 0, 62, (20, 26, 60)); [g.f(-50 + (j * 37) % 100, -40 + (j * 23) % 60, 1.5, 'white') for j in range(12)]; g.P(MAR_, *arco(0, 84, 70, pi * 1.24, pi * 1.76, 10), borda=None); k = min(1, max(0, u - .4) * 1.6); u < .5 and g.d(80 - 150 * u, -60 + 110 * u, 4, 'white'); k and [g.l('white', 2, (8, -8), (8 + 24 * k * cs(a), -8 + 24 * k * sn(a)), (8 + 46 * k * cs(a + .2), -8 + 46 * k * sn(a + .2))) for a in np.linspace(0, 5.6, 9)]; k and [g.l('white', 1, *arco(8, -8, r * k, 0, 6.28, 10)) for r in (14, 30)]; g.l((120, 160, 210), 4, *arco(0, 0, 52, 3.5, 4.3, 7))
@obj('domino', 210, 100, 'domino cascata', som='tap')
def _(g, t, u):
    for k in range(9): q = min(1, max(0, u * 2.6 - k * .35)); a = q * 1.05; x = -92 + k * 22; c, s = cs(a), sn(a); g.P('white', (x, 0), (x + 9 * c, 9 * s * .3), (x + 9 * c + 58 * s, -58 * c), (x + 58 * s, -58 * c - 2)); [g.f(x + 5 + j * s, -j * c, 2.5, 'ink') for j in (14, 30, 46)]
# ================= chocolate, voo, corrida =================
@cen('rio-chocolate', 'rio-chocolate fabrica')
def _():
    im = _base('#3a1c34', (250, 190, 210), (255, 226, 214)); [ep.disc(im, x, 262, r, c) for x, r, c in ((30, 44, (150, 214, 130)), (110, 52, (170, 226, 140)), (214, 56, (140, 204, 124)))]
    for x, y, c in ((26, 214, 'verm'), (66, 232, 'ouro'), (242, 216, 'azul')): rect(im, x - 2, y, 5, 70, K['white']); ep.disc(im, x, y, 17, K['ink']); ep.disc(im, x, y, 15, K['white']); [ep.disc(im, x + 9 * math.cos(q * 1.05 + 1), y + 9 * math.sin(q * 1.05 + 1), 5 - q * .5, K[c]) for q in range(6)]
    P2(im, [(84, 176), (100, 160), (112, 166), (112, 286), (74, 286)], (146, 116, 140)); P2(im, [(200, 176), (184, 160), (172, 166), (172, 286), (212, 286)], (146, 116, 140)); [rect(im, x, y, 9, 2, (110, 84, 110)) for x, y in ((90, 196), (86, 230), (92, 262), (184, 190), (190, 224), (182, 256))]
    P2(im, [(104, 166), (180, 166), (188, 286), (96, 286)], CHOC); [rect(im, x + (k % 2), 168 + k * 9, 3 + k % 3, 9, [CHOC2, CHOC3, (192, 128, 84)][j % 3]) for j, x in enumerate(range(106, 180, 8)) for k in range(13) if (j * 5 + k * 3) % 7 < 4]; rect(im, 102, 164, 80, 5, CHOC2); [ep.disc(im, 96 + k * 11, 285, 8 + k % 3, (240, 214, 190)) for k in range(9)]; rect(im, 0, 286, 270, 60, CHOC); [rect(im, (k * 53) % 250, 292 + (k * 11) % 48, 34, 2, CHOC2) for k in range(14)]
    [bloco(im, x, y, 10, 40, c) for x, y, c in ((196, 246, (250, 250, 250)), (88, 250, (250, 250, 250)))]; [ep.disc(im, x + 5, y, 13, (240, 90, 100)) for x, y in ((196, 246), (88, 250))]; [ep.disc(im, x + a, y + b, 3, K['white']) for x, y in ((201, 243), (93, 247)) for a, b in ((-6, 0), (2, -6), (6, 2))]; return _fim(im, '#3a1c34', CHOC, 'piso', 'brilho' if 0 else 'poeira')
@obj('chafariz-choco', 170, 180, 'chafariz fonte-chocolate chocolate', som='splash')
def _(g, t, u):
    """fonte de chocolate em três andares, com morango no espeto"""
    g.b(-62, -14, 124, 14, 'aco'); g.b(-6, -160, 12, 150, 'aco2')
    for y, w in ((-30, 62), (-82, 44), (-126, 28)): g.P(CHOC, *[(-w + j * w / 6, y + 34 + 5 * sn(t * 6 + j * 1.3)) for j in range(13)], (w, y), (-w, y)); [g.l(CHOC2, 2, (-w + 8 + j * w / 3.2, y + 4), (-w + 8 + j * w / 3.2, y + 26 + 5 * sn(t * 6 + j))) for j in range(6)]; g.e(0, y, w, 9, CHOC2)
    g.o(CHOC, (0, -158, 11)); g.l('mad', 3, (84, -120), (48, -98), ink=1); g.o('verm', (42, -94, 11, 34, -88, 6)); [g.f(40 + a, -94 + b, 1.3, 'ouro2') for a, b in ((-4, 2), (3, -3), (4, 4), (-2, -5))]
@obj('mede-grosso', 200, 130, 'viscosidade', som='splash')
def _(g, t, u):
    """bolinha caindo na água e no chocolate: uma já chegou, a outra nem saiu"""
    for x, c, c2, v, r in ((-48, AZ, (150, 220, 250), 2.2, 'ÁGUA'), (48, CHOC, CHOC2, .12, 'CHOCO')): g.b(x - 32, -116, 64, 116, (206, 226, 240)); g.r(x - 27, -96, 54, 91, c); g.r(x - 27, -96, 54, 5, c2); q = min(1, u * v); g.d(x, -100 + 86 * q, 9, 'verm'); g.f(x - 3, -103 + 86 * q, 3, 'white'); g.t(r, x, -130, 'white', 1)
@obj('aguia-gigante', 230, 170, 'aguia ave-gigante', False, 'whoosh')
def _(g, t, u):
    """águia enorme de asas abertas batendo"""
    k = sn(t * 4); M, M2 = (120, 82, 52), (168, 122, 80)
    for s in (-1, 1): g.P(M, (s * 10, -14), (s * 48, -36 - 22 * k), (s * 112, -30 - 48 * k), (s * 104, -2 - 34 * k), (s * 60, 14 - 8 * k), (s * 12, 24)); [g.P(M2, (s * (42 + j * 11), -14 - (14 + j * 4) * k), (s * (52 + j * 11), -14 - (17 + j * 4) * k), (s * (54 + j * 12), 14 - (12 + j * 5) * k)) for j in range(6)]; g.l(M2, 3, (s * 14, -10), (s * 48, -30 - 22 * k), (s * 108, -26 - 46 * k))
    g.P(M, (-14, 30), (14, 30), (24, 66), (0, 58), (-24, 66)); g.o(M, (0, 0, 23, 0, 30, 17)); [g.l(M2, 2, (x, 2 + abs(x)), (x, 12 + abs(x))) for x in (-12, -4, 4, 12)]; [g.l('ouro', 4, (s * 8, 42), (s * 9, 56), ink=2) for s in (-1, 1)]; g.o('white', (0, -30, 18)); g.P('ouro', (-7, -28), (7, -28), (2, -12), (-1, -10)); [(g.d(s * 8, -34, 4, 'ouro2'), g.f(s * 8, -34, 2, 'ink'), g.l('ink', 3, (s * 14, -41), (s * 4, -37))) for s in (-1, 1)]
@obj('asa-delta', 200, 140, 'asa-delta planador', False, 'whoosh')
def _(g, t, u): y = 4 * sn(t * 1.7); C_ = ('verm', 'ouro', 'azul'); [g.P(C_[j], (0, -60 + y + j * 2), (s * (98 - j * 26), -18 + y), (s * (72 - j * 26), -12 + y)) for s in (-1, 1) for j in range(3)]; g.l('aco2', 3, (0, -44 + y), (-20, 26 + y), (20, 26 + y), (0, -44 + y)); g.o('azul2', (-22, 14 + y, 9, 24, 16 + y, 8)); g.o('sk2', (-36, 8 + y, 10)); g.P('verm', (-46, 5 + y), (-36, -5 + y), (-26, 5 + y)); g.l('sk2', 5, (-24, 16 + y), (-18, 27 + y), ink=2); g.l('azul2', 7, (26, 16 + y), (56, 12 + y), ink=2)
@obj('elefante-voa', 230, 170, 'elefante-voador orelhudo', False, 'whoosh')
def _(g, t, u, grande=0):
    """elefantinho de orelhas enormes batendo (grande=1: orelhas do tamanho que a conta pede)"""
    k = sn(t * 7); y = -8 * k; C1, C2, R = (150, 160, 184), (120, 130, 156), (240, 170, 184); w = 104 if grande else 62; [g.P(C2, (s * 14, -26 + y), (s * w * .6, -58 - 26 * k + y), (s * w, -34 - 40 * k + y), (s * w * .92, 10 - 26 * k + y), (s * w * .5, 24 + y), (s * 16, 8 + y)) for s in (-1, 1)]; [g.P(R, (s * 22, -20 + y), (s * w * .58, -44 - 22 * k + y), (s * w * .84, -26 - 34 * k + y), (s * w * .72, 4 - 20 * k + y), (s * 24, 4 + y), borda=None) for s in (-1, 1)]
    g.o(C1, (0, 32 + y, 27, 0, 42 + y, 26)); [g.o(C1, (s * 17, 62 + y + 3 * sn(t * 7 + s), 11)) for s in (-1, 1)]; g.o(C1, (0, -14 + y, 31)); [g.z(s * 12, -20 + y, 7, 0) for s in (-1, 1)]; [g.f(s * 21, -7 + y, 4, R) for s in (-1, 1)]; g.l(C1, 13, (0, -6 + y), (2, 14 + y), (12, 24 + y), (24, 18 + y), ink=3); g.P('verm', (-13, -42 + y), (13, -42 + y), (0, -70 + y)); g.d(0, -71 + y, 5, 'ouro2'); g.P('ouro', (-22, 12 + y), (22, 12 + y), (15, 24 + y), (-15, 24 + y))
@obj('looping', 210, 200, 'looping', som='whoosh')
def _(g, t, u, quem=0):
    """pista de looping: quem=0 bolinha azul rápida; quem=1 cai lá do alto; quem=2 carrinho"""
    R = 78; cy = -R - 8; g.l('aco0', 10, (-104, -3), (104, -3), ink=3); g.l('verm', 11, *arco(0, cy, R, 0, 6.29, 40), ink=3); g.l('ouro2', 3, *arco(0, cy, R + 2, 0, 6.29, 40)); [g.l('aco2', 5, (s * 74, cy + 30), (s * 92, 0), ink=2) for s in (-1, 1)]; p = (u * .55) % 1; r = R - 15
    if quem == 1 and p > .45: q = (p - .45) / .55; x, y = r * cs(-.5 * pi - .4) * (1 - q * .4), cy + r * sn(-.5 * pi - .4) + 230 * q * q; y = min(y, -20)
    else: a = pi / 2 - p * 2 * pi if quem != 1 else pi / 2 - p / .45 * (pi + .4); x, y = r * cs(a), cy + r * sn(a)
    quem != 1 and [g.f(r * cs(pi / 2 - (p - j * .02) * 2 * pi), cy + r * sn(pi / 2 - (p - j * .02) * 2 * pi), 7 - j, AZ) for j in range(1, 6)]
    if quem == 2: g.o('verm', (x - 8, y, 9, x + 8, y, 9)); [g.d(x + s * 9, y + 7, 5, 'ink') for s in (-1, 1)]; g.o('sk2', (x, y - 9, 6))
    else: b = -t * 16; [g.P('azul', (x + 9 * cs(b + q), y + 9 * sn(b + q)), (x + 19 * cs(b + q + .35), y + 19 * sn(b + q + .35)), (x + 9 * cs(b + q + .8), y + 9 * sn(b + q + .8))) for q in np.linspace(0, 5.3, 6)]; g.d(x, y, 12, 'azul'); g.f(x + 4 * cs(b), y + 4 * sn(b), 5, 'sk2')
# ================= raio X e pouso =================
@obj('parede-boneco', 210, 160, 'ver-atraves radar-parede', som='holo')
def _(g, t, u):
    """parede; atrás, gente vira bonequinho de palito na tela do rádio"""
    a = sn(t * 4); g.b(-30, -150, 26, 150, 'tij'); [g.r(-28 + (k % 2) * 8, -146 + k * 13, 13, 2, (120, 60, 50)) for k in range(11)]; g.b(-104, -58, 34, 58, 'aco0'); g.l('aco2', 3, (-86, -58), (-86, -84), ink=2); [g.l(AZ, 2, *arco(-86, -84, 12 + (t * 40 + j * 22) % 66, -.6, .6, 7)) for j in range(3)]; g.h(46, -70, 76, VD2, .3); V = (120, 246, 150)
    J = dict(h=(46, -122), n=(46, -106), q=(46, -62), a1=(24, -86 - 14 * a), a2=(68, -86 + 14 * a), m1=(12, -70 - 26 * a), m2=(80, -70 + 26 * a), j1=(34, -34), j2=(58, -34), p1=(30 - 6 * a, -4), p2=(64 + 6 * a, -4)); [g.l(V, 4, J[p], J[q_]) for p, q_ in (('h', 'n'), ('n', 'q'), ('n', 'a1'), ('a1', 'm1'), ('n', 'a2'), ('a2', 'm2'), ('q', 'j1'), ('j1', 'p1'), ('q', 'j2'), ('j2', 'p2'))]; g.d(46, -126, 13, V); [g.d(*J[p], 5, 'white') for p in J if p != 'h']
@obj('osso-perna', 140, 210, 'tibia joelho-osso', False, 'crash')
def _(g, t, u, quebra=1):
    """joelho e tíbia levando o tranco do chão"""
    k = max(0, 1 - abs((u * .8) % 1 - .5) * 5); O = (246, 238, 214); g.o(O, (-4, -78, 13, 2, -26, 11), (-10, -20, 12), (12, -20, 12)); g.e(20, -14, 10, 13, O); g.o(O, (-9, 4 + 4 * k, 12), (11, 4 + 4 * k, 12), (0, 16, 10, 0, 62, 9), (0, 68, 13)); g.l(O, 6, (20, 12), (17, 62), ink=2); g.P(O, (-14, 76), (40, 76), (34, 64), (8, 60)); g.l('aco2', 4, (-52, 82), (52, 82), ink=2)
    quebra and u > .7 and (g.l('verm', 3, (-10, 34), (-2, 40), (-6, 46), (10, 50)), g.h(0, 42, 40, 'verm2', .5)); [g.P('verm', (x - 7, 100 - 14 * k), (x + 7, 100 - 14 * k), (x, 88 - 14 * k)) for x in (-26, 0, 26)]
@obj('computador-velho', 180, 160, 'computador terminal computador-antigo', som='click')
def _(g, t, u):
    """terminal antigo de letras verdes conversando sozinho"""
    V = (120, 240, 140); g.P((206, 196, 170), (-84, 0), (84, 0), (72, -24), (-72, -24)); [g.b(-66 + c * 15 + r * 2, -20 + r * 8, 12, 6, (240, 232, 210)) for r in range(2) for c in range(9)]; g.b(-70, -152, 140, 124, (206, 196, 170)); g.b(-58, -142, 116, 88, 'ink'); g.r(-53, -137, 106, 78, (16, 40, 28)); [g.r(-53, -137 + k * 4, 106, 1, (24, 54, 38)) for k in range(20)]
    for k, tx in enumerate(('ESTOU TRISTE', 'POR QUE ESTÁ', 'TRISTE?')): n = int(max(0, u * 11 - k * 11)); n and g.t(tx[:n], -48 + 3 * len(tx[:n]) + 0, -122 + k * 20, V if k else 'white', 1)
    int(t * 3) % 2 and g.r(-48, -72, 7, 9, V); [g.r(28 + k * 9, -44, 6, 3, (150, 140, 118)) for k in range(4)]; g.d(-54, -42, 4, 'verm2'); g.r(-44, -44, 40, 4, (150, 140, 118))
@obj('mae-filha', 210, 170, 'arvore-mae', som='pop')
def _(g, t, u, longe=0):
    """árvore grande e a muda: na sombra murcha; longe (longe=1) cresce no sol"""
    x0 = -52 if longe else -20; g.l('mad', 20, (x0, 0), (x0 + 2, -84), ink=3); g.l('mad', 9, (x0, -66), (x0 - 24, -92), ink=2); g.l('mad', 9, (x0 + 2, -70), (x0 + 28, -96), ink=2); [g.o(VD, (x0 + a, b + 2 * sn(t * 1.6 + a), r)) for a, b, r in ((-34, -104, 25), (34, -106, 25), (0, -126, 30), (-16, -96, 22), (18, -98, 22))]; [g.o(VD2, (x0 + a, b + 2 * sn(t * 1.6 + a), 7), borda=False) for a, b in ((-40, -112), (28, -118), (-4, -140), (14, -108))]
    if longe:
        g.h(72, -128, 40, 'ouro2', .7); g.d(76, -136, 15, 'ouro2'); k = cresce(u, .3, 1.); h = 12 + 44 * k; g.l(VD, 5, (66, 0), (66, -h), ink=2); [g.P(VD2, (66, -h * f), (66 + s * 22, -h * f - 13), (66 + s * 7, -h * f - 1)) for f, s in ((.5, 1), (.6, -1), (1, 1), (1, -1))]; q = (t * .6) % 1; g.d(x0 + 30 + (66 - x0 - 30) * q, -96 - 60 * q + 156 * q * q, 5, (150, 96, 60))
    else: [g.P((46, 60, 70), (30 + a, 0), (74 + a, 0), (64 + a, -4), (38 + a, -4), borda=None) for a in (0,)]; b = 3 * sn(t * 2); g.l((150, 150, 80), 4, (52, 0), (52, -18), (62, -26 + b * .3), ink=2); [g.P((170, 160, 84), (62, -26), (76, -18 + b), (66, -16 + b))]; g.t(':(', 54, -46, 'white', 2)
@obj('carro-corrida', 200, 80, 'carro-de-corrida formula', som='whoosh')
def _(g, t, u):
    """carro de corrida original, com aerofólio e rastro"""
    y = abs(sn(t * 20)); [g.l('white', 2, (-96 - (t * 200 + j * 30) % 40, -14 - j * 14), (-84, -14 - j * 14)) for j in range(4)]; g.b(-84, -58, 8, 38, 'ink'); g.b(-92, -62, 30, 8, 'ouro'); g.P('verm', (-80, -14 - y), (-76, -34 - y), (-30, -40 - y), (-8, -36 - y), (32, -26 - y), (88, -16 - y), (92, -8 - y), (-78, -8 - y)); g.P('white', (-40, -24 - y), (20, -20 - y), (60, -14 - y), (-40, -14 - y), borda=None); g.o('ouro', (-14, -46 - y, 12)); g.b(-10, -50 - y, 12, 7, 'ink'); g.P('ink', (6, -36 - y), (22, -30 - y), (10, -30 - y)); g.t('7', -28, -28 - y, 'ink', 1); g.b(76, -10, 26, 6, 'ouro')
    for x in (-54, 54): g.d(x, -17, 17, 'ink'); g.d(x, -17, 8, 'aco'); a = t * 22; g.l('white', 2, (x, -17), (x + 7 * cs(a), -17 + 7 * sn(a)))
@obj('lua-estica', 210, 160, 'cabo-de-guerra lua-esticada', False, 'rumble')
def _(g, t, u):
    """a Terra puxa mais o lado de cá: a Lua vira ovo e racha"""
    k = min(1, u * .45); g.h(-104, 20, 70, AZ, .4); g.P(MAR_, *arco(-124, 20, 62, -1.35, 1.35, 14), (-104, 80), (-104, -40)); g.P(VD, (-100, -6), (-78, -12), (-70, 10), (-92, 26)); a = 30 + 26 * k + 2 * sn(t * 9) * k; b = 34 - 10 * k; x = 44; g.e(x, 10, a, b, (226, 224, 232)); [g.e(x + p * a, 10 + q * b, r, r * .8, (190, 188, 204), None) for p, q, r in ((-.5, -.3, 6), (.1, .4, 8), (.5, -.2, 5), (-.1, -.5, 4))]
    k > .5 and [g.l('ink', 2, (x + p, 10 - b + 4), (x + p + 5, 4), (x + p - 3, 16), (x + p + 3, 10 + b - 4)) for p in (-22, 4, 24)]; [g.l('verm', 7 if n else 4, (x - a - 6 - n * 4, y), (x - a - 32 - n * 12, y), ink=2) for y, n in ((10, 1),)]; g.P('verm', (x - a - 32 - 12, 0), (x - a - 60 - 0, 10), (x - a - 32 - 12, 20)); g.l('ouro', 3, (x + a - 16, 10 + b + 14), (x + a - 30, 10 + b + 14), ink=1); g.P('ouro', (x + a - 30, 10 + b + 8), (x + a - 40, 10 + b + 14), (x + a - 30, 10 + b + 20)); g.t('FORTE', -44, -16, 'verm2', 1); g.t('FRACO', x + a - 24, 10 + b + 24, 'ouro2', 1)
@obj('chuva-pedra', 210, 190, 'meteoros', som='boom')
def _(g, t, u):
    """pedaços de rocha em chamas caindo"""
    for j in range(9):
        p = (t * .55 + j * .37) % 1; x = -90 + (j * 47) % 190 - 34 * p; y = -196 + 190 * p; r = 6 + j % 3 * 4; g.h(x, y, r * 3, 'laranja', .5); g.P('laranja', (x - r * .8, y - r * .4), (x + r * 1.7, y - r * 4), (x + r * .9, y + r * .3), borda=None); g.P('ouro2', (x - r * .4, y - r * .4), (x + r * 1.1, y - r * 2.6), (x + r * .6, y), borda=None); g.o((140, 128, 134), (x, y, r)); g.f(x - r * .3, y - r * .3, r * .3, (190, 180, 186)); p > .93 and g.h(x, 0, 34, 'ouro2', .8)
