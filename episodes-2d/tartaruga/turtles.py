"""Personagens novos do episódio da tartaruga (designs próprios, nada de franquia):
- casco_ninja: tartaruga bípede, casco alto âmbar com placas hexagonais, pele oliva, bico, olhos amarelos,
  cachecol cinza no pescoço e faixas cinza nas mãos (sem máscara nos olhos, sem armas).
- remo_meio: o Remo com um casquinho brotando nas costas e manchas verdes nos antebraços.
- remo_tarta: o Remo virado tartaruga (mantém a franja emo).
- couro: tartaruga-de-couro (marinha); jabuti: tartaruga terrestre."""
import math
import numpy as np
import rig, aliens
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz
from remo import remo
_m = aliens._m
_m('tpele', ['#2f5a34', '#5e9a3e', '#5e9a3e', '#a6d05a'])
_m('tpele2', ['#160c1c', '#2f5a34', '#2f5a34', '#5e9a3e'])
_m('casco', ['#2e1e36', '#6a4232', '#946244', '#bf8c5c'])
_m('casco2', ['#160c1c', '#46282e', '#6a4232', '#946244'])
_m('plastrao', ['#946244', '#bf8c5c', '#e0a47c', '#fbe2a0'])
_m('bico', ['#6a4232', '#bf8c5c', '#fbe2a0', '#fff8e7'])
_m('olhoA', ['#e07a44', '#fbe2a0', '#fbe2a0', '#fff8e7'])
_m('faixa', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
_m('couro', ['#160c1c', '#2e1e36', '#4e3046', '#8e98a8'])
_m('couro2', ['#160c1c', '#160c1c', '#2e1e36', '#4e3046'])
_m('pinta', ['#8e98a8', '#d4dce6', '#fff8e7', '#fff8e7'])
_m('tanque', ['#1e2e5e', '#3456a0', '#6e98d8', '#a8dcff'])

def _shell(L, J, s=1.0, hexes=True):
    """casco alto nas costas + plastrão na frente"""
    add = lambda m, f: L.append((m, f)); Rch = J['Rch']; ch = J['chest']
    c = ch + Rch @ V(0, -1.5, -8.5 * s)
    add('casco', lambda p, c=c: sd_ell(p, c, V(19, 21, 12) * s, Rch))
    add('casco2', lambda p, c=ch + Rch @ V(0, -1.5, -4.5 * s): sd_ell(p, c, V(20.5, 22.5, 7.0) * s, Rch))   # borda
    add('plastrao', lambda p, c=ch + Rch @ V(0, -3, 8.0): sd_ell(p, c, V(12, 17, 6.5), Rch))
    for y in (-10, -3, 4):   # gomos do plastrão
        add('casco2', lambda p, c=ch + Rch @ V(0, y, 13.6 - abs(y) * 0.12): sd_box(p, c, (8, 0.4, 0.8), 0.1, Rch))
    if hexes:
        for (x, y) in ((0, 10), (0, -1), (0, -12), (-10, 5), (10, 5), (-10, -7), (10, -7)):   # placas
            q = c + Rch @ (V(x, y, 0) * s + V(0, 0, -11.6 * s) * (1 - (x / 21) ** 2 - (y / 23) ** 2) ** 0.5)
            add('casco2', lambda p, q=q: sd_ell(p, q, V(5.0, 5.0, 1.6) * s, Rch))
            add('casco', lambda p, q=q + Rch @ V(0, 0, -0.9 * s): sd_ell(p, q, V(4.0, 4.0, 1.4) * s, Rch))

def _head(L, J, hair=False):
    add = lambda m, f: L.append((m, f)); Rh = J['Rhd']; hc = J['head']
    add('tpele', lambda p, c=hc + Rh @ V(0, 0, 1.2): sd_ell(p, c, V(7.6, 7.2, 8.4), Rh))
    add('tpele', lambda p, c=hc + Rh @ V(0, -2.6, 5.4): sd_ell(p, c, V(6.0, 4.2, 4.6), Rh))   # focinho
    add('bico', lambda p, c=hc + Rh @ V(0, -3.4, 9.4): sd_ell(p, c, V(3.4, 1.8, 1.6), Rh))
    for sg in (1, -1):
        add('olhoA', lambda p, c=hc + Rh @ V(sg * 3.8, 1.6, 7.4): sd_ell(p, c, V(2.1, 2.2, 1.3), Rh))
        add('eyeD', lambda p, c=hc + Rh @ V(sg * 3.8, 1.6, 8.6): sd_ell(p, c, V(0.6, 1.3, 0.5), Rh))
        add('tpele2', lambda p, c=hc + Rh @ V(sg * 3.8, 3.9, 7.6): sd_box(p, c, (2.2, 0.5, 0.6), 0.2, Rh @ rotz(sg * 0.25)))   # sobrancelha
    add('tpele2', lambda p, c=hc + Rh @ V(0, -5.0, 7.4): sd_box(p, c, (4.0, 0.3, 0.5), 0.1, Rh))   # boca
    if hair:   # franja emo do Remo continua lá
        add('cabelo', lambda p, c=hc + Rh @ V(0, 5.2, -0.6): sd_ell(p, c, V(7.2, 3.8, 7.6), Rh))
        add('cabelo', lambda p, c=hc + Rh @ V(-1.8, 3.6, 7.0), R_=Rh @ rotz(-0.6): sd_ell(p, c, V(5.6, 1.7, 1.5), R_))
        add('cabelo', lambda p, c=hc + Rh @ V(-4.8, 1.0, 7.0): sd_ell(p, c, V(1.5, 2.8, 1.3), Rh))

def casco_ninja(P, hair=False, wraps=True):
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f)); Rch, Rpel = J['Rch'], J['Rpel']
    for s in 'LR':
        sg = 1 if s == 'L' else -1
        add('tpele', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 7.0, 5.8))
        add('tpele', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 5.8, 5.0))
        add('tpele2', lambda p, c=J['kn' + s] + Rpel @ V(0, 0, 3.4): sd_ell(p, c, V(3.2, 3.0, 1.6), Rpel))   # joelho
        an = J['an' + s]
        add('tpele', lambda p, c=an + Rpel @ V(0, -2.4, 3.0): sd_ell(p, c, V(4.6, 2.8, 6.4), Rpel))   # pé
        for k in (-1, 0, 1): add('tpele2', lambda p, c=an + Rpel @ V(k * 2.6, -3.0, 8.4): sd_ell(p, c, V(1.4, 1.4, 1.3), Rpel))
        add('tpele', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 6.0, 5.2))
        add('faixa' if wraps else 'tpele', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 5.4, 4.8))
        wr, d = J['wr' + s], J['d2' + s]
        add('tpele', lambda p, c=wr + d * 3.2: sd_ell(p, c, V(5.0, 5.2, 5.0)))   # mão de 3 dedos
        for k in (-1, 0, 1): add('tpele2', lambda p, c=wr + d * 6.4 + Rch @ V(k * 2.0, 0, 1.4): sd_ell(p, c, V(1.3, 1.6, 1.3)))
        if wraps:
            for k in range(3): add('casco2', lambda p, c=J['el' + s] + (J['wr' + s] - J['el' + s]) * (0.2 + 0.3 * k): sd_ell(p, c, V(5.7, 0.6, 5.7)))
    add('tpele', lambda p, a=J['pelvis'], b=J['chest']: sd_capsule(p, a, b, 12, 13))
    add('tpele', lambda p, a=J['chest'], b=J['neck']: sd_capsule(p, a, b, 9, 5.4))
    add('faixa' if wraps else 'tpele', lambda p, c=J['neck'] + Rch @ V(0, 0.5, 0): sd_ell(p, c, V(7.0, 3.2, 6.6), Rch))   # cachecol
    if wraps: add('faixa', lambda p, a=J['neck'] + Rch @ V(4, 0, -4), b=J['neck'] + Rch @ V(9, -9, -9): sd_capsule(p, a, b, 2.2, 1.4))   # ponta solta
    _shell(L, J)
    _head(L, J, hair)
    return L, J
