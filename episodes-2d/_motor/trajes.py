"""Trajes de verdade para o Remo: peças 3D (SDF) presas ao esqueleto. traje('nome', {troca de material}, capa('mat'), cinto('mat'), ...)
Cada peça é uma função (J, P) -> [(material, sdf), ...]. Medidas: tronco 25 x 21 x 14, cabeça 13 x 16 x 14, perna ~48."""
import math
import numpy as np
import rig
from rig import V, sd_box, sd_ell, sd_capsule, rotx, roty, rotz, frame_from
from remo import remo
import aliens
aliens._m('couro_', ['#3c2018', '#6c3c24', '#9c6038', '#d09860']); aliens._m('ferro_', ['#30384c', '#66748c', '#a8b6c8', '#f0f6fc']); aliens._m('ouro_m', ['#7c4c10', '#c08820', '#f0c848', '#fff4b8']); aliens._m('breu', ['#0c0814', '#1c1428', '#302640', '#584c70']); aliens._m('cinza_', ['#201c2c', '#3c3850', '#5c5878', '#8c88a8']); aliens._m('branco_', ['#8890a8', '#c4ccdc', '#f0f2f8', '#ffffff'])
[aliens._m(n, c.split()) for n, c in dict(azul='#1c2c68 #3050a4 #5080d8 #90b8f4', celeste='#3c7ca8 #64b0dc #9cd8f4 #dcf4ff', verde='#184c34 #2c8050 #54b46c #a0e09c', limao='#4c7c1c #80b430 #b4dc58 #e4f8a0', vermelho='#641424 #a82834 #dc4c48 #f89080', laranja='#94380c #d8641c #f89038 #fcc880', amarelo='#a07010 #dca828 #f8d850 #fff4a8', roxo='#341c60 #5c389c #8c60cc #c4a0f0', rosa_='#8c2c5c #d05c90 #f090b8 #fcd0e0', marrom='#3c241c #6c4430 #9c6c48 #d0a074', vinho='#3c1024 #681c38 #943050 #cc6480', pele_='#a86848 #d89468 #f0b888 #fcdcb8').items()]
def _cx(m, b, off, half, r, R): return (m, lambda p, c=b + R @ V(*off): sd_box(p, c, half, r, R))
def _el(m, b, off, rad, R): return (m, lambda p, c=b + R @ V(*off): sd_ell(p, c, V(*rad), R))
def _cp(m, a, b, r0, r1): return (m, lambda p: sd_capsule(p, a, b, r0, r1))
def _an(m, c, d, r, h):
    """anel fino em volta de um membro"""
    return (m, lambda p: np.maximum(sd_capsule(p, c - d * h, c + d * h, r, r), np.abs((p - c) @ d) - h))
def capa(m, comp=1., larg=1., m2=None):
    def f(J, P):
        R = J['Rch']; c = J['chest'] + R @ V(0, 9, -8); L = []; w = P.get('cape', .15)
        for i in range(5): R1 = R @ rotx(w * (.4 + i * .28)); n = c + R1 @ V(0, -9.5 * comp, 0); q = (12.5 + i * 1.9) * larg; L.append((m2 if m2 and i == 4 else m, lambda p, c=(c + n) / 2, R1=R1, q=q: sd_box(p, c, (q, 5.6 * comp, 1.5), 1.2, R1))); [L.append(_cp(m, c + R1 @ V(s * q * .55, 0, -1.6), n + R1 @ V(s * q * .6, 0, -1.6), 1.3, 1.6)) for s in (-1, 0, 1)]; c = n
        return L
    return f
