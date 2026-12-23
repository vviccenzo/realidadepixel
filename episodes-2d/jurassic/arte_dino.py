"""Dinossauro, galinha, osso e ovo (desenhos nossos, do episódio dinossauro)."""
from comum import *

def ell(img, cx, cy, rx, ry, col, ol=None, ang=0.0):
    x0, x1 = int(max(0, cx - max(rx, ry) - 2)), int(min(AW, cx + max(rx, ry) + 3))
    y0, y1 = int(max(0, cy - max(rx, ry) - 2)), int(min(AH, cy + max(rx, ry) + 3))
    if x0 >= x1 or y0 >= y1: return
    Y, X = np.mgrid[y0:y1, x0:x1]
    c, s = math.cos(ang), math.sin(ang)
    dx, dy = X + 0.5 - cx, Y + 0.5 - cy
    u, v = dx * c + dy * s, -dx * s + dy * c
    if ol is not None:
        m2 = (u / (rx + 1)) ** 2 + (v / (ry + 1)) ** 2 <= 1
        img[y0:y1, x0:x1][m2] = ol
    m = (u / max(rx, 0.5)) ** 2 + (v / max(ry, 0.5)) ** 2 <= 1
    img[y0:y1, x0:x1][m] = col

def dino(img, x, gy, t, s=1.0, ph=0.0, roar=0.0, faded=False, flip=False):
    """terópode original virado pra esquerda: magro, verde-musgo, listras de ferrugem, penugem curta, olho laranja"""
    c0, c1, c2 = (K['moss0'], K['moss1'], K['moss2']) if not faded else (K['deep'], K['purp'], K['haze'])
    rs, ol = (K['br2'] if not faded else K['haze']), K['ink']
    f = -1 if flip else 1
    X = lambda dx: x + f * dx * s
    Y = lambda dy: gy - dy * s
    bob = 1.5 * math.sin(ph * math.tau * 2) * s
    # pernas (atrás e da frente)
    for k, sh in ((0, 0.5), (1, 0.0)):
        a = math.sin((ph + sh) * math.tau) * 0.5
        hip = (X(10), Y(38) + bob); knee = (X(10 + 10 * math.sin(a + 0.4)), Y(22) + bob)
        ank = (X(16 + 14 * math.sin(a)), Y(5 + 3 * max(0, math.cos((ph + sh) * math.tau))))
        col = c0 if k == 0 else c1
        line(img, *hip, *knee, ol, int(9 * s) + 2); line(img, *knee, *ank, ol, int(5 * s) + 2)
        line(img, *hip, *knee, col, int(9 * s)); line(img, *knee, *ank, col, int(5 * s))
        line(img, ank[0], ank[1], ank[0] - f * 8 * s, gy - 1, ol, 3); line(img, ank[0], ank[1], ank[0] - f * 8 * s, gy - 1, rs, 1)
    # cauda
    for i in range(14):
        k = i / 13; r = (9 - 7 * k) * s
        disc(img, X(26 + 52 * k), Y(42 + 6 * k) + bob + 4 * s * math.sin(t * 2 + k * 3) * k, r + 1, ol)
    for i in range(14):
        k = i / 13; r = (9 - 7 * k) * s
        disc(img, X(26 + 52 * k), Y(42 + 6 * k) + bob + 4 * s * math.sin(t * 2 + k * 3) * k, r, c1 if i % 3 else c0)
    # corpo
    ell(img, X(6), Y(42) + bob, 24 * s, 14 * s, c1, ol); ell(img, X(4), Y(36) + bob, 18 * s, 7 * s, c2)
    for i in range(5): line(img, X(-6 + i * 8), Y(54) + bob, X(-3 + i * 8), Y(47) + bob, rs, 2)   # listras nas costas
    # pescoço e cabeça
    hx_, hy_ = X(-30), Y(66) + bob - 2 * roar * s
    for i in range(6):
        k = i / 5; disc(img, lerp(X(-12), hx_ + f * 6 * s, k), lerp(Y(50) + bob, hy_ + 4 * s, k), (8 - 2 * k) * s + 1, ol)
    for i in range(6):
        k = i / 5; disc(img, lerp(X(-12), hx_ + f * 6 * s, k), lerp(Y(50) + bob, hy_ + 4 * s, k), (8 - 2 * k) * s, c1)
        if i % 2: rect(img, lerp(X(-12), hx_, k) + f * 3 * s, lerp(Y(50), hy_, k) - 6 * s + bob, 2, 1, c2)   # penugem
    jaw = roar * 0.5
    ell(img, hx_ - f * 6 * s, hy_ + 4 * s + 4 * jaw * s, 10 * s, 3.5 * s, c0, ol, ang=f * jaw)   # mandíbula
    ell(img, hx_ - f * 2 * s, hy_, 12 * s, 6.5 * s, c1, ol)
    ell(img, hx_ - f * 8 * s, hy_ + 1 * s, 7 * s, 4 * s, c1)
    if roar > 0.2:
        for k in range(4): rect(img, hx_ - f * (12 - k * 4) * s, hy_ + 4 * s, 1, 2, K['white'])
    rect(img, hx_ + f * 2 * s - 1, hy_ - 3 * s, 3, 3, ol); rect(img, hx_ + f * 2 * s, hy_ - 2 * s, 2, 2, K['f1'] if not faded else K['haze'])
    # braço curto com penas
    line(img, X(-12), Y(42) + bob, X(-20), Y(34) + bob, ol, 4); line(img, X(-12), Y(42) + bob, X(-20), Y(34) + bob, c2, 2)
    rect(img, X(-18), Y(38) + bob, 2, 3, c2)
    return (int(min(X(-46), X(80))), int(Y(76) + bob - 2 * roar * s), int(max(X(-46), X(80))), gy)

