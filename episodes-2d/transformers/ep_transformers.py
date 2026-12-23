"""Transformers: um carro pode virar robô? Obra citada no nome; carro e robôs de desenho nosso, sem emblema."""
from comum import *
import comum as C
C.cores(dict(ceu='#f0b070', ceu2='#f8d8a0', pred='#a06878', pred2='#c08888', jan='#f8e8b0', asf='#4c5260', asf2='#6a7080', faixa='#f4f0e0', of='#6c7c88', of2='#86969e', of0='#4c5a66', piso='#a8a49c', piso2='#c8c4ba', az='#2c64c8', az2='#5c98f0', az0='#183c80', ve='#d8382c', ve2='#f87058', ve0='#8c1c18', la='#e8ecf0', la2='#ffffff', la0='#a0a8b4', vid='#8cd4ec', vid2='#c8f0fa', fer='#7c8898', fer2='#b0bcc8', fer0='#48525e', bri='#50e8f0', pele='#e0a878', grama='#68a858', grama2='#80c06c', tar='#6c9850', tar2='#98c470', tar0='#48683c', cas='#8c6838', cas2='#b88c50', papel='#f8f4e0', fumo='#e8e4dc', dia='#a8dcf0', dia2='#d4f0f4'))
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, t_, j_, p_, z_, n_, l_ = [_w(k) for k in ('gancho', 'turco', 'japao', 'passo', 'tamanho', 'placar', 'loop')]
ACCS = dict(hook='#6cc8ff', ch1='#ff8a6a', ch2='#ffd34d', ch3='#7ee08a', ch4='#d0a0ff', score='#ffd34d', joke='#6cc8ff')
CH = dict(gancho='hook', turco='ch1', japao='ch2', passo='ch3', tamanho='ch4', placar='score', loop='joke')
SEALS = {S['turco']: '1 NA TURQUIA', S['japao']: '2 NO JAPÃO', S['passo']: '3 O PASSO', S['tamanho']: '4 O TAMANHO'}; SD = N.SEAL_DUR; T1, T2 = 'TRANSFORMERS', 'DE VERDADE?'
LAB = [(0, g('Existe') - .1, T1, T2, 'white'), (g('Existe') - .1, g('Remo') - .2, 'EXISTE!', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['turco'], 'MEDIDOR: WATT', None, 'acc'),
       (S['turco'] + SD, t_('As'), 'CARRO ESPORTIVO', None, 'white'), (t_('As'), t_('Mas'), 'FICA DE PÉ!', None, 'acc'), (t_('Mas'), S['japao'], 'SÓ POSE', None, 'white'),
       (S['japao'] + SD, j_('e'), 'LEVA 2 PESSOAS', None, 'white'), (j_('e'), j_('E', 0), '1 MINUTO', None, 'acc'), (j_('E', 0), S['passo'], 'E ELE ANDA?', None, 'white'),
       (S['passo'] + SD, p_('Por'), '100 M POR HORA', None, 'acc'), (p_('Por'), p_('Com'), 'NUM PÉ SÓ', None, 'white'), (p_('Com'), S['tamanho'], 'QUALQUER ERRO...', None, 'acc'),
       (S['tamanho'] + SD, z_('Só'), 'ELE CRESCE?', None, 'white'), (z_('Só'), z_('Se'), 'O MESMO METAL', None, 'acc'), (z_('Se'), S['placar'], 'GIGANTE DE LATA', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('levou') - .1, 'TESTE REAL', None, 'white'), (l_('levou') - .1, l_('E', 1), 'MULTADO!', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .5), (g('Existe'), .8), (t_('pé'), .8), (t_('anda'), .4), (j_('minuto'), .85), (p_('cem'), .5), (p_('tombo'), .35), (z_('amassa'), .2), (n_('possível'), .7)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('robô'), g('Existe'), g('Uót'), t_('pé'), j_('minuto'), j_('anda'), p_('cem'), p_('tombo'), z_('enorme'), z_('amassa'), n_('possível'), l_('multa'), l_('Comenta')]

