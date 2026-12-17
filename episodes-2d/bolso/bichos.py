"""Designs próprios do episódio: esfera de bolso, o monstrinho elétrico 'Faísca' e o tardígrado."""
import math, numpy as np
import rig, aliens, aliens3
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz
_m = aliens._m
_m('casco', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('aco', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
_m('brilho', ['#5ad0a0', '#a8dcff', '#a8dcff', '#fff8e7'])
_m('fpele', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('fbarriga', ['#3456a0', '#6e98d8', '#a8dcff', '#fff8e7'])
_m('fraio', ['#e07a44', '#fbe2a0', '#fbe2a0', '#fff8e7'])
_m('tardi', ['#6a4232', '#946244', '#bf8c5c', '#fbe2a0'])
def esfera(P):
    """esfera de bolso: casco azul-marinho com faixa de aço e anel aceso; 'open' (0..1) abre a tampa de cima"""
    op = P.get('open', 0.0); L = []; add = lambda m, f: L.append((m, f))
    c = V(0, 8, 0); R = 8.0
    hinge = V(0, 8, -R)
    Ro = rotx(-1.6 * op)
    def top(p):
        q = (p - hinge) @ Ro + hinge
        return np.maximum(np.linalg.norm(q - c, axis=1) - R, -(q[:, 1] - 8.6))
    bot = lambda p: np.maximum(np.linalg.norm(p - c, axis=1) - R, q_(p))
    q_ = lambda p: p[:, 1] - 7.4
    add('casco', top); add('casco', bot)
    add('aco', lambda p: np.maximum(np.abs(np.linalg.norm(p - c, axis=1) - R) - 0.6, np.abs(p[:, 1] - 8.0) - 0.9))   # faixa
    add('brilho', lambda p: sd_ell(p, V(0, 8, R - 0.2), V(1.8, 1.4, 0.8)))   # anel/lente
    add('aco', lambda p: sd_ell(p, V(0, 8, R - 0.6), V(2.8, 2.4, 0.9)))
    if op > 0.2: add('brilho', lambda p: sd_ell(p, V(0, 8.2, 0), V(6.5, 0.8, 6.5)))  # interior aceso
    return L, dict(head=c)
def faisca(P):
    """monstrinho elétrico: corpo de salamandra azul em pé, brânquias amarelas que acendem, olhos grandes, cauda com nadadeira"""
    t = P.get('t', 0.0); lit = P.get('lit', 0.5); L = []; add = lambda m, f: L.append((m, f))
    bob = 0.8 * math.sin(t * 4)
    body = V(0, 14 + bob, 0); hd = V(0, 27 + bob, 2)
    add('fpele', lambda p: sd_ell(p, body, V(7.0, 8.0, 6.5)))
    add('fbarriga', lambda p: sd_ell(p, body + V(0, -1, 3.2), V(5.0, 6.0, 4.0)))
    add('fpele', lambda p: sd_ell(p, hd, V(8.0, 7.0, 7.0)))
    for sg in (1, -1):
        add('white' if 'white' in rig.MAT else 'eyeD', lambda p, sg=sg: sd_ell(p, hd + V(sg * 3.6, 1.0, 5.2), V(2.2, 2.6, 1.6)))
        add('eyeD', lambda p, sg=sg: sd_ell(p, hd + V(sg * 3.8, 0.6, 6.4), V(1.2, 1.6, 0.8)))
        for k, (dy, ln) in enumerate(((5, 8), (1.5, 9), (-2, 7))):   # brânquias que acendem
            a = hd + V(sg * 6.5, dy, -1)
            add('fraio' if lit > 0.3 else 'fpele', lambda p, a=a, sg=sg, ln=ln, k=k: sd_capsule(p, a, a + V(sg * ln * 0.8, 2.5 - k * 1.5, -2), 1.6, 0.8))
        add('fpele', lambda p, sg=sg: sd_capsule(p, body + V(sg * 4, -5, 1), body + V(sg * 5, -12, 3), 2.4, 2.0))   # pernas
        add('fbarriga', lambda p, sg=sg: sd_ell(p, body + V(sg * 5, -12.5, 4.5), V(2.4, 1.2, 3.0)))
        add('fpele', lambda p, sg=sg: sd_capsule(p, body + V(sg * 6, 3, 2), body + V(sg * 9, -1, 6), 1.8, 1.4))   # braços
    add('fbarriga', lambda p: sd_box(p, hd + V(0, -2.6, 6.3), (2.0, 0.4, 0.4), 0.2))   # boca
    pts = [body + V(0, -4, -5)]
    for k in range(6): pts.append(pts[-1] + V(1.5 * math.sin(t * 5 + k), -0.6 + 0.6 * k * 0.2, -2.6))
    for k, (a, c) in enumerate(zip(pts, pts[1:])): add('fpele', lambda p, a=a, c=c, k=k: sd_capsule(p, a, c, 3.0 - k * 0.4, 2.6 - k * 0.4))
    add('fraio', lambda p: sd_box(p, pts[-1] + V(0, 2, -1), (0.6, 4.0, 3.0), 0.5))   # nadadeira com raio
    return L, dict(head=hd)
def tardigrado(P):
    """tardígrado (bicho real, ampliado): corpo gordo segmentado, 8 patinhas com garras"""
    t = P.get('t', 0.0); L = []; add = lambda m, f: L.append((m, f))
    for k in range(4):
        add('tardi', lambda p, k=k: sd_ell(p, V(0, 9 + 0.5 * math.sin(t * 3 + k), 12 - k * 7.5), V(8.5 - abs(k - 1.5) * 0.8, 7.5, 5.5)))
    add('tardi', lambda p: sd_ell(p, V(0, 9, 17), V(5.5, 5.0, 4.0)))
    add('eyeD', lambda p: sd_ell(p, V(2.5, 11, 20), V(0.8, 0.8, 0.6))); add('eyeD', lambda p: sd_ell(p, V(-2.5, 11, 20), V(0.8, 0.8, 0.6)))
    add('aco', lambda p: sd_ell(p, V(0, 8, 21), V(1.4, 1.2, 0.8)))
    for k in range(4):
        for sg in (1, -1):
            a = V(sg * 6, 4, 12 - k * 7.5)
            sw = math.sin(t * 6 + k + (sg > 0) * 2) * 1.2
            add('tardi', lambda p, a=a, sg=sg, sw=sw: sd_capsule(p, a, a + V(sg * 2, -4, sw), 2.4, 1.8))
            for c in (-1, 1): add('eyeD', lambda p, a=a + V(sg * 2, -4, sw), c=c: sd_capsule(p, a, a + V(0, -1.4, c * 1.2), 0.4, 0.2))
    return L, dict(head=V(0, 9, 17))
