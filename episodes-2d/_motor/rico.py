"""Camada de acabamento (24/12/2026, pedido do usuário: "faltando detalhes", referência = vídeo do carro que viaja no tempo).
- volume(): toda forma ganha 4 a 5 tons (luz de cima à esquerda), textura pelo nome da cor (madeira, tijolo, pedra, metal, gelo, folha...) e contorno
- ceu(), nuvem(), solo(), skyline(): peças de cenário com profundidade
- halo(): luz em degraus em volta de fogo, raio, explosão
- vida(): movimento de fundo (nuvens, pássaros, folhas, poeira, neve, bolhas)"""
import math
import numpy as np
import ep
from ep import rect, line, hx, K, cl, lerp, eout
AW, AH, GROUND = 270, 480, 340
yy, xx = np.mgrid[0:AH, 0:AW]
QUENTE, FRIO = np.array([255, 246, 216.]), np.array([24, 14, 40.])
_T = {}
def tons(c):
    """(fundo, sombra, base, luz, brilho) da cor, com troca de matiz: sombra fria, luz quente"""
    k = tuple(int(v) for v in c)
    if k not in _T:
        b = np.array(k, float); _T[k] = tuple(np.clip(v, 0, 255).astype(np.uint8) for v in (b * .52 + FRIO * .48 * .9, b * .77 + FRIO * .23, b, b * .74 + QUENTE * .26, b * .42 + QUENTE * .58))
    return _T[k]
TEX = [('mad', 'mad'), ('tronco', 'mad'), ('tij', 'tij'), ('telh', 'telha'), ('tel', 'telha'), ('temp', 'telha'), ('rocha', 'pedra'), ('pedra', 'pedra'), ('arq', 'pedra'), ('pote', 'pedra'), ('des', 'areia'), ('areia', 'areia'), ('gelo', 'gelo'), ('mur', 'gelo'), ('aco', 'metal'), ('a0', 'metal'),
       ('ouro', 'ouro'), ('folha', 'folha'), ('gra', 'folha'), ('jade', 'folha'), ('ceu2', 'vidro'), ('marr', 'pelo'), ('form', 'casca'), ('livro', 'couro'), ('cour', 'couro'), ('verm', 'lata'), ('azul', 'lata'), ('verde', 'lata'), ('lar', 'lata')]