# ---------------- cenários ----------------
def _predios():
    a = np.zeros((AH, AW, 3), np.uint8); r = np.random.default_rng(9); x = 0
    while x < AW - 24:
        w = int(r.integers(26, 46)); h = int(r.integers(50, 120)); rect(a, x, GROUND - h, w, h, K['pred'] if r.random() < .6 else K['pred2']); [rect(a, wx, wy, 5, 7, K['jan']) for wy in range(GROUND - h + 8, GROUND - 14, 14) for wx in range(x + 5, x + w - 7, 10) if r.random() < .6]; x += w + 2
    return a
PRED = _predios()
def rua(d=0):
    im = C.novo_fundo('#3a2438'); im[140:] = K['ceu']; im[236:] = K['ceu2']; q = np.roll(PRED, -int(d * .5), 1); m = q.any(-1); im[m] = q[m]; im[GROUND - 12:] = K['asf2']; im[GROUND - 8:] = K['asf']
    for x in range(-int(d) % 60 - 60, AW, 60): rect(im, x, GROUND + 60, 32, 5, K['faixa'])
    return im
def oficina():
    im = C.novo_fundo('#28303c'); im[140:] = K['of']; [rect(im, 0, y, AW, 2, K['of0']) for y in range(160, GROUND, 26)]; [rect(im, x, 140, 6, 200, K['of2']) for x in (30, 124, 226)]; rect(im, 44, 186, 62, 40, K['of0']); [rect(im, 50 + j * 11, 192, 4, 14 + (j * 7) % 16, K['fer2']) for j in range(5)]; im[GROUND:] = K['piso']; rect(im, 0, GROUND, AW, 3, K['piso2']); return im
def pista():
    im = C.novo_fundo('#1c3a54'); im[140:] = K['dia']; im[230:] = K['dia2']; im[296:] = K['grama2']; im[318:] = K['grama']; im[GROUND - 8:] = K['asf']; rect(im, 0, GROUND - 8, AW, 3, K['faixa']); [rect(im, x, GROUND + 60, 32, 5, K['faixa']) for x in range(0, AW, 60)]; return im
BG = dict(oficina=oficina(), pista=pista())

# ---------------- o carro que vira robô ----------------
# peça: (cor, carro(cx,cy,w,h,ang), robô(cx,cy,w,h,ang), grupo)
PECAS = [('fer', (-26, -14, 40, 9, 0), (-10, -21, 12, 38, 0), 'pe'), ('fer', (-22, -14, 40, 9, 0), (10, -21, 12, 38, 0), 'pe'), ('fer0', (-34, -9, 16, 6, 0), (-11, -3, 20, 7, 0), 'pe'), ('fer0', (-30, -9, 16, 6, 0), (12, -3, 20, 7, 0), 'pe'),
         ('fer', (0, -13, 60, 9, 0), (0, -46, 26, 12, 0), 'pe'), ('cor', (-36, -20, 30, 14, 0), (0, -57, 24, 14, 0), 'pe'), ('fer0', (22, -20, 12, 8, 0), (0, -99, 6, 8, 0), 'cab'), ('cor2', (24, -20, 14, 10, 0), (0, -108, 15, 14, 0), 'cab'),
         ('vid', (-6, -32, 44, 13, 0), (0, -68, 30, 12, 0), 'pe'), ('cor', (32, -19, 40, 13, 0), (0, -84, 46, 24, 0), 'pe'), ('cor2', (34, -24, 34, 3, 0), (0, -93, 42, 4, 0), 'pe'), ('cor0', (-2, -18, 28, 14, 0), (-30, -80, 12, 26, 0), 'bra'), ('cor', (0, -18, 28, 14, 0), (30, -80, 12, 26, 0), 'bra'), ('fer', (-2, -14, 20, 6, 0), (-31, -57, 9, 22, 0), 'bra'), ('fer', (0, -14, 20, 6, 0), (31, -57, 9, 22, 0), 'bra')]
