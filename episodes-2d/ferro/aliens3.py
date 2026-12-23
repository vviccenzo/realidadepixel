"""Corisco e Quadrimano refeitos: silhuetas próprias e mais alienígenas."""
import math, numpy as np
import rig, aliens, aliens2
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
_m = aliens._m
_m('sand', ['#46282e', '#946244', '#bf8c5c', '#fbe2a0'])
_m('stripe', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])
_m('plate', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('neon', ['#3456a0', '#a8dcff', '#a8dcff', '#fff8e7'])
_m('violet', ['#2e1e36', '#4e3046', '#6e5a7e', '#a8a0c0'])
_m('violet2', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('bone', ['#46282e', '#946244', '#d4dce6', '#fff8e7'])

def chain(L, mat, pts, r0, r1, alt=None):
    n = len(pts) - 1
    for k, (a, c) in enumerate(zip(pts, pts[1:])):
        r = r0 + (r1 - r0) * k / max(n, 1)
        m = alt[k] if alt else mat
        L.append((m, lambda p, a=a, c=c, r=r: sd_capsule(p, a, c, r, r * 0.95)))

# ===================== CORISCO =====================
def corisco(P):
    """corredor de joelho invertido: tronco inclinado, cabeça em ponta de flecha, aletas, cauda-chicote"""
    ph = P.get('ph', 0.0); L = []; add = lambda m, f: L.append((m, f))
    pel = V(0, 50, -4); ch = V(0, 66, 9); nk = V(0, 76, 17); hd = V(0, 82, 25)
    add('sand', lambda p: sd_ell(p, pel, V(6.5, 6, 7)))
    add('sand', lambda p: sd_capsule(p, pel, ch, 6.0, 7.5))
    add('sand', lambda p: sd_ell(p, ch, V(8.5, 7.5, 8)))
    add('plate', lambda p: sd_ell(p, ch + V(0, 3, -3), V(8.8, 6.5, 7.0)))           # couraça das costas
    add('sand', lambda p: sd_capsule(p, ch, nk, 4.0, 3.0))
    # cabeça em ponta de flecha
    Rh = rotx(-0.15)
    add('sand', lambda p: sd_ell(p, hd, V(4.2, 4.0, 8.0), Rh))
    add('plate', lambda p: sd_ell(p, hd + V(0, 2.2, -1.5), V(4.6, 2.4, 7.4), Rh))
    for sg in (1, -1):
        add('neon', lambda p, sg=sg: sd_ell(p, hd + V(sg * 3.0, 0.8, 4.0), V(0.9, 1.0, 2.4)))   # olhos alongados
        add('neon', lambda p, sg=sg: sd_ell(p, hd + V(sg * 2.6, -1.4, 5.5), V(0.6, 0.6, 1.2)))
        fin0 = hd + V(sg * 2.5, 3, -4)
        add('plate', lambda p, a=fin0, sg=sg: sd_capsule(p, a, a + V(sg * 3, 6, -10), 1.4, 0.5))
    # pernas de joelho invertido (fase de corrida)
    for sg, sw in ((1, math.sin(ph)), (-1, -math.sin(ph))):
        hp = pel + V(sg * 5.5, -2, 0)
        kn = hp + V(sg * 1, -12, 9 + 4 * sw)
        an = kn + V(0, -16 + 3 * abs(sw), -12 + 3 * sw)
        ft = an + V(0, -14 + 4 * max(0, -sw), 6 + 4 * sw)
        add('sand', lambda p, a=hp, b=kn: sd_capsule(p, a, b, 5.0, 3.6))
        add('sand', lambda p, a=kn, b=an: sd_capsule(p, a, b, 3.0, 2.2))
        add('sand', lambda p, a=an, b=ft: sd_capsule(p, a, b, 2.0, 1.6))
        add('neon', lambda p, a=kn + V(0, -3, -2.6), b=an + V(0, 3, 1.8): sd_capsule(p, a, b, 0.6, 0.6))   # faixa acesa
        for k in (-1, 1):
            add('plate', lambda p, a=ft, k=k: sd_capsule(p, a, a + V(k * 1.8, -0.5, 4.5), 1.1, 0.7))
        add('stripe', lambda p, c=hp + (kn - hp) * 0.5 + V(sg * 3.8, 0, 0): sd_box(p, c, (0.6, 1.0, 3.5), 0.3, rotx(0.6)))
    # braços curtos e finos, puxados pra trás
    for sg, sw in ((1, -math.sin(ph)), (-1, math.sin(ph))):
        sh = ch + V(sg * 8, 3, 2)
        el = sh + V(sg * 2, -9, -4 + 6 * sw)
        wr = el + V(0, -2, 8 + 4 * sw)
        add('sand', lambda p, a=sh, b=el: sd_capsule(p, a, b, 2.6, 2.0))
        add('sand', lambda p, a=el, b=wr: sd_capsule(p, a, b, 2.0, 1.5))
        for k in (-1, 0, 1):
            add('plate', lambda p, a=wr, k=k: sd_capsule(p, a, a + V(k * 1.2, -1.5, 3.0), 0.6, 0.4))
    # listras escuras no tronco
    for k in range(4):
        add('stripe', lambda p, c=pel + (ch - pel) * (0.15 + k * 0.22) + V(0, 0, 6.6): sd_box(p, c, (5.5, 0.9, 1.0), 0.4, rotx(-0.9)))
    # cauda-chicote com leque
    pts = [pel + V(0, 1, -6)]
    for k in range(12):
        pts.append(pts[-1] + V(0, 0.9 - 0.12 * k + 1.2 * math.sin(ph * 0.5 + k * 0.5) * 0.3, -3.4))
    chain(L, 'sand', pts, 3.0, 1.0, alt=['stripe' if k % 3 == 2 else 'sand' for k in range(12)])
    tip = pts[-1]
    for sg in (1, -1): add('plate', lambda p, sg=sg: sd_capsule(p, tip, tip + V(sg * 3, 3, -4), 1.0, 0.3))
    return L, dict(head=hd)

def corisco_mid(P):
    """meio caminho: recruta inclinado, cauda curta, aletas brotando, faixas acesas nas pernas"""
    L, J = aliens.recruit_w(P); add = lambda m, f: L.append((m, f)); Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    pts = [J['pelvis'] + Rpel @ V(0, -1, -6)]
    for k in range(6): pts.append(pts[-1] + Rpel @ V(0, 0.6 - 0.25 * k, -3.0))
    chain(L, 'sand', pts, 2.6, 1.2, alt=['stripe' if k % 3 == 2 else 'sand' for k in range(6)])
    for sg in (1, -1):
        a = J['head'] + Rhd @ V(sg * 4, 3, -2)
        add('plate', lambda p, a=a, sg=sg: sd_capsule(p, a, a + Rhd @ V(sg * 2, 3, -5), 1.1, 0.4))
        s = 'L' if sg > 0 else 'R'
        add('neon', lambda p, a=J['kn' + s] + Rpel @ V(0, 0, 3.6), b=J['an' + s] + Rpel @ V(0, 4, 3.2): sd_capsule(p, a, b, 0.6, 0.6))
        add('sand', lambda p, a=J['an' + s], b=J['an' + s] + Rpel @ V(0, -3, 6): sd_capsule(p, a, b, 2.0, 1.6))   # pé esticando
        add('neon', lambda p, c=J['head'] + Rhd @ V(sg * 2.6, 1.4, 6.6): sd_ell(p, c, V(0.8, 0.8, 0.8), Rhd))
    add('plate', lambda p, c=J['chest'] + Rch @ V(0, 4, -8): sd_ell(p, c, V(8, 6, 3.5), Rch))
    return L, J
CORISCO_RUN = dict(rig.POSE0, pel=(0.25, 0, 0), chest=(0.45, 0, 0), head=(-0.4, 0, 0), legL=(0.7, 0.05, 0.5), legR=(-0.5, 0.05, 0.6),
                   armL=(-0.6, 0.15, 1.2), armR=(0.8, 0.15, 1.4), footR=0.4)

# ===================== QUADRIMANO =====================
def quadrimano(P):
    """alto e esguio, cintura fina, peito largo, crânio alongado pra trás com 4 olhos, 2 pares de braços"""
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f)); Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for s in 'LR':
        add('violet', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 4.6, 3.2))
        add('violet2', lambda p, c=J['kn' + s] + Rpel @ V(0, 0, 2.4): sd_ell(p, c, V(2.6, 3.0, 2.0)))
        add('violet', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 2.8, 2.0))
        an = J['an' + s]
        for k in (-1, 1): add('violet2', lambda p, a=an, k=k: sd_capsule(p, a, a + Rpel @ V(k * 1.8, -3.5, 5), 1.3, 0.9))
        add('neon', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a + V(0, 0, 2.4), b + V(0, 0, 1.8), 0.6, 0.5))
        # par de cima: longo, com 3 dedos
        add('violet2', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 3.8, 3.0))
        add('violet', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 3.0, 2.2))
        d = J['d2' + s]; wr = J['wr' + s]
        for k in (-1, 0, 1): add('violet2', lambda p, a=wr, k=k, d=d: sd_capsule(p, a, a + d * 5 + V(k * 1.6, 0, 1), 0.9, 0.6))
    # cintura fina, quadril pequeno, peito largo com placas claras
    add('violet', lambda p, c=J['pelvis']: sd_ell(p, c, V(7.5, 6, 5.5), Rpel))
    add('violet', lambda p, a=J['pelvis'] + Rpel @ V(0, 3, 0), b=J['chest'] + Rch @ V(0, -4, 0): sd_capsule(p, a, b, 4.2, 5.5))
    add('violet2', lambda p, c=J['chest'] + Rch @ V(0, 2, 0): sd_ell(p, c, V(14, 9.5, 7.5), Rch))
    for k in range(3):
        add('violet', lambda p, c=J['chest'] + Rch @ V(0, -7 + k * 4.5, 6.6 - k * 0.2), k=k: sd_box(p, c, (6.5 - k * 0.8, 1.2, 1.0), 0.6, Rch))
    for sg in (1, -1):
        add('bone', lambda p, a=J['chest'] + Rch @ V(sg * 12, 9, -1), sg=sg: sd_capsule(p, a, a + Rch @ V(sg * 3, 5, -3), 1.6, 0.5))   # espinhos do ombro
        # par de baixo: sai das costelas, mais curto, aberto pros lados
        sh = J['chest'] + Rch @ V(sg * 9, -7, 1)
        lp_ = P.get('low', (0.0, 0.0))
        el = sh + Rch @ V(sg * 10, -6 + 5 * lp_[0], 3)
        wr = el + Rch @ V(sg * 7, -7 + 4 * lp_[1], 5)
        add('violet2', lambda p, a=sh, b=el: sd_capsule(p, a, b, 2.8, 2.2))
        add('violet', lambda p, a=el, b=wr: sd_capsule(p, a, b, 2.2, 1.7))
        for k in (-1, 1): add('violet2', lambda p, a=wr, k=k: sd_capsule(p, a, a + Rch @ V(k * 1.4, 1.5, 2.5), 0.7, 0.5))
    # pescoço e crânio alongado pra trás
    add('violet', lambda p, a=J['chest'] + Rch @ V(0, 9, 0), b=J['head'] + Rhd @ V(0, -3, 0): sd_capsule(p, a, b, 3.0, 2.6))
    hc = J['head']
    add('violet2', lambda p, c=hc + Rhd @ V(0, 0.5, 2): sd_ell(p, c, V(5.0, 5.6, 5.6), Rhd))
    add('violet2', lambda p, c=hc + Rhd @ V(0, 4.0, -3.5), R_=Rhd @ rotx(0.6): sd_ell(p, c, V(4.4, 4.2, 7.0), R_))
    add('violet', lambda p, c=hc + Rhd @ V(0, -2.6, 6.6): sd_box(p, c, (2.2, 0.5, 0.5), 0.2, Rhd))
    for sg in (1, -1):
        for (y, z, r) in ((1.6, 6.0, 1.1), (-0.6, 6.8, 0.8)):
            add('glow', lambda p, c=hc + Rhd @ V(sg * 2.6, y, z), r=r: sd_ell(p, c, V(r, r * 0.8, 0.6), Rhd))
    return L, J
