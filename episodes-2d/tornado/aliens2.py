"""Alienígenas de design próprio + estágios da transformação (humano -> meio -> alien)."""
import math, numpy as np
import rig, rigsm, aliens
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
_m = aliens._m
_m('lilac', ['#2e1e36', '#4e3046', '#6e5a7e', '#a8a0c0'])
_m('lilac2', ['#160c1c', '#2e1e36', '#4e3046', '#6e5a7e'])
_m('glow', ['#e07a44', '#fbe2a0', '#fbe2a0', '#fff8e7'])
_m('teal', ['#10142e', '#1e2e5e', '#3456a0', '#a8dcff'])

def limbs(J, L, mup, mlo, r=(4.2, 3.6, 3.4, 2.8), lr=(4.8, 4.0, 3.9, 3.2)):
    add = lambda m, f: L.append((m, f))
    for s in 'LR':
        add(mup, lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, lr[0], lr[1]))
        add(mlo, lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, lr[2], lr[3]))
        add(mup, lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, r[0], r[1]))
        add(mlo, lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, r[2], r[3]))

# ---------------- FOGO: "ígneo" ----------------
def ember_feats(J, s, full):
    L = []; add = lambda m, f: L.append((m, f)); Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for sg in (1, -1):
        add('shell', lambda p, c=J['chest'] + Rch @ V(sg * 5.5 * s, -2, -7 - 3 * s), sg=sg: sd_ell(p, c, V(7.5, 17, 8) * s, Rch @ rotz(sg * 0.08)))
        add('glow', lambda p, a=J['pelvis'] + Rpel @ V(sg * 4, -2, -9), sg=sg: sd_capsule(p, a, a + Rpel @ V(sg * 1, -3, -5) * s, 2.2 * s, 2.6 * s))
        wr, d = J['wr' + ('L' if sg > 0 else 'R')], J['d2' + ('L' if sg > 0 else 'R')]
        for k in (-1, 1):
            add('shell2', lambda p, a=wr, k=k, d=d: sd_capsule(p, a, a + (d * 5 + V(k * 2.2, 0, 1.5)) * s, 1.4 * s, 0.7 * s))
    for (x, y) in ((-5, 4), (3, -2), (6, 6), (-2, -7)):   # rachaduras acesas no peito
        add('glow', lambda p, c=J['chest'] + Rch @ V(x, y, 8.6): sd_box(p, c, (2.8 * s, 0.5, 0.6), 0.2, Rch @ rotz(0.7)))
    if full:
        hc = J['head']
        add('shell2', lambda p, c=hc + Rhd @ V(0, -1, 2): sd_ell(p, c, V(6.5, 5.5, 6.5), Rhd))
        for x in (-3.0, 0.0, 3.0):
            add('glow', lambda p, c=hc + Rhd @ V(x, 0.0, 8.3): sd_ell(p, c, V(1.2, 1.2, 0.8), Rhd))
        add('shell', lambda p, c=hc + Rhd @ V(0, 4.0, 0): sd_box(p, c, (6.0, 1.6, 6.0), 1.0, Rhd))
    else:
        add('glow', lambda p, c=J['head'] + Rhd @ V(0, 3.2, 6.4): sd_ell(p, c, V(1.0, 1.0, 0.6), Rhd))
    return L
def ember_full(P):
    J = rig.skeleton(P); L = []
    limbs(J, L, 'shell', 'shell2', r=(4.8, 4.2, 4.2, 3.4), lr=(5.6, 4.6, 4.4, 3.0))
    L.append(('shell2', lambda p, c=J['pelvis']: sd_ell(p, c, V(11, 8, 8), J['Rpel'])))
    L.append(('shell', lambda p, c=J['chest']: sd_ell(p, c, V(12.5, 12, 9), J['Rch'])))
    return L + ember_feats(J, 1.0, True), J