def faixa(m, no=True, placa=None):
    """faixa na testa (com nó e pontas) e placa de metal"""
    def f(J, P):
        h, R = J['head'], J['Rhd']; L = [(m, lambda p: np.maximum(sd_ell(p, h + R @ V(0, 3.6, -.4), V(8.1, 7., 8.3), R), np.abs((p - h - R @ V(0, 4.2, 0)) @ R[:, 1]) - 1.35))]
        if no: L += [_cp(m, h + R @ V(0, 4, -8), h + R @ V(3, -5 + 2 * math.sin(P.get('cape', .15) * 9), -14), 1.4, 1.8), _cp(m, h + R @ V(0, 4, -8), h + R @ V(-3, -3, -15), 1.4, 1.8), _el(m, h, (0, 4, -8.4), (2.2, 2.2, 1.6), R)]
        if placa: L += [_cx(placa, h, (0, 4.3, 7.6), (4.4, 2., .9), .5, R)] + [_el('breu', h, (s * 3.4, 4.3, 8.4), (.55, .55, .5), R) for s in (-1, 1)]
        return L
    return f
def cinto(m, fiv='ouro_m', bolsas=0, larg=1.9):
    def f(J, P):
        c, R = J['pelvis'], J['Rpel']; L = [_cx(m, c, (0, 5, 0), (13.2, larg, 8.4), 1.2, R), _cx(fiv, c, (0, 5, 8.6), (3., 2.4, .8), .5, R), _cx('breu', c, (0, 5, 9.3), (1.5, 1.1, .4), .2, R)]
        for k in range(bolsas): x = (-9, 9, -4, 4)[k % 4]; L += [_cx(m, c, (x, 1.6, 8.6), (2.6, 3.4, 1.8), .8, R), _cx(fiv, c, (x, 2.4, 10.4), (.8, .8, .4), .2, R)]
        return L
    return f
def correias(m, fiv='ferro_', xis=True, perna=False):
    """correias no peito (em X ou suspensório) e nas coxas"""
    def f(J, P):
        c, R = J['chest'], J['Rch']; L = []
        for s in (-1, 1):
            a, b = (s * 9, 10, 7.4), ((-s if xis else s) * 9, -10, 7.4); L += [_cp(m, c + R @ V(*a), c + R @ V(*b), 1.2, 1.2), _cp(m, c + R @ V(s * 9, 10, -7), c + R @ V((-s if xis else s) * 9, -10, -7), 1.2, 1.2), _cp(m, c + R @ V(s * 9, 10, 7), c + R @ V(s * 9, 11.4, -6), 1.2, 1.2)]
            if perna: a, b = J['hp' + 'RL'[s > 0]], J['kn' + 'RL'[s > 0]]; d = (b - a) / 24.5; L += [_an(m, a + d * q, d, 5.5, 1.) for q in (10, 18)] + [_cp(m, c + R @ V(s * 11, -10, 5), a + d * 9 + V(0, 0, 4), 1.1, 1.1)]
        return L + [_cx(fiv, c, (0, 0, 8.4), (2., 2., .6), .4, R)]
    return f
def ombreiras(m, borda=None, r=6.2):
    def f(J, P):
        R = J['Rch']; L = []
        for s, k in ((1, 'L'), (-1, 'R')): L.append((m, lambda p, c=J['sh' + k] + R @ V(s * 1., 2.2, 0): np.maximum(sd_ell(p, c, V(r, r * .86, r * 1.06), R), -((p - c) @ R[:, 1]) - 1.6))); borda and L.append((borda, lambda p, c=J['sh' + k] + R @ V(s * 1., 1.2, 0): np.maximum(sd_ell(p, c, V(r + .7, r * .9, r * 1.14), R), np.abs((p - c) @ R[:, 1]) - .9)))
        return L
    return f
def luvas(m, punho=None, longa=.45):
    def f(J, P):
        L = []
        for k in 'LR': d = J['d2' + k]; w = J['wr' + k]; Rh = frame_from(d, up=J['Rch'] @ V(0, 0, 1)); L += [('_lv' if 0 else m, lambda p, c=w + d * 3., Rh=Rh: sd_box(p, c, (2.6, 3.1, 1.7), 1., Rh)), (m, lambda p, c=w + d * 6.5, Rh=Rh: sd_box(p, c, (2.4, 2.1, 1.6), .9, Rh)), _cp(m, w - d * 12 * longa, w + d * 1, 3.6, 3.4)]; punho and L.append(_an(punho, w - d * 12 * longa, d, 4.3, 1.1))
        return L
    return f
