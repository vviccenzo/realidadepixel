"""Monstro da bolinha (design próprio): corpo atarracado com placas de casca azul, barriga laranja, um olho turquesa, chifre único e punhos grandes."""
import math, numpy as np
import rig, aliens, aliens3
from rig import V, sd_box, sd_ell, sd_capsule, rotx, rotz
_m = aliens._m
_m('casca', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('barriga', ['#46282e', '#a8403e', '#e07a44', '#fbe2a0'])
def monstro(P):
    J = rig.skeleton(P); L = []; add = lambda m, f: L.append((m, f)); Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    for s in 'LR':
        add('barriga', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 6.5, 5.0))
        add('casca', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 5.0, 4.4))
        add('casca', lambda p, c=J['an' + s] + V(0, -2, 2.5): sd_box(p, c, (5, 3, 6.5), 2.0))
        add('casca', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 6.0, 5.0))
        add('barriga', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 5.0, 4.6))
        add('casca', lambda p, c=J['wr' + s] + J['d2' + s] * 5: sd_ell(p, c, V(6.5, 6.0, 6.0)))   # punho
        sg = 1 if s == 'L' else -1
        add('casca', lambda p, c=J['sh' + s] + Rch @ V(sg * 2, 4, -1), sg=sg: sd_ell(p, c, V(8, 5, 8), Rch @ rotz(sg * 0.4)))   # ombreira de casca
    add('barriga', lambda p, c=J['pelvis']: sd_ell(p, c, V(13, 9, 10), Rpel))
    add('barriga', lambda p, c=J['chest']: sd_ell(p, c, V(15, 14, 12), Rch))
    add('casca', lambda p, c=J['chest'] + Rch @ V(0, 2, -4): sd_ell(p, c, V(16, 15, 11), Rch))   # casca das costas
    for k in range(3): add('casca', lambda p, k=k: sd_box(p, J['chest'] + Rch @ V(0, -6 + k * 6, 11), (8 - k, 1.0, 1.0), 0.5, Rch))
    hc = J['chest'] + Rch @ V(0, 15, 6)
    add('casca', lambda p: sd_ell(p, hc, V(8, 7, 7.5), Rch))
    add('aliens_eye' if False else 'neon', lambda p: sd_ell(p, hc + Rch @ V(0, 1, 6.6), V(3.2, 2.6, 1.4), Rch))
    add('eyeD', lambda p: sd_ell(p, hc + Rch @ V(0, 1, 7.6), V(1.2, 1.4, 0.8), Rch))
    add('barriga', lambda p: sd_box(p, hc + Rch @ V(0, -4.0, 6.2), (4.0, 0.8, 0.8), 0.4, Rch))
    add('wbone' if 'wbone' in rig.MAT else 'bone', lambda p: sd_capsule(p, hc + Rch @ V(0, 6, 2), hc + Rch @ V(0, 13, -2), 2.4, 0.4))
    return L, J
MON_POSE = dict(rig.POSE0, armL=(0.4, 0.45, 0.6), armR=(0.5, 0.4, 0.7), legL=(0.15, 0.2, 0.2), legR=(-0.1, 0.25, 0.25))

def remo_mid(P):
    """meio caminho: placas de casca azul brotando nos ombros e nas costas, olho turquesa na testa"""
    import remo
    L, J = remo.remo(P); add = lambda m, f: L.append((m, f)); Rch, Rhd = J['Rch'], J['Rhd']
    for s, sg in (('L', 1), ('R', -1)):
        add('casca', lambda p, c=J['sh' + s] + Rch @ V(sg * 1.5, 3, -1), sg=sg: sd_ell(p, c, V(6, 3.6, 6), Rch @ rotz(sg * 0.4)))
        add('casca', lambda p, c=J['wr' + s] + J['d2' + s] * 4: sd_ell(p, c, V(4.2, 4.0, 4.0)))
    add('casca', lambda p, c=J['chest'] + Rch @ V(0, 2, -6): sd_ell(p, c, V(11, 11, 5), Rch))
    add('neon', lambda p, c=J['head'] + Rhd @ V(0, 3.4, 6.0): sd_ell(p, c, V(1.6, 1.2, 0.8), Rhd))
    return L, J
