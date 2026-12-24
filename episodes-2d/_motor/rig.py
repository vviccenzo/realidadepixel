"""Personagem do deserto como rig de partes 3D (SDF) projetado em pixel art.
Mesmas partes em qualquer vista (frente, perfil, 3/4) e qualquer pose; acabamento por regras de pixel art:
4 tons por material com troca de matiz (sombra roxa/azul, luz amarela), sem pontilhado,
contorno escuro só no lado da sombra, luz de recorte no lado iluminado."""
import math
import numpy as np

def hx(s): s = s.lstrip('#'); return np.array([int(s[i:i+2], 16) for i in (0, 2, 4)], np.uint8)
MAT = {   # 4 tons: sombra (fria) -> luz (quente)
    'robe':  ['#4e3046', '#8a5a48', '#bf8c5c', '#e8c27e'],
    'cape':  ['#2e1e36', '#563446', '#7e5244', '#a87652'],
    'wool':  ['#3a2840', '#6a4650', '#9a6c56', '#c8986a'],
    'scarf': ['#1a2050', '#2a3a80', '#3e62b0', '#78a0dc'],
    'skin':  ['#4a2638', '#8a4e44', '#b8765a', '#e0a47c'],
    'leath': ['#26162a', '#46282e', '#6a4232', '#946244'],
    'pants': ['#2a1e34', '#4a3440', '#6e5048', '#94704e'],
    'metal': ['#4a3a4e', '#8a7460', '#c8ae78', '#f4e0a4'],
    'eye':   ['#bfe8ff', '#bfe8ff', '#e8f8ff', '#ffffff'],
    'inside': ['#140c1a', '#1e1224', '#2a1830', '#2a1830'],
    'face':  ['#2a1424', '#4a2634', '#6e3e3e', '#9a5c4a'],
    'tunic': ['#1a2050', '#2a3a80', '#3e62b0', '#78a0dc'],
    'turban':['#4e3046', '#a8403e', '#e07a44', '#fbe2a0'],
    'beard': ['#26162a', '#46282e', '#6a4232', '#946244'],
    'eyeD':  ['#160c1c', '#160c1c', '#160c1c', '#fff8e7'],
    'fur':   ['#6a4232', '#a06a44', '#d0a066', '#f2d49a'],
    'furw':  ['#8a6a6a', '#c8a8a0', '#f2e6c4', '#fff8e7'],
    'pinkk': ['#6a2a4a', '#a8506a', '#e078aa', '#f8b0c8'],
    'mong':  ['#3a2420', '#6a4232', '#946244', '#c8986a'],
    'snake': ['#3a2420', '#6a4232', '#a8783e', '#e0b060'],
    'belly': ['#8a5a48', '#bf8c5c', '#e8c27e', '#fbe2a0'],
    'suit':  ['#160c1c', '#2e1e36', '#4e3046', '#6e5a7e'],
    'suit2': ['#1e1030', '#3a1840', '#563446', '#8a7a9a'],
    'cloak': ['#160c1c', '#1e1030', '#2e1e36', '#4e3046'],
    'hair':  ['#160c1c', '#1e1030', '#2e1e36', '#4a2634'],
    'pale':  ['#4a2634', '#9a5c4a', '#bf8c5c', '#e8c27e'],
    'snakeb':['#2e1e36', '#4a2634', '#6a4232', '#946244'],
}
MAT = {k: np.stack([hx(c) for c in v]) for k, v in MAT.items()}
OUTD = hx('#160c1c')
MID = {k: i for i, k in enumerate(MAT)}

# ---------- SDFs ----------
def sd_capsule(p, a, b, ra, rb):
    pa = p - a; ba = b - a
    h = np.clip((pa @ ba) / max(ba @ ba, 1e-9), 0, 1)
    return np.linalg.norm(pa - h[:, None] * ba, axis=1) - (ra + (rb - ra) * h)
