"""Relógio + 5 alienígenas de design próprio + bichos reais do episódio (rig SDF)."""
import math, numpy as np
import rig, rigsm
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
def _m(name, cols): rig.MAT[name] = np.stack([rig.hx(c) for c in cols])
_m('shell', ['#2e1e36', '#6a4232', '#a8403e', '#e07a44'])
_m('shell2', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])
_m('spotfur', ['#46282e', '#946244', '#bf8c5c', '#fbe2a0'])
_m('spotd', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])
_m('eelb', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('zap', ['#e07a44', '#fbe2a0', '#fbe2a0', '#fff8e7'])
_m('stone', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
_m('moss', ['#46282e', '#6a4232', '#946244', '#bf8c5c'])
_m('cocoon', ['#46282e', '#946244', '#bf8c5c', '#fbe2a0'])

def watch_parts(J, s='L'):
    d = J['d2' + s]; wr = J['wr' + s]; Rh = frame_from(d, up=J['Rch'] @ V(0, 0, 1))
    c = wr - d * 1.6
    return [('bronze', lambda p, c=c, Rh=Rh: sd_box(p, c, (3.3, 2.0, 3.3), 0.8, Rh)),
            ('dark', lambda p, c=c + Rh @ V(0, 0, 2.9), Rh=Rh: sd_box(p, c, (2.4, 1.7, 0.9), 0.5, Rh)),
            ('visor', lambda p, c=c + Rh @ V(0, 0, 3.7), Rh=Rh: sd_box(p, c, (1.7, 1.2, 0.3), 0.2, Rh))]

def recruit_w(P):
    L, J = rigsm.recruit(P); return L + watch_parts(J), J

def watch_big(P):
    """o relógio sozinho, grande, para close"""
    L = []
    L.append(('bronze', lambda p: np.maximum(sd_ell(p, V(0, 0, 0), V(9, 9, 6)), -sd_ell(p, V(0, 0, 0), V(7.2, 7.2, 8)))))
    L.append(('bronze', lambda p: sd_box(p, V(0, 0, 5.5), (7.0, 7.0, 2.6), 1.6)))
    L.append(('dark', lambda p: sd_box(p, V(0, 0, 7.6), (5.4, 5.4, 1.0), 1.0)))
    L.append(('visor', lambda p: sd_box(p, V(0, 0, 8.4), (4.0, 4.0, 0.4), 0.8)))
    L.append(('dark', lambda p: sd_box(p, V(0, 0.8, 8.9), (2.6, 0.5, 0.3), 0.2)))
    L.append(('dark', lambda p: sd_box(p, V(0, -1.6, 8.9), (1.4, 0.5, 0.3), 0.2)))
    L.append(('shell', lambda p: sd_capsule(p, V(7.4, 2.5, 5.5), V(9.4, 2.5, 5.5), 1.2, 1.2)))   # botão lateral
    for k in range(4):
        L.append(('dark', lambda p, k=k: sd_box(p, V(-7.2, -3 + k * 2, 5.5), (0.6, 0.5, 2.0), 0.2)))
    return L, dict(head=V(0, 0, 0))

def ember(P):
    """de fogo, inspirado no besouro-bombardeiro: carapaça nas costas, mandíbulas, dois respiros quentes"""
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f))
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for s in 'LR':
        add('shell2', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 5.8, 4.6))
        add('shell2', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 4.4, 3.0))
        an = J['an' + s]
        for k in (-1, 0, 1):
            add('shell', lambda p, a=an + V(0, -3, 0), k=k: sd_capsule(p, a, a + V(k * 2.5, -1, 4), 1.2, 0.8))
        add('shell', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 4.6, 4.0))
        add('shell2', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 4.0, 3.0))
        d = J['d2' + s]; wr = J['wr' + s]
        for k in (-1, 1):
            add('shell', lambda p, a=wr, k=k, d=d: sd_capsule(p, a, a + d * 4 + V(k * 2, 0, 1.5), 1.3, 0.7))
    add('shell2', lambda p, c=J['pelvis']: sd_ell(p, c, V(11, 8, 8), Rpel))
    add('shell', lambda p, c=J['chest']: sd_ell(p, c, V(12, 12, 9), Rch))
    for sg in (1, -1):   # élitros (carapaça em duas metades)
        add('shell', lambda p, c=J['chest'] + Rch @ V(sg * 5.5, -2, -9), sg=sg: sd_ell(p, c, V(7.5, 17, 8), Rch @ rotz(sg * 0.08)))
        add('visor', lambda p, a=J['pelvis'] + Rpel @ V(sg * 4, -2, -10), sg=sg: sd_capsule(p, a, a + Rpel @ V(sg * 1, -3, -5), 2.2, 2.6))
    add('shell2', lambda p, a=J['chest'] + Rch @ V(0, 12, -14), b=J['chest'] + Rch @ V(0, -16, -15): sd_capsule(p, a, b, 0.8, 0.8))   # costura
    hc = J['neck'] + Rhd @ V(0, 3, 5)
    add('shell2', lambda p, c=hc: sd_ell(p, c, V(6.5, 5.2, 6.5), Rhd))
    for sg in (1, -1):
        add('visor', lambda p, c=hc + Rhd @ V(sg * 3.4, 1.5, 4.8): sd_ell(p, c, V(1.4, 1.1, 0.8), Rhd))
        add('shell', lambda p, a=hc + Rhd @ V(sg * 3, -2.5, 5), sg=sg: sd_capsule(p, a, a + Rhd @ V(-sg * 2.5, -1.5, 4), 1.2, 0.6))
        add('shell2', lambda p, a=hc + Rhd @ V(sg * 2, 4.5, 3), sg=sg: sd_capsule(p, a, a + Rhd @ V(sg * 5, 7, 4), 0.6, 0.5))
    return L, J

