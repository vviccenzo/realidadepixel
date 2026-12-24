"""Catálogo da onda 5 em diante: mesmos lápis e regras de catalogo.py"""
import catalogo4 as _C
globals().update({k: v for k, v in vars(_C).items() if not k.startswith('__')})
VDR, VIDRO, VIDRO2, AREIA, AREIA2, AREIA3 = (150, 226, 214), (176, 224, 246), (120, 180, 226), (222, 178, 112), (240, 206, 146), (176, 128, 76)
# ================= mar =================
@obj('treno-mergulho', 120, 200, 'lastro', False, 'splash')
def _(g, t, u):
    """trenó de lastro descendo pelo cabo com o mergulhador agarrado"""
    y = 5 * sn(t * 2); g.l('ouro', 3, (0, -98), (0, 98), ink=1); [g.b(-5, -98 + (k * 34 + t * 60) % 190, 10, 5, 'verm') for k in range(6)]; g.b(-20, 38 + y, 40, 12, 'aco'); g.o('aco2', (0, 62 + y, 17, 0, 74 + y, 14)); g.b(-28, -16 + y, 56, 8, 'aco'); g.b(-12, -14 + y, 24, 56, 'verm'); g.l('white', 3, (-6, -6 + y), (-6, 32 + y))
    g.o('ink', (22, -4 + y, 11, 24, 32 + y, 10)); g.o('ink', (24, 34 + y, 8, 22, 62 + y, 6)); g.P('azul', (14, 62 + y), (30, 62 + y), (36, 88 + y), (12, 88 + y)); g.o('sk2', (20, -24 + y, 12)); g.P('ink', *arco(20, -26 + y, 13, pi, 2 * pi, 10), (33, -22 + y), (7, -22 + y)); g.b(9, -26 + y, 18, 8, VIDRO); g.l('ink', 7, (18, -4 + y), (4, -12 + y)); [g.d(34 + 4 * sn(t * 4 + j), -40 - (t * 40 + j * 18) % 54, 2 + j % 3, VIDRO) for j in range(4)]
@obj('pulmao-esmaga', 200, 150, 'pulmao-esmaga', False, 'boop')
def _(g, t, u):
    """bola de ar na superfície e a mesma bola lá no fundo"""
    k = min(1, max(0, u - .3) * .7); r = 52 - 38 * k; g.b(-98, -72, 196, 144, (34, 82, 140)); g.b(-94, -68, 188, 26, (90, 170, 220)); g.b(-94, 20, 188, 48, (18, 40, 84)); y = -20 + 58 * k; [g.l('ouro2', 4, (s * (r + 30), y), (s * (r + 12), y), ink=2) or g.P('ouro2', (s * (r + 14), y - 8), (s * (r + 14), y + 8), (s * (r + 3), y)) for s in (-1, 1)]; g.d(0, y, r, (240, 150, 160)); g.e(-r * .35, y - r * .35, r * .3, r * .22, (255, 206, 210), None); g.t('AR', 0, y - 4, 'ink', 1)