RODAS = [((-30, -9), (-13, -9), 'pe'), ((-30, -9), (14, -9), 'pe'), ((31, -9), (-28, -95), 'bra'), ((31, -9), (28, -95), 'bra')]
COR = dict(az=('az', 'az2', 'az0'), ve=('ve', 've2', 've0'), la=('la', 'la2', 'la0'))
def maquina(img, x, y, t, k=0., cor='az', s=1., ks=None, passo=None, rot=0., oco=0., amassa=0., pilotos=0, giro=1., alto=7):
    """k = 0 carro, 1 robô; ks = {'pe','bra','cab'} separados; passo = fase do andar (rad)"""
    ks = dict(dict(pe=k, bra=k, cab=k), **(ks or {})); c, c2, c0 = COR[cor]; pal = dict(cor=c, cor2=c2, cor0=c0, fer='fer', fer0='fer0', vid='vid'); cr, sr = math.cos(rot), math.sin(rot); xs, ys = [], []; sb = ks['pe']
    def T(px_, py): px_, py = px_ * s, py * s; return x + px_ * cr - py * sr, y + px_ * sr + py * cr
    def anda(X, Y, lado, perna):
        if passo is None: return X, Y, 0
        a = passo + (math.pi if lado > 0 else 0); return (X + 12 * math.sin(a) * (1 - abs(Y) / 44.) ** 1 if perna else X, Y - max(0, alto * math.cos(a)) if perna else Y + 2 * math.sin(a), .22 * math.sin(a) * (-1 if perna else 1))
    ordem = PECAS if sb > .5 else sorted(PECAS, key=lambda p: p[3] == 'cab', reverse=True)
    if sb < .35:   # corpo do carro inteiro (silhueta) enquanto ainda é carro
        for pts, cc in (([(-50, -21), (-46, -27), (-27, -28), (-14, -39), (12, -39), (26, -27), (44, -24), (51, -17), (51, -7), (-50, -7)], c),): C.poli(img, [T(*p) for p in pts], K[cc], K['ink'])
        C.poli(img, [T(-22, -27), T(-12, -37), T(-2, -37), T(-2, -27)], K['vid'], K['ink']); C.poli(img, [T(1, -27), T(1, -37), T(11, -37), T(22, -27)], K['vid2'], K['ink']); C.poli(img, [T(-46, -23), T(-44, -25), T(43, -22), T(47, -19)], K[c2]); line(img, *T(0, -26), *T(0, -9), K['ink'], 1); C.poli(img, [T(45, -20), T(51, -17), T(51, -14), T(45, -15)], K['jan'], K['ink'])
        for px_, py, r in ((-30, -9, 10), (31, -9, 10)):
            X, Y = T(px_, py); disc(img, X, Y, r * s, K['ink']); disc(img, X, Y, r * .6 * s, K['fer2']); [line(img, X, Y, X + r * .55 * s * math.cos(t * 20 * giro + q * 1.2566), Y + r * .55 * s * math.sin(t * 20 * giro + q * 1.2566), K['fer0'], 1) for q in range(5)]
        if ks['bra'] > .05:   # portas abrindo
            for sg, q in ((-1, ks['bra']), (1, ks['bra'])): X, Y = T(-2 + sg * 6, -18); ww, hh = 14 * s, 8 * s; a = -1.3 * q * (1 if sg > 0 else .7); pts = [(X + u * math.cos(a) - v * math.sin(a), Y + u * math.sin(a) + v * math.cos(a)) for u, v in ((0, -hh), (2 * ww, -hh), (2 * ww, hh), (0, hh))]; C.poli(img, pts, K[c0 if sg < 0 else c], K['ink'])
        if ks['cab'] > .05: X, Y = T(34, -26 - 16 * ks['cab']); rect(img, X - 8 * s, Y - 2, 16 * s, 16 * s, K['ink']); rect(img, X - 7 * s, Y - 1, 14 * s, 14 * s, K[c2]); rect(img, X - 5 * s, Y + 4 * s, 10 * s, 3 * s, K['bri'])
        return (*[int(v) for v in (x - 52 * s, y - 42 * s - (14 * s if ks['bra'] > .05 or ks['cab'] > .05 else 0))], int(x + 53 * s), int(y))
    for cn, a, b, gr in ordem:
        q = ease(cl(ks[gr])); am = amassa if b[1] < -60 and gr == 'pe' else 0; X, Y, w, h, an = [lerp(u, v, q) for u, v in zip(a, b)]; an += math.sin(q * math.pi) * (1.2 if X > 0 else -1.2); lado = b[0]
        if q == 1 and lado: X, Y, da = anda(X, Y, lado, gr == 'pe'); an += da
        w *= 1 - .35 * am; X += 7 * am; pts = []
        for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): du, dv = u * w / 2, v * h / 2; pts.append(T(X + du * math.cos(an) - dv * math.sin(an), Y + du * math.sin(an) + dv * math.cos(an)))
        C.poli(img, pts, K[pal[cn]], K['ink']); xs += [p[0] for p in pts]; ys += [p[1] for p in pts]
        if oco: cx, cy = T(X, Y); f = 1 - oco * .3; C.poli(img, [(cx + (p[0] - cx) * f, cy + (p[1] - cy) * f) for p in pts], K['ceu2'], K['ink'])
        elif min(w, h) > 8: cx, cy = T(X, Y); C.poli(img, [(cx + (p[0] - cx) * .8, cy + (p[1] - cy) * .8 - 1) for p in (pts[0], pts[1], ((pts[1][0] * 3 + pts[2][0]) / 4, (pts[1][1] * 3 + pts[2][1]) / 4), ((pts[0][0] * 3 + pts[3][0]) / 4, (pts[0][1] * 3 + pts[3][1]) / 4))], K[{'cor': c2, 'cor2': 'la2', 'cor0': c, 'fer': 'fer2', 'fer0': 'fer', 'vid': 'vid2'}[cn]])
    for a, b, gr in RODAS:
        q = ease(cl(ks[gr])); X, Y = lerp(a[0], b[0], q), lerp(a[1], b[1], q); 
        if q == 1: X, Y, _ = anda(X, Y, b[0], gr == 'pe')
        X, Y = T(X, Y); r = lerp(10, 8 if gr == 'bra' else 6, q) * s; disc(img, X, Y, r, K['ink']); disc(img, X, Y, r * .6, K['fer2']); disc(img, X, Y, r * .22, K['ink'])
    if sb > .9 and ks['cab'] > .9:
        X, Y = T(0, -108); w = 10 * s; rect(img, X - w / 2, Y - 2 * s, w, max(2, 3 * s), K['ink']); rect(img, X - w / 2 + s, Y - 2 * s, 3 * s, max(1, 2 * s), K['bri']); rect(img, X + w / 2 - 4 * s, Y - 2 * s, 3 * s, max(1, 2 * s), K['bri'])
        for sg in (-1, 1): X, Y = T(sg * 15, -82); disc(img, X, Y, 4 * s, K['jan'], K['ink'])
    if pilotos:
        X, Y = T(0, -82); w, h = 34 * s, 22 * s; rect(img, X - w / 2 - 1, Y - h / 2 - 1, w + 2, h + 2, K['ink']); rect(img, X - w / 2, Y - h / 2, w, h, K['vid2'])
        for q in range(pilotos): a = X + (q - (pilotos - 1) / 2) * 15 * s; disc(img, a, Y, 5.5 * s, K['ink']); disc(img, a, Y + .5 * s, 4.5 * s, K['pele']); rect(img, a - 5 * s, Y - 5.5 * s, 10 * s, 4 * s, K['ink']); rect(img, a - 6 * s, Y + 5 * s, 12 * s, 5 * s, K['ve'] if q else K['az'])
    xs += [x - 38 * s, x + 38 * s] if sb > .9 else []; ys += [y - 112 * s * sb, y]
    return (int(min(xs)), int(min(ys)), int(max(xs)), int(y))
