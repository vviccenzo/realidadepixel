"""Remo v2: variantes de design. make(var) devolve um builder(P) -> (lista sdf, J).
Canônico: branco, barba rala, roupa preta, cabelo emo preto com franja no olho direito.
P['expr'] em ('neutro', 'susto', 'derrota')."""
import numpy as np
import rig, aliens
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
_m = aliens._m
_m('pele2', ['#a8604c', '#dc9c7c', '#f4c4a0', '#fde6cc'])          # pele clara
_m('roupa', ['#0e0814', '#160c1c', '#2a2234', '#565c74'])          # preto com luz cinza-azulada
_m('roupa2', ['#0e0814', '#1e1626', '#342c40', '#5a5e74'])         # preto um tom acima (mangas/capuz)
_m('cab', ['#0a0610', '#120a18', '#1a1424', '#2c3048'])            # cabelo preto, luz azul (rim)
_m('mecha', ['#1e2e5e', '#2e4a9a', '#4a78d0', '#8ab4f0'])          # mecha azul
_m('barba2', ['#4a2e32', '#6a4038', '#8a5446', '#9a6250'])         # barba 1 tom bem abaixo da pele
_m('olho', ['#0e0814', '#0e0814', '#0e0814', '#fff8e7'])
_m('boca', ['#3a1424', '#5a1e2e', '#5a1e2e', '#7a2e3a'])
_m('sola', ['#8e98a8', '#d4dce6', '#f4f8fc', '#ffffff'])
_m('cordao', ['#8e98a8', '#d4dce6', '#f4f8fc', '#ffffff'])
_m('fone', ['#2a2234', '#4a4e62', '#6e7488', '#9aa2b4'])
_m('laranja', ['#8a2e1e', '#d0502e', '#f07a3a', '#fbb060'])
_m('cracha', ['#c8c0b0', '#ece4d4', '#fbf6ea', '#ffffff'])

def _scaled(f, c, s):
    return lambda p: f((p - c) / s + c) * s

