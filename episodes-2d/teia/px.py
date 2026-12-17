"""Utilitários de pixel art: paleta, pontilhado, formas, texto e rótulos (no padrão da série)."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))
def hx(s): s = s.lstrip('#'); return np.array([int(s[i:i+2], 16) for i in (0, 2, 4)], np.uint8)
def ramp(*h): return np.stack([hx(c) for c in h])

R = dict(
    sky=ramp('#07060f', '#0b0a18', '#120f26', '#1a1636', '#241e4a'),
    pineA=ramp('#0d0b1c', '#15122a', '#1e1a3a', '#2a2450'),
    pineB=ramp('#0f0e20', '#1a1836', '#26224c', '#363068'),
    grass=ramp('#0e1a10', '#16261a', '#203624', '#2e4a30', '#46683e'),
    moss=ramp('#14200e', '#203414', '#34521c', '#4e7426', '#74983a', '#a6c45a'),
    bark=ramp('#1a1010', '#2a1a16', '#3e281e', '#583a28', '#77503a'),
    stone=ramp('#16141e', '#24212e', '#353140', '#4a4556', '#625c70', '#7e7790'),
    wood=ramp('#1e120c', '#301e14', '#4a2e1c', '#6a4428', '#8e5e36', '#b07a48'),
    musc=ramp('#2a0a1e', '#4a1028', '#721a30', '#9c2836', '#c23e3e', '#df6a52', '#f49a76', '#ffd0ae'),
    peri=ramp('#8e4a5c', '#b56e78', '#d6979a', '#efc2bc'),
    fat=ramp('#6a3a1e', '#9c6526', '#c99232', '#e8bd4a', '#f8de74', '#fff6c0'),
    sept=ramp('#9a5a5a', '#c78478', '#e6ae9a'),
    derm=ramp('#a8505e', '#c86c74', '#e08e8e', '#f2b0a8', '#ffd4c8'),
    epi=ramp('#8a3a52', '#b8586a', '#d87e84', '#f0a8a0', '#ffd8cc'),
    corn=ramp('#c08a6a', '#e2b48e', '#f6dab4'),
    bone=ramp('#4a3a36', '#7a6650', '#a8926e', '#d0be96', '#f0e4c4'),
    vwall=ramp('#4a0a1e', '#7a1426', '#ab2632', '#d84a44', '#f27c66'),
    rbc=ramp('#6a0a1a', '#b21a2c', '#e23a3e', '#ff7a68', '#ffd2c0'),
    myo=ramp('#2a1650', '#4e2c8e', '#7c52c8', '#ad88f0', '#e4d0ff'),
    teal=ramp('#0c2a2c', '#14504c', '#1f7f7a', '#3fb8a8', '#7fe8d0', '#d0fff0'),
    gold=ramp('#3a2408', '#6a4210', '#a86a18', '#e0a030', '#f8d060', '#fff2b0'),
    red=ramp('#2a0610', '#5a0e1c', '#9a1a26', '#d93a3a', '#ff7a5a', '#ffc0a0'),
    cyto=ramp('#3a1a3a', '#5e2c56', '#8a4470', '#b46a8a', '#d8a0b0', '#f4d0d8'),
    nuc=ramp('#1c1040', '#2e1c66', '#46308e', '#6a50b8', '#9a80e0', '#d0c0ff'),
    iris=ramp('#3a2004', '#7a4808', '#c07a10', '#f0b028', '#ffd860', '#fff4b0'),
    sclera=ramp('#4a4458', '#7c7488', '#b0a8bc', '#dcd6e4', '#f8f4fc'),
    heart=ramp('#2a0614', '#4e0c20', '#7e1628', '#b02434', '#d84a48', '#f27e66', '#ffbca0'),
    vein=ramp('#141640', '#22286a', '#34409a', '#5068c8', '#80a0f0'),
    fatH=ramp('#5a4010', '#9a7420', '#d0aa38', '#f0d468', '#fff4b0'),
    track=ramp('#3a1410', '#5e2218', '#8a3424', '#b04a30', '#d0704a'),
    metal=ramp('#3a352c', '#5e5748', '#8a826c', '#b8af94', '#e2dabe', '#fff6dc'),
    glass=ramp('#14243a', '#20405a', '#30607e', '#4a8aa8', '#7cbcd0', '#c4f0f8'),
)
C = dict(ink=hx('#0b0a18'), white=hx('#fff8e7'), cream=hx('#f2e6c4'), dim=hx('#9e94d0'), gold=R['gold'][3], red=R['red'][3], teal=R['teal'][4],
         lav=hx('#c9c0f0'), black=hx('#05040a'))

B4 = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]], np.float32) / 16 + 1 / 32
_BAY = {}
def bay(h, w):
    k = (h, w)
    if k not in _BAY:
        yy, xx = np.mgrid[0:h, 0:w]; _BAY[k] = B4[yy % 4, xx % 4]
    return _BAY[k]

def quant(val, rmp, b, spread=0.9):
    n = len(rmp)
    i = np.clip(np.floor(val * n + (b - 0.5) * spread), 0, n - 1).astype(np.int32)
    return rmp[i]

def vnoise(x, y, seed=0, f=1.0):
    x = np.asarray(x, float) * f; y = np.asarray(y, float) * f
    xi = np.floor(x).astype(np.int64); yi = np.floor(y).astype(np.int64)
    xf = x - xi; yf = y - yi
    def h(a, b):
        v = (a * 374761393 + b * 668265263 + seed * 1442695041) & 0xffffffff
        v = (v ^ (v >> 13)) * 1274126177 & 0xffffffff
        return ((v ^ (v >> 16)) & 0xffff) / 65535.0
    u = xf * xf * (3 - 2 * xf); v = yf * yf * (3 - 2 * yf)
    return (h(xi, yi) * (1 - u) + h(xi + 1, yi) * u) * (1 - v) + (h(xi, yi + 1) * (1 - u) + h(xi + 1, yi + 1) * u) * v

def fbm(x, y, seed=0, f=0.05, o=3):
    s, a, t = 0, 0.5, 0
    for k in range(o):
        s += a * vnoise(x, y, seed + k * 17, f * 2 ** k); t += a; a *= 0.5
    return s / t

def lloyd(pts, box, it=4, n=40000, seed=1):
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    samp = np.column_stack([rng.uniform(x0, x1, n), rng.uniform(y0, y1, n)])
    for _ in range(it):
        _, idx = cKDTree(pts).query(samp)
        cnt = np.bincount(idx, minlength=len(pts))
        sx = np.bincount(idx, samp[:, 0], len(pts)); sy = np.bincount(idx, samp[:, 1], len(pts))
        ok = cnt > 0
        pts[ok] = np.column_stack([sx[ok] / cnt[ok], sy[ok] / cnt[ok]])
    return pts

def ease(x): x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def eout(x): x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def ein(x): x = min(max(x, 0.0), 1.0); return x ** 3
def cl(x): return min(max(x, 0.0), 1.0)

# ---------- formas ----------
def poly_mask(h, w, pts):
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).polygon([(round(x), round(y)) for x, y in pts], fill=1)
    return np.array(m, bool)

def rect(img, x, y, w, h, col):
    H, W = img.shape[:2]
    x0, y0, x1, y1 = max(0, int(x)), max(0, int(y)), min(W, int(x + w)), min(H, int(y + h))
    if x0 < x1 and y0 < y1: img[y0:y1, x0:x1] = col

def line(img, x0, y0, x1, y1, col, u=1.0):
    x1 = x0 + (x1 - x0) * u; y1 = y0 + (y1 - y0) * u
    H, W = img.shape[:2]
    n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    xs = np.round(np.linspace(x0, x1, n)).astype(int); ys = np.round(np.linspace(y0, y1, n)).astype(int)
    ok = (xs >= 0) & (xs < W) & (ys >= 0) & (ys < H); img[ys[ok], xs[ok]] = col

def disc(img, cx, cy, r, rmp, outline=True, light=(0.6, 0.8), flat=False):
    """bolinha sombreada; rmp[0] = contorno, o resto = rampa"""
    H, W = img.shape[:2]
    x0, y0 = max(int(cx - r - 1), 0), max(int(cy - r - 1), 0)
    x1, y1 = min(int(cx + r + 2), W), min(int(cy + r + 2), H)
    if x0 >= x1 or y0 >= y1: return
    yy, xx = np.mgrid[y0:y1, x0:x1]
    dx, dy = xx + 0.5 - cx, yy + 0.5 - cy; d = np.hypot(dx, dy)
    m = d <= r
    rr = max(r, 0.5)
    sh = 0.6 - 0.45 * (dx * light[0] + dy * light[1]) / rr - 0.25 * (d / rr) ** 2
    if flat: sh = np.full_like(sh, 0.6)
    c = quant(np.clip(sh, 0, 0.999), rmp[1:], bay(H, W)[y0:y1, x0:x1])
    reg = img[y0:y1, x0:x1]
    reg[m] = c[m]
    if outline: reg[m & (d > r - 1.0)] = rmp[0]

def fill_shaded(img, mask, rmp, cx, cy, r, b=None, light=(0.6, 0.8), extra=None):
    H, W = img.shape[:2]
    yy, xx = np.nonzero(mask)
    if len(yy) == 0: return
    dx, dy = xx + .5 - cx, yy + .5 - cy
    sh = 0.62 - 0.4 * (dx * light[0] + dy * light[1]) / max(r, 1) - 0.2 * (np.hypot(dx, dy) / max(r, 1)) ** 2
    if extra is not None: sh = sh + extra[yy, xx]
    img[yy, xx] = quant(np.clip(sh, 0, .999), rmp, bay(H, W)[yy, xx])

def outline_mask(img, mask, col):
    p = np.pad(mask, 1)
    ring = (~mask) & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:])
    img[ring] = col

def blit(img, spr, x, y, flip=False):
    """cola um sprite RGBA (uint8) com canal alfa binário"""
    if flip: spr = spr[:, ::-1]
    H, W = img.shape[:2]; h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    sx0, sy0 = max(0, -x), max(0, -y); x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1: return
    s = spr[sy0:sy0 + (y1 - y0), sx0:sx0 + (x1 - x0)]
    a = s[..., 3] > 0
    reg = img[y0:y1, x0:x1]; reg[a] = s[..., :3][a]

def up(img, k):
    return np.repeat(np.repeat(img, k, 0), k, 1)

def darken(img, mask, f=0.6):
    img[mask] = (img[mask].astype(np.uint16) * int(f * 256) >> 8).astype(np.uint8)

# ---------- texto (fonte 5x7 da série) ----------
FONT = json.load(open(os.path.join(HERE, 'font.json')))
def glyph(c): return FONT.get(c, FONT['?'])
def text_w(s, sc=1): return max(0, sum((glyph(c)['w'] + 1) * sc for c in s) - sc)
def text(img, s, x, y, col, sc=1):
    H, W = img.shape[:2]
    cx = int(round(x)); y = int(round(y))
    for c in s:
        g = glyph(c)
        for gx, gy in g['px']:
            X, Y = cx + gx * sc, y + gy * sc
            if 0 <= X and X + sc <= W and 0 <= Y and Y + sc <= H: img[Y:Y + sc, X:X + sc] = col
        cx += (g['w'] + 1) * sc
    return cx - int(round(x)) - sc
def outlined(img, s, x, y, col, sc=1, ol=None, r=None):
    ol = C['ink'] if ol is None else ol
    r = (2 if sc >= 2 else 1) if r is None else r
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            if dx or dy: text(img, s, x + dx, y + dy, ol, sc)
    text(img, s, x, y, col, sc)
def center(img, s, y, col, sc=1, cx=180):
    outlined(img, s, cx - text_w(s, sc) / 2, y, col, sc)