def bone(img, x, y, L=34, ang=0.0, col=None):
    col = col if col is not None else K['white']
    dx, dy = math.cos(ang) * L / 2, math.sin(ang) * L / 2
    line(img, x - dx, y - dy, x + dx, y + dy, K['ink'], 7); line(img, x - dx, y - dy, x + dx, y + dy, col, 5)
    for sx in (-1, 1):
        for o in (-3, 3):
            disc(img, x + sx * dx - math.sin(ang) * o, y + sx * dy + math.cos(ang) * o, 4.5, K['ink'])
    for sx in (-1, 1):
        for o in (-3, 3):
            disc(img, x + sx * dx - math.sin(ang) * o, y + sx * dy + math.cos(ang) * o, 3.5, col)
    line(img, x - dx * 0.7, y - dy * 0.7 - 1, x + dx * 0.7, y + dy * 0.7 - 1, K['st2'] if col is K['white'] else col, 1)
    return (int(x - abs(dx) - 7), int(y - abs(dy) - 7), int(x + abs(dx) + 7), int(y + abs(dy) + 7))

def chicken(img, x, gy, t, s=1.0):
    """galinha branca: crista vermelha, bico amarelo"""
    ol = K['ink']; peck = max(0, math.sin(t * 3)) ** 8 * 4
    for k in (-3, 3): line(img, x + k * s, gy - 10 * s, x + k * s, gy - 1, K['f2'], 2)
    ell(img, x + 8 * s, gy - 22 * s, 7 * s, 9 * s, K['white'], ol, ang=0.5)   # cauda
    ell(img, x, gy - 18 * s, 13 * s, 10 * s, K['white'], ol); ell(img, x + 2 * s, gy - 18 * s, 7 * s, 5 * s, K['st2'])
    hx_, hy_ = x - 11 * s, gy - 30 * s + peck
    disc(img, hx_, hy_, 6 * s + 1, ol); disc(img, hx_, hy_, 6 * s, K['white'])
    for k in range(3): disc(img, hx_ - 2 * s + k * 2.5 * s, hy_ - 6 * s, 2 * s, K['f0'])
    line(img, hx_ - 6 * s, hy_, hx_ - 11 * s, hy_ + 1 * s, K['f2'], 3); disc(img, hx_ - 4 * s, hy_ + 5 * s, 2 * s, K['f0'])
    rect(img, hx_ - 2 * s, hy_ - 2 * s, 2, 2, ol)
    return (int(x - 24 * s), int(hy_ - 10 * s), int(x + 18 * s), gy)

def egg_xray(img, cx, cy, t, snout, alpha, acc):
    """ovo em raio X com o embrião: bico pontudo (snout 0) vira focinho arredondado (1)"""
    if alpha <= 0: return None
    c1, c2, c3 = (K['b0'], K['b3'], K['b4']) if alpha > 0.5 else (K['deep'], K['purp'], K['haze'])
    ell(img, cx, cy, 30, 38, c1, c2)
    ell(img, cx + 4, cy + 8, 14, 12, c3)                   # corpinho enrolado
    disc(img, cx - 6, cy - 10, 9, c3); disc(img, cx - 4, cy - 12, 2, K['ink'])   # cabeça e olho
    L = lerp(13, 6, snout); W_ = lerp(2, 5, snout)
    ell(img, cx - 14 - L / 2, cy - 7, L / 2 + 2, W_, c3)   # bico/focinho
    if snout > 0.5: disc(img, cx - 15 - L, cy - 7, W_, c3)
    sc = (t * 0.7) % 1.0
    if alpha > 0.5: rect(img, cx - 30, cy - 38 + sc * 76, 60, 1, acc)
    return (cx - 32, cy - 40, cx + 32, cy + 40)