def botas(m, borda=None, alta=.55):
    def f(J, P):
        L = []
        for k in 'LR': a, b = J['kn' + k], J['an' + k]; d = b - a; L += [_cp(m, a + d * (1 - alta), b, 4.6, 4.1)]; borda and L.append(_an(borda, a + d * (1 - alta), d / 23., 5.2, 1.2)); L += [_cp('breu', a + d * q + V(0, 0, 3.6), a + d * q + V(.1, 0, 3.7), 1., 1.) for q in ((.62, .76, .9) if alta > .4 else ())]
        return L
    f.mat = m; return f
def saiote(m, comp=11, aberto=True, m2=None):
    """aba de casaco / kimono abaixo do cinto, que acompanha as pernas"""
    def f(J, P):
        c, R = J['pelvis'], J['Rpel']; L = []
        for s, k in ((1, 'L'), (-1, 'R')): a, b = J['hp' + k], J['kn' + k]; d = (b - a) / 24.5; X = np.cross(d, V(0, 0, 1)); Rf = frame_from(-d, up=R @ V(0, 0, 1)); L.append((m, lambda p, c=a + d * comp * .5 + V(0, 2, 0), Rf=Rf: sd_box(p, c, (7.2, comp * .62, 7.4), 2.6, Rf))); m2 and L.append((m2, lambda p, c=a + d * comp * 1.04 + V(0, 2, 0), Rf=Rf: sd_box(p, c, (7.6, 1.3, 7.8), 1., Rf)))
        return L
    return f
def gola(m, alta=False): return lambda J, P: [(m, lambda p, c=J['neck'] + J['Rch'] @ V(0, -2.6 + .9 * alta, -.4): sd_ell(p, c, V(8.4, 3.2 + .9 * alta, 7.8), J['Rch']))]
def lapela(m):
    """gola em V cruzada (kimono, colete)"""
    return lambda J, P: [_cp(m, J['chest'] + J['Rch'] @ V(s * 6.4, 11, 6.2), J['chest'] + J['Rch'] @ V(-s * 2.6 * (s > 0), -8, 8.), 1.7, 1.5) for s in (-1, 1)]
def cachecol(m): return lambda J, P: [(m, lambda p, c=J['neck'] + J['Rhd'] @ V(0, 1, .6): sd_ell(p, c, V(8.8, 4.6, 8.2), J['Rhd'])), _cp(m, J['neck'] + J['Rch'] @ V(-4, 0, -6), J['neck'] + J['Rch'] @ V(-9, -8 + 6 * P.get('cape', .15), -18), 2.6, 3.2)]
def emblema(m, forma='circulo', y=3, s=1.):
    def f(J, P):
        c, R = J['chest'], J['Rch']; return [_el(m, c, (0, y, 8), (4.4 * s, 4.4 * s, 1.1), R)] if forma in ('circulo', 'círculo') else [_cx(m, c, (0, y, 7.6), (4.4 * s, 1.4, 1.1), .6, R), _cx(m, c, (0, y - 1, 7.6), (1.4, 4.6 * s, 1.1), .6, R)]
    return f