def sd_ell(p, c, r, Rm=None):
    q = p - c
    if Rm is not None: q = q @ Rm
    k0 = np.linalg.norm(q / r, axis=1); k1 = np.linalg.norm(q / (r * r), axis=1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def sd_box(p, c, half, rad=0.0, Rm=None):
    q = p - c
    if Rm is not None: q = q @ Rm
    d = np.abs(q) - (np.asarray(half) - rad)
    return np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(np.max(d, axis=1), 0) - rad
# ---- as mesmas três contas compiladas (numba), ~10x mais rápidas; sem numba, valem as de cima ----
try:
    from numba import njit
    @njit(cache=True, fastmath=False)
    def _cap(p, a, b, ra, rb):
        n = len(p); o = np.empty(n); b0, b1, b2 = b[0] - a[0], b[1] - a[1], b[2] - a[2]; bb = max(b0 * b0 + b1 * b1 + b2 * b2, 1e-9)
        for i in range(n):
            x, y, z = p[i, 0] - a[0], p[i, 1] - a[1], p[i, 2] - a[2]; h = min(max((x * b0 + y * b1 + z * b2) / bb, 0.), 1.)
            x -= h * b0; y -= h * b1; z -= h * b2; o[i] = math.sqrt(x * x + y * y + z * z) - (ra + (rb - ra) * h)
        return o
    @njit(cache=True, fastmath=False)
    def _ell(p, c, r, R):
        n = len(p); o = np.empty(n)
        for i in range(n):
            a, b, d = p[i, 0] - c[0], p[i, 1] - c[1], p[i, 2] - c[2]
            x = (a * R[0, 0] + b * R[1, 0] + d * R[2, 0]) / r[0]; y = (a * R[0, 1] + b * R[1, 1] + d * R[2, 1]) / r[1]; z = (a * R[0, 2] + b * R[1, 2] + d * R[2, 2]) / r[2]
            k0 = math.sqrt(x * x + y * y + z * z); x /= r[0]; y /= r[1]; z /= r[2]; o[i] = k0 * (k0 - 1) / max(math.sqrt(x * x + y * y + z * z), 1e-6)
        return o
    @njit(cache=True, fastmath=False)
    def _box(p, c, hf, rad, R):
        n = len(p); o = np.empty(n)
        for i in range(n):
            a, b, d = p[i, 0] - c[0], p[i, 1] - c[1], p[i, 2] - c[2]
            x = abs(a * R[0, 0] + b * R[1, 0] + d * R[2, 0]) - hf[0] + rad; y = abs(a * R[0, 1] + b * R[1, 1] + d * R[2, 1]) - hf[1] + rad; z = abs(a * R[0, 2] + b * R[1, 2] + d * R[2, 2]) - hf[2] + rad
            m = max(x, y, z); x = max(x, 0.); y = max(y, 0.); z = max(z, 0.); o[i] = math.sqrt(x * x + y * y + z * z) + min(m, 0.) - rad
        return o
    _I3 = np.eye(3); _f = lambda v: np.ascontiguousarray(np.asarray(v, float))
    def sd_capsule(p, a, b, ra, rb): return _cap(_f(p), _f(a), _f(b), float(ra), float(rb))
    def sd_ell(p, c, r, Rm=None): return _ell(_f(p), _f(c), _f(np.broadcast_to(r, 3)), _I3 if Rm is None else _f(Rm))
    def sd_box(p, c, half, rad=0.0, Rm=None): return _box(_f(p), _f(c), _f(np.broadcast_to(half, 3)), float(rad), _I3 if Rm is None else _f(Rm))
except ImportError: pass
def rotx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def roty(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rotz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def V(*a): return np.array(a, float)
def frame_from(dirv, up=V(0, 0, 1)):
    """matriz cujas colunas são (x, y=dirv, z): leva coordenadas locais da peça para o mundo"""
    y = dirv / np.linalg.norm(dirv)
    x = np.cross(y, up)
    if np.linalg.norm(x) < 1e-6: x = np.cross(y, V(1, 0, 0))
    x /= np.linalg.norm(x); z = np.cross(x, y)
    return np.stack([x, y, z], 1)

# ---------- poses ----------
# ângulos em radianos. braço: (balanço p/ frente, abertura lateral, dobra do cotovelo >=0.15)
# perna: (balanço p/ frente, abertura, dobra do joelho >=0.1), pé: inclinação
POSE0 = dict(root=V(0, 0, 0), hips_y=0.0, pel=(0.0, 0.0, 0.0), chest=(0.0, 0.0, 0.0), head=(0.0, 0.0, 0.0),
             armL=(0.05, 0.12, 0.25), armR=(0.05, 0.12, 0.25), legL=(0.0, 0.05, 0.12), legR=(0.0, 0.05, 0.12),
             footL=0.0, footR=0.0, cape=0.15, glow=1.0, blink=False, eyes=(0.0, 0.0), hand='relax')

def skeleton(P, _g=True):
    if _g and P.get('ground', True):
        J0 = skeleton(P, False)
        low = min(J0['anL'][1], J0['anR'][1])
        P = dict(P); P['root'] = P['root'] + V(0, 5.0 - low, 0)
    pel = P['pel']; ch = P['chest']; hd = P['head']
    Rpel = roty(pel[1]) @ rotz(pel[2]) @ rotx(pel[0])
    Rch = Rpel @ roty(ch[1]) @ rotz(ch[2]) @ rotx(ch[0])
    Rhd = Rch @ roty(hd[1]) @ rotz(hd[2]) @ rotx(hd[0])
    root = P['root'] + V(0, 55 + P['hips_y'], 0)
    J = dict(pelvis=root, Rpel=Rpel, Rch=Rch, Rhd=Rhd)
    J['chest'] = root + Rpel @ V(0, 6, 0) + Rch @ V(0, 9, 0)
    J['neck'] = J['chest'] + Rch @ V(0, 12, 0)
    J['head'] = J['neck'] + Rhd @ V(0, 7.5, 0.5)
    for side, sg in (('L', 1), ('R', -1)):
        sh = J['chest'] + Rch @ V(sg * 15.5, 9, -0.5)
        f, ab, bend = P['arm' + side]
        d1 = Rch @ (rotz(sg * ab) @ rotx(-f) @ V(0, -1, 0))
        el = sh + d1 * 15.5
        d2 = Rch @ (rotz(sg * ab * 0.5) @ rotx(-f - max(bend, 0.15)) @ V(0, -1, 0))
        wr = el + d2 * 12.5
        J['sh' + side], J['el' + side], J['wr' + side], J['d2' + side] = sh, el, wr, d2
        hp = root + Rpel @ V(sg * 7, -4, 0)
        f, ab, bend = P['leg' + side]
        t1 = Rpel @ (rotz(sg * ab) @ rotx(-f) @ V(0, -1, 0))
        kn = hp + t1 * 24.5
        t2 = Rpel @ (rotz(sg * ab * 0.5) @ rotx(-f + max(bend, 0.1)) @ V(0, -1, 0))
        an = kn + t2 * 23.0
        J['hp' + side], J['kn' + side], J['an' + side] = hp, kn, an
        J['ft' + side] = P['foot' + side]
    return J

def parts(P):
    """lista de (material, função sdf) para a pose"""
    J = skeleton(P); L = []
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    def add(m, f): L.append((m, f))
    # capa nas costas (atrasa e balança)
    cb = J['chest'] + Rch @ V(0, 8, -7.5)
    Rc1 = Rch @ rotx(P['cape'] * 0.45); Rc2 = Rch @ rotx(P['cape'] * 1.1)
    mid = cb + Rc1 @ V(0, -20, 0)
    add('cape', lambda p, c=cb + Rc1 @ V(0, -10, 0), R_=Rc1: sd_box(p, c, (14.5, 11, 1.8), 1.6, R_))
    add('cape', lambda p, c=mid + Rc2 @ V(0, -11, 0), R_=Rc2: sd_box(p, c, (16.0, 12, 1.6), 1.5, R_))
    add('cape', lambda p, c=mid + Rc2 @ V(0, -22, 0), R_=Rc2: sd_ell(p, c, V(16.5, 3.0, 2.0), R_))
    # pernas
    for s in 'LR':
        add('pants', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 4.8, 4.0))
        mid = J['kn' + s] + (J['an' + s] - J['kn' + s]) * 0.3
        add('pants', lambda p, a=J['kn' + s], b=mid: sd_capsule(p, a, b, 3.9, 3.6))
        add('leath', lambda p, a=mid, b=J['an' + s]: sd_capsule(p, a, b, 3.9, 3.2))
        fw = Rpel @ (rotx(-J['ft' + s]) @ V(0, 0, 1)); fw = fw / np.linalg.norm(fw)
        side = np.cross(V(0, 1, 0), fw); side = side / max(np.linalg.norm(side), 1e-6)
        Rf = np.stack([side, np.cross(fw, side), fw], 1)
        an = J['an' + s]
        add('pe', lambda p, c=an + V(0, -2.2, 0) + fw * 0.6, Rf=Rf: sd_box(p, c, (3.0, 1.9, 3.4), 1.3, Rf))   # calcanhar
        add('pe', lambda p, c=an + V(0, -2.8, 0) + fw * 5.0, Rf=Rf: sd_box(p, c, (2.8, 1.4, 2.6), 1.1, Rf))   # ponta
    # quadril e saia curta do manto
    add('robe', lambda p, c=J['pelvis'] + Rpel @ V(0, 1, 0): sd_box(p, c, (11.5, 6.5, 6.5), 3.0, Rpel))
    add('robe', lambda p, c=J['pelvis'] + Rpel @ V(0, -7, 0): sd_ell(p, c, V(13.5, 10.0, 8.6), Rpel))
    # tronco (bloco separado do quadril) e cinto
    add('robe', lambda p, c=J['chest']: sd_box(p, c, (12.5, 10.5, 7.0), 5.5, Rch))
    add('leath', lambda p, c=J['pelvis'] + Rpel @ V(0, 4.5, 0): sd_box(p, c, (12.2, 1.6, 7.2), 1.0, Rpel))
    add('metal', lambda p, c=J['pelvis'] + Rpel @ V(0, 4.5, 7.4): sd_box(p, c, (2.0, 1.6, 0.6), 0.4, Rpel))
    # cachecol / gola (cobre boca e pescoço)
    add('scarf', lambda p, c=J['neck'] + Rhd @ V(0, 1.5, 1.0): sd_ell(p, c, V(8.6, 5.0, 7.8), Rhd))
    add('scarf', lambda p, a=J['neck'] + Rch @ V(5, -2, 6), b=J['chest'] + Rch @ V(7, -6, 7.6): sd_capsule(p, a, b, 2.2, 1.8))
    # braços
    for s in 'LR':
        add('robe', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 4.2, 3.6))
        add('scarf' if s == 'R' else 'leath', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 3.4, 2.8))
        d = J['d2' + s]; Rh = frame_from(d, up=Rch @ V(0, 0, 1))
        wr = J['wr' + s]
        palm = wr + d * 3.0
        add('skin', lambda p, c=palm, Rh=Rh: sd_box(p, c, (2.2, 2.8, 1.3), 1.0, Rh))
        add('skin', lambda p, c=palm + d * 3.6, Rh=Rh: sd_box(p, c, (2.0, 1.8, 1.2), 0.9, Rh))   # bloco dos dedos
        sg = 1 if s == 'L' else -1
        th0 = palm + Rh @ V(-sg * 1.0, -0.5, 1.6)
        add('skin', lambda p, a=th0, b=th0 + Rh @ V(-sg * 0.6, 2.8, 1.4): sd_capsule(p, a, b, 0.95, 0.8))  # polegar
        add('robe', lambda p, a=J['sh' + s] + V(0, 1, 0), b=J['sh' + s] + Rch @ V(-np.sign(sg) * 0.0, -3, 0): sd_capsule(p, a, b, 4.8, 4.4))  # ombro
    # cabeça, rosto, olhos, capuz
    hc = J['head']
    add('face', lambda p, c=hc: sd_ell(p, c, V(6.4, 8.0, 7.2), Rhd))
    add('face', lambda p, c=hc + Rhd @ V(0, -0.6, 7.0): sd_ell(p, c, V(1.3, 2.0, 1.5), Rhd))   # nariz
    add('face', lambda p, c=hc + Rhd @ V(0, 2.6, 5.6): sd_ell(p, c, V(5.4, 1.4, 1.6), Rhd))   # sobrancelha
    if not P['blink']:
        for sg in (1, -1):
            add('eye', lambda p, c=hc + Rhd @ V(sg * 2.6 + P['eyes'][0], 1.4 + P['eyes'][1], 6.4): sd_ell(p, c, V(1.25, 0.95, 0.8), Rhd))
    def hood(p, c=hc, R=Rhd):
        outer = sd_ell(p, c + R @ V(0, 1.6, -4.4), V(10.6, 12.0, 10.6), R)
        inner = sd_ell(p, c + R @ V(0, 1.2, -4.0), V(9.2, 10.6, 9.2), R)
        hole = sd_ell(p, c + R @ V(0, -1.0, 9.5), V(8.4, 9.2, 6.8), R)
        return np.maximum(np.maximum(outer, -inner), -hole)
    add('wool', hood)
    add('wool', lambda p, c=J['neck'] + Rch @ V(0, -2.0, -1.5): sd_ell(p, c, V(14.5, 6.0, 9.0), Rch))   # manto nos ombros
    return L, J

