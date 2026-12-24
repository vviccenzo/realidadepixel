"""Objetos e cenários reaproveitáveis (espaço, lab, quintal, Terra, explosão, casa, cidade). Chamar C.cores({**OBJ, ...}) antes de usar."""
from comum import *
import comum as C
OBJ = dict(esp='#2c3464', esp2='#3c4880', esp0='#1c2248', neb='#54508c', est='#f0ecd8', fogo='#ff8a3c', fogo2='#ffd060', fogo0='#d8402c', mar='#3878c8', mar2='#68a8e8', ter='#5cac5c', ter2='#90d078', nuv='#f4f8fc', lab='#cfe0dc', lab2='#b0c8c4', dia='#9cd4ec', dia2='#d0ecf4', gra='#5ca858', gra2='#7cc870', tel='#c05040', tel2='#e07c60', par='#f0e0c0', cas='#7c5c40', jan='#ffe08c')
def espaco():
    im = C.novo_fundo('#1c1830'); im[140:] = K['esp']; r = np.random.default_rng(6)
    for cx, cy, a, b, c in ((60, 190, 90, 30, 'esp2'), (200, 250, 100, 34, 'esp2'), (180, 180, 50, 14, 'neb')): im[(((xx - cx) / a) ** 2 + ((yy - cy + (xx - cx) * .3) / b) ** 2 < 1) & (yy > 140)] = K[c]
    for _ in range(90): x, y = int(r.uniform(0, AW)), int(r.uniform(142, 478)); im[y, x] = K['est']
    for _ in range(12): x, y = int(r.uniform(6, AW - 6)), int(r.uniform(150, 340)); rect(im, x - 1, y, 3, 1, K['est']); rect(im, x, y - 1, 1, 3, K['est'])
    im[140:] = np.where((((np.sin(xx * .031 + yy * .02) + np.sin(yy * .05 - xx * .013)) > 1.15) & ((xx + yy) % 2 == 0))[140:, :, None], K['neb'], im[140:]); return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def quintal():
    im = C.novo_fundo('#243c5c'); im[140:] = K['dia']; im[240:] = K['dia2']; [disc(im, x, y, r, K['nuv']) for x, y, r in ((30, 180, 9), (44, 176, 13), (60, 181, 9))]; im[(yy > 312 - 14 * np.sin(xx * .02 + 1)) & (yy < GROUND)] = K['gra2']; im[GROUND:] = K['gra']; rect(im, 0, GROUND, AW, 3, K['gra2']); return im
def caixa(cx, cy, r): return (max(0, cx - r), max(140, cy - r), min(AW, cx + r), min(346, cy + r))
def terra(img, cx, cy, r, t=0, mar='mar', mar2='mar2', ter='ter', ter2='ter2'):
    d = np.hypot(xx - cx, yy - cy); m = (d < r) & (yy >= 140); img[(d < r + max(2, r * .06)) & ~m & (yy >= 140)] = K[mar2]; img[m] = K[mar]; f = np.sin((xx - cx) * 3 / r + 1.2 + t * .1) * np.cos((yy - cy) * 3.6 / r) + .4 * np.sin((xx + yy) * 6.6 / r + t * .1); img[m & (f > .35)] = K[ter]; img[m & (f > .8)] = K[ter2]; w = np.sin((yy - cy) * 9.6 / r + np.sin((xx - cx) * .04 + t * .3) * 2); img[m & (w > .93)] = K['nuv']; q = ((xx - cx) * .5 + (yy - cy) * .7) / r; k = m & (q > .42); img[k] = (img[k] * .72).astype(np.uint8); k = m & (q > .62); img[k] = (img[k] * .7).astype(np.uint8); k = m & (q < -.66); img[k] = (img[k] * .8 + 50).astype(np.uint8); return caixa(cx, cy, r)