def remo_tarta(P): return casco_ninja(P, hair=True, wraps=False)

def remo_meio(P):
    L, J = remo(P); add = lambda m, f: L.append((m, f)); Rch = J['Rch']
    add('casco', lambda p, c=J['chest'] + Rch @ V(0, 0, -8.5): sd_ell(p, c, V(12.5, 14, 6.5), Rch))
    for (x, y) in ((0, 4), (-5, -3), (5, -3)):
        add('casco2', lambda p, c=J['chest'] + Rch @ V(x, y, -14.6): sd_ell(p, c, V(3.4, 3.4, 1.3), Rch))
    for s in 'LR':
        e, w = J['el' + s], J['wr' + s]
        add('tpele', lambda p, a=e, b=w: sd_capsule(p, a, b, 3.5, 3.1))   # antebraço esverdeado
        for k in range(3): add('tpele2', lambda p, c=e + (w - e) * (0.25 + 0.25 * k): sd_ell(p, c, V(2.0, 1.4, 3.7)))
    add('tpele', lambda p, c=J['head'] + J['Rhd'] @ V(3.6, -1.5, 5.4): sd_ell(p, c, V(2.0, 1.6, 1.6), J['Rhd']))   # mancha na bochecha
    return L, J

def remo_scuba(P):
    L, J = remo(P); add = lambda m, f: L.append((m, f)); Rch, Rh = J['Rch'], J['Rhd']
    add('tanque', lambda p, a=J['chest'] + Rch @ V(0, -10, -9), b=J['chest'] + Rch @ V(0, 9, -9): sd_capsule(p, a, b, 5.0, 5.0))
    add('faixa', lambda p, c=J['head'] + Rh @ V(0, 1.4, 6.8): sd_box(p, c, (5.2, 2.4, 0.9), 0.6, Rh))   # máscara
    add('tanque', lambda p, c=J['head'] + Rh @ V(0, 1.4, 7.6): sd_box(p, c, (4.2, 1.6, 0.4), 0.4, Rh))
    for s in 'LR':
        add('preto2', lambda p, c=J['an' + s] + J['Rpel'] @ V(0, -3, 7): sd_box(p, c, (3.4, 0.8, 7.5), 0.6, J['Rpel']))   # nadadeira
    return L, J