def fumaca(img, x, y, t, n=7, r=8):
    for j in range(n): q = (t * 1.4 + j / n) % 1; disc(img, x - 34 * q + 5 * math.sin(j), y - 3 - 14 * q, r * (.4 + q * .7), K['fumo'])
def tartaruga(img, x, y, t, s=1.):
    for j, dx in enumerate((-13, 9)): a = 3 * math.sin(t * 9 + j * 2.4); rect(img, x + (dx + a) * s - 1, y - 7 * s, 8 * s, 7 * s, K['ink']); rect(img, x + (dx + a) * s, y - 7 * s, 7 * s - 1, 6 * s, K['tar'])
    m = (((xx - x) / (20 * s)) ** 2 + ((yy - y + 7 * s) / (17 * s)) ** 2 < 1) & (yy < y - 5 * s); img[m] = K['ink']; m = (((xx - x) / (19 * s - 1)) ** 2 + ((yy - y + 7 * s) / (16 * s - 1)) ** 2 < 1) & (yy < y - 6 * s); img[m] = K['cas']; [disc(img, x + d * s, y - h * s, 3.4 * s, K['cas2']) for d, h in ((-9, 12), (0, 17), (9, 12))]
    disc(img, x + 24 * s, y - 12 * s + math.sin(t * 5), 6 * s, K['tar'], K['ink']); disc(img, x + 26 * s, y - 14 * s + math.sin(t * 5), 1.4 * s, K['ink']); return (x - 21 * s, y - 25 * s, x + 31 * s, y)