def make(var='A'):
    cfg = dict(A=dict(hs=1.0, spikes=False, hood=False, phones=False, badge=False, streak=False, slim=3.0),
               B=dict(hs=1.22, spikes=True, hood=False, phones=False, badge=False, streak=False, slim=3.5),
               C=dict(hs=1.08, spikes=False, hood=True, phones=True, badge=False, streak=False, slim=2.5),
               D=dict(hs=1.14, spikes=True, hood=False, phones=False, badge=True, streak=True, slim=3.0))[var]
    def build(P):
        J = rig.skeleton(P)
        Rch, Rpel, Rhd = J['Rch'], J['Rpel'], J['Rhd']
        for s, sg in (('L', 1), ('R', -1)):           # ombros mais estreitos (corpo magro)
            d = Rch @ V(-sg * cfg['slim'], 0, 0)
            for k in ('sh', 'el', 'wr'): J[k + s] = J[k + s] + d
        L = []; add = lambda m, f: L.append((m, f))
        top = 'roupa2' if cfg['hood'] else 'roupa'
        # pernas: calça preta justa, tênis preto com sola branca
        for s in 'LR':
            add('roupa', lambda p, a=J['hp' + s], b=J['kn' + s]: sd_capsule(p, a, b, 4.3, 3.6))
            add('roupa', lambda p, a=J['kn' + s], b=J['an' + s]: sd_capsule(p, a, b, 3.6, 3.0))
            fw = Rpel @ (rotx(-J['ft' + s]) @ V(0, 0, 1)); fw = fw / np.linalg.norm(fw)
            side = np.cross(V(0, 1, 0), fw); side = side / max(np.linalg.norm(side), 1e-6)
            Rf = np.stack([side, np.cross(fw, side), fw], 1); an = J['an' + s]
            add('roupa2', lambda p, c=an + V(0, -1.6, 0) + fw * 2.4, Rf=Rf: sd_box(p, c, (3.0, 1.9, 5.2), 1.4, Rf))
            add('sola', lambda p, c=an + V(0, -3.6, 0) + fw * 2.6, Rf=Rf: sd_box(p, c, (3.2, 0.7, 5.6), 0.5, Rf))
        # quadril e tronco esguios (sem saia), cinto fino
        add('roupa', lambda p, c=J['pelvis'] + Rpel @ V(0, 0.5, 0): sd_box(p, c, (9.6, 5.6, 5.6), 2.6, Rpel))
        add(top, lambda p, c=J['chest'] + Rch @ V(0, -6, 0): sd_box(p, c, (9.8, 6.0, 5.6), 3.0, Rch))   # cintura
        add(top, lambda p, c=J['chest'] + Rch @ V(0, 2.5, 0): sd_box(p, c, (11.2, 7.5, 6.2), 4.0, Rch))  # peito
        if not cfg['hood']:
            add('roupa2', lambda p, c=J['pelvis'] + Rpel @ V(0, 4.8, 0): sd_box(p, c, (10.0, 1.0, 6.0), 0.6, Rpel))
            add('fone' , lambda p, c=J['pelvis'] + Rpel @ V(0, 4.8, 6.0): sd_box(p, c, (1.6, 1.0, 0.5), 0.3, Rpel))
        add('pele2', lambda p, a=J['neck'] + Rch @ V(0, -3, 0), b=J['neck'] + Rch @ V(0, 3, 0.5): sd_capsule(p, a, b, 3.4, 3.2))
        # braços: manga curta (camiseta) ou longa (moletom)
        for s, sg in (('L', 1), ('R', -1)):
            sh, el, wr = J['sh' + s], J['el' + s], J['wr' + s]
            add(top, lambda p, a=sh + Rch @ V(-sg * 0.8, -0.8, 0), b=sh + (el - sh) * 0.2: sd_capsule(p, a, b, 3.9, 3.8))
            if cfg['hood']:
                add(top, lambda p, a=sh, b=el: sd_capsule(p, a, b, 3.8, 3.4))
                add(top, lambda p, a=el, b=wr: sd_capsule(p, a, b, 3.4, 3.0))
            else:
                mid = sh + (el - sh) * 0.55
                add(top, lambda p, a=sh, b=mid: sd_capsule(p, a, b, 3.9, 3.7))
                add('pele2', lambda p, a=mid, b=el: sd_capsule(p, a, b, 2.9, 2.7))
                add('pele2', lambda p, a=el, b=wr: sd_capsule(p, a, b, 2.7, 2.3))
            d = J['d2' + s]; Rh = frame_from(d, up=Rch @ V(0, 0, 1)); palm = wr + d * 3.0
            add('pele2', lambda p, c=palm, Rh=Rh: sd_box(p, c, (2.0, 2.6, 1.2), 0.9, Rh))
            add('pele2', lambda p, c=palm + d * 3.4, Rh=Rh: sd_box(p, c, (1.8, 1.7, 1.1), 0.8, Rh))
            th0 = palm + Rh @ V(-sg * 1.0, -0.5, 1.5)
            add('pele2', lambda p, a=th0, b=th0 + Rh @ V(-sg * 0.6, 2.6, 1.3): sd_capsule(p, a, b, 0.9, 0.75))
        if cfg['hood']:   # capuz abaixado: rolo atrás do pescoço + cordões brancos
            def hoodroll(p, c=J['neck'] + Rch @ V(0, -1.0, -3.0), R=Rch):
                o = sd_ell(p, c, V(9.5, 4.2, 6.8), R); i = sd_ell(p, c + R @ V(0, 1.2, 2.2), V(6.4, 4.0, 5.0), R)
                return np.maximum(o, -i)
            add(top, hoodroll)
            for sg in (1, -1):
                add('cordao', lambda p, a=J['neck'] + Rch @ V(sg * 2.6, -3.5, 4.8), b=J['chest'] + Rch @ V(sg * 3.0, -1.0, 6.6): sd_capsule(p, a, b, 0.75, 0.7))
            add('roupa', lambda p, c=J['chest'] + Rch @ V(0, -6.5, 5.4): sd_box(p, c, (6.0, 2.6, 0.6), 0.6, Rch))   # bolso canguru
        if cfg['phones']:  # fone apoiado no pescoço
            arc = lambda p, c=J['neck'] + Rch @ V(0, -2.0, 0.6), R=Rch: np.maximum(np.abs(sd_ell(p, c, V(6.8, 4.0, 6.6), R)) - 0.7, (p - c) @ (R @ V(0, 0, 1)) - 1.0)
            add('fone', arc)
            for sg in (1, -1):
                add('laranja', lambda p, c=J['neck'] + Rch @ V(sg * 6.4, -3.4, 2.4): sd_ell(p, c, V(1.6, 2.8, 2.8), Rch))
        if cfg['badge']:   # crachá de cobaia num cordão laranja
            for sg in (1, -1):
                add('laranja', lambda p, a=J['neck'] + Rch @ V(sg * 3.4, -2.6, 3.2), b=J['chest'] + Rch @ V(sg * 1.0, -1.5, 6.9): sd_capsule(p, a, b, 0.7, 0.7))
            add('laranja', lambda p, c=J['chest'] + Rch @ V(0, -4.2, 7.0): sd_box(p, c, (3.4, 3.8, 0.5), 0.5, Rch))
            add('cracha', lambda p, c=J['chest'] + Rch @ V(0, -4.6, 7.5): sd_box(p, c, (2.4, 2.3, 0.3), 0.2, Rch))
        if P.get('watch'): L.extend(aliens.watch_parts(J))
        # ---------- cabeça (escalável) ----------
        hc = J['head']; H = []; h = lambda m, f: H.append((m, f)); R = Rhd
        ex = P.get('expr', 'neutro')
        h('pele2', lambda p, c=hc + R @ V(0, -0.4, 0): sd_ell(p, c, V(6.0, 7.6, 6.8), R))
        h('pele2', lambda p, c=hc + R @ V(0, -0.8, 6.6): sd_ell(p, c, V(1.2, 1.8, 1.4), R))   # nariz
        for sg in (1, -1): h('pele2', lambda p, c=hc + R @ V(sg * 6.0, 0, 0.5): sd_ell(p, c, V(1.0, 1.8, 1.2), R))   # orelhas
        # barba rala: casca no queixo e mandíbula, tom escuro bem visível
        def beard(p, c=hc + R @ V(0, -3.6, 1.6)):
            o = sd_ell(p, c + R @ V(0, -0.8, 0), V(6.15, 3.6, 5.9), R); i = sd_ell(p, c + R @ V(0, 1.2, -0.6), V(6.3, 4.0, 5.6), R)
            mouth = sd_ell(p, hc + R @ V(0, -3.0, 6.6), V(2.6, 1.0, 2.0), R)
            return np.maximum(np.maximum(o, -i), -mouth)
        h('barba2', beard)
        h('barba2', lambda p, c=hc + R @ V(0, -2.2, 6.2): sd_box(p, c, (2.0, 0.4, 0.5), 0.2, R))   # bigode ralo
        # olho visível (esquerdo do personagem, x>0) + sobrancelha + boca por expressão
        eyeh = {'neutro': 1.0, 'susto': 1.5, 'derrota': 0.55}[ex]
        h('olho', lambda p, c=hc + R @ V(2.4, 1.2, 6.0): sd_ell(p, c, V(1.15, eyeh, 0.8), R))
        brow = {'neutro': (2.9, 0.0), 'susto': (4.0, 0.25), 'derrota': (2.7, -0.45)}[ex]
        h('cab', lambda p, c=hc + R @ V(2.6, brow[0], 6.0), R_=R @ rotz(brow[1]): sd_box(p, c, (2.0, 0.45, 0.6), 0.3, R_))
        if ex == 'susto':
            h('boca', lambda p, c=hc + R @ V(0.4, -3.4, 6.4): sd_ell(p, c, V(1.4, 1.6, 0.9), R))
        elif ex == 'derrota':
            h('boca', lambda p, c=hc + R @ V(0.4, -3.6, 6.4), R_=R @ rotz(0.0): sd_box(p, c, (1.8, 0.35, 0.6), 0.2, R_))
            for sg in (1, -1): h('boca', lambda p, c=hc + R @ V(0.4 + sg * 1.9, -4.0, 6.2): sd_ell(p, c, V(0.6, 0.5, 0.6), R))
        else:
            h('boca', lambda p, c=hc + R @ V(0.6, -3.4, 6.4), R_=R @ rotz(-0.12): sd_box(p, c, (1.5, 0.3, 0.6), 0.2, R_))
        # cabelo: calota, nuca repicada, franja em mechas finas sobre o olho direito
        h('cab', lambda p, c=hc + R @ V(0, 3.0, -1.0): sd_ell(p, c, V(6.9, 5.6, 7.1), R))
        h('cab', lambda p, c=hc + R @ V(0, -0.6, -4.2): sd_ell(p, c, V(6.4, 5.6, 3.6), R))
        for sg in (1, -1): h('cab', lambda p, c=hc + R @ V(sg * 5.6, 0.6, 1.0): sd_ell(p, c, V(1.6, 4.2, 3.6), R))   # costeletas/lados
        if cfg['spikes']:   # pontas longas e afiadas na nuca e no topo
            for (x, y, z, ang, ln) in ((-4.5, -4.0, -5.0, 0.35, 6.0), (-1.5, -5.0, -5.5, 0.1, 7.0), (1.8, -5.0, -5.5, -0.1, 7.0), (4.6, -4.0, -5.0, -0.35, 6.0)):
                a = hc + R @ V(x, y + 3, z); b = hc + R @ V(x + ang * ln, y - ln * 0.6, z - 1.5)
                h('cab', lambda p, a=a, b=b: sd_capsule(p, a, b, 1.9, 0.25))
            for (x, z, dx, dz) in ((-3.0, 1.0, -2.5, 3.0), (0.5, -0.5, 0.5, 1.5), (3.6, 0.5, 2.8, 2.0), (-1.5, -4.0, -1.5, -3.5), (2.5, -4.0, 2.0, -3.0)):
                a = hc + R @ V(x, 6.8, z); b = hc + R @ V(x + dx, 11.4, z + dz)
                h('cab', lambda p, a=a, b=b: sd_capsule(p, a, b, 2.2, 0.3))
        else:
            for (x, y) in ((-4.4, -5.0), (-1.5, -6.0), (1.5, -6.0), (4.4, -5.0)):
                h('cab', lambda p, c=hc + R @ V(x, y, -4.6): sd_ell(p, c, V(1.3, 2.4, 1.3), R))
            for (x, z) in ((-3.5, 1.0), (0.5, -1.0), (4.0, 0.5), (-1.0, -4.0), (3.0, -4.0)):
                h('cab', lambda p, c=hc + R @ V(x, 8.0, z): sd_ell(p, c, V(1.9, 1.6, 1.9), R))
        h('cab', lambda p, c=hc + R @ V(0.5, 5.2, 5.0), R_=R @ rotz(-0.2): sd_ell(p, c, V(6.4, 2.0, 2.6), R_))     # raiz da franja
        # mechas finas: 3 fitas descendo em diagonal sobre o olho direito (x<0)
        strands = ((1.2, 5.0, 6.4, -0.75, 6.4, 0.9), (-1.4, 4.4, 6.8, -0.55, 8.2, 0.85), (-3.6, 3.6, 6.4, -0.3, 8.6, 0.75))
        for k, (x, y, z, ang, ln, w) in enumerate(strands):
            a = hc + R @ V(x, y, z); b = hc + R @ V(x - np.sin(-ang) * ln * 0.5 - 1.5, y - ln, z - 0.4 - 0.2 * k)
            m = 'mecha' if (cfg['streak'] and k == 1) else 'cab'
            h(m, lambda p, a=a, b=b, w=w: sd_capsule(p, a, b, w + 0.4, 0.2))
        L.extend((m, _scaled(f, J['neck'] + R @ V(0, 2.5, 0), cfg['hs'])) if cfg['hs'] != 1.0 else (m, f) for m, f in H)
        return L, J
    build.__name__ = f"remo_{var}"   # nome único: o cache de sprites usa build.__name__
    return build

