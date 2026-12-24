"""Remo, o cobaia: branco, barba rala, roupa preta, cabelo emo preto (franja lateral cobrindo um olho)."""
import numpy as np
import rig, rigsm, aliens
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
_m = aliens._m
_m('pele', ['#8a4e44', '#bf8c5c', '#e0a47c', '#fbe2a0'])
_m('preto', ['#160c1c', '#160c1c', '#2e1e36', '#525a6a'])
_m('bota_', ['#160c1c', '#160c1c', '#2e1e36', '#525a6a'])
_m('preto2', ['#160c1c', '#2e1e36', '#2e1e36', '#525a6a'])
_m('cabelo', ['#160c1c', '#160c1c', '#2e1e36', '#1e2e5e'])
_m('barba', ['#4e3046', '#6a4232', '#8a4e44', '#946244'])
def remo(P, watch=False):
    L, J = rig.parts(P); out = []; nsc = 0
    for m, f in L:
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = 'pele'                      # antebraço direito (manga curta)
        if m in ('wool', 'inside', 'cape'): continue
        m = {'robe': 'preto2', 'face': 'pele', 'skin': 'pele', 'leath': 'preto', 'pants': 'preto', 'pe': 'bota_', 'eye': 'eyeD'}.get(m, m)
        out.append((m, f))
    out = [(('pele' if (m == 'preto' and i < 0) else m), f) for i, (m, f) in enumerate(out)]
    hc, Rh, Rch = J['head'], J['Rhd'], J['Rch']
    add = lambda m, f: out.append((m, f))
    # barba rala: casca fina no queixo e na mandíbula
    add('barba', lambda p, c=hc + Rh @ V(0, -4.2, 2.6): np.maximum(sd_ell(p, c, V(5.6, 3.6, 5.0), Rh), -sd_ell(p, c + Rh @ V(0, 1.2, -1.0), V(5.0, 3.6, 4.6), Rh)))
    add('barba', lambda p, c=hc + Rh @ V(0, -2.6, 6.2): sd_box(p, c, (2.2, 0.5, 0.4), 0.2, Rh))   # bigode ralo
    # cabelo emo: topo liso, nuca repicada, franja diagonal longa cobrindo o olho direito
    add('cabelo', lambda p, c=hc + Rh @ V(0, 3.4, -1.2): sd_ell(p, c, V(7.0, 5.8, 7.2), Rh))
    add('cabelo', lambda p, c=hc + Rh @ V(0, -1.0, -4.6): sd_ell(p, c, V(6.4, 5.4, 3.6), Rh))
    for (x, y) in ((-4.5, -5.5), (-1.5, -6.5), (1.5, -6.5), (4.5, -5.5)):   # pontas da nuca
        add('cabelo', lambda p, c=hc + Rh @ V(x, y, -5.0): sd_ell(p, c, V(1.4, 2.4, 1.4), Rh))
    for (x, z) in ((-3.5, 1.0), (0.5, -1.0), (4.0, 0.5), (-1.0, -4.0), (3.0, -4.0)):   # topo espetado
        add('cabelo', lambda p, c=hc + Rh @ V(x, 8.4, z): sd_ell(p, c, V(2.0, 1.8, 2.0), Rh))
    add('cabelo', lambda p, c=hc + Rh @ V(-1.2, 3.6, 5.8), R_=Rh @ rotz(-0.35): sd_ell(p, c, V(5.6, 1.8, 1.6), R_))   # raiz da franja
    add('cabelo', lambda p, c=hc + Rh @ V(-3.0, 0.6, 6.4), R_=Rh @ rotz(-0.95): sd_ell(p, c, V(4.2, 1.5, 1.2), R_))   # franja sobre o olho
    add('cabelo', lambda p, c=hc + Rh @ V(-5.2, -1.8, 5.0): sd_ell(p, c, V(1.4, 2.6, 1.2), Rh))   # ponta
    if watch: out += aliens.watch_parts(J)
    return out, J
def remo_w(P): return remo(P, True)
