"""O DeLorean máquina do tempo, desenhado em código na resolução da arte (270x480).
Pedido explícito do usuário em 23/12/2026: visual igual ao do filme (exceção à regra "nada de franquias").
Escala: 40 px por metro (carro real: 4,21 m x 1,14 m), a mesma do Remo com ~70 px.

lado(img, x, yb, ...)    perfil, frente para a direita; x = para-choque de trás, yb = chão
tras(img, cx, yb, ...)   traseira, com a placa e as duas saídas de ar
fluxo(img, x, y, t, k)   capacitor de fluxo     |  painel_tempo(img, x, y, linhas)  mostradores
python3 carro.py  -> stills/carro.png"""
import math, os
import numpy as np
from PIL import Image, ImageDraw
import ep
from ep import hx, draw_text, tw

C = dict(ink='#160c1c', pn='#23262e', pn1='#3a3f4a', pn2='#5a616e', a0='#6f7885', a1='#98a2ae', a2='#c2cad2', a3='#e6ebef', w='#fff8e7',
         v0='#121a2c', v1='#26385a', v2='#5f86b8', az0='#2a6ad8', az1='#58b8ff', az2='#c8f0ff', am='#ffb040', am2='#ffe28a', vm='#c8303a',
         vm2='#ff6a5a', lar='#ff7a2a', vd='#58e070', cb='#8a5a34', br='#e0a47c')
CORES = list(dict.fromkeys(C.values()))
c = lambda n: tuple(int(v) for v in hx(C[n]))


class _T:
    """desenha sobre o array da cena com origem em (x, yb) e y para cima"""
    def __init__(s, img, x, yb):
        s.img, s.x, s.yb = img, x, yb; s.im = Image.fromarray(img); s.d = ImageDraw.Draw(s.im); s.d.fontmode = '1'
    def p(s, pts): return [(int(round(s.x + a)), int(round(s.yb - b))) for a, b in pts]
    def poly(s, pts, col, out=None): s.d.polygon(s.p(pts), fill=c(col), outline=c(out) if out else None)
    def line(s, pts, col, w=1): s.d.line(s.p(pts), fill=c(col), width=w)
    def box(s, x0, y0, x1, y1, col, out=None):
        a, b = s.p([(x0, y1), (x1, y0)]); s.d.rectangle([a, b], fill=c(col), outline=c(out) if out else None)
    def disc(s, cx, cy, r, col, out=None):
        a = s.p([(cx, cy)])[0]; s.d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=c(col), outline=c(out) if out else None)
    def fim(s): s.img[:] = np.asarray(s.im)


def _roda(T, cx, spin, r=13):
    T.disc(cx, r, r, 'ink'); T.disc(cx, r, r - 1, 'pn'); T.disc(cx, r, r - 4, 'a1', 'pn1'); T.disc(cx, r, r - 6, 'a0')
    for k in range(8):       # raios de turbina
        a = spin + k * math.pi / 4
        T.line([(cx + math.cos(a) * 2, r + math.sin(a) * 2), (cx + math.cos(a + .25) * (r - 5), r + math.sin(a + .25) * (r - 5))], 'a3' if k % 2 else 'pn1')
    T.disc(cx, r, 2, 'a2', 'pn1')


def _fogo(T, x0, x1, t, y=0):
    n = max(1, int(abs(x1 - x0) / 4))
    for i in range(n):
        x = x0 + (x1 - x0) * i / n; h = 5 + 5 * abs(math.sin(i * 1.7 + t * 11)) + 3 * math.sin(i * .9 + t * 17)
        T.poly([(x - 3, y), (x + 4, y), (x + 1 + math.sin(t * 9 + i) * 2, y + h)], 'vm')
        T.poly([(x - 2, y), (x + 3, y), (x + 1, y + h * .7)], 'lar'); T.poly([(x - 1, y), (x + 1, y), (x, y + h * .4)], 'am2')


