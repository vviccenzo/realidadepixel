"""Catálogo da onda 3 em diante: mesmos lápis e regras de catalogo.py"""
import catalogo2 as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
sn, cs, pi = math.sin, math.cos, math.pi
def arco(cx, cy, r, a0, a1, n=12, ry=None): return [(cx + r * cs(a), cy + (ry or r) * sn(a)) for a in np.linspace(a0, a1, n)]
def cresce(u, a=0., d=.6): return eout(cl((u - a) / d))
AZ, GELO, MAR_ = (110, 190, 240), (206, 236, 248), (52, 120, 190)
# ================= robôs e máquinas =================
@obj('robo-gigante', 170, 200, 'robo-gigante', som='rumble')
def _(g, t, u, torre=0):
    """robô gigante com placas, chifres e olhos acesos; torre=1 mostra a torre de apoio atrás"""
    if torre:
        [g.b(x, -196, 8, 196, 'aco0') for x in (-80, 72)]; [(g.l('verm2', 3, (-76, -190 + k * 32), (76, -168 + k * 32), ink=2), g.l('verm2', 3, (76, -190 + k * 32), (-76, -168 + k * 32), ink=2)) for k in range(6)]; [g.b(-80, -190 + k * 44, 160, 6, 'ouro') for k in range(5)]; g.b(-14, -128, 28, 16, 'ouro2')
    a = 5 * sn(t * 1.6); R1, R2, L1 = (112, 74, 176), (66, 40, 116), (150, 226, 90)
    for s in (-1, 1):
        g.b(s * 20 - 11, -86, 22, 34, R1); g.b(s * 20 - 13, -54, 26, 14, L1); g.b(s * 21 - 14, -42, 28, 34, R1); g.P(R2, (s * 21 - 17, 0), (s * 21 + 17, 0), (s * 21 + 13, -13), (s * 21 - 13, -13)); g.r(s * 21 - 9, -38, 3, 24, L1); g.r(s * 20 - 7, -82, 4, 24, (170, 130, 226))
        y = a * s; g.b(s * 53 - 9, -132 + y, 18, 38, R2); g.b(s * 54 - 12, -96 + y, 24, 34, R1); g.r(s * 54 - 6, -92 + y, 3, 26, L1); g.o(R2, (s * 54, -54 + y, 10)); [g.r(s * 54 - 8 + k * 5, -50 + y, 3, 9, R2) for k in range(4)]; g.P(R1, (s * 34, -154), (s * 72, -164), (s * 70, -134), (s * 36, -128)); g.P(L1, (s * 40, -150), (s * 66, -157), (s * 65, -150), (s * 40, -144))
    g.P(R1, (-36, -154), (36, -154), (30, -112), (18, -94), (-18, -94), (-30, -112)); g.P(L1, (-20, -150), (0, -132), (20, -150), (12, -150), (0, -140), (-12, -150)); g.d(0, -120, 8, 'laranja'); g.f(0, -120, 4 + sn(t * 5), 'ouro2'); g.b(-20, -100, 40, 14, R2); [g.r(-14 + k * 8, -96, 4, 6, 'ouro') for k in range(4)]
    g.P(R1, (-16, -158), (-19, -176), (-10, -190), (10, -190), (19, -176), (16, -158)); g.P(R2, (-14, -164), (14, -164), (6, -154), (-6, -154)); g.P(L1, (-3, -188), (3, -188), (1, -206), (-1, -206)); [g.P(L1, (s * 3, -173), (s * 14, -178), (s * 13, -171), (s * 4, -169)) for s in (-1, 1)]; g.h(0, -174, 20, L1, .4)
@obj('robo-piloto', 170, 160, 'robo-piloto', som='rumble')
def _(g, t, u, carro=0):
    """robô de 4 metros com piloto no peito; carro=1 abaixa e vira carro"""
    k = cresce(u, .5, 1.2) * carro; y = -40 + 26 * k; w = 26 + 18 * k; C1, C2 = (236, 240, 246), (60, 110, 200); a = 6 * sn(t * 2) * (1 - k)
    for s in (-1, 1):
        g.l(C2, 13, (s * 16, y - 14), (s * (w + 4), y + 10 - 8 * k), (s * (w + 14 * k), -10), ink=3); g.P(C1, (s * w - 16, 0), (s * w + 16, 0), (s * w + 11, -14), (s * w - 11, -14)); g.d(s * w, -4, 7, 'ink'); g.f(s * w, -4, 3, 'aco')
        g.b(s * 44 - 12, y - 86 + a * s, 24, 22, C2); g.l(C1, 12, (s * 46, y - 64 + a * s), (s * (54 + 6 * k), y - 34 + a * s), ink=3); g.d(s * (55 + 6 * k), y - 26 + a * s, 9, C2); [g.l('ink', 3, (s * (55 + 6 * k) + q, y - 22 + a * s), (s * (55 + 6 * k) + q * 1.4, y - 12 + a * s)) for q in (-6, 0, 6)]
    g.P(C1, (-34, y - 88), (34, y - 88), (30, y - 24), (16, y - 10), (-16, y - 10), (-30, y - 24)); g.b(-24, y - 76, 48, 42, 'ink'); g.o('laranja', (0, y - 42, 9)); g.o('sk2', (0, y - 58, 9)); g.P('verm', (-10, y - 62), (0, y - 72), (10, y - 62)); [g.z(q, y - 58, 3, 0) for q in (-4, 4)]; g.l('ouro2', 3, (-22, y - 40), (22, y - 40)); [g.f(-18 + j * 12, y - 34, 2, ('verde', 'verm2', 'ouro2', 'azul2')[(j + int(t * 4)) % 4]) for j in range(4)]
    g.l('white', 2, (-20, y - 72), (-10, y - 60)); g.b(-12, y - 106, 24, 17, C2); g.r(-9, y - 100, 18, 5, 'verde'); g.l('ink', 2, (8, y - 106), (12, y - 118)); g.f(12, y - 119, 3, 'verm2'); g.b(-22, y - 24, 44, 8, 'ouro')
@obj('dinheiro', 160, 130, 'dolares dinheiro milhao milhoes', som='pop')
def _(g, t, u):
    """montanha de maços de notas"""
    n = int(min(15, 2 + u * 12)); V1, V2 = (104, 176, 110), (70, 130, 84)
    for i, (x, y) in enumerate([(-52 + k * 26 + 13 * r, -20 * r) for r, c in ((0, 5), (1, 4), (2, 3), (3, 2), (4, 1)) for k in range(c)][:n]): g.b(x - 14, y - 20, 28, 19, V1); g.r(x - 11, y - 17, 22, 2, (190, 230, 180)); g.b(x - 5, y - 20, 10, 19, 'ouro2'); g.d(x, y - 10, 4, V2)
    [g.P(V1, *[(px + 12 * cs(a + q), py + 7 * sn(a * 1.7 + q)) for q in (.4, 2.7, 3.5, 5.9)]) for j in range(4) for a in (t * 2 + j * 2,) for px, py in ((-60 + j * 42, -128 + (t * 26 + j * 31) % 100),)]
@obj('balanco', 150, 160, 'balanco', som='whoosh')
def _(g, t, u):
    """criança? não: boneco no balanço, cada empurrão na hora certa vai mais alto"""
    A = min(.95, .15 + u * .22); a = A * sn(t * 3); [g.l('mad', 7, (s * 56, 0), (s * 40, -150), ink=3) for s in (-1, 1)]; [g.l('mad2', 7, (s * 28, 0), (s * 40, -150), ink=3) for s in (-1, 1)]; g.l('mad', 8, (-48, -150), (48, -150), ink=3); x, y = 104 * sn(a), -146 + 104 * cs(a); [g.l('aco2', 2, (s * 7, -146), (x + s * 9, y), ink=1) for s in (-1, 1)]; g.l('verm', 5, (x - 14, y), (x + 14, y), ink=2); g.o('azul2', (x, y - 14, 10)); g.o('sk2', (x + 3, y - 32, 10)); g.l('ink', 3, (x + 4, y - 5), (x + 16 + 10 * a, y + 8 - 10 * a)); g.z(x + 7, y - 33, 3, 0); g.P('ink', (x - 7, y - 36), (x + 4, y - 45), (x + 11, y - 38))
@obj('helice', 110, 110, 'helicezinha', False, 'whoosh')
def _(g, t, u):
    """hélice amarela com ventosa"""
    a = t * 24; w = 46 * cs(a); g.h(0, -26, 46, 'ouro2', .25); g.e(0, -26, 50, 9, (250, 232, 150), None); g.P('ouro', (0, -30), (w, -34), (w, -20), (0, -24)); g.P('ouro2', (0, -30), (-w, -32), (-w, -18), (0, -24)); g.l('aco2', 6, (0, -26), (0, 14), ink=3); g.d(0, -27, 7, 'verm'); g.f(-2, -29, 2, 'white'); g.P('ouro', (-26, 32), (-16, 14), (16, 14), (26, 32)); g.e(0, 33, 27, 6, 'ouro2'); g.l('white', 2, (-16, 26), (-10, 18)); [g.l('white', 2, (s * 44, 0 + 8 * k + (t * 40) % 8), (s * 44, 5 + 8 * k + (t * 40) % 8)) for s in (-1, 1) for k in range(4)]
@obj('helicopedal', 220, 130, 'helicoptero-pedal', False, 'whoosh')
def _(g, t, u):
    """quadricóptero humano: quatro hélices enormes, treliça de cordas e ciclista no centro"""
    y = 3 * sn(t * 1.5); g.l('aco2', 3, (-76, 4 + y), (76, 4 + y), ink=2); g.l('aco2', 3, (-50, -26 + y), (50, 34 + y), ink=2); g.l('aco2', 3, (50, -26 + y), (-50, 34 + y), ink=2)
    for i, (x, yy_) in enumerate(((-66, -24), (66, -24), (-72, 34), (72, 34))):
        a = t * 2.6 * (1 if i % 2 else -1) + i; g.e(x, yy_ + y, 40, 13, (150, 200, 236), None); [g.P((250, 236, 214), (x, yy_ - 2 + y), (x + q * 40 * cs(a) , yy_ - 4 + q * 13 * sn(a) + y), (x + q * 40 * cs(a + .22), yy_ + 3 + q * 13 * sn(a + .22) + y), (x, yy_ + 3 + y)) for q in (-1, 1)]; g.d(x, yy_ + y, 5, 'verm'); g.l((210, 220, 236), 1, (x, yy_ + y), (0, 10 + y))
    [g.l('white', 1, (s * 4, -14 + y), (s * 70, 30 + y)) for s in (-1, 1)]; w = sn(t * 6); g.d(8, 40 + y, 8, 'aco'); g.o('laranja', (-2, 8 + y, 8, -6, 22 + y, 7)); g.o('sk2', (0, -6 + y, 8)); g.P('azul', (-8, -8 + y), (0, -18 + y), (9, -8 + y)); g.l('sk2', 4, (0, 10 + y), (15, 16 + y), ink=2); g.l('ink', 5, (-5, 26 + y), (10, 32 + 5 * w + y), (8 + 6 * cs(t * 6), 40 + 6 * w + y)); g.l('verm2', 3, (-14, 30 + y), (22, 20 + y), ink=1)
@obj('helicoptero', 190, 110, 'helicoptero', False, 'whoosh')
def _(g, t, u):
    y = 3 * sn(t * 2); a = 84 * cs(t * 20); g.o('verm', (36, -2 + y, 7, 84, -10 + y, 4)); g.P('verm', (80, -8 + y), (94, -32 + y), (88, -34 + y), (74, -10 + y)); b = t * 24; g.l('aco2', 3, (90 - 14 * cs(b), -18 - 14 * sn(b) + y), (90 + 14 * cs(b), -18 + 14 * sn(b) + y), ink=2); g.h(90, -18 + y, 20, 'ouro2', .5); g.o('verm', (-20, 6 + y, 26, 20, 4 + y, 22)); g.P('ceu2', (-46, 8 + y), (-38, -12 + y), (-18, -18 + y), (-14, 8 + y)); g.l('white', 2, (-38, 2 + y), (-30, -10 + y)); g.b(-6, -12 + y, 22, 22, 'ceu2'); g.r(-44, 14 + y, 80, 4, 'branco'); [g.l('ink', 3, (x, 28 + y), (x - 3, 38 + y)) for x in (-20, 16)]; g.l('aco', 4, (-46, 38 + y), (36, 38 + y), ink=2); g.l('aco0', 5, (0, -18 + y), (0, -32 + y), ink=2); g.e(0, -34 + y, 86, 7, (200, 214, 232), None); g.l('ink', 4, (-a, -34 + y), (a, -34 + y))
@obj('porta-magica', 100, 180, 'porta-magica', som='holo')
def _(g, t, u):
    """porta cor-de-rosa solta no ar, abrindo para uma praia"""
    k = cresce(u, .2, .7); g.h(0, -86, 90, 'rosa2', .35); g.b(-44, -172, 88, 172, 'rosa'); g.r(-34, -162, 68, 158, (120, 200, 246)); g.f(16, -138, 9, 'ouro2'); g.P('nuv', (-28, -120), (-20, -130), (-8, -128), (0, -120), borda=None); g.r(-34, -74, 68, 26, MAR_); [g.l('white', 1, (-30 + j * 18 + 4 * sn(t * 2 + j), -66 + j % 2 * 8), (-20 + j * 18 + 4 * sn(t * 2 + j), -66 + j % 2 * 8)) for j in range(4)]; g.r(-34, -48, 68, 44, (244, 214, 146)); g.l('mad', 4, (18, -46), (14, -92), ink=1); [g.l((70, 160, 90), 4, (14, -92), (14 + 18 * cs(a), -92 + 10 * sn(a) + 5)) for a in (3.4, 4.2, 5.2, 6., .3)]
    w = 68 * (1 - .75 * k); q = 12 * k; P_ = lambda a, b: (-34 + a * w, b + q * a * (1 if b > -90 else -1)); g.P('rosa', P_(0, -164), P_(1, -164), P_(1, -2), P_(0, -2)); [g.P('rosa2', P_(.18, a), P_(.82, a), P_(.82, b), P_(.18, b)) for a, b in ((-150, -96), (-80, -20))]; g.f(*P_(.86, -84), 4, 'ouro2'); [g.f(60 * cs(t + j * 1.05), -86 + 92 * sn(t + j * 1.05), 1 + (int(t * 6) + j) % 3, 'white') for j in range(6)]
@obj('satelite', 190, 100, 'satelite', False, 'holo')
def _(g, t, u):
    y = 3 * sn(t * 1.4); [(g.P('azul', (s * 26, -20 + y), (s * 90, -26 + y), (s * 90, 14 + y), (s * 26, 20 + y)), [g.l('azul2', 1, (s * (36 + k * 13), -22 + y), (s * (36 + k * 13), 18 + y)) for k in range(5)], g.l('azul2', 1, (s * 27, y), (s * 90, -6 + y))) for s in (-1, 1)]; g.b(-26, -26 + y, 52, 50, 'ouro'); [g.l('ouro2', 1, (-22, -20 + k * 10 + y), (22, -14 + k * 9 + y)) for k in range(5)]; g.e(0, 34 + y, 22, 9, 'aco2'); g.l('ink', 2, (0, 34 + y), (0, 48 + y)); g.f(0, 50 + y, 3, 'verm2'); g.b(-12, -40 + y, 24, 14, 'aco'); [g.h(0, 50 + y, 12 + 14 * ((t + k * .5) % 1), 'verm2', .25) for k in range(2)]
@obj('sonda', 190, 130, 'sonda', False, 'holo')
def _(g, t, u, parker=0):
    """sonda espacial com antena e hastes; parker=1 usa escudo de calor branco"""
    y = 3 * sn(t * 1.3)
    if parker: g.h(-50, y, 60, 'laranja', .6); g.e(-34, y, 13, 46, 'branco'); g.e(-28, y, 9, 40, 'aco0'); g.b(-22, -20 + y, 54, 40, 'ouro'); [g.r(-16 + k * 12, -16 + y, 2, 32, 'ouro2') for k in range(4)]; [g.P('azul', (6, s * 22 + y), (40, s * 46 + y), (52, s * 40 + y), (24, s * 20 + y)) for s in (-1, 1)]; g.l('aco2', 3, (32, y), (84, y), ink=2); g.d(84, y, 5, 'verm2'); [g.l('ouro2', 2, (-60 - k * 9, -40 + k * 27 + y), (-88 - (t * 60 + k * 9) % 14, -46 + k * 30 + y)) for k in range(4)]; return
    g.l('aco2', 3, (20, 10 + y), (92, 40 + y), ink=2); g.l('aco2', 3, (-20, 10 + y), (-90, 30 + y), ink=2); [g.b(-88 + k * 14, 20 + y - k, 11, 15, 'ink') for k in range(3)]; g.d(92, 40 + y, 6, 'ouro'); g.l('aco2', 2, (10, 14 + y), (60, -40 + y), ink=1); g.P('ouro', (-24, 4 + y), (24, 4 + y), (30, 18 + y), (22, 32 + y), (-22, 32 + y), (-30, 18 + y)); g.d(0, 18 + y, 9, 'ouro2'); g.l('ink', 1, (-6, 18 + y), (6, 18 + y)); g.e(0, -18 + y, 50, 22, 'branco'); g.e(0, -14 + y, 38, 14, (216, 224, 238), None); g.l('aco', 3, (-20, -12 + y), (0, -44 + y), (20, -12 + y), ink=1); g.d(0, -45 + y, 5, 'verm2'); g.l('white', 2, (-40, -24 + y), (-26, -34 + y))
