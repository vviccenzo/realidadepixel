"""Arte do primeiro vídeo do planeta do tempo: traje, satélite, relógio, celular e relógio atômico."""
from comum import *
import comum as C, aliens, rig
from rig import V, sd_box, sd_ell, sd_capsule, frame_from
aliens._m('trajeb', ['#8e98a8', '#d4dce6', '#efe6cf', '#fff8e7'])
aliens._m('trajeb2', ['#525a6a', '#8e98a8', '#d4dce6', '#efe6cf'])
aliens._m('viseira', ['#6a4232', '#a8403e', '#e07a44', '#fbe2a0'])
aliens._m('faixa', ['#8a4e44', '#a8403e', '#e07a44', '#fbe2a0'])
def _suit(P, helmet):
    out, J_ = remo(P)
    out = [({'preto2': 'trajeb', 'preto': 'trajeb2'}.get(m, m), f) for m, f in out]
    ex = [('trajeb', lambda p, a=J_['elR'], b=J_['wrR']: sd_capsule(p, a, b, 3.6, 3.2))]   # manga do antebraço direito
    sh, el = J_['shL'], J_['elL']
    ex.append(('faixa', lambda p, a=sh + (el - sh) * 0.4, b=sh + (el - sh) * 0.6: sd_capsule(p, a, b, 4.5, 4.3)))
    for s in 'LR':   # luvas
        d = J_['d2' + s]; Rh = frame_from(d, up=J_['Rch'] @ V(0, 0, 1))
        ex.append(('trajeb2', lambda p, c=J_['wr' + s] + d * 3.4, Rh=Rh: sd_box(p, c, (2.5, 3.6, 1.6), 1.1, Rh)))
    ex.append(('trajeb2', lambda p, c=J_['chest'] + J_['Rch'] @ V(0, 0, -7.0): sd_box(p, c, (9.0, 9.0, 3.0), 2.0, J_['Rch'])))   # mochila
    if helmet:
        hc, Rh = J_['head'], J_['Rhd']
        out = [(m, f) for m, f in out if m not in ('cabelo', 'barba')]
        ex.append(('trajeb', lambda p, c=hc + Rh @ V(0, 1.0, 0): np.maximum(sd_ell(p, c, V(10.5, 11.0, 10.5), Rh), -sd_ell(p, c + Rh @ V(0, 0, 8.0), V(7.0, 6.0, 5.0), Rh))))
        ex.append(('viseira', lambda p, c=hc + Rh @ V(0, 1.0, 4.2): sd_ell(p, c, V(7.4, 6.4, 5.6), Rh)))
        ex.append(('trajeb2', lambda p, c=hc + Rh @ V(0, -9.0, 0): sd_ell(p, c, V(9.5, 2.5, 9.0), Rh)))   # gola
    return out + ex, J_

def astronauta(P): return _suit(P, True)
def astro_sem(P): return _suit(P, False)

def satellite(img, x, y, t):
    rect(img, x - 20, y - 4, 14, 8, K['b2']); rect(img, x + 7, y - 4, 14, 8, K['b2'])
    for k in range(3): rect(img, x - 20 + k * 5, y - 4, 1, 8, K['b0']); rect(img, x + 7 + k * 5, y - 4, 1, 8, K['b0'])
    rect(img, x - 7, y - 6, 14, 12, K['ink']); rect(img, x - 6, y - 5, 12, 10, K['f2']); rect(img, x - 6, y - 5, 12, 2, K['white'])
    if int(t * 3) % 2: rect(img, x - 1, y - 9, 2, 3, K['f0'])
    return (x - 21, y - 10, x + 22, y + 7)

def clock(img, cx, cy, r, a, col, lbl=None, acc=None):
    disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['white'])
    for k in range(12): b = k * math.tau / 12; rect(img, cx + math.cos(b) * (r - 3), cy + math.sin(b) * (r - 3), 1, 1, K['ink'])
    line(img, cx, cy, cx + math.cos(a - math.pi / 2) * (r - 3), cy + math.sin(a - math.pi / 2) * (r - 3), col, 2); disc(img, cx, cy, 2, K['ink'])
    if lbl: draw_text(img, lbl, cx - tw(lbl, 2) // 2, cy + r + 4, acc if acc is not None else K['white'], 2)
    return (int(cx - max(r + 2, tw(lbl or '', 2) / 2 + 1)), int(cy - r - 2), int(cx + max(r + 2, tw(lbl or '', 2) / 2 + 1)), int(cy + r + (20 if lbl else 2)))

def phone_map(img, x, y, t, drift, acc):
    """celular com mapa; o alfinete escorrega pra longe"""
    w, h = 64, 100
    rect(img, x - 2, y - 2, w + 4, h + 4, K['ink']); rect(img, x, y, w, h, K['st0']); rect(img, x + 3, y + 6, w - 6, h - 14, K['grn'])
    for k in range(5): rect(img, x + 3, y + 14 + k * 16, w - 6, 3, K['st2'])
    for k in range(3): rect(img, x + 12 + k * 18, y + 6, 3, h - 14, K['st2'])
    px_, py = x + 20, y + 60
    disc(img, px_, py, 3, K['b2'], K['ink'])   # você está aqui
    tx = px_ + drift * 34; ty = py - drift * 40
    for k in range(0, int(math.hypot(tx - px_, ty - py)), 4):
        a = k / max(1, math.hypot(tx - px_, ty - py)); rect(img, lerp(px_, tx, a), lerp(py, ty, a), 2, 1, K['f0'])
    disc(img, tx, ty - 6, 5, K['f0'], K['ink']); line(img, tx, ty - 2, tx, ty + 2, K['f0'], 2); disc(img, tx, ty - 6, 2, K['white'])
    return (x - 3, y - 3, x + w + 3, y + h + 3)

def atomic(img, x, y, t, rate, acc):
    rect(img, x - 1, y - 1, 52, 30, K['ink']); rect(img, x, y, 50, 28, K['st1']); rect(img, x + 2, y + 2, 46, 4, K['st2'])
    on = int(t * rate) % 2
    rect(img, x + 6, y + 10, 14, 12, K['b4'] if on else K['b1']); rect(img, x + 26, y + 12, 18, 3, K['st0']); rect(img, x + 26, y + 18, 12, 3, K['st0'])
    if on: rect(img, x + 4, y + 8, 18, 16, K['b4']) if False else None
    return (x - 2, y - 2, x + 52, y + 30)