def swift(P):
    """veloz, inspirado no guepardo: corpo magro, pernas compridas, focinho, cauda longa, pintas"""
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f))
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for s in 'LR':
        add('spotfur', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 4.2, 2.6))
        add('spotfur', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 2.4, 1.6))
        an = J['an' + s]
        add('spotd', lambda p, a=an, b=an + Rpel @ V(0, -3, 5.5): sd_capsule(p, a, b, 1.8, 1.4))
        add('spotfur', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 2.8, 2.2))
        add('spotfur', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 2.2, 1.6))
        add('spotd', lambda p, a=J['wr' + s], d=J['d2' + s]: sd_capsule(p, a, a + d * 3.5, 1.7, 1.2))
    add('spotfur', lambda p, c=J['pelvis']: sd_ell(p, c, V(8, 6, 6), Rpel))
    add('spotfur', lambda p, c=J['chest']: sd_ell(p, c, V(10, 12, 8), Rch))
    add('cream', lambda p, c=J['chest'] + Rch @ V(0, -2, 5): sd_ell(p, c, V(6, 9, 4), Rch)) if 'cream' in rig.MAT else None
    for (x, y, z) in ((5, 4, 6), (-6, 2, 6), (2, -6, 7), (8, -2, 3), (-8, -5, 2), (4, 8, 5), (-3, 9, 5)):
        add('spotd', lambda p, c=J['chest'] + Rch @ V(x, y, z * 1.05): sd_ell(p, c, V(1.6, 1.4, 1.4), Rch))
    pts = [J['pelvis'] + Rpel @ V(0, -1, -6)]
    for k in range(9):
        pts.append(pts[-1] + Rpel @ V(0, 1.2 - 0.35 * k, -3.2))
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        add('spotd' if k in (6, 8) else 'spotfur', lambda p, a=a, c=c, k=k: sd_capsule(p, a, c, 1.6 - k * 0.08, 1.5 - k * 0.08))
    hc = J['head']
    add('spotfur', lambda p, c=hc: sd_ell(p, c, V(5.2, 5.6, 5.4), Rhd))
    add('spotfur', lambda p, c=hc + Rhd @ V(0, -1.8, 5.6): sd_ell(p, c, V(3.0, 2.4, 3.6), Rhd))
    add('spotd', lambda p, c=hc + Rhd @ V(0, -1.2, 9.0): sd_ell(p, c, V(1.2, 0.9, 0.8), Rhd))
    for sg in (1, -1):
        add('eyeD', lambda p, c=hc + Rhd @ V(sg * 2.4, 1.4, 4.6): sd_ell(p, c, V(1.0, 0.9, 0.7), Rhd))
        add('spotd', lambda p, a=hc + Rhd @ V(sg * 2.0, 0.6, 5.0), b=hc + Rhd @ V(sg * 2.6, -3.0, 5.6): sd_capsule(p, a, b, 0.5, 0.4))   # lágrima
        add('spotfur', lambda p, c=hc + Rhd @ V(sg * 3.6, 5.0, -1): sd_ell(p, c, V(1.6, 2.4, 0.9), Rhd))
    return L, J

