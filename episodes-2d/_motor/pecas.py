"""Peças reaproveitáveis: fundos (devolvem a imagem) e objetos (desenham e devolvem a caixa). Cores pelo nome (K) ou '#hex' já em cores()."""
from objetos import *
import comum as C
PAL = dict(ceu='#8cc8f0', ceu2='#c0e4f4', ceun='#241c44', ceun2='#3c2c64', tarde='#f0a070', tarde2='#f8d098', tarde0='#b86080', agua='#2c78b8', agua2='#5ca4dc', agua3='#a8d8f0', agua0='#1c4878', fund='#143c64', fund2='#1c5480', fund0='#0c2440', areia='#e8cc90', areia2='#f4e4b4', areia0='#c09858', rocha='#7c7480', rocha2='#a49ca8', rocha0='#504858', neve='#e8f4fc', gelo='#9cd8ec', gelo2='#d0f0f8', gelo0='#5ca0c4', mad='#a06c40', mad2='#cc9860', mad0='#684024', folha='#3c9048', folha2='#74c460', folha0='#24603c', par1='#e8d8b8', par2='#d0bc98', roxo='#7848b0', roxo2='#a880dc', rosa='#e87ca0', rosa2='#f8b8c8', azul='#3c64c8', azul2='#78a0f0', ouro='#e8b030', ouro2='#fce078', ouro0='#a87018', aco='#8494a8', aco2='#bccad8', aco0='#505c70', lar='#e87830', verm='#c83c34', verm2='#f07860', verde='#48b060', asf='#4c5060', asf2='#686c80', branco='#f4f4f4', cinza='#9098a0', tij='#a85040', tij2='#c87860', pred='#5c6488', pred2='#8088b0', pred0='#3c4060', jan2='#ffe08c', marr='#5c3c28', marr2='#8c6040', cereb='#e898a0', cereb2='#f8c4c4', cereb0='#b05c70', lava='#f05020', lava2='#ffb040')
OBJ.update(PAL); C.cores(OBJ)
V_ = lambda: yy >= 140
def k_(c): return K[c] if isinstance(c, str) else c
import rico as R_
from rico import halo, tons, volume, esfera, vida
def _nome(c): return next((n for n in (c,) if isinstance(n, str)), None)
def disc(img, cx, cy, r, col, ol=None):
    if ol is not None: ep.disc(img, cx, cy, r, col, ol)
    if r < 4.5: ep.disc(img, cx, cy, r, col) if ol is None else None; return
    esfera(img, cx, cy, r, r, col)