LIGHT = np.array([-0.55, 0.62, 0.56]); LIGHT = LIGHT / np.linalg.norm(LIGHT)

MAT.setdefault('pe', MAT['leath'])
def render(P, yaw=0.0, size=(120, 128), origin=(60, 6), flip=False, scale=1.0, center=None, build=None):
    """projeção ortográfica; yaw = rotação do personagem (0 = de frente, pi/2 = perfil olhando para a direita)"""
    W, Hh = size
    L, J = (build or parts)(P)
    Ry = roty(yaw)
    ys, xs = np.mgrid[0:Hh, 0:W]
    X = (xs.ravel() + 0.5 - origin[0]) / scale; Y = ((Hh - ys.ravel() - 0.5) - origin[1]) / scale
    if center is not None: X = X + center[0]; Y = Y + center[1]
    N = X.size
    z = np.full(N, 60.0)
    alive = np.ones(N, bool); hit = np.zeros(N, bool); mat = np.full(N, -1)
    def field(pw):
        q = pw @ Ry          # mundo -> personagem (inverso da rotação)
        best = np.full(len(q), 1e9); bm = np.full(len(q), -1)
        for i, (m, f) in enumerate(L):
            d = f(q)
            if m == 'inside': d = d + 0.0
            better = d < best; best[better] = d[better]; bm[better] = i
        return best, bm
    for it in range(80):
        idx = np.nonzero(alive)[0]
        if len(idx) == 0: break
        pw = np.column_stack([X[idx], Y[idx], z[idx]])
        d, bm = field(pw)
        h = d < 0.12 / scale
        hit[idx[h]] = True; mat[idx[h]] = bm[h]; alive[idx[h]] = False
        z[idx[~h]] -= np.maximum(d[~h], 0.15 / scale)
        gone = z[idx] < -60; alive[idx[gone]] = False
    # normais
    hi = np.nonzero(hit)[0]
    pw = np.column_stack([X[hi], Y[hi], z[hi]])
    e = 0.35
    def fd(pp): return field(pp)[0]
    n = np.column_stack([fd(pw + V(e, 0, 0)) - fd(pw - V(e, 0, 0)), fd(pw + V(0, e, 0)) - fd(pw - V(0, e, 0)), fd(pw + V(0, 0, e)) - fd(pw - V(0, 0, e))])
    n /= np.maximum(np.linalg.norm(n, axis=1)[:, None], 1e-6)
    lam = n @ LIGHT
    img = np.zeros((Hh, W, 4), np.uint8)
    names = [m for m, _ in L]
    tone = np.clip(np.floor((lam * 0.5 + 0.5) * 4.2 - 0.35), 0, 3).astype(int)
    rim = (n[:, 2] < 0.35) & (lam > 0.25)
    tone[rim] = 3
    cols = np.zeros((len(hi), 3), np.uint8)
    for k, i in enumerate(hi):
        pass
    mnames = np.array([names[m] for m in mat[hi]])
    for nm in set(mnames):
        sel = mnames == nm
        tt = tone[sel]
        if nm == 'eye':
            c = np.tile(hx('#a8dcff'), (sel.sum(), 1))
            if P['glow'] <= 1.2: c[:] = hx('#5aa0ff')
        elif nm == 'inside': c = MAT['inside'][np.clip(tt, 0, 1)]
        elif nm == 'tunic':
            yy_ = Y[hi][sel]
            c = MAT['tunic'][np.where((np.floor(yy_ / 3) % 2) == 0, tt, np.clip(tt + 1, 0, 3))]
            c = np.where(((np.floor(yy_ / 3) % 2) == 0)[:, None], c, MAT['robe'][np.clip(tt + 1, 0, 3)])
        else: c = MAT[nm][tt]
        cols[sel] = c
    yy, xx = np.divmod(hi, W)
    img[yy, xx, :3] = cols; img[yy, xx, 3] = 255
    depth = np.full((Hh, W), -1e9); depth[yy, xx] = z[hi]
    lamg = np.zeros((Hh, W)); lamg[yy, xx] = lam
    mg = np.full((Hh, W), -1); mg[yy, xx] = mat[hi]
    a = img[..., 3] > 0
    # linhas internas: degrau de profundidade -> tom mais escuro do material da frente
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        nd = np.roll(np.roll(depth, dy, 0), dx, 1)
        e_ = a & (np.roll(np.roll(a, dy, 0), dx, 1)) & (depth - nd > 3.5)
        for y, x in zip(*np.nonzero(e_)):
            nm = names[mg[y, x]]
            if nm in ('eye', 'inside'): continue
            if lamg[y, x] < 0.45: img[y, x, :3] = MAT[nm][0]
    # contorno escuro só no lado da sombra; no lado da luz fica sem contorno
    p_ = np.pad(a, 1)
    ring = (~a) & (p_[:-2, 1:-1] | p_[2:, 1:-1] | p_[1:-1, :-2] | p_[1:-1, 2:])
    for y, x in zip(*np.nonzero(ring)):
        ls = []
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            Y2, X2 = y + dy, x + dx
            if 0 <= Y2 < Hh and 0 <= X2 < W and a[Y2, X2]: ls.append(lamg[Y2, X2])
        if ls and min(ls) < 0.35:
            img[y, x, :3] = OUTD; img[y, x, 3] = 255
    if flip: img = img[:, ::-1]
    # pontos de referência projetados
    def proj(p):
        q = Ry @ p
        x_ = q[0] + origin[0]; y_ = Hh - (q[1] + origin[1])
        return (W - 1 - x_ if flip else x_, y_)
    info = {k: proj(v) for k, v in J.items() if isinstance(v, np.ndarray) and v.shape == (3,)}
    return img, info