def explosao(img, cx, cy, u, r=60):
    if not 0 <= u < 1: return
    R_ = r * eout(u); from rico import halo, esfera, tons; halo(img, cx, cy, r * 1.9, (255, 170, 80), .6 * (1 - u))
    for j in range(11): a = j * .571 + 1; d = R_ * (.72 + .5 * u); esfera(img, cx + d * math.cos(a), cy + d * .86 * math.sin(a), max(1, r * .27 * (1 - u * .5)), max(1, r * .25 * (1 - u * .5)), (108, 88, 108) if j % 2 else (150, 122, 126))
    for j in range(14): a = j * .449 + .2; d = R_ * (1.15 + (j % 4) * .16); rect(img, cx + d * math.cos(a), cy + d * math.sin(a) + 26 * u * u, 4 - 2 * u, 4 - 2 * u, K['ink' if j % 3 == 0 else 'fogo2'])
    for j in range(16): a = j * .3927; line(img, cx + R_ * .9 * math.cos(a), max(140, cy + R_ * .9 * math.sin(a)), cx + R_ * 1.25 * math.cos(a), max(140, cy + R_ * 1.25 * math.sin(a)), K['fogo2'], 2)
    if u < .7: [disc(img, cx + R_ * .34 * math.cos(j * 1.05 + k * 3), cy + R_ * .3 * math.sin(j * 1.05 + k * 3), R_ * k * .72, K[c]) for k, c in ((.9, 'fogo0'), (.72, 'fogo'), (.5, 'fogo2'), (.3, 'white')) for j in range(6)]
def sol(img, cx, cy, r, t):
    for j in range(14): a = j * .4488 + t * .4; q = r * (1.2 + .1 * math.sin(t * 6 + j)); y = cy + q * math.sin(a); y > 142 and line(img, cx + r * .9 * math.cos(a), max(140, cy + r * .9 * math.sin(a)), cx + q * math.cos(a), y, K['fogo2'], max(2, int(r / 9)))
    for k, c in ((1, 'fogo'), (.88, 'fogo2'), (.6, 'jan')): img[(np.hypot(xx - cx, yy - cy) < r * k) & (yy >= 140)] = K[c]
    return caixa(cx, cy, r)
def casa(img, x, y, s=1.):
    R = lambda a, b, w, h, c: rect(img, x + a * s, y + b * s, w * s, h * s, K[c]); R(-27, -40, 54, 40, 'ink'); R(-26, -39, 52, 39, 'par'); C.poli(img, [(x - 34 * s, y - 38 * s), (x, y - 66 * s), (x + 34 * s, y - 38 * s)], K['tel'], K['ink']); C.poli(img, [(x - 28 * s, y - 41 * s), (x, y - 63 * s), (x + 4 * s, y - 60 * s), (x - 18 * s, y - 41 * s)], K['tel2']); R(-7, -24, 14, 24, 'ink'); R(-6, -23, 12, 23, 'cas'); [(R(q, -31, 11, 11, 'ink'), R(q + 1, -30, 9, 9, 'mar2')) for q in (-22, 11)]; return (x - 34 * s, y - 66 * s, x + 34 * s, y)
def cidade(img, luz=1., base=GROUND, cor='esp0', seed=3, hmin=50, hmax=130):
    r = np.random.default_rng(seed); x = 0
    while x < AW:
        w = int(r.integers(24, 44)); h = int(r.integers(hmin, hmax)); rect(img, x, base - h, w, h, K['ink']); rect(img, x + 1, base - h + 1, w - 2, h - 1, K[cor])
        for yq in range(base - h + 8, base - 8, 11):
            for q in range(x + 5, x + w - 6, 8): rect(img, q, yq, 4, 5, K['jan'] if r.random() < .6 * luz else K['ink'])
        x += w + 1
def barra(img, x, y, w, h, col): rect(img, x - 1, y - 1, w + 2, h + 2, K['ink']); rect(img, x, y, w, h, col); return (x - 1, y - 1, x + w + 1, y + h + 1)
def grade(img, x0, y0, nx, ny, dx, dy, n, f): [f(x0 + (k % nx) * dx, y0 + (k // nx) * dy) for k in range(min(int(n), nx * ny))]
def girado(img, desenha, px, py, graus, dx=0, dy=0):
    """desenha numa tela vazia e gira em volta de (px, py); graus positivos = sentido horário; devolve a caixa"""
    a = np.zeros_like(img); desenha(a); q = math.radians(graus); c_, s_ = math.cos(q), math.sin(q); X, Y = xx - px - dx, yy - py - dy
    sx = (X * c_ + Y * s_ + px).round().astype(int); sy = (-X * s_ + Y * c_ + py).round().astype(int); v = (sx >= 0) & (sx < AW) & (sy >= 0) & (sy < AH) & (yy >= 140); p = a[sy.clip(0, AH - 1), sx.clip(0, AW - 1)]; v &= p.any(-1); img[v] = p[v]; ys, xs = np.nonzero(v)
    return (xs.min(), ys.min(), xs.max(), ys.max()) if len(xs) else None
