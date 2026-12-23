"""O escolhido do deserto — versão dentro das REGRAS PERMANENTES.
Arte em 270x480 (ampliada 4x), paleta de 24 cores, personagem do rig a 12 fps, câmera e partículas a 30 fps.
python3 ep.py --frames 1,9.5     -> stills/   |   python3 ep.py   -> video.mp4 + checagens"""
import math, os, sys, json
import numpy as np
from PIL import Image
import rig, poses
from px import FONT, glyph

AW, AH, FPS = 270, 480, 30
SAFE = (30, 67, 240, 312)          # x0, y0, x1, y1 (pixels de arte)
RIGHT_COL = (225, 0, 270, 210)     # botões do app
GROUND = 297
def hx(s): s = s.lstrip('#'); return np.array([int(s[i:i+2], 16) for i in (0, 2, 4)], np.uint8)
BASE = ['#160c1c', '#2e1e36', '#4e3046', '#8a5a48', '#bf8c5c', '#e8c27e', '#fbe2a0',
        '#1e1030', '#3a1840', '#6a2444', '#a8403e', '#e07a44',
        '#1a2050', '#3e62b0', '#a8dcff', '#6a4232', '#946244', '#4a2634', '#9a5c4a', '#4a3440',
        '#f2e6c4', '#fff8e7', '#6e5a7e']
K = {n: hx(c) for n, c in zip(['ink', 'deep', 'purp', 'sand1', 'sand2', 'sand3', 'sand4', 'sky0', 'sky1', 'sky2', 'sky3', 'sky4',
                               'blue0', 'blue1', 'blue2', 'leath', 'leath2', 'face0', 'face1', 'pants', 'cream', 'white', 'haze'], BASE)}
ACCENTS = dict(hook='#f0b93a', ch1='#f0b93a', ch2='#e078aa', ch3='#e0503a', verdict='#e0503a')

_LUT = {}
def quantize(img, accent):
    key = accent
    if key not in _LUT:
        pal = np.stack([hx(c) for c in BASE + [accent]]).astype(np.int32)
        g = np.arange(32) * 8 + 4
        cube = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)
        d = ((cube[:, None, :] - pal[None, :, :]) ** 2).sum(-1)
        _LUT[key] = (pal[d.argmin(1)].astype(np.uint8)).reshape(32, 32, 32, 3)
    q = (img >> 3).astype(np.intp)
    return _LUT[key][q[..., 0], q[..., 1], q[..., 2]]

# ---------------- utilidades de desenho ----------------
def rect(img, x, y, w, h, col):
    x0, y0, x1, y1 = max(0, int(round(x))), max(0, int(round(y))), min(img.shape[1], int(round(x + w))), min(img.shape[0], int(round(y + h)))
    if x0 < x1 and y0 < y1: img[y0:y1, x0:x1] = col