QUAD_POSE = dict(rig.POSE0, armL=(0.5, 1.15, 1.3), armR=(0.6, 1.05, 1.4), legL=(0.2, 0.2, 0.3), legR=(-0.15, 0.25, 0.35), chest=(-0.05, 0.15, 0), low=(0.3, 0.2))

def quad_mid(P):
    """meio caminho: recruta com os bracinhos de baixo brotando e olhos extras acesos"""
    L, J = aliens.recruit_w(P); add = lambda m, f: L.append((m, f)); Rch, Rhd = J['Rch'], J['Rhd']
    for sg in (1, -1):
        sh = J['chest'] + Rch @ V(sg * 10, -6, 2)
        el = sh + Rch @ V(sg * 7, -4, 4)
        wr = el + Rch @ V(sg * 3, -4, 4)
        add('violet2', lambda p, a=sh, b=el: sd_capsule(p, a, b, 2.2, 1.8))
        add('violet', lambda p, a=el, b=wr: sd_capsule(p, a, b, 1.8, 1.3))
        add('glow', lambda p, c=J['head'] + Rhd @ V(sg * 2.4, -0.4, 6.8): sd_ell(p, c, V(0.7, 0.6, 0.5), Rhd))
    for (x, y) in ((-4, 2), (4, -3), (0, 6)):
        add('violet2', lambda p, c=J['chest'] + Rch @ V(x, y, 7.4): sd_ell(p, c, V(2.6, 2.2, 0.8), Rch))
    return L, J