# ---------------- outros personagens ----------------
def merchant(P):
    """mercador nômade: turbante, barba, túnica listrada, faixa vermelha; sem capa nem capuz"""
    L, J = parts(P)
    out = []
    nsc = 0
    for m, f in L:
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = 'tunic'
        if m in ('cape', 'wool', 'inside'): continue
        m = {'face': 'skin', 'eye': 'eyeD', 'robe': 'tunic'}.get(m, m)
        out.append((m, f))
    hc, Rh = J['head'], J['Rhd']
    out.append(('turban', lambda p, c=hc + Rh @ V(0, 6.5, -0.5): sd_ell(p, c, V(8.8, 6.4, 8.6), Rh)))
    out.append(('turban', lambda p, c=hc + Rh @ V(0, 3.6, 0): sd_ell(p, c, V(8.0, 2.2, 8.0), Rh)))
    out.append(('beard', lambda p, c=hc + Rh @ V(0, -5.5, 4.6): sd_ell(p, c, V(5.0, 4.6, 3.4), Rh)))
    out.append(('leath', lambda p, c=J['pelvis'] + J['Rpel'] @ V(0, 4.5, 0): sd_box(p, c, (12.6, 2.4, 7.6), 1.2, J['Rpel'])))
    return out, J

def jerboa(P):
    """roedor do deserto (orelhas grandes, patas traseiras longas, cauda com tufo); P: s (escala), crouch, sniff, ears"""
    s = P.get('s', 1.0); cr = P.get('crouch', 0.0); sn = P.get('sniff', 0.0); ea = P.get('ears', 0.0)
    L = []
    def add(m, f): L.append((m, f))
    b = V(0, 9 - 2.5 * cr, 0) * s
    add('fur', lambda p: sd_ell(p, b, V(6.5, 5.5 - cr, 5.2) * s, roty(0.0)))
    hd = b + V(0, 4 - 2 * cr, 6 + 2.5 * sn) * s
    add('fur', lambda p: sd_ell(p, hd, V(3.8, 3.4, 4.2) * s))
    add('furw', lambda p: sd_ell(p, b + V(0, -2, 2.5) * s, V(5.0, 3.6, 3.8) * s))
    for sg in (1, -1):
        Rr = rotx(-0.5 - 0.9 * ea) @ rotz(sg * 0.3)
        add('pinkk', lambda p, c=hd + V(sg * 2.2, 4.0 - 1.5 * ea, -1.5) * s, Rr=Rr: sd_ell(p, c, V(1.4, 4.6, 0.7) * s, Rr))
        add('eyeD', lambda p, c=hd + V(sg * 2.6, 1.0, 2.2) * s: sd_ell(p, c, V(0.9, 1.0, 0.9) * s))
        add('fur', lambda p, a=b + V(sg * 4, -2, -3) * s, k=b + V(sg * 4, -1 - 2 * cr, 3) * s: sd_capsule(p, a, k, 2.2 * s, 1.4 * s))
        add('pinkk', lambda p, a=b + V(sg * 4, -1 - 2 * cr, 3) * s: sd_capsule(p, a, a + V(0, -5 + 2 * cr, 3) * s, 0.9 * s, 0.8 * s))
        add('pinkk', lambda p, a=b + V(sg * 2, -1, 5) * s: sd_capsule(p, a, a + V(0, -3, 1) * s, 0.6 * s, 0.5 * s))
    add('pinkk', lambda p: sd_ell(p, hd + V(0, -0.2, 4.0) * s, V(1.0, 0.8, 0.8) * s))
    pts = [b + V(0, -1, -5) * s]
    for k in range(10):
        pts.append(pts[-1] + V(0, 0.6 - 0.15 * k + 0.3 * math.sin(P.get('t', 0) * 3 + k * 0.5), -2.2) * s)
    for a, c in zip(pts, pts[1:]): add('fur', lambda p, a=a, c=c: sd_capsule(p, a, c, 0.7 * s, 0.6 * s))
    add('furw', lambda p, c=pts[-1]: sd_ell(p, c, V(1.8, 1.8, 2.6) * s))
    return L, dict(head=hd)