def tex_de(n): return next((t for p, t in TEX if isinstance(n, str) and n.startswith(p)), None)
def ruido(X, Y, s=1): h = (X.astype(np.int64) * 374761393 + Y.astype(np.int64) * 668265263 + s * 974634) & 0x7fffffff; h = ((h ^ (h >> 13)) * 1274126177) & 0x7fffffff; return ((h ^ (h >> 16)) & 1023) / 1023.
def textura(R, m, X, Y, w, h, c, tex):
    """pinta a textura por cima da base; X, Y contados a partir do canto do objeto (ela anda junto)"""
    f, s, b, l, br = tons(c); g = w * h
    if g < 220 or tex is None: return
    if tex == 'mad':
        q = Y + np.round(1.4 * np.sin(X * .09 + (Y // 9) * 2.1)).astype(int); R[m & (q % 9 == 0)] = s; R[m & (q % 9 == 4) & (ruido(X // 9, Y // 9) < .45)] = s; R[m & (q % 9 == 2) & (ruido(X // 14, Y // 9, 3) < .3)] = l; k = (ruido(X // 26, Y // 18, 5) < .16) & (np.hypot((X % 26 - 13) / 1.7, Y % 18 - 9) < 2.4); R[m & k] = f
    elif tex == 'tij':
        v = ruido((X + (Y // 7 % 2) * 7) // 14, Y // 7, 2); R[m & (v < .2)] = s; R[m & (v > .84)] = l; R[m & ((Y % 7 == 0) | ((X + (Y // 7 % 2) * 7) % 14 == 0))] = f
    elif tex == 'telha':
        a = (X + (Y // 6 % 2) * 4) % 8; R[m & (Y % 6 == 5)] = f; R[m & (a == 0)] = s; R[m & (Y % 6 == 1) & (a > 1) & (a < 6)] = l
    elif tex == 'pedra':
        v = ruido(X // 3, Y // 2, 4); R[m & (v < .1)] = s; R[m & (v > .93)] = l; R[m & (ruido(X, Y, 9) < .012)] = f; q = (X + 6 * np.sin(Y * .21)).astype(int) % 47 == 0; R[m & q & (ruido(X * 0, Y // 14, 7) < .4)] = f
    elif tex == 'areia': v = ruido(X // 2, Y, 4); R[m & (v < .06)] = s; R[m & (v > .95)] = l; R[m & ((Y + np.round(2 * np.sin(X * .06)).astype(int)) % 17 == 0)] = s
    elif tex == 'gelo': q = (X + Y) % 46; R[m & (q < 4)] = l; R[m & ((q == 6) | (q == 7))] = br; v = (X - Y * 2 + 300) % 61 == 0; R[m & v & (ruido(X // 9, Y // 9) < .45)] = s
    elif tex in ('metal', 'ouro'):
        u = X / max(1, w); R[m & (u > .74)] = s; R[m & (u > .16) & (u < .27)] = br if tex == 'ouro' else l; R[m & (u > .3) & (u < .33)] = l; tex == 'metal' and R.__setitem__(m & (Y % 5 == 2) & (ruido(X // 11, Y) < .16), l)
        if tex == 'metal' and w > 26 and h > 20: [R.__setitem__(m & (np.abs(X - a) < 1.5) & (np.abs(Y - d) < 1.5), f) for a in (5, w - 6) for d in (5, h - 6)]
    elif tex == 'folha': v = ruido(X // 3, Y // 3, 6); R[m & (v < .2)] = s; R[m & (v > .82)] = l; R[m & (ruido(X // 2, Y // 2, 8) > .97)] = br
    elif tex == 'vidro': q = (X + Y) % 23; R[m & (q < 5)] = l; R[m & (q == 7)] = br
    elif tex == 'pelo': v = ruido(X // 1, Y // 3, 3); R[m & (v < .13)] = s; R[m & (v > .9)] = l
    elif tex == 'casca': R[m & ((X + Y // 2) % 9 == 0) & (ruido(X, Y) < .6)] = s
    elif tex == 'couro': R[m & (ruido(X, Y, 3) < .05)] = l; R[m & ((X == 3) | (Y == 3)) & ((X + Y) % 4 < 2)] = l
    elif tex == 'lata': u = Y / max(1, h); R[m & (u > .72)] = s; R[m & (Y == int(h * .22))] = l
def _regiao(img, x0, y0, x1, y1):
    x0, y0, x1, y1 = max(0, int(math.floor(x0))), max(0, int(math.floor(y0))), min(AW, int(math.ceil(x1)) + 1), min(AH, int(math.ceil(y1)) + 1)
    return (x0, y0, x1, y1) if x1 > x0 and y1 > y0 else None
def desloca(m, dx, dy):
    o = np.zeros_like(m); H, W = m.shape
    if abs(dx) < W and abs(dy) < H: o[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)] = m[max(0, -dy):H + min(0, -dy), max(0, -dx):W + min(0, -dx)]
    return o
def volume(img, x0, y0, m, c, tex=None, g=None):
    """m = máscara local com canto em (x0, y0): base + textura + luz nas bordas de cima/esquerda, sombra embaixo/direita"""
    H, W = m.shape; R = img[y0:y0 + H, x0:x0 + W]; f, s, b, l, br = tons(c); R[m] = b; ys, xs = np.nonzero(m)
    if not len(ys): return
    a, d = xs.min(), ys.min(); w, h = xs.max() - a + 1, ys.max() - d + 1
    if int(b.sum()) < 110: g = 1; l, br = tons((58, 52, 76))[2], tons((58, 52, 76))[3]
    if min(w, h) < 5: 
        if min(w, h) >= 3: R[m & ~desloca(m, 0, 1)] = l; R[m & ~desloca(m, 0, -1)] = s
        return
    textura(R, m, xx[y0:y0 + H, x0:x0 + W] - x0 - a, yy[y0:y0 + H, x0:x0 + W] - y0 - d, w, h, b, tex)
    g = g or max(1, min(4, int(min(w, h) / 13))); R[m & ~desloca(m, -g, -g)] = s; g > 1 and R.__setitem__(m & ~desloca(m, -(g // 2), -(g // 2)), f); R[m & ~desloca(m, g, g) & desloca(m, -g, -g)] = l; g > 1 and R.__setitem__(m & ~desloca(m, 1, 1) & desloca(m, -2 * g, -2 * g), br)
def esfera(img, cx, cy, a, b, c, tex=None):
    q = _regiao(img, cx - a, cy - b, cx + a, cy + b)
    if not q: return
    x0, y0, x1, y1 = q; X = (xx[y0:y1, x0:x1] + .5 - cx) / a; Y = (yy[y0:y1, x0:x1] + .5 - cy) / b; r2 = X * X + Y * Y; m = r2 < 1; R = img[y0:y1, x0:x1]; f, s, k, l, br = tons(c); R[m] = k
    if min(a, b) < 3.2 or int(k.sum()) < 110:
        if min(a, b) >= 5: R[m & (X * X * 3 + (Y + .55) ** 2 * 5 < .3) & (X < .1)] = tons((74, 66, 96))[2]
        return
    textura(R, m, (xx[y0:y1, x0:x1] - int(cx - a)), (yy[y0:y1, x0:x1] - int(cy - b)), 2 * a, 2 * b, k, tex if tex not in ('metal', 'lata') else None)
    lam = -.46 * X - .6 * Y + .64 * np.sqrt(np.maximum(0, 1 - r2)); R[m & (lam < .24)] = s; R[m & (lam < -.12)] = f if min(a, b) > 6 else s; R[m & (lam > .82)] = l
    if min(a, b) > 6: R[((X + .38) / .2) ** 2 + ((Y + .46) / .15) ** 2 < 1] = br; R[m & (r2 > .8) & (X > .25) & (Y > .35) & (lam < -.12)] = s
def halo(img, cx, cy, r, c, k=.5):
    """luz em 3 degraus (sem dégradé liso, para continuar pixel art)"""
    q = _regiao(img, cx - r, max(140, cy - r), cx + r, cy + r)
    if not q: return
    x0, y0, x1, y1 = q; d = np.hypot(xx[y0:y1, x0:x1] - cx, yy[y0:y1, x0:x1] - cy) / r; R = img[y0:y1, x0:x1].astype(np.float32); f = np.where(d < .45, k, np.where(d < .72, k * .55, np.where(d < 1, k * .26, 0)))[..., None]; img[y0:y1, x0:x1] = (R + (255 - R) * f * (np.asarray(c, np.float32) / 255)).astype(np.uint8)
# ---------- cenário ----------
def ceu(im, y0, y1, c0, c1, n=9):
    """faixas que vão de c0 a c1, com a emenda quebrada em xadrez"""
    a, b = np.array(c0, float), np.array(c1, float); u = (yy - y0) / max(1, y1 - y0) * n; k = np.floor(u + ((u % 1) > .7) * (((xx // 2 + yy // 2) % 2) * .31)); m = (yy >= y0) & (yy < y1); im[m] = (a + (b - a) * np.clip(k / n, 0, 1)[..., None])[m].astype(np.uint8); im[(yy >= y1) & (yy < AH)] = c1
def nuvem(im, x, y, r, c=(244, 248, 252), seed=0):
    g = np.random.default_rng(int(x * 7 + y * 3 + seed)); n = 6; P = [(x + (i - (n - 1) / 2) * r * .62, y - abs(math.sin((i + .7) * 1.35)) * r * .42, r * (.42 + .32 * g.random())) for i in range(n)]; f, s, b, l, br = tons(c); W = r * 2.2
    for dy, col, q in ((3, s, 1.), (0, b, 1.), (-2, tons(c)[4], .74)): [im.__setitem__((np.hypot(xx - a - (-2 if q < 1 else 0), yy - d - dy) < e * q) & (yy < y + r * .34 + (2 if col is s else 0)) & (yy >= 140), col) for a, d, e in P]
    im[(np.abs(yy - y - r * .34) < 1.5) & (np.abs(xx - x) < W * .8) & (yy >= 140)] = s
def cadeia(im, base, amp, c, seed=1, neve=None, passo=34):
    """serra ao fundo com face de luz e face de sombra"""
    g = np.random.default_rng(seed); x = -20; f, s, b, l, br = tons(c); pts = []
    while x < AW + 40: pts.append((x, base - amp * g.uniform(.55, 1), g.uniform(.8, 1.25) * passo)); x += passo * g.uniform(.8, 1.2)
    for px, py, w in pts:
        d = np.abs(xx - px) / w; jag = 4 * np.sin(xx * .7 + px) * (d > .1); m = (yy > py + d * (base - py) + jag) & (yy < base) & (d < 1); im[m] = b; q = xx + (yy - py) * .28 * np.sin(yy * .16 + px); im[m & (q > px)] = s; im[m & (q < px - 3) & ((xx * 2 + yy) % 13 < 2)] = l
        if neve is not None: n = m & (yy < py + (base - py) * .3 + 3 * np.sin(xx * .9)); im[n] = neve; im[n & (q > px)] = tons(neve)[1]
def matas(im, base, c, seed=2, r0=7, r1=14, passo=9):
    """linha de árvores"""
    g = np.random.default_rng(seed); x = -6
    while x < AW + 10: r = g.uniform(r0, r1); y = base - r * .7; esfera(im, x, y, r, r * 1.15, c, 'folha'); x += passo * g.uniform(.7, 1.3)
def solo(im, y0, c, tipo, seed=3):
    """chão com perspectiva e textura, de y0 até o fim"""
    f, s, b, l, br = tons(c); m = yy >= y0; im[m] = b; g = np.random.default_rng(seed); Y = yy - y0
    if tipo in ('folha', 'grama'):
        [im.__setitem__(m & (Y >= a) & (Y < a + e) & (np.sin(xx * .05 + a) > -.4), s) for a, e in ((14, 3), (40, 5), (78, 7), (120, 8))]
        for _ in range(190): x, y = int(g.uniform(0, AW)), int(y0 + g.uniform(3, AH - y0)); h = 2 + int((y - y0) / 22); q = g.random(); k = l if q < .5 else s if q < .9 else br; [line(im, x + d, y, x + d * 2, y - h, k, 1) for d in (-1, 0, 1)]
        for _ in range(16): x, y = int(g.uniform(0, AW)), int(y0 + g.uniform(8, AH - y0)); q = [(252, 236, 120), (250, 180, 200), (244, 246, 250)][int(g.integers(3))]; rect(im, x - 1, y, 3, 1, q); rect(im, x, y - 1, 1, 3, q); im[min(AH - 1, y), min(AW - 1, x)] = (232, 160, 48)
    elif tipo in ('mad', 'piso', 'metal', 'pedra', 'asfalto'):
        cx = AW / 2; pers = (xx - cx) / np.maximum(.2, 1 + Y / 90.)
        if tipo == 'mad': im[m & ((Y == 13) | (Y == 32) | (Y == 58) | (Y == 92) | (Y == 132))] = f; r_ = np.digitize(Y, [13, 32, 58, 92, 132]); q = (np.floor(pers + r_ * 37) % 58).astype(int); im[m & (q == 0)] = f; v = ruido(np.floor((pers + r_ * 37) / 58), r_); im[m & (v < .3) & (q > 0)] = s; im[m & (Y % 7 == 3) & (ruido(xx // 18, yy) < .3)] = l; im[m & (Y == 1)] = br
        elif tipo == 'piso': r_ = np.digitize(Y, [9, 22, 40, 64, 96, 136]); q = np.floor(pers / 26 + 50).astype(int); im[m & ((q + r_) % 2 == 0)] = s; im[m & np.isin(Y, [9, 22, 40, 64, 96, 136])] = f; im[m & (np.abs(pers % 26) < .9)] = f; im[m & ((xx + Y * 2) % 90 < 8) & ((q + r_) % 2 == 1)] = l
        elif tipo == 'metal': im[m & (((xx + Y) % 12 < 3) & (Y % 8 < 3))] = l; im[m & (((xx - Y) % 12 < 3) & (Y % 8 > 4))] = s; im[m & np.isin(Y, [22, 23, 62, 63, 112, 113])] = f; im[m & (Y < 5) & ((xx + yy) % 16 < 8)] = (236, 184, 48); im[m & (Y < 5) & ((xx + yy) % 16 >= 8)] = (32, 26, 44)
        elif tipo == 'pedra': r_ = np.digitize(Y, [10, 26, 48, 78, 114]); q = np.floor(pers / 34 + r_ * .5 + 50); v = ruido(q, r_, 3); im[m & (v < .3)] = s; im[m & (v > .75)] = l; im[m & np.isin(Y, [10, 26, 48, 78, 114])] = f; im[m & (np.abs((pers + r_ * 17) % 34) < 1)] = f; im[m & (ruido(xx, yy, 5) < .02)] = f
        else: im[m & (ruido(xx // 2, yy, 3) < .06)] = s; im[m & (ruido(xx // 2, yy, 6) > .96)] = l; rect(im, 0, y0, AW, 11, tons((150, 146, 160))[2]); rect(im, 0, y0, AW, 2, tons((150, 146, 160))[4]); rect(im, 0, y0 + 11, AW, 3, tons((150, 146, 160))[0]); [rect(im, x, y0 + 2, 1, 9, tons((150, 146, 160))[1]) for x in range(6, AW, 34)]; [rect(im, x, y0 + 60, 34, 5, (240, 208, 96)) for x in range(-8, AW, 62)]; im[(np.hypot((xx - 196) / 15, (yy - y0 - 36) / 5) < 1)] = f; im[(np.hypot((xx - 196) / 13, (yy - y0 - 35) / 4) < 1) & ((xx + yy) % 3 > 0)] = s
    elif tipo == 'areia':
        [im.__setitem__(m & (np.abs(Y - a - 3 * np.sin(xx * .045 + a)) < 1.2), s) for a in (12, 30, 54, 84, 118)]; [im.__setitem__(m & (np.abs(Y - a - 2 - 3 * np.sin(xx * .045 + a)) < 1), l) for a in (12, 30, 54, 84, 118)]; im[m & (ruido(xx, yy) < .03)] = s; im[m & (ruido(xx, yy, 4) > .975)] = br
        for _ in range(9): x, y = g.uniform(6, AW - 6), y0 + g.uniform(8, 130); esfera(im, x, y, g.uniform(2, 5), g.uniform(1.5, 3), tons(c)[1])
    elif tipo == 'neve':
        for a, d in ((16, .03), (44, .024), (86, .02)): q = Y - a - 6 * np.sin(xx * d + a); im[m & (q > 0) & (q < 4)] = s; im[m & (q >= -2) & (q <= 0)] = br
        im[m & (ruido(xx, yy, 4) > .985)] = s
    elif tipo == 'agua':
        for _ in range(70): x, y = g.uniform(0, AW), y0 + g.uniform(2, AH - y0); w = 6 + (y - y0) / 8; rect(im, x, y, w, 1 + (y - y0) // 70, l if g.random() < .6 else s)
def muro_tijolo(im, x, y, w, h, c): m = np.ones((h, w), bool); volume(im, x, y, m, c, 'tij')
_JAN = [(255, 224, 140), (255, 206, 104), (150, 206, 240)]
def predio_rico(im, x, base, w, h, c, seed, noite, perto):
    g = np.random.default_rng(seed & 0x7fffffff); f, s, b, l, br = tons(c); y = base - h; rect(im, x, y, w, h, f); rect(im, x + 1, y + 1, w - 2, h, b); rect(im, x + w - 4, y + 1, 3, h, s); rect(im, x + 1, y + 1, 2, h, l); rect(im, x - 1, y - 2, w + 2, 3, f); rect(im, x, y - 1, w, 1, l)
    if not perto:
        [rect(im, a, d, 2, 3, _JAN[int(g.integers(2))] if g.random() < (.5 if noite else .12) else s) for d in range(y + 6, base - 4, 8) for a in range(x + 4, x + w - 5, 6)]; return
    q = int(g.integers(4))
    if q == 0: rect(im, x + w * .3, y - 16, 12, 11, f); rect(im, x + w * .3 + 1, y - 15, 10, 9, tons((150, 100, 68))[2]); [rect(im, x + w * .3 + a, y - 6, 1, 5, f) for a in (1, 10)]; rect(im, x + w * .3 + 1, y - 12, 10, 1, f)
    elif q == 1: line(im, x + w // 2, y - 2, x + w // 2, y - 20, f, 1); [line(im, x + w // 2 - 4 + a, y - 16 + a * 2, x + w // 2 + 4 - a, y - 16 + a * 2, f, 1) for a in (0, 2)]; rect(im, x + w // 2 - 1, y - 21, 2, 2, (240, 80, 70))
    elif q == 2: [rect(im, x + 4 + a * 11, y - 6, 8, 5, f) or rect(im, x + 5 + a * 11, y - 5, 6, 3, tons((170, 178, 190))[2]) for a in range(max(1, (w - 8) // 14))]
    for i, d in enumerate(range(y + 8, base - 12, 14)):
        rect(im, x + 1, d + 10, w - 4, 1, s)
        for a in range(x + 5, x + w - 9, 11):
            on = g.random() < (.55 if noite else .14); cj = _JAN[int(g.integers(2))] if on else (tons((60, 72, 112))[2] if noite else tons((132, 176, 214))[2]); rect(im, a - 1, d - 1, 8, 9, f); rect(im, a, d, 6, 7, cj); rect(im, a, d, 6, 1, tons(cj)[4] if on or not noite else tons(cj)[3]); rect(im, a + 3, d, 1, 7, f); rect(im, a - 1, d + 8, 8, 1, l)
            if on and g.random() < .3: rect(im, a + 1, d + 3, 2, 4, f)
def skyline(im, base, noite=False, seed=2, c=(104, 116, 164), h0=60, h1=130, perto=True, w0=30, w1=52):
    g = np.random.default_rng(seed); x = -int(g.integers(4, 20)); i = 0; v = np.array(c, float)
    while x < AW: w = int(g.integers(w0, w1)); predio_rico(im, x, base, w, int(g.integers(h0, h1)), (v * g.uniform(.84, 1.12) + g.uniform(-8, 8, 3)).clip(20, 240).astype(np.uint8), seed * 31 + i, noite, perto); x += w + (0 if not perto else int(g.integers(0, 3))); i += 1
def poste(im, x, base, h=84, on=True):
    rect(im, x - 2, base - h, 5, h, K['ink']); rect(im, x - 1, base - h, 2, h, (110, 116, 140)); rect(im, x - 4, base - 6, 9, 6, K['ink']); rect(im, x - 3, base - 5, 7, 4, (92, 96, 120)); line(im, x, base - h, x + 14, base - h - 4, K['ink'], 3); rect(im, x + 10, base - h - 5, 12, 4, K['ink']); rect(im, x + 11, base - h - 1, 10, 2, (255, 232, 150) if on else (210, 216, 226)); on and halo(im, x + 16, base - h + 4, 26, (255, 214, 120), .34)
def livros(im, x, y, w, seed=1):
    g = np.random.default_rng(seed); a = x
    while a < x + w - 3: q = int(g.integers(3, 6)); h = int(g.integers(9, 15)); c = [(184, 72, 64), (72, 112, 184), (84, 152, 104), (220, 168, 64), (128, 84, 160), (224, 216, 196)][int(g.integers(6))]; rect(im, a, y - h, q, h, tons(c)[0]); rect(im, a, y - h, q - 1, h, c); rect(im, a, y - h + 3, q - 1, 1, tons(c)[4]); a += q
def vaso(im, x, y, s=1.):
    g = np.random.default_rng(int(x)); [line(im, x, y - 12 * s, x + 15 * s * math.cos(a), y - 16 * s - 20 * s * math.sin(a), tons((64, 148, 84))[int(g.integers(1, 4))], 3) for a in np.linspace(.35, 2.8, 8)]; m = np.zeros((int(14 * s) + 1, int(20 * s) + 1), bool); m[:] = True; h, w = m.shape; Y, X = np.mgrid[0:h, 0:w]; m &= np.abs(X - w / 2) < w * (.5 - .16 * Y / h); volume(im, int(x - w / 2), int(y - h), m, (192, 104, 72), None)
def vidraria(im, x, y, c, k=0):
    f = K['ink']; q = tons(c)
    if k == 0: line(im, x, y - 18, x, y - 12, (220, 236, 240), 4); [rect(im, x - i // 2 - 1, y - 12 + i, i + 3, 1, f) for i in range(12)]; [rect(im, x - i // 2, y - 12 + i, i + 1, 1, q[2] if i > 4 else (220, 236, 240)) for i in range(12)]; rect(im, x - 3, y - 5, 2, 2, q[4])
    else: rect(im, x - 4, y - 18, 8, 18, f); rect(im, x - 3, y - 17, 6, 16, (220, 236, 240)); rect(im, x - 3, y - 10, 6, 9, q[2]); rect(im, x - 2, y - 15, 1, 13, q[4])
# ---------- vida do fundo ----------
def vida(img, tipos, t):
    for k in tipos:
        if k == 'passaros': [([line(img, x, y, x - 4, y - w, (52, 48, 76), 1), line(img, x, y, x + 4, y - w, (52, 48, 76), 1)]) for j in range(3) for x, y, w in [((t * 13 + j * 17 + 40 * (j == 2)) % 330 - 30, 168 + j * 7 + 3 * math.sin(t + j), 3 if int(t * 5 + j) % 2 else -1)] if y > 146]
        elif k == 'folhas': [rect(img, (260 - t * 24 - j * 47 + 9 * math.sin(t * 2 + j)) % 290 - 10, 160 + (t * 17 + j * 43) % 185, 3, 2, tons((116, 188, 92) if j % 3 else (232, 176, 72))[2 + (int(t * 6 + j) % 2)]) for j in range(6)]
        elif k == 'poeira': [img.__setitem__((int(160 + (j * 37 - t * 5) % 176), int((j * 61 + 8 * math.sin(t * .7 + j)) % AW)), tons(img[int(160 + (j * 37 - t * 5) % 176), int((j * 61 + 8 * math.sin(t * .7 + j)) % AW)])[4]) for j in range(16)]
        elif k == 'pisca': [rect(img, (j * 71 + 13) % AW, 146 + (j * 29) % 70, 1 if int(t * 3 + j) % 4 else 2, 1 if int(t * 3 + j) % 4 else 2, (248, 244, 224)) for j in range(9)]
        elif k == 'neve': [rect(img, (j * 53 + 14 * math.sin(t + j) - t * 9) % AW, 142 + (j * 37 + t * 34) % 330, 1 + j % 2, 1 + j % 2, (246, 250, 255)) for j in range(38)]
        elif k == 'agua': [rect(img, (j * 47 + 12 * math.sin(t * 1.6 + j)) % AW, 346 + (j * 29) % 130, 16 + j % 3 * 6, 1, tons(img[470, 4])[3]) for j in range(16)]