HAIR = [tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in ('#0a0610', '#120a18', '#1a1424', '#2c3048')]
CLOTH = [tuple(int(c[i:i+2], 16) for i in (1, 3, 5)) for c in ('#0e0814', '#160c1c', '#2a2234', '#565c74', '#1e1626', '#342c40', '#5a5e74')]
def rim(img, hair='#5a7ad0', cloth='#3e4a74', width=1):
    """luz de recorte: borda do lado da luz (cima/esquerda) do cabelo e da roupa ganha um tom frio claro.
    Mantém o Remo legível em fundos escuros."""
    out = img.copy(); a = img[..., 3] > 0
    def isin(cols):
        m = np.zeros(a.shape, bool)
        for c in cols: m |= (img[..., 0] == c[0]) & (img[..., 1] == c[1]) & (img[..., 2] == c[2])
        return m & a
    edge = np.zeros(a.shape, bool)
    for dy, dx in ((1, 0), (0, 1), (1, 1)):
        nb = np.roll(np.roll(a, dy, 0), dx, 1); edge |= a & ~nb
    hm, cm = isin(HAIR), isin(CLOTH)
    for m, col in ((hm, hair), (cm, cloth)):
        c = tuple(int(col[i:i+2], 16) for i in (1, 3, 5)); sel = m & edge
        out[sel, 0], out[sel, 1], out[sel, 2] = c
    return out


# ---- CANÔNICO (aprovado pelo usuário em 2026-12-16): variante D ----
# cabeça +14%, pontas no topo/nuca, mecha azul na franja, crachá laranja de cobaia.
CANON = 'D'
def remo_canon():
    """Builder do Remo oficial. Sempre aplicar rim(img) no sprite final em fundos escuros."""
    return make(CANON)