def pistao(img, x0, y0, x1, y1): line(img, x0, y0, x1, y1, K['ink'], 6); line(img, x0, y0, (x0 + x1) / 2, (y0 + y1) / 2, K['ve2'], 4); line(img, (x0 + x1) / 2, (y0 + y1) / 2, x1, y1, K['fer2'], 2)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    G = GROUND + 2
    def inicio(img, tt): s.add(maquina(img, 120, G, tt + 9, 0, 'az', 1.45)); fumaca(img, 46, G, tt + 9, 6, 8)
    if cena == 'gancho':
        tl = g('levanta') - .1; tr = g('robô') - .15; tc = g('sai') - .1; tP = g('Peça') - .1; tI = g('Isso') - .1; tE = g('Existe') - .1; tR = g('Remo') - .15
        if t < tl: img = rua(t * 200); inicio(img, t); s.tremer = 0; s.humor = 'ok'
        elif t < tP:
            k = cl((t - tl) / (tr + .3 - tl)); d = tl * 200 + 60 * eout(k) + (max(0, t - tc) * 190); img = rua(d); s.humor = 'wow'; cor_ = t > tc
            s.add(maquina(img, 120, G, t, k, 'az', lerp(1.45, 1.3, k), passo=(t - tc) * 10 if cor_ else None)); s.tremer = 3 if tr + .3 < t < tr + .5 else 1 if cor_ else 0
            if tr <= t < tr + .75: s.pun = (126, 262)
        elif t < tI:
            u = (t - tP); k = .5 + .5 * math.cos(u * 3.); img = rua(400); s.add(maquina(img, 120, G, t, k, 'az', 1.35)); s.humor = 'wow'
            if g('roda') - .1 <= t < g('roda') + .8: s.pun = (120, 288)
        elif t < tE: img = rua(400); s.add(maquina(img, 166, G, t, 1, 'az', 1.2)); s.add(C.putc(img, pose_for('shrug', t - tI, t), 62, GROUND, R)[1]); s.humor = 'squint'
        elif t < tR:
            img = BG['pista'].copy(); tg = g('gente') - .15; s.add(maquina(img, 140, G, t, 1, 'la', 1.4, pilotos=2 if t > tg else 0)); s.add(C.putc(img, C.waving(t), 48, GROUND, R)[1]); s.humor = 'wow'
            if tg <= t < tg + .9: s.pun = (138, 232)
        else: img = rua(400); u = g('Uót') - .2; s.add(maquina(img, 168, G, 0, 0, 'az', .9)); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 78, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'turco':
        img = BG['oficina'].copy(); tb = t_('braços') - .2; tp = t_('portas') - .1; tc = t_('cabeça') - .1; tf = t_('carro', 1) - .1; tM = t_('Mas') - .1; tA = t_('E') - .1 if t_('E') > tM else t_('andar') - .3
        if t < tf:
            kb = .9 * ease(cl((t - tp) / .7)) if t > tp else 0; kc = ease(cl((t - tc) / .5)) if t > tc else 0; s.add(maquina(img, 134, G, 0, 0, 've', 1.45, ks=dict(pe=0, bra=kb, cab=kc))); s.humor = 'ok'
            if t < t_('Uma') - .1: s.add(panel(img, 'TURQUIA', 90, 214, acc))
            if tb < t < tp:
                for j in range(4): x = 78 + j * 34; e = 7 * math.sin(t * 6 + j); pistao(img, x, 324, x + 8, 292 - e)
                s.humor = 'wow'
            if tb + .1 <= t < tb + .9: s.pun = (134, 298)
            if tp + .3 <= t < tp + 1.: s.pun = (140, 282)
            if tc + .3 <= t < tc + .8: s.pun = (160, 276)
        elif t < tM: k = cl((t - tf) / .8); s.add(maquina(img, 134, G, 0, max(.36, k), 've', lerp(1.45, 1.35, k))); s.humor = 'wow'; s.tremer = 3 if .8 < t - tf < 1. else 0; s.add(C.putc(img, C.waving(t), 40, GROUND, R)[1]) if k == 1 else None
        elif t < tA:
            s.add(maquina(img, 150, G, 0, 1, 've', 1.35)); s.humor = 'squint'; X, Y = 150, G - 82 * 1.35; rect(img, X - 27, Y - 14, 54, 58, K['ink']); rect(img, X - 26, Y - 13, 52, 56, K['fer0']); [pistao(img, X - 20 + q * 13, Y + 38, X - 16 + q * 13, Y - 8 + 4 * math.sin(t * 6 + q)) for q in range(4)]; s.add(C.putc(img, pose_for('look', t, t) if t < t_('ninguém') else pose_for('shrug', t - t_('ninguém'), t), 48, GROUND, R)[1]); s.add(panel(img, 'SEM VAGA', 24, 226, K['vm2'])) if t_('ninguém') < t < t_('máquina') - .2 else None
            if t_('máquina') - .2 <= t < t_('máquina') + .6: s.pun = (150, 252)
        else: s.add(maquina(img, 150 + (1 if int(t * 12) % 2 else 0), G, 0, 1, 've', 1.35)); s.add(C.putc(img, C.apontar(t, tA), 48, GROUND, R)[1]); s.humor = 'squint'; t > t_('não', 1) - .1 and s.add(C.xis(img, 150, 318, 12))
    elif cena == 'japao':
        img = BG['pista'].copy(); tq = j_('quase') - .1; tl = j_('leva') - .1; tv = j_('vira') - .1; tC = j_('Como') - .1; tE = j_('E', 0) - .1 if j_('E', 0) > tC else j_('como') - .2; ta_ = j_('Ele') - .1
        if t < tv:
            s.add(maquina(img, 140, G, t, 1, 'la', 1.27, pilotos=2 if t > tl else 0)); s.add(C.putc(img, breathe(IDLE, t) if t < tq else C.apontar(t, tq), 46, GROUND, R)[1]); s.humor = 'wow'
            if t < j_('Um') - .1: s.add(panel(img, 'JAPÃO', 18, 226, acc))
            if tq < t: k = ease(cl((t - tq) / .4)); y0 = G - 143 * k; rect(img, 198, y0, 3, G - y0, K['ink']); rect(img, 192, y0, 14, 3, K['ink']); rect(img, 192, G - 3, 14, 3, K['ink']); s.add(panel(img, '3,7 M', 172, 300, acc)) if k == 1 else None
            if tl <= t < tl + .9: s.pun = (138, 240)
        elif t < tC:
            k = 1 - ease(cl((t - tv) / 1.2)); s.add(maquina(img, 136, G, t, k, 'la', lerp(1.4, 1.27, k), giro=0)); q = cl((t - tv) / 1.2); s.add(C.relogio(img, 62, 196, 22, q * math.tau, K['vm'])); s.humor = 'wow'; s.add(panel(img, '60 S', 40, 226, acc)) if t > j_('minuto') - .1 else None
        elif t < tE:
            img = rua(t * 210); s.add(maquina(img, 124, G, t, 0, 'la', 1.4)); fumaca(img, 52, G, t, 6, 7); s.humor = 'wow'; s.add(panel(img, '60 KM/H', 84, 236, acc)) if t > j_('sessenta') - .1 else None
            if j_('sessenta') <= t < j_('sessenta') + .8: s.pun = (126, 284)
        else: a = t > ta_; s.add(maquina(img, 128 + (6 * (t - ta_) if a else 0), G, t, 1, 'la', 1.3, passo=(t - ta_) * 3 if a else None, pilotos=2)); s.humor = 'wow' if a else 'squint'; s.add(panel(img, 'ANDA!' if a else '?', 40, 196, acc if a else K['white']))
    elif cena == 'passo':
        img = BG['pista'].copy(); tT = p_('Até') - .1; tP = p_('Por') - .1; tD = p_('Pra') - .1; tC = p_('Com') - .1; tt = p_('tombo') - .1; te = p_('então') - .1
        if t < tP:
            x = 92 + (t - S['passo']) * 2.2; s.add(maquina(img, x, G, t, 1, 'la', 1.25, passo=(t - S['passo']) * 1.6, pilotos=2)); s.humor = 'squint'; s.add(panel(img, '100 M/H', 150, 184, acc)) if t > p_('cem') - .1 else None
            if t > tT: s.add(tartaruga(img, lerp(20, 208, cl((t - tT) / 2.1)), GROUND + 7, t, 1.1)); s.humor = 'wow'
            if p_('tartaruga') + .1 <= t < p_('tartaruga') + .9: s.pun = (118, 296)
        elif t < tC:
            pe = t > p_('fica') - .1; s.add(maquina(img, 140, G, t, 1, 'la', 1.27, passo=0. if pe else (t - tP) * 1.6, alto=20 if pe else 7, rot=.03 * math.sin(t * 5) if pe else 0)); s.humor = 'squint' if pe else 'ok'
            if pe: C.seta(img, 154, 214, 154, 326, K['vm2'], 2); s.add(panel(img, '1 PÉ', 164, 300, acc))
            s.add(C.putc(img, C.apontar(t, tD), 46, GROUND, R)[1]) if t > tD - .5 else None
            if p_('pé') - .1 <= t < p_('pé') + .7: s.pun = (146, 294)
        elif t < te:
            u = t - tt; r_ = .05 * math.sin(t * 6) if u < 0 else min(1.48, .06 + 4.2 * u * u); s.add((40, 200, 218, GROUND)); maquina(img, 78, G, t, 1, 'la', 1.15, passo=None if u > 0 else 0., rot=r_); s.humor = 'wow' if u > 0 else 'squint'; s.tremer = 4 if .55 < u < .8 else 0; s.add(panel(img, '1,5 T', 120, 184, acc)) if u < 0 else None
            if u > .58: fumaca(img, 190, G, t, 8, 9); s.add(panel(img, 'BUM!', 130, 230, K['vm2']))
        else: s.add(maquina(img, 118 + (t - te) * 2, G, t, 1, 'la', 1.27, passo=(t - te) * 1.2, pilotos=2)); s.humor = 'ok'; s.add(panel(img, 'DEVAGARINHO', 36, 176, acc))
    elif cena == 'tamanho':
        img = rua(400); tl = z_('fica') - .1; tS = z_('Só') - .1; tC = z_('Se') - .1; tN = z_('No') - .1; tam = z_('amassa') - .15
        if t < tS: k = ease(cl((t - z_('robô') + .1) / .7)) if t > z_('robô') - .1 else 0; esc = lerp(1., 1.62, ease(cl((t - tl) / .6))) if t > tl else 1.; s.add(maquina(img, 140, G, t, k, 'az', esc if k else .9, giro=0)); s.add(C.putc(img, pose_for('lookup', t - S['tamanho'], t), 40, GROUND, .56)[1]); s.humor = 'wow'; s.tremer = 3 if tl + .5 < t < tl + .7 else 0
        elif t < tC:
            tm = z_('mesmo') - .1; b = 3 * math.sin(t * 2.4) if t < tm else 0; line(img, 60, 262 + b, 196, 262 - b, K['ink'], 6); line(img, 60, 262 + b, 196, 262 - b, K['fer2'], 3); rect(img, 124, 262, 8, 78, K['ink']); rect(img, 126, 262, 4, 78, K['fer']); rect(img, 104, GROUND - 6, 48, 6, K['ink']); s.add(maquina(img, 62, 260 + b, 0, 0, 'az', .62, giro=0)); s.add(maquina(img, 194, 260 - b, 0, 1, 'az', .62)); rect(img, 34, 260 + b, 56, 4, K['ink']); rect(img, 166, 260 - b, 56, 4, K['ink']); s.humor = 'wow' if t > tm else 'ok'
            if t > tm: s.add(panel(img, 'IGUAL', 100, 284, acc))
            if tm <= t < tm + .8: s.pun = (128, 254)
        else:
            tf = z_('fino') - .2; o = ease(cl((t - tf) / .6)) if t > tf else 0; u = t - tam; am = eout(cl(u / .2)) if u > 0 else 0; esc = lerp(1.05, 1.5, ease(cl((t - tC) / .7))); s.add(maquina(img, 154, G, t, 1, 'az', esc, oco=o * 2.3, amassa=am)); soco = P(armL=(1.55, .1, 0.), armR=(.6, .3, 1.4), chest=(.15, -.2, 0)); arma = P(armL=(.9, .3, 1.8), armR=(.7, .3, 1.2), chest=(-.1, .3, 0))
            pose = breathe(IDLE, t) if t < tN else keyp([(0, breathe(IDLE, t)), (.35, arma)], t - tN) if u < -.1 else keyp([(0, arma), (.12, soco), (9, soco)], u + .1); s.add(C.putc(img, pose, 56 if t < tN else 88, GROUND, R)[1]); s.humor = 'wow'; s.tremer = 4 if 0 < u < .2 else 0
            if tf < t < tN: s.add(panel(img, 'OCO', 34, 206, acc))
            if u > 0: s.add(panel(img, 'CREC!', 76, 208, K['vm2'])); s.pun = (136, 252) if .05 < u < .9 else None
    elif cena == 'placar':
        img = rua(400); tP = n_('possível'); hot = t < tP + .75; tv = n_('Virar') - .1; tc = n_('Correr') - .1; k = ease(cl((t - tv) / .7)) if t > tv else 0; s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else C.waving(t) if t < tc else pose_for('shrug', t - tc, t), 40, GROUND, R)[1])
        if not (tP <= t and hot): s.add(maquina(img, 196 if k > .5 else 176, G, 0, k, 'az', lerp(.9, .86, k), giro=0))
        if t >= tP: s.add(C.carimbo(img, 'POSSÍVEL', 146 if hot else 122, 236 if hot else lerp(236, 170, ease(cl((t - tP - .75) / .3))), 2, K['vd'])); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > tv: s.add(panel(img, 'VIRAR', 66, 196, K['vd'])); s.add(C.ok(img, 144, 206))
        if t > tc: s.add(panel(img, 'CORRER', 66, 230, K['vm2'])); s.add(C.xis(img, 154, 242))
    elif t >= D - LOOPEND: img = rua(ta * 200); inicio(img, ta)
    else:
        tr = l_('robô') - .5; tm = l_('levou') - .1; tE = l_('E', 1) - .1; c = l_('Comenta'); img = rua(400); 
        for x in (74, 206): rect(img, x, GROUND - 8, 4, 40, K['faixa'])
        rect(img, 222, 268, 3, 72, K['ink']); disc(img, 223, 262, 10, K['az'], K['ink']); w = tw('E', 2); draw_text(img, 'E', 224 - w // 2, 256, K['white'], 2)
        if t < tE:
            k = ease(cl((t - l_('Transformou')) / .9)) if t > l_('Transformou') else 0; s.add(maquina(img, 142, G, t, k, 'az', lerp(1.15, 1.2, k), giro=0)); s.add(C.putc(img, C.waving(t) if t < tm else pose_for('shrug', t - tm, t), 44, GROUND, R)[1]); s.humor = 'wow' if t > tm else 'ok'
            if t > tm: q = eout(cl((t - tm) / .4)); X, Y = lerp(260, 142, q), lerp(180, 244, q); rect(img, X - 24, Y - 15, 48, 32, K['ink']); rect(img, X - 23, Y - 14, 46, 30, K['papel']); w = tw('MULTA', 1); draw_text(img, 'MULTA', X - w // 2, Y - 10, K['vm'], 1); [rect(img, X - 16, Y + 1 + 5 * j, 32 - 8 * j, 2, K['cz']) for j in range(3)]
            if l_('multa') - .1 <= t < l_('multa') + .8: s.pun = (138, 250)
        else:
            s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 44, GROUND, R, yaw=0. if t >= c else None)[1]); k = .5 - .5 * math.cos((t - tE) * 2.4); q = int((t - tE) * 2.4 / math.tau) % 3; s.add(maquina(img, 144, G, t, k, ('ve', 'la', 'az')[q], 1.15, giro=0)); s.humor = 'wow'
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