def couro(P):
    """tartaruga-de-couro: corpo de gota, 7 quilhas no dorso, nadadeiras dianteiras enormes. Frente = +z."""
    L = []; add = lambda m, f: L.append((m, f)); f = P.get('flap', 0.0)
    c = V(0, 14, 0)
    add('couro', lambda p: sd_ell(p, c, V(11, 6.5, 19)))
    for x in (-8, -4, 0, 4, 8):
        add('couro2', lambda p, x=x: sd_capsule(p, c + V(x, 6.2 - abs(x) * 0.25, 15), c + V(x * 0.4, 5.0 - abs(x) * 0.2, -19), 0.9, 0.5))
    rng = np.random.default_rng(3)
    for k in range(12):
        q = c + V(rng.uniform(-9, 9), 0, rng.uniform(-14, 14)); q[1] += 6.3 * max(0.0, 1 - (q[0] / 11) ** 2 - (q[2] / 19) ** 2) ** 0.5
        add('pinta', lambda p, q=q: sd_ell(p, q, V(0.8, 0.8, 0.8)))
    hd = c + V(0, 1, 21)
    add('couro', lambda p: sd_ell(p, hd, V(5.2, 4.6, 5.6)))
    add('pinta', lambda p: sd_ell(p, hd + V(0, -1.6, 4.4), V(2.6, 1.0, 1.4)))
    for sg in (1, -1):
        add('eyeD', lambda p, sg=sg: sd_ell(p, hd + V(sg * 3.6, 1.0, 2.8), V(0.8, 0.8, 0.8)))
        a = c + V(sg * 9, -1, 9); ang = 0.55 * math.sin(f)
        tip = a + V(sg * 22 * math.cos(ang), -22 * math.sin(ang) * 0.8, -12)
        add('couro', lambda p, a=a, tip=tip: sd_capsule(p, a, tip, 4.2, 1.4))
        add('couro2', lambda p, a=c + V(sg * 6, -2, -14): sd_capsule(p, a, a + V(sg * 6, -1, -6), 2.8, 1.0))
    return L, dict(head=hd)

def jabuti(P):
    """tartaruga terrestre: casco abaulado, patas grossas. Frente = +z."""
    L = []; add = lambda m, f: L.append((m, f)); w = P.get('t', 0.0)
    c = V(0, 11, 0)
    add('casco', lambda p: sd_ell(p, c, V(11, 9, 14)))
    add('casco2', lambda p: sd_ell(p, c + V(0, -3.5, 0), V(12, 3.0, 15)))
    for (x, z) in ((0, 0), (0, 8), (0, -8), (-6, 4), (6, 4), (-6, -4), (6, -4)):
        q = c + V(x, 9 * (1 - (x / 11) ** 2 - (z / 14) ** 2) ** 0.5, z)
        add('casco2', lambda p, q=q: sd_ell(p, q, V(3.3, 1.0, 3.3)))
        add('plastrao', lambda p, q=q + V(0, 0.5, 0): sd_ell(p, q, V(2.2, 0.8, 2.2)))
    hd = c + V(0, -1 + math.sin(w * 3) * 0.6, 17)
    add('tpele', lambda p: sd_capsule(p, c + V(0, -2, 10), hd, 3.0, 3.6))
    add('bico', lambda p: sd_ell(p, hd + V(0, -1, 3), V(1.8, 1.2, 1.2)))
    for sg in (1, -1):
        add('eyeD', lambda p, sg=sg: sd_ell(p, hd + V(sg * 2.6, 1.0, 1.4), V(0.7, 0.7, 0.7)))
        for zz, ph in ((8, 0), (-8, 3.1)):
            sw = math.sin(w * 6 + ph + (sg > 0) * 1.6) * 2.0
            add('tpele', lambda p, a=c + V(sg * 8, -2, zz), b=V(sg * 9, 2, zz + sw): sd_capsule(p, a, b, 3.4, 3.0))
    return L, dict(head=hd)