def eelman(P):
    """elétrico, inspirado na enguia: corpo de serpente flutuando, nadadeiras como braços, faixas que acendem"""
    t = P.get('t', 0.0); L = []; add = lambda m, f: L.append((m, f))
    pts = []
    for k in range(14):
        a = k * 0.5 + t
        pts.append(V(math.cos(a) * (10 - k * 0.3), 6 + k * 0.4, math.sin(a) * (10 - k * 0.3) - 2))
    base = pts[-1]
    for k in range(1, 16):
        u = k / 15
        pts.append(base + V(2 * math.sin(u * 3 + t), 52 * u, 3 * math.sin(u * 2)))
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        r = 3.0 + 2.2 * math.sin(min(1, k / 26) * math.pi)
        add('zap' if k % 4 == 0 else 'eelb', lambda p, a=a, c=c, r=r: sd_capsule(p, a, c, r, r))
    top = pts[-1]
    hd = top + V(0, 4, 2)
    add('eelb', lambda p, c=hd: sd_ell(p, c, V(5.0, 6.0, 6.0)))
    add('eelb', lambda p, c=hd + V(0, -2, 5): sd_ell(p, c, V(3.8, 3.0, 3.6)))
    for sg in (1, -1):
        add('zap', lambda p, c=hd + V(sg * 2.6, 1.2, 4.4): sd_ell(p, c, V(1.2, 0.9, 0.8)))
        sh = pts[-6] + V(sg * 5, 0, 1)
        add('eelb', lambda p, a=sh, b=sh + V(sg * 8, -6, 4): sd_capsule(p, a, b, 2.2, 1.2))
        add('zap', lambda p, c=sh + V(sg * 9, -7, 4.5): sd_ell(p, c, V(2.4, 1.0, 1.8)))
    add('eelb', lambda p, c=hd + V(0, 5, -3): sd_box(p, c, (0.8, 4, 4), 0.6))   # crista
    return L, dict(head=hd)

def multiarm(P):
    """quatro braços: o próprio recruta com dois braços de robô presos nas costas (o que existe de verdade)"""
    L, J = recruit_w(P)
    Rch = J['Rch']
    add = lambda m, f: L.append((m, f))
    add('dark', lambda p, c=J['chest'] + Rch @ V(0, 4, -9): sd_box(p, c, (8, 9, 2.5), 1.2, Rch))
    for sg in (1, -1):
        sh = J['chest'] + Rch @ V(sg * 9, 9, -9)
        el = sh + Rch @ V(sg * 13, 3, 3)
        wr = el + Rch @ V(sg * 7, 11, 6)
        add('bronze', lambda p, a=sh, b=el: sd_capsule(p, a, b, 2.2, 1.8))
        add('bronze', lambda p, a=el, b=wr: sd_capsule(p, a, b, 1.8, 1.4))
        add('visor', lambda p, c=el: sd_ell(p, c, V(1.6, 1.6, 1.6)))
        for k in (-1, 1):
            add('dark', lambda p, a=wr, k=k, sg=sg: sd_capsule(p, a, a + Rch @ V(k * 2, 3, 2), 0.8, 0.6))
    return L, J