def listra(m, y=0, h=1.4): return lambda J, P: [_cx(m, J['chest'], (0, y, 0), (13., h, 7.6), 1.2, J['Rch'])]
def placa_peito(m, borda='ouro_m'): return lambda J, P: [_el(m, J['chest'], (s * 5.4, 4.4, 5.), (6.4, 6., 4.6), J['Rch']) for s in (-1, 1)] + [_cx(m, J['chest'], (0, -5.5, 5), (7.5, 4, 3.2), 1.6, J['Rch']), _cx(borda, J['chest'], (0, -1.6, 7.9), (10., .8, .9), .4, J['Rch']), _el(borda, J['chest'], (0, 6, 9.2), (1.8, 1.8, 1.2), J['Rch'])]
def cabelo(m, estilo='espeto'):
    """troca o cabelo do Remo: espeto (pontas para cima), tras (jogado), longo, careca, topete"""
    def f(J, P):
        h, R = J['head'], J['Rhd']; L = [] if estilo == 'careca' else [_el(m, h, (0, 3.6, -1.4), (7.3, 5.9, 7.4), R), _el(m, h, (0, -.6, -4.8), (6.6, 5.6, 3.6), R)]; q = lambda a, b, r0, r1: L.append(_cp(m, h + R @ V(*a), h + R @ V(*b), r0, r1))
        if estilo == 'espeto': [q((x * .5, 5, z * .5), (x, y, z), 3.4, .5) for x, y, z in ((0, 18, -2), (6, 16, 0), (-6, 16, 0), (10, 11, -3), (-10, 11, -3), (4, 13, 6), (-4, 13, 6), (0, 15, -8), (8, 8, -10), (-8, 8, -10))]; [q((x * .8, 6, 5), (x * 1.3, 1.5, 7.8), 2., .6) for x in (-4, 0, 4)]
        elif estilo == 'saiyajin': [q((x * .45, 5, z * .5), (x, y, z), 4., .4) for x, y, z in ((0, 26, -4), (7, 22, -2), (-7, 23, -3), (12, 14, -5), (-12, 15, -5), (3, 19, 4), (-5, 17, 4), (0, 18, -11), (9, 12, -11), (-9, 12, -11))]; [q((x, 7, 5), (x * 1.6, .5, 8), 2.1, .5) for x in (-3.4, 1.)]
        elif estilo == 'tras': [q((x, 5, -2), (x * 1.3, y, z), 3., .5) for x, y, z in ((0, 9, -14), (4, 7, -14), (-4, 7, -14), (6, 2, -13), (-6, 2, -13), (0, 1, -14))]; [q((s * 4, 6.5, 5), (s * 6.8, -5, 5.6), 2., .8) for s in (-1, 1)]
        elif estilo == 'longo': [q((x, 4, -4), (x * 1.2, -17, -7), 3.2, 1.6) for x in (-5, 0, 5)]; [q((s * 4, 6.5, 5), (s * 6.8, -7, 5.4), 2., 1.) for s in (-1, 1)]
        elif estilo == 'topete': [q((x, 6, 3), (x * 1.1, 13, 7), 2.8, 1.4) for x in (-3, 0, 3)]
        return L
    f.cabelo = True; return f
def espada(m='ferro_', cabo='couro_', guarda='ouro_m', costas=True, lamina=30):
    def f(J, P):
        if costas: a = J['chest'] + J['Rch'] @ V(-12, 17, -10); b = J['chest'] + J['Rch'] @ V(9, -14, -10); d = (b - a) / np.linalg.norm(b - a); return [_cp('breu', a, b, 2., 1.6), _cp(cabo, a - d * 10, a, 1.3, 1.3), _cp(guarda, a - V(3, 0, 0), a + V(3, 0, 0), 1.1, 1.1), _cp(guarda, a - d * 11, a - d * 10, 1.6, 1.6)]
        w = J['wrL']; d2 = J['d2L']; Rh = frame_from(d2, up=J['Rch'] @ V(0, 0, 1)); u = Rh[:, 2]; o = w + d2 * 5; return [_cp(cabo, o - u * 5, o + u * 4, 1.3, 1.3), (guarda, lambda p: sd_box(p, o + u * 4.6, (1.6, 3.6, .8), .5, Rh)), (m, lambda p: sd_box(p, o + u * (5 + lamina / 2), (.7, 1.9, lamina / 2), .5, Rh)), _cp(m, o + u * (5 + lamina), o + u * (9 + lamina), 1.3, .2)]
    return f