# ================= encolher =================
@obj('pilula-encolhe', 150, 140, 'pilulas', False, 'pop')
def _(g, t, u):
    """vidro de comprimidos com uma pílula na frente"""
    g.b(-54, -46, 66, 104, VIDRO); [g.o('verm', (-44 + (k * 17) % 46, 48 - (k // 3) * 15, 7, -36 + (k * 17) % 46, 44 - (k // 3) * 15, 7)) for k in range(12)]; g.b(-54, -14, 66, 28, 'white'); g.t('ENCOLHE', -21, -4, 'verm', 1); g.b(-60, -66, 78, 22, 'ouro'); [g.r(-54 + k * 10, -62, 3, 14, 'mad2') for k in range(7)]; y = 34 + 4 * sn(t * 4); g.h(50, y, 40, 'ouro2', .5); g.o('verm', (38, y, 15, 50, y, 15)); g.o('white', (52, y, 15, 64, y, 15)); g.l('white', 3, (34, y - 7), (46, y - 7))
@obj('mini-gente', 200, 150, 'miniatura', som='pop')
def _(g, t, u):
    """uma pessoinha do tamanho de um inseto do lado de uma formiga e de uma moeda"""
    g.d(-56, -46, 44, 'ouro'); g.d(-56, -46, 34, 'ouro2'); g.t('1', -56, -62, 'mad2', 4); y = 3 * abs(sn(t * 8)); g.o((90, 50, 40), (34, -20, 12)); g.o((90, 50, 40), (56, -22, 9)); g.o((90, 50, 40), (76, -26, 12)); [g.l('ink', 3, (56 + s * 8, -18), (56 + s * 20, -28), (56 + s * 26, 0)) for s in (-1, 0, 1)]; [g.l('ink', 2, (80, -36), (88 + k * 6, -52 + 3 * sn(t * 6 + k))) for k in (0, 1)]; g.z(80, -28, 4, .2)
    x = 12; g.l('azul', 5, (x - 4, 0), (x - 3, -14 - y)); g.l('azul', 5, (x + 4, 0), (x + 3, -14 - y)); g.b(x - 7, -32 - y, 14, 18, 'verm'); g.d(x, -40 - y, 8, 'sk2'); g.l('sk2', 4, (x - 7, -28 - y), (x - 15, -40 - y)); g.l('sk2', 4, (x + 7, -28 - y), (x + 15, -40 - y)); [g.f(x + s * 3, -40 - y, 1.4, 'ink') for s in (-1, 1)]
@obj('piso-afunda', 180, 150, 'afunda', som='stamp')
def _(g, t, u):
    """bolinha minúscula de peso enorme rachando o chão"""
    k = min(1, u * .8); g.b(-88, -44, 176, 44, (150, 140, 150)); g.P((60, 54, 72), (-30 * k, -44), (30 * k, -44), (12 * k, -44 + 34 * k), (-10 * k, -44 + 34 * k)); [g.l('ink', 2, (s * 26 * k, -42), (s * 46 * k, -34 + q), (s * 78 * k, -30 + q * 1.6)) for s in (-1, 1) for q in (0, 9)]; y = -54 + 30 * k; g.d(0, y, 9, 'verm'); g.f(-3, y - 3, 3, 'white'); g.b(-34, -128, 68, 24, 'ouro'); g.t('70 KG', 0, -121, 'ink', 1); g.l('ouro', 3, (0, -102), (0, y - 20), ink=1); g.P('ouro', (-8, y - 24), (8, y - 24), (0, y - 12))
# ================= deserto =================
@cen('deserto', 'deserto dunas areia')
def _():
    im = _base('#3a2230', (244, 176, 110), (255, 222, 160)); ep.disc(im, 206, 178, 20, (255, 240, 200)); ep.disc(im, 44, 172, 9, (236, 200, 190))
    [P2(im, [(x, 236), (x + 8, 236 - h), (x + w - 12, 236 - h - 5), (x + w, 236)], (206, 140, 104)) or [rect(im, x + 8, 236 - h + 10 + q * 9, w - 18, 2, (180, 116, 88)) for q in range(h // 11)] for x, w, h in ((8, 46, 40), (66, 30, 24), (150, 54, 52), (222, 44, 30))]
    for y, a, c in ((232, 16, (226, 164, 102)), (254, 12, (210, 146, 88)), (276, 9, (194, 128, 76))): P2(im, [(x, y + a * math.sin(x * .028 + y)) for x in range(0, 271, 9)] + [(270, 340), (0, 340)], c, None); [rect(im, (k * 41 + y) % 250, y + 14 + (k * 7) % 16, 18, 1, tuple(int(v * .86) for v in c)) for k in range(9)]
    [ep.line(im, 196 + k * 9, 300, 200 + k * 9 + 6, 280 + abs(k - 2) * 3, (246, 236, 214), 3) for k in range(5)]; ep.disc(im, 186, 297, 8, K['ink']); ep.disc(im, 186, 297, 7, (246, 236, 214)); ep.disc(im, 184, 296, 2, K['ink']); [(rect(im, x, 262, 5, 26, (92, 140, 84)), rect(im, x - 8, 268, 4, 10, (92, 140, 84)), rect(im, x - 8, 276, 10, 4, (92, 140, 84)), rect(im, x + 9, 264, 4, 9, (92, 140, 84)), rect(im, x + 4, 271, 9, 4, (92, 140, 84))) for x in (30, 246)]
    return _fim(im, '#3a2230', AREIA, 'areia', 'poeira')
@obj('verme-areia', 230, 210, 'verme-gigante minhocao', som='rumble')
def _(g, t, u):
    """verme gigante saindo da duna com a boca de três lábios cheia de dentes"""
    M, M2, M3 = (170, 122, 92), (206, 160, 122), (118, 80, 66); y = 20 * max(0, 1 - u * 1.5); a = 5 * sn(t * 1.6); L = [(-66 + k * 6 + a * k / 8, -10 - k * 15 + y, 40 - k * .6) for k in range(9)]; [(g.d(x, q, r, M3 if k % 2 else M), g.e(x - r * .3, q, r * .4, r * .7, M2 if k % 2 == 0 else M, None)) for k, (x, q, r) in enumerate(L)]; x, q = L[-1][0] + 22, L[-1][1] - 12
    [g.P(M2, (x + 30 * cs(b - .7), q + 30 * sn(b - .7)), (x + (66 + 5 * sn(t * 3)) * cs(b), q + (66 + 5 * sn(t * 3)) * sn(b)), (x + 30 * cs(b + .7), q + 30 * sn(b + .7))) for b in (-1.7, .4, 2.5)]; g.d(x, q, 40, M); g.d(x, q, 32, (70, 26, 34)); g.d(x, q, 15, 'ink', None); [g.P('white', (x + 32 * cs(b - .12), q + 32 * sn(b - .12)), (x + 32 * cs(b + .12), q + 32 * sn(b + .12)), (x + 17 * cs(b), q + 17 * sn(b)), borda=None) for b in np.linspace(0, 6, 15)]
    g.o(AREIA, (-104, 2, 12, 20, 2, 13)); [g.f(-90 + k * 13, -8 - (t * 60 + k * 17) % 40, 3 + k % 3, AREIA2) for k in range(10)]
@obj('lagarto-areia', 200, 110, 'peixe-de-areia lagarto-areia', som='whoosh')
def _(g, t, u):
    """lagartinho que nada dentro da areia, visto em corte"""
    g.b(-98, -84, 196, 84, AREIA); [g.f(-90 + (k * 37) % 180, -76 + (k * 23) % 70, 1.6, AREIA3 if k % 2 else AREIA2) for k in range(46)]; L = [(60 - k * 11, -42 + 9 * sn(t * 9 - k * .9), 11 - abs(k - 3) * .9 if k < 6 else max(2, 9 - (k - 5) * 1.4)) for k in range(12)]; [g.d(x, y, r + 1, 'ouro') for x, y, r in L[::-1]]; [g.r(x - 2, y - r * .8, 3, r * 1.6, 'mad2') for x, y, r in L[1:9:2]]; x, y, _r = L[0]; g.P('ouro2', (x + 2, y - 10), (x + 26, y), (x + 2, y + 10)); g.z(x + 8, y - 4, 3.5, .3); [g.l(AREIA2, 2, (x + 30 + j * 6, y - 14), (x + 36 + j * 6, y), (x + 30 + j * 6, y + 14)) for j in range(2)]
@obj('minhoca-mede', 210, 110, 'minhoca-gigante', som='pop')
def _(g, t, u):
    """minhoca comprida do lado de uma pessoa deitada"""
    [g.d(-96 + k * 7.6, -66 + 5 * sn(t * 3 + k * .5), 9, (214, 120, 120) if k not in (7, 8, 9) else (240, 160, 150)) for k in range(26)]; g.z(96, -70 + 5 * sn(t * 3 + 12), 3, .2); g.o('azul', (-86, -16, 8, -62, -16, 8)); g.o('verm', (-58, -16, 9, -40, -16, 9)); g.d(-24, -18, 10, 'sk2'); g.f(-20, -20, 1.6, 'ink'); g.l('ouro', 3, (-98, -36), (98, -36), ink=1); [g.l('ouro', 3, (x, -42), (x, -30), ink=1) for x in (-98, 98)]
# ================= esticar =================
@obj('braco-estica', 220, 120, 'braco-comprido', False, 'boing')
def _(g, t, u):
    """braço de borracha indo longe para pegar uma xícara"""
    k = min(1, u * .9) * (.92 + .08 * sn(t * 3)); x = -60 + 128 * k; g.b(-104, -26, 34, 52, 'azul'); g.l('azul', 24, (-86, 0), (-62, 0), ink=3); P_ = [(-62 + (x + 62) * j / 12, 6 * sn(j * .8 + t * 4) * (1 - j / 12)) for j in range(13)]; g.l('azul', 15, *P_, ink=3); g.l((150, 200, 250), 3, *[(a, b - 4) for a, b in P_]); g.b(x - 6, -11, 9, 22, 'white'); g.o('sk2', (x + 12, 0, 12)); [g.o('sk2', (x + 16, q, 4, x + 27, q * 1.1, 4)) for q in (-9, -2, 5)]; g.b(82, -16, 20, 26, 'verm'); g.l('verm', 4, *arco(104, -3, 8, -1.5, 1.5, 7)); [g.l('white', 2, (88 + j * 6, -24 - 4 * sn(t * 4 + j)), (90 + j * 6, -36)) for j in range(2)]
@obj('pele-puxa', 200, 200, 'pele-estica', som='boing')
def _(g, t, u):
    """homem de lado, camisa levantada, uma mão puxa a pele da barriga como pano, com a medida"""
    k = (1 - math.exp(-3 * u)) * (.94 + .06 * sn(t * 5)); x = 2 + 58 * k; S = 'sk2'; S2 = (200, 134, 96); g.b(-66, -58, 24, 58, 'azul2'); g.b(-40, -58, 24, 58, 'azul2'); g.r(-68, -62, 56, 8, 'mad'); g.b(-68, -112, 54, 52, S); g.P(S, (-16, -104), (x, -92), (x + 3, -84), (x, -76), (-16, -66)); [g.l((236, 176, 136), 2, (-12, -98 + q * 12), (x - 5, -88 + q * 4)) for q in range(3)]; g.d(-34, -76, 3, (150, 92, 66)); g.b(-72, -146, 62, 38, 'verm'); [g.r(-72, -114 + j * 0, 62, 5, (150, 36, 44)) for j in range(1)]; g.l('verm', 17, (-58, -138), (-20, -122), ink=4); g.l(S, 12, (-20, -122), (x + 6, -96), ink=4); g.o(S2, (x + 8, -92, 10), (x + 2, -84, 7)); g.b(-50, -160, 18, 16, S2); g.o(S, (-40, -176, 20)); g.o('mad2', (-58, -190, 10, -30, -196, 11)); g.z(-30, -178, 4.5, .4); g.o(S2, (-19, -173, 5)); g.l('ink', 3, (-32, -164), (-24, -165)); g.l('ouro', 3, (-14, -48), (x, -48), ink=1); [g.l('ouro', 3, (q, -55), (q, -41), ink=1) for q in (-14, x)]; g.t('15,8 CM', 42, -34, 'ouro2', 2, True)
@obj('pele-camadas', 190, 140, 'camadas-pele', False, 'pop')
def _(g, t, u):
    """corte da pele com as fibras onduladas que esticam até ficarem retas"""
    k = .5 + .5 * sn(t * 1.8); a = 7 * (1 - k); w = 74 + 18 * k; g.b(-w, -56, 2 * w, 18, (250, 206, 170)); g.b(-w, -38, 2 * w, 62, (236, 150, 140)); g.b(-w, 24, 2 * w, 30, (250, 220, 130)); [g.l('white', 3, *[(-w + 6 + (2 * w - 12) * j / 24, -27 + q * 14 + a * sn(j * 1.3 + q)) for j in range(25)], ink=1) for q in range(4)]; [g.o((255, 236, 170), (-w + 14 + j * (2 * w - 28) / 6, 39, 10)) for j in range(7)]; [g.P('ouro', (s * (w + 2), -14), (s * (w + 14), -4), (s * (w + 2), 6)) for s in (-1, 1)]
# ================= tempo e raios =================
@obj('foguete-fio', 180, 200, 'foguete-raio', som='whoosh')
def _(g, t, u):
    """foguetinho sobe com um fio e o raio desce por ele"""
    k = min(1, u * .8); y = -30 - 120 * k; [g.o((90, 92, 120), (x, -186, 22)) for x in (-60, -28, 6, 40, 68)]; [g.o((130, 132, 160), (x, -194, 15)) for x in (-46, -8, 30, 58)]; g.b(-24, -22, 48, 22, 'aco2'); g.l('aco', 7, (-10, -4), (-10, -36), ink=2); g.l('ouro', 2, (0, -20), (4, y / 2), (0, y + 12))
    if k >= 1 and int(t * 6) % 3 != 1: g.h(0, -90, 70, 'ouro2', .5); g.l('ouro2', 7, (0, -168), (9, -140), (-7, -112), (7, -80), (-5, -50), (0, -22), ink=2); g.l('white', 3, (0, -168), (9, -140), (-7, -112), (7, -80), (-5, -50), (0, -22))
    g.P('verm', (-6, y), (6, y), (0, y - 14)); g.b(-6, y, 12, 20, 'white'); [g.P('verm', (s * 6, y + 12), (s * 14, y + 24), (s * 6, y + 20)) for s in (-1, 1)]; k < 1 and g.P('laranja', (-4, y + 21), (4, y + 21), (0, y + 36 + 5 * sn(t * 30)))
@obj('aviao-semeia', 210, 170, 'semear-nuvem', False, 'plane')
def _(g, t, u):
    """aviãozinho solta pó na nuvem e começa a chover"""
    x = -70 + (u * 60) % 150; y = -58; [g.o('white', (a, 6, r)) for a, r in ((-62, 24), (-28, 32), (12, 35), (50, 28), (76, 18))]; [g.o((206, 216, 236), (a, 18, 18)) for a in (-52, -16, 22, 58)]; [g.f(x - 8 - j * 9, y + 14 + (t * 50 + j * 9) % 34, 2, 'ouro2') for j in range(8)]; [g.l('azul2', 3, (-66 + j * 15, 40 + (t * 90 + j * 23) % 40), (-69 + j * 15, 50 + (t * 90 + j * 23) % 40)) for j in range(10) if u > 1]
    g.o('verm', (x - 22, y, 8, x + 20, y, 9)); g.P('white', (x - 8, y), (x + 8, y), (x - 6, y + 17), (x - 16, y + 17)); g.P('verm', (x - 28, y - 4), (x - 18, y - 4), (x - 30, y - 20)); g.b(x + 6, y - 9, 12, 8, VIDRO); g.l('white', 3, (x + 31, y - 12 * abs(sn(t * 25))), (x + 31, y + 12 * abs(sn(t * 25))))
# ================= disfarce =================
@obj('siba', 210, 120, 'siba choco-bicho disfarce', False, 'magic')
def _(g, t, u):
    """siba trocando de cor e de estampa"""
    n = int(u * 1.3) % 4; C, D = [((206, 120, 84), (246, 190, 130)), ((66, 130, 160), (150, 214, 220)), ((214, 180, 110), (150, 110, 66)), ((170, 80, 130), (246, 170, 190))][n]; y = 3 * sn(t * 2); f = [(-78 + j * 7.5, (-40 if s < 0 else 40) * (1 - ((j - 9) / 11) ** 2) ** .5 + s * 3 * sn(t * 8 + j) + y) for s in (-1, 1) for j in (range(19) if s < 0 else range(18, -1, -1))]; g.P(D, *f); g.o(C, (-34, y, 28, 30, y, 24)); [(g.f(-52 + (j * 29) % 92, -17 + (j * 13) % 34 + y, 3 + j % 3, D) if n % 2 == 0 else g.l(D, 3, (-56 + j * 9, -14 + y), (-50 + j * 9, y), (-56 + j * 9, 14 + y))) for j in range(11)]
    g.o(C, (62, y, 18)); [g.o(C, (74, -10 + j * 7 + y, 5, 96 + 4 * sn(t * 4 + j), -12 + j * 8 + y, 3)) for j in range(4)]; g.d(64, -8 + y, 7, 'ouro2'); g.l('ink', 3, (59, -8 + y), (62, -5 + y), (66, -11 + y), (69, -7 + y))
@obj('bolsa-cor', 190, 140, 'cromatoforo pigmento', False, 'pop')
def _(g, t, u):
    """bolsinhas de tinta na pele puxadas por músculos: abre e fecha"""
    g.b(-92, -66, 184, 132, (240, 214, 200)); C = ['verm', 'ouro', 'mad2']
    for j in range(6): x, y = -58 + (j % 3) * 58, -32 + (j // 3) * 62; k = .5 + .5 * sn(t * 2.4 + j * .9); r = 5 + 17 * k; [g.l((214, 140, 140), 3, (x + r * cs(a), y + r * sn(a)), (x + 27 * cs(a), y + 27 * sn(a)), ink=1) for a in np.linspace(0, 5.5, 8)]; g.d(x, y, r, C[j % 3]); g.f(x - r * .3, y - r * .3, r * .25, 'white')
@obj('polvo-pedra', 200, 140, 'polvo-pedra camuflado', som='bubble')
def _(g, t, u):
    """polvo que estica a pele e vira pedra com alga"""
    k = .5 + .5 * sn(t * 1.6); C = tuple(int(a * (1 - k) + b * k) for a, b in zip((206, 90, 80), (120, 116, 106))); [g.o((104, 100, 96), (x, -10, r)) for x, r in ((-82, 18), (80, 22))]; [g.l((70, 140, 90), 4, (x, -8), (x + 4 * sn(t * 2 + x), -30), (x + 8 * sn(t * 2 + x), -46)) for x in (-90, -74, 74, 90)]; [g.o(C, (s * 18, -28, 14, s * (34 + 14 * j), -8 - 3 * sn(t * 3 + j), 9)) for s in (-1, 1) for j in range(3)]; g.o(C, (0, -74, 38)); g.o(C, (0, -40, 30)); [g.P(C, (x - 6, y), (x + 6, y), (x + 2, y - 5 - 13 * k)) for x, y in ((-28, -94), (-12, -106), (8, -108), (26, -96), (-34, -72), (35, -74))]; [g.z(s * 14, -54, 8, .1) for s in (-1, 1)]
# ================= parede =================
@obj('pendrive', 180, 90, 'pendrive memoria', False, 'click')
def _(g, t, u):
    """pendrive transparente com elétrons pulando a barreira"""
    g.b(-86, -30, 124, 60, (70, 110, 180)); g.b(-78, -22, 108, 44, (30, 40, 70)); g.b(38, -20, 42, 40, 'aco'); [g.b(56, y, 12, 9, 'ink') for y in (-13, 5)]; g.b(-28, -22, 9, 44, 'ouro')
    for j in range(8): k = (t * .7 + j * .125) % 1; x = -70 + 88 * k; g.d(x, -14 + (j * 11) % 30, 4, VDR if -34 < x < -14 else 'azul2')
    g.t('PAREDE', -24, -44, 'ouro2', 1, True)
@obj('mao-parede', 190, 170, 'mao-na-parede', som='stamp')
def _(g, t, u):
    """mão empurrando a parede, e de perto as bolinhas que se repelem"""
    k = 4 * abs(sn(t * 5)); g.b(18, -168, 66, 168, (190, 104, 84)); [g.b(18 + (r % 2) * 16 + c * 33 - (16 if r % 2 else 0), -168 + r * 17, 31, 15, (206, 120, 96) if (r + c) % 3 else (176, 90, 74)) for r in range(10) for c in range(2)]; g.b(-92, -82, 56, 34, 'azul'); g.o('sk2', (-44, -66, 15, -14 - k, -70, 18)); [g.o('sk2', (-8 - k, -92 + j * 13, 7, 7 - k * .4, -94 + j * 14, 6)) for j in range(4)]; [g.d(6 - k, -128 - j * 13, 5, 'azul2') for j in range(3)]; [g.d(26, -128 - j * 13, 5, 'azul2') for j in range(3)]; [g.l('ouro2', 3, (12 - k, y), (20, y)) for y in (-128, -141, -154)]
@obj('atomos-passam', 200, 130, 'todos-atomos', False, 'magic')
def _(g, t, u):
    """boneco de átomos tentando passar pela parede: um passa, o resto fica"""
    g.b(8, -62, 26, 124, 'verm'); [g.r(8, -62 + k * 16, 26, 2, 'mad2') for k in range(8)]; L = [(-58 + a, b) for a, b in ((0, -48), (-8, -44), (8, -44), (-8, -34), (8, -34), (0, -30), (0, -18), (-12, -16), (12, -16), (-22, -8), (22, -8), (0, -6), (-7, 6), (7, 6), (-9, 20), (9, 20), (-10, 34), (10, 34), (-11, 48), (11, 48))]; [g.d(x + 3 * sn(t * 9 + j) + 5 * abs(sn(t * 3)), y, 6, ['azul2', 'verm2', 'ouro2'][j % 3]) for j, (x, y) in enumerate(L)]; k = (t * .5) % 1; g.h(20 + 60 * k, -8, 20, VDR, .6); g.d(20 + 60 * k, -8, 6, VDR)
# ================= hóspede =================
@obj('gosma-boca', 200, 190, 'simbionte gosma-preta', som='squish')
def _(g, t, u):
    """criatura de gosma preta com dentes enormes e língua, desenho próprio"""
    M, M2 = (84, 48, 128), (150, 104, 200); a = 3 * sn(t * 3); [g.o(M, (x, -8, 14 + 4 * sn(t * 2 + x), x * .8, -36, 14)) for x in (-70, -40, 0, 42, 72)]; g.o(M, (0, -60, 60, 0, -118, 54)); [g.o(M, (s * 58, -92, 16, s * (84 + a), -130 - 6 * sn(t * 4 + s), 8)) for s in (-1, 1)]; g.o(M2, (-22, -146, 10, -34, -124, 6)); [g.z(s * 22, -128, 13, .1) for s in (-1, 1)]; g.o((130, 230, 120), (0, -158, 9)); [g.d(x, y, 5, (130, 230, 120)) for x, y in ((-40, -50), (34, -36), (46, -74))]
    h = 24 + 7 * abs(sn(t * 2.4)); g.P((120, 24, 44), (-42, -98), (42, -98), (30, -92 + h + 10), (0, -88 + h + 16), (-30, -92 + h + 10)); [g.P('white', (-40 + k * 10, -99), (-31 + k * 10, -99), (-35 + k * 10, -80 - (k % 2) * 4), borda='ink') for k in range(8)]; [g.P('white', (-28 + k * 10, -84 + h + 6 - abs(k - 2.5) * 2), (-19 + k * 10, -84 + h + 6 - abs(k - 2.5) * 2), (-23 + k * 10, -98 + h), borda='ink') for k in range(6)]; g.l((226, 84, 110), 11, (0, -78 + h * .4), (14 + a, -58 + h), (8 + 2 * a, -34 + h), ink=3)
@obj('intestino', 190, 180, 'intestino barriga-bacteria', False, 'bubble')
def _(g, t, u):
    """intestino com bactérias simpáticas passeando"""
    R = (240, 150, 150); L = [(-56, 62), (-60, -50), (-46, -66), (46, -66), (60, -50), (58, 44), (34, 56), (18, 50)]; g.l(R, 26, *L, ink=4); [g.d(*q, 14, R) for q in L]; [g.l((250, 190, 186), 4, (x - 5, y), (x - 5, y + 14)) for x, y in ((-60, -30), (-60, 6), (-58, 36), (56, -28), (54, 8))]; Q = [(-34 + 68 * (j % 2), y) for j, y in ((0, -38), (1, -38), (1, -22), (0, -22), (0, -4), (1, -4), (1, 14), (0, 14), (0, 32), (1, 32))]; g.l((250, 176, 164), 15, *Q, ink=4)
    for j in range(7): k = (t * .12 + j / 7) % 1 * 9; i = int(k); f = k - i; x, y = [Q[i][c] * (1 - f) + Q[i + 1][c] * f for c in (0, 1)]; g.o([VD2, 'azul2', 'ouro2'][j % 3], (x - 5, y, 6, x + 5, y, 6)); [g.f(x + s * 3, y - 1, 1.4, 'ink') for s in (-1, 1)]
@obj('rato-gato', 210, 120, 'rato-sem-medo', som='pop')
def _(g, t, u):
    """ratinho cheirando o gato sem medo nenhum"""
    C, C2 = (236, 150, 76), (250, 200, 140); y = 1.5 * sn(t * 2); g.o(C, (56, -34, 34, 74, -24, 26)); g.l(C, 9, (96, -18), (106, -40), (98, -58 + 5 * sn(t * 3)), ink=3); g.o(C, (26, -58 + y, 28)); [g.P(C, (26 + s * 24, -70 + y), (26 + s * 8, -84 + y), (26 + s * 24, -98 + y)) for s in (-1, 1)]; [g.l((190, 104, 50), 4, (x, -62), (x + 5, -44)) for x in (60, 74, 88)]; [g.z(26 + s * 11, -62 + y, 6, -.4) for s in (-1, 1)]; g.o(C2, (26, -48 + y, 11)); g.P('verm2', (22, -53 + y), (30, -53 + y), (26, -48 + y)); [g.l('white', 1, (26 + s * 10, -48 + y), (26 + s * 34, -52 + q + y)) for s in (-1, 1) for q in (0, 8)]
    x = -46 + 5 * sn(t * 5); G = (170, 166, 184); g.l((230, 160, 170), 4, (x - 26, -12), (x - 44, -18), (x - 52, -8 + 4 * sn(t * 4)), ink=2); g.o(G, (x - 12, -16, 16, x + 8, -18, 12)); g.o(G, (x + 20, -22, 12)); g.d(x + 14, -36, 8, (240, 180, 190)); g.z(x + 24, -25, 4, .3); g.d(x + 33, -19, 3, 'verm2'); [g.d(x + 6 + j * 12, -60 - 6 * abs(sn(t * 3 + j)), 5, 'verm2') for j in range(2)]
# ================= gelo =================
@obj('bloco-gelo', 150, 200, 'bloco-de-gelo congelado', som='freeze')
def _(g, t, u):
    """bloco de gelo com o vulto de alguém dentro"""
    g.h(0, -96, 90, VIDRO, .4); g.P(VIDRO, (-58, 0), (58, 0), (64, -150), (30, -188), (-46, -184), (-64, -120)); g.P(VIDRO2, (58, 0), (64, -150), (30, -188), (34, -140), (36, 0)); V = (84, 120, 176); g.o(V, (-12, -130, 16)); g.o(V, (-12, -94, 22, -12, -66, 17)); [g.o(V, (-12 + s * 9, -50, 9, -12 + s * 9, -18, 8)) for s in (-1, 1)]; [g.o(V, (-12 + s * 22, -100, 7, -12 + s * 26, -66, 6)) for s in (-1, 1)]; [g.l('white', 3, *p) for p in (((-46, -160), (-30, -120)), ((-38, -166), (-26, -138)), ((14, -40), (24, -70)))]; [g.P('white', (x, 0), (x + 14, 0), (x + 7, -14 - k % 3 * 6)) for k, x in enumerate(range(-60, 56, 16))]; [g.l('white', 2, (x - 5, y), (x + 5, y)) or g.l('white', 2, (x, y - 5), (x, y + 5)) for x, y in ((50, -166 + 3 * sn(t * 3)), (-56, -80), (24, -110)) if int(t * 3 + x) % 2]
@obj('sapo-gelo', 200, 130, 'sapo-congelado ra-congelada', som='freeze')
def _(g, t, u):
    """rãzinha congelada nas folhas: derrete e o coração volta"""
    k = min(1, max(0, u - 1.2) * .7); C = tuple(int(a * (1 - k) + b * k) for a, b in zip((150, 190, 214), (150, 116, 76))); [g.P(c, (x, 0), (x + 26, -10), (x + 40, 0)) for x, c in ((-96, (176, 104, 54)), (-60, (204, 140, 62)), (24, (160, 92, 52)), (56, (204, 140, 62)))]; [g.o(C, (s * 40, -20, 15, s * 56, -8, 9)) for s in (-1, 1)]; g.o(C, (0, -34, 38)); g.o(C, (0, -58, 30)); [g.o(C, (s * 18, -82, 12)) for s in (-1, 1)]; [g.z(s * 18, -84, 7, .1) if k > .6 else g.l('ink', 3, (s * 18 - 7, -82), (s * 18 + 7, -82)) for s in (-1, 1)]; g.l('ink', 3, (-15, -54), (0, -50), (15, -54)); [g.P((60, 44, 40), (s * 30, -74), (s * 12, -68), (s * 34, -60)) for s in (-1, 1)]
    if k > .3: r = 7 + 3 * abs(sn(t * 6)); g.d(-r * .5, -30, r * .7, 'verm'); g.d(r * .5, -30, r * .7, 'verm'); g.P('verm', (-r, -28), (r, -28), (0, -28 + r * 1.3), borda=None)
    if k < .8: [g.P('white', (x, y), (x + 10, y), (x + 5, y - 12)) for x, y in ((-36, -44), (-20, -76), (14, -90), (28, -52), (-4, -100))]; [g.l('white', 2, (x, -20), (x + 6, -30)) for x in (-20, 8, 24)]
@obj('embriao-tubo', 150, 190, 'embriao congelado-tubo', som='freeze')
def _(g, t, u):
    """tanque de nitrogênio soltando fumaça, com um tubinho erguido"""
    g.b(-54, -92, 108, 92, 'aco'); g.b(-60, -100, 120, 14, 'aco2'); [g.d(s * 40, -46, 5, 'aco0') for s in (-1, 1)]; g.b(-28, -66, 56, 30, 'azul'); g.t('-196°C', 0, -56, 'white', 1); [g.e(-46 + j * 15 + 6 * sn(t + j), -108 - (t * 14 + j * 9) % 20, 16, 9, (226, 240, 250), None) for j in range(7)]; y = -128 + 3 * sn(t * 2); g.b(-9, y - 48, 18, 54, VIDRO); g.b(-11, y - 58, 22, 13, 'verm'); g.h(0, y - 18, 26, 'ouro2', .5); [g.d(p, y - 16 + q, 4, (250, 200, 190)) for p, q in ((-3, -3), (3, -3), (-3, 3), (3, 3))]
# ================= memória herdada =================
@obj('maquina-dna', 220, 170, 'animus maquina-de-memoria', som='pc')
def _(g, t, u):
    """poltrona futurista ligada a uma hélice de DNA, desenho próprio"""
    g.b(-92, -20, 110, 12, 'aco0'); g.P('aco2', (-96, -40), (-20, -28), (14, -28), (14, -20), (-96, -20)); g.P('verm', (-92, -76), (-80, -80), (-58, -40), (-92, -40)); g.b(-48, -8, 16, 8, 'aco'); g.l('aco', 5, (-84, -80), (-70, -120), (-20, -126), ink=2); g.d(-18, -124, 12, 'aco2'); g.h(-18, -124, 26, AZ, .5); g.f(-18, -124, 5, AZ)
    for j in range(13): y = -8 - j * 12; a = t * 2 + j * .55; x1, x2 = 66 + 24 * cs(a), 66 - 24 * cs(a); g.l(['verm2', 'ouro2', VD2, 'azul2'][j % 4], 3, (x1, y), (x2, y), ink=1); g.d(x1, y, 5, 'azul2'); g.d(x2, y, 5, 'verm2')
@obj('flor-cheiro', 170, 170, 'cerejeira cheiro-flor', som='magic')
def _(g, t, u):
    """galho de cerejeira com o cheiro saindo em ondinhas"""
    g.l('mad2', 12, (-70, 0), (-44, -50), (6, -86), (60, -104), ink=3); g.l('mad2', 7, (-24, -68), (-32, -118), ink=2); R, R2 = (250, 176, 200), (255, 220, 232)
    for j, (x, y) in enumerate(((-32, -124), (4, -94), (34, -112), (60, -100), (-10, -62), (-52, -78))): g_ = 12 + sn(t * 2 + j); [g.d(x + g_ * cs(q), y + g_ * sn(q), 8, R if j % 2 else R2) for q in np.linspace(0, 5.03, 5)]; g.d(x, y, 5, 'ouro')
    [g.l((250, 200, 220), 3, *[(20 + j * 18 + 5 * sn(q * .8 + t * 4 + j), -46 + q * 5) for q in range(8)]) for j in range(3)]; [g.e(-60 + (j * 41 + t * 18) % 130, -20 - (j * 23 - t * 20) % 60, 4, 2.5, R, None) for j in range(5)]
# ================= portal =================
@obj('portal-duplo', 220, 190, 'portal-duplo', False, 'magic')
def _(g, t, u):
    """dois portais ovais: a bolinha cai em um e sai voando do outro"""
    for x, y, a, b, c, c2 in ((-54, 70, 46, 16, (60, 140, 240), VIDRO), (82, -34, 16, 46, (250, 150, 50), (255, 220, 140))): g.h(x, y, 56, c, .5); g.e(x, y, a, b, c); g.e(x, y, a - 5, b - 5, c2, None); g.e(x, y, a - 9, b - 9, (30, 24, 54), None); [g.f(x + a * cs(q), y + b * sn(q), 3, c2) for q in np.linspace(t * 2, t * 2 + 5.2, 6)]
    k = (t * .7) % 1
    if k < .5: y = -88 + 158 * (k * 2) ** 2; g.d(-54, y, 11, 'verm'); [g.l('white', 2, (-54 + s * 8, y - 16), (-54 + s * 8, y - 34)) for s in (-1, 0, 1)]
    else: q = (k - .5) * 2; x = 78 - 176 * q; y = -34 + 40 * q * q; g.d(x, y, 11, 'verm'); [g.l('white', 2, (x + 16, y + s * 8), (x + 34, y + s * 8)) for s in (-1, 0, 1)]
@obj('pistola-portal', 200, 120, 'pistola-de-portal', False, 'laser')
def _(g, t, u):
    """aparelho branco de portal, desenho próprio"""
    g.o('white', (-46, 0, 32, 12, 0, 27)); g.o('aco0', (24, 0, 20, 44, 0, 14)); g.e(-14, 0, 20, 14, 'ink'); g.e(-14, 0, 15, 9, (60, 140, 240) if int(t * 1.4) % 2 else (250, 150, 50), None); [g.l('aco', 6, (34, s * 14), (62, s * 24), (84, s * 10), ink=2) for s in (-1, 1)]; g.l('aco', 6, (34, 0), (74, 0), ink=2); c = (60, 140, 240) if int(t * 1.4) % 2 else (250, 150, 50); g.h(88, 0, 26, c, .7); g.d(88, 0, 8 + 2 * sn(t * 9), c); g.b(-60, 24, 22, 30, 'aco0'); g.l('ink', 3, (-70, -20), (-88, 6), (-66, 26))
# ================= esponja =================
@obj('esponja-mar', 180, 150, 'esponja-do-mar', som='bubble')
def _(g, t, u):
    """esponja do mar de verdade: tubos amarelos soltando água"""
    [g.o((110, 104, 120), (x, -8, r)) for x, r in ((-60, 16), (-20, 20), (26, 18), (64, 15))]; C, C2 = (240, 196, 70), (190, 140, 46)
    for x, h, r in ((-46, 74, 19), (0, 112, 24), (46, 88, 20)): g.o(C, (x * .7, -18, r, x, -h, r)); g.e(x, -h - r * .5, r * .8, r * .42, C2); g.e(x, -h - r * .5, r * .55, r * .26, 'ink', None); [g.f(x + ((j * 17) % 26) - 13, -26 - (j * 19) % max(20, h - 16), 2.2, C2) for j in range(9)]; [g.d(x + 4 * sn(t * 3 + j), -h - 20 - (t * 26 + j * 13) % 30, 3, VIDRO) for j in range(2)]
@obj('peneira-esponja', 200, 160, 'peneira picada', som='squish')
def _(g, t, u):
    """esponja passada na peneira vira pedacinhos; depois eles se juntam"""
    k = min(1, max(0, u - 1) * .5); g.b(-80, -66, 160, 60, VIDRO2); g.b(-76, -62, 152, 52, (70, 150, 200)); g.b(-86, -122, 172, 12, 'ouro'); [g.l('mad2', 1, (x, -110), (x, -98)) for x in range(-78, 80, 8)]; g.l('mad2', 2, (-80, -98), (80, -98)); C = (240, 196, 70); k < 1 and g.o(C, (-20, -134, 18 - 10 * k, 20, -134, 18 - 10 * k))
    for j in range(24): a = j * 2.4; r = (6 + j * 1.5); X, Y = -66 + (j * 47) % 132, -52 + (j * 19) % 38; tx, ty = r * .8 * cs(a), -34 + r * .45 * sn(a); q = min(1, max(0, u - 2) * .5); g.d(X * (1 - q) + tx * q, (Y if u > .6 else -98) * (1 - q) + ty * q, 5, C)
# ================= bichos =================
@obj('cavalo-asas', 220, 180, 'pegaso cavalo-alado', som='whoosh')
def _(g, t, u):
    """cavalo branco de asas que bate as asas e mal sai do chão"""
    C, C2, C3 = (240, 238, 246), (206, 206, 224), (120, 90, 150); k = sn(t * 6); y = 5 * max(0, k); [g.l(C2, 10, (x, -58 - y), (x + 4 * sn(t * 6 + x), -30 - y), (x - 3, -4 - y), ink=3) for x in (-38, -24, 26, 40)]; [g.b(x - 9, -9 - y, 13, 9, C3) for x in (-38, -24, 26, 40)]; g.l(C3, 9, (-48, -76 - y), (-66, -62 - y), (-72, -30 - y + 4 * sn(t * 3)), ink=3); g.o(C, (-28, -70 - y, 23, 30, -72 - y, 22)); g.o(C, (36, -82 - y, 17, 58, -122 - y, 13)); g.o(C, (60, -126 - y, 14, 84, -114 - y, 10)); [g.P(C, (54 + s, -138 - y), (62 + s, -138 - y), (58 + s, -154 - y)) for s in (-3, 5)]; [g.o(C3, (50 - j * 5, -138 + j * 13 - y, 7)) for j in range(5)]; g.z(66, -128 - y, 4.5, .3); g.f(90, -114 - y, 1.8, 'ink')
    for q, c in ((-10, C2), (0, 'white')): [g.P(c, (-4 + q - j * 4, -86 - y), (8 + q - j * 4, -88 - y), (-26 + q - j * 15, -104 - 42 * k + j * 13 * (1 if k > 0 else -.3) - y - (4 - j) * 8), (-38 + q - j * 13, -96 - 40 * k + j * 13 * (1 if k > 0 else -.3) - y - (4 - j) * 8)) for j in range(5)]
@obj('pterossauro', 230, 180, 'pterossauro quetzalcoatlus', False, 'whoosh')
def _(g, t, u):
    """pterossauro do tamanho de um aviãozinho"""
    k = sn(t * 4); C, C2, C3 = (180, 128, 90), (226, 176, 124), (130, 84, 62); [g.P(C2, (s * 8, -14), (s * 44, -34 - 20 * k), (s * 112, -8 - 46 * k), (s * 70, 10 - 14 * k), (s * 40, 22), (s * 10, 30)) for s in (-1, 1)]; [g.l(C3, 6, (s * 8, -12), (s * 44, -34 - 20 * k), (s * 110, -8 - 46 * k), ink=2) for s in (-1, 1)]; g.o(C, (0, -8, 14, 0, 28, 10)); [g.l(C, 5, (s * 6, 34), (s * 10, 56), ink=2) for s in (-1, 1)]; g.o(C, (0, -28, 9, 4, -46, 9)); g.P('ouro', (8, -56), (56, -44), (6, -38)); g.P('verm', (2, -54), (-34, -76), (-6, -44)); g.z(8, -50, 4, .3)
@obj('cachalote', 230, 130, 'cachalote', False, 'bubble')
def _(g, t, u):
    """cachalote soltando cliques"""
    C, C2 = (92, 108, 144), (140, 156, 190); y = 3 * sn(t * 1.6); g.o(C, (44, -6 + y, 40, -30, 2 + y, 26)); g.b(20, -44 + y, 62, 62, C); g.o(C, (-30, 2 + y, 24, -78, -4 + y, 9)); [g.P(C, (-76, -4 + y), (-108, -4 + s * 28 + y + 5 * sn(t * 3)), (-92, -2 + y)) for s in (-1, 1)]; g.b(26, 24 + y, 50, 8, C2); [g.r(30 + j * 9, 21 + y, 4, 6, 'white') for j in range(5)]; g.P(C, (0, 22 + y), (18, 22 + y), (-8, 46 + y)); g.z(22, 8 + y, 4, .3); [g.l(C2, 2, (34 + j * 12, -34 + y), (40 + j * 12, -18 + y)) for j in range(3)]
    n = int(t * 5) % 9; [g.l('ouro2', 4, *arco(82, -10 + y, 12 + j * 10, -.6, .6, 6), ink=1) for j in range(3) if n > j and n < 6]
@obj('marmota', 170, 160, 'cao-da-pradaria marmota', som='boop')
def _(g, t, u):
    """bichinho em pé na toca dando o alarme"""
    g.e(0, -6, 74, 14, (150, 106, 70)); g.e(0, -10, 34, 8, 'ink', None); C, C2 = (206, 156, 100), (240, 206, 156); g.o(C, (0, -34, 26, 0, -66, 21)); g.o(C2, (0, -36, 16, 0, -58, 12)); g.o(C, (0, -98, 22)); [g.d(s * 17, -112, 6, C) for s in (-1, 1)]; [g.z(s * 9, -102, 5, 0) for s in (-1, 1)]; g.d(0, -92, 4, 'ink'); g.o((150, 60, 60), (0, -82, 3 + 3 * abs(sn(t * 8)))); [g.o(C, (s * 18, -66, 6, s * 7, -56, 5)) for s in (-1, 1)]; [g.l('ouro2', 4, *arco(s * 26, -90, 8 + j * 9, -.7 if s > 0 else pi - .7, .7 if s > 0 else pi + .7, 6), ink=1) for s in (-1, 1) for j in range(3) if (int(t * 6) + j) % 3]
@obj('formiga-forte', 200, 190, 'formiga-forte', som='tap')
def _(g, t, u, carga='pedra'):
    """formiga erguendo uma pedra (ou 'carro') muito maior que ela"""
    C, C2 = (150, 66, 46), (196, 100, 70); y = 2 * sn(t * 10); [g.l('ink', 4, (x, -28), (x + s * 18, -40), (x + s * 26, 0)) for x in (-20, 0, 16) for s in (-1, 1)]; g.o(C, (-42, -32, 21)); g.o(C, (0, -32, 13)); g.o(C, (32, -44, 17)); [g.e(-42 + q, -32, 3, 14, C2, None) for q in (-8, 2)]; [g.l('ink', 3, (38, -56), (54, -72 + s * 6), (70, -66 + s * 8)) for s in (-1, 1)]; g.z(38, -46, 5, .3); [g.l('ink', 5, (30 + s * 6, -58), (22 + s * 26, -86 + y)) for s in (-1, 1)]
    if carga == 'carro': g.b(-60, -128 + y, 150, 30, 'azul'); g.P('azul2', (-36, -128 + y), (-18, -154 + y), (46, -154 + y), (64, -128 + y)); g.b(-14, -150 + y, 26, 20, VIDRO); g.b(18, -150 + y, 26, 20, VIDRO); [(g.d(x, -98 + y, 14, 'ink'), g.d(x, -98 + y, 6, 'aco')) for x in (-32, 62)]
    else: g.P((140, 136, 152), (-46, -86 + y), (74, -86 + y), (90, -126 + y), (62, -168 + y), (-10, -178 + y), (-52, -142 + y)); g.P((184, 180, 196), (-34, -140 + y), (-6, -168 + y), (40, -162 + y), (6, -138 + y), borda=None)
@obj('dino-crista', 230, 200, 'dilofossauro dino-crista', som='rumble')
def _(g, t, u, gola=0):
    """dinossauro de duas cristas; gola=1 é a versão inventada do filme"""
    C, C2, C3 = (110, 150, 92), (196, 210, 130), (76, 106, 74); y = 2 * sn(t * 3); g.l(C, 15, (-20, -84 + y), (-66, -78 + y), (-108, -92 + 6 * sn(t * 2)), ink=4); [g.l(C3, 14, (x, -70 + y), (x + 16, -40), (x - 4, -14), (x + 14, -5), ink=4) for x in (-22, 4)]; g.o(C, (-20, -84 + y, 25, 22, -92 + y, 21)); g.o(C2, (-8, -74 + y, 14, 20, -80 + y, 12)); g.o(C, (28, -104 + y, 14, 52, -140 + y, 12)); gola and [g.P(['laranja', 'ouro'][j % 2], (52, -142 + y), (52 + 50 * cs(-.2 + j * .62), -142 + 50 * sn(-.2 + j * .62) + y), (52 + 50 * cs(.42 + j * .62), -142 + 50 * sn(.42 + j * .62) + y)) for j in range(10)]
    g.o(C, (58, -150 + y, 15, 92, -146 + y, 9)); [g.P(c, *[(x0 + 19 * cs(w_), -158 + 27 * sn(w_) + y) for w_ in np.linspace(pi, 2 * pi, 12)]) for x0, c in ((56, (170, 50, 54)), (70, 'verm'))]; [g.l('ouro2', 2, (70 + 5 * j, -162 + y), (70 + 11 * j, -176 + y)) for j in (-1, 0, 1)]; g.z(62, -152 + y, 4.5, .3); g.l('ink', 2, (66, -140 + y), (98, -140 + y)); [g.P('white', (70 + j * 6, -140 + y), (75 + j * 6, -140 + y), (72 + j * 6, -134 + y), borda=None) for j in range(5)]; g.l(C, 6, (32, -88 + y), (46, -78 + y), (42, -68 + y), ink=2); [g.l(C3, 3, (-30 + j * 14, -106 + y), (-26 + j * 14, -92 + y)) for j in range(5)]
@obj('naja', 210, 180, 'naja cobra-cuspideira', som='hiss')
def _(g, t, u):
    """naja cuspindo dois jatos de veneno"""
    C, C2 = (140, 110, 70), (226, 196, 130); [g.e(-30, -12 - j * 12, 58 - j * 13, 13, C) for j in range(3)]; g.o(C, (-30, -40, 14, -26, -84, 14)); g.P(C, (-54, -112), (-40, -76), (-14, -76), (2, -112), (-10, -142), (-42, -142)); g.P(C2, (-42, -112), (-34, -80), (-18, -80), (-10, -112), (-20, -134), (-34, -134)); [g.l(C, 2, (-38 + j, -90 - j * 10), (-14 - j, -90 - j * 10)) for j in range(5)]; g.o(C, (-22, -148, 13, -4, -146, 9)); g.z(-12, -151, 4, .3); g.P((130, 40, 50), (0, -146), (10, -142), (0, -138))
    if (t * .8) % 1 < .75: k = (t * .8) % 1 / .75; [g.f(8 + 92 * k * j / 9 * 1.0, -142 + s * j * 1.6 + 12 * (k * j / 9) ** 2, 3.4 - j * .15, VDR) for j in range(10) for s in (-1, 1)]
@obj('preguica', 200, 180, 'preguica', False, 'boop')
def _(g, t, u):
    """preguiça pendurada no galho, mexendo um braço bem devagar"""
    g.l('mad2', 15, (-104, -70), (104, -78), ink=4); [g.P(VD2, (x, -78), (x + 14, -96), (x + 20, -76)) for x in (-92, 60, 82)]; C, C2, C3 = (150, 130, 104), (226, 206, 170), (96, 72, 60); a = 10 * sn(t * .5); [g.o(C, (x, -14, 14, X, -62, 9)) for x, X in ((-46, -60), (-26, -34), (30, 30 + a))]; [g.l('ouro2', 3, (X + q, -70), (X + q, -86), ink=1) for X in (-60, -34, 30 + a) for q in (-5, 0, 5)]; g.o(C, (-44, 6, 30, 22, 12, 32)); [g.l((120, 100, 80), 2, (x, 16), (x + 3, 34)) for x in range(-60, 40, 13)]; g.f(-20, 34, 5, VD2); g.f(4, 38, 4, VD2)
    g.o(C, (58, 8, 28)); g.o(C2, (62, 10, 21)); [g.o(C3, (62 + s * 11, 8, 7, 62 + s * 17, 15, 5)) for s in (-1, 1)]; [g.z(62 + s * 10, 7, 4.5, 0, pisca=int(t) % 3 == 0) for s in (-1, 1)]; g.d(62, 16, 4, 'ink'); g.l('ink', 2, *arco(62, 14, 11, .5, 2.6, 7))
@obj('leao', 230, 180, 'leao rei-da-savana', som='rumble')
def _(g, t, u, ruge=1):
    """leão na pedra soltando o rugido em ondas"""
    J, J2, O = (222, 166, 86), (246, 208, 140), (160, 84, 44); [g.o(J, (x, -48, 12, x + 2, -10, 10)) for x in (-70, -50, -6, 16)]; g.o(J, (-60, -70, 25, 6, -74, 27)); g.l(J, 6, (-82, -74), (-104, -56 + 5 * sn(t * 3)), (-108, -36), ink=3); g.d(-108, -34, 8, O); k = abs(sn(t * 3)) * ruge; [g.o(O, (28 + 36 * cs(q), -108 + 36 * sn(q), 16)) for q in np.linspace(0, 5.7, 11)]; g.o(O, (28, -108, 34)); [g.d(28 + s * 24, -136, 8, J) for s in (-1, 1)]; g.o(J, (32, -110, 26)); g.o(J2, (44, -100, 15)); [g.z(30 + s * 10 + 4, -118, 4.5, .3) for s in (-1, 1)]; g.P('mad2', (42, -108), (56, -108), (49, -101)); g.o((130, 30, 44), (46, -88 + 4 * k, 6 + 7 * k)); [g.P('white', (46 + s * 6, -94), (46 + s * 2, -94), (46 + s * 4, -86), borda=None) for s in (-1, 1)]
    if ruge: [g.l('ouro2', 4, *arco(56, -90, 22 + (t * 40 + j * 16) % 48, -.7, .7, 8), ink=1) for j in range(3)]
@obj('prega-voz', 200, 150, 'pregas-vocais corda-vocal', False, 'rumble')
def _(g, t, u, quadrada=1):
    """a prega do leão (quadrada) do lado da sua (triângulo)"""
    for x, q, n in ((-50, 0, 'VOCÊ'), (50, 1, 'LEÃO')): a = 4 * sn(t * (16 if not q else 8)); g.b(x - 44, -60, 88, 104, (150, 60, 74)); g.b(x - 36, -52, 72, 88, (60, 22, 40)); [g.P((250, 170, 170), (x + s * 36, -34), (x + s * 36, 26), (x + s * (4 + a * .5), 20), (x + s * (4 + a * .5), -28)) if q else g.P((250, 170, 170), (x + s * 36, -34), (x + s * 36, 26), (x + s * (4 + a * .5), -6)) for s in (-1, 1)]; [g.l((255, 214, 210), 2, (x + s * 32, -26), (x + s * 14, -20)) for s in (-1, 1)]; g.t(n, x, 54, 'white', 1, True)
# ================= contos =================
@cen('escadaria', 'escadaria baile palacio')
def _():
    im = _base('#241a46', (50, 44, 110), (110, 90, 170)); ep.disc(im, 226, 172, 17, (250, 244, 214)); [ep.disc(im, (k * 53) % 270, 144 + (k * 29) % 70, 1, (240, 240, 255)) for k in range(36)]
    for x, h in ((34, 96), (70, 128), (200, 128), (236, 96)): bloco(im, x - 13, 286 - h, 26, h, (150, 140, 200)); P2(im, [(x - 17, 286 - h), (x + 17, 286 - h), (x, 250 - h)], (84, 110, 200)); [bloco(im, x - 5, 298 - h + r * 24, 10, 14, (255, 220, 120)) for r in range(max(2, h // 34))]
    bloco(im, 92, 190, 86, 96, (176, 166, 220)); bloco(im, 118, 226, 34, 60, (255, 214, 120)); ep.disc(im, 135, 226, 17, (255, 214, 120)); ep.disc(im, 135, 206, 9, K['white']); ep.line(im, 135, 206, 135, 200, K['ink'], 1); ep.line(im, 135, 206, 139, 206, K['ink'], 1)
    for k in range(6): bloco(im, 70 - k * 14, 286 + k * 9, 130 + k * 28, 10, (214 - k * 6, 206 - k * 6, 236 - k * 4))
    P2(im, [(118, 286), (152, 286), (174, 340), (96, 340)], K['verm'], None); return _fim(im, '#241a46', (176, 168, 210), 'piso', 'poeira')
@obj('sapato-vidro', 210, 160, 'sapatinho cristal', som='sparkle')
def _(g, t, u, quebra=0):
    """sapato de vidro brilhando; quebra=1 estilhaça o salto"""
    g.h(0, -70, 86, VIDRO, .4); g.P(VIDRO, (-74, -112), (-56, -122), (-30, -84), (16, -44), (70, -34), (90, -14), (86, -2), (20, -2), (-18, -34), (-46, -60), (-66, -70)); g.P('white', (-62, -110), (-54, -112), (-28, -78), (14, -40), (4, -38), (-38, -72), borda=None); g.l(VIDRO2, 3, (24, -10), (80, -10))
    if quebra and u > .7: k = min(1, (u - .7) * 1.6); [g.P(VIDRO, (-62 + a * 50 * k, -34 + b * 30 * k + 20 * k * k), (-50 + a * 50 * k, -38 + b * 30 * k + 20 * k * k), (-56 + a * 54 * k, -20 + b * 30 * k + 20 * k * k)) for a, b in ((-1, -.6), (-.7, .4), (.5, .6), (.9, -.4), (-.1, .7), (.1, -1))]; [g.l('verm', 3, (-60, -66), (-60 + 34 * cs(w), -40 + 34 * sn(w))) for w in (2.4, 3.1, 3.9)]
    else: g.P(VIDRO, (-70, -74), (-48, -62), (-56, 0), (-66, 0))
    q = 10 + 3 * sn(t * 5); [(g.l('white', 3, (x - q, y), (x + q, y)), g.l('white', 3, (x, y - q), (x, y + q))) for x, y in ((-60, -114), (46, -44))]
@obj('tapete', 220, 120, 'tapete-voador tapete-magico', False, 'whoosh')
def _(g, t, u):
    """tapete ondulando no ar com franjas douradas"""
    f = lambda x: 9 * sn(x * .045 - t * 5); X = list(range(-92, 93, 8)); g.P('verm', *[(x, f(x) - 20) for x in X], *[(x + 12, f(x) + 20) for x in X[::-1]]); g.P('ouro', *[(x, f(x) - 15) for x in X[1:-1]], *[(x + 10, f(x) + 15) for x in X[1:-1][::-1]], borda=None); g.P((120, 40, 110), *[(x, f(x) - 11) for x in X[2:-2]], *[(x + 8, f(x) + 11) for x in X[2:-2][::-1]], borda=None)
    [g.P('ouro2', (x, f(x) - 8), (x + 11, f(x) + 1), (x + 4, f(x) + 9), (x - 8, f(x)), borda=None) for x in (-60, -30, 0, 30, 60)]; [g.l('ouro2', 2, (s * 92 + (6 if s > 0 else 0), f(s * 92) - 16 + j * 7), (s * 106 + (6 if s > 0 else 0), f(s * 92) - 14 + j * 7 + 3 * sn(t * 7 + j))) for s in (-1, 1) for j in range(5)]; [g.l('white', 2, (-80 + j * 40 - (t * 40) % 20, 40 + j % 2 * 8), (-60 + j * 40 - (t * 40) % 20, 40 + j % 2 * 8)) for j in range(5)]
@obj('folha-onda', 200, 120, 'folha-que-voa', som='whoosh')
def _(g, t, u):
    """folhinha de plástico presa por fios, ondulando sobre a mesa"""
    g.b(-96, -20, 192, 12, 'aco2'); [g.b(x, -8, 10, 8, 'aco0') for x in (-84, 74)]; X = list(range(-50, 51, 5)); f = lambda x: -52 + 5 * sn(x * .16 - t * 11); [g.l('aco', 2, (s * 88, -104), (s * 50, f(s * 50))) for s in (-1, 1)]; [g.b(s * 88 - 4, -110, 8, 90, 'aco') for s in (-1, 1)]; g.P('ouro', *[(x, f(x)) for x in X], *[(x + 8, f(x) + 10) for x in X[::-1]]); g.l('white', 2, *[(x, f(x) + 2) for x in X[2:-2]]); [g.P(AZ, (-34 + j * 30 - (t * 26) % 14, -32), (-22 + j * 30 - (t * 26) % 14, -36), (-22 + j * 30 - (t * 26) % 14, -28)) for j in range(4)]
# ================= jogos =================
@obj('estilingue', 170, 200, 'estilingue forquilha', som='whoosh')
def _(g, t, u):
    """estilingue gigante de madeira esticando e soltando o pássaro redondo"""
    k = (u * .55) % 1; e = min(1, k / .55); x, y = -10 - 62 * e, -128 + 34 * e
    if k > .55: q = (k - .55) / .45; x, y = -72 + 190 * q, -94 - 110 * q + 60 * q * q
    g.l('mad2', 15, (22, 0), (22, -74), (44, -142), ink=4); k < .55 and g.l((130, 50, 40), 7, (42, -132), (x, y), ink=2); g.d(x, y, 20, 'verm'); g.e(x + 3, y + 9, 12, 8, (250, 226, 200), None); [g.z(x + 6 + s * 6, y - 4, 5, .4) for s in (-1, 1)]; g.l('ink', 4, (x - 6, y - 14), (x + 6, y - 9), (x + 18, y - 14)); g.P('ouro', (x + 10, y + 1), (x + 27, y + 5), (x + 10, y + 10)); [g.P((180, 50, 50), (x - 16, y - 12 + j * 5), (x - 30, y - 18 + j * 8), (x - 18, y - 4 + j * 5)) for j in range(2)]
    k < .55 and g.l((130, 50, 40), 7, (6, -132), (x, y), ink=2); g.l('mad2', 15, (22, -74), (2, -142), ink=4); [g.b(q, -146, 16, 10, 'ouro') for q in (-6, 36)]
@obj('rampa-salto', 230, 140, 'rampa carro-que-salta', som='engine')
def _(g, t, u):
    """carro acelera na rampa e voa por cima de uma fila de ônibus"""
    k = (u * .4) % 1; g.P('aco', (-112, 0), (-52, 0), (-52, -44)); [g.l('aco0', 3, (x, 0), (x, -(x + 112) * .72)) for x in (-92, -74, -58)]; g.P('aco', (112, 0), (64, 0), (64, -34)); [(g.b(-42 + j * 34, -34, 30, 30, ['ouro', 'azul', 'ouro'][j]), g.b(-38 + j * 34, -29, 22, 10, VIDRO), g.d(-34 + j * 34, -4, 5, 'ink'), g.d(-20 + j * 34, -4, 5, 'ink')) for j in range(3)]
    if k < .25: x = -126 + 74 * k / .25; y = -8 - max(0, (x + 112) * .72); w = -.6
    else: q = (k - .25) / .75; x = -52 + 140 * q; y = -54 - 190 * q * (1 - q) + 8 * q; w = -.6 + 1.1 * q
    R = lambda a, b: (x + a * cs(w) - b * sn(w), y + a * sn(w) + b * cs(w)); g.P('verm', R(-24, 0), R(24, 0), R(24, -9), R(10, -12), R(2, -21), R(-14, -21), R(-24, -11)); g.P(VIDRO, R(-11, -12), R(7, -12), R(1, -19), R(-11, -19)); [(g.d(*R(s * 14, 1), 6, 'ink'), g.d(*R(s * 14, 1), 2.5, 'aco')) for s in (-1, 1)]; [g.f(*R(-32 - j * 9, -2 - j * 2), 6 - j, (220, 220, 230)) for j in range(4)]
@cen('trem-topo', 'trem telhado-do-trem surfista')
def _():
    im = _base('#1c2450', (120, 196, 240), (196, 234, 250)); [ep.disc(im, x, y, r, K['white']) for x, y, r in ((40, 168, 13), (56, 164, 17), (76, 170, 12), (196, 180, 12), (214, 176, 15))]
    for k, (x, w, h) in enumerate(((0, 40, 70), (44, 34, 96), (82, 46, 60), (132, 36, 88), (172, 44, 66), (220, 50, 100))): bloco(im, x, 286 - h, w, h, [(228, 130, 110), (110, 140, 200), (240, 190, 110), (130, 176, 150)][k % 4]); [bloco(im, x + 6 + c * 13, 294 - h + r * 17, 8, 9, (250, 240, 200)) for c in range(w // 14) for r in range(h // 18)]
    [bloco(im, x, 206, 6, 116, (90, 90, 110)) for x in (22, 246)]; rect(im, 0, 210, 270, 2, K['ink']); [bloco(im, 0, 286, 270, 22, (110, 160, 100)), [ep.disc(im, x, 288, 9, (90, 144, 84)) for x in range(6, 270, 22)]]; bloco(im, 0, 306, 270, 34, (206, 60, 60)); rect(im, 0, 306, 270, 5, (240, 110, 96)); [bloco(im, 14 + k * 64, 314, 40, 12, (176, 176, 190)) for k in range(4)]; return _fim(im, '#1c2450', (190, 56, 60), 'piso', 'poeira')
@obj('vento-empurra', 210, 170, 'vento-forte ventania', False, 'wind')
def _(g, t, u):
    """riscos de vento empurrando com seta e bandeira"""
    [g.l('white', 4, *[(-100 + (t * 130 + j * 47) % 110 + q * 9, -64 + j * 26 + 5 * sn(q * .7 + j + t * 3)) for q in range(9)], ink=1) for j in range(6)]; g.b(66, -80, 8, 164, 'aco'); [g.P(['verm', 'white'][j % 2], (74 + j * 9, -76 + j + 4 * sn(t * 12 + j)), (83 + j * 9, -75 + j + 4 * sn(t * 12 + j + 1)), (83 + j * 9, -46 - j + 4 * sn(t * 12 + j + 1)), (74 + j * 9, -44 - j + 4 * sn(t * 12 + j))) for j in range(4)]; x = 6 * sn(t * 6); g.P('ouro', (-60 + x, -14), (16 + x, -14), (16 + x, -32), (54 + x, 2), (16 + x, 36), (16 + x, 18), (-60 + x, 18))
@obj('tripulante', 130, 150, 'tripulante impostor', som='pop')
def _(g, t, u, cor='verm', mau=0):
    """astronautinha redondo, desenho próprio: antena, visor quadrado e botões; mau=1 mostra dentes"""
    y = 2 * abs(sn(t * 5)); [g.b(s * 18 - 13, -20, 26, 20, 'aco0') for s in (-1, 1)]; g.b(-54, -84 - y, 18, 48, 'aco'); g.o(cor, (0, -46 - y, 38, 0, -92 - y, 36)); g.l('aco', 4, (14, -126 - y), (22, -146 - y), ink=2); g.d(22, -148 - y, 6, 'ouro2' if int(t * 3) % 2 else 'laranja'); g.b(-26, -108 - y, 58, 36, 'ink'); g.b(-22, -104 - y, 50, 28, VIDRO); [g.z(4 + s * 12, -90 - y, 6, .2 * sn(t * 2)) for s in (-1, 1)]; [g.d(-8 + j * 14, -50 - y, 4, ['ouro2', VDR, 'azul2'][j]) for j in range(3)]
    if mau: g.P((110, 20, 40), (-28, -40 - y), (30, -40 - y), (22, -14 - y), (-20, -14 - y)); [g.P('white', (-26 + j * 11, -40 - y), (-15 + j * 11, -40 - y), (-20 + j * 11, -28 - y)) for j in range(5)]; [g.P('white', (-18 + j * 11, -14 - y), (-8 + j * 11, -14 - y), (-13 + j * 11, -26 - y)) for j in range(4)]
@obj('rosto-mente', 180, 170, 'mentiroso rosto', False, 'boop')
def _(g, t, u):
    """rosto suando com lupa passeando em cima"""
    g.o('sk2', (0, 0, 62)); g.P('mad2', *arco(0, -10, 65, pi, 2 * pi, 14), (58, -16), (20, -34), (-30, -30), (-58, -14)); [g.z(s * 22, -4, 10, .5 * sn(t * 2)) for s in (-1, 1)]; [g.l('ink', 4, (s * 34, -22), (s * 12, -26 + 3 * s)) for s in (-1, 1)]; g.l((190, 110, 90), 4, *[(-20 + j * 8, 34 + 3 * sn(j * 2 + t * 8)) for j in range(6)]); [g.o('azul2', (x, -30 + (t * 30 + j * 25) % 60, 4)) for j, x in enumerate((-52, 50))]; x, y = 26 * sn(t * 1.4), 8 * cs(t * 1.1); g.l('mad2', 10, (x + 22, y + 24), (x + 50, y + 58), ink=3); [g.l('ouro', 5, *arco(x, y, 30, 0, 6.3, 18), ink=2)]; g.l('white', 3, *arco(x, y, 22, 3.6, 4.6, 5))
# ================= tempo parado e bomba =================
@obj('ar-parado', 210, 160, 'moleculas-paradas tempo-parado', False, 'freeze')
def _(g, t, u):
    """moléculas do ar: andam, depois travam numa grade dura"""
    k = min(1, max(0, u - .8) * 1.4)
    for j in range(35): X, Y = -90 + (j % 7) * 30, -62 + (j // 7) * 31; a = (1 - k) * 13; x, y = X + a * sn(t * 5 + j * 2.1), Y + a * cs(t * 4.3 + j * 1.7); k >= 1 and j % 7 < 6 and g.l(VIDRO, 2, (x, y), (x + 30, y)); k >= 1 and j < 28 and g.l(VIDRO, 2, (x, y), (x, y + 31)); g.d(x - 4, y, 6, 'azul2'); g.d(x + 4, y, 6, 'azul2')
@obj('relogio-magico', 170, 190, 'amuleto relogio-parado', False, 'magic')
def _(g, t, u):
    """amuleto-relógio com anéis de runas, desenho próprio, e o ponteiro travado"""
    [g.l(VD2, 3, *arco(0, 0, r, t * v, t * v + 5.2, 22), ink=1) for r, v in ((82, .6), (70, -.8))]; g.h(0, 0, 80, VD2, .4); [g.P(VD2, (76 * cs(a) - 4, 76 * sn(a)), (76 * cs(a), 76 * sn(a) - 6), (76 * cs(a) + 4, 76 * sn(a)), (76 * cs(a), 76 * sn(a) + 6)) for a in np.linspace(t * .6, t * .6 + 5.5, 8)]; g.d(0, 0, 54, 'ouro'); g.d(0, 0, 44, (240, 232, 206)); [g.r(37 * cs(a) - 2, 37 * sn(a) - 2, 4, 4, 'ink') for a in np.linspace(0, 5.76, 12)]; a = min(t * 3, 4.) + (.06 * sn(t * 30)); g.l('ink', 5, (0, 0), (30 * cs(a), 30 * sn(a))); g.l('verm', 3, (0, 0), (34 * cs(1.2), 34 * sn(1.2))); g.d(0, 0, 6, 'ouro2')
@obj('cogumelo-bomba', 200, 200, 'explosao-atomica cogumelo', som='boom')
def _(g, t, u):
    """nuvem de bomba em forma de cogumelo, ao longe"""
    k = min(1, u * .8); y = -60 - 74 * k; g.h(0, y, 120 * k, 'ouro2', .6); g.o((200, 110, 70), (0, -8, 26, 0, y, 20)); [g.o((230, 140, 80), (x * k, y + 6 + 3 * sn(t * 2 + x), 26)) for x in (-56, -30, 30, 56)]; [g.o((250, 190, 110), (x * k, y - 20 + 3 * sn(t * 2.4 + x), 28)) for x in (-34, 0, 34)]; [g.f(x * k, y - 26, 9, (255, 236, 190)) for x in (-26, 6, 38)]; [g.o((206, 170, 140), (x * k, -4, 15)) for x in (-84, -58, -30, 30, 58, 84)]
@obj('geladeira-voa', 200, 170, 'geladeira-voadora', False, 'whoosh')
def _(g, t, u):
    """geladeira antiga rolando no ar"""
    w = t * 3.2; R = lambda a, b: (a * cs(w) - b * sn(w), a * sn(w) + b * cs(w)); g.P((190, 226, 220), R(-34, -58), R(34, -58), R(34, 58), R(-34, 58)); g.P((222, 246, 240), R(-28, -52), R(28, -52), R(28, -22), R(-28, -22), borda=None); g.l('ink', 3, R(-34, -16), R(34, -16)); [g.l('aco0', 5, R(22, a), R(22, b), ink=2) for a, b in ((-42, -26), (-6, 18))]; g.P('verm', R(-22, -46), R(-4, -46), R(-4, -38), R(-22, -38)); [g.f(-88 + j * 16, 60 - j * 9 + 5 * sn(t * 6 + j), 9 - j, (214, 190, 160)) for j in range(6)]
@cen('savana', 'savana pedra-do-rei')
def _():
    im = _base('#4a1e2a', (250, 150, 80), (255, 216, 130)); ep.disc(im, 196, 206, 32, (255, 240, 180)); P2(im, [(0, 240), (60, 224), (140, 238), (270, 220), (270, 290), (0, 290)], (206, 130, 80), None)
    P2(im, [(-10, 270), (10, 214), (92, 196), (124, 204), (70, 226), (64, 270)], (150, 90, 74)); [rect(im, x, y, 26, 2, (112, 64, 60)) for x, y in ((18, 226), (30, 244), (44, 214))]
    for x, y, s in ((226, 262, 1.), (150, 252, .6)): rect(im, x, y - 34 * s, 5 * s, 36 * s, (96, 56, 44)); P2(im, [(x - 34 * s, y - 32 * s), (x - 16 * s, y - 48 * s), (x + 24 * s, y - 48 * s), (x + 40 * s, y - 32 * s)], (92, 120, 62))
    rect(im, 0, 268, 270, 72, (222, 170, 90)); [ep.line(im, (k * 37) % 270, 286 + (k * 13) % 44, (k * 37) % 270 + 3, 276 + (k * 13) % 44, (176, 124, 60), 1) for k in range(50)]; return _fim(im, '#4a1e2a', (222, 170, 90), 'areia', 'poeira')
@cen('guiche', 'guiche reparticao')
def _():
    im = _base('#1e3040', (196, 214, 206), (226, 236, 226)); [rect(im, 0, y, 270, 1, (170, 192, 184)) for y in range(150, 286, 17)]; bloco(im, 14, 152, 84, 30, (60, 110, 90)); ep.draw_text(im, 'SENHA 847', 26, 162, (255, 224, 120), 1); bloco(im, 196, 152, 40, 40, K['white']); ep.disc(im, 216, 172, 16, K['white']); ep.line(im, 216, 172, 216, 160, K['ink'], 2); ep.line(im, 216, 172, 225, 176, K['ink'], 2)
    for x in (112, 150): bloco(im, x, 156, 30, 40, [(230, 190, 120), (160, 190, 220)][x > 120]); rect(im, x + 5, 163, 20, 2, (90, 90, 110)); rect(im, x + 5, 170, 14, 2, (90, 90, 110))
    bloco(im, 0, 262, 270, 14, (176, 120, 78)); bloco(im, 0, 276, 270, 64, (140, 92, 62)); [bloco(im, 8 + k * 66, 286, 56, 40, (158, 106, 70)) for k in range(4)]; return _fim(im, '#1e3040', (150, 160, 170), 'piso', 'poeira')
@obj('galinha', 150, 140, 'galinha', som='pop')
def _(g, t, u):
    """galinha ciscando"""
    k = 10 * max(0, sn(t * 4)); C, C2 = (246, 240, 226), (222, 206, 186); [g.l('laranja', 4, (x, -30), (x, -4), (x + 9, -2), ink=1) for x in (-14, 8)]; g.o(C, (-14, -52, 32, 10, -50, 28)); [g.P(C2, (-38 - j * 4, -62 + j * 9), (-66 + j * 3, -82 + j * 10), (-42 - j * 2, -46 + j * 8)) for j in range(3)]; g.o(C2, (-14, -50, 17, 4, -46, 11)); g.o(C, (28, -66, 15, 38 + k * .7, -98 + k * 2, 13)); x, y = 38 + k * .7, -98 + k * 2; [g.d(x - 6 + j * 6, y - 15 + abs(j - 1) * 3, 5, 'verm') for j in range(3)]; g.P('ouro', (x + 10, y - 4), (x + 28, y + 2), (x + 10, y + 7)); g.o('verm', (x + 11, y + 13, 4)); g.z(x + 4, y - 3, 4.5, .4)
@obj('quebra-cabeca', 190, 150, 'quebra-cabeca', False, 'tap')
def _(g, t, u):
    """peças de quebra-cabeça espalhadas que não se encaixam"""
    for j in range(8):
        x, y = -66 + (j % 4) * 44 + 7 * sn(t * 1.6 + j * 2), -34 + (j // 4) * 62 + 7 * cs(t * 1.4 + j); c = ['verm', 'azul', 'ouro', VD2][(j * 3) % 4]; a = .3 * sn(t + j * 1.3); R = lambda p, q: (x + p * cs(a) - q * sn(a), y + p * sn(a) + q * cs(a)); g.P(c, R(-15, -15), R(15, -15), R(15, 15), R(-15, 15)); g.d(*R(17, 0), 6, c); g.d(*R(0, -17), 6, c); g.f(*R(-13, 0), 5, 'ink'); g.f(*R(0, 13), 5, 'ink'); g.l('white', 2, R(-11, -11), R(4, -11))
@obj('arraia-voa', 220, 130, 'arraia raia', False, 'bubble')
def _(g, t, u):
    """arraia nadando com a borda ondulando"""
    k = lambda x: 11 * sn(t * 4 - abs(x) * .04); C, C2 = (84, 116, 164), (130, 164, 206); X = [100, 76, 48, 22, 0, -22, -48, -76, -100]; g.l(C, 5, (0, 30), (6 * sn(t * 3), 58), (12 * sn(t * 3 + 1), 74), ink=2); g.P(C, *[(x, -34 + abs(x) * .3 + k(x)) for x in X], *[(x, 34 - abs(x) * .3 + k(x)) for x in X[::-1]]); g.P(C2, (-34, -14), (0, -26), (34, -14), (22, 14), (0, 26), (-22, 14), borda=None); [g.d(s * 14, -28 + k(14), 6, C) for s in (-1, 1)]; [g.z(s * 14, -30 + k(14), 4, 0) for s in (-1, 1)]; [g.f((j * 37) % 60 - 30, -8 + (j * 11) % 24, 2.4, 'white') for j in range(7)]

# ================= peças de apoio da onda 5 =================
@obj('acucar', 170, 170, 'açúcar', som='pop')
def _(g, t, u):
    """pote de açúcar com torrões e uma colher derramando"""
    g.b(-46, -96, 92, 96, (206, 226, 240)); g.P('branco', (-42, -70), (-20, -80), (4, -72), (26, -82), (42, -70), (42, -4), (-42, -4), borda=None); [g.f((j * 37) % 76 - 38, -64 + (j * 23) % 56, 1.8, (214, 220, 232)) for j in range(26)]; g.b(-52, -108, 104, 14, 'verm'); g.b(-32, -52, 64, 24, (250, 240, 214)); g.t('AÇÚCAR', 0, -46, 'ink', 1); g.r(-42, -92, 6, 82, 'white'); [g.b(50 + (j % 2) * 16 - (j // 2) * 8, -16 - (j // 2) * 15, 15, 15, 'white') for j in range(3)]
    a = 3 * sn(t * 3); g.l('aco', 6, (24, -158 + a), (-14, -136 + a), ink=2); g.e(-22, -132 + a, 15, 9, 'aco'); g.e(-22, -135 + a, 12, 6, 'white', None); [g.f(-32 + sn(j * 3) * 5, -124 + ((t * 46 + j * 9) % 18), 2.2, 'white') for j in range(5)]
@obj('balao-pele', 200, 150, 'balão-pele', False, 'pop')
def _(g, t, u):
    """corte da pele com um balãozinho enchendo embaixo e a pele nova em cima"""
    k = .3 + .7 * (1 - math.exp(-1.2 * u)); h = 46 * k; X = [-88 + j * 11 for j in range(17)]; T = [(x, -8 - h * max(0, 1 - (x / 58) ** 2)) for x in X]; g.b(-90, 34, 180, 26, (236, 150, 140)); [g.l((206, 104, 100), 2, (-84, 40 + j * 7), (84, 40 + j * 7)) for j in range(3)]; g.P((250, 206, 170), *T, (88, 34), (-88, 34)); g.P((250, 220, 130), *[(x, y + 14) for x, y in T], (88, 34), (-88, 34), borda=None); g.e(0, 32 - h * .55, 50, 6 + h * .62, 'azul'); g.e(-16, 24 - h * .8, 14, 3 + h * .14, (190, 220, 255), None); g.l('azul2', 4, (46, 30), (78, 20), (84, -40), ink=2); g.b(76, -66, 16, 30, 'white'); g.r(79, -48 + 0 * k, 10, 10, 'azul'); g.l('aco', 4, (84, -66), (84, -78 - 6 * (1 - k)), ink=2); [g.P(VD2, (x - 7, -14 - h - 8 - 3 * sn(t * 4)), (x, -28 - h - 3 * sn(t * 4)), (x + 7, -14 - h - 8 - 3 * sn(t * 4))) for x in (-22, 0, 22)]
@obj('caderno-receita', 170, 180, 'receita caderno-vovó', som='tap')
def _(g, t, u, nome='RECEITAS'):
    """caderno aberto de receitas com bolo desenhado, linhas escritas e lápis"""
    g.b(-80, -112, 160, 112, 'verm'); g.b(-74, -108, 72, 100, (250, 244, 224)); g.b(2, -108, 72, 100, (250, 244, 224)); [g.d(0, -100 + j * 16, 4, 'aco') for j in range(6)]; g.t(nome, -38, -102, 'verm', 1); [g.l((150, 170, 210), 1, (-68, -84 + j * 12), (-8, -84 + j * 12)) for j in range(6)]; [g.l('ink', 2, *[(-66 + q * 4, -87 + j * 12 + 2 * sn(q * 2.1 + j)) for q in range(6 + (j * 5) % 8)]) for j in range(min(6, 1 + int(u * 2.5)))]
    g.b(14, -52, 48, 24, (226, 160, 110)); g.b(14, -64, 48, 12, (250, 200, 214)); [g.d(20 + j * 12, -66, 5, 'verm') for j in range(4)]; g.t('BOLO', 38, -90, 'ink', 1); a = 4 * sn(t * 8); g.l('ouro', 8, (-20 + a, -40), (6 + a, -128), ink=3); g.P((236, 200, 150), (-24 + a, -42), (-15 + a, -40), (-23 + a, -28)); g.d(8 + a, -132, 5, (240, 130, 150))
@obj('esponja-pia', 180, 150, 'esponja-cozinha', som='squish')
def _(g, t, u):
    """esponja de lavar louça amarela e verde, com espuma"""
    k = 4 * sn(t * 4); g.b(-70, -44 + k, 140, 44 - k, 'ouro'); g.b(-70, -62 + k, 140, 20, VD2); [g.e(-58 + (j * 29) % 118, -34 + k * .6 + (j * 13) % 28, 4 + j % 3, 3 + j % 2, (206, 150, 40), None) for j in range(15)]; [g.l((40, 120, 70), 2, (-64 + j * 11, -58 + k), (-58 + j * 11, -48 + k)) for j in range(12)]; g.r(-66, -40 + k, 132, 4, (255, 236, 150)); [g.d(-64 + j * 21 + 4 * sn(t + j), -72 + k - (j * 7) % 16, 8 + (j * 5) % 8, (232, 244, 255)) for j in range(7)]; [g.d(-50 + j * 34, -104 - ((t * 20 + j * 13) % 34), 4 + j % 3, (206, 232, 255)) for j in range(4)]
@obj('vidro-racha', 190, 130, 'vidro-quebra', False, 'crack')
def _(g, t, u):
    """barra de vidro apoiada em dois pés: a mão empurra no meio, ela verga e racha"""
    k = (u * .5) % 1; f = min(1, k / .5) * 9; q = max(0, k - .5) * 2; V = (170, 214, 240); [g.P('aco2', (s * 74 - 14, 58), (s * 74 + 14, 58), (s * 74, 14)) for s in (-1, 1)]
    if q <= 0: g.P(V, *[(-88 + j * 22, 2 + f * (1 - ((-88 + j * 22) / 88) ** 2)) for j in range(9)], *[(88 - j * 22, 14 + f * (1 - ((88 - j * 22) / 88) ** 2)) for j in range(9)]); g.l('white', 2, (-70, 5), (-30, 6 + f * .7)); g.l('verm', 2, (0, 24 + f), (-4, 16 + f), (3, 10 + f))
    else: [g.P(V, (s * 88, 2), (s * 88, 14), (s * 6, 26 + 40 * q), (s * 10, 12 + 40 * q)) for s in (-1, 1)]; [g.P('white', (x + s_ * 30 * q, 20 + y * q), (x + 7 + s_ * 30 * q, 24 + y * q), (x + 1 + s_ * 30 * q, 31 + y * q)) for x, y, s_ in ((-14, 30, -1), (-4, -30, -1), (6, 24, 1), (14, -24, 1), (0, 44, 0))]
    y = -12 + f + 10 * q; g.P('ouro', (-14, y - 26), (14, y - 26), (0, y)); g.b(-7, y - 54, 14, 28, 'ouro')
@obj('box-banheiro', 180, 190, 'box chuveiro-vidro', som='splash')
def _(g, t, u):
    """box de vidro com chuveiro ligado e azulejo"""
    g.b(-80, -180, 160, 180, (214, 232, 236)); [g.l((176, 204, 214), 1, (-78, -160 + j * 20), (78, -160 + j * 20)) for j in range(8)]; [g.l((176, 204, 214), 1, (-60 + j * 20, -178), (-60 + j * 20, -4)) for j in range(7)]; g.l('aco2', 6, (-66, -156), (-36, -164), ink=2); g.P('aco', (-50, -156), (-22, -156), (-30, -168), (-42, -168)); [g.l((110, 180, 240), 2, (-50 + j * 5, -150 + ((t * 120 + j * 37) % 130)), (-51 + j * 5, -140 + ((t * 120 + j * 37) % 130))) for j in range(7)]; g.b(-84, -8, 168, 8, 'aco2'); g.b(-6, -176, 84, 170, (184, 220, 240)); [g.P((226, 244, 255), (8 + j * 26, -170), (20 + j * 26, -170), (0 + j * 26, -14), (-4 + j * 22, -14), borda=None) for j in range(2)]; g.b(6, -100, 8, 30, 'aco2'); g.b(-6, -180, 88, 8, 'aco2')
@obj('bebe-chora', 160, 160, 'bebê choro', som='pop')
def _(g, t, u):
    """rosto redondo de bebê chorando alto, com ondas de som"""
    k = abs(sn(t * 6)) * 6; S = (250, 206, 170); [g.o(S, (s * 54, -66, 12)) for s in (-1, 1)]; g.o(S, (0, -66, 54)); g.o((236, 156, 140), (-32, -50, 9)); g.o((236, 156, 140), (32, -50, 9)); g.l('mad2', 5, (-4, -118), (4, -130), (14, -124), ink=2); [g.l('ink', 4, (s * 32, -84), (s * 14, -76), (s * 32, -72)) for s in (-1, 1)]; g.e(0, -38, 22, 12 + k, (120, 30, 44)); g.e(0, -30 + k * .6, 13, 5, (240, 120, 130), None); [g.f(s * 40, -62 + ((t * 40 + j * 16) % 46), 4, (120, 190, 250)) for s in (-1, 1) for j in range(2)]; [g.l('ouro', 3, *[(s * (66 + q * 11 + 4 * cs(a)), -60 + (18 + q * 5) * a) for a in (-1, -.5, 0, .5, 1)], ink=1) for s in (-1, 1) for q in range(2) if (t * 3) % 2 > q * .7]
@obj('som-grosso', 200, 170, 'som-grave grave', False, 'boom')
def _(g, t, u):
    """o som grave passa pelo mato, o agudo morre no meio do caminho"""
    [(g.b(x - 4, -6 + d, 8, 26, 'mad2'), g.o(VD2, (x, -20 + d, 17), (x - 9, -8 + d, 11), (x + 9, -8 + d, 11))) for d in (-26, 50) for x in (-6, 22)]; g.l('azul', 6, *[(-90 + j * 5, -34 + 17 * sn(j * .42 - t * 5)) for j in range(37)], ink=2); g.l('ouro', 4, *[(-90 + j * 3, 42 + 11 * sn(j * 1.7 - t * 14) * max(.02, 1 - j / 34)) for j in range(35)], ink=2); g.t('GROSSO', -52, -74, 'white', 1, True); g.t('FININHO', -50, 12, 'white', 1, True); g.P(VD2, (84, -46), (98, -34), (84, -22)); g.l('verm', 5, (30, 34), (46, 50), ink=2); g.l('verm', 5, (46, 34), (30, 50), ink=2)
@obj('queda-tela', 190, 180, 'tela-mede', som='tap')
def _(g, t, u):
    """celular deitado com o jogo: o pássaro cai e a régua mede a queda"""
    g.b(-92, -132, 184, 118, (34, 38, 56)); g.r(-80, -124, 160, 102, (150, 210, 246)); g.r(-80, -40, 160, 18, (110, 190, 90)); [g.o('white', (x, y, 7), (x + 11, y + 1, 9), (x + 22, y, 6)) for x, y in ((-60, -110), (14, -102))]; g.d(86, -74, 3, 'aco'); k = (u * .5) % 1; P_ = [(-56 + 104 * q, -66 - 90 * q + 118 * q * q) for q in [j / 9 for j in range(10)]]; [g.f(*p, 2.4, 'white') for j, p in enumerate(P_) if j / 9 <= k]; x, y = -56 + 104 * k, -66 - 90 * k + 118 * k * k; g.d(x, y, 10, 'verm'); g.z(x + 4, y - 3, 3.4, .4); g.P('ouro', (x + 8, y), (x + 17, y + 3), (x + 8, y + 6)); g.b(56, -118, 16, 78, 'ouro'); [g.l('ink', 1, (56, -112 + j * 9), (62 + 4 * (j % 2), -112 + j * 9)) for j in range(8)]; g.l('verm', 2, (x, y), (56, y))
@obj('passaro-bola', 170, 160, 'pássaro bola-ave', som='pop')
def _(g, t, u):
    """pássaro vermelho redondo e pesado, bravo"""
    k = 3 * sn(t * 4); g.P((170, 40, 48), (-52, -78), (-86, -98), (-78, -78), (-90, -64), (-54, -58)); g.o('verm', (0, -62 + k * .4, 58)); g.e(8, -30, 38, 22, (250, 226, 200), None); g.P('verm', (-10, -116), (-16, -144 + k), (2, -128), (12, -148 + k), (18, -114)); [g.z(14 + s * 17, -76, 14, .4) for s in (-1, 1)]; g.l((120, 26, 36), 6, (-16, -98), (10, -90)); g.l((120, 26, 36), 6, (48, -98), (22, -90)); [g.f(-4 + (j * 17) % 30, -36 + (j * 7) % 18, 2.2, (214, 170, 130)) for j in range(6)]; g.P('ouro', (14, -66), (56, -54), (14, -44)); g.l('ink', 2, (16, -55), (48, -54)); g.o((180, 40, 50), (-26, -44, 16, -44, -34 + k, 9)); [g.l('laranja', 6, (x, -6), (x + 10, -2), ink=2) for x in (-14, 14)]
@obj('quadro-pistas', 200, 180, 'pistas prova', som='tap')
def _(g, t, u):
    """quadro de cortiça com fotos, papéis e fio vermelho ligando as pistas"""
    g.b(-96, -168, 192, 158, 'mad2'); g.r(-88, -160, 176, 142, (208, 160, 108)); [g.f((j * 53) % 170 - 85, -156 + (j * 31) % 134, 1.6, (176, 128, 82)) for j in range(40)]; Q = [(-58, -128), (4, -138), (60, -118), (-44, -60), (22, -54)]; n = min(5, 1 + int(u * 3)); [(g.b(x - 19, y - 14, 38, 40, 'white'), g.r(x - 15, y - 10, 30, 22, ['azul', (150, 210, 246), 'ouro', VD2, (226, 160, 180)][j])) for j, (x, y) in enumerate(Q[:n])]; n > 0 and (g.d(-58, -122, 6, 'sk2'), g.b(-66, -116, 16, 8, 'verm')); n > 1 and g.o((90, 60, 40), (0, -130, 5), (9, -124, 4)); n > 2 and (g.d(60, -117, 8, 'white'), g.l('ink', 2, (60, -117), (60, -122)), g.l('ink', 2, (60, -117), (64, -115))); n > 3 and g.t('?', -44, -66, 'white', 2, True); n > 4 and g.P('mad', (14, -46), (22, -62), (30, -46)); n > 1 and g.l('verm', 2, *[(x, y - 14) for x, y in Q[:n]], ink=1); [g.d(x, y - 14, 4, 'verm') for x, y in Q[:n]]
@obj('pilha-papel', 170, 180, 'pesquisas papelada', som='tap')
def _(g, t, u):
    """pilha alta de pesquisas com marcadores coloridos"""
    n = min(13, 2 + int(u * 9)); [(g.b(-58 + 7 * sn(j * 2.3), -11 - j * 10, 116, 11, ['white', (240, 234, 214), (226, 234, 246)][j % 3]), g.r(-54 + 7 * sn(j * 2.3), -7 - j * 10, 60 + (j * 13) % 40, 2, (150, 160, 184)), g.b(50 + 7 * sn(j * 2.3), -9 - j * 10, 13, 6, ['verm', 'ouro', 'azul', VD2][j % 4])) for j in range(n)]; y = -12 - n * 10; g.b(-46, y - 12, 92, 12, (240, 234, 214)); g.t('ESTUDO', 0, y - 10, 'ink', 1); a = 6 * sn(t * 2); g.d(30 + a, y - 30, 15, (190, 226, 246), 'ink'); g.l('mad', 6, (20 + a, y - 20), (6 + a, y - 8), ink=2)
@obj('distintivo', 150, 170, 'polícia distintivo-polícia', False, 'tap')
def _(g, t, u):
    """distintivo de polícia dourado com estrela e brilho"""
    a = 3 * sn(t * 2); g.P('ouro', (-54, -62 + a), (-28, -54 + a), (0, -76 + a), (28, -54 + a), (54, -62 + a), (50, 14 + a), (0, 72 + a), (-50, 14 + a)); g.P('azul2', (-42, -46 + a), (0, -58 + a), (42, -46 + a), (38, 10 + a), (0, 54 + a), (-38, 10 + a)); g.P('ouro', *[((32 if j % 2 == 0 else 13) * cs(-math.pi / 2 + j * math.pi / 5), -6 + a + (32 if j % 2 == 0 else 13) * sn(-math.pi / 2 + j * math.pi / 5)) for j in range(10)]); g.d(0, -6 + a, 7, 'verm'); q = ((t * .5) % 1) * 130 - 65; abs(q) < 40 and g.l('white', 3, (q - 6, -34 + a), (q - 16, 6 + a)); [g.f(s * 44, -52 + a, 3, 'white') for s in (-1, 1)]
@obj('moeda-gira', 150, 190, 'moeda-ar', som='coin')
def _(g, t, u):
    """moeda girando no ar em cima do dedão"""
    y = -112 - 36 * abs(sn(t * 2.4)); w = abs(cs(t * 9)); g.o('sk2', (-46, -14, 18, 4, -20, 17), (4, -20, 15, 14, -48, 11)); g.o('sk2', (-10, -10, 12, 22, -8, 11)); g.e(15, -56, 7, 8, (255, 224, 200)); g.b(-84, -34, 40, 34, 'azul2'); g.e(14, y, 5 + 27 * w, 32, 'ouro'); w > .35 and (g.e(14, y, 22 * w, 25, (255, 226, 130)), g.t('54' if cs(t * 9) > 0 else '46', 14, y - 7, 'ink', 2)); [g.l('white', 2, (14 + s * 40, y - 8), (14 + s * 50, y - 14)) for s in (-1, 1)]
@obj('chapa-fina', 200, 150, 'chapa chumbo', False, 'laser')
def _(g, t, u):
    """raios amarelos batem numa chapa fina de chumbo: uns param, muitos passam"""
    g.b(-8, -66, 14, 132, (104, 110, 128)); g.r(-5, -62, 3, 124, (160, 168, 186)); g.t('CHUMBO', 0, 72, 'white', 1, True)
    for j in range(7):
        y = -56 + j * 19; q = (t * .9 + j * .37) % 1; L_ = 86 if j % 3 else -14; x = -92 + (L_ + 92) * q; g.l('ouro', 4, (max(-92, x - 26), y), (max(-84, x - 13), y + 4), (x, y), ink=1); j % 3 == 0 and q > .85 and g.h(-12, y, 12, 'ouro', .6)
    g.o('sk2', (74, -26, 11)); g.b(64, -14, 20, 34, 'azul'); g.b(65, 20, 8, 26, 'ink'); g.b(76, 20, 8, 26, 'ink')
@obj('ovo-lata', 170, 180, 'ovo-na-lata lata', som='clank')
def _(g, t, u):
    """lata que cai com um ovo dentro: a lata chega inteira, o ovo não"""
    k = (u * .45) % 1; y = -70 * max(0, 1 - (k / .4) ** 2) if k < .4 else 0; q = k >= .4; g.b(-46, y - 104, 92, 104, 'aco'); g.r(-38, y - 92, 76, 84, (58, 70, 96)); [g.r(-46, y - 104 + j * 96, 92, 6, 'aco2') for j in range(2)]; g.t('CORTE', 0, y - 120, 'white', 1, True)
    if q: g.e(0, -14, 32, 7, 'white'); g.e(4, -17, 12, 7, 'ouro'); [g.P((250, 232, 206), (x, -20), (x + 12, -34), (x + 16, -18)) for x in (-32, 16)]; [g.l('ouro', 3, (s * 54, -8), (s * 68, -18), ink=1) for s in (-1, 1)]
    else: g.e(0, y - 40, 19, 25, (250, 232, 206)); g.e(-6, y - 48, 5, 8, 'white', None); [g.l('white', 2, (x, y - 134), (x, y - 118)) for x in (-26, 26)]
@obj('geladeira-trinco', 160, 210, 'geladeira-antiga', som='clank')
def _(g, t, u):
    """geladeira antiga arredondada com trinco de metal que trava por fora"""
    C = (186, 226, 214); g.o(C, (-34, -160, 24, 34, -160, 24), (-40, -30, 18, 40, -30, 18)); g.b(-58, -160, 116, 134, C); g.r(-54, -122, 108, 4, (120, 168, 160)); g.l('white', 5, (-46, -166), (-46, -34)); g.b(-26, -168, 52, 14, 'aco'); g.t('POLAR', 0, -165, 'ink', 1); a = 5 * abs(sn(t * 3)); g.b(24, -96, 26, 40, 'aco2'); g.l('aco', 10, (38, -84), (6 - a, -72), ink=3); g.d(38, -84, 7, 'aco'); g.b(48, -88, 14, 24, (120, 126, 144)); g.l('verm', 4, *[(37 + 34 * cs(q * math.pi / 8), -76 + 34 * sn(q * math.pi / 8)) for q in range(17)]); [g.b(x, -14, 16, 14, 'ink') for x in (-46, 30)]
def _vagao(g, x, y, c, s=1):
    g.b(x - 84, y - 62, 168, 54, c); g.r(x - 84, y - 26, 168, 7, 'white'); [g.b(x - 74 + j * 32, y - 54, 22, 20, (170, 220, 246)) for j in range(4)]; g.b(x + s * 66 - 15, y - 54, 30, 24, (60, 80, 120)); g.d(x + s * 76, y - 14, 5, 'ouro'); [g.d(x + q, y - 5, 8, 'ink') for q in (-60, -38, 38, 60)]
@obj('metro', 200, 170, 'metrô vagão trem-metrô', som='whoosh')
def _(g, t, u):
    """vagão de metrô moderno correndo no trilho, com fio em cima"""
    k = 1.5 * sn(t * 14); g.b(-96, -6, 192, 6, 'aco2'); [g.r(-96 + ((j * 24 - t * 90) % 192), 0, 12, 4, 'mad2') for j in range(8)]; _vagao(g, 0, -8 + k, 'verm'); g.b(-22, -78 + k, 44, 9, (120, 126, 144)); g.l('aco', 4, (-14, -78 + k), (8, -102), (-8, -122), ink=2); g.l('ink', 3, (-98, -124), (98, -124)); [g.l('white', 2, (-96 + (j * 41) % 60, -100 + j * 13), (-70 + (j * 41) % 60, -100 + j * 13)) for j in range(3)]
@obj('metro-cruza', 200, 180, 'trens-cruzam', som='whoosh')
def _(g, t, u):
    """dois trens em sentidos opostos com as velocidades somando"""
    k = (t * .7) % 1; [(s > 0 and g.P(c, (s * -26, y - 9), (s * 6, y - 9), (s * 6, y - 18), (s * 28, y), (s * 6, y + 18), (s * 6, y + 9), (s * -26, y + 9)), _vagao(g, 0, b, c2, s)) for s, y, b, c, c2 in ((1, -154, -84, 'ouro', 'azul'), (-1, -28 + 100, -2, 'ouro', 'verm')) if b]; g.t('80', -58, -162, 'white', 2, True); g.t('+ 80', 60, -162, 'white', 2, True); [g.l('white', 2, (-90 + 150 * k, -72 + j * 74), (-66 + 150 * k, -72 + j * 74)) for j in range(1)]
@obj('fio-trem', 200, 200, 'fio-elétrico', som='zap')
def _(g, t, u):
    """teto do trem embaixo do fio de alta tensão com o arco elétrico pulando"""
    g.b(-96, -46, 192, 46, 'verm'); g.b(-96, -54, 192, 10, (150, 156, 174)); [g.b(-78 + j * 60, -66, 36, 13, 'aco2') for j in range(3)]; g.b(76, -190, 12, 146, 'aco2'); g.l('aco', 5, (82, -176), (20, -176), ink=2); [g.d(44 + j * 9, -170, 6, (150, 90, 60)) for j in range(3)]; g.l('ink', 4, (-98, -158), (98, -158)); g.b(-84, -138, 44, 34, 'ouro'); g.P('ink', (-64, -134), (-72, -118), (-64, -118), (-68, -108), (-54, -124), (-62, -124), (-56, -134), borda=None)
    if (t * 3) % 1 < .75: P_ = [(8 + (0 if j in (0, 6) else 12 * sn(j * 7 + int(t * 12) * 3)), -156 + j * 15) for j in range(7)]; g.h(8, -110, 46, (160, 210, 255), .5); g.l((150, 210, 255), 7, *P_); g.l('white', 3, *P_)
@obj('celular-jogo', 130, 200, 'jogo celular-game', som='pop')
def _(g, t, u):
    """celular em pé com um joguinho de corrida em três trilhos"""
    g.b(-50, -190, 100, 190, (34, 38, 56)); g.r(-42, -174, 84, 152, (130, 206, 246)); g.P((206, 160, 110), (-14, -130), (14, -130), (42, -22), (-42, -22), borda=None); [g.l((120, 90, 70), 2, (x * .3, -130), (x, -22)) for x in (-40, -14, 14, 40)]; [g.l((150, 112, 80), 2, (-(14 + 28 * q), -130 + 108 * q), (14 + 28 * q, -130 + 108 * q)) for q in [(((t * .9) + j / 5) % 1) ** 1.6 for j in range(5)]]; [g.b(-42 + j * 17, -152 - (j * 13) % 14, 15, 24 + (j * 13) % 14, [(236, 120, 110), 'ouro', (120, 190, 130), (150, 140, 220), (236, 150, 90)][j]) for j in range(5)]; q = (t * .6) % 1; g.b(-24 - 10 * q, -128 + 50 * q, 14 + 16 * q, 14 + 20 * q, 'azul'); [g.d(9 + 14 * p, -120 + 84 * p, 2 + 5 * p, 'ouro') for p in [((t * .8) + j / 3) % 1 for j in range(3)]]; y = -44 - 12 * abs(sn(t * 6)); g.b(-7, y - 16, 14, 18, 'verm'); g.d(0, y - 24, 8, 'sk2'); g.r(-8, y - 32, 16, 6, 'azul2'); g.t('9.810', 14, -170, 'white', 1, True); g.d(0, -10, 6, 'aco')
@obj('carro-bico', 200, 180, 'carro-cai', False, 'whoosh')
def _(g, t, u):
    """carro no ar girando de bico pra baixo, com o motor pesado destacado"""
    a = .75 * (1 - math.exp(-1.4 * u)) + .05 * sn(t * 3); R = lambda p, q: (p * cs(a) - q * sn(a), p * sn(a) + q * cs(a)); g.P('verm', *[R(*p) for p in ((-72, 14), (-74, -8), (-46, -12), (-30, -36), (16, -36), (32, -12), (66, -6), (72, 14))]); g.P((180, 224, 246), *[R(*p) for p in ((-36, -13), (-25, -31), (-7, -31), (-7, -13))]); g.P((180, 224, 246), *[R(*p) for p in ((-1, -13), (-1, -31), (13, -31), (24, -13))]); [(g.d(*R(x, 16), 15, 'ink'), g.d(*R(x, 16), 7, 'aco')) for x in (-44, 42)]; x, y = R(50, -2); g.b(x - 14, y - 11, 28, 22, 'aco2'); g.t('MOTOR', x, y - 4, 'white', 1, True); g.P('verm', (x - 12, 62), (x + 12, 62), (x, 82)); [g.l('white', 3, (-70 + j * 26, -86 + (j % 2) * 10), (-70 + j * 26, -66 + (j % 2) * 10)) for j in range(4)]
@obj('rosto-cora', 160, 170, 'vergonha corar', False, 'pop')
def _(g, t, u):
    """rosto que fica vermelho de vergonha"""
    k = .5 - .5 * cs(min(u * 1.6, 3.14)); C = tuple(int(a + (b - a) * k) for a, b in zip((232, 176, 130), (236, 84, 76))); [g.o(C, (s * 56, 4, 12)) for s in (-1, 1)]; g.o(C, (0, 0, 56)); g.o('mad2', (-34, -42, 18, 34, -42, 18), (0, -50, 18)); [g.z(s * 20, 0, 9, -.3) for s in (-1, 1)]; [g.l('ink', 4, (s * 30, -18), (s * 13, -22)) for s in (-1, 1)]; [g.o((250, 120 - int(40 * k), 120 - int(40 * k)), (s * 34, 20, 10)) for s in (-1, 1)]; g.l('ink', 4, (-16, 32), (-6, 28), (6, 33), (16, 29)); k > .6 and [g.o('white', (s * (62 + 6 * sn(t * 4)), -46 - ((t * 24 + j * 13) % 26), 6 - j)) for s in (-1, 1) for j in range(2)]; [g.f(-44, -14 + ((t * 26) % 30), 4, (150, 210, 250))]