# ---------------- VELOZ: "corisco" ----------------
def swift_feats(J, s, full):
    L = []; add = lambda m, f: L.append((m, f)); Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for k in range(5):   # nadadeiras nas costas
        add('teal', lambda p, c=J['chest'] + Rch @ V(0, 10 - k * 5, -8.5 - 2 * s), k=k: sd_box(p, c, (0.8, 2.0 * s, (4 - k * 0.5) * s), 0.5, Rch @ rotx(0.5)))
    pts = [J['pelvis'] + Rpel @ V(0, -1, -6)]
    for k in range(int(3 + 7 * s)):
        pts.append(pts[-1] + Rpel @ V(0, 1.0 - 0.3 * k, -3.0))
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        add('teal' if k % 3 == 2 else 'spotfur', lambda p, a=a, c=c, k=k: sd_capsule(p, a, c, 1.6 - k * 0.08, 1.5 - k * 0.08))
    for (x, y, z) in ((6, 6, 7), (-6, 2, 7), (4, -6, 7), (-5, -4, 7)):
        add('teal', lambda p, c=J['chest'] + Rch @ V(x, y, z): sd_box(p, c, (2.6 * s, 0.7, 0.8), 0.3, Rch @ rotz(0.5)))
    if full:
        hc = J['head']
        add('spotfur', lambda p, c=hc + Rhd @ V(0, 0, 1): sd_ell(p, c, V(4.0, 5.0, 7.5), Rhd))
        for (x, y) in ((-2.0, 1.5), (2.0, 1.5), (-1.4, -1.0), (1.4, -1.0)):
            add('zap', lambda p, c=hc + Rhd @ V(x, y, 7.4): sd_ell(p, c, V(0.9, 0.8, 0.6), Rhd))
        for sg in (1, -1):
            add('teal', lambda p, a=hc + Rhd @ V(sg * 2.5, 3.5, -2), sg=sg: sd_capsule(p, a, a + Rhd @ V(sg * 2, 4, -6), 0.9, 0.4))
    else:
        for sg in (1, -1):
            add('zap', lambda p, c=J['head'] + Rhd @ V(sg * 1.4, -0.6, 6.6): sd_ell(p, c, V(0.6, 0.6, 0.5), Rhd))
    return L
def swift_full(P):
    J = rig.skeleton(P); L = []
    limbs(J, L, 'spotfur', 'spotfur', r=(2.8, 2.2, 2.2, 1.6), lr=(4.0, 2.4, 2.2, 1.4))
    for s in 'LR':
        an = J['an' + s]
        for k in (-1, 1): L.append(('teal', lambda p, a=an, k=k: sd_capsule(p, a, a + J['Rpel'] @ V(k * 1.5, -3, 5.5), 1.0, 0.7)))
    L.append(('spotfur', lambda p, c=J['pelvis']: sd_ell(p, c, V(7, 6, 5.5), J['Rpel'])))
    L.append(('spotfur', lambda p, c=J['chest']: sd_ell(p, c, V(9, 12, 7), J['Rch'])))
    return L + swift_feats(J, 1.0, True), J

# ---------------- QUATRO BRAÇOS: "quadrimano" ----------------
def quad_feats(J, s, full):
    L = []; add = lambda m, f: L.append((m, f)); Rch, Rhd = J['Rch'], J['Rhd']
    for sg in (1, -1):
        sh = J['chest'] + Rch @ V(sg * 10, -5, 1)
        el = sh + Rch @ V(sg * 10, -4, 3) * s
        wr = el + Rch @ V(sg * 5, -9, 5) * s
        add('lilac', lambda p, a=sh, b=el: sd_capsule(p, a, b, 3.0 * s + 0.5, 2.6 * s + 0.4))
        add('lilac2', lambda p, a=el, b=wr: sd_capsule(p, a, b, 2.4 * s + 0.4, 2.0 * s + 0.4))
        for k in (-1, 0, 1):
            add('lilac2', lambda p, a=wr, k=k: sd_capsule(p, a, a + Rch @ V(k * 1.6, 0, 3.2) * s, 0.8, 0.6))
    if full:
        hc = J['head']
        add('lilac', lambda p, c=hc + Rhd @ V(0, 1, 1): sd_ell(p, c, V(5.5, 6.5, 6.0), Rhd))
        for sg in (1, -1):
            a = hc + Rhd @ V(sg * 3, 5, 2)
            add('lilac', lambda p, a=a, sg=sg: sd_capsule(p, a, a + Rhd @ V(sg * 3, 7, 2), 1.0, 0.8))
            add('glow', lambda p, c=a + Rhd @ V(sg * 3, 8, 2.5): sd_ell(p, c, V(1.8, 1.8, 1.8), Rhd))
        add('lilac2', lambda p, c=hc + Rhd @ V(0, -2.5, 6.4): sd_box(p, c, (2.4, 0.5, 0.6), 0.2, Rhd))
        for sg in (1, -1): add('glow', lambda p, c=hc + Rhd @ V(sg * 2.2, 1.2, 6.2): sd_ell(p, c, V(0.9, 0.9, 0.6), Rhd))
    return L