def stoneman(P):
    """gigante de pedra: blocos pesados, cabeça pequena, musgo nos ombros"""
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f))
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for s in 'LR':
        for a, b, r in ((J['hp' + s], J['kn' + s], 6.5), (J['kn' + s], J['an' + s], 6.0), (J['sh' + s], J['el' + s], 6.2), (J['el' + s], J['wr' + s], 6.8)):
            d = b - a; Rs = frame_from(d / np.linalg.norm(d), up=V(0, 0, 1)); hl = float(np.linalg.norm(d)) * 0.5
            add('stone', lambda p, c=a + d * 0.5, Rs=Rs, hl=hl, r=r: sd_box(p, c, (r, hl + 1, r), 2.5, Rs))
        add('stone', lambda p, c=J['wr' + s] + J['d2' + s] * 5: sd_box(p, c, (5.5, 5, 5), 2.2))
        add('stone', lambda p, c=J['an' + s] + V(0, -2, 2): sd_box(p, c, (6, 3.5, 8), 1.6))
        sg = 1 if s == 'L' else -1
        add('moss', lambda p, c=J['sh' + s] + Rch @ V(sg * 1, 6, 0): sd_ell(p, c, V(7, 2.5, 7), Rch))
    add('stone', lambda p, c=J['pelvis']: sd_box(p, c, (13, 8, 9), 3, Rpel))
    add('stone', lambda p, c=J['chest'] + Rch @ V(0, 0, 0): sd_box(p, c, (19, 11, 11), 4, Rch))
    add('stone', lambda p, c=J['head'] + Rhd @ V(0, 1, 5): sd_box(p, c, (6, 5.5, 6), 2.4, Rhd))
    for sg in (1, -1):
        add('visor', lambda p, c=J['head'] + Rhd @ V(sg * 2.6, 2, 10.6): sd_box(p, c, (1.2, 0.8, 0.4), 0.2, Rhd))
    for (x, y) in ((-6, 6), (4, -2), (9, 8), (-10, -4)):   # rachaduras
        add('shell2', lambda p, c=J['chest'] + Rch @ V(x, y, 11): sd_box(p, c, (3, 0.5, 0.6), 0.2, Rch @ rotz(0.6)))
    return L, J

# ---------- bichos reais ----------
def beetle(P):
    L = []; add = lambda m, f: L.append((m, f)); jet = P.get('jet', 0.0)
    add('shell', lambda p: sd_ell(p, V(0, 5, 0), V(5, 3.4, 8)))
    add('shell2', lambda p: sd_ell(p, V(0, 5, 7.5), V(3, 2.4, 3)))
    add('shell2', lambda p: sd_capsule(p, V(0, 8.2, -7), V(0, 8.2, 7), 0.4, 0.4))
    for sg in (1, -1):
        for k in (-1, 0, 1):
            add('shell2', lambda p, k=k, sg=sg: sd_capsule(p, V(sg * 4, 4, k * 4), V(sg * 8, 0.5, k * 5), 0.7, 0.5))
        add('shell2', lambda p, sg=sg: sd_capsule(p, V(sg * 1.5, 6, 10), V(sg * 4, 9, 15), 0.4, 0.3))
    if jet: add('visor', lambda p: sd_capsule(p, V(0, 5, -8), V(0, 8, -20), 1.5, 3.5))
    return L, dict(head=V(0, 5, 8))