def mongoose(P):
    """mangusto: corpo longo, focinho, patas curtas, cauda grossa; P: rear (0..1 em pé), lunge, t"""
    rear = P.get('rear', 0.0); lu = P.get('lunge', 0.0); t = P.get('t', 0.0)
    L = []
    def add(m, f): L.append((m, f))
    Rb = rotx(-1.1 * rear + 0.25 * lu)
    hip = V(0, 6 + 2 * rear, -8 + 6 * lu)
    ch = hip + Rb @ V(0, 0, 14)
    add('mong', lambda p, a=hip, c=ch: sd_capsule(p, a, c, 4.6, 4.2))
    hd = ch + Rb @ V(0, 2.5, 5.0) + V(0, 1.5 * rear, 0)
    add('mong', lambda p, c=hd: sd_ell(p, c, V(3.4, 3.2, 4.0)))
    add('mong', lambda p, c=hd + Rb @ V(0, -0.8, 4.2): sd_ell(p, c, V(1.8, 1.6, 3.0), Rb))
    add('eyeD', lambda p, c=hd + Rb @ V(0, -0.6, 7.0): sd_ell(p, c, V(0.8, 0.7, 0.6)))
    for sg in (1, -1):
        add('eyeD', lambda p, c=hd + V(sg * 2.2, 1.0, 1.8): sd_ell(p, c, V(0.8, 0.8, 0.6)))
        add('mong', lambda p, c=hd + V(sg * 2.4, 2.6, -1.2): sd_ell(p, c, V(1.2, 1.2, 0.6)))
        add('mong', lambda p, a=hip + V(sg * 3, -1, 0): sd_capsule(p, a, V(a[0], 0.8, a[2] + 1 + 3 * lu), 1.5, 1.2))
        fr = ch + V(sg * 3, -2, 0)
        add('mong', lambda p, a=fr: sd_capsule(p, a, a + (V(0, -max(0.8, a[1] - 1), 2) if rear < 0.5 else V(0, -3, 3)), 1.4, 1.1))
    pts = [hip]
    for k in range(7):
        pts.append(pts[-1] + V(0, -0.3 + 0.5 * math.sin(t * 4 + k * 0.6) * 0.4, -2.6))
    for k, (a, c) in enumerate(zip(pts, pts[1:])): add('mong', lambda p, a=a, c=c, k=k: sd_capsule(p, a, c, 3.0 - k * 0.3, 2.8 - k * 0.3))
    add('beard', lambda p, c=pts[-1]: sd_ell(p, c, V(1.6, 1.6, 2.2)))
    return L, dict(head=hd)