def line(img, x0, y0, x1, y1, col, w=1):
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for k in range(n):
        u = k / max(n - 1, 1); x = int(round(x0 + (x1 - x0) * u)); y = int(round(y0 + (y1 - y0) * u))
        rect(img, x - (w // 2), y - (w // 2), w, w, col)
def disc(img, cx, cy, r, col, ol=None):
    yy, xx = np.ogrid[:img.shape[0], :img.shape[1]]
    m = (xx + .5 - cx) ** 2 + (yy + .5 - cy) ** 2 <= r * r
    if ol is not None:
        m2 = (xx + .5 - cx) ** 2 + (yy + .5 - cy) ** 2 <= (r + 1) ** 2
        img[m2] = ol
    img[m] = col
def blit(img, spr, x, y, tint=None, alpha_only=False):
    h, w = spr.shape[:2]; x, y = int(round(x)), int(round(y))
    sx0, sy0 = max(0, -x), max(0, -y); x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(img.shape[1], x + w), min(img.shape[0], y + h)
    if x0 >= x1 or y0 >= y1: return
    s = spr[sy0:sy0 + y1 - y0, sx0:sx0 + x1 - x0]; a = s[..., 3] > 0
    reg = img[y0:y1, x0:x1]
    reg[a] = tint if tint is not None else s[..., :3][a]
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def eout(u): u = min(max(u, 0.0), 1.0); return 1 - (1 - u) ** 3
def cl(u): return min(max(u, 0.0), 1.0)
def lerp(a, b, u): return a + (b - a) * u

# ---------------- texto (sempre com contorno, na zona segura, sem digitação) ----------------
BOXES = []      # caixas de texto do quadro (para checar colisão)
def tw(s, sc): return sum((glyph(c)['w'] + 1) * sc for c in s) - sc
def draw_text(img, s, x, y, col, sc):
    cx = int(x)
    for c in s:
        g = glyph(c)
        for gx, gy in g['px']: rect(img, cx + gx * sc, y + gy * sc, sc, sc, col)
        cx += (g['w'] + 1) * sc
def text(img, s, x, y, col, sc=2, ol=None, record=True):
    ol = K['ink'] if ol is None else ol
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx or dy: draw_text(img, s, x + dx, y + dy, ol, sc)
    draw_text(img, s, x, y, col, sc)
    if record: BOXES.append((x - 1, y - 1, x + tw(s, sc) + 1, y + 7 * sc + 1, s))
def wrap(s, sc, maxw):
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tw(t, sc) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def title(img, main, col, sub=None, subcol=None, y=88):
    """até 2 níveis; centrado na coluna útil (x 30..225); nunca passa de y 168 (abaixo fica a ação)"""
    x0, x1 = 30, 225
    def layout(sc):
        ls = wrap(main, sc, x1 - x0 - 6)
        h = len(ls) * (7 * sc + 4) + (len(wrap(sub, 2, x1 - x0 - 6)) * 18 + 2 if sub else 0)
        ok = all(tw(l, sc) <= x1 - x0 - 4 for l in ls) and y + h <= 170
        return ls, ok
    ls, ok = layout(3)
    sc = 3
    if not ok: ls, ok = layout(2); sc = 2
    for l in ls:
        text(img, l, (x0 + x1 - tw(l, sc)) // 2, y, col, sc); y += 7 * sc + 4
    if sub:
        for l in wrap(sub, 2, x1 - x0 - 6):
            text(img, l, (x0 + x1 - tw(l, 2)) // 2, y + 2, subcol if subcol is not None else K['cream'], 2); y += 18
    return y

# ---------------- cenário: deserto em faixas chapadas, 3 camadas de paralaxe ----------------
DW = 420
def _build_desert():
    yy, xx = np.mgrid[0:AH, 0:DW]
    sky = np.zeros((AH, DW, 3), np.uint8)
    bands = [(0, 'sky0'), (120, 'sky1'), (175, 'sky2'), (215, 'sky3'), (240, 'sky4')]
    for y0, n in bands: sky[yy >= y0] = K[n]
    # sol baixo (pontilhado só aqui, área pequena)
    d = np.hypot(xx - 300, yy - 236)
    sky[d < 17] = K['sand4']; sky[(d >= 17) & (d < 21) & ((xx + yy) % 2 == 0)] = K['sand3']
    rng = np.random.default_rng(3)
    stars = [(int(rng.uniform(0, DW)), int(rng.uniform(10, 110))) for _ in range(70)]
    far = np.zeros((AH, DW), bool); mid = np.zeros((AH, DW), bool)
    rf = 222 + 10 * np.sin(xx * 0.022) + 6 * np.sin(xx * 0.057 + 1)
    rm = 252 + 12 * np.sin(xx * 0.031 + 2) + 5 * np.sin(xx * 0.09)
    far = yy >= rf; mid = yy >= rm
    farc = np.zeros_like(sky); farc[:] = K['sky2']; farc[(np.cos(xx * 0.022) > 0.2)] = K['purp']
    farc[np.abs(yy - rf) < 1] = K['sky3']
    midc = np.zeros_like(sky); midc[:] = K['sand1']; midc[np.cos(xx * 0.031 + 2) < -0.1] = K['purp']
    midc[np.abs(yy - rm) < 1.2] = K['sand2']
    near = yy >= GROUND - 6 + 3 * np.sin(xx * 0.05)
    nearc = np.zeros_like(sky); nearc[:] = K['sand2']
    nearc[yy > GROUND + 14] = K['sand1']; nearc[yy > GROUND + 60] = K['purp']
    rip = (np.sin(xx * 0.12 + np.sin(yy * 0.15) * 3) > 0.985) & (yy > GROUND + 4) & ((yy % 6) == 0)
    nearc[rip] = K['sand3']
    nearc[np.abs(yy - (GROUND - 6 + 3 * np.sin(xx * 0.05))) < 1] = K['sand3']
    return dict(sky=sky, stars=stars, far=far, farc=farc, mid=mid, midc=midc, near=near, nearc=nearc)
DES = _build_desert()

def desert(t, camx):
    def cut(a, k):
        x = int(round(camx * k)) % (DW - AW); return a[:, x:x + AW]
    img = cut(DES['sky'], 0.05).copy()
    for i, (sx, sy) in enumerate(DES['stars']):
        x = (sx - int(camx * 0.05)) % DW
        if x < AW and (int(t * 3 + i * 7) % 11) != 0: img[sy, x] = K['cream'] if i % 3 else K['white']
    m = cut(DES['far'], 0.3); img[m] = cut(DES['farc'], 0.3)[m]
    m = cut(DES['mid'], 0.6); img[m] = cut(DES['midc'], 0.6)[m]
    m = cut(DES['near'], 1.0); img[m] = cut(DES['nearc'], 1.0)[m]
    # areia ao vento (partículas a 30 fps)
    rng = np.random.default_rng(1)
    for k in range(40):
        x = (rng.uniform(0, AW) + t * rng.uniform(50, 110)) % AW
        y = rng.uniform(200, GROUND + 10) + math.sin(t * 2 + k) * 3
        rect(img, x, y, 2, 1, K['sand3'] if k % 3 else K['sand4'])
    return img

# ---------------- personagem (rig a 12 fps, sombra projetada, capa atrasada) ----------------
YAW = math.pi / 2 * 0.62
_SC = {}
BUILD = None
def hero_sprite(pose, scale=1.0, size=(96, 132), origin=(44, 6), center=None, yaw=YAW, squash=1.0):
    key = (json.dumps({k: (list(v) if isinstance(v, (tuple, np.ndarray)) else v) for k, v in pose.items()}, sort_keys=True, default=float), scale, size, origin, str(center), yaw, squash, id(BUILD))
    if key not in _SC:
        im, info = rig.render(pose, yaw, size=size, origin=origin, scale=scale, center=center, build=BUILD)
        if squash != 1.0:   # esmagar/esticar (quadros curtos)
            h = im.shape[0]; nh = int(round(h * squash))
            idx = np.clip(((np.arange(nh) + 0.5) / squash).astype(int), 0, h - 1)
            im2 = np.zeros_like(im)
            if nh <= h: im2[h - nh:] = im[idx]
            else: im2[:] = im[idx][nh - h:]
            im = im2
        _SC[key] = (im, info)
    return _SC[key]

def put_hero(img, x, pose, squash=1.0, shadow=True, holo_tint=False):
    spr, info = hero_sprite(pose, squash=squash)
    X, Y = x - 44, GROUND + 6 - 132
    if shadow:   # sombra projetada para a direita (luz de cima-esquerda), achatada
        a = spr[..., 3] > 0
        ys, xs = np.nonzero(a)
        if len(ys):
            base = ys.max()
            for y_, x_ in zip(ys[::1], xs[::1]):
                h_ = base - y_
                sy = int(Y + base - h_ * 0.22); sx = int(X + x_ + h_ * 0.55)
                if 0 <= sy < AH and 0 <= sx < AW and sy >= GROUND - 4: img[sy, sx] = K['purp']
    blit(img, spr, X, Y)
    if holo_tint:   # luz do holograma tinge a borda direita
        a = spr[..., 3] > 0
        edge = a & ~np.roll(a, -1, 1)
        ys, xs = np.nonzero(edge)
        for y_, x_ in zip(ys, xs):
            if 0 <= Y + y_ < AH and 0 <= X + x_ < AW and (y_ % 2 == 0): img[Y + y_, X + x_] = K['blue2']
    return {k: (X + v[0], Y + v[1]) for k, v in info.items()}

def P(**k):
    d = dict(rig.POSE0); d.update(k); return d
def mixp(a, b, u):
    out = dict(a)
    for k, v in b.items():
        va = a.get(k)
        if isinstance(v, (int, float)) and isinstance(va, (int, float)) and not isinstance(v, bool): out[k] = va + (v - va) * u
        elif isinstance(v, tuple) and isinstance(va, tuple): out[k] = tuple(x + (y - x) * u for x, y in zip(va, v))
        else: out[k] = v if u >= 0.5 else va
    return out
def keyp(keys, t):
    """poses-chave com quadros desenhados: amostra a 12 fps (sem interpolação suave entre quadros)"""
    t = math.floor(t * 12) / 12
    if t <= keys[0][0]: return dict(keys[0][1])
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t < t1:
            u = (t - t0) / (t1 - t0)
            return mixp(a, b, ease(u))
    return dict(keys[-1][1])
def breathe(p, t):
    f = int(t * 12) // 6 % 2      # respiração de 2 quadros
    q = dict(p); q['hips_y'] = p.get('hips_y', 0) - f * 0.6; q['chest'] = (p['chest'][0] - f * 0.03, p['chest'][1], p['chest'][2])
    if (t % 3.1) < 1 / 12 * 2: q['blink'] = True
    return q

IDLE = poses.KEY['PARADO']

# ---------------- Watt (mascote) ----------------
def watt(img, x, y, t, mood='ok', s=1, needle=0.2):
    """caixinha flutuante com mostrador; s = escala nativa (1 ou 2)"""
    bob = round(math.sin(t * 4) * 1.5)
    y = y + bob
    W_, H_ = 22 * s, 24 * s
    rect(img, x - 1, y - 1, W_ + 2, H_ + 2, K['ink'])
    rect(img, x, y, W_, H_, K['sand3']); rect(img, x, y + H_ - 4 * s, W_, 4 * s, K['sand2']); rect(img, x + 2 * s, y + 2 * s, W_ - 4 * s, 2 * s, K['sand4'])
    rect(img, x + W_ - 2 * s, y, 2 * s, H_, K['sand2'])
    # olhos
    for ex in (x + 6 * s, x + 14 * s):
        if mood == 'squint': rect(img, ex - 2 * s, y + 7 * s, 4 * s, s, K['ink'])
        elif mood == 'wow': rect(img, ex - 2 * s, y + 5 * s, 4 * s, 4 * s, K['ink']); rect(img, ex - s, y + 6 * s, s, s, K['white'])
        else: rect(img, ex - s, y + 5 * s, 2 * s, 3 * s, K['ink'])
    # boca (padrão v2): sorriso no 'ok', reta no 'squint', aberta no 'wow' (o mostrador não pode parecer boca triste)
    mx, my = x + 10 * s, y + 10 * s
    if mood == 'wow': rect(img, mx - s, my, 3 * s, 2 * s, K['ink'])
    elif mood == 'squint': rect(img, mx - 2 * s, my + s, 5 * s, s, K['ink'])
    else: rect(img, mx - 2 * s, my, s, s, K['ink']); rect(img, mx - s, my + s, 3 * s, s, K['ink']); rect(img, mx + 2 * s, my, s, s, K['ink'])
    # mostrador
    cx, cy, r = x + 11 * s, y + 21 * s, 6 * s
    # padrão v2: o mostrador é uma telinha clara com moldura (antes era um bloco escuro em arco que parecia boca triste)
    rect(img, cx - r - 2 * s, cy - r - 2 * s, 2 * r + 4 * s, r + 3 * s, K['ink'])
    rect(img, cx - r - s, cy - r - s, 2 * r + 2 * s, r + s, K['white'])
    rect(img, cx - s, cy - 2 * s, 2 * s, s + 1, K['ink'])   # pino da agulha
    for a in np.linspace(0, 1, 24 * s):
        ang = math.pi * (1 - a); col = K['blue2'] if a < 0.4 else K['sand4'] if a < 0.7 else None
        for rr in range(r - 2 * s, r):
            X, Y = int(cx + math.cos(ang) * rr), int(cy - math.sin(ang) * rr)
            if 0 <= X < AW and 0 <= Y < AH: img[Y, X] = col if col is not None else ACC
    ang = math.pi * (1 - needle)
    line(img, cx, cy - 1, cx + math.cos(ang) * (r - 2 * s), cy - 1 - math.sin(ang) * (r - 2 * s), K['ink'], w=s)
    # hélice
    ph = int(t * 30) % 2
    rect(img, x + W_ // 2 - (6 if ph else 3) * s, y - 3 * s, (12 if ph else 6) * s, s, K['ink'])
    rect(img, x + W_ // 2 - s // 2, y - 2 * s, s, 2 * s, K['ink'])
    if mood == 'wow':   # "!"
        rect(img, x + W_ + 3, y - 2, 2 * s, 6 * s, ACC); rect(img, x + W_ + 3, y - 2 + 8 * s, 2 * s, 2 * s, ACC)
    return (x - 1, y - 4 * s, x + W_ + 6, y + H_ + 1)

# ---------------- holograma (painel azul no próprio cenário) ----------------
HP = (122, 182, 222, 286)     # x0, y0, x1, y1
def holo_panel(img, t, k=1.0, box=HP, src=None):
    x0, y0, x1, y1 = box
    if k <= 0: return
    h = int((y1 - y0) * ease(k))
    yc = (y0 + y1) // 2
    ya, yb = yc - h // 2, yc + h // 2
    reg = img[ya:yb, x0:x1]
    m = np.zeros(reg.shape[:2], bool); m[::2] = True     # linhas de varredura (faixas chapadas)
    reg[m] = K['blue0']
    rect(img, x0, ya, x1 - x0, 1, K['blue2']); rect(img, x0, yb - 1, x1 - x0, 1, K['blue2'])
    rect(img, x0, ya, 1, yb - ya, K['blue1']); rect(img, x1 - 1, ya, 1, yb - ya, K['blue1'])
    if src is not None and k > 0.5:   # feixe saindo do olho/mão
        line(img, src[0], src[1], x0, ya + 4, K['blue1']); line(img, src[0], src[1], x0, yb - 4, K['blue1'])

ACC = hx('#f0b93a')