@obj('pote-areia', 120, 130, 'areia', som='pop')
def _(g, t, u):
    """ampulheta? não: balde de vidro derramando areia sem fim"""
    A = (240, 206, 130); g.P(A, (-60, 0), (-30, -26), (6, -40), (40, -22), (62, 0)); [g.f(-50 + (j * 37) % 100, -4 - (j * 13) % 18, 1.5, (206, 160, 90)) for j in range(16)]; g.P((190, 224, 240), (-46, -124), (10, -128), (18, -66), (-36, -62)); g.P(A, (-42, -96), (14, -100), (17, -68), (-35, -65)); [g.f(10 + 5 * sn(j * 3), -64 + 44 * ((t * 1.6 + j / 9) % 1), 2, A) for j in range(9)]; g.l('white', 2, (-38, -116), (-32, -76)); g.t('...', 40, -92, 'white', 3)
@obj('eco', 200, 130, 'eco', False, 'boop')
def _(g, t, u, longe=0):
    """cabeça de perfil estala a língua; ondas vão, batem num objeto e voltam"""
    g.o('sk2', (-74, -10, 24)); g.P('ink', (-100, -18), (-88, -40), (-62, -38), (-54, -26)); g.P('sk2', (-54, -14), (-42, -4), (-54, 0)); g.b(-70, -20, 22, 8, 'ink'); g.o('verm2', (-52, 8, 5)); g.o('azul2', (-80, 36, 22)); g.d(-80, -8, 6, 'sk2'); X = 78 if longe else 46
    if longe: g.b(X - 8, -56, 26, 110, 'tij'); [g.r(X - 6 + (k % 2) * 8, -52 + k * 13, 9, 2, (120, 60, 50)) for k in range(8)]
    else: g.o((92, 160, 84), (X + 4, 6, 22, X + 18, -14, 20)); g.b(X + 4, 26, 9, 28, 'mad')
    T = 1.5 if longe else .9; q = (t % T) / T
    for k in range(3):
        a = cl(q * 2 - k * .1); a < 1 and a > 0 and g.l('ouro2', 3, *arco(-52, 2, 8 + (X - 4 + 46) * a, -.6, .6, 9)); b = cl(q * 2 - 1 - k * .1); 0 < b < 1 and g.l((130, 230, 255), 3, *arco(X, 0, 4 + (X + 40) * b, pi - .5, pi + .5, 9))
@obj('golfinho', 190, 90, 'golfinho boto', False, 'bolha')
def _(g, t, u):
    y = 6 * sn(t * 2.2); a = 6 * sn(t * 4); C1, C2 = (96, 136, 184), (214, 228, 240); g.o(C1, (56, 4 + y, 10, 78, 6 + y + a, 5)); g.P(C1, (72, 4 + y + a), (96, -14 + y + a), (90, 6 + y + a), (98, 22 + y + a)); g.P(C1, (4, -18 + y), (26, -40 + y), (26, -12 + y)); g.o(C1, (-46, 0 + y, 20, 6, -4 + y, 23), (6, -4 + y, 23, 58, 4 + y, 10)); g.o(C2, (-38, 9 + y, 11, 18, 10 + y, 11), borda=False); g.o(C1, (-60, 4 + y, 8, -84, 7 + y, 5)); g.l('ink', 1, (-86, 8 + y), (-58, 9 + y)); g.P(C1, (-16, 14 + y), (4, 38 + y), (4, 14 + y)); g.z(-46, -4 + y, 5, -.3); g.l('white', 2, (-30, -15 + y), (0, -20 + y)); [g.l((170, 236, 255), 2, *arco(-86, 4 + y, 8 + 9 * k + (t * 24) % 9, 2.6, 3.7, 7)) for k in range(3)]
# ================= bichos e plantas =================
@obj('lua-cheia', 130, 130, 'lua-cheia', False, 'holo')
def _(g, t, u): g.h(0, 0, 84 + 3 * sn(t * 2), (255, 240, 200), .5); g.d(0, 0, 56, (246, 236, 204)); [(g.f(x, y, r, (222, 206, 168)), g.f(x + 1.5, y + 1.5, r * .7, (232, 218, 184))) for x, y, r in ((-20, -20, 14), (18, 8, 18), (-14, 26, 9), (26, -28, 8), (-38, 6, 7), (4, -40, 5), (36, 30, 5))]; g.l('white', 3, *arco(0, 0, 49, 3.5, 4.6)); [g.f(66 * cs(j * 2.1), 60 * sn(j * 2.1), 1 + (int(t * 3) + j) % 2, 'white') for j in range(9)]
@obj('rosto-peludo', 130, 150, 'peludo hipertricose', False, 'holo')
def _(g, t, u):
    """rosto de gente coberto de pelo comprido, gola de nobre"""
    M, M2 = (150, 98, 58), (196, 140, 88); g.P('branco', (-58, 74), (-46, 48), (46, 48), (58, 74)); [g.d(-48 + k * 16, 56 + 3 * (k % 2), 9, 'white') for k in range(7)]; g.o(M, (0, -6, 48, 0, 16, 44)); [g.P(M if k % 2 else M2, (54 * cs(a) * .8, 5 + 58 * sn(a) * .8), (54 * cs(a + .22) * .8, 5 + 58 * sn(a + .22) * .8), (66 * cs(a + .12), 8 + (66 + 3 * sn(t * 2 + k)) * sn(a + .12))) for k, a in enumerate(np.linspace(-.3, pi + .1, 17))]
    g.e(0, -2, 33, 22, 'sk2', None); g.e(0, 16, 20, 9, 'sk2', None)
    [g.l(M2, 2, (x, y), (x * 1.18 + 2 * sn(t * 2 + x), y + 17)) for x, y in ((-34, -30), (-20, -40), (-6, -44), (8, -44), (22, -39), (35, -28), (-38, -8), (38, -8), (-32, 14), (32, 14), (-20, 28), (20, 28), (-7, 36), (8, 36), (-26, -2), (26, -2))]; [g.z(s * 17, -10, 9, 0) for s in (-1, 1)]; [g.l((100, 62, 38), 4, (s * 28, -24), (s * 9, -23)) for s in (-1, 1)]; g.o('sk2', (0, 6, 8)); g.l((90, 44, 40), 3, *arco(0, 16, 12, .4, 2.75, 7, 8))
@obj('lobo', 150, 130, 'lobo', som='tremor')
def _(g, t, u):
    C1, C2 = (120, 116, 132), (214, 210, 214); b = 2 * sn(t * 2.4); a = 6 * sn(t * 3); g.o(C1, (52, -46, 9, 70, -66 + a, 8), (70, -66 + a, 8, 74, -84 + a, 4)); [g.l(C1, 11, (x, -40), (x + 2, -4), ink=3) for x in (-30, -14, 34, 48)]; [g.o(C1, (x - 2, -4, 6)) for x in (-30, -14, 34, 48)]; g.o(C1, (-22, -56 + b, 23, 42, -50 + b, 19)); g.o(C2, (-28, -42 + b, 13, 0, -38 + b, 11), borda=False); [g.P(C1, (-26 + k * 10, -76 + b), (-20 + k * 10, -86 + b), (-14 + k * 10, -74 + b)) for k in range(5)]; g.o(C1, (-46, -86 + b, 20)); [g.P(C1, (-58 + k, -100 + b), (-56 + k, -124 + b), (-44 + k, -104 + b)) for k in (0, 16)]; g.o(C2, (-62, -78 + b, 9, -74, -76 + b, 6)); g.f(-79, -79 + b, 4, 'ink'); g.l('ink', 2, (-76, -70 + b), (-56, -68 + b)); [g.P('white', (-72 + k * 6, -70 + b), (-69 + k * 6, -63 + b), (-67 + k * 6, -70 + b), borda=None) for k in range(3)]; g.f(-52, -90 + b, 4, 'ouro2'); g.f(-53, -90 + b, 2, 'ink'); g.l('ink', 2, (-60, -97 + b), (-46, -95 + b))
@obj('ave-fogo', 210, 170, 'fenix', False, 'explosion')
def _(g, t, u):
    """ave de fogo: asas de labareda em camadas, cauda e brasas"""
    f = 12 * sn(t * 4); g.h(0, 0, 100, 'laranja', .5)
    for s in (-1, 1):
        for i, (c, k) in enumerate((('verm', 1.), ('laranja', .82), ('ouro2', .58))): g.P(c, (s * 8, -8), *[p for j in range(6) for p in ((s * (22 + j * 15) * k, (-46 - j * 5 - f * j / 5) * k - 6), (s * (20 + j * 15) * k, (4 - j * 5 - f * j / 5) * k + (10 + 5 * sn(t * 9 + j)) ))], (s * 98 * k, (-66 - f) * k), (s * 40 * k, 24), (s * 8, 26), borda='ink' if i == 0 else None)
    [g.P(c, (-w, 28), (w, 28), (x + 5 * sn(t * 5 + x), 82), borda='ink' if c == 'verm' else None) for x, w, c in ((-22, 14, 'verm'), (22, 14, 'verm'), (0, 13, 'laranja'), (0, 7, 'ouro2'))]; g.o('laranja', (0, -14, 14, 0, 22, 15)); g.o('ouro2', (0, 4, 8, 0, 20, 8), borda=False); g.o('laranja', (0, -38, 13)); [g.P(c, (-6 + k * 5, -48), (k * 5 - 2 + 3 * sn(t * 8 + k), -70 + abs(k) * 4), (k * 5, -48), borda=None) for k, c in ((-1, 'verm'), (0, 'ouro2'), (1, 'laranja'))]; g.P('ouro', (-4, -36), (0, -25), (4, -36)); [g.z(q, -41, 4, 0) for q in (-6, 6)]; [g.f(-80 + (j * 41) % 160, 80 - 150 * ((t * .6 + j / 12) % 1), 2, ('ouro2', 'laranja')[j % 2]) for j in range(12)]
@obj('agua-viva', 120, 150, 'agua-viva', False, 'bolha')
def _(g, t, u):
    """água-viva transparente com miolo vermelho e tentáculos"""
    k = 1 + .09 * sn(t * 3); y = 6 * sn(t * 1.5); g.h(0, -20 + y, 70, (170, 220, 255), .45); [g.l((214, 236, 252), 2, *[(-40 + j * 8 + 5 * sn(t * 3 + q * .8 + j), 2 + y + q * 11) for q in range(7)]) for j in range(11)]; g.P((160, 206, 240), *[(44 * k * cs(a), 0 + y + 50 / k * sn(a)) for a in np.linspace(pi, 2 * pi, 16)], (36 * k, 8 + y), (18, 3 + y), (0, 9 + y), (-18, 3 + y), (-36 * k, 8 + y)); g.P((206, 234, 250), *[(34 * k * cs(a), -4 + y + 38 / k * sn(a)) for a in np.linspace(pi, 2 * pi, 12)], borda=None); g.o('verm2', (0, -18 + y, 12, 0, -8 + y, 9)); [g.o('laranja', (s * 9, -12 + y, 5)) for s in (-1, 1)]; g.l('white', 3, *arco(0, y, 36, 3.6, 4.3, 6, 40)); [g.f(-40 + j * 8, 4 + y, 2, 'ouro2') for j in range(11)]
@obj('polipo', 120, 130, 'polipo', som='bolha')
def _(g, t, u):
    """fase de bebê: colônia de pólipos grudada na pedra"""
    k = cresce(u, 0, .8); g.o('pedra', (-34, -8, 14, 34, -8, 15)); [g.f(-30 + j * 14, -14, 2, (90, 90, 110)) for j in range(5)]
    for x, h in ((-34, 52), (0, 86), (32, 60)):
        q = 5 * sn(t * 2 + x); g.l((236, 170, 190), 7, (x, -16), (x + q * .5, -16 - h * k * .5), (x + q, -16 - h * k), ink=3); g.o('rosa', (x + q, -20 - h * k, 9)); [g.l('rosa2', 2, (x + q, -24 - h * k), (x + q + 17 * cs(a), -28 - h * k + 15 * sn(a) + 2 * sn(t * 4 + a))) for a in np.linspace(pi + .2, 2 * pi - .2, 7)]
@obj('borboleta', 160, 130, 'borboleta', False, 'whoosh')
def _(g, t, u):
    w = .55 + .45 * abs(sn(t * 5))
    for s in (-1, 1): g.P('laranja', (s * 4, -6), (s * 40 * w, -56), (s * 74 * w, -48), (s * 66 * w, -8), (s * 20 * w, 6)); g.P('ouro', (s * 4, 2), (s * 50 * w, 8), (s * 52 * w, 38), (s * 26 * w, 50), (s * 4, 18)); [g.f(s * x * w, y, r, c) for x, y, r, c in ((52, -34, 8, 'ink'), (52, -34, 4, 'azul2'), (34, 26, 6, 'ink'), (34, 26, 3, 'white'), (62, -14, 3, 'white'), (64, -42, 3, 'white'))]; g.l('ink', 2, (0, -24), (s * 14, -50)); g.f(s * 14, -51, 3, 'ink')
    g.o('mad', (0, -20, 6, 0, 28, 5)); g.o('mad2', (0, -26, 8)); [g.z(q, -27, 3, 0) for q in (-4, 4)]
@obj('pecas-lego', 180, 130, 'lego', som='bounce')
def _(g, t, u):
    """castelo de blocos se desmonta e vira carro"""
    k = cresce(u, .7, 1.1); C_ = ('verm', 'azul2', 'ouro', 'verde'); A = [(-44, 0), (-14, 0), (16, 0), (46, 0), (-44, -18), (46, -18), (-44, -36), (46, -36), (0, -18), (0, -36)]; B = [(-60, -14), (-30, -14), (0, -14), (30, -14), (58, -14), (-30, -32), (0, -32), (28, -32), (-14, -50), (14, -50)]
    for i, (a, b) in enumerate(zip(A, B)): x = a[0] + (b[0] - a[0]) * k; y = a[1] + (b[1] - a[1]) * k - 46 * sn(pi * k) * (1 + i % 3) / 3; g.b(x - 14, y - 18, 28, 17, C_[i % 4]); [g.b(x + q, y - 23, 8, 6, C_[i % 4]) for q in (-10, 2)]
    k > .7 and [(g.d(x, -9, 11, 'ink'), g.f(x, -9, 4, 'aco2')) for x in (-42, 40)]; k < .3 and (g.l('ink', 2, (46, -60), (46, -84)), g.P('verm2', (46, -84), (64, -78), (46, -72)))
@obj('pinha', 130, 150, 'pinha', False, 'crack')
def _(g, t, u, abre=0):
    """pinha lacrada com resina; abre=1: escamas abrem e sementes voam"""
    k = cresce(u, .5, .9) * abre; abre and g.h(0, 30, 70, 'laranja', .5); g.l('mad2', 7, (0, -74), (0, -52), ink=3)
    for r in range(8):
        y = -48 + r * 14; W = (22, 33, 40, 43, 41, 36, 27, 14)[r]
        for j in range(-2, 3): x = j * W / 2.4; g.P('mad' if (r + j) % 2 else 'marr2', (x - 11, y - 6), (x + 11, y - 6), (x + 7 + j * 5 * k, y + 13 + 4 * k), (x + j * 9 * k, y + 19 + 5 * k), (x - 7 + j * 5 * k, y + 13 + 4 * k))
    k < .9 and [g.o('ouro2', (x, y + 14 * k, 5 * (1 - k) + 1)) for x, y in ((-22, -16), (12, -30), (26, 8), (-10, 20), (6, 46))]
    k > .3 and [(g.P((226, 190, 120), (x, y), (x + 14 * cs(t * 5 + j), y - 6), (x + 6, y + 5)), g.f(x, y, 3, 'mad0')) for j in range(6) for x, y in (((-1) ** j * (40 + 5 * j) + 6 * sn(t * 3 + j), -40 + 100 * ((t * .35 + j / 6) % 1)),)]
@obj('arvore-brota', 200, 130, 'mudas brotos', som='pop')
def _(g, t, u):
    """tocos queimados e mudas novas crescendo no meio"""
    [(g.b(x - 7, -h, 14, h, 'ink'), g.l((90, 70, 70), 2, (x - 2, -h + 6), (x - 2, -4)), g.P('ink', (x - 7, -h), (x - 2, -h - 12), (x + 2, -h - 3), (x + 7, -h - 9), (x + 7, -h))) for x, h in ((-78, 60), (4, 84), (80, 50))]; [g.f(-90 + (j * 31) % 180, -2 - j % 3, 3, (110, 106, 116)) for j in range(16)]
    for j, x in enumerate((-52, -28, 32, 56)):
        k = mola(cl((u - .3 - j * .3) / .7)) if u > .3 + j * .3 else 0; k > .05 and (g.l('verde', 4, (x, 0), (x + 2 * sn(t * 2 + j), -34 * k), ink=2), [g.P((110, 200, 90), (x, -y * k), (x + s * 18 * k, (-y - 11) * k), (x + s * 7 * k, (-y + 5) * k)) for y in (16, 30) for s in (-1, 1)])
@obj('pedra-magica', 130, 130, 'pedra-filosofal', False, 'holo')
def _(g, t, u):
    """pedra vermelha lapidada, brilhando"""
    g.h(0, 0, 80 + 5 * sn(t * 3), 'verm2', .6); P_ = [(-40, -6), (-22, -42), (20, -46), (46, -10), (30, 34), (-14, 44), (-38, 24)]; g.P('verm', *P_); C_ = ((255, 120, 130), (240, 70, 90), (200, 30, 60), (150, 16, 44), (176, 22, 52), (226, 50, 80), (255, 150, 160)); [g.P(C_[k], P_[k], P_[(k + 1) % 7], (4, -4), borda=None) for k in range(7)]; [g.l((110, 10, 30), 1, p, (4, -4)) for p in P_]; g.P((255, 190, 196), (-22, -34), (4, -38), (2, -22), (-16, -18), borda=None); [g.l('ouro2', 3, (62 * cs(a), 62 * sn(a)), (74 * cs(a), 74 * sn(a))) for a in np.linspace(0, 2 * pi, 9)[:8] + t * .5]; [g.f(-50 + (j * 37) % 100, -50 + (j * 53) % 100, (int(t * 6) + j) % 3, 'white') for j in range(8)]
