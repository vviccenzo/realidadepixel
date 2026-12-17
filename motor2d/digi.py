"""Criaturas e aparelho originais do episódio digital: o BIPE (aparelho), o Bitto (bichinho) e os estágios do Remo."""
import math
import numpy as np
import rig, aliens, remo
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
_m = aliens._m
_m('bitto', ['#1e2e5e', '#3456a0', '#6e98d8', '#a8dcff'])
_m('bittoB', ['#6e98d8', '#a8dcff', '#d4dce6', '#fff8e7'])
_m('cubo', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('bipe', ['#525a6a', '#8e98a8', '#d4dce6', '#fff8e7'])
_m('tela', ['#a8403e', '#e07a44', '#fbe2a0', '#fff8e7'])
_m('telaD', ['#160c1c', '#2e1e36', '#46282e', '#6a4232'])

def bipe_parts(J, s='L'):
    """BIPE: aparelho de bolso retangular arredondado, tela âmbar, 3 botões e antena curta, segurado na mão"""
    d = J['d2' + s]; wr = J['wr' + s]; Rh = frame_from(d, up=J['Rch'] @ V(0, 0, 1))
    c = wr + d * 4.5
    return [('bipe', lambda p, c=c, Rh=Rh: sd_box(p, c, (4.6, 5.8, 1.6), 1.4, Rh)),
            ('telaD', lambda p, c=c + Rh @ V(0, -1.2, 1.5), Rh=Rh: sd_box(p, c, (3.4, 2.8, 0.4), 0.4, Rh)),
            ('tela', lambda p, c=c + Rh @ V(0, -1.2, 1.8), Rh=Rh: sd_box(p, c, (2.7, 2.1, 0.3), 0.2, Rh)),
            ('cubo', lambda p, c=c + Rh @ V(0, 3.6, 1.5), Rh=Rh: sd_box(p, c, (2.6, 0.8, 0.5), 0.4, Rh)),
            ('bipe', lambda p, a=c + Rh @ V(3.0, -5.6, 0), b=c + Rh @ V(3.8, -8.4, 0): sd_capsule(p, a, b, 0.8, 1.2))]

def remo_b(P):
    out, J = remo.remo(P); return out + bipe_parts(J), J

def bitto(P):
    """Bitto: bolinha azul de olhos grandes, antena enrolada com ponta âmbar, barbatanas laterais, pés curtos"""
    L = []; add = lambda m, f: L.append((m, f)); sq = P.get('sq', 1.0); t = P.get('t', 0.0)
    cy = 13 * sq
    add('bitto', lambda p: sd_ell(p, V(0, cy, 0), V(13 / sq ** 0.5, 12 * sq, 12)))
    add('bittoB', lambda p: sd_ell(p, V(0, cy - 2.5, 5.5), V(8.5, 7.5 * sq, 8)))
    for sg in (1, -1):
        add('bitto', lambda p, sg=sg: sd_ell(p, V(sg * 13.5, cy + 4, -1), V(5.5, 2.4, 3.0), rotz(sg * (0.5 + 0.2 * math.sin(t * 9)))))
        add('cubo', lambda p, sg=sg: sd_ell(p, V(sg * 6.5, 2.2, 3), V(4.2, 2.6, 5.2)))
        add('eyeD', lambda p, sg=sg: sd_ell(p, V(sg * 4.6, cy + 3, 10.4), V(2.3, 3.2, 1.4)))
    pts = [V(0, cy + 11, 0), V(1.5, cy + 16, -1), V(4.5, cy + 19, -1.5), V(6.5, cy + 17, -1.5)]
    for a, b in zip(pts, pts[1:]): add('cubo', lambda p, a=a, b=b: sd_capsule(p, a, b, 0.9, 0.9))
    add('tela', lambda p: sd_ell(p, pts[-1] + V(0.5, -1.2, 0), V(2.6, 2.6, 2.6)))
    add('telaD', lambda p: sd_box(p, V(0, cy - 3.2, 11.6), (2.0, 0.6, 0.5), 0.3))
    return L, dict(head=V(0, cy + 3, 0))

def remo_st1(P):
    """estágio 1: o Remo com antena, ombreiras de cubos, luvas-garra, botas e cauda azuis"""
    out, J = remo.remo(P)
    add = lambda m, f: out.append((m, f))
    hc, Rh = J['head'], J['Rhd']
    add('cubo', lambda p, a=hc + Rh @ V(2, 7, -1), b=hc + Rh @ V(5, 15, -2): sd_capsule(p, a, b, 0.9, 0.9))
    add('tela', lambda p, c=hc + Rh @ V(5.5, 16.5, -2): sd_ell(p, c, V(2.6, 2.6, 2.6)))
    for s in 'LR':
        sh = J['sh' + s]; wr = J['wr' + s]; d = J['d2' + s]; an = J['an' + s]
        add('cubo', lambda p, c=sh + V(0, 2, 0): sd_box(p, c, (4.8, 4.0, 4.8), 1.0, rotz(0.3) @ roty(0.6)))
        add('bitto', lambda p, c=wr + d * 3.5: sd_ell(p, c, V(4.6, 4.6, 4.6)))
        for k in (-1, 0, 1):
            add('bittoB', lambda p, a=wr + d * 6 + V(k * 2.2, 0, 1.5), b=wr + d * 9 + V(k * 2.6, 0, 2.5): sd_capsule(p, a, b, 0.9, 0.4))
        add('bitto', lambda p, c=an + V(0, 2.5, 3): sd_ell(p, c, V(4.8, 3.6, 7.5)))
    pv = J['pelvis']
    tail = [pv + V(0, -4, -6), pv + V(0, -14, -15), pv + V(0, -22, -24), pv + V(0, -20, -32)]
    for k, (a, b) in enumerate(zip(tail, tail[1:])):
        add('bitto', lambda p, a=a, b=b, r=4.0 - k * 1.1: sd_capsule(p, a, b, r, r - 1.0))
    add('cubo', lambda p, c=J['chest'] + V(0, 0, 9): sd_box(p, c, (5, 1.2, 1.5), 0.4))
    return out, J

def remo_st2(P):
    """estágio 2: fera azul atarracada com franja emo e barba do Remo, tela âmbar no peito e cubos nas costas"""
    L = []; add = lambda m, f: L.append((m, f)); t = P.get('t', 0.0); arm = P.get('arm', 0.0)
    add('bitto', lambda p: sd_ell(p, V(0, 62, 0), V(28, 31, 24)))
    add('bittoB', lambda p: sd_ell(p, V(0, 56, 13), V(18, 22, 12.5)))
    add('telaD', lambda p: sd_box(p, V(0, 70, 22.5), (8, 6.5, 2.4), 1.2))
    add('tela', lambda p: sd_box(p, V(0, 70, 24.0), (6, 4.6, 1.6), 0.6))
    hc = V(0, 102, 6)
    add('bitto', lambda p: sd_ell(p, hc, V(17, 15, 16)))
    add('bittoB', lambda p: sd_ell(p, hc + V(0, -6, 12), V(10, 7, 8)))
    add('barba', lambda p: np.maximum(sd_ell(p, hc + V(0, -9, 12), V(10.5, 5, 8.5)), -sd_ell(p, hc + V(0, -6, 13.5), V(9.5, 5, 8))))
    add('telaD', lambda p: sd_box(p, hc + V(0, -8, 19.6), (4, 0.7, 0.6), 0.3))
    add('eyeD', lambda p: sd_ell(p, hc + V(7, 3, 14.5), V(2.6, 3.4, 1.6)))
    # cabelo emo: topo + franja longa sobre o olho direito
    add('cabelo', lambda p: sd_ell(p, hc + V(0, 9, -1), V(18, 8, 17)))
    add('cabelo', lambda p: sd_ell(p, hc + V(0, 2, -10), V(16, 12, 8)))
    add('cabelo', lambda p, R_=rotz(-0.6): sd_ell(p, hc + V(-5, 3, 14), V(12, 4, 3.5), R_))
    add('cabelo', lambda p: sd_ell(p, hc + V(-10, -4, 12), V(3, 6, 3)))
    for sg in (1, -1):
        a = hc + V(sg * 8, 14, -2); b = hc + V(sg * 14, 28, -4); c = hc + V(sg * 18, 30, -4)
        add('cubo', lambda p, a=a, b=b: sd_capsule(p, a, b, 1.4, 1.2)); add('cubo', lambda p, b=b, c=c: sd_capsule(p, b, c, 1.2, 1.0))
        add('tela', lambda p, c=c: sd_ell(p, c, V(3.4, 3.4, 3.4)))
        sh = V(sg * 27, 80, 0)
        add('cubo', lambda p, c=sh + V(0, 4, 0): sd_box(p, c, (8, 7, 8), 1.5, rotz(sg * 0.35) @ roty(0.7)))
        up = arm if sg > 0 else 0.0
        el = sh + V(sg * 8, -16 + 18 * up, 8 + 4 * up); hd = el + V(sg * 2, -12 + 26 * up, 6)
        add('bitto', lambda p, a=sh, b=el: sd_capsule(p, a, b, 8, 7))
        add('bitto', lambda p, a=el, b=hd: sd_capsule(p, a, b, 7, 7.5))
        add('bitto', lambda p, c=hd: sd_ell(p, c, V(9, 9, 9)))
        for k in (-1, 0, 1):
            add('bittoB', lambda p, a=hd + V(k * 3.5, -4, 6), b=hd + V(k * 4.5, -7, 11): sd_capsule(p, a, b, 1.6, 0.6))
        add('bitto', lambda p, a=V(sg * 13, 34, 0), b=V(sg * 14, 12, 2): sd_capsule(p, a, b, 11, 10))
        add('cubo', lambda p, c=V(sg * 14, 5, 5): sd_ell(p, c, V(11, 6, 14)))
    for k in range(4):   # cubos nas costas
        add('cubo', lambda p, c=V(0, 86 - k * 14, -22 + k * 1.5), s_=6 - k * 0.8: sd_box(p, c, (s_, s_, s_), 1.0, rotx(0.78) @ roty(0.3)))
    tail = [V(0, 36, -18), V(0, 26, -34), V(0, 20, -50), V(4, 22, -62)]
    for k, (a, b) in enumerate(zip(tail, tail[1:])):
        add('bitto', lambda p, a=a, b=b, r=10 - k * 2.6: sd_capsule(p, a, b, r, r - 2.4))
    return L, dict(head=hc, chest=V(0, 70, 22))