def lado(img, x, yb, t=0., spin=0., glow=0., porta=0., fogo=0., fusao=True, farol=True, maquina=True, piloto=False):
    """glow 0..1 acende as bobinas; maquina=False = carro de fábrica (sem as peças do filme); piloto = o Remo ao volante; porta 0..1 abre a asa de gaivota; fogo = comprimento do rastro atrás"""
    T = _T(img, x, yb); W = 168
    if fogo > 0: _fogo(T, 20, 20 - fogo, t)
    # sombra
    T.box(6, -1, W - 6, 1, 'ink')
    if not maquina: fusao = False
    # ---- saída de ar traseira (as duas turbinas ficam alinhadas de perfil)
    if maquina:
        T.poly([(-3, 33), (-6, 47), (1, 51), (17, 41), (20, 31)], 'pn1', 'ink')
        T.poly([(-6, 47), (1, 51), (4, 48), (-3, 44)], 'pn')
        for k in range(4): T.line([(0 + k * 4, 34), (-1 + k * 4, 47 - k * 2)], 'pn2')
        T.line([(1, 50), (16, 40)], 'a1')
    # ---- carroceria
    corpo = [(1, 13), (0, 27), (4, 32), (24, 34), (66, 45), (90, 45), (121, 30), (146, 26), (165, 21), (168, 17), (167, 10), (152, 7), (14, 7)]
    T.poly(corpo, 'a2', 'ink')
    T.poly([(2, 22), (166, 16), (166, 11), (152, 8), (14, 8), (2, 13)], 'a1')                    # metade de baixo na sombra
    T.poly([(4, 31), (24, 33), (121, 29), (146, 25), (164, 20), (164, 19), (120, 26), (4, 28)], 'a3')   # brilho no ombro
    T.line([(1, 21), (100, 19), (167, 15)], 'pn', 2)                                             # friso preto
    for k in range(9): T.line([(12 + k * 17, 24), (19 + k * 17, 24)], 'a3')                      # escovado do inox
    T.box(16, 7, 152, 10, 'pn', 'ink')                                                           # soleira preta
    # ---- vidros
    T.poly([(26, 34), (66, 44), (62, 33)], 'pn', 'ink')                                          # traseira com persianas
    for k in range(5): T.line([(30 + k * 7, 34), (34 + k * 7, 35.5 + k * 1.9)], 'pn2', 2)
    T.poly([(66, 42), (89, 42), (113, 30), (64, 31)], 'v0', 'ink')
    T.poly([(70, 41), (80, 41), (74, 33), (68, 33)], 'v1'); T.line([(84, 41), (78, 33)], 'v2')
    T.line([(66, 45), (90, 45)], 'a3'); T.poly([(91, 44), (120, 30), (116, 30), (90, 42)], 'v2', 'ink')   # para-brisa
    T.line([(72, 36), (103, 35)], 'a0'); T.line([(86, 42), (86, 31)], 'a0')                       # janelinha dentro da janela
    # ---- porta
    if porta <= .02:
        T.line([(63, 44), (60, 31), (62, 11)], 'pn2'); T.line([(114, 30), (116, 11)], 'pn2'); T.line([(62, 11), (116, 11)], 'pn2')
        T.box(68, 23, 74, 24, 'pn')
    else:
        T.poly([(64, 42), (89, 42), (113, 30), (115, 11), (62, 11)], 'v0', 'ink')                # interior
        T.poly([(70, 12), (84, 12), (80, 30), (73, 31)], 'pn2', 'ink'); T.line([(98, 26), (92, 30)], 'pn2', 2)
        T.box(100, 24, 109, 28, 'pn1'); T.box(101, 26, 103, 27, 'vm2'); T.box(104, 26, 105, 27, 'vd'); T.box(107, 26, 108, 27, 'am')
        a = porta * 1.25; h = 34 * math.sin(a)                                                    # asa vista de perfil: sobe a partir do teto
        T.poly([(65, 45), (90, 45), (111, 45 + h * .62), (113, 45 + h), (62, 45 + h)], 'a2', 'ink')
        if h > 10:
            T.poly([(69, 47), (88, 47), (103, 45 + h * .55), (67, 45 + h * .55)], 'v1', 'ink')
            T.line([(64, 43 + h), (111, 43 + h)], 'a3'); T.line([(66, 45 + h * .7), (110, 45 + h * .7)], 'pn')
    if piloto:
        T.disc(84, 36, 4, 'br', 'ink'); T.box(80, 37, 87, 40, 'pn', 'ink'); T.poly([(76, 31), (90, 31), (87, 33), (79, 33)], 'pn')
    # ---- máquina do tempo: bobinas e cabos por fora da lataria
    if maquina:
        b0, b1 = ('az0', 'az2') if glow > .5 and int(t * 12) % 3 else (('az0', 'az1') if glow > .15 else ('pn1', 'a1'))
        T.line([(8, 34), (24, 36), (60, 46), (91, 47), (122, 32), (150, 27)], 'pn', 3)                # tubo que contorna o teto
        T.line([(8, 35), (24, 37), (60, 47), (91, 48), (122, 33), (150, 28)], b1 if glow > .15 else 'pn2')
        for k, (px, py) in enumerate([(12, 36), (22, 37), (34, 40), (46, 43), (58, 47), (70, 48), (82, 48), (94, 47), (104, 42), (114, 37), (124, 33), (136, 30), (147, 28)]):
            T.box(px, py - 2, px + 2, py + 1, b1, b0 if glow > .15 else 'ink')
        T.line([(54, 12), (56, 15), (124, 15)], 'pn', 3); T.line([(56, 15), (124, 15)], b1)           # faixa de bobinas na lateral
        for k in range(12): T.box(57 + k * 5.6, 13, 59 + k * 5.6, 17, b0 if k % 2 else b1)
        T.line([(24, 32), (30, 27), (50, 27), (56, 16)], 'cb', 2); T.line([(20, 31), (28, 25), (52, 25)], 'vm')   # cabos soltos
        T.box(27, 24, 36, 30, 'pn1', 'ink'); T.box(29, 26, 30, 28, 'am'); T.box(33, 26, 34, 28, 'vd')
    # ---- reator no convés
    if fusao:
        T.box(24, 36, 34, 41, 'pn1', 'ink'); T.box(25, 41, 33, 50, 'w', 'ink'); T.box(26, 42, 27, 49, 'a2')
        T.poly([(26, 50), (32, 50), (31, 54), (27, 54)], 'pn2', 'ink'); T.line([(28, 46), (32, 46)], 'vm')
    # ---- para-choques, luzes
    T.box(0, 12, 4, 19, 'pn', 'ink'); T.box(0, 22, 3, 27, 'vm2' if glow else 'vm', 'ink')
    T.box(161, 9, 167, 14, 'pn', 'ink'); T.box(159, 17, 166, 20, 'am2' if farol else 'a0', 'ink'); T.box(150, 13, 154, 15, 'am')
    # caixas de roda e rodas
    for wx in (40, 136):
        T.disc(wx, 13, 15, 'ink'); _roda(T, wx, spin)
    if glow > .5:                                                                                 # faíscas à frente
        rng = np.random.default_rng(int(t * 12))
        for _ in range(7):
            px, py = 160 + rng.uniform(0, 16), rng.uniform(6, 44); q = [(px, py)]
            for _k in range(3): q.append((q[-1][0] + rng.uniform(-6, 8), q[-1][1] + rng.uniform(-7, 7)))
            T.line(q, 'az2' if rng.random() < .5 else 'az1')
    T.fim()
    return (int(x - (7 if maquina else 1)), int(yb - (56 if fusao else 50) - (30 * porta)), int(x + W), int(yb + 1))


