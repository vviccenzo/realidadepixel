"""Peças comuns dos episódios 2D novos (tiradas do bruxo): articulações corrigidas, quadros-chave,
escurecer, painéis, barras, ícones do placar e o Remo que aponta."""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
from novo import K
P = E.P; pose_for = E.pose_for
JOFF = 15   # as articulações do rig vêm ~15 px acima do desenho (calibrado com marcador nos olhos e na mão)

def J(inf, k):
    x, y = inf[k]; return (x, y + JOFF)

def seg(u, keys):
    """valor por quadros-chave com ease entre eles (12 fps, como a animação)"""
    u = math.floor(u * 12) / 12
    if u <= keys[0][0]: return keys[0][1]
    for (a, va), (b, vb) in zip(keys, keys[1:]):
        if u < b: return lerp(va, vb, ease((u - a) / (b - a)))
    return keys[-1][1]

def darken(img, mask=None, f=0.28):
    d = (img.astype(np.float32) * f).astype(np.uint8)
    if mask is None: img[:] = d
    else: img[~mask] = d[~mask]

def panel(img, s, x, y, col, sc=2):
    w = tw(s, sc) + 10; h = 7 * sc + 6
    rect(img, x - 1, y - 1, w + 2, h + 2, K['white']); rect(img, x, y, w, h, K['ink'])
    draw_text(img, s, x + 5, y + 3, col, sc)
    return (x - 1, y - 1, x + w + 1, y + h + 1)

def hbar(img, x, y, w, col, lbl):
    rect(img, x - 1, y - 1, w + 2, 12, K['ink']); rect(img, x, y, max(1, int(w)), 10, col)
    draw_text(img, lbl, x, y + 14, K['white'], 2)
    return (x - 1, y - 1, x + max(1, int(w)) + 1, y + 30)

def icon_ok(img, x, y, col):
    line(img, x - 5, y, x - 1, y + 4, col, 3); line(img, x - 1, y + 4, x + 6, y - 5, col, 3)

def icon_x(img, x, y, col):
    line(img, x - 5, y - 5, x + 5, y + 5, col, 3); line(img, x + 5, y - 5, x - 5, y + 5, col, 3)

def icon_meio(img, x, y, col):
    rect(img, x - 6, y - 1, 13, 3, col)

POINT = P(armL=(1.6, 0.15, 0.15), armR=(0.3, 0.3, 0.6), chest=(0.08, 0.15, 0), head=(0.0, 0.15, 0))

def react(u, t, beats, hold=1.1):
    """o Remo olha e aponta pra cada número novo (antecipa, aponta, segura e volta)"""
    base = pose_for('look', u, t)
    for b in beats:
        k = u - b
        if -0.2 < k < hold + 0.4:
            return E.keyp([(-0.2, base), (0.0, mixp(base, POINT, 0.3)), (0.2, POINT), (hold, POINT), (hold + 0.4, base)], k)
    return base