def quad_full(P):
    J = rig.skeleton(P); L = []
    limbs(J, L, 'lilac', 'lilac2', r=(3.4, 3.0, 2.8, 2.2), lr=(4.0, 3.2, 3.0, 2.4))
    L.append(('lilac2', lambda p, c=J['pelvis']: sd_ell(p, c, V(9, 7, 6.5), J['Rpel'])))
    L.append(('lilac', lambda p, c=J['chest'] + J['Rch'] @ V(0, -2, 0): sd_ell(p, c, V(11, 15, 7.5), J['Rch'])))
    L.append(('lilac2', lambda p, a=J['chest'] + J['Rch'] @ V(0, 9, 0), b=J['head'] + J['Rhd'] @ V(0, -3, 0): sd_capsule(p, a, b, 2.6, 2.2)))
    return L + quad_feats(J, 1.0, True), J

# ---------------- GIGANTE: "colosso" ----------------
def stone_feats(J, s, full):
    L = []; add = lambda m, f: L.append((m, f)); Rch = J['Rch']
    for s_ in 'LR':
        sg = 1 if s_ == 'L' else -1
        add('stone', lambda p, c=J['sh' + s_] + Rch @ V(sg * 1.5, 4, 0): sd_box(p, c, (6.5 * s, 4.5 * s, 6.5 * s), 2.0 * s, Rch @ rotz(sg * 0.3)))
        add('stone', lambda p, a=J['el' + s_], b=J['wr' + s_]: sd_capsule(p, a, b, 2.0 + 3.5 * s, 2.0 + 3.0 * s))
    for (x, y) in ((-7, 5), (4, -1), (9, 7), (-10, -5), (0, 9)):
        add('glow', lambda p, c=J['chest'] + Rch @ V(x, y, 10.6 if full else 7.4): sd_box(p, c, (3 * s, 0.5, 0.6), 0.2, Rch @ rotz(0.6)))
    return L
def stone_full(P):
    J = rig.skeleton(P); L = []; Rch, Rpel = J['Rch'], J['Rpel']
    for s in 'LR':
        for a, b, r in ((J['hp' + s], J['kn' + s], 6.5), (J['kn' + s], J['an' + s], 6.0), (J['sh' + s], J['el' + s], 6.2)):
            d = b - a; Rs = frame_from(d / np.linalg.norm(d), up=V(0, 0, 1)); hl = float(np.linalg.norm(d)) * 0.5
            L.append(('stone', lambda p, c=a + d * 0.5, Rs=Rs, hl=hl, r=r: sd_box(p, c, (r, hl + 1, r), 2.5, Rs)))
        L.append(('stone', lambda p, c=J['wr' + s] + J['d2' + s] * 5: sd_box(p, c, (5.5, 5, 5), 2.2)))
        L.append(('stone', lambda p, c=J['an' + s] + V(0, -2, 2): sd_box(p, c, (6, 3.5, 8), 1.6)))
    L.append(('stone', lambda p, c=J['pelvis']: sd_box(p, c, (13, 8, 9), 3, Rpel)))
    L.append(('stone', lambda p, c=J['chest'] + Rch @ V(0, 2, 0): sd_box(p, c, (18, 13, 11), 4, Rch)))
    # cabeça embutida entre os ombros, com fenda acesa
    hc = J['chest'] + Rch @ V(0, 14, 9)
    L.append(('stone', lambda p, c=hc: sd_box(p, c, (6.5, 5.0, 6.5), 2.5, Rch)))
    L.append(('glow', lambda p, c=hc + Rch @ V(0, 0.5, 6.4): sd_box(p, c, (4.2, 0.7, 0.5), 0.3, Rch)))
    return L + stone_feats(J, 1.0, True), J

# ---------------- estágios ----------------
RECOLOR = dict(ember={'shirt': 'shell', 'skin': 'shell2'}, swift={'shirt': 'spotfur'}, quad={'shirt': 'lilac', 'skin': 'lilac'}, stone={'shirt': 'stone', 'pants': 'stone'})
FEATS = dict(ember=ember_feats, swift=swift_feats, quad=quad_feats, stone=stone_feats)
FULL = dict(ember=ember_full, swift=swift_full, quad=quad_full, stone=stone_full)
def mid(kind, s=0.7):
    def b(P):
        L, J = aliens.recruit_w(P)
        L = [(RECOLOR[kind].get(m, m), f) for m, f in L]
        return L + FEATS[kind](J, s, False), J
    b.__name__ = 'mid_' + kind
    return b