def chapa(img, cx, cy, r, col): ep.disc(img, cx, cy, r, col)          # disco liso, sem volume
def elipse(img, cx, cy, a, b, c, borda='ink'):
    if borda: img[((xx - cx) / (a + 1.3)) ** 2 + ((yy - cy) / (b + 1.3)) ** 2 < 1] = k_(borda); esfera(img, cx, cy, a, b, k_(c), R_.tex_de(c))
    else: img[((xx - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1] = k_(c)
    return (cx - a - 1, cy - b - 1, cx + a + 1, cy + b + 1)
def bloco(img, x, y, w, h, c, c2=None, c0=None):
    rect(img, x - 1, y - 1, w + 2, h + 2, K['ink']); x0, y0, x1, y1 = max(0, int(round(x))), max(0, int(round(y))), min(AW, int(round(x + w))), min(AH, int(round(y + h)))
    if x1 > x0 and y1 > y0: volume(img, x0, y0, np.ones((y1 - y0, x1 - x0), bool), k_(c), R_.tex_de(c))
    return (x - 1, y - 1, x + w + 1, y + h + 1)
def P2(img, pts, c, b='ink'):
    pts = [(float(a), float(q)) for a, q in pts]
    if not b: return C.poli(img, pts, k_(c), None)
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; q = R_._regiao(img, min(xs), min(ys), max(xs), max(ys))
    if not q: return None
    x0, y0, x1, y1 = q; X = xx[y0:y1, x0:x1] + .01; Y = yy[y0:y1, x0:x1] + .01; m = np.zeros(X.shape, bool)
    for (a, d), (e, f) in zip(pts, pts[1:] + pts[:1]):
        if d != f: m ^= ((d > Y) != (f > Y)) & (X < (e - a) * (Y - d) / (f - d) + a)
    volume(img, x0, y0, m, k_(c), R_.tex_de(c)); o = m & 0
    for (a, d), (e, f) in zip(pts, pts[1:] + pts[:1]): line(img, a, d, e, f, k_(b), 1)
    return (x0, y0, x1, y1)
def barra(img, x, y, w, h, col): return bloco(img, x, y, max(1, w), max(1, h), col)
def texto(img, s, cx, y, c='white', sc=2, ol=True):
    x = int(cx - tw(s, sc) / 2)
    if ol: [draw_text(img, s, x + a, y + b, K['ink'], sc) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
    draw_text(img, s, x, y, k_(c), sc); return (x - 1, y - 1, x + tw(s, sc) + 1, y + 7 * sc + 1)
# ---------- fundos (com profundidade e vida; ver rico.py) ----------
VIDA = {}                       # id da imagem -> tipos de movimento de fundo
def com_vida(im, *tipos): VIDA[id(im)] = tipos; im_ = im; _VIVAS.append(im_); return im
_VIVAS = []
_SOLO = [('gra', 'grama'), ('folha', 'grama'), ('mad', 'mad'), ('asf', 'asfalto'), ('aco', 'metal'), ('areia', 'areia'), ('des', 'areia'), ('neve', 'neve'), ('gelo', 'neve'), ('pedra', 'pedra'), ('rocha', 'pedra'), ('arq', 'pedra'), ('agua', 'agua'), ('mar', 'agua'), ('fund', 'agua'), ('tapete', 'mad')]
def solo_de(im, chao, y0=GROUND): R_.solo(im, y0, k_(chao), next((v for n, v in _SOLO if str(chao).startswith(n)), 'piso'))
def topo_(im, topo):
    """faixa do título: cor lisa com pontos de luz bem discretos nas beiradas"""
    c = hx(topo); im[:140] = c; g = np.random.default_rng(8); l = tons(c)[3]; [im.__setitem__((int(g.uniform(4, 136)), int(x)), l) for x in list(g.uniform(2, 26, 14)) + list(g.uniform(236, 268, 14))]; im[138:140] = tons(c)[0]
def bg(topo, faixas, chao=None, chao2=None):
    """faixas = [(y, cor)...] de cima pra baixo, com transição em degraus; chão com textura a partir de GROUND"""
    im = C.novo_fundo(topo); L = [(y, k_(c)) for y, c in faixas]
    for i, (y, c) in enumerate(L):
        y2 = L[i + 1][0] if i + 1 < len(L) else GROUND; c1 = L[i + 1][1] if i + 1 < len(L) else tons(c)[3]; R_.ceu(im, y, y2, c, c1 if i + 1 < len(L) and str(faixas[i + 1][1])[:4] == str(faixas[i][1])[:4] else tons(c)[3], 7)
    if chao: solo_de(im, chao)
    topo_(im, topo); return im
def nuvens(im, L, c='nuv'): [R_.nuvem(im, x, y, r * 1.5, k_(c)) for x, y, r in L]; return im
def morros(im, base, amp, f, c, fase=0.):
    H = base - amp * np.sin(xx * f + fase); m = (yy > H) & (yy < GROUND); fd, s, b, l, br = tons(k_(c)); im[m] = b; d = yy - H; im[m & (d < 3)] = l; im[m & (d > 9) & (R_.ruido(xx // 3, yy // 2, 5) < .16)] = s; im[m & (d > 4) & (R_.ruido(xx // 3, yy // 2, 6) > .9)] = l; im[m & (d > 22)] = np.where((R_.ruido(xx // 4, yy // 2, 7) < .3)[..., None], s, im)[m & (d > 22)]; return im
def mont(im, L, c='rocha', c2='neve', base=GROUND):
    fd, s, b, l, br = tons(k_(c))
    for x, h, w in L:
        u = (yy - (base - h)) / max(1, h); m = (np.abs(xx - x) < u * w + 2.5 * np.sin(yy * .8 + x)) & (yy < base) & (u > 0); im[m] = b; q = xx + 5 * np.sin(yy * .2 + x) + 3 * np.sin(yy * .55); im[m & (q > x + 2)] = s; im[m & (q > x + 2) & (((xx - yy) % 19) < 3)] = fd; im[m & (q < x - 4) & (((xx + yy) % 17) < 3)] = l; im[m & ~R_.desloca(m, 2, 0)] = l
        n = m & (u < .3 + .05 * np.sin(xx * .8)); a = tons(k_(c2)); im[n] = a[3]; im[n & (q > x + 2)] = a[1]
    return im
def predios(im, seed=1, c='pred', c2='jan2', base=GROUND, h0=50, h1=120, luz=.5, w0=26, w1=44): R_.skyline(im, base, luz > .3, seed, k_(c), h0, h1, True, w0, w1); return im
def cerca(im, x0, x1, y, c='mad2'): [bloco(im, x, y - 17, 5, 17, c) for x in range(x0, x1, 13)]; [bloco(im, x0 - 3, y - d, x1 - x0 + 6, 3, c) for d in (14, 7)]
def f_campo(ceu='ceu', ceu2='ceu2', c='gra', c2='gra2', seed=0):
    im = C.novo_fundo('#243c5c'); R_.ceu(im, 140, 300, k_(ceu), k_(ceu2), 9); nuvens(im, [(44 + seed * 24, 176, 11), (150, 196, 8), (232, 214, 10), (98, 222, 5)]); tarde = 'tarde' in str(ceu); hz = (np.array(k_(ceu2), float) * .55 + np.array((92, 104, 160)) * .45).astype(np.uint8)
    R_.cadeia(im, 304, 62, hz, 4 + seed, None, 40); morros(im, 306, 11, .022, tons(k_(c2))[2], seed + 2); R_.matas(im, 316, tons(k_(c))[1], 3 + seed, 6, 12, 10); morros(im, 326, 7, .03, c2, seed); [arvore(im, x, 336, h) for x, h in ((12, 62), (262, 74))]; cerca(im, 34, 100, 338) if not seed else None; topo_(im, '#243c5c' if not tarde else '#4c2c3c'); R_.solo(im, GROUND, k_(c), 'grama'); return com_vida(im, 'passaros', 'folhas')
def f_cidade(noite=False, seed=2):
    im = C.novo_fundo('#1c1834' if noite else '#24405c'); R_.ceu(im, 140, 320, k_('ceun' if noite else 'ceu'), k_('ceun2' if noite else 'ceu2'), 9)
    if noite: C.estrelas(im, 142, 230, 60); R_.halo(im, 44, 176, 34, (250, 240, 200), .3); esfera(im, 44, 176, 15, 15, (246, 236, 200)); [esfera(im, 44 + a, 176 + b, r, r, (214, 200, 168)) for a, b, r in ((-5, 3, 3), (4, -4, 2.2), (5, 6, 2.5))]
    else: nuvens(im, [(50, 172, 11), (176, 186, 9)])
    far = (62, 56, 104) if noite else (150, 176, 214); g = np.random.default_rng(seed + 9); x = -4
    while x < AW: w = int(g.integers(16, 30)); R_.predio_rico(im, x, GROUND, w, int(g.integers(104, 158)), np.array(far, np.uint8), seed + x, noite, False); x += w
    R_.skyline(im, GROUND, noite, seed, (84, 84, 136) if noite else (128, 138, 184), 50, 104); topo_(im, '#1c1834' if noite else '#24405c'); R_.solo(im, GROUND, k_('asf'), 'asfalto'); R_.poste(im, 14, GROUND + 4, 92, noite); R_.poste(im, 240, GROUND + 4, 92, noite) if seed % 2 else arvore(im, 254, GROUND + 4, 66); return com_vida(im, *(('pisca',) if noite else ('passaros',)))
def f_quarto(par='par1', par2='par2', chao='mad', chao2='mad2', janela=True):
    im = C.novo_fundo('#2c2438'); p = tons(k_(par)); im[140:GROUND] = k_(par); q = k_(par2); im[(yy >= 140) & (yy < 286) & (xx % 18 < 7)] = q; im[(yy >= 140) & (yy < 286) & (xx % 18 == 7)] = tons(q)[1]; im[(yy >= 140) & (yy < 286) & (xx % 18 == 12) & (yy % 16 < 3)] = tons(q)[1]; im[(yy >= 140) & (yy < 286) & (xx % 18 // 2 == 6) & (yy % 16 == 1)] = tons(q)[1]
    im[140:143] = p[0]; im[143:147] = p[3]; im[147:149] = p[1]; rect(im, 0, 284, AW, 4, p[0]); rect(im, 0, 285, AW, 2, p[4]); im[288:GROUND] = p[1]; [bloco(im, x, 294, 40, 34, par) for x in range(-10, AW, 48)]; rect(im, 0, GROUND - 7, AW, 7, p[0]); rect(im, 0, GROUND - 6, AW, 5, p[3])
    if janela:
        bloco(im, 22, 168, 58, 66, 'mad2'); R_.ceu(im[:, :], 172, 172, k_('ceu'), k_('ceu')) if False else rect(im, 26, 172, 50, 58, k_('ceu')); rect(im, 26, 200, 50, 30, k_('ceu2')); ep.disc(im, 38, 230, 14, k_('gra2')); ep.disc(im, 62, 234, 17, k_('gra')); rect(im, 18, 230, 66, 12, p[2]) if False else None; im[231:240, 20:84] = K['ink']; rect(im, 20, 232, 63, 5, tons(k_('mad2'))[3]); im[237:240, 20:84] = p[1]; [rect(im, 30 + a, 180 + b, w_, 3, (246, 250, 252)) for a, b, w_ in ((0, 0, 14), (4, -3, 7), (24, 8, 16))]; rect(im, 50, 172, 3, 60, K['ink']); rect(im, 26, 199, 50, 3, K['ink']); rect(im, 51, 172, 1, 59, tons(k_('mad2'))[3]); rect(im, 14, 163, 74, 3, K['ink']); [bloco(im, x, 165, 11, 62, 'verm') for x in (14, 78)]; [rect(im, x + a, 167, 1, 58, tons(k_('verm'))[0]) for x in (14, 78) for a in (3, 7)]
    rect(im, 196, 214, 60, 5, K['ink']); rect(im, 197, 214, 58, 3, tons(k_('mad2'))[3]); R_.livros(im, 199, 214, 34, 4); R_.vaso(im, 246, 214, .55); bloco(im, 104, 170, 30, 24, 'mad'); rect(im, 107, 173, 24, 18, k_('ceu2')); C.poli(im, [(107, 190), (116, 178), (123, 186), (127, 182), (131, 190)], k_('gra'), None); R_.vaso(im, 256, GROUND, 1.); topo_(im, '#2c2438'); solo_de(im, chao); m = (((xx - 122) / 116) ** 2 + ((yy - 412) / 38) ** 2); im[m < 1] = tons(k_('verm'))[1]; im[m < .86] = k_('par1'); im[m < .76] = k_('verm'); im[(m < .5) & (m > .42)] = k_('ouro2'); im[(m < 1) & (yy % 3 == 0)] = (im[(m < 1) & (yy % 3 == 0)] * .92).astype(np.uint8); return com_vida(im, 'poeira')
def f_fundo_mar(seed=1):
    im = C.novo_fundo('#0c1c34'); R_.ceu(im, 140, 330, k_('fund2'), k_('fund0'), 11); r = np.random.default_rng(seed)
    for x, w in ((24, 14), (74, 8), (118, 18), (186, 10), (228, 14)): m = (yy >= 140) & (yy < 316) & (xx > x + (yy - 140) * .24) & (xx < x + w + (yy - 140) * .3); im[m] = (im[m] * .74 + np.array((92, 178, 214)) * .26).astype(np.uint8)
    far = tons(k_('fund'))[1]; [im.__setitem__((yy > 300 - h * np.exp(-((xx - x) / w) ** 2) + 3 * np.sin(xx * .5)) & (yy < GROUND), far) for x, h, w in ((40, 60, 34), (210, 84, 40), (130, 24, 60))]; [peixe(im, x, y, 12, 0, 'fund', 'fund2') for x, y in ((92, 206), (106, 214), (82, 218), (116, 202))]
    R_.solo(im, GROUND - 4, k_('areia0'), 'areia'); [esfera(im, x, GROUND + 2, a, b, k_('rocha0'), 'pedra') for x, a, b in ((10, 24, 17), (252, 28, 26), (226, 13, 9))]
    for x, h, c in ((26, 40, 'rosa'), (240, 46, 'lar'), (206, 26, 'roxo2'), (44, 22, 'ouro')):
        for k in (-1, 0, 1): line(im, x, GROUND, x + k * h * .32, GROUND - h * (1 - .22 * abs(k)), tons(k_(c))[0], 5); line(im, x, GROUND, x + k * h * .32, GROUND - h * (1 - .22 * abs(k)), k_(c), 3); esfera(im, x + k * h * .32, GROUND - h * (1 - .22 * abs(k)), 4.6, 4.6, k_(c))
    for x in (62, 78, 178, 192, 262, 4): h = r.uniform(26, 58); [line(im, x + 5 * math.sin(k * .5), GROUND - k, x + 5 * math.sin(k * .5) + (3 if k // 5 % 2 else -3), GROUND - k - 2, tons(k_('folha'))[1 + k // 5 % 3], 2) for k in range(0, int(h), 3)]
    topo_(im, '#0c1c34'); return com_vida(im, 'poeira')
def coqueiro(im, x, y, h=92, d=1):
    [ (line(im, x + d * 16 * (k / h) ** 2, y - k, x + d * 16 * ((k + 3) / h) ** 2, y - k - 3, K['ink'], 8), line(im, x + d * 16 * (k / h) ** 2, y - k, x + d * 16 * ((k + 3) / h) ** 2, y - k - 3, tons(k_('mad'))[1 if k % 9 < 3 else 3 if k % 9 < 5 else 2], 6)) for k in range(0, h, 3)]; X, Y = x + d * 17, y - h
    for a in (-.2, .5, 1.1, 1.9, 2.6, 3.3): P2(im, [(X, Y - 2), (X + 20 * math.cos(a), Y - 16 * math.sin(a) - 6), (X + 40 * math.cos(a), Y - 16 * math.sin(a) + 12), (X + 20 * math.cos(a), Y - 13 * math.sin(a) + 2)], 'folha')
    [esfera(im, X + a, Y + 3, 4.6, 4.6, k_('marr2')) for a in (-5, 4)]
def f_praia():
    im = C.novo_fundo('#24506c'); R_.ceu(im, 140, 266, k_('ceu'), k_('ceu2'), 8); nuvens(im, [(56, 176, 11), (160, 200, 8), (222, 182, 6)]); R_.cadeia(im, 268, 26, (128, 160, 196), 7, None, 30); a = tons(k_('agua')); im[266:] = k_('agua'); im[266:268] = a[4]; im[292:] = k_('agua2'); g = np.random.default_rng(2); [rect(im, g.uniform(0, AW), y, g.uniform(8, 26), 1, a[3]) for y in range(271, 320, 3) for _ in range(3)]; C.poli(im, [(196, 262), (196, 236), (214, 258)], k_('branco'), K['ink']); C.poli(im, [(186, 262), (218, 262), (212, 269), (191, 269)], k_('verm'), K['ink'])
    e = 322 - 4 * np.sin(xx * .05); R_.solo(im, 326, k_('areia'), 'areia') ; m = (yy > e - 3) & (yy < 330); im[m] = k_('areia'); im[(np.abs(yy - e + 3) < 2)] = (250, 252, 250); im[(yy > e - 1) & (yy < e + 3)] = tons(k_('areia'))[1]; coqueiro(im, 250, 346, 100, -1); topo_(im, '#24506c'); return com_vida(im, 'passaros')
def f_dojo():
    im = C.novo_fundo('#2c1c24'); im[140:] = k_('par1'); im[(yy > 140) & (R_.ruido(xx // 2, yy // 2) < .05)] = tons(k_('par1'))[1]
    for x in (4, 64, 124, 184):
        rect(im, x, 156, 56, 122, K['ink']); im[157:277, x + 1:x + 55] = (250, 244, 226); im[(xx > x) & (xx < x + 55) & (yy > 156) & (yy < 277) & (yy > 216 + 10 * np.sin(xx * .05))] = (240, 228, 200); [rect(im, x + 1, y, 54, 2, tons(k_('mad'))[1]) for y in (180, 204, 228, 252)]; [rect(im, x + 1, y + 2, 54, 1, (222, 208, 176)) for y in (180, 204, 228, 252)]; [rect(im, x + a, 157, 2, 120, tons(k_('mad'))[1]) for a in (18, 36)]
    [im.__setitem__((np.abs(yy - 262 + 34 * np.sin((xx - a) * .035)) < 2) & (xx > 124) & (xx < 178) & (yy > 157) & (yy < 277) & (k_('par1')[0] > 0), (214, 206, 190)) for a in (0, 20)]; bloco(im, -2, 141, AW + 4, 13, 'mad0'); [bloco(im, x, 141, 9, 199, 'mad') for x in (57, 238)]; bloco(im, 14, 164, 30, 82, 'par2'); rect(im, 17, 169, 24, 71, (252, 246, 230)); [line(im, 29 + a, 178 + b, 29 + c, 178 + d, K['ink'], w) for a, b, c, d, w in ((-7, 0, 7, -1, 3), (0, -5, 0, 20, 3), (0, 6, -8, 18, 2), (0, 6, 8, 18, 2), (-6, 32, 6, 30, 2), (-5, 40, 5, 39, 2), (0, 26, 0, 50, 3))]; rect(im, 36, 230, 4, 4, k_('verm')); rect(im, 12, 246, 34, 4, K['ink'])
    rect(im, 0, 278, AW, 62, tons(k_('mad'))[1]); [bloco(im, x, 284, 26, 56, 'mad') for x in range(-8, AW, 27)]; rect(im, 0, 277, AW, 3, K['ink']); rect(im, 0, 280, AW, 3, tons(k_('mad2'))[3]); line(im, 216, 141, 216, 164, K['ink'], 1); esfera(im, 216, 174, 12, 13, k_('verm')); [rect(im, 206, y, 20, 1, tons(k_('verm'))[0]) for y in (168, 174, 180)]; halo(im, 216, 174, 32, (255, 190, 110), .3); rect(im, 211, 161, 10, 3, K['ink']); rect(im, 211, 186, 10, 3, K['ink']); topo_(im, '#2c1c24'); R_.solo(im, GROUND, tons((206, 192, 128))[2], 'mad'); return com_vida(im, 'poeira')
def f_lab(c='lab', c2='lab2'):
    im = C.novo_fundo('#24383e'); b = k_(c); im[140:GROUND] = b; v = R_.ruido(xx // 22, yy // 15, 4); m = (yy >= 140) & (yy < GROUND); im[m & (v < .14)] = tons(b)[1]; im[m & (v > .86)] = tons(b)[3]; im[m & ((yy % 15 == 0) | (xx % 22 == 0))] = k_(c2); im[m & ((yy % 15 == 1) | (xx % 22 == 1))] = tons(b)[4]
    bloco(im, -2, 141, AW + 4, 8, 'aco'); [ (rect(im, x, 149, 52, 4, K['ink']), rect(im, x + 1, 149, 50, 3, (255, 252, 232)), im.__setitem__((yy > 152) & (yy < 250) & (np.abs(xx - x - 26) < 26 + (yy - 152) * .35) & m, (im[(yy > 152) & (yy < 250) & (np.abs(xx - x - 26) < 26 + (yy - 152) * .35) & m] * .9 + 25).astype(np.uint8))) for x in (28, 128)]
    for y in (206, 246): rect(im, 200, y, 72, 5, K['ink']); rect(im, 201, y, 70, 3, tons(k_('aco'))[3])
    [R_.vidraria(im, x, y, q, k) for x, y, q, k in ((210, 206, (88, 200, 120), 0), (228, 206, (236, 120, 150), 1), (242, 206, (96, 160, 240), 0), (260, 206, (240, 190, 70), 1), (212, 246, (190, 130, 230), 1), (252, 246, (88, 200, 190), 0))]; bloco(im, 222, 232, 18, 13, 'azul'); rect(im, 225, 236, 12, 2, (240, 244, 250))
    bloco(im, 2, 176, 34, 26, 'ink'); rect(im, 4, 178, 30, 22, (20, 52, 60)); [rect(im, 4 + k, 189 - int(6 * math.sin(k * .7) * (1 if 10 < k < 20 else .25)), 1, 2, (96, 240, 170)) for k in range(30)]; bloco(im, 4, 262, 30, 78, 'aco'); [ (rect(im, 8, y, 22, 1, K['ink']), rect(im, 16, y + 7, 7, 2, K['ink'])) for y in (286, 310)]; [rect(im, 9 + a * 6, 269, 3, 3, q) for a, q in enumerate(((240, 84, 72), (250, 200, 80), (96, 220, 130)))]
    rect(im, 0, GROUND - 6, AW, 6, tons(k_('aco0'))[1]); rect(im, 0, GROUND - 6, AW, 1, K['ink']); topo_(im, '#24383e'); R_.solo(im, GROUND, k_('aco0'), 'piso'); return com_vida(im, 'poeira')
def f_neve():
    im = C.novo_fundo('#24344c'); R_.ceu(im, 140, 300, k_('ceu2'), (240, 248, 252), 8); R_.cadeia(im, 300, 104, (120, 160, 200), 5, (250, 252, 255), 52); R_.cadeia(im, 322, 52, (150, 190, 216), 9, (250, 252, 255), 36)
    for x, h in ((8, 70), (30, 44), (236, 56), (258, 82)): [P2(im, [(x - h * .3 * q, 340 - h * a), (x, 340 - h * (a + .42)), (x + h * .3 * q, 340 - h * a)], 'folha0') or C.poli(im, [(x - h * .15 * q, 340 - h * (a + .2)), (x, 340 - h * (a + .42)), (x + h * .13 * q, 340 - h * (a + .22))], (246, 250, 255), None) for q, a in ((1., .1), (.8, .34), (.55, .56))]
    topo_(im, '#24344c'); R_.solo(im, GROUND, (232, 242, 250), 'neve'); return com_vida(im, 'neve')
def f_liso(topo, c, chao, chao2):
    """parede de painéis com lambri, luminárias e faixa; chão do material"""
    im = C.novo_fundo(topo); f, s, b, l, br = tons(k_(c)); im[140:GROUND] = b; m = (yy >= 140) & (yy < GROUND)
    for x in range(-14, AW, 58): rect(im, x, 140, 1, 200, f); rect(im, x + 1, 140, 1, 200, l); rect(im, x + 7, 164, 44, 96, s); rect(im, x + 8, 165, 43, 95, b); rect(im, x + 50, 165, 1, 95, l); rect(im, x + 8, 259, 43, 1, l)
    for x in (46, 162): im[m & (np.abs(xx - x) < 9 + (yy - 146) * .34) & (yy > 146)] = (im[m & (np.abs(xx - x) < 9 + (yy - 146) * .34) & (yy > 146)] * .88 + np.array((255, 250, 226)) * .12).astype(np.uint8); bloco(im, x - 11, 141, 22, 6, 'aco0'); rect(im, x - 8, 147, 16, 2, (255, 250, 220))
    rect(im, 0, 276, AW, 64, s); rect(im, 0, 275, AW, 2, f); rect(im, 0, 277, AW, 2, br); [ (rect(im, x, 288, 34, 38, f), rect(im, x + 1, 289, 33, 37, b), rect(im, x + 1, 289, 33, 1, l), rect(im, x + 33, 289, 1, 37, s)) for x in range(-6, AW, 44)]; rect(im, 0, GROUND - 6, AW, 6, f); rect(im, 0, GROUND - 5, AW, 3, l); topo_(im, topo); solo_de(im, chao); return com_vida(im, 'poeira')
def f_palco(c='roxo', c2='roxo2'):
    im = C.novo_fundo('#1c1434'); f, s, b, l, br = tons(k_(c)); im[140:] = b; q = xx % 22; im[(yy >= 140) & (q < 4)] = f; im[(yy >= 140) & (q >= 4) & (q < 9)] = s; im[(yy >= 140) & (q > 15) & (q < 18)] = l
    for x, d in ((60, 1), (180, -1)): m = (yy >= 150) & (yy < GROUND) & (np.abs(xx - x - (yy - 150) * .16 * d) < 8 + (yy - 150) * .2); im[m] = (im[m] * .7 + np.array((255, 244, 200)) * .3).astype(np.uint8); bloco(im, x - 10, 142, 20, 9, 'aco0'); rect(im, x - 7, 151, 14, 2, (255, 252, 226))
    topo_(im, '#1c1434'); R_.solo(im, GROUND, k_('mad'), 'mad'); return com_vida(im, 'poeira')
# ---------- objetos ----------
def carro(img, x, y, t=0, c='verm', c2='verm2', s=1., roda=True, dir=1):
    q = lambda *p: [(x + a * s * dir, y + b * s) for a, b in p]; P2(img, q((-22, -22), (-13, -36), (11, -36), (22, -22)), 'ceu2'); line(img, x, y - 35 * s, x, y - 22 * s, K['ink'], 2); P2(img, q((-44, -20), (-38, -24), (28, -23), (43, -18), (45, -8), (-44, -8)), c); P2(img, q((-41, -21), (28, -21), (28, -18), (-41, -18)), c2, None)
    if roda: [(disc(img, x + a * s, y - 8 * s, 9 * s, K['ink']), disc(img, x + a * s, y - 8 * s, 5 * s, K['aco2']), line(img, x + a * s, y - 8 * s, x + a * s + 4 * s * math.cos(t * 20), y - 8 * s + 4 * s * math.sin(t * 20), K['ink'], 1)) for a in (-25, 26)]
    return (x - 46 * s, y - 37 * s, x + 47 * s, y)
def onibus(img, x, y, t=0, c='ouro', c2='ouro2', andares=1, s=1., v=0):
    h = 44 * andares; bloco(img, x - 62 * s, y - (h + 10) * s, 124 * s, h * s, c, c2); [[bloco(img, x + (-56 + k * 19) * s, y - (h + 4 - a * 42) * s, 14 * s, 16 * s, 'ceu2') for k in range(6)] for a in range(andares)]; rect(img, x - 62 * s, y - 24 * s, 124 * s, 4 * s, K['ink'])
    [(disc(img, x + a * s, y - 9 * s, 10 * s, K['ink']), disc(img, x + a * s, y - 9 * s, 5 * s, K['aco2']), line(img, x + a * s, y - 9 * s, x + a * s + 5 * s * math.cos(t * v), y - 9 * s + 5 * s * math.sin(t * v), K['ink'], 2)) for a in (-36, 38)]; return (x - 63 * s, y - (h + 11) * s, x + 63 * s, y)
def arvore(img, x, y, h=70, c='folha', c2='folha2'):
    P2(img, [(x - 7, y), (x - 4, y - h * .5), (x + 4, y - h * .5), (x + 8, y)], 'marr2'); line(img, x, y - h * .4, x - h * .16, y - h * .6, K['ink'], 3); line(img, x, y - h * .36, x + h * .16, y - h * .58, K['ink'], 3); G = ((-.24, .6, .2), (.24, .58, .19), (0, .55, .18), (-.13, .78, .2), (.14, .78, .19), (0, .9, .16)); [ep.disc(img, x + a * h, y - b * h, r * h + 1.2, K['ink']) for a, b, r in G]; [esfera(img, x + a * h, y - b * h, r * h, r * h, k_(c), 'folha') for a, b, r in G]; return (x - .46 * h, y - 1.07 * h, x + .46 * h, y)
def bolhas(img, t, n=10, x0=0, x1=AW, y0=GROUND, y1=150, seed=3):
    r = np.random.default_rng(seed)
    for _ in range(n): x, v, f, q = r.uniform(x0, x1), r.uniform(20, 46), r.uniform(0, 200), r.uniform(1.5, 4.5); y = y0 - (t * v + f) % (y0 - y1); disc(img, x + 3 * math.sin(t * 3 + f), y, q, K['agua3']); q > 3 and disc(img, x + 3 * math.sin(t * 3 + f), y, q - 1.5, K['agua2'])
def peixe(img, x, y, L, t=0, c='lar', c2='branco', dir=1, faixas=0, triste=False):
    """L = comprimento; dir = 1 olha pra direita"""
    h = L * .27; w = math.sin(t * 9) * L * .05; q = lambda *p: [(x + a * L * dir, y + b * L) for a, b in p]; P2(img, q((-.36, 0), (-.56, -.2 + w / L), (-.5, 0), (-.56, .2 + w / L)), c); P2(img, q((-.14, -.2), (.02, -.38), (.16, -.2)), c); P2(img, q((-.06, .2), (0, .36), (.12, .2)), c); b = elipse(img, x, y, L * .42, h, c)
    for k in range(faixas): a = x + dir * L * (.2 - k * .24); m = (((xx - x) / (L * .42)) ** 2 + ((yy - y) / h) ** 2 < 1); img[m & (np.abs(xx - a) < L * .06 + 1)] = K['ink']; img[m & (np.abs(xx - a) < L * .06)] = K[c2]
    ex = x + dir * L * .28; disc(img, ex, y - h * .25, max(2, L * .065), K['white'], K['ink']); disc(img, ex + dir, y - h * .25, max(1, L * .03), K['ink']); line(img, x + dir * L * .4, y + h * .3, x + dir * L * .3, y + h * (.5 if triste else .38), K['ink'], max(1, int(L / 40))); return (x - L * .57, y - L * .38, x + L * .43, y + L * .37)
def tubarao(img, x, y, L, t=0, c='aco', c2='aco2', dir=1, boca=0.):
    w = math.sin(t * 5) * .03; q = lambda *p: [(x + a * L * dir, y + b * L) for a, b in p]; P2(img, q((-.4, 0), (-.56, -.2 + w), (-.48, .0 + w), (-.55, .13 + w), (-.4, .03)), c); P2(img, q((-.06, -.1), (-.08, -.25), (.08, -.1)), c)
    P2(img, q((-.44, -.02), (-.2, -.1), (.1, -.13), (.36, -.08), (.5, .0), (.4, .06 + boca * .05), (.1, .12), (-.2, .07), (-.44, .03)), c); P2(img, q((-.3, .04), (.1, .06), (.42, .04), (.38, .07 + boca * .05), (.1, .11), (-.2, .065)), c2, None); P2(img, q((.12, .08), (.0, .24), (.22, .1)), c)
    if boca > .1: P2(img, q((.26, .03), (.46, .03), (.39, .05 + boca * .09), (.28, .04 + boca * .07)), 'verm'); [P2(img, q((.28 + k * .04, .03), (.3 + k * .04, .06), (.32 + k * .04, .03)), 'white', None) for k in range(4)]
    else: line(img, x + dir * L * .28, y + L * .05, x + dir * L * .44, y + L * .03, K['ink'], max(1, int(L / 90)))
    disc(img, x + dir * L * .36, y - L * .03, max(1.5, L * .014), K['ink']); [line(img, x + dir * L * (.2 - k * .03), y - L * .04, x + dir * L * (.19 - k * .03), y + L * .03, K['ink'], 1) for k in range(3)]; return (x - L * .56, y - L * .25, x + L * .5, y + L * .24)
def balanca(img, x, y, txt, col='acc', w=64): bloco(img, x - w / 2, y - 12, w, 12, 'aco', 'aco2'); bloco(img, x - w / 2 + 6, y - 32, w - 12, 18, 'ink'); return texto(img, txt, x, y - 30, ep.ACC if col == 'acc' else col, 2, False) and (x - w / 2, y - 33, x + w / 2, y)
def fogo(img, x, y, h, t, w=.5):
    h > 14 and halo(img, x, y - h * .5, h * 1.35, (255, 150, 60), .42); [rect(img, x + h * .5 * math.sin(j * 2.2 + t * 3), y - h * (.5 + ((t * .9 + j / 6) % 1)), 2, 2, K["ouro2"]) for j in range(6 if h > 14 else 0)]
    for c, k in (('lar', 1.), ('fogo2', .66), ('white', .32)): P2(img, [(x - h * w * k, y), (x - h * w * .8 * k, y - h * .4 * k), (x - h * .2 * k + 3 * math.sin(t * 17), y - h * .62 * k), (x + 4 * math.sin(t * 13), y - h * k), (x + h * .22 * k, y - h * .58 * k), (x + h * w * .85 * k, y - h * .42 * k), (x + h * w * k, y)], c, 'ink' if k == 1 else None)
    return (x - h * w, y - h, x + h * w, y)
def raio(img, x0, y0, x1, y1, t, c='ouro2', w=3, seed=0, amp=9):
    halo(img, (x0 + x1) / 2, (y0 + y1) / 2, max(14, math.hypot(x1 - x0, y1 - y0) * .62), k_(c), .3); r = np.random.default_rng(seed + 10000 + int(t * 12)); n = 6; pts = [(lerp(x0, x1, i / n) + (r.uniform(-amp, amp) if 0 < i < n else 0), lerp(y0, y1, i / n) + (r.uniform(-amp, amp) if 0 < i < n else 0)) for i in range(n + 1)]
    for ww, cc in ((w + 2, 'ink'), (w, c), (max(1, w - 2), 'white')): [line(img, *a, *b, K[cc], ww) for a, b in zip(pts, pts[1:])]
def coracao(img, x, y, r, c='verm', c2='verm2'): P2(img, [(x, y + r), (x - r, y - r * .1), (x - r * .92, y - r * .6), (x - r * .5, y - r * .85), (x, y - r * .45), (x + r * .5, y - r * .85), (x + r * .92, y - r * .6), (x + r, y - r * .1)], c); disc(img, x - r * .45, y - r * .4, r * .2, K[c2]); return (x - r - 1, y - r, x + r + 1, y + r + 1)
def cerebro(img, x, y, r, t=0, ativo=1.):
    """ativo: 0..1 = fração de áreas acesas"""
    G = [(-.62, -.05, .4), (-.35, -.42, .42), (.1, -.52, .44), (.52, -.3, .42), (.66, .1, .36), (.25, .2, .45), (-.25, .18, .46)]; rect(img, x + r * .1, y + r * .4, r * .28, r * .6, K['ink']); rect(img, x + r * .13, y + r * .4, r * .22, r * .56, K['cereb0']); [disc(img, x + a * r, y + b * r, q * r + 1.5, K['ink']) for a, b, q in G]
    for i, (a, b, q) in enumerate(G): on = i < ativo * len(G) - .01; disc(img, x + a * r, y + b * r, q * r, K[('ouro2' if int(t * 6 + i) % 3 == 0 else 'cereb2') if on else 'cereb0'])
    for i, (a, b, q) in enumerate(G): line(img, x + (a - q * .5) * r, y + b * r, x + (a + q * .3) * r, y + (b - q * .35) * r, K['cereb'], max(1, int(r / 16)))
    return (x - r * 1.05, y - r, x + r * 1.05, y + r)
def tv(img, x, y, w, h, c='aco0'): bloco(img, x - w / 2 - 5, y - h - 14, w + 10, h + 10, c, 'aco'); rect(img, x - w / 2, y - h - 9, w, h, K['ink']); rect(img, x - 4, y - 4, 8, 4, K['ink']); rect(img, x - 16, y - 2, 32, 3, K['ink']); return (x - w / 2 - 6, y - h - 15, x + w / 2 + 6, y)
def predio(img, x, y, w, h, c='pred', c2='jan2', n=None, luz=.6, seed=1):
    r = np.random.default_rng(seed); bloco(img, x - w / 2, y - h, w, h, c); dy = 12 if n is None else (h - 6) / n; k = 0
    while k * dy < h - 9: [rect(img, q, y - h + 6 + k * dy, 5, min(6, dy - 3), K[c2] if r.random() < luz else K['ink']) for q in range(int(x - w / 2 + 5), int(x + w / 2 - 6), 9)]; k += 1
    return (x - w / 2 - 1, y - h - 1, x + w / 2 + 1, y)
def cx_medidor(img, x, y, v, vmax, lbl=None, r=34):
    """relógio de ponteiro: v de 0 a vmax"""
    disc(img, x, y, r + 2, K['ink']); disc(img, x, y, r, K['branco']); [line(img, x + (r - 6) * math.cos(a), y - (r - 6) * math.sin(a), x + (r - 2) * math.cos(a), y - (r - 2) * math.sin(a), K['ink'], 2) for a in np.linspace(math.pi * 1.1, -.1 * math.pi, 7)]
    a = math.pi * 1.1 - 1.2 * math.pi * cl(v / vmax); line(img, x, y, x + (r - 9) * math.cos(a), y - (r - 9) * math.sin(a), K['verm'], 3); disc(img, x, y, 4, K['ink']); lbl and texto(img, lbl, x, y + r * .35, 'ink', 1 if tw(lbl, 2) > r * 1.7 else 2, False); return (x - r - 2, y - r - 2, x + r + 2, y + r + 2)
def tabela(img, x, y, w, L, vmax, h=16, gap=10, q=1.):
    """barras horizontais com rótulo: L = [(nome, valor, cor, texto)]"""
    for i, (n, v, c, tx) in enumerate(L): Y = y + i * (h + gap + 14); draw_text(img, n, x, Y, K['ink'], 2); b = max(2, w * v / vmax * q); bloco(img, x, Y + 17, b, h, c); tx and texto(img, tx, min(x + b + 8 + tw(tx, 2) / 2, 216 - tw(tx, 2) / 2), Y + 18, 'white', 2)
    return (x, y, x + w, y + len(L) * (h + gap + 14))
def multidao(img, y, t, n=9, seed=1, alto=0):
    r = np.random.default_rng(seed); cs = ['verm', 'azul', 'verde', 'ouro', 'roxo', 'lar', 'rosa']
    for i in range(n): x = 14 + i * (AW - 28) / (n - 1); b = abs(math.sin(t * 6 + i * 1.7)) * alto; c = cs[int(r.integers(7))]; rect(img, x - 9, y - 18 - b, 18, 30 + b, K['ink']); rect(img, x - 8, y - 17 - b, 16, 30 + b, K[c]); disc(img, x, y - 25 - b, 8, K[('sk1', 'sk2', 'br2')[i % 3]], K['ink']); disc(img, x, y - 29 - b, 6, K[('br0', 'ink', 'br1', 'ouro')[i % 4]])
