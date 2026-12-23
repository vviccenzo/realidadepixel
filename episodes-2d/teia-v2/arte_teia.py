"""Arte aproveitada do primeiro vídeo da teia (o Remo com carretel, fio, trem, aranha, lagarta, régua)."""
from comum import *
import comum as C
import rig
from rig import V, sd_box, sd_ell, sd_capsule
C.cores(dict(silk='#ede6d6', rust='#b8572e', g0='#24442e', g1='#4e8a4a', trainb='#5a6e8a', ceu='#f0a070', ceu2='#f8c890', ceu3='#c86a78', pred='#7a4a6a', pred2='#94607c', lab='#cfe0dc', lab2='#b0c8c4', mata='#3f7a4a', mata2='#5fa05a', rio='#4aa0c8', rio2='#8fd0e8', sala='#d8c0a0', sala2='#c0a484'))
aliens._m('ferrugem', ['#46282e', '#8a4e44', '#b8572e', '#e07a44'])
aliens._m('carretel', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
aliens._m('bronze', ['#46282e', '#6a4232', '#946244', '#e07a44'])
aliens._m('lente', ['#10142e', '#3456a0', '#6e98d8', '#a8dcff'])
for v in ('#46282e','#8a4e44','#e07a44','#525a6a','#8e98a8','#d4dce6','#946244','#3456a0','#6e98d8'):
    if v not in E.COLS: E.COLS.append(v)
def teia(P):
    """o Remo da teia: faixas de ferrugem nos braços, óculos na testa e carretel no antebraço direito"""
    out, J_ = remo(P)
    hc, Rh = J_['head'], J_['Rhd']
    ex = []
    for s in 'LR':
        sh, el, wr = J_['sh' + s], J_['el' + s], J_['wr' + s]
        for a, b in ((0.25, 0.42), (0.6, 0.77)):   # duas fitas amarradas no braço
            ex.append(('ferrugem', lambda p, a_=sh + (el - sh) * a, b_=sh + (el - sh) * b: sd_capsule(p, a_, b_ + V(0, 1.2, 0), 4.6, 4.4)))
    el, wr = J_['elR'], J_['wrR']
    ex.append(('carretel', lambda p, a_=el + (wr - el) * 0.18, b_=el + (wr - el) * 0.78: sd_capsule(p, a_, b_, 4.4, 4.4)))
    ex.append(('carretel', lambda p, a_=el + (wr - el) * 0.3, b_=el + (wr - el) * 0.36: sd_capsule(p, a_, b_, 5.2, 5.2)))
    ex.append(('bronze', lambda p, a_=el + (wr - el) * 0.78, b_=el + (wr - el) * 0.98: sd_capsule(p, a_, b_, 3.0, 1.8)))
    ex.append(('bronze', lambda p, c=hc + Rh @ V(0, 4.4, -0.4): np.maximum(sd_ell(p, c, V(7.4, 1.4, 7.8), Rh), -sd_ell(p, c, V(6.6, 2.0, 7.0), Rh))))
    for sg in (1, -1):   # óculos de proteção redondos na testa
        ex.append(('bronze', lambda p, c=hc + Rh @ V(sg * 2.9, 4.8, 6.6): sd_ell(p, c, V(2.6, 2.4, 1.3), Rh)))
        ex.append(('lente', lambda p, c=hc + Rh @ V(sg * 2.9, 4.8, 7.4): sd_ell(p, c, V(1.9, 1.7, 0.9), Rh)))
    return out + ex, J_
SHOOT = P(armR=(1.65, 0.12, 0.12), armL=(0.3, 0.35, 0.7), chest=(-0.05, -0.2, 0), head=(-0.1, -0.05, 0), legL=(0.3, 0.1, 0.2), legR=(-0.25, 0.1, 0.3))
SHOOT_UP = P(armR=(2.9, 0.1, 0.12), armL=(0.3, 0.4, 0.7), head=(-0.4, 0, 0), chest=(-0.1, 0, 0))
PULLB = P(armR=(1.2, 0.15, 0.4), armL=(1.0, 0.2, 0.9), chest=(-0.25, -0.1, 0), head=(-0.1, 0, 0), legL=(0.5, 0.1, 0.4), legR=(-0.4, 0.1, 0.2))
WRIST = P(armR=(1.3, 0.05, 1.7), armL=(0.25, 0.3, 0.5), head=(0.35, -0.15, 0), chest=(0.1, -0.1, 0))

def shoot_pose(u, t, ts):
    """antecipa, estica o braço e segura vivo"""
    p = E.keyp([(0, breathe(IDLE, t)), (ts - 0.25, mixp(breathe(IDLE, t), PULLB, 0.4)), (ts, SHOOT), (99, SHOOT)], u)
    if u > ts + 0.2: p = dict(p, armR=(p['armR'][0] + 0.04 * math.sin(t * 5), p['armR'][1], p['armR'][2]))
    return p
# ---------------- objetos ----------------
def web(img, a, b, t, sag=6.0, wob=0.0, col=None, w=1):
    """fio branco-perolado com um brilho que corre por ele"""
    (x0, y0), (x1, y1) = a, b
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 2))
    col = K['silk'] if col is None else col
    pts = []
    for i in range(n + 1):
        k = i / n
        x = lerp(x0, x1, k); y = lerp(y0, y1, k) + sag * 4 * k * (1 - k) + wob * math.sin(t * 40) * math.sin(math.pi * k)
        pts.append((x, y))
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]): line(img, xa, ya, xb, yb, col, w)
    sh = int(((t * 1.4) % 1.0) * n)
    for j in (sh, (sh + n // 2) % n):
        x, y = pts[j]; rect(img, x, y - 1, 1, 1, K['white'])
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (int(min(xs)) - 1, int(min(ys)) - 2, int(max(xs)) + 2, int(max(ys)) + 2)

def train(img, x, y, t, light=True, n=4):
    """metrô genérico: vagões cinza-azulados com faixa amarela, sem logotipo; x = frente"""
    L = 36; x = int(x)
    for i in range(n):
        x0 = x + i * (L + 3)
        if x0 > AW: break
        rect(img, x0 - 1, y - 1, L + 2, 30, K['ink']); rect(img, x0, y, L, 28, K['trainb'])
        rect(img, x0, y + 18, L, 3, K['f2']); rect(img, x0, y, L, 2, K['st1'])
        for wx in range(x0 + 6, x0 + L - 8, 13): rect(img, wx, y + 5, 9, 8, K['b0']); rect(img, wx, y + 5, 9, 1, K['b3'])
        rect(img, x0 + 8, y + 28, 6, 3, K['ink']); rect(img, x0 + L - 14, y + 28, 6, 3, K['ink'])
    rect(img, x - 4, y + 4, 5, 22, K['trainb']); rect(img, x - 4, y + 5, 3, 9, K['b0'])   # cabine arredondada
    if light:
        rect(img, x - 4, y + 20, 3, 3, K['white'])
        for k in range(28):   # facho do farol (cone)
            hh = 1 + k * 0.45
            for j in range(int(-hh), int(hh) + 1):
                if (k + j) % 2 == 0: rect(img, x - 6 - k, y + 21 + j, 1, 1, K['f2'] if abs(j) > hh * 0.5 else K['white'])
    return (int(x - 6), y - 2, min(AW, x + n * (L + 3)), y + 32)

def gauge(img, cx, cy, v, acc):
    """dinamômetro: de 0 a 400 mil N, zona vermelha no fim"""
    disc(img, cx, cy, 31, K['ink']); disc(img, cx, cy, 29, K['st1']); disc(img, cx, cy, 26, K['st0'])
    for k in range(9):
        a = math.pi + k * math.pi / 8
        line(img, cx + math.cos(a) * 19, cy + math.sin(a) * 19, cx + math.cos(a) * 25, cy + math.sin(a) * 25, K['f0'] if k >= 6 else K['st2'], 2 if k >= 6 else 1)
    a = math.pi + math.pi * cl(v / 400)
    line(img, cx, cy, cx + math.cos(a) * 23, cy + math.sin(a) * 23, acc, 2); disc(img, cx, cy, 3, K['st2'])
    s = f'{int(round(v))} MIL N'; rect(img, cx - tw(s, 2) // 2 - 5, cy + 2, tw(s, 2) + 10, 26, K['ink']); draw_text(img, s, cx - tw(s, 2) // 2, cy + 8, acc, 2)
    rect(img, cx - 3, cy + 30, 6, 6, K['st1'])   # gancho
    return (cx - 32, cy - 32, cx + 32, cy + 36)

def car(img, x, y, col):
    rect(img, x - 1, y + 2, 17, 8, K['ink']); rect(img, x, y + 3, 15, 5, col); rect(img, x + 3, y, 9, 5, K['ink']); rect(img, x + 4, y + 1, 7, 3, col)
    rect(img, x + 5, y + 1, 2, 2, K['b4']); rect(img, x + 8, y + 1, 2, 2, K['b4']); rect(img, x + 2, y + 8, 3, 3, K['ink']); rect(img, x + 10, y + 8, 3, 3, K['ink'])

def cars_on_thread(img, cx, t, n, u, acc):
    """N carros pendurados num fio só"""
    wob = 1.5 * math.sin(t * 9) * cl(n / 20)
    top = 150; hook = 166
    line(img, cx, top, cx + wob, hook, K['silk'], 1); rect(img, cx + wob - 3, hook, 7, 2, K['st2'])
    cols = [K['f0'], K['b3'], K['f2'], K['st2'], K['g1']]
    for i in range(int(n)):
        r, c = divmod(i, 5)
        x = cx + wob - 40 + c * 17; y = hook + 4 + r * 13
        line(img, cx + wob, hook + 1, x + 5, y, K['st0'], 1)
    for i in range(int(n)):
        r, c = divmod(i, 5)
        x = cx + wob - 40 + c * 17; y = hook + 4 + r * 13
        drop = 0
        ti = i * 0.075
        if u is not None: drop = (1 - ease(cl((u - ti) / 0.2))) * 30
        car(img, x, y - drop, cols[i % 5])
    return (int(cx - 44), top, int(cx + 48), hook + 58)

def microscope(img, x, y, t, acc):
    rect(img, x - 18, y + 52, 36, 6, K['st1']); rect(img, x - 18, y + 58, 36, 2, K['ink'])
    rect(img, x + 6, y + 10, 6, 44, K['st0']); rect(img, x - 14, y + 36, 26, 4, K['st1'])
    line(img, x + 9, y + 12, x - 4, y + 2, K['st2'], 5); rect(img, x - 8, y - 2, 6, 6, K['st1'])
    rect(img, x - 6, y + 20, 6, 14, K['st2'])
    # lente de aumento: fio grosso de seda com fibras
    cx, cy = x + 62, y + 22
    disc(img, cx, cy, 25, K['ink']); disc(img, cx, cy, 23, K['b0'])
    for k in range(-2, 3):
        yy_ = cy + k * 3 + math.sin(t * 2 + k) * 1
        line(img, cx - 20, yy_, cx + 20, yy_ + 2, K['silk'] if k % 2 else K['st2'], 1)
    sc = (t * 0.8) % 1.0; rect(img, cx - 20, cy - 20 + sc * 40, 40, 1, acc)
    line(img, x + 2, y + 34, cx - 24, cy, K['st2'], 1)
    return (x - 20, y - 4, cx + 26, y + 60)

GX0, GX1 = 40, 200
def gx(v): return GX0 + (GX1 - GX0) * v / 12
def ruler(img, y, t, band, marker, acc):
    """régua de 0 a 12 GPa; faixa da seda de jardim e o marcador 3,12"""
    rect(img, GX0 - 2, y - 2, GX1 - GX0 + 4, 14, K['ink']); rect(img, GX0, y, GX1 - GX0, 10, K['st0'])
    if band > 0:
        xa, xb = gx(1.5), gx(lerp(1.5, 12, band)); rect(img, xa, y + 1, xb - xa, 8, acc)
        for k in range(int(xa), int(xb), 6): rect(img, k + int(t * 8) % 6, y + 4, 2, 1, K['white'])
    for v in range(0, 13):
        rect(img, gx(v), y + 12, 1, 4 if v % 3 else 7, K['ink'])
    for v in (0, 3, 6, 9, 12):
        s = str(v); draw_text(img, s, gx(v) - tw(s, 2) // 2, y + 20, K['ink'], 2)
    occ = (GX0 - 4, y - 2, GX1 + 8, y + 34)
    if marker is not None:   # cai do alto e encaixa
        mx = gx(3.12); my = y - 6 - 26 * (1 - eout(cl(marker / 0.5))) + (2 * math.sin(marker * 20) * cl(1 - (marker - 0.5) * 3) if marker > 0.5 else 0)
        rect(img, mx - 1, my - 6, 3, 14, K['ink']); rect(img, mx, my - 5, 1, 12, K['white'])
        pass
        occ = (occ[0], int(min(occ[1], my - 8)), occ[2], occ[3])
    return occ
def spider(img, x, y, t, s=1.0, walk=0.0):
    """aranha original: corpo marrom-acinzentado, pernas longas listradas de bege, abdômen com manchas claras"""
    for side in (-1, 1):
        for k in range(4):
            ph = math.sin(t * 8 * walk + k * 1.7 + (side > 0) * 1.2) * 2 * walk
            a = math.radians(-60 + k * 38 + ph * 6)
            kx = x + side * math.cos(a) * 9 * s; ky = y - 5 * s + math.sin(a) * 6 * s - 4 * s
            fx = x + side * math.cos(a) * 17 * s; fy = y + math.sin(a) * 10 * s + 6 * s
            line(img, x, y, kx, ky, K['ink'], 2); line(img, kx, ky, fx, fy, K['ink'], 2)
            line(img, x, y, kx, ky, K['sk1'], 1); line(img, kx, ky, fx, fy, K['br2'] if (k % 2) else K['sk1'], 1)
    disc(img, x, y, 4 * s, K['br1'], K['ink'])
    disc(img, x, y + 8 * s, 6 * s, K['st0'], K['ink'])
    for dx, dy in ((-2, 6), (2, 9), (0, 11), (-2, 10)): rect(img, x + dx * s, y + dy * s, 1, 1, K['sk2'])
    rect(img, x - 1, y - 2 * s, 1, 1, K['white']); rect(img, x + 1, y - 2 * s, 1, 1, K['white'])
    return (int(x - 19 * s), int(y - 12 * s), int(x + 19 * s), int(y + 16 * s))

def orb(img, cx, cy, r, t, k=1.0):
    for i in range(12):
        a = i * math.tau / 12; line(img, cx, cy, cx + math.cos(a) * r * k, cy + math.sin(a) * r * k, K['silk'], 1)
    for rr in range(5, int(r * k), 5):
        for i in range(12):
            a, b = i * math.tau / 12, (i + 1) * math.tau / 12
            line(img, cx + math.cos(a) * rr, cy + math.sin(a) * rr, cx + math.cos(b) * rr, cy + math.sin(b) * rr, K['st2'] if rr % 10 else K['silk'], 1)

def vbar(img, x, base, h, w, col, lbl, val=None):
    rect(img, x - 1, base - h - 1, w + 2, h + 1, K['ink']); rect(img, x, base - h, w, h, col)
    draw_text(img, lbl, x + w // 2 - tw(lbl, 2) // 2, base + 3, K['white'], 2)
    if val and h > 18: draw_text(img, val, x + w // 2 - tw(val, 2) // 2, base - h + 4, K['ink'], 2)
    return (min(x, x + w // 2 - tw(lbl, 2) // 2) - 1, base - h - 1, max(x + w, x + w // 2 + tw(lbl, 2) // 2) + 1, base + 18)

def vest(img, x, y):
    rect(img, x - 1, y - 1, 20, 24, K['ink']); rect(img, x, y, 18, 22, K['st0']); rect(img, x + 6, y, 6, 6, K['ink'])
    for k in range(3): rect(img, x + 2, y + 8 + k * 5, 14, 1, K['st1'])
    return (x - 2, y - 2, x + 20, y + 24)

def xray(img, x, y, t, k, acc, cross):
    """raio X do pulso: dois ossos e músculo, nenhuma glândula"""
    w, h = 96, 76
    rect(img, x - 1, y - 1, w + 2, h + 2, K['b3']); rect(img, x, y, w, h, K['b0'])
    rect(img, x + 6, y + 22, 84, 34, K['b1'])   # músculo
    for dy in (28, 42): rect(img, x + 8, y + dy, 80, 6, K['b4']); disc(img, x + 88, y + dy + 3, 4, K['b4'])
    for j in range(4): rect(img, x + 92 - 2, y + 22 + j * 8, 4, 5, K['b3'])   # ossinhos da mão
    if k < 1:
        sx = x + w * k; rect(img, sx, y, 2, h, acc)
    if cross > 0:
        cx, cy = x + 52, y + 38
        r = 9 * eout(cl(cross / 0.3)); disc(img, cx, cy, r + 2, K['ink'])
        line(img, cx - r, cy - r, cx + r, cy + r, K['f0'], 3); line(img, cx + r, cy - r, cx - r, cy + r, K['f0'], 3)
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def silkworm(img, x, y, t, s=1.0, spit=0.0):
    """bicho-da-seda gordinho: segmentos claros, cabeça pra direita"""
    n = 7
    for i in range(n):
        bx = x + i * 5 * s; by = y + 1.5 * math.sin(t * 5 - i * 0.8)
        disc(img, bx, by, 5 * s, K['white'], K['ink'])
        rect(img, bx - 1, by - 4 * s, 1, 8 * s, K['st2'])
    hx_ = x + n * 5 * s; hy_ = y + 1.5 * math.sin(t * 5 - n * 0.8) - 1
    disc(img, hx_, hy_, 4.2 * s, K['st2'], K['ink']); rect(img, hx_ + 1, hy_ - 2, 1, 1, K['ink'])
    return (int(x - 6 * s), int(y - 7 * s), int(hx_ + 6 * s), int(y + 7 * s)), (hx_ + 4 * s, hy_ + 1)

def gold_spiral(img, sx, sy, t, k):
    pts = []
    for i in range(int(60 * k)):
        a = i * 0.25 + t * 3; r = 2 + i * 0.35
        pts.append((sx + 18 + math.cos(a) * r, sy + math.sin(a) * r * 0.7))
    line(img, sx, sy, *(pts[0] if pts else (sx, sy)), K['f1'], 1)
    for a, b in zip(pts, pts[1:]): line(img, a[0], a[1], b[0], b[1], K['f1'] if int(a[0]) % 3 else K['f2'], 1)

def box_spiders(img, x, y, t, alive, gulp_t):
    w, h = 104, 62
    rect(img, x - 1, y - 1, w + 2, h + 2, K['st2']); rect(img, x, y, w, h, K['b0'])
    rect(img, x + 2, y + 2, 3, h - 4, K['b1'])   # reflexo do vidro
    pos = [(22, 22), (52, 18), (80, 26), (34, 44), (70, 46)]
    for i, (px_, py) in enumerate(pos):
        if i >= alive: continue
        jx = 3 * math.sin(t * 3 + i * 2); jy = 2 * math.cos(t * 2.4 + i)
        spider(img, x + px_ + jx, y + py + jy, t + i, 0.55, walk=1.0)
    if gulp_t is not None and gulp_t < 0.4:   # nuvenzinha de briga
        for k in range(6):
            a = k + t * 10; rect(img, x + 52 + math.cos(a) * 10, y + 32 + math.sin(a) * 6, 3, 3, K['st2'])
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def spool_puff(img, x, y, t, k):
    """o carretel engasga: fiapo caindo e fumacinha"""
    if k <= 0: return
    L = 6 + 4 * math.sin(t * 6)
    line(img, x, y, x + 3, y + L * cl(k * 2), K['silk'], 1)
    for i in range(4):
        a = (k * 0.8 + i * 0.25) % 1.0
        disc(img, x + 2 + i * 2 + a * 6, y - 4 - a * 18, 2 + a * 2, K['st1'] if i % 2 else K['st2'])