@obj('torre-paris', 130, 180, 'eiffel', som='holo')
def _(g, t, u):
    M = (150, 110, 84); [g.P(M, (s * 60, 0), (s * 40, 0), (s * 22, -52), (s * 9, -110), (s * 2, -164), (s * 5, -164), (s * 14, -110), (s * 32, -52)) for s in (-1, 1)]; g.P(M, *arco(0, 0, 38, pi, 2 * pi, 12, 34), (42, -30), (-42, -30)); [g.b(-w, y, 2 * w, 7, M) for w, y in ((36, -56), (18, -112), (6, -166))]; [(g.l((206, 164, 130), 1, (-w0, y0), (w1, y1)), g.l((206, 164, 130), 1, (w0, y0), (-w1, y1))) for w0, y0, w1, y1 in ((28, -58, 22, -74), (22, -74, 17, -90), (17, -90, 13, -106), (10, -114, 7, -132), (7, -132, 5, -148), (5, -148, 3, -162))]; g.l('ink', 2, (0, -166), (0, -184)); g.P('verm2', (0, -184), (14 + 2 * sn(t * 6), -180), (0, -175)); [g.f((-1) ** j * (4 + (j * 13) % 26), -20 - (j * 29) % 130, (int(t * 5) + j) % 3, 'ouro2') for j in range(10)]
# ================= mar e água =================
@obj('mar-aberto', 230, 180, 'mar-aberto', som='wave')
def _(g, t, u):
    """duas muralhas de água e um caminho seco no meio, com peixes nas paredes"""
    k = cresce(u, .1, 1.2); A = (236, 204, 140); g.P(A, (-16 - 50 * k, 0), (16 + 50 * k, 0), (8 + 8 * k, -84), (-8 - 8 * k, -84), borda=None); [g.f(-30 + (j * 23) % 60, -4 - (j * 17) % 50, 2, (206, 166, 104)) for j in range(12)]
    for s in (-1, 1):
        I = s * (16 + 50 * k); J_ = s * (8 + 9 * k); g.P(MAR_, (s * 118, 0), (I, 0), (J_, -84), (J_ + s * 6, -118 - 6 * k), (s * 50, -150), (s * 118, -168)); [g.l((96, 170, 226), 3, *[(I + (J_ - I) * q + s * (10 + j * 15), -84 * q - 10 * j * q + 4 * sn(t * 3 + q * 6 + j)) for q in np.linspace(0, 1, 8)]) for j in range(5)]; [g.d(s * (14 + 9 * k + j * 13), -118 - j * 7 - 6 * k + 3 * sn(t * 4 + j), 9, 'white', None) for j in range(8)]; [g.f(s * (20 + 9 * k + j * 13), -110 - j * 7 + 3 * sn(t * 4 + j), 6, (190, 226, 246)) for j in range(8)]
        x, y = s * (84 + 8 * sn(t)), -56 + 6 * sn(t * 2); g.o('laranja', (x, y, 7, x + s * 7, y, 5)); g.P('laranja', (x + s * 10, y), (x + s * 20, y - 8), (x + s * 20, y + 8)); g.f(x - s * 4, y - 2, 2, 'ink')
@obj('copo-sopra', 180, 100, 'sopra soprar', False, 'whoosh')
def _(g, t, u):
    """boca soprando um prato: a água amontoa do outro lado"""
    k = cresce(u, .5, .9); g.o('sk2', (-78, -10, 24)); g.P('ink', (-104, -18), (-90, -40), (-66, -38), (-58, -26)); g.o('verm2', (-55, -4, 5)); g.f(-54, -4, 2, 'ink'); g.z(-66, -18, 4, .3); [g.l('white', 3, (-44 + q * 60, -16 + j * 10), (-34 + q * 60, -14 + j * 10)) for j in range(4) for q in ((t * 1.8 + j * .27) % 1,)]; g.P((226, 232, 244), (-40, 20), (92, 20), (76, 40), (-24, 40)); g.P(MAR_, (-34 + 60 * k, 20), (20, 20 - 4 * k), (60, 20 - 14 * k), (86, 20 - 24 * k + 2 * sn(t * 9)), (86, 24), (-30 + 58 * k, 24)); g.l('white', 2, (40, 18 - 10 * k), (80, 18 - 21 * k)); g.r(-34, 21, 120, 3, 'branco')
@obj('curva-rio', 180, 150, 'curva', som='wave')
def _(g, t, u):
    """mapa: rio em curva encontra a lagoa; o vento empurra para os dois lados"""
    k = cresce(u, .8, 1.); quadro_(g.i, g.x - 86 * g.s, g.y - 146 * g.s, 172 * g.s, 140 * g.s); g.P((236, 206, 146), (-80, -140), (80, -140), (80, -12), (-80, -12), borda=None); g.l(MAR_, 24, (-76, -112), (-34, -104), (-10, -78)); g.l(MAR_, 24, (10, -78) if k < .1 else (6 + 14 * k, -72), (34, -52), (76, -44)); k < .9 and g.l(MAR_, int(24 * (1 - k)) + 1, (-12, -80), (18, -66)); [g.l((110, 190, 236), 2, (x, y), (x + 14, y + 2)) for x, y in ((-68, -114), (-48, -106), (44, -50), (58, -44))]; [(g.l('white', 4, (60 - q * 40 + j * 6, -128 + j * 16 + q * 24), (48 - q * 40 + j * 6, -120 + j * 16 + q * 24), ink=1)) for j in range(3) for q in ((t * .9 + j * .3) % 1,)]; k > .5 and (g.l('verm', 3, (4, -112), (4, -40)), g.P('verm', (-4, -42), (12, -42), (4, -28)))
@obj('barco-seco', 170, 110, 'barco', som='creak')
def _(g, t, u):
    """barquinho encalhado na lama seca"""
    L = (150, 112, 84); g.P(L, (-84, 0), (-70, -10), (66, -10), (84, 0)); [g.l((110, 80, 62), 1, (x, -9), (x + 6, -1)) for x in range(-66, 66, 16)]; g.P('mad', (-60, -46), (56, -36), (40, -8), (-40, -10)); g.P('mad2', (-60, -46), (56, -36), (52, -28), (-56, -38)); [g.l('mad0', 1, (-50 + k * 3, -34 + k * 8), (46 - k * 4, -26 + k * 7)) for k in range(3)]; g.l('mad0', 5, (-4, -40), (6, -104), ink=2); g.P('branco', (8, -100), (44, -50), (10, -46)); g.P('verm2', (6, -104), (20, -100), (6, -96)); g.l('mad2', 4, (30, -30), (74, -4), ink=2); [g.o('laranja', (x, -5, 5)) for x in (-66,)]; [g.l('laranja', 2, (-66, -5), (-66 + s * 9, -10 + 2 * sn(t * 8))) for s in (-1, 1)]
@obj('cidade-mar', 220, 160, 'cidade-perdida', som='bolha')
def _(g, t, u):
    """ruína submersa: templo com colunas, cúpula de luz e algas"""
    O, O2 = (150, 190, 190), (196, 224, 214); g.h(0, -80, 110, (120, 240, 230), .4); g.b(-96, -12, 192, 12, O); g.b(-84, -22, 168, 10, O2); [(g.b(x - 8, -96, 16, 74, O2), [g.r(x - 5 + j * 4, -92, 1, 66, (120, 160, 164)) for j in range(3)], g.b(x - 11, -102, 22, 7, O)) for x in (-70, -36, 36, 70)]; g.b(-6, -40, 14, 18, O); g.b(-84, -112, 168, 11, O); g.P(O2, (-90, -112), (0, -156), (90, -112)); g.d(0, -128, 11, 'ouro'); g.P('ouro2', (-5, -122), (0, -138), (5, -122)); g.b(-16, -76, 32, 54, (30, 90, 110)); g.h(0, -50, 34, (140, 255, 230), .7); [g.l((60, 150, 100), 4, *[(x + 5 * sn(t * 2 + q * .7 + x), -q * 9) for q in range(7)]) for x in (-102, -52, 54, 100)]
@obj('hotel-mar', 210, 150, 'hotel', som='bolha')
def _(g, t, u):
    """habitat submarino: dois módulos, janelas redondas e poço aberto embaixo"""
    [g.b(x, -26, 9, 26, 'aco0') for x in (-80, -30, 26, 74)]; g.o('laranja', (-62, -62, 36, 62, -62, 36)); g.r(-92, -48, 184, 6, 'branco'); g.b(-12, -104, 24, 80, 'ouro'); g.l('ink', 3, (0, -104), (6, -150)); g.o('aco2', (6, -150, 6)); [(g.d(x, -66, 18, 'aco'), g.d(x, -66, 14, (255, 236, 170)), g.h(x, -66, 26, 'ouro2', .4)) for x in (-60, 60)]; g.o('sk2', (-60, -62, 7)); g.o('azul2', (-60, -53, 7)); g.z(-58, -63, 2.5, 0); g.b(50, -64, 20, 4, 'mad'); g.l('verde', 3, (60, -64), (58, -76), (66, -72)); [g.f(x, y, 2, 'ink') for x in (-88, -34, 34, 88) for y in (-76, -56)]; [g.f(6 + 6 * sn(j + t), -28 + 0 * j - 90 * ((t * .4 + j / 6) % 1) if j % 2 else -24, 3, (190, 236, 255)) for j in range(6)]; g.b(-24, -104, 48, 15, 'ink'); g.t('HOTEL', 0, -100, 'ouro2', 1)
@obj('peixe-guelra', 180, 110, 'guelra guelras', False, 'bolha')
def _(g, t, u):
    """peixe grande: água entra pela boca e sai pela guelra vermelha"""
    a = 8 * sn(t * 4); C1 = (90, 160, 214); g.P(C1, (50, 0), (88, -30 + a), (80, a), (88, 30 + a)); g.P(C1, (-20, -34), (14, -56), (34, -26)); g.o(C1, (-34, 0, 34, 18, 0, 32), (18, 0, 32, 58, 0, 10)); g.o((226, 238, 244), (-30, 16, 16, 24, 15, 15), borda=False); [g.l((60, 120, 176), 1, *arco(6 + k * 14, -4, 9, -1.2, 1.2, 6)) for k in range(4)]; b = .5 + .5 * sn(t * 4); g.P('verm', (-16, -20), (-4 + 5 * b, 0), (-16, 20), (-22, 0)); [g.l((255, 150, 150), 2, (-19 + k * 4, -14 + k * 3), (-19 + k * 4, 14 - k * 3)) for k in range(4)]; g.z(-46, -8, 7, -.3); g.f(-67, 6, 5 + 2 * b, 'ink'); [g.f(-104 + 38 * q, 6, 3, 'azul2') for j in range(3) for q in ((t * 1.1 + j / 3) % 1,)]; [g.f(-6 + 30 * q, 20 + 26 * q, 3, 'white') for j in range(3) for q in ((t * 1.1 + j / 3) % 1,)]
@obj('baco', 150, 120, 'baco', False, 'drop')
def _(g, t, u):
    """baço comum ao lado do baço dos mergulhadores (50% maior)"""
    k = 1 + .5 * cresce(u, .5, 1.); b = 1 + .03 * sn(t * 5); [(g.o((150, 50, 84), (x - 9 * q * b, 12 * q, 13 * q * b, x + 9 * q, -14 * q, 14 * q * b)), g.o((206, 96, 130), (x - 6 * q, -10 * q, 4 * q, x + 2 * q, -18 * q, 4 * q), borda=False), g.l('verm2', 3, (x + 14 * q, 4), (x + 28 * q, 10)), g.l('azul2', 3, (x + 13 * q, 10), (x + 27 * q, 18))) for x, q in ((-46, 1.), (28, k * 1.05))]; g.t('VOCÊ', -44, 40, 'white', 1, True); g.t('ELES', 34, 46, 'ouro2', 1, True)
@obj('copo-virado', 150, 130, 'copo', som='bolha')
def _(g, t, u):
    """copo virado descendo numa bacia: o ar fica preso"""
    k = cresce(u, .2, 1.); y = -96 + 56 * k; g.P((120, 184, 226), (-70, -70), (70, -70), (58, 0), (-58, 0)); g.P(MAR_, (-68, -58), (68, -58), (58, -3), (-58, -3), borda=None); g.P((224, 240, 250), (-22, y - 34), (22, y - 34), (28, y + 28), (-28, y + 28)); k > .3 and g.P(MAR_, (-26, y + 18), (26, y + 18), (27, y + 27), (-27, y + 27), borda=None); g.l('white', 3, (-16, y - 28), (-19, y + 14)); g.t('AR', 2, y - 10, 'ink', 2); g.o('sk2', (0, y - 42, 9, 20, y - 50, 7)); g.l('sk2', 10, (20, y - 50), (60, y - 84), ink=3); [g.l('white', 1, (-60 + j * 30 + 3 * sn(t * 3 + j), -60), (-46 + j * 30 + 3 * sn(t * 3 + j), -60)) for j in range(5)]
@obj('corrente-mar', 210, 150, 'corrente correntes', som='wave')
def _(g, t, u, para=0):
    """esteira do oceano: quente por cima (vermelho), fria por baixo (azul); para=1 vai parando"""
    v = 1 - .85 * cresce(u, .6, 1.6) * para; quadro_(g.i, g.x - 102 * g.s, g.y - 146 * g.s, 204 * g.s, 140 * g.s); g.r(-96, -140, 192, 128, (70, 140, 200)); g.P((120, 176, 100), (-96, -140), (-60, -140), (-52, -110), (-70, -84), (-84, -40), (-96, -30)); g.P((236, 244, 250), (52, -140), (96, -140), (96, -108), (70, -112)); g.P((120, 176, 100), (96, -96), (76, -84), (84, -56), (96, -52)); Q = lambda q: [(-50 + 110 * q, -58 - 40 * q), (60, -98 + 0 * q)][0]
    A = [(-58, -34), (-40, -62), (0, -88), (44, -98), (62, -84)]; B = [(62, -84), (56, -56), (20, -34), (-24, -22), (-58, -34)]; g.l('verm', 13, *A, ink=3); g.l((40, 70, 170), 13, *B, ink=3)
    for L, c in ((A, 'ouro2'), (B, (150, 200, 255))):
        for j in range(4): q = ((t * .35 * v + j / 4) % 1) * 4; i = min(3, int(q)); f = q - i; x = L[i][0] + (L[i + 1][0] - L[i][0]) * f; y = L[i][1] + (L[i + 1][1] - L[i][1]) * f; g.d(x, y, 5, c)
    g.t('QUENTE', -8, -112, 'white', 1, True); g.t('FRIA', 24, -26, 'white', 1, True); para and u > 1.4 and g.t('?', 0, -72, 'ouro2', 3, True)
@obj('lareira-mapa', 160, 140, 'lareira', som='tick')
def _(g, t, u): g.b(-66, -118, 132, 118, 'tij'); [g.r(-62 + (k * 26) % 118 + (r % 2) * 10, -114 + r * 14, 16, 2, (120, 56, 46)) for r in range(8) for k in range(5)]; g.b(-76, -128, 152, 13, 'mad'); g.P('ink', (-40, 0), (-40, -60), (-24, -78), (24, -78), (40, -60), (40, 0)); fogo(g.i, g.x, g.y - 4 * g.s, 62 * g.s, t); [g.l('mad2', 8, (-26, -5 + k), (26, -7 - k), ink=2) for k in (0, 4)]; g.h(0, -30, 80, 'laranja', .45); g.b(-20, -146, 40, 20, 'branco'); g.t('EUROPA', 0, -140, 'ink', 1)
@obj('geloderrete', 180, 130, 'geleira geleiras', som='drop')
def _(g, t, u):
    """iceberg pingando: a parte de baixo é muito maior"""
    y = 3 * sn(t * 1.6); g.P(GELO, (-54, -56 + y), (-34, -98 + y), (-10, -86 + y), (12, -122 + y), (40, -84 + y), (58, -56 + y)); g.P('white', (-34, -98 + y), (-10, -86 + y), (-18, -56 + y), (-46, -56 + y), borda=None); g.P((150, 200, 230), (12, -122 + y), (40, -84 + y), (30, -56 + y), (16, -56 + y), borda=None); g.P((110, 176, 220), (-66, -50 + y), (70, -50 + y), (44, -14), (6, 0), (-36, -12)); [g.l((170, 216, 240), 2, (-50 + k * 24, -46 + y), (-34 + k * 18, -18)) for k in range(5)]; g.l('white', 3, *[(-88 + k * 16, -53 + 2 * sn(t * 3 + k)) for k in range(12)]); [g.o('azul2', (x, -66 + 26 * q + y, 3, x, -62 + 26 * q + y, 4)) for j, x in enumerate((-44, -8, 26, 50)) for q in ((t * .9 + j * .3) % 1,)]
# ================= lendas =================
@obj('monstro-hidra', 210, 170, 'monstro-hidra', som='tremor')
def _(g, t, u):
    """hidra de cinco cabeças, pescoços ondulando"""
    V, V2 = (74, 150, 104), (190, 224, 130); g.o(V, (30, -28, 34, 64, -18, 20)); g.o(V2, (14, -16, 16, 44, -10, 12), borda=False); [g.o(V, (x, -5, 9)) for x in (6, 58)]; g.o(V, (74, -20, 12, 98, -6, 6))
    for j, (x, y) in enumerate(((-84, -70), (-60, -116), (-18, -146), (30, -150), (70, -118))):
        x += 5 * sn(t * 2 + j); y += 4 * cs(t * 2.4 + j); L = [(24 + (x - 24) * q + 14 * sn(q * 3.1 + j) * (1 - q), -40 + (y + 40) * q ** .8) for q in np.linspace(0, 1, 9)]; g.o(V, *[(*a, 11 - 3 * k / 8, *b, 11 - 3 * k / 8) for k, (a, b) in enumerate(zip(L, L[1:]))]); s = -1 if x < 30 else 1; g.o(V, (x, y, 12, x + s * 12, y + 3, 8)); m = 3 + 3 * abs(sn(t * 3 + j)); g.P((150, 30, 50), (x + s * 6, y + 6), (x + s * 22, y + 4), (x + s * 18, y + 7 + m)); [g.P('white', (x + s * q, y + 5), (x + s * (q + 2), y + 11), (x + s * (q + 4), y + 5), borda=None) for q in (8, 14)]; g.f(x + s * 4, y - 4, 3.4, 'ouro2'); g.f(x + s * 5, y - 4, 1.6, 'ink'); [g.P('verm', (x - s * (4 + 5 * q), y - 8 + q), (x - s * (9 + 5 * q), y - 18 + q * 2), (x - s * (9 + 5 * q), y - 6 + q * 2)) for q in range(2)]