def mochila_gas(m='ferro_', m2='couro_'):
    """equipamento nas costas e nos quadris: dois tambores compridos, bainha e bocais"""
    def f(J, P):
        c, R = J['pelvis'], J['Rpel']; L = [_cx(m2, c, (0, 6, -9.6), (7, 5, 2.6), 1.2, R), _el(m, c, (0, 6, -12.4), (4.4, 4.4, 2.4), R), _el('breu', c, (0, 6, -14.4), (2., 2., 1.), R)]
        for s in (-1, 1): X = s * 16.4; L += [_cx(m, c, (X, -3, -5), (2.6, 4.2, 14), 1.2, R), _cx('breu', c, (X + s * 2.4, -3, -5), (.5, 2.6, 12), .3, R), _cp(m, c + R @ V(X, 3.6, 7), c + R @ V(X, 3.6, -17), 2.9, 2.9), _cp('ouro_m', c + R @ V(X, 3.6, 8), c + R @ V(X, 3.6, 10), 2., 1.6), _an(m2, c + R @ V(X, 3.6, -4), R[:, 2], 3.6, 1.2), _cp('breu', c + R @ V(s * 7, 6, -10), c + R @ V(X, 4, -14), 1.1, 1.1)]
        return L
    return f
def chapeu(m, fita=None, aba=11, alto=7, bico=False): return lambda J, P: ([(m, lambda p: sd_ell(p, J['head'] + J['Rhd'] @ V(0, 6.4, 0), V(aba, 1.3, aba), J['Rhd'])), (m, lambda p: sd_ell(p, J['head'] + J['Rhd'] @ V(0, 9, 0), V(7.6, alto, 7.8), J['Rhd']))] + ([(fita, lambda p: np.maximum(sd_ell(p, J['head'] + J['Rhd'] @ V(0, 9, 0), V(8.1, alto + .4, 8.3), J['Rhd']), np.abs((p - J['head'] - J['Rhd'] @ V(0, 8, 0)) @ J['Rhd'][:, 1]) - 1.2))] if fita else []) + ([_cp(m, J['head'] + J['Rhd'] @ V(0, 12, 0), J['head'] + J['Rhd'] @ V(0, 24, -8), 5.4, .6)] if bico else []))
def oculos(m='breu', lente='ferro_'): return lambda J, P: [(m, lambda p: np.maximum(sd_ell(p, J['head'] + J['Rhd'] @ V(0, 1.6, 0), V(7.5, 8, 8.1), J['Rhd']), np.abs((p - J['head'] - J['Rhd'] @ V(0, 1.6, 0)) @ J['Rhd'][:, 1]) - .9))] + [_el(lente, J['head'], (s * 3, 1.5, 7.2), (2.5, 2.1, 1.1), J['Rhd']) for s in (-1, 1)]
def mascara(m): return lambda J, P: [_el(m, J['head'], (0, -3.6, 1.8), (6.6, 5., 6.9), J['Rhd'])]
def bolso(m): return lambda J, P: [_cx(m, J['chest'], (s * 6, 3, 7.6), (3., 2.8, .8), .5, J['Rch']) for s in (-1, 1)] + [_cx('ferro_', J['chest'], (s * 6, 4.6, 8.4), (.6, .6, .4), .2, J['Rch']) for s in (-1, 1)]
def helice_cabeca():
    """hélice de brinquedo presa no alto da cabeça"""
    return lambda J, P: [_cx('ouro_m', J['head'], (0, 13.5, 0), (.8, 4.2, .8), .3, J['Rhd']), _cx('amarelo', J['head'], (0, 17.6, 0), (15, .7, 2.4), .5, J['Rhd']), _el('vermelho', J['head'], (0, 18, 0), (2.2, 1.8, 2.2), J['Rhd']), _el('amarelo', J['head'], (0, 9.4, 0), (4.6, 2., 4.6), J['Rhd'])]
_BASE = (cinto('couro_', 'ferro_'), botas('breu', 'couro_', .42))
def traje(nome, troca, *pecas):
    """Remo vestido: troca = materiais da roupa; pecas = acessórios. A peça cabelo(...) tira o cabelo original"""
    sem = any(getattr(f, 'cabelo', False) for f in pecas)
    def b(P):
        out, J = remo(P); bt = next((f.mat for f in pecas if getattr(f, 'mat', None)), None); out = [(bt if bt and m == 'bota_' else troca.get(m, troca.get('preto' if m == 'bota_' else '*', troca.get('*', m))), f) for m, f in out if not (sem and m == 'cabelo')]
        for f in pecas: out += f(J, P)
        return out, J
    b.__name__ = 'traje_' + nome; return b