def cheetah(P):
    L = []; add = lambda m, f: L.append((m, f)); t = P.get('t', 0.0)
    hip, ch = V(0, 18, -12), V(0, 19, 12)
    add('spotfur', lambda p: sd_capsule(p, hip, ch, 5.0, 6.0))
    for (x, y, z) in ((3, 22, 4), (-3, 21, -4), (4, 19, -10), (-4, 23, 8), (0, 24, -2), (3, 16, 10)):
        add('spotd', lambda p, c=V(x, y, z): sd_ell(p, c, V(1.4, 1.2, 1.4)))
    hd = ch + V(0, 4, 7)
    add('spotfur', lambda p: sd_ell(p, hd, V(4, 3.6, 4.4)))
    add('spotd', lambda p: sd_ell(p, hd + V(0, -0.8, 4.2), V(1.2, 1, 0.8)))
    for sg in (1, -1):
        add('eyeD', lambda p, sg=sg: sd_ell(p, hd + V(sg * 2, 1, 3), V(0.8, 0.8, 0.6)))
        add('spotd', lambda p, sg=sg: sd_capsule(p, hd + V(sg * 1.8, 0.4, 3.4), hd + V(sg * 2.2, -2.4, 3.6), 0.4, 0.3))
        add('spotfur', lambda p, sg=sg: sd_ell(p, hd + V(sg * 2.6, 3.4, -1), V(1.2, 1.4, 0.6)))
        for base, ph in ((hip + V(sg * 3, -2, 0), 0), (ch + V(sg * 3, -3, 0), 1.6)):
            sw = math.sin(t * 8 + ph + (sg > 0) * 3.1) * 0.6
            kn = base + V(0, -9, 4 * sw)
            add('spotfur', lambda p, a=base, b=kn: sd_capsule(p, a, b, 2.2, 1.5))
            add('spotfur', lambda p, a=kn, b=V(kn[0], 1, kn[2] - 2 * sw): sd_capsule(p, a, b, 1.4, 1.1))
    pts = [hip]
    for k in range(8): pts.append(pts[-1] + V(0, -1.4 + 0.5 * k * 0.4, -3.0))
    for k, (a, c) in enumerate(zip(pts, pts[1:])): add('spotd' if k in (5, 7) else 'spotfur', lambda p, a=a, c=c: sd_capsule(p, a, c, 1.3, 1.2))
    return L, dict(head=hd)
def eel(P):
    L = []; add = lambda m, f: L.append((m, f)); t = P.get('t', 0.0)
    pts = [V(0, 6 + 2 * math.sin(k * 0.6 + t * 4), 18 - k * 2.6) for k in range(16)]
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        r = 3.2 - k * 0.15
        add('zap' if (P.get('lit') and k % 3 == 0) else 'eelb', lambda p, a=a, c=c, r=r: sd_capsule(p, a, c, r, r))
    add('eelb', lambda p: sd_ell(p, pts[0] + V(0, 0.5, 2), V(3.0, 2.6, 3.4)))
    for sg in (1, -1): add('eyeD', lambda p, sg=sg: sd_ell(p, pts[0] + V(sg * 1.6, 1.4, 3.6), V(0.6, 0.6, 0.5)))
    return L, dict(head=pts[0])
def chrysalis(P):
    L = []; add = lambda m, f: L.append((m, f))
    add('shell2', lambda p: sd_capsule(p, V(0, 40, 0), V(0, 31, 0), 0.4, 0.4))
    add('cocoon', lambda p: sd_ell(p, V(0, 22, 0), V(5.5, 9.5, 5.5)))
    add('cocoon', lambda p: sd_ell(p, V(0, 30, 0), V(3.0, 2.4, 3.0)))
    for (x, y) in ((-2, 26), (2, 26), (0, 15), (-3, 20), (3, 20)):
        add('visor', lambda p, x=x, y=y: sd_ell(p, V(x, y, 4.6), V(0.7, 0.7, 0.6)))
    return L, dict(head=V(0, 22, 0))