def verme_(g, x0, x1, y, t, c, c2, dupla=0, cab=1):
    L = [(x0 + (x1 - x0) * q, y + 7 * sn(t * 2.5 + q * 5)) for q in np.linspace(0, 1, 9)]; g.o(c, *[(*a, 13 - 4 * abs(k / 7 - .4) * (0 if dupla else 1.6), *b, 13 - 4 * abs(k / 7 - .4) * (0 if dupla else 1.6)) for k, (a, b) in enumerate(zip(L, L[1:]))]); g.o(c2, *[(*a, 4, *b, 4) for a, b in zip(L[1:], L[2:-1])], borda=False)
    for (x, yy_), s in (((L[0], -1),) if cab else ()) + (((L[-1], 1),) if dupla else ()): g.P(c, (x - s * 6, yy_ - 12), (x + s * 2, yy_ - 23), (x + s * 9, yy_ - 9)); g.P(c, (x - s * 6, yy_ + 12), (x + s * 2, yy_ + 22), (x + s * 9, yy_ + 9)); g.P(c, (x - s * 8, yy_ - 13), (x + s * 20, yy_), (x - s * 8, yy_ + 13)); [(g.f(x + s * 2, yy_ + q, 5.5, 'white'), g.f(x + s * (3 - 1.5 * abs(q) / 6), yy_ + q * .7, 2.6, 'ink')) for q in (-6, 6)]
@obj('verme', 200, 90, 'planaria verme vermes', False, 'splat')
def _(g, t, u, modo=0):
    """planária de olhinhos vesgos; modo 1 = células conversando (sinais), 2 = uma cabeça em cada ponta"""
    verme_(g, -66, 66, 0, t, (176, 120, 150), (226, 178, 196), modo == 2); modo == 1 and [(g.d(-40 + j * 20, -34 - 4 * abs(sn(t * 4 + j)), 7, ('ouro2', 'azul2')[(int(t * 3) + j) % 2]), g.t('?', -40 + j * 20, -38 - 4 * abs(sn(t * 4 + j)), 'ink', 1)) for j in range(5)]
@obj('verme-cortado', 200, 130, 'corta cortar', False, 'slice')
def _(g, t, u):
    """um corte, duas metades, dois vermes"""
    k = cresce(u, .5, .4); q = cresce(u, 1.2, .8); d = 16 * k; C1, C2 = (176, 120, 150), (226, 178, 196)
    if q < .1: verme_(g, -66 - d, -4 - d, 0, t, C1, C2); verme_(g, 6 + d, 66 + d, 0, t, C1, C2, 0, 0)
    else: verme_(g, -78, -22, -26, t, C1, C2); verme_(g, 22, 78, 26, t + 1, C1, C2)
    k < 1 and (g.P('aco2', (-3, -60 + 60 * k), (4, -60 + 60 * k), (3, 40), (-1, 46)), g.b(-5, -78 + 60 * k, 11, 20, 'verm')); q > .1 and [g.f(60 * cs(j * 1.1 + t), 50 * sn(j * 1.7 + t), 2, 'ouro2') for j in range(8)]
@obj('hidra', 130, 160, 'hidra', som='bolha')
def _(g, t, u):
    """pólipo de água doce: tubo verde com tentáculos e um filhote brotando"""
    q = 5 * sn(t * 1.6); V = (120, 200, 130); g.o('pedra', (-20, -5, 9, 26, -4, 10)); L = [(q * k / 5, -8 - 15 * k) for k in range(6)]; g.o(V, *[(*a, 11, *b, 11) for a, b in zip(L, L[1:])]); g.o((190, 236, 180), (q * .3, -30, 5, q * .8, -70, 5), borda=False); g.o(V, (q, -88, 13)); [g.l(V, 5, *[(q + (8 + 9 * k) * cs(a) + 4 * sn(t * 3 + k + a), -92 + (8 + 9 * k) * sn(a) * .9) for k in range(6)], ink=2) for a in np.linspace(pi + .1, 2 * pi - .1, 6)]; g.f(q, -94, 4, 'ink'); g.o(V, (12 + q * .4, -40, 6, 30, -56, 6)); [g.l(V, 3, (30, -58), (30 + 15 * cs(a), -62 + 14 * sn(a)), ink=1) for a in (3.6, 4.4, 5.2, 5.9)]
@obj('golem', 150, 170, 'golem', som='rumble')
def _(g, t, u):
    """boneco de barro grandalhão, rachado, com um símbolo aceso na testa"""
    B, B2, B0 = (176, 124, 86), (212, 164, 120), (116, 76, 56); a = 4 * sn(t * 1.8); [(g.o(B, (s * 22, -34, 15, s * 24, -14, 16)), g.P(B0, (s * 24 - 18, 0), (s * 24 + 18, 0), (s * 24 + 14, -10), (s * 24 - 14, -10))) for s in (-1, 1)]; [g.o(B, (s * 44, -98, 15, s * 58, -66 + a * s, 14), (s * 58, -66 + a * s, 14, s * 58, -42 + a * s, 16)) for s in (-1, 1)]; g.o(B, (-18, -84, 32, 18, -84, 32), (0, -56, 28)); g.o(B2, (-14, -98, 10), (-10, -60, 7), borda=False); g.o(B, (0, -132, 24)); g.b(-19, -146, 38, 7, B0); [(g.b(x - 5, -136, 10, 8, 'ink'), g.r(x - 3, -134, 6, 4, 'ouro2')) for x in (-10, 10)]; g.h(0, -132, 30, 'ouro2', .3); g.b(-10, -118, 20, 4, 'ink'); [g.l(B0, 2, *p) for p in (((-24, -108), (-14, -92), (-20, -80)), ((16, -70), (26, -58), (20, -46)), ((8, -150), (14, -142)))]; g.P('ouro2', (0, -156), (5, -150), (0, -143), (-5, -150)); [g.o((92, 150, 80), (x, y, 5)) for x, y in ((-46, -108), (36, -110), (-26, -40))]
@obj('xenobot', 150, 130, 'xenobot xenobots', False, 'splat')
def _(g, t, u, c=0):
    """robô vivo de células de sapo: bloco de células; c=1 formato de C (come pontinhos)"""
    b = 3 * sn(t * 5); V = ((120, 190, 120), (96, 164, 104), (150, 210, 130)); R = (226, 110, 110); g.h(0, 0, 70, (170, 240, 170), .3)
    if c:
        m = .75 + .22 * sn(t * 5); [g.o(R if k % 4 == 1 else V[k % 3], (36 * cs(a), 36 * sn(a), 14)) for k, a in enumerate(np.linspace(m, 2 * pi - m, 11))]; [g.d(64 - 34 * q, 6 * sn(j * 2), 5, 'ouro2') for j in range(3) for q in ((t * .8 + j / 3) % 1,)]; return
    [g.o(R if y > 10 else V[(i + j) % 3], (x + b * (.4 if y < 0 else (1 if x < 0 else -1)), y, 12)) for i, y in enumerate((-26, -8, 10)) for j, x in enumerate((-30, -10, 10, 30))]; [g.o(R, (s * 26 + b * -s, 30, 12)) for s in (-1, 1)]; [g.f(x + b * .4 - 3, y - 4, 2.5, 'white') for y in (-26, -8) for x in (-30, -10, 10, 30)]
