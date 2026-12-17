"""Supersoldado de armadura e recruta (design próprio): construtores sobre o rig SDF do escolhido."""
import numpy as np
import rig
rig.MAT['skin']=np.stack([rig.hx(c) for c in ['#46282e','#8a4e44','#bf8c5c','#e0a47c']])
rig.MAT['pants']=np.stack([rig.hx(c) for c in ['#160c1c','#2e1e36','#4e3046','#6e5a7e']])
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from, parts
def _m(name, cols): rig.MAT[name] = np.stack([rig.hx(c) for c in cols]); rig.MID[name] = len(rig.MID)
_m('armo',   ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('bronze', ['#2e1e36', '#525a6a', '#8e98a8', '#d4dce6'])
_m('dark',   ['#160c1c', '#2e1e36', '#4e3046', '#6e5a7e'])
_m('shirt',  ['#46282e', '#a8403e', '#e07a44', '#fbe2a0'])
_m('hairB',  ['#160c1c', '#46282e', '#6a4232', '#946244'])
_m('visor',  ['#e07a44', '#e07a44', '#fbe2a0', '#fff8e7'])

def armored(P):
    J = rig.skeleton(P); L = []
    Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
    add = lambda m, f: L.append((m, f))
    # pernas grossas
    for s in 'LR':
        add('armo', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 7.2, 6.0))
        add('bronze', lambda p, c=J['kn' + s] + Rpel @ V(0, 0, 3.0): sd_ell(p, c, V(4.4, 4.0, 3.6)))
        d = J['an' + s] - J['kn' + s]; Rs = frame_from(d / np.linalg.norm(d), up=Rpel @ V(0, 0, 1))
        hl = float(np.linalg.norm(d)) * 0.5
        add('armo', lambda p, c=J['kn' + s] + d * 0.5, R_=Rs, hl=hl: sd_box(p, c, (5.6, hl, 5.6), 2.4, R_))
        fw = Rpel @ (rotx(-J['ft' + s]) @ V(0, 0, 1)); fw = fw / np.linalg.norm(fw)
        side = np.cross(V(0, 1, 0), fw); side /= max(np.linalg.norm(side), 1e-6)
        Rf = np.stack([side, np.cross(fw, side), fw], 1); an = J['an' + s]
        add('dark', lambda p, c=an + V(0, -2.0, 0) + fw * 0.5, Rf=Rf: sd_box(p, c, (5.0, 3.2, 5.0), 1.6, Rf))
        add('bronze', lambda p, c=an + V(0, -2.6, 0) + fw * 5.8, Rf=Rf: sd_box(p, c, (4.6, 2.4, 3.2), 1.4, Rf))
    # quadril e saiote de placas
    add('dark', lambda p, c=J['pelvis'] + Rpel @ V(0, 1, 0): sd_box(p, c, (13.0, 7.0, 8.0), 3.0, Rpel))
    for sg in (1, -1):
        add('armo', lambda p, c=J['pelvis'] + Rpel @ V(sg * 9.5, -3, 2), R_=Rpel @ rotz(sg * 0.18): sd_box(p, c, (5.0, 6.5, 6.5), 1.6, R_))
    add('armo', lambda p, c=J['pelvis'] + Rpel @ V(0, -3, 7.5): sd_box(p, c, (4.5, 6.0, 1.6), 1.0, Rpel))
    add('bronze', lambda p, c=J['pelvis'] + Rpel @ V(0, 5.0, 0): sd_box(p, c, (14.0, 2.0, 8.8), 1.0, Rpel))
    # tronco largo, peitoral em faixa de bronze, abdômen em placas
    add('armo', lambda p, c=J['chest'] + Rch @ V(0, 1.5, 0): sd_box(p, c, (18.0, 13.5, 11.0), 5.5, Rch))
    for sg in (1, -1):
        add('bronze', lambda p, c=J['chest'] + Rch @ V(sg * 6.0, 5.0, 9.8), R_=Rch @ rotz(sg * 0.5): sd_box(p, c, (6.5, 1.4, 1.4), 0.7, R_))
    for k in range(2):
        add('dark', lambda p, c=J['chest'] + Rch @ V(0, -5.0 - k * 4.5, 10.0): sd_box(p, c, (9.0, 1.8, 1.6), 0.8, Rch))
    # célula de energia fina nas costas + cabo até o capacete
    add('dark', lambda p, c=J['chest'] + Rch @ V(0, 3, -13.0): sd_box(p, c, (8.0, 10.0, 3.2), 1.6, Rch))
    add('dark' if P.get('off') else 'visor', lambda p, c=J['chest'] + Rch @ V(0, 3, -16.1): sd_box(p, c, (5.0, 1.0, 0.5), 0.3, Rch))
    add('dark', lambda p, a=J['chest'] + Rch @ V(5, 12, -11), b=J['head'] + Rhd @ V(4.5, -3, -5): sd_capsule(p, a, b, 1.3, 1.3))
    # braços: ombreira angular (trapézio), braço, manopla de bronze, punho
    for s, sg in (('L', 1), ('R', -1)):
        add('armo', lambda p, a=J['sh' + s], b=J['el' + s]: sd_capsule(p, a, b, 6.2, 5.6))
        add('bronze', lambda p, a=J['el' + s], b=J['wr' + s]: sd_capsule(p, a, b, 5.8, 5.2))
        d = J['d2' + s]; Rh = frame_from(d, up=Rch @ V(0, 0, 1)); wr = J['wr' + s]
        add('dark', lambda p, c=wr + d * 4.0, Rh=Rh: sd_box(p, c, (3.6, 3.8, 2.8), 1.6, Rh))
        th0 = wr + d * 3.0 + Rh @ V(-sg * 1.6, 0, 2.6)
        add('dark', lambda p, a=th0, b=th0 + Rh @ V(-sg * 0.8, 3.0, 1.2): sd_capsule(p, a, b, 1.4, 1.2))
        Rs_ = Rch @ rotz(sg * 0.22)
        add('armo', lambda p, c=J['sh' + s] + Rch @ V(sg * 2.0, 2.0, 0), R_=Rs_: sd_box(p, c, (8.6, 5.6, 9.4), 2.8, R_))
        add('bronze', lambda p, c=J['sh' + s] + Rch @ V(sg * 2.6, -2.6, 0), R_=Rs_: sd_box(p, c, (9.0, 1.1, 9.8), 0.6, R_))
    # gola, capacete com faixa de visor e crista baixa
    add('armo', lambda p, c=J['neck'] + Rch @ V(0, 0.5, 0): sd_ell(p, c, V(9.5, 5.0, 8.5), Rch))
    hc = J['head']
    add('armo', lambda p, c=hc + Rhd @ V(0, 0.2, -0.3): sd_box(p, c, (6.8, 7.8, 7.6), 4.2, Rhd))
    add('dark', lambda p, c=hc + Rhd @ V(0, 0.8, 6.6): sd_box(p, c, (5.6, 1.9, 1.4), 0.8, Rhd))
    add('dark' if P.get('off') else 'visor', lambda p, c=hc + Rhd @ V(0, 0.8, 7.5): sd_box(p, c, (4.8, 0.9, 0.8), 0.4, Rhd))
    add('bronze', lambda p, c=hc + Rhd @ V(0, 7.6, -0.5): sd_box(p, c, (1.2, 1.4, 6.0), 0.8, Rhd))
    add('dark', lambda p, c=hc + Rhd @ V(0, -4.6, 5.8): sd_box(p, c, (3.6, 1.2, 1.4), 0.6, Rhd))   # queixo
    return L, J

def recruit(P):
    """humano comum: camiseta, calça, botas, cabelo curto castanho, sem capa"""
    L, J = parts(P); out = []; nsc = 0
    for m, f in L:
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = 'skin'
        if m in ('wool', 'inside', 'cape'): continue
        m = {'robe': 'shirt', 'face': 'skin', 'leath': 'dark', 'pants': 'pants', 'eye': 'eyeD'}.get(m, m)
        out.append((m, f))
    # antebraço esquerdo de pele também (manga curta)
    out = [('skin' if (m == 'dark' and i > 0 and False) else m, f) for i, (m, f) in enumerate(out)]
    hc = J['head']; Rhd = J['Rhd']
    out.append(('hairB', lambda p, c=hc + Rhd @ V(0, 3.2, -1.2): sd_ell(p, c, V(6.9, 5.6, 7.2), Rhd)))
    out.append(('hairB', lambda p, c=hc + Rhd @ V(0, 5.0, 4.6): sd_ell(p, c, V(6.0, 2.2, 2.4), Rhd)))
    return out, J