def tras(img, cx, yb, t=0., glow=0., fogo=0., placa='OUTATIME'):
    """traseira (largura 80 px = 1,99 m): grade de luzes, duas saídas de ar, reator e placa"""
    T = _T(img, cx, yb); on = glow > .15
    for s in (-1, 1): T.box(s * 32 - 7, 0, s * 32 + 7, 14, 'pn', 'ink')
    if fogo > 0:
        for s in (-1, 1): _fogo(T, s * 32 - 6, s * 32 + 8, t + s)
    T.poly([(-29, 32), (-24, 46), (24, 46), (29, 32)], 'v0', 'ink')                               # teto e vidro
    for k in range(5): T.line([(-27 + k, 33 + k * 2.6), (27 - k, 33 + k * 2.6)], 'pn2')
    T.poly([(-40, 9), (-41, 24), (-37, 32), (37, 32), (41, 24), (40, 9)], 'a2', 'ink')
    T.box(-36, 29, 36, 31, 'a3')
    T.box(-38, 17, 38, 28, 'pn', 'ink')                                                           # painel das lanternas
    for s in (-1, 1):
        for i in range(4):
            for j in range(2):
                col = 'am' if i == 3 else ('vm2' if on else 'vm') if i else 'w'
                x0 = s * (19 + i * 5) - (4 if s < 0 else 0); T.box(x0, 18 + j * 5, x0 + 3, 21 + j * 5, col)
    T.box(-40, 6, 40, 15, 'pn1', 'ink'); T.line([(-38, 13), (38, 13)], 'pn2')
    # placa (letras de 1 px, amarela com letras azuis)
    pw = tw(placa, 1) + 4
    T.fim(); X, Y = int(cx - pw // 2), int(yb - 28)
    img[Y - 1:Y + 12, X - 1:X + pw + 1] = hx(C['ink']); img[Y:Y + 11, X:X + pw] = hx(C['w'])
    draw_text(img, placa, X + 2, Y + 2, hx(C['vm']), 1)
    T = _T(img, cx, yb)
    # as duas saídas de ar grandes, inclinadas para trás
    for s in (-1, 1):
        T.poly([(s * 9, 33), (s * 8, 52), (s * 29, 52), (s * 33, 33)], 'pn1', 'ink')
        T.poly([(s * 11, 36), (s * 11, 49), (s * 27, 49), (s * 30, 36)], 'ink')
        for k in range(4): T.line([(s * 12, 38 + k * 3), (s * 28, 38 + k * 3)], 'az1' if on and (k + int(t * 12)) % 2 else 'pn2')
        T.line([(s * 8, 52), (s * 29, 52)], 'a1')
        T.line([(s * 34, 32), (s * 37, 40), (s * 30, 50)], 'az1' if on else 'pn2', 2)              # cabo lateral
    T.box(-6, 32, 6, 38, 'pn1', 'ink'); T.box(-5, 38, 5, 52, 'w', 'ink'); T.box(-4, 39, -3, 51, 'a2')
    T.poly([(-4, 52), (4, 52), (3, 57), (-3, 57)], 'pn2', 'ink'); T.line([(-2, 45), (4, 45)], 'vm')
    T.fim()
    return (int(cx - 42), int(yb - 58), int(cx + 42), int(yb + 1))


def fluxo(img, x, y, t=0., k=1.):
    """capacitor de fluxo (62x74): caixa cinza, janela e os três tubos em Y com luz correndo para o centro"""
    T = _T(img, x, y + 74)
    T.box(0, 0, 62, 74, 'a0', 'ink'); T.box(2, 2, 60, 72, 'a1'); T.box(7, 7, 55, 67, 'ink', 'pn2')
    for px, py in ((4, 4), (58, 4), (4, 70), (58, 70)): T.disc(px, py, 1, 'pn1')
    ce = (31, 34)
    for i, f in enumerate(((13, 60), (49, 60), (31, 12))):
        T.line([f, ce], 'pn2', 5); T.line([f, ce], 'a3', 3)
        for j in range(6):
            q = j / 6; on = k > 0 and (j - int(t * 12)) % 3 == 0
            T.disc(f[0] + (ce[0] - f[0]) * q, f[1] + (ce[1] - f[1]) * q, 2 if on else 1, 'am2' if on else 'am')
        T.disc(f[0], f[1], 4, 'vm', 'ink'); T.disc(f[0], f[1], 1, 'w')
    T.disc(*ce, 4 if int(t * 12) % 2 and k > 0 else 3, 'w', 'am')
    T.fim(); return (x, y, x + 62, y + 74)


def painel_tempo(img, x, y, linhas):
    """mostradores: linhas = [(texto, 'vm2'|'vd'|'am', rótulo)]"""
    larg = max(tw(a, 2) for a, _, _ in linhas) + 14; T = _T(img, x, y); h = len(linhas) * 32 + 4
    T.box(0, -h, larg, 0, 'a0', 'ink'); T.fim(); yy = y + 4
    for txt, col, rot in linhas:
        img[yy:yy + 18, x + 4:x + larg - 3] = hx(C['ink']); draw_text(img, txt, x + 7, yy + 2, hx(C[col]), 2)
        img[yy + 19:yy + 28, x + 4:x + 7 + tw(rot, 1)] = hx(C['vm']); draw_text(img, rot, x + 6, yy + 20, hx(C['w']), 1); yy += 32
    return (x, y, x + larg, y + h)


if __name__ == '__main__':
    import sys; sys.argv = ['x']
    os.makedirs('stills', exist_ok=True)
    def fundo(a, b, h=130, g=112):
        im = np.zeros((h, 270, 3), np.uint8); im[:] = hx(a); im[g:] = hx(b); return im
    A = fundo('#5a6f9c', '#4a4a56'); lado(A, 48, 114)
    B = fundo('#5a6f9c', '#4a4a56'); lado(B, 48, 114, porta=1.)
    D = fundo('#141a34', '#23232e'); lado(D, 80, 114, t=.4, spin=.3, glow=1., fogo=90)
    F = fundo('#141a34', '#23232e'); tras(F, 62, 114); tras(F, 200, 114, t=.4, glow=1., fogo=1)
    G = fundo('#2e2a3e', '#23232e', 130, 128); fluxo(G, 14, 28, .3); painel_tempo(G, 92, 14, [('26 OUT 1985', 'vm2', 'DESTINO'), ('23 DEZ 2026', 'vd', 'AGORA'), ('142 KM/H', 'am', 'VELOCIDADE')])
    fo = np.concatenate([A, B, D, F, G], 0)
    Image.fromarray(np.repeat(np.repeat(fo, 4, 0), 4, 1)).save('stills/carro.png')