@obj('bolinhas-junta', 180, 120, 'montinho', False, 'pop')
def _(g, t, u):
    """dois xenobots em C empurram células soltas até virar um montinho"""
    k = cresce(u, .3, 1.8); r = np.random.default_rng(4); [g.d(x * (1 - k) + (j % 5 - 2) * 9 * k, y * (1 - k) + (j // 5 - 1.5) * 9 * k, 6, ('ouro2', (250, 200, 110))[j % 2]) for j, (x, y) in enumerate(zip(r.uniform(-84, 84, 20), r.uniform(-50, 50, 20)))]
    for s in (-1, 1): x = s * (78 - 34 * k); [g.o((120, 190, 120), (x + s * 3 - s * 14 * cs(a), 14 * sn(a) + 3 * sn(t * 5), 7)) for a in np.linspace(.8, 2 * pi - .8, 8)]
@obj('ciclope', 150, 180, 'ciclope', som='tremor')
def _(g, t, u):
    """gigante de um olho só, barba, pele de animal e porrete"""
    S, S2 = (206, 156, 112), (236, 194, 150); a = 5 * sn(t * 2); [(g.o(S, (s * 18, -40, 14, s * 20, -12, 13)), g.o(S, (s * 22, -5, 10))) for s in (-1, 1)]; g.o('mad', (54, -70 + a, 6, 72, -140 + a, 13)); [g.f(72 + q, -146 + a + abs(q), 3, 'aco2') for q in (-8, 0, 8)]; g.o(S, (-40, -108, 14, -56, -74, 12), (-56, -74, 12, -44, -50, 11)); g.o(S, (-16, -94, 28, 16, -94, 28), (0, -68, 27)); g.P('marr2', (-30, -72), (32, -72), (36, -38), (22, -46), (10, -34), (-4, -46), (-18, -34), (-32, -42)); g.P('marr2', (-34, -118), (-18, -124), (28, -72), (10, -70)); g.o(S, (40, -108, 14, 58, -84 + a * .5, 12), (58, -84 + a * .5, 12, 56, -72 + a, 11)); g.o(S, (0, -142, 27)); [g.o('mad0', (q * 9, -122 + 3 * abs(sn(q)), 10)) for q in range(-2, 3)]; g.P('mad0', (-26, -148), (-20, -170), (0, -176), (22, -168), (27, -148), (12, -158), (-10, -158)); pi_ = int(t * 1.2) % 4 == 3 and t * 1.2 % 1 < .3; g.e(0, -144, 14, 3 if pi_ else 12, 'white'); pi_ or (g.f(3 * sn(t), -143, 7, (90, 60, 30)), g.f(3 * sn(t), -143, 3.6, 'ink'), g.f(3 * sn(t) - 3, -147, 2, 'white')); g.l('ink', 4, (-14, -160), (14, -158)); g.l('ink', 3, (-8, -122), (8, -122)); g.o(S2, (0, -131, 5))
@obj('cranio-elefante', 170, 150, 'cranio', False, 'crack')
def _(g, t, u, modo=0):
    """crânio de elefante visto de frente, com o buracão da tromba; modo 1 = tromba aparece; 2 = seta nos olhos"""
    O, O2 = (226, 210, 176), (170, 144, 112); g.o(O, (-22, -34, 34, 22, -34, 34), (0, -8, 34)); g.o(O, (-46, -4, 13, -34, 18, 12), (46, -4, 13, 34, 18, 12)); [g.o((250, 240, 214), *[(s * (20 + 20 * q ** 1.5), 30 + 40 * q, 8 - 4 * q, s * (20 + 20 * (q + .2) ** 1.5), 30 + 40 * (q + .2), 7 - 4 * q) for q in (0, .2, .4, .6, .8)]) for s in (-1, 1)]; g.P(O, (-20, 20), (20, 20), (14, 44), (-14, 44)); [g.r(-9 + k * 6, 30, 3, 11, O2) for k in range(4)]; g.e(0, -16, 22, 17, 'ink'); g.e(0, -13, 15, 10, (40, 26, 34), None); [g.e(s * 47, 2, 8, 10, 'ink') for s in (-1, 1)]; [g.l(O2, 2, *p) for p in (((-30, -58), (-22, -44), (-28, -36)), ((20, -62), (26, -50)), ((-6, 4), (-4, 14)))]; g.l('white', 3, *arco(-10, -30, 34, 3.5, 4.4))
    if modo == 1: k = cresce(u, .4, 1.); L = [(14 * sn(q * 3 + t * 2) * q, -14 + 82 * q * k) for q in np.linspace(0, 1, 9)]; g.o((150, 156, 176), *[(*a, 17 - 8 * j / 8, *b, 17 - 8 * j / 8) for j, (a, b) in enumerate(zip(L, L[1:]))]); [g.l((110, 114, 136), 2, (x - 8, y), (x + 8, y)) for x, y in L[1:-1]]
    if modo == 2: [(g.l('verm2', 4, (s * 80, -30), (s * 60, -8), ink=2), g.d(s * 47, 2, 13, 'ouro2', None) if int(t * 4) % 2 else None, g.e(s * 47, 2, 8, 10, 'ink')) for s in (-1, 1)]
@obj('elefantinho', 130, 110, 'elefantinho elefante', som='boop')
def _(g, t, u):
    C1, C2 = (150, 156, 182), (196, 200, 220); b = 1.5 * sn(t * 3); [g.o(C1, (x, -22, 9, x, -8, 10)) for x in (-16, 0, 26, 40)]; [g.r(x - 6 + q * 5, -4, 3, 3, 'white') for x in (-16, 26) for q in range(3)]; g.o(C1, (-8, -46 + b, 25, 28, -44 + b, 24)); g.l(C1, 3, (52, -50 + b), (60, -36 + 4 * sn(t * 5)), ink=1); g.o(C1, (-34, -64 + b, 22)); w = 4 * sn(t * 3); g.o(C2, (-14 + w * .5, -64 + b, 16)); g.o('rosa2', (-13 + w * .5, -63 + b, 10), borda=False); L = [(-50 - 9 * q, -56 + b + 34 * q - 22 * q * q * (1 + .4 * sn(t * 2.4))) for q in np.linspace(0, 1.3, 8)]; g.o(C1, *[(*a, 9 - .7 * j, *c, 9 - .7 * j) for j, (a, c) in enumerate(zip(L, L[1:]))]); g.o('white', (-44, -46 + b, 3, -54, -40 + b, 2)); g.z(-40, -70 + b, 5, -.2)
@obj('tocha_', 50, 110, 'tocha', som='tick')
def _(g, t, u): g.l('mad', 9, (0, 0), (0, -62), ink=3); g.b(-9, -72, 18, 12, 'aco0'); fogo(g.i, g.x, g.y - 70 * g.s, 42 * g.s, t); g.h(0, -84, 48, 'laranja', .5)
@obj('livro-x', 150, 120, 'livro recordes', som='paper')
def _(g, t, u): g.P('azul', (-66, 0), (66, 0), (66, -100), (-66, -100)); g.r(-60, -94, 8, 88, 'azul2'); g.b(-44, -84, 98, 40, 'ouro'); g.t('LIVRO', 5, -74, 'ink', 2); g.P('ouro2', (5, -36), (10, -24), (22, -24), (12, -16), (16, -5), (5, -12), (-6, -5), (-2, -16), (-12, -24), (0, -24)); [g.l('branco', 1, (66, -6 - k * 3), (72, -10 - k * 3)) for k in range(4)]
# ================= faro, comida e casa =================
@obj('piscina-colher', 210, 130, 'colher-piscina', som='wave')
def _(g, t, u):
    """duas piscinas olímpicas e uma colherzinha de açúcar"""
    for y in (-54, 0): g.P('branco', (-100, y - 4), (-74, y - 46), (100, y - 46), (92, y - 4)); g.P((70, 170, 226), (-90, y - 8), (-68, y - 41), (90, y - 41), (84, y - 8)); [g.l('verm2' if k % 2 else 'ouro2', 2, (-86 + k * 4, y - 13 - k * 6), (84 + k, y - 13 - k * 6)) for k in range(5)]; [g.l('white', 1, (-60 + j * 32 + 5 * sn(t * 2 + j), y - 24), (-50 + j * 32 + 5 * sn(t * 2 + j), y - 24)) for j in range(5)]
    y = -118 + 5 * sn(t * 2); g.l('aco2', 5, (14, y + 4), (54, y - 14), ink=3); g.o('aco2', (2, y + 9, 10, 10, y + 6, 10)); g.P('white', (-6, y + 4), (4, y - 8), (18, y + 2)); [g.f(2 + 4 * sn(j * 3), y + 16 + 40 * ((t * .8 + j / 6) % 1), 1.6, 'white') for j in range(6)]
@obj('ingredientes', 200, 130, 'ingredientes', som='pop')
def _(g, t, u):
    """cenoura, batata, cebola, sal e tomate separados"""
    k = [mola(cl((u - j * .22) / .5)) if u > j * .22 else 0 for j in range(5)]; b = lambda j: 2 * sn(t * 3 + j)
    k[0] and (g.P('laranja', (-92, -40 + b(0)), (-72, -44 + b(0)), (-80, 0 + b(0))), [g.l('verde', 3, (-82, -42 + b(0)), (-82 + q, -60 + b(0))) for q in (-8, 0, 8)], [g.l((200, 100, 30), 1, (-88, -34 + 9 * q + b(0)), (-80, -33 + 9 * q + b(0))) for q in range(3)]); k[1] and (g.o((206, 164, 100), (-46, -18 + b(1), 14, -36, -22 + b(1), 13)), [g.f(x, y + b(1), 1.6, 'mad') for x, y in ((-48, -24), (-38, -14), (-34, -28))]); k[2] and (g.o((226, 200, 226), (2, -20 + b(2), 18)), [g.l((170, 120, 180), 1, *arco(2, -20 + b(2), r, -1.4, 1.4, 6, 17)) for r in (6, 12)], g.l('verde', 3, (2, -38 + b(2)), (5, -52 + b(2)))); k[3] and (g.b(30, -44 + b(3), 22, 42, 'azul2'), g.b(28, -54 + b(3), 26, 11, 'aco2'), g.t('SAL', 41, -28 + b(3), 'white', 1)); k[4] and (g.o('verm', (78, -18 + b(4), 17)), g.P('verde', (68, -34 + b(4)), (78, -42 + b(4)), (88, -34 + b(4)), (78, -29 + b(4))), g.f(72, -24 + b(4), 3, 'white')); [g.l((230, 240, 210), 2, *[(x + 4 * sn(t * 3 + q), -66 - q * 9) for q in range(5)]) for x in (-80, -40, 2, 40, 78)]
@obj('poste', 70, 170, 'poste', som='boop')
def _(g, t, u): g.b(-7, -160, 14, 160, 'aco0'); g.b(-13, -12, 26, 12, 'aco'); g.l('aco0', 5, (0, -156), (30, -164), ink=2); g.b(22, -168, 24, 9, 'aco2'); g.h(34, -156, 34, 'ouro2', .5); [(g.b(-22, y, 40, 26, c), [g.r(-18, y + 5 + 5 * j, 30 - 8 * (j % 2), 2, 'ink') for j in range(4)]) for y, c in ((-104, 'branco'), (-70, 'ouro2'), (-40, 'rosa2'))]; [g.l((190, 230, 120), 2, *[(-26 - k * 6 + 3 * sn(t * 3 + q + k), -8 - q * 8) for q in range(5)]) for k in range(2)]
@obj('focinho', 170, 130, 'focinho', False, 'whoosh')
def _(g, t, u, sai=0):
    """nariz de cachorro de perto: ar entra pela frente, sai pelos cortes do lado"""
    M = (190, 130, 80); [g.o('mad', (s * 44, -48, 13, s * 58, -8, 15)) for s in (-1, 1)]; g.o(M, (0, 22, 48, 0, -34, 42)); [g.z(s * 19, -44, 9, 0) for s in (-1, 1)]; g.o((240, 224, 200), (-20, 24, 24, 20, 24, 24)); g.o('ink', (-14, -8, 14, 14, -8, 14), (0, 6, 12)); g.l((110, 106, 130), 3, (-12, -18), (10, -18)); [(g.e(s * 12, -4, 7, 6, (70, 40, 60), None), g.l((70, 40, 60), 3, (s * 18, -2), (s * 27, -6))) for s in (-1, 1)]; g.l('ink', 3, (0, 20), (0, 36), (-16, 44)); g.l('ink', 3, (0, 36), (16, 44)); [g.f(s * (24 + 6 * k), 24 + 6 * (k % 2), 2, 'mad0') for s in (-1, 1) for k in range(3)]
    for s in (-1, 1):
        for j in range(3):
            q = (t * 1.2 + j / 3) % 1
            if sai: g.l('laranja', 4, (s * (34 + 44 * q), -10 - 14 * q), (s * (44 + 44 * q), -12 - 16 * q), ink=1)
            else: g.l((130, 220, 255), 4, (s * (30 - 14 * q), 62 - 54 * q), (s * (28 - 14 * q), 52 - 54 * q), ink=1)
@obj('xicara', 80, 90, 'cafe', som='pop')
def _(g, t, u): g.l('branco', 6, *arco(28, -28, 13, -1.4, 1.4, 8), ink=3); g.P('branco', (-32, -52), (32, -52), (24, -4), (-24, -4)); g.e(0, -52, 32, 8, 'branco'); g.e(0, -51, 26, 5, 'mad0', None); g.e(0, -2, 40, 5, 'branco'); g.P('verm2', (0, -18), (-10, -30), (-5, -36), (0, -32), (5, -36), (10, -30)); [g.l((230, 236, 246), 3, *[(x + 5 * sn(t * 2 + q * .9 + x), -60 - q * 7) for q in range(5)]) for x in (-12, 4, 18)]
@obj('sombra-garra', 100, 190, 'pesadelo monstro', som='tremor')
def _(g, t, u, longe=0):
    """vulto de sonho: sombra comprida com garras e olhos (desenho nosso)"""
    k = .6 + .4 * cresce(u, 0, .8); b = 3 * sn(t * 1.5); S = (28, 18, 44); g.h(0, -90, 90, 'verm', .3); g.P(S, (-34, 0), (-28, -70), (-22, -126 * k + b), (0, -172 * k + b), (22, -126 * k + b), (28, -70), (36, 0), (22, -8), (10, 0), (-4, -9), (-18, 0), borda=(80, 40, 90)); [g.P('verm2', (s * 4, -134 * k + b), (s * 15, -141 * k + b), (s * 13, -131 * k + b), borda=None) for s in (-1, 1)]; g.P('verm2', *[(-12 + j * 4, (-116 + (j % 2) * 5) * k + b) for j in range(7)], borda=None)
    for s in (-1, 1): X, Y = s * (44 + 3 * sn(t * 2)), -84 + 6 * sn(t * 2 + s); g.l(S, 8, (s * 22, -112 * k), (s * 40, -100), (X, Y)); [g.P('aco2', (X + q * 5 - 2, Y), (X + q * 5 + 2, Y), (X + q * 7, Y + 24)) for q in (-1, 0, 1)]
@obj('tanque-boia', 210, 130, 'tanque-boia', som='bolha')
def _(g, t, u):
    """cápsula de flutuação aberta com alguém boiando na água salgada"""
    g.P('branco', (-96, -52), (96, -52), (84, 0), (-84, 0)); g.P((90, 180, 210), (-88, -52), (88, -52), (84, -34), (-84, -34)); y = -56 + 2 * sn(t * 1.6); g.o('sk2', (-44, y, 9)); g.P('mad', (-54, y), (-46, y - 11), (-38, y - 7), (-50, y + 6)); g.o('azul2', (-28, y + 2, 9, 4, y + 3, 8)); g.o('sk2', (8, y + 3, 5, 44, y + 3, 4)); g.o('sk2', (-24, y + 9, 4, 4, y + 12, 3)); g.l('ink', 2, (-44, y - 3), (-40, y - 3)); g.l((180, 230, 240), 3, *[(-86 + k * 19, -48 + 1.5 * sn(t * 2 + k)) for k in range(10)]); g.P((226, 232, 244), (-96, -56), (-90, -100), (-60, -124), (60, -124), (90, -100), (96, -56), (88, -58), (80, -94), (56, -114), (-56, -114), (-80, -94), (-88, -58)); g.h(0, -90, 70, (120, 130, 255), .4); [g.f(-60 + (j * 29) % 120, -104 + (j * 17) % 34, 1 + (int(t * 3) + j) % 2, 'white') for j in range(9)]; [g.f(-70 + k * 12, -14, 2.5, ('verde', 'azul2', 'ouro2')[k % 3]) for k in range(4)]; g.b(26, -24, 46, 14, 'aco0'); g.t('SAL', 49, -21, 'white', 1)
@obj('tv-chuvisco', 150, 130, 'chuvisco', som='static')
def _(g, t, u):
    """tela sem sinal: chuvisco onde aparecem formas"""
    g.b(-66, -112, 132, 100, 'mad'); g.b(-56, -104, 92, 82, 'ink'); r = np.random.default_rng(int(t * 12)); [g.r(-54 + int(a) * 6, -102 + int(b) * 6, 5, 5, (int(c),) * 3) for a, b, c in zip(r.integers(0, 15, 90), r.integers(0, 13, 90), r.integers(60, 240, 90))]; k = sn(t * 1.2); k > .1 and (g.o('ouro2', (-10, -64, 20)), [g.f(-10 + s * 7, -68, 3, 'ink') for s in (-1, 1)], g.l('ink', 2, *arco(-10, -62, 9, .3, 2.8, 6))); [(g.d(50, -92 + j * 22, 7, 'aco2'), g.l('ink', 2, (50, -92 + j * 22), (54, -96 + j * 22))) for j in range(2)]; [g.r(43, -46 + j * 5, 14, 2, 'ink') for j in range(4)]; [g.l('aco2', 3, (0, -112), (s * 26, -138), ink=1) for s in (-1, 1)]; [g.b(s * 44 - 5, -12, 10, 12, 'mad0') for s in (-1, 1)]
# ================= voo =================
def jato_(g, x, y, t, k=1.): [g.P(c, (x - w, y), (x + w, y), (x + 2 * sn(t * 30), y + h * k * (1 + .2 * sn(t * 40)))) for w, h, c in ((7, 40, 'laranja'), (4, 27, 'ouro2'), (2, 14, 'white'))]
@obj('mochila-jato', 130, 150, 'mochila-jato', False, 'whoosh')
def _(g, t, u, liga=0):
    [jato_(g, s * 26, 38, t, 1.2 if liga else .5) for s in (-1, 1)]; [(g.o('aco', (s * 26, -34, 17, s * 26, 16, 17)), g.P('verm', (s * 26 - 15, -36), (s * 26, -66), (s * 26 + 15, -36)), g.r(s * 26 - 15, -8, 30, 6, 'ouro'), g.P('aco0', (s * 26 - 9, 30), (s * 26 + 9, 30), (s * 26 + 13, 42), (s * 26 - 13, 42)), g.l('white', 2, (s * 26 - 9, -30), (s * 26 - 9, 8)), [g.f(s * 26 + q, 20, 1.6, 'ink') for q in (-9, 0, 9)]) for s in (-1, 1)]; g.b(-12, -38, 24, 54, 'aco0'); g.d(0, -20, 8, 'branco'); a = 2.4 + 2.6 * (.8 + .1 * sn(t * 9)) * (1 if liga else .3); g.l('verm2', 2, (0, -20), (6 * cs(a), -20 + 6 * sn(a))); [g.f(-6 + k * 6, 4, 2, ('verde', 'ouro2', 'verm2')[(k + int(t * 4)) % 3]) for k in range(3)]; [g.l('mad', 5, (s * 10, -38), (s * 14, -56), (s * 4, -60), ink=2) for s in (-1, 1)]; g.h(0, 56, 50, 'laranja', .4)
@obj('traje-jato', 160, 160, 'traje-jato', False, 'whoosh')
def _(g, t, u):
    """piloto de traje a jato: duas turbinas em cada braço e uma nas costas"""
    y = 4 * sn(t * 2); [jato_(g, x, 36 + y, t + x, 1.) for x in (-62, -48, 48, 62)]; jato_(g, 0, 28 + y, t, 1.3); g.b(-14, -30 + y, 28, 58, 'aco0'); [g.o('ink', (s * 9, 28 + y, 8, s * 11, 58 + y, 7), (s * 11, 62 + y, 7)) for s in (-1, 1)]; g.o('ink', (0, -22 + y, 17, 0, 14 + y, 14)); g.P('azul2', (-10, -34 + y), (10, -34 + y), (0, -10 + y)); [g.l('ouro2', 2, (s * 13, -30 + y), (s * 6, 18 + y)) for s in (-1, 1)]; [(g.o('ink', (s * 18, -26 + y, 8, s * 42, -4 + y, 7), (s * 42, -4 + y, 7, s * 55, 10 + y, 7)), [(g.b(s * q - 7, 2 + y, 14, 30, 'aco2'), g.r(s * q - 7, 6 + y, 14, 4, 'verm2'), g.r(s * q - 5, 28 + y, 10, 5, 'ink')) for q in (48, 62)]) for s in (-1, 1)]; g.o('branco', (0, -54 + y, 16)); g.b(-12, -60 + y, 24, 11, 'ink'); g.l('azul2', 2, (-8, -57 + y), (2, -57 + y)); g.r(-2, -70 + y, 4, 10, 'verm2')
@obj('balanca-vassoura', 130, 180, 'vassoura', som='whoosh')
def _(g, t, u):
    """vassoura equilibrada na ponta do dedo, tombando"""
    a = .12 * sn(t * 5) + .9 * cresce(u, 1.2, .8) ** 3; R = lambda x, y: (x * cs(a) - y * sn(a), -40 + x * sn(a) + y * cs(a)); g.o('sk2', (0, -12, 15, 6, -4, 14)); g.o('sk2', (0, -20, 6, 0, -34, 5)); [g.o('sk2', (x, -18, 5)) for x in (10, 18)]; g.l('mad', 6, R(0, 0), R(0, -92), ink=3); g.b(*[q - 8 for q in R(0, -94)], 16, 12, 'verm'); g.P('ouro', R(-9, -94), R(9, -94), R(22, -134), R(-22, -134)); [g.l('mad2', 1, R(-6 + k * 4, -98), R(-16 + k * 11, -130)) for k in range(4)]; [g.l('white', 2, R(28 + 6 * k, -110), R(24 + 6 * k, -90)) for k in range(2)]
@obj('tripe', 150, 150, 'tripe', som='stamp')
def _(g, t, u): [g.l('aco', 7, (0, -70), (x, y), ink=3) for x, y in ((-50, -4), (50, -4), (4, 0))]; [g.d(x, y, 6, 'ink') for x, y in ((-50, -4), (50, -4), (4, 0))]; g.d(0, -72, 11, 'aco2'); g.b(-26, -112, 52, 32, 'ink'); g.d(-4, -96, 13, 'aco0'); g.d(-4, -96, 8, 'azul2'); g.f(-7, -99, 2.5, 'white'); g.b(10, -120, 12, 9, 'aco0'); int(t * 2) % 2 and g.f(20, -104, 3, 'verm2'); [g.l('ouro2', 3, (x, -26), (x * .96, -36)) for x in (-60, 60)]
@obj('pilha-tanque', 170, 140, 'combustivel', som='stamp')
def _(g, t, u):
    """galões de combustível empilhando e o chão cedendo"""
    n = int(min(6, 1 + u * 4)); y = 2 * sn(t * 14) * (n > 5)
    for i, (x, r) in enumerate(((-46, 0), (0, 0), (46, 0), (-23, 1), (23, 1), (0, 2))[:n]): Y = -46 * r + y; g.b(x - 20, Y - 40, 40, 40, 'verm'); g.l((160, 26, 40), 3, (x - 13, Y - 34), (x + 13, Y - 6)); g.l((160, 26, 40), 3, (x + 13, Y - 34), (x - 13, Y - 6)); g.b(x - 14, Y - 47, 12, 8, 'ouro'); g.l('ink', 4, (x + 2, Y - 41), (x + 2, Y - 47), (x + 16, Y - 47), (x + 16, Y - 41)); g.f(x - 14, Y - 34, 2, 'white')
# ================= tempestade =================
@obj('tornado', 160, 200, 'tornado', som='whoosh')
def _(g, t, u):
    """funil em faixas girando, com tábuas, folha e placa voando"""
    for k in range(17): q = k / 16; w = 9 + 66 * q ** 1.7; x = 10 * sn(t * 2 + q * 4) * (1 - q * .4); c = tm((120, 118, 140), 1 + (k + int(t * 10)) % 3); g.e(x, -8 - 184 * q, w, 8 + 5 * q, c, None); d = (t * 5 + k) % 2 - 1; g.l((196, 194, 212), 2, (x + w * d * .6 - w * .2, -8 - 184 * q), (x + w * d * .6 + w * .2, -8 - 184 * q))
    [g.f(-34 + (j * 17) % 68 + 4 * sn(t * 9 + j), -4 - 3 * (j % 3), 7, (150, 128, 116)) for j in range(9)]
    for j in range(6): a = t * 4 + j * 1.05; q = .15 + j * .13; x = (18 + 66 * q ** 1.7) * cs(a); y = -8 - 184 * q; g.P(('mad', 'verde', 'ouro', 'mad2', 'verm2', 'branco')[j], *[(x + r * cs(a * 2 + p), y + r * sn(a * 2 + p)) for r, p in ((9, .3), (9, 2.8), (9, 3.5), (9, 5.9))])
@obj('supercelula', 220, 180, 'supercelula nuvem', som='rumble')
def _(g, t, u, ponta=0):
    """nuvem de tempestade gigante com o tornadinho embaixo; ponta=1 destaca o tornado"""
    r = np.random.default_rng(5); N = lambda c, L: [g.d(x + 2 * sn(t + x), y, q, c, None) for x, y, q in L]; N((74, 74, 104), [(-96 + k * 21, -58 + 4 * (k % 2), 20) for k in range(10)]); N((104, 106, 140), [(-80 + k * 23, -86 - 5 * (k % 3), 25) for k in range(8)]); N((150, 154, 186), [(-56 + k * 23, -118 - 6 * (k % 2), 25) for k in range(6)]); N((210, 216, 236), [(-34 + k * 23, -148, 21) for k in range(4)]); g.P((230, 234, 246), (-104, -164), (104, -164), (60, -148), (-60, -148), borda=None)
    [g.e(0, -14 - 30 * q, 5 + 16 * q ** 1.4, 4, tm((120, 118, 140), 1 + (int(t * 10) + int(q * 8)) % 3), None) for q in np.linspace(0, 1, 9)]; int(t * 2.3) % 3 == 0 and raio(g.i, g.x - 60 * g.s, g.y - 46 * g.s, g.x - 66 * g.s, g.y - 4 * g.s, t, 'ouro2', 3, 2); [g.b(x, -7, 9, 7, 'verm') for x in (44, 60, 74)]
    if ponta: k = 26 + 3 * sn(t * 5); [g.l('verm2', 3, a, b) for a, b in zip(arco(0, -28, k, 0, 2 * pi, 17), arco(0, -28, k, 0, 2 * pi, 17)[1:])]; [g.l('ouro2', 3, *arco(0, -100, 40 + j * 14, a0 + t * 1.4, a0 + 1.5 + t * 1.4, 7, 9 + j * 3)) for j, a0 in enumerate((0, 2, 4))]
@obj('fralda', 160, 130, 'fralda', som='pop')
def _(g, t, u, bebe=0):
    """fralda aberta; bebe=1: o pozinho incha quando cai água"""
    k = cresce(u, .5, 1.3) * bebe; g.P('branco', (-70, -84), (70, -84), (56, -50), (34, -30), (30, 0), (-30, 0), (-34, -30), (-56, -50)); g.P((224, 236, 250), (-58, -78), (58, -78), (40, -52), (24, -34), (20, -6), (-20, -6), (-24, -34), (-40, -52), borda=None); [g.b(s * 66 - 9, -86, 18, 14, 'azul2') for s in (-1, 1)]; [g.f(x, -74 + 3 * sn(x), 3, ('rosa', 'verde', 'ouro2')[i % 3]) for i, x in enumerate(range(-44, 50, 16))]; R_ = np.random.default_rng(2); [g.d(a, b, 2 + 7 * k * c, (150, 214, 246) if k > .2 else 'white', 'ink' if k > .4 else None) for a, b, c in zip(R_.uniform(-26, 26, 22), R_.uniform(-58, -14, 22), R_.uniform(.6, 1, 22))]; bebe and [g.o('azul2', (x, -128 + 62 * q, 4, x, -122 + 62 * q, 6)) for j, x in enumerate((-16, 4, 22)) for q in ((t * 1.2 + j / 3) % 1,)]
@obj('fila-caminhao', 210, 120, 'caminhao caminhoes', som='rumble')
def _(g, t, u):
    """fila de caminhões sumindo no horizonte"""
    for j in range(6, -1, -1):
        q = 1 - j * .13; x = -58 + j * 26; y = -j * 11; b = 1.2 * sn(t * 16 + j); c = ('verm', 'azul2', 'ouro', 'verde')[j % 4]; g.b(x - 6 * q, y - 50 * q + b, 58 * q, 38 * q, 'branco'); g.b(x - 34 * q, y - 40 * q + b, 29 * q, 28 * q, c); g.b(x - 31 * q, y - 36 * q + b, 14 * q, 12 * q, 'ceu2'); [g.d(x + p * q, y - 8 * q, 8 * q, 'ink') for p in (-22, 14, 38)]; [g.f(x + p * q, y - 8 * q, 3 * q, 'aco2') for p in (-22, 14, 38)]; j < 3 and g.t('PÓ', x + 23 * q, y - 38 * q + b, 'azul', 2 if j == 0 else 1)
@obj('ralo', 160, 130, 'ralo pia', som='wave')
def _(g, t, u, volta=0):
    """pia com redemoinho; dedo desmancha; volta=1 ele se refaz"""
    k = cresce(u, .5, .8); f = k if volta else 1 - .85 * k; g.b(-76, -78, 152, 78, 'branco'); g.e(0, -66, 70, 18, (226, 232, 244)); g.e(0, -62, 62, 15, (80, 170, 220)); g.e(0, -60, 9, 4, 'ink', None); [g.l((210, 240, 252), 2, *[(r * cs(a), -62 + r * .25 * sn(a)) for r, a in ((60 * (1 - q) * 1. + 6, t * 5 + q * 7 + j * 2.1) for q in np.linspace(0, 1, 14))]) for j in range(3) if f > .3]; f > .3 and g.P((40, 110, 170), (-16 * f, -62), (16 * f, -62), (0, -40 + 0 * f), borda=None); g.l('aco2', 9, (0, -126), (0, -104), ink=3); g.b(-22, -132, 44, 9, 'aco2'); g.l((150, 214, 246), 4, (0, -100), (0, -66)); volta or (g.o('sk2', (40, -104, 10, 14, -72, 6)), g.o('sk2', (44, -108, 12, 70, -126, 12)))
@obj('radar-tela', 160, 130, 'radar', som='scan')
def _(g, t, u):
    """tela de radar com a tempestade em gancho e aviso piscando"""
    g.b(-74, -122, 148, 106, 'aco0'); g.b(-66, -115, 132, 92, (10, 34, 30)); [g.l((40, 110, 80), 1, *arco(0, -69, r, 0, 2 * pi, 24, r * .92)) for r in (16, 30, 44)]; g.l((40, 110, 80), 1, (-62, -69), (62, -69)); g.l((40, 110, 80), 1, (0, -112), (0, -26)); [g.f(x, y, r, c) for x, y, r, c in ((14, -84, 17, (60, 170, 70)), (28, -76, 15, (60, 170, 70)), (16, -84, 12, 'ouro2'), (24, -78, 9, 'laranja'), (14, -64, 6, 'laranja'), (6, -57, 5, 'verm2'), (12, -52, 5, 'verm2'), (19, -54, 4, 'verm2'))]; a = t * 2; g.l((140, 255, 170), 2, (0, -69), (42 * cs(a), -69 + 40 * sn(a))); int(t * 3) % 2 and (g.b(-62, -112, 44, 15, 'verm'), g.t('ALERTA', -40, -108, 'white', 1)); g.b(-24, -16, 48, 8, 'aco'); g.b(-40, -8, 80, 8, 'aco0')
@obj('fogueirinha', 80, 80, 'fogueira', som='tick')
def _(g, t, u): [g.l('mad', 9, a, b, ink=3) for a, b in (((-30, -4), (22, -14)), ((30, -4), (-22, -14)))]; fogo(g.i, g.x, g.y - 8 * g.s, 52 * g.s, t); g.h(0, -30, 56, 'laranja', .5); [g.o('pedra', (x, -3, 6)) for x in (-36, 36)]
@obj('bomba-pneu', 160, 140, 'pneu', som='tick')
def _(g, t, u):
    """bomba de bicicleta esquentando"""
    y = 20 * abs(sn(t * 4)); q = cresce(u, .2, 2.); c = (int(120 + 135 * q), int(140 - 50 * q), int(170 - 100 * q)); g.h(-34, -30, 50, 'verm2', .5 * q); g.b(-44, -66, 20, 60, c); g.b(-54, -7, 40, 7, 'aco0'); g.l('aco2', 5, (-34, -66), (-34, -96 - y), ink=2); g.l('ink', 9, (-56, -98 - y), (-12, -98 - y)); g.l('ink', 3, (-26, -12), (0, -4), (16, -14)); g.d(48, -42, 40, 'ink'); g.d(48, -42, 30, (76, 116, 170)); [g.l('aco2', 1, (48, -42), (48 + 29 * cs(a + t * .3), -42 + 29 * sn(a + t * .3))) for a in np.linspace(0, 2 * pi, 11)[:10]]; g.d(48, -42, 5, 'aco'); q > .4 and [g.l('laranja', 2, *[(-60 + k * 26 + 3 * sn(t * 5 + p), -72 - p * 7) for p in range(4)]) for k in (0, 2)]
@obj('furadeira-gelo', 130, 170, 'testemunho', som='crack')
def _(g, t, u):
    """cilindro de gelo com camadas: cada faixa é um ano"""
    L = ((236, 248, 252), (180, 220, 240), (214, 238, 248), (150, 200, 230)); k = cresce(u, .1, 1.); [g.r(-22, -150 * k + j * 7.4, 44, 7.6, L[j % 4]) for j in range(int(20 * k))]; [g.l('ink', 2, (s * 22, -150 * k), (s * 22, 0)) for s in (-1, 1)]; g.e(0, -150 * k, 22, 6, 'white'); [g.f(-14 + (j * 11) % 28, -140 * k + j * 13, 1.5, 'white') for j in range(int(10 * k))]; g.l('white', 3, (-15, -140 * k), (-15, -8)); k > .9 and (g.l('verm2', 3, (28, -56), (46, -56), ink=1), g.t('AQUI!', 48, -72, 'white', 1, True), g.r(-20, -62, 40, 9, 'verm2')); g.e(0, 0, 30, 6, 'aco0')
# ================= micróbios, espaço e partículas =================
@obj('microbio', 140, 130, 'microbio bacteria', False, 'splat')
def _(g, t, u, duro=0):
    """bactéria redonda em quarteto; duro=1: com óculos de proteção e bíceps"""
    C1 = (226, 110, 130) if duro else (110, 190, 130); b = 2 * sn(t * 4); [g.l(C1, 3, (44 * cs(a), 40 * sn(a)), (58 * cs(a) + 3 * sn(t * 6 + a), 53 * sn(a) + 3 * cs(t * 6 + a)), ink=1) for a in np.linspace(0, 2 * pi, 15)[:14]]; g.o(C1, (-17, -15 + b, 27, 17, -15 - b, 27), (-17, 17 - b, 27, 17, 17 + b, 27)); g.o(tuple(min(255, c + 34) for c in C1), (-22, -24 + b, 9), (14, -26, 7), borda=False); g.l(tuple(int(c * .6) for c in C1), 2, (0, -34), (0, 34)); g.l(tuple(int(c * .6) for c in C1), 2, (-34, 1), (34, 1)); [g.z(q, -8, 8, 0) for q in (-13, 13)]
    if duro: g.b(-26, -18, 52, 15, 'ink'); g.l('azul2', 3, (-20, -13), (-8, -13)); g.l('azul2', 3, (6, -13), (18, -13)); [(g.o(C1, (s * 44, 6, 9, s * 58, -4, 11)), g.o(C1, (s * 58, -4, 9, s * 52, -26 + b, 8))) for s in (-1, 1)]; g.l('ink', 3, (-10, 14), (12, 11))
    else: g.l('ink', 3, *arco(0, 8, 9, .3, 2.8, 7))
@obj('vulcaozinho', 170, 160, 'chamine vulcao', som='bolha')
def _(g, t, u):
    """fonte quente do fundo do mar com fumaça negra e vermes tubulares"""
    [g.f(4 * sn(j) + 14 * q * sn(t * 2 + j), -92 - 70 * q, 6 + 14 * q, (40, 38, 54)) for j in range(10) for q in ((t * .4 + j / 10) % 1,)]; g.h(0, -90, 34, 'laranja', .6); g.P((92, 76, 80), (-48, 0), (-34, -40), (-20, -62), (-12, -94), (12, -94), (18, -60), (36, -34), (52, 0)); [g.o((120, 98, 96), (x, y, r)) for x, y, r in ((-24, -22, 9), (20, -20, 8), (-6, -56, 6), (6, -34, 7))]; g.l('laranja', 3, (-10, -92), (10, -92)); [(g.l('branco', 6, (x, 0), (x + 3 * sn(t * 2 + x), -h), ink=2), g.o('verm2', (x + 3 * sn(t * 2 + x), -h - 6, 5, x + 3 * sn(t * 2 + x), -h - 14, 4))) for x, h in ((-74, 34), (-62, 46), (62, 40), (74, 28))]
@obj('buraco-verme', 190, 170, 'atalho buraco-de-minhoca', False, 'holo')
def _(g, t, u):
    """esfera-atalho mostrando outro céu, com anéis de luz"""
    g.h(0, 0, 96, (120, 160, 255), .5); [g.l(c, 3, *arco(0, 0, r + 2 * sn(t * 3 + k), t * v, t * v + 4.4, 24)) for k, (r, c, v) in enumerate(((78, (130, 170, 255), .8), (70, 'white', -1.1), (64, (220, 180, 255), 1.4)))]; g.d(0, 0, 56, (54, 30, 96)); [g.f(-18, 6, r, c) for r, c in ((30, (90, 50, 140)), (21, (150, 80, 180)), (12, (236, 160, 200)), (5, 'white'))]; [g.f(46 * sn(j * 2.4) * ((j % 5 + 1) / 5), 46 * cs(j * 1.7) * ((j % 4 + 1) / 4), 1 + (int(t * 4) + j) % 2, 'white') for j in range(20)]; g.d(24, -18, 9, 'laranja'); g.l('white', 3, *arco(0, 0, 49, 3.5, 4.4, 8))
@obj('estrela-luz', 170, 150, 'estrela', False, 'holo')
def _(g, t, u):
    """duas estrelas irmãs e uma anã vermelha"""
    [(g.h(x, y, r * 2.4, c, .6), g.d(x, y, r, c, None), g.f(x - r * .2, y - r * .2, r * .6, 'white'), [g.l(c, 2, (x + r * 1.3 * cs(a + t * .4), y + r * 1.3 * sn(a + t * .4)), (x + r * (1.7 + .2 * sn(t * 5 + a)) * cs(a + t * .4), y + r * (1.7 + .2 * sn(t * 5 + a)) * sn(a + t * .4))) for a in np.linspace(0, 2 * pi, 9)[:8]]) for x, y, r, c in ((-34, -10, 25, 'ouro2'), (34, 6, 19, 'laranja'), (4, 58, 7, 'verm2'))]
@obj('escala-luz', 210, 120, 'escala', som='boop')
def _(g, t, u, longe=0):
    """grão de areia na mão; longe=1: outro grão a 29 km, com estrada no meio"""
    A = (246, 214, 130)
    if not longe: g.o('sk2', (-40, -30, 18, 34, -28, 20)); [g.o('sk2', (30 + k * 9, -36 + k * 9, 7, 62 + k * 5, -40 + k * 11, 6)) for k in range(4)]; g.o('sk2', (-10, -40, 9, 8, -58, 7)); g.l((206, 150, 110), 2, (-30, -26), (10, -18)); g.h(-22, -46, 24, 'ouro2', .7); g.d(-22, -46, 4, A); g.l('white', 2, (-22, -84), (-22, -60)); g.P('white', (-28, -62), (-16, -62), (-22, -53)); return
    k = cresce(u, .2, 1.4); g.P((90, 94, 112), (-100, 0), (100, 0), (88, -20), (-88, -20)); [g.r(-90 + (j * 26 - t * 40) % 182, -11, 13, 3, 'ouro2') for j in range(7)]; [(g.h(x, -50, 22, 'ouro2', .6), g.d(x, -50, 6, A)) for x in (-84,) + ((84,) if k > .95 else ())]; g.l('white', 2, (-74, -50), (-74 + 148 * k, -50)); [g.b(-50 + j * 34, -40 - (j * 13) % 14, 12, 20 + (j * 13) % 14, ('verm', 'azul2', 'branco', 'verde')[j]) for j in range(4)]; g.t('29 KM', 0, -78, 'white', 2, True)
@obj('papel-dobra', 180, 140, 'dobra dobrar', False, 'paper')
def _(g, t, u):
    """folha que dobra até os dois pontos se tocarem e o lápis atravessar"""
    k = cresce(u, .4, 1.); q = cresce(u, 1.5, .5); a = 46 - 26 * k; W = 78 - 20 * k; g.P((214, 222, 240), (-W, a), (W - 20, a), (W, a - 26), (-W + 20, a - 26)); X = W; g.P('branco', (-W, a), (-W + 20, a - 26), (-W + 20, a - 26 - 40 * k), (-W, a - 40 * k)) if k > .1 else None; Y = a - 46 * k - 4; k > .1 and g.P('white', (-W, Y), (W - 20, Y), (W, Y - 26), (-W + 20, Y - 26)); [g.l((150, 190, 230), 1, (-W + 14 + j * 5, (Y if k > .1 else a) - 5 - j * 6), (W - 24 + j * 5, (Y if k > .1 else a) - 5 - j * 6)) for j in range(4)]; g.d(24 if k > .1 else 44, (Y if k > .1 else a) - 13, 5, 'verm'); k < .1 and g.d(-44, a - 13, 5, 'azul2'); q > 0 and (g.l('ouro', 9, (24, Y - 74 + 20 * q), (24, Y - 24 + 40 * q), ink=3), g.P('sk2', (18, Y - 24 + 40 * q), (30, Y - 24 + 40 * q), (24, Y - 8 + 40 * q)))
@obj('planeta-azul', 180, 150, 'netuno urano planeta', False, 'holo')
def _(g, t, u):
    """gigante gelado com faixas, mancha escura e anel fino"""
    g.h(0, 0, 84, 'azul2', .45); g.l((150, 190, 236), 2, *arco(0, 0, 86, pi, 2 * pi, 20, 16)); g.d(0, 0, 54, (54, 100, 214))
    for y, c in ((-34, (90, 140, 236)), (-18, (70, 120, 226)), (2, (100, 156, 244)), (22, (44, 84, 190)), (36, (80, 130, 230))): w = math.sqrt(max(0, 52 ** 2 - y * y)); g.l(c, 5, *[(x, y + 2 * sn(x * .08 + t)) for x in np.linspace(-w, w, 9)])
    x = 34 * sn(t * .5); g.e(x, 10, 13, 7, (28, 54, 140), None); [g.l('white', 2, (x2 + 30 * sn(t * .5), y), (x2 + 14 + 30 * sn(t * .5), y - 1)) for x2, y in ((-14, -8), (0, 20), (-20, -26))]; g.l('white', 3, *arco(0, 0, 47, 3.6, 4.5, 8)); g.l((200, 224, 250), 3, *arco(0, 0, 86, 0, pi, 20, 16))
@obj('planeta-anel', 200, 150, 'planeta-gigante', False, 'holo')
def _(g, t, u):
    """gigante de gás listrado com anéis"""
    g.h(0, 0, 84, 'laranja', .4); A = lambda a0, a1: [g.l(c, 4, *[(x, y + x * .22) for x, y in arco(0, 0, r, a0, a1, 22, r * .2)]) for r, c in ((92, (206, 176, 140)), (84, (240, 214, 170)), (76, (170, 136, 110)))]; A(pi, 2 * pi); g.d(0, 0, 48, (224, 160, 100)); [g.l(c, 6, *[(x, y + 1.5 * sn(x * .1 + t * 1.5)) for x in np.linspace(-w, w, 9)]) for y, c in ((-32, (246, 206, 150)), (-18, (200, 124, 76)), (-4, (250, 218, 170)), (10, (190, 110, 70)), (24, (240, 190, 130)), (36, (206, 140, 90))) for w in (math.sqrt(46 ** 2 - y * y),)]; g.e(18 * sn(t * .4), 12, 10, 5, (226, 90, 66), None); g.l('white', 3, *arco(0, 0, 42, 3.6, 4.5, 8)); A(0, pi)
@obj('pandora-lua', 110, 110, 'pandora', False, 'holo')
def _(g, t, u): g.h(0, 0, 60, (110, 240, 210), .5); g.d(0, 0, 40, (40, 120, 170)); [g.o((70, 170, 110), (x, y, r)) for x, y, r in ((-14, -12, 11), (-6, -6, 9), (16, 10, 11), (8, 20, 7), (-22, 14, 6))]; [g.f(38 * sn(j * 2.4) * ((j % 4 + 1) / 5), 36 * cs(j * 1.9) * ((j % 3 + 1) / 4), (int(t * 5) + j) % 3, (150, 255, 230)) for j in range(12)]; [g.l('white', 2, (-24 + j * 16 + 3 * sn(t), -22 + j * 14), (-10 + j * 16 + 3 * sn(t), -23 + j * 14)) for j in range(3)]; g.l('white', 2, *arco(0, 0, 35, 3.6, 4.5, 7))
@obj('telescopio', 190, 150, 'telescopio', False, 'scan')
def _(g, t, u):
    """telescópio espacial de espelhos dourados e guarda-sol"""
    y = 3 * sn(t * 1.4); [g.P(c, (-88 + k * 5, 40 + k * 7 + y), (-30, 22 + k * 7 + y), (88 - k * 5, 40 + k * 7 + y), (30, 60 + k * 6 + y)) for k, c in enumerate(((236, 214, 236), (206, 180, 214), (176, 150, 196)))]; g.b(-7, 14 + y, 14, 28, 'aco0')
    [g.P('ouro' if (r + c) % 2 else 'ouro2', *[(x + 12 * cs(a), Y + 12 * sn(a)) for a in np.linspace(0, 2 * pi, 7)[:6]]) for r, n in ((-2, 3), (-1, 4), (0, 5), (1, 4), (2, 3)) for c in range(n) for x, Y in ((r * 18.5, -22 + y + (c - (n - 1) / 2) * 21.2),)]; g.l('aco2', 2, (-40, 14 + y), (0, -26 + y), (40, 14 + y), ink=1); g.l('aco2', 2, (0, -72 + y), (0, -26 + y), ink=1); g.d(0, -26 + y, 7, 'aco0'); q = (t * .9) % 1; g.P('white', (-34 + 60 * q, -60 + y), (-30 + 60 * q, -60 + y), (-42 + 60 * q, -4 + y), (-46 + 60 * q, -4 + y), borda=None)
@obj('montanha-voa', 190, 170, 'montanha-flutuante', False, 'rumble')
def _(g, t, u):
    """ilha de pedra flutuando, com mata em cima, cipós e cachoeira"""
    y = 5 * sn(t * 1.3); g.P((112, 104, 124), (-80, -10 + y), (80, -10 + y), (56, 22 + y), (34, 34 + y), (20, 66 + y), (4, 78 + y), (-12, 50 + y), (-38, 36 + y), (-60, 14 + y)); g.P((146, 138, 156), (-80, -10 + y), (-20, -10 + y), (-30, 30 + y), (-58, 14 + y), borda=None); [g.l((84, 76, 98), 2, *p) for p in (((-6, -4 + y), (0, 40 + y)), ((36, 0 + y), (24, 34 + y)), ((-44, 6 + y), (-30, 26 + y)))]; [g.o((74, 156, 96), (x, -18 + y + 3 * (k % 2), 15)) for k, x in enumerate(range(-68, 72, 17))]; [(g.l('mad', 4, (x, -24 + y), (x + 3, -48 + y), ink=2), g.o((96, 184, 104), (x + 3, -54 + y, 14)), g.o((150, 214, 120), (x - 1, -60 + y, 6), borda=False)) for x in (-46, 4, 44)]; g.P((190, 230, 250), (24, -12 + y), (36, -12 + y), (38, 78), (24, 78), borda=None); [g.l('white', 2, (26 + j * 4, -8 + y + (t * 60 + j * 20) % 70), (26 + j * 4, 2 + y + (t * 60 + j * 20) % 70)) for j in range(3)]; [g.l((70, 150, 90), 3, *[(x + 2 * sn(t * 2 + q), 6 + y + q * 8) for q in range(5)]) for x in (-66, -20, 60)]; [g.d(28 + 9 * sn(j * 2 + t), 78, 7, 'white', None) for j in range(4)]
@obj('ima-flutua', 160, 130, 'supercondutor', som='holo')
def _(g, t, u):
    """pastilha preta gelada flutuando sobre ímãs, com vapor frio"""
    y = 2.5 * sn(t * 2.4); [g.b(-60 + k * 30, -26, 30, 26, ('verm', 'azul2')[k % 2]) for k in range(4)]; [g.t('NS'[k % 2], -45 + k * 30, -20, 'white', 2) for k in range(4)]; [g.l((150, 210, 255), 2, *arco(x, -28, 13 + 3 * sn(t * 4), pi, 2 * pi, 8, 16)) for x in (-30, 0, 30)]; g.e(0, -56 + y, 34, 9, 'ink'); g.r(-34, -68 + y, 68, 12, (40, 42, 58)); g.e(0, -68 + y, 34, 9, (72, 76, 98)); g.l('white', 2, (-20, -71 + y), (-4, -73 + y)); [g.f(-32 + j * 9 + 4 * sn(t * 2 + j), -52 + y + 26 * ((t * .6 + j / 8) % 1), 6, (226, 240, 250)) for j in range(8)]
@obj('vagalume', 150, 130, 'vaga-lume vagalume', False, 'holo')
def _(g, t, u): b = .5 + .5 * sn(t * 3); g.h(26, 14, 40 + 26 * b, (210, 255, 110), .4 + .3 * b); w = 10 * sn(t * 30); [g.P((200, 224, 240), (-4, -12), (10 + s * 12, -46 + w * s), (40 + s * 8, -36 + w * s), (22, -8)) for s in (-1, 1)]; g.o((190, 255, 90), (22, 10, 16, 34, 18, 13)); g.o('mad0', (-14, -2, 15, 10, 4, 15)); g.o('verm', (-26, -8, 13)); g.o('ink', (-38, -8, 9)); [g.l('ink', 2, (-44, -14), (-58, -30 + 6 * s)) for s in (-1, 1)]; g.z(-41, -10, 4, -.3); [g.l('ink', 2, (x, 12), (x - 6, 26)) for x in (-18, -4, 10)]; [g.f(-64 + (j * 47) % 130, -54 + (j * 31) % 110, 1.5 + 1.5 * abs(sn(t * 2 + j)), (220, 255, 130)) for j in range(10)]
@obj('dorminhoco', 200, 120, 'dormindo sonhando', som='boop')
def _(g, t, u):
    """voluntário dormindo com touca de fios; os olhos mexem"""
    b = 2 * sn(t * 1.6); g.b(-96, -34, 192, 22, 'mad'); [g.b(x, -14, 10, 14, 'mad0') for x in (-92, 82)]; g.b(-92, -50, 184, 18, 'branco'); g.o('branco', (-70, -56, 13, -46, -56, 12)); g.o('azul2', (-24, -58 - b, 17, 78, -52, 13)); g.l('white', 2, (-20, -72 - b), (60, -62)); g.o('sk2', (-52, -68, 17)); g.P('branco', (-70, -70), (-66, -86), (-50, -90), (-38, -82), (-40, -76), (-58, -74)); [g.d(x, y, 3, 'verm2') for x, y in ((-64, -78), (-54, -84), (-44, -82))]; [g.l(c, 2, (x, y), (x - 8, -104), (-96, -108 - k * 3)) for k, (x, y, c) in enumerate(((-64, -78, 'verm2'), (-54, -84, 'ouro2'), (-44, -82, 'verde')))]; q = 3 * (1 if int(t * 3) % 2 else -1); [(g.e(x, -67, 5, 4, (240, 190, 160)), g.f(x + q * .8, -67, 2, 'ink')) for x in (-49, -39)]; g.l('ink', 2, (-46, -58), (-40, -58)); [g.d(-24 + k * 12, -88 - k * 6, 3 + 2 * k, 'white') for k in range(3)]; [g.d(x, y, r, 'white', None) for x, y, r in ((30, -112, 18), (52, -116, 20), (74, -110, 16), (52, -102, 18))]; g.t('...', 52, -118, 'ink', 2)
@obj('radio-sonho', 160, 120, 'radio', som='holo')
def _(g, t, u): [g.d(x, y, r, (226, 230, 250), None) for x, y, r in ((-60, -30, 24), (-34, -88, 24), (10, -100, 24), (50, -84, 26), (64, -36, 26), (0, -20, 30))]; g.b(-54, -86, 108, 64, 'ink'); g.b(-48, -80, 96, 24, (20, 60, 60)); g.t('8-6=?', 0, -76, 'verde', 2); [(g.d(s * 38, -38, 12, 'aco'), g.l('ink', 2, (s * 38, -38), (s * 38 + 8 * cs(t + s), -38 + 8 * sn(t + s)))) for s in (-1, 1)]; [g.b(-20 + k * 14, -44, 11, 10, 'aco2') for k in range(3)]; [g.l('ouro2', 3, *arco(s * 58, -56, 8 + 8 * k + (t * 16) % 8, -.7 if s > 0 else pi - .7, .7 if s > 0 else pi + .7, 6)) for s in (-1, 1) for k in range(2)]
@obj('semente', 100, 120, 'semente plantar', som='pop')
def _(g, t, u): k = cresce(u, .4, 1.2); g.P('mad0', (-44, 0), (-34, -22), (34, -22), (44, 0)); [g.f(-30 + j * 11, -8 - 5 * (j % 2), 3, 'mad2') for j in range(6)]; g.l('verde', 5, (0, -20), (3 * sn(t * 2), -20 - 44 * k), ink=2); [g.P((130, 210, 100), (0, -20 - 34 * k), (s * 26 * k, -32 - 40 * k), (s * 10 * k, -16 - 36 * k)) for s in (-1, 1)]; k > .7 and (g.h(0, -86, 34, 'ouro2', .6), g.d(0, -84, 13, 'ouro2'), g.b(-6, -72, 12, 9, 'aco'), g.l('laranja', 2, (-5, -82), (0, -90), (5, -82)))
@obj('garrafa-anti', 130, 160, 'antimateria', som='holo')
def _(g, t, u, ima=0):
    """cápsula: antimatéria flutuando no vácuo entre ímãs; ima=1 mostra as linhas do campo"""
    g.b(-40, -20, 80, 20, 'aco0'); g.b(-40, -150, 80, 20, 'aco0'); [(g.b(-30, y, 60, 9, 'aco2'), g.r(-24, y + 3, 48, 2, 'verm2')) for y in (-30, -130)]; g.r(-28, -121, 56, 91, (22, 30, 66)); [g.l((170, 210, 240), 3, (s * 29, -121), (s * 29, -30)) for s in (-1, 1)]; ima and [g.l((120, 200, 255), 2, *[(s * (6 + 18 * abs(sn(q * pi))) , -118 + 86 * q) for q in np.linspace(0, 1, 10)]) for s in (-1, 1)]; x, y = 3 * sn(t * 3), -76 + 4 * cs(t * 2.3); g.h(x, y, 40, (255, 130, 230), .8); g.o((255, 170, 240), (x, y, 9 + sn(t * 9))); g.f(x - 2, y - 2, 4, 'white'); [g.f(x + 17 * cs(a), y + 11 * sn(a * 1.3), 1.8, 'white') for a in (t * 5, t * 5 + 2.1, t * 5 + 4.2)]; g.l('white', 3, (-22, -114), (-22, -60)); [g.f(-28 + k * 14, -10, 3, ('verde', 'verde', 'ouro2', 'verm2', 'verde')[(k + int(t * 3)) % 5]) for k in range(5)]
@obj('banana', 130, 110, 'banana', False, 'pop')
def _(g, t, u):
    """cacho de bananas soltando uma partícula de vez em quando"""
    for k in range(3): r = 46 - k * 5; L = arco(-4 + k * 9, -34 + k * 4, r, .25, 2.7, 9); g.o('ouro' if k % 2 else 'ouro2', *[(*a, 11 - 3.4 * abs(i / 7 - .5) * 2, *b, 11 - 3.4 * abs(i / 7 - .5) * 2) for i, (a, b) in enumerate(zip(L, L[1:]))]); g.l((190, 130, 30), 2, *arco(-4 + k * 9, -32 + k * 4, r - 1, .7, 2.2, 7)); g.f(*L[-1], 4, 'mad0')
    g.P('mad', (36, -36), (52, -44), (56, -28), (42, -20)); q = (t * .7) % 1; g.h(-10 - 50 * q, 10 - 60 * q, 16, (255, 130, 230), .7 * (1 - q)); q < .9 and (g.d(-10 - 50 * q, 10 - 60 * q, 5, (255, 150, 236)), g.t('+', -10 - 50 * q, 7 - 60 * q, 'ink', 1))
@obj('atomo-anti', 130, 130, '', False, 'holo')
def _(g, t, u):
    """átomo no espelho: núcleo rosa negativo, positrons"""
    [g.l((255, 160, 236), 2, *[(52 * cs(a) * cs(b) - 18 * sn(a) * sn(b), 52 * cs(a) * sn(b) + 18 * sn(a) * cs(b)) for a in np.linspace(0, 2 * pi, 25)]) for b in (0, pi / 3, -pi / 3)]; g.h(0, 0, 30, (255, 120, 220), .6); [g.o(c, (x, y, 8)) for x, y, c in ((-6, -5, 'roxo'), (7, -4, (236, 100, 190)), (0, 7, 'roxo'))]; [(g.d(X, Y, 6, 'ouro2'), g.t('+', X, Y - 3, 'ink', 1)) for k, b in enumerate((0, pi / 3, -pi / 3)) for a in (-t * 3 + k * 2,) for X, Y in ((52 * cs(a) * cs(b) - 18 * sn(a) * sn(b), 52 * cs(a) * sn(b) + 18 * sn(a) * cs(b)),)]; g.t('-', 0, -4, 'white', 2)
@obj('encontro', 190, 140, 'aniquila', False, 'explosion')
def _(g, t, u):
    """matéria e antimatéria se encontram e viram luz"""
    q = min(1, (u % 2.4) / .9); x = 76 * (1 - q ** 2)
    if q < 1: [(g.h(s * x, 0, 26, c, .6), g.o(c, (s * x, 0, 15)), g.t(tx, s * x, -7, 'white', 2), [g.l(c, 2, (s * (x + 20 + j * 8), -8 + j * 8), (s * (x + 34 + j * 8), -8 + j * 8)) for j in range(3)]) for s, c, tx in ((-1, (90, 160, 240), '+'), (1, (250, 110, 200), '-'))]; return
    k = cl(((u % 2.4) - .9) / .8); [g.h(0, 0, 40 + 60 * k, c, .8 * (1 - k * .6)) for c in ('white', 'ouro2')]; [g.l(('ouro2', 'white')[j % 2], 4, (20 * cs(a) + 50 * k * cs(a), 20 * sn(a) + 40 * k * sn(a)), (34 * cs(a) + 58 * k * cs(a), 34 * sn(a) + 44 * k * sn(a))) for j, a in enumerate(np.linspace(0, 2 * pi, 13)[:12])]; k < .5 and g.f(0, 0, 24 * (1 - k), 'white')
# ================= diamante e Lua =================
def dia_(g, x, y, r): g.P((170, 226, 250), (x - r, y - r * .3), (x - r * .55, y - r * .8), (x + r * .55, y - r * .8), (x + r, y - r * .3), (x, y + r)); g.P('white', (x - r * .55, y - r * .8), (x, y - r * .3), (x - r, y - r * .3), borda=None); g.P((224, 246, 255), (x - r * .4, y - r * .3), (x + r * .4, y - r * .3), (x, y + r), borda=None); g.P((110, 180, 226), (x + r * .4, y - r * .3), (x + r, y - r * .3), (x, y + r), borda=None)
@obj('diamante', 130, 130, 'diamante diamantes', False, 'holo')
def _(g, t, u): g.h(0, 0, 78, (150, 220, 255), .5); dia_(g, 0, 0, 52); [g.l('ink', 1, (x, -16), (0, 52)) for x in (-21, 21)]; g.l('ink', 1, (-52, -16), (52, -16)); [(g.l('white', 2, (x - q, y), (x + q, y)), g.l('white', 2, (x, y - q), (x, y + q))) for j, (x, y) in enumerate(((-40, -44), (48, -30), (20, 40), (-34, 26))) for q in (2 + 7 * abs(sn(t * 2 + j * 1.3)),)]
@obj('chuva-diamante', 210, 190, 'chuva-diamante', som='shatter')
def _(g, t, u):
    [dia_(g, -96 + (j * 43) % 192 + 6 * sn(t * 2 + j), -186 + 180 * ((t * (.35 + .08 * (j % 3)) + j / 13) % 1), 7 + (j * 5) % 9) for j in range(13)]; [(g.l((190, 230, 255), 1, (-90 + (j * 29) % 180, -176 + (t * 200 + j * 37) % 160), (-90 + (j * 29) % 180, -164 + (t * 200 + j * 37) % 160))) for j in range(12)]; [dia_(g, x, -8, 11) for x in (-70, -48, 30, 62)]
@obj('molecula', 170, 140, 'metano molecula', False, 'pop')
def _(g, t, u): a0 = t * .5; [(g.l('aco2', 7, (0, 0), (52 * cs(a), 46 * sn(a)), ink=3), g.o('white', (52 * cs(a), 46 * sn(a), 15)), g.t('H', 52 * cs(a), 46 * sn(a) - 7, 'ink', 2)) for a in (a0, a0 + pi / 2, a0 + pi, a0 + 3 * pi / 2)]; g.o((74, 78, 100), (0, 0, 25)); g.f(-8, -9, 5, (140, 146, 170)); g.t('C', 0, -10, 'white', 3)
@obj('prensa', 170, 160, 'espreme esmaga pressao', som='stamp')
def _(g, t, u):
    """prensa apertando moléculas até soltar carbono"""
    k = .5 + .5 * sn(t * 2.4 - 1.5); y = -112 + 34 * k; g.b(-74, -156, 148, 12, 'aco0'); [g.b(s * 66 - 6, -150, 12, 150, 'aco0') for s in (-1, 1)]; g.b(-10, -146, 20, y + 146, 'aco2'); g.b(-52, y, 104, 18, 'aco'); [g.r(-46 + j * 13, y + 5, 6, 8, 'ouro2') for j in range(8)]; g.b(-60, -20, 120, 20, 'aco'); h = -20 - (y + 18); [(g.o((74, 78, 100), (-36 + j * 18, -20 - h * .5, 7 + 2 * k)), g.f(-36 + j * 18 + 9 + 4 * k, -20 - h * .5 - 7, 3, 'white')) for j in range(5)]; k > .75 and [dia_(g, x, -28, 7) for x in (-26, 4, 30)]; [g.P('verm2', (s * 40 - 7, y - 26), (s * 40 + 7, y - 26), (s * 40, y - 10)) for s in (-1, 1)]
@obj('laser-alvo', 200, 130, 'laser', som='laser')
def _(g, t, u):
    """laser duplo batendo num alvo de plástico"""
    p = (t * 2) % 1; g.b(-96, -84, 60, 40, 'aco2'); g.b(-36, -72, 14, 16, 'aco0'); g.r(-90, -78, 40, 5, 'verm2'); [g.f(-88 + k * 10, -54, 2.5, ('verde', 'ouro2', 'azul2', 'verm2')[(k + int(t * 5)) % 4]) for k in range(5)]; [g.b(x, -44, 9, 44, 'aco0') for x in (-88, -54)]; w = 9 * (1 - p); g.l((255, 90, 120), max(1, int(w)), (-22, -64), (50, -64)); g.l('white', max(1, int(w * .4)), (-22, -64), (50, -64)); g.b(50, -92, 12, 56, (180, 220, 240)); g.b(46, -36, 20, 36, 'aco0'); g.h(52, -64, 26 + 24 * (1 - p), 'ouro2', .8); [g.l('ouro2', 2, (62, -64), (62 + 34 * p * cs(a), -64 + 34 * p * sn(a))) for a in np.linspace(-1.3, 1.3, 7)]; [dia_(g, 78 + 8 * sn(j * 3), -90 + j * 17 + 6 * p, 4) for j in range(4)]; g.t('2X', -66, -106, 'white', 2, True)
@obj('taco-golfe', 170, 150, 'golfe', som='step')
def _(g, t, u):
    """astronauta dando a tacada com um braço só"""
    a = -1.9 + 2.6 * cresce(u % 2.2, .4, .3); P_ = lambda r: (6 + r * sn(a), -62 + r * cs(a)); g.o('white', (-14, -22, 10, -18, -8, 9), (6, -22, 10, 10, -8, 9)); g.b(-34, -84, 20, 44, 'aco2'); g.o('white', (-4, -58, 19, -4, -40, 17)); g.r(-12, -58, 16, 9, 'aco0'); g.f(-8, -53, 2, 'verm2'); g.f(-2, -53, 2, 'verde'); g.o('white', (-2, -92, 20)); g.o('ouro', (5, -92, 13)); g.l('white', 2, (0, -98), (6, -101)); g.o('white', (8, -66, 8, *P_(18), 7)); g.l('aco', 3, P_(18), P_(58), ink=2); x, y = P_(58); g.P('aco0', (x - 3, y - 4), (x + 11, y - 2), (x + 10, y + 5), (x - 3, y + 4)); q = cl((u % 2.2 - .6) / 1.2); g.d(30 + 50 * q, -4 - 70 * q, 4, 'branco'); [g.f(28 + j * 5, -3 - 7 * q * (j % 3), 2, (190, 190, 206)) for j in range(5)]
@obj('bola-curva', 210, 140, 'efeito', som='whoosh')
def _(g, t, u, reta=0):
    """falta com barreira: na Terra a bola faz curva, na Lua vai reto"""
    q = cl((u % 2.6) / 1.3); c = 0 if reta else 1; P_ = lambda k: (-90 + 172 * k, -18 - 66 * k - c * 44 * sn(pi * k)); [g.l('branco', 4, *p, ink=2) for p in (((62, 0), (62, -86), (100, -100), (100, -14)),)]; [g.l('white', 1, (62 + k * 9, -86 - k * 3), (62 + k * 9, 0 - k * 3)) for k in range(1, 4)]; [g.l('white', 1, (62, -20 - k * 20), (100, -34 - k * 20)) for k in range(4)]; [(g.o(('verm', 'azul')[j % 2], (-20 + j * 16, -26, 7, -20 + j * 16, -12, 6)), g.o('sk2', (-20 + j * 16, -40, 7)), g.l('ink', 4, (-20 + j * 16, -8), (-20 + j * 16, 0))) for j in range(3)]; [g.f(*P_(k), 2, 'ouro2') for k in np.linspace(0, q, 12)]; x, y = P_(q); g.d(x, y, 9, 'white'); [g.f(x + 5 * cs(t * 9 + a), y + 5 * sn(t * 9 + a), 2.2, 'ink') for a in (0, 2.1, 4.2)]; c and [g.l((190, 226, 250), 2, *arco(x, y, 14 + 4 * k, t * 7 + k, t * 7 + 1.6 + k, 6)) for k in range(2)]
# ================= taça, peças de traje =================
@obj('taca-canta', 130, 150, 'taca tacas', som='shatter')
def _(g, t, u, k=0):
    """taça de cristal; 0 parada, .6 tremendo, 1 treme e estoura em cacos"""
    if k >= 1 and u > .7:
        q = min(1.2, u - .7); r = np.random.default_rng(7); g.h(0, -90, 90 * (1 - .6 * cl(q)), 'white', .5 * (1 - cl(q) * .8)); g.l((206, 232, 246), 5, (0, -52), (0, -6), ink=2); g.e(0, -4, 28, 6, (206, 232, 246))
        for i, (a, v, e) in enumerate(zip(r.uniform(0, 2 * pi, 20), r.uniform(30, 90, 20), r.uniform(5, 13, 20))): X = v * cs(a) * q; Y = min(-3, -92 + v * sn(a) * q + 70 * q * q); g.P(((224, 244, 252), (170, 210, 236), 'white')[i % 3], *[(X + e * cs(a * 3 + p + q * 4), Y + e * sn(a * 3 + p + q * 4)) for p in (0, 2.2, 3.9)])
        return
    m = (4 if k else .8) * sn(t * 30) * (k or 1); L = [(-30, -140), (-36, -108), (-26, -76), (-6, -56), (6, -56), (26, -76), (36, -108), (30, -140)]; L = [(x * (1 + m / 40 * (1 if y < -100 else -.6)), y) for x, y in L]; g.l((206, 232, 246), 5, (0, -56), (0, -6), ink=2); g.e(0, -4, 28, 6, (206, 232, 246)); g.P((206, 232, 246), *L); g.e(0, -140, abs(L[0][0]), 7, (236, 248, 254)); g.l('white', 4, (-22, -128), (-26, -106), (-18, -84)); g.l((160, 200, 226), 3, (24, -126), (27, -104)); [g.l('ouro2', 2, *arco(s * 40, -106, 8 + 9 * j + (t * 30) % 9, -.8 if s > 0 else pi - .8, .8 if s > 0 else pi + .8, 6)) for s in (-1, 1) for j in range(3 if k else 2)]
C.material('rosa_', ['#803050', '#b84c70', '#e88098', '#f8c0c8'])
# ================= cenários =================
@cen('lua', 'lua')
def _():
    im = _base('#08081c', (12, 12, 34), (26, 26, 58), 300); estrelas(im, 142, 292, 90, 8); halo(im, 60, 186, 40, (90, 160, 255), .4); ep.disc(im, 60, 186, 22, (60, 120, 210)); [ep.disc(im, x, y, r, (90, 170, 110)) for x, y, r in ((52, 180, 6), (66, 192, 7), (70, 176, 4))]; [ep.disc(im, x, y, r, (236, 244, 250)) for x, y, r in ((58, 200, 4), (48, 190, 3))]
    R_.cadeia(im, 312, 34, (120, 120, 140), 3); R_.cadeia(im, 330, 20, (158, 158, 178), 9); m = yy >= 318; im[m] = (186, 186, 204); n = R_.ruido(xx // 4, yy // 2, 6); im[m & (n > .8)] = (164, 164, 184); im[m & (n < .1)] = (212, 212, 226); [(elipse(im, x, y, a, b, (140, 140, 162), None), elipse(im, x, y + 2, a - 3, b - 2, (166, 166, 186), None)) for x, y, a, b in ((36, 350, 24, 6), (190, 328, 18, 4), (226, 372, 30, 8), (104, 396, 26, 7), (150, 430, 34, 9), (30, 452, 26, 8))]
    bloco(im, 222, 292, 34, 18, 'ouro'); bloco(im, 226, 272, 26, 20, 'aco2'); ep.disc(im, 239, 282, 5, (40, 60, 100)); [line(im, a, 308, b, 326, K['aco'], 2) for a, b in ((224, 214), (254, 264))]; line(im, 204, 326, 204, 284, K['white'], 2); topo_(im, '#08081c'); return com_vida(im, 'poeira')
@cen('fundo-netuno', 'netuno')
def _():
    im = _base('#081c44', (24, 60, 150), (12, 24, 84), 480); n = R_.ruido(xx // 26, (yy + (xx * .12).astype(int)) // 7, 4); m = yy >= 140; im[m & (n > .62)] = (im[m & (n > .62)] * .7 + np.array((70, 130, 230)) * .3).astype(np.uint8); im[m & (n < .24)] = (im[m & (n < .24)] * .75).astype(np.uint8); [halo(im, x, y, r, (110, 170, 255), .25) for x, y, r in ((50, 200, 70), (210, 270, 80))]; [R_.nuvem(im, x, y, r, (60, 104, 200)) for x, y, r in ((30, 330, 20), (110, 344, 24), (210, 332, 22), (260, 350, 18))]; topo_(im, '#081c44'); return com_vida(im, 'poeira')
@cen('tempestade', 'tempestade')
def _():
    im = f_campo((92, 100, 128), (140, 146, 156), (96, 132, 74), (120, 156, 84), 4); [R_.nuvem(im, x, y, r, c) for x, y, r, c in ((20, 156, 26, (70, 72, 98)), (80, 150, 30, (84, 86, 112)), (150, 152, 30, (70, 72, 98)), (226, 158, 30, (92, 94, 120)), (110, 172, 20, (60, 62, 88)))]; bloco(im, 14, 268, 40, 34, 'verm'); P2(im, [(8, 270), (34, 248), (60, 270)], 'branco'); rect(im, 26, 282, 14, 20, K['ink']); bloco(im, 58, 252, 14, 50, 'aco2'); ep.disc(im, 65, 252, 7, K['aco2']); [line(im, x, 318, x, 332, K['mad'], 2) for x in range(0, 270, 24)]; line(im, 0, 322, 270, 322, K['mad'], 1); topo_(im, '#2c3048'); return com_vida(im, 'folhas')
@cen('cidade-gelo', 'congelada congela')
def _():
    im = f_cidade(seed=9); m = (yy >= 140) & (yy < GROUND); im[m] = (im[m] * .55 + np.array((190, 220, 244)) * .45).astype(np.uint8); [P2(im, [(x - 5, y), (x + 5, y), (x, y + h)], (226, 244, 252)) for x, y, h in ((20, 196, 18), (34, 190, 24), (70, 214, 16), (92, 206, 22), (150, 200, 20), (168, 212, 16), (214, 196, 24), (236, 206, 18))]; R_.cadeia(im, 336, 16, (216, 234, 246), 5); P2(im, [(196, 340), (200, 262), (206, 246), (214, 262), (220, 340)], (120, 184, 170)); P2(im, [(192, 342), (190, 310), (208, 292), (226, 312), (224, 342)], (230, 244, 252)); R_.solo(im, GROUND, (226, 238, 248), 'neve' if False else 'piso'); n = R_.ruido(xx // 5, yy // 3, 7); im[(yy >= GROUND) & (n > .76)] = (200, 220, 238); topo_(im, '#2c4464'); return com_vida(im, 'neve')
@cen('sala-escura', 'escuro')
def _():
    im = _base('#04040c', (8, 10, 22), (14, 20, 40), 330); [halo(im, x, y, r, c, k) for x, y, r, c, k in ((118, 236, 110, (60, 90, 160), .4),)]; m = yy >= 306; im[m] = (10, 20, 40); [rect(im, int(x), int(y), int(w), 1, (60, 110, 160)) for x, y, w in zip(np.random.default_rng(3).uniform(0, 250, 60), np.random.default_rng(4).uniform(308, 470, 60), np.random.default_rng(5).uniform(6, 26, 60))]; [im.__setitem__(m & (np.abs(np.hypot((xx - 118) / 3.2, yy - 322) - r) < .7), (70, 130, 180)) for r in (14, 24, 36)]; topo_(im, '#04040c'); return com_vida(im, 'agua')
@cen('selva-noite', 'pandora')
def _():
    im = _base('#0c1038', (24, 28, 84), (60, 60, 130)); estrelas(im, 142, 230, 46, 5); halo(im, 200, 184, 56, (150, 200, 255), .4); ep.disc(im, 200, 184, 30, (90, 130, 200)); [rect(im, 200 - int(math.sqrt(900 - d * d)), 184 + d, 2 * int(math.sqrt(900 - d * d)), 4, c) for d, c in ((-16, (120, 160, 220)), (-2, (70, 106, 180)), (12, (130, 170, 226)))]; R_.cadeia(im, 318, 50, (30, 40, 96), 4)
    for x, h, c in ((14, 170, (40, 36, 80)), (248, 180, (40, 36, 80)), (64, 96, (52, 50, 104))): organico(im, [(x, 340, 9, x + 5, 340 - h, 6)], c); [(line(im, x + 4, 340 - h + k * 14, x + 4 + d * (22 + k * 3), 340 - h + k * 14 + 16, (60, 200, 190), 2), ep.disc(im, x + 4 + d * (22 + k * 3), 340 - h + k * 14 + 16, 3, (150, 255, 236))) for k in range(5) for d in (-1, 1)]
    [(organico(im, [(x, 342, 3, x, 342 - h, 3)], (150, 110, 210)), P2(im, [(x - 13, 342 - h), (x + 13, 342 - h), (x + 7, 334 - h), (x - 7, 334 - h)], c), halo(im, x, 338 - h, 24, c, .5)) for x, h, c in ((38, 22, (255, 120, 220)), (92, 14, (120, 255, 220)), (176, 18, (255, 120, 220)), (222, 26, (130, 200, 255)))]; im = _fim(im, '#0c1038', (52, 70, 110), 'terra', 'poeira'); n = R_.ruido(xx // 3, yy // 2, 8); im[(yy >= GROUND) & (n > .93)] = (110, 240, 210); return im
# ================= trajes e poses extras =================
_tr('resgate_', {'preto2': 'laranja', 'preto': 'breu'}, mochila_gas('laranja', 'ferro_'), chapeu('branco_', 'verm' if False else 'vermelho', 5, 6), luvas('breu', None, .3), cinto('breu', 'ferro_', 2), listra('amarelo', 0), botas('breu', 'laranja', .8))

@obj('pratinho', 190, 110, 'pratinho petri', True, 'splash')
def _(g, t, u):
    """placa de laboratório com robozinhos de célula nadando no caldo"""
    g.e(0, -26, 88, 30, 'aco2'); g.e(0, -34, 88, 30, (206, 226, 240)); g.e(0, -34, 78, 24, (250, 196, 178), None); g.e(-20, -40, 40, 9, (255, 220, 206), None)
    for k in range(6):
        a = t * (.5 + .1 * k) + k * 1.05; x, y = 52 * cs(a) * (.55 + .09 * k), -34 + 14 * sn(a) * (.55 + .09 * k)
        [g.d(x + dx, y + dy, 5, c) for dx, dy, c in ((-4, 0, (66, 150, 78)), (4, 0, (66, 150, 78)), (0, -5, 'verde'), (0, 4, 'verm'))]
    g.l('white', 2, (-70, -48), (-48, -57)); g.b(56, -16, 26, 10, 'white'); g.t('LAB', 69, -14, 'ink', 1)
@obj('matagal', 230, 150, 'mato quintal capim', True, 'whoosh')
def _(g, t, u):
    """capim alto que rebrota, com flores e uma joaninha"""
    C = ('verde', (66, 150, 78), (66, 128, 62), (120, 186, 84)); h = min(1, .25 + u * 1.2)
    for k in range(34):
        x = -108 + k * 6.5; H = (74 + 58 * abs(sn(k * 2.3))) * h; w = 7 * sn(t * 2 + k * .5)
        g.P(C[k % 4], (x - 5, 0), (x + 6, 0), (x + 3 + w * .5, -H * .6), (x + w + 8 * sn(k), -H))
    for k in range(7): x = -92 + k * 30; H = (92 + 26 * sn(k * 1.9)) * h; w = 6 * sn(t * 2 + k); g.l((66, 150, 78), 3, (x, 0), (x + w, -H)); [g.d(x + w + 7 * cs(a), -H + 7 * sn(a), 5, ('white', (255, 150, 190), 'ouro2')[k % 3]) for a in np.linspace(0, 5.03, 5)]; g.d(x + w, -H, 4, 'ouro')
    x = -60 + 40 * sn(t * .7); g.d(x, -30, 7, 'verm'); g.l('ink', 2, (x, -36), (x, -24)); g.d(x + 7, -30, 3, 'ink')