def cobra(P):
    """cobra da areia: corpo enrolado no chão, pescoço erguido, capelo aberto com marca; P: raise_, strike, t"""
    ra = P.get('raise_', 1.0); st = P.get('strike', 0.0); t = P.get('t', 0.0)
    L = []
    def add(m, f): L.append((m, f))
    pts = []
    # espiral no chão
    for k in range(22):
        a = k * 0.42 + t * 0.5
        r = 12 - k * 0.32
        pts.append(V(math.cos(a) * r, 2.2, math.sin(a) * r - 4))
    # pescoço sobe para a frente
    base = pts[-1]
    for k in range(1, 12):
        u = k / 11
        pts.append(base + V(0, ra * 22 * u, 4 * u + 12 * st * u ** 2))
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        add('snake' if (k // 2) % 2 else 'snakeb', lambda p, a=a, c=c: sd_capsule(p, a, c, 2.4, 2.4))
    nk = pts[-3]
    add('snake', lambda p, c=nk + V(0, 1.0, -0.4): sd_ell(p, c, V(7.5 * ra + 1.5, 7.0, 1.3)))       # capelo
    add('belly', lambda p, c=nk + V(0, 0.6, 0.7): sd_ell(p, c, V(4.0 * ra + 0.6, 5.2, 0.7)))
    for sg in (1, -1):
        add('snakeb', lambda p, c=nk + V(sg * 2.6, 2.4, 1.2): sd_ell(p, c, V(1.4, 1.1, 0.5)))      # marca do capelo
    hd = pts[-1] + V(0, 2.4, 1.6 + 2 * st)
    add('snake', lambda p, c=hd: sd_ell(p, c, V(2.8, 2.0, 3.2)))
    for sg in (1, -1): add('eyeD', lambda p, c=hd + V(sg * 1.6, 0.8, 1.9): sd_ell(p, c, V(0.7, 0.7, 0.5)))
    if st > 0.5: add('pinkk', lambda p, c=hd + V(0, -1.4, 3.4): sd_capsule(p, c, c + V(0, -0.6, 2.4), 0.3, 0.3))
    return L, dict(head=hd)


def dark_one(P):
    """escolhido v2: traje escuro justo do deserto, gola alta, capa longa, cabelo escuro bagunçado, olhos azuis (design próprio)"""
    L, J = parts(P)
    out = []; nsc = 0
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for m, f in L:
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = 'suit2'                       # antebraço
        if m in ('wool', 'inside'): continue
        m = {'robe': 'suit', 'cape': 'cloak', 'face': 'pale', 'skin': 'suit', 'leath': 'suit2', 'pants': 'suit'}.get(m, m)
        out.append((m, f))
    hc = J['head']
    # capa até o chão
    cb = J['chest'] + Rch @ V(0, 8, -7.5)
    Rc1 = Rch @ rotx(P['cape'] * 0.45); Rc2 = Rch @ rotx(P['cape'] * 1.1)
    mid = cb + Rc1 @ V(0, -20, 0)
    out.insert(0, ('cloak', lambda p, c=mid + Rc2 @ V(0, -30, 0), R_=Rc2: sd_box(p, c, (17.5, 11, 1.5), 1.4, R_)))
    # gola alta
    out.append(('suit', lambda p, c=J['neck'] + Rch @ V(0, 1.0, 0.0): sd_ell(p, c, V(6.4, 5.2, 6.0), Rch)))
    # ombreiras e placas do peito, tubos
    for sg in (1, -1):
        out.append(('suit2', lambda p, c=J['chest'] + Rch @ V(sg * 13.5, 8.5, 0): sd_ell(p, c, V(5.2, 3.2, 5.6), Rch)))
        out.append(('suit2', lambda p, a=J['chest'] + Rch @ V(sg * 4, 7, 7.0), b=J['chest'] + Rch @ V(sg * 5, -4, 7.2): sd_capsule(p, a, b, 1.0, 1.0)))
    out.append(('suit2', lambda p, c=J['chest'] + Rch @ V(0, 2, 6.6): sd_box(p, c, (7.0, 4.5, 0.9), 0.6, Rch)))
    # cinto diagonal com fivela
    out.append(('leath', lambda p, a=J['pelvis'] + Rpel @ V(-11, 2, 7.2), b=J['pelvis'] + Rpel @ V(11, 6.5, 7.2): sd_capsule(p, a, b, 1.3, 1.3)))
    out.append(('metal', lambda p, c=J['pelvis'] + Rpel @ V(2, 4.6, 8.4): sd_box(p, c, (1.6, 1.4, 0.5), 0.3, Rpel)))
    # cabelo escuro bagunçado
    out.append(('hair', lambda p, c=hc + Rhd @ V(0, 3.4, -1.4): sd_ell(p, c, V(7.4, 6.2, 7.6), Rhd)))
    for (x, y, z) in ((-5, 1, 4.5), (-1.5, 3.5, 6.0), (3, 3, 5.6), (6, 0.5, 2), (-6.5, -1, -1), (6.5, -1, -2), (0, 7.4, 0), (-3, 6.6, -4), (4, 6.4, -3),
                      (-4.5, 3.6, 5.4), (5, 5.5, 3), (-5.5, 5.5, 2), (2, 8.2, -3), (-7, 2, -5), (7, 2.5, -5), (0, 3, -8)):
        out.append(('hair', lambda p, c=hc + Rhd @ V(x, y, z): sd_ell(p, c, V(2.2, 2.0, 2.0), Rhd)))
    return out, J
