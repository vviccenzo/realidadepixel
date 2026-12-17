"""Pião de batalha de design próprio: disco laranja com 3 lâminas angulares de aço, anel de metal, parafuso central turquesa, ponta cônica.
Lançador próprio: caixa cinza com cordão de puxar listrado."""
import math, numpy as np
import rig, aliens
from rig import V, sd_box, sd_ell, sd_capsule, roty, rotz, rotx
_m = aliens._m
_m('topo', ['#46282e', '#a8403e', '#e07a44', '#fbe2a0'])
_m('aco', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
_m('turq', ['#1e2e5e', '#3456a0', '#a8dcff', '#fff8e7'])
def top(P):
    a = P.get('a', 0.0); tilt = P.get('tilt', 0.0); L = []; add = lambda m, f: L.append((m, f))
    R = rotz(tilt) @ roty(a)
    c = V(0, 8, 0)
    add('topo', lambda p: sd_ell(p, c, V(9, 3.2, 9), R))
    add('aco', lambda p: np.maximum(sd_ell(p, c + R @ V(0, 1.4, 0), V(10.5, 1.6, 10.5), R), -sd_ell(p, c + R @ V(0, 1.4, 0), V(7.5, 3, 7.5), R)))
    for k in range(3):
        Rk = R @ roty(k * 2 * math.pi / 3)
        add('aco', lambda p, Rk=Rk: sd_box(p, c + Rk @ V(9.5, 0.6, 2.5), (3.2, 1.4, 1.6), 0.4, Rk @ roty(0.5)))
    add('turq', lambda p: sd_ell(p, c + R @ V(0, 3.4, 0), V(2.6, 1.4, 2.6), R))
    add('aco', lambda p: sd_capsule(p, c + R @ V(0, -2, 0), c + R @ V(0, -7.5, 0), 2.4, 0.5))
    return L, dict(head=c)
def launcher(P):
    L = []; add = lambda m, f: L.append((m, f)); pull = P.get('pull', 0.0)
    add('aco', lambda p: sd_box(p, V(0, 6, 0), (6, 3, 4), 1.2))
    add('topo', lambda p: sd_box(p, V(0, 9.5, 0), (4, 0.6, 3), 0.3))
    add('aco', lambda p: sd_capsule(p, V(-5, 3, 0), V(-5, -2, 0), 1.4, 1.4))   # cabo
    for k in range(int(3 + 8 * (1 - pull))):
        add('topo' if k % 2 else 'turq', lambda p, k=k: sd_box(p, V(6 + k * 2.2, 6, 0), (1.0, 0.7, 1.4), 0.2))
    return L, dict(head=V(0, 6, 0))
