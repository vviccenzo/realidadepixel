"""Batman: a capa plana mesmo? Obra citada no nome; o Remo usa uma capa lisa nossa (sem máscara, orelhas ou símbolo)."""
from comum import *
import comum as C
C.cores(dict(ceu='#24406e', ceu2='#3c6a96', ceu3='#6aa0b8', lua='#f8f0c8', pred='#1c2648', pred2='#2c3a64', laje='#7a8698', laje2='#a4b0c0', jan='#ffc860', capa='#6a4a9a', capa2='#8c6cc0', capa0='#40285e', grama='#4a9a50', grama2='#62b464', dia='#8fd0ec', dia2='#c4ecf8', caixa='#c8935a', caixa2='#e4b880', caixa0='#8a5c34', nuv='#f4fafc'))
C.material('macacao', ['#1c3a7a', '#2f62b8', '#5a90e0', '#a0c8f8'])
DUB = C.variante('duble', {'preto2': 'macacao', 'preto': 'macacao', 'cabelo': 'macacao'})
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, v_, a_, h_, x_, n_, l_ = [_w(k) for k in ('gancho', 'voo', 'asa', 'chao', 'caixas', 'placar', 'loop')]
ACCS = dict(hook='#ffd34d', ch1='#6fe0ff', ch2='#c09aff', ch3='#ff6a5a', ch4='#ffb060', score='#ffd34d', joke='#ffd34d')
CH = dict(gancho='hook', voo='ch1', asa='ch2', chao='ch3', caixas='ch4', placar='score', loop='joke')
SEALS = {S['voo']: '1 O VOO', S['asa']: '2 A ASA', S['chao']: '3 O CHÃO', S['caixas']: '4 O POUSO'}; SD = N.SEAL_DUR
LAB = [(0, g('A') - .1, 'BATMAN', 'A CAPA PLANA?', 'white'), (g('A') - .1, g('O') - .1, 'PLANANDO', None, 'acc'), (g('O') - .1, g('Remo') - .2, 'E O POUSO?', None, 'white'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['voo'], 'MEDIDOR: WATT', None, 'acc'),
       (S['voo'] + SD, v_('planaria'), 'PULO: 150 M', None, 'white'), (v_('planaria'), v_('São'), 'PLANA: 350 M', None, 'acc'), (v_('São'), v_('Nessa'), '3 CAMPOS', None, 'acc'), (v_('Nessa'), S['asa'], 'A CAPA VOA!', None, 'acc'),
       (S['asa'] + SD, a_('Só'), 'AR EMPURRA', None, 'white'), (a_('Só'), a_('mais'), '4,7 METROS', None, 'acc'), (a_('mais'), a_('E', 1), 'MEIA ASA-DELTA', None, 'acc'), (a_('E', 1), S['chao'], 'TEM QUE CORRER', None, 'white'),
       (S['chao'] + SD, h_('E'), '110 KM/H', None, 'acc'), (h_('E'), h_('É'), 'CHEGA: 80 KM/H', None, 'acc'), (h_('É'), S['caixas'], 'ATROPELADO', None, 'white'),
       (S['caixas'] + SD, x_('em', 0), 'UM CONSEGUIU', None, 'white'), (x_('em', 0), x_('Não'), '18 MIL CAIXAS', None, 'acc'), (x_('Não'), S['placar'], 'OU PARAQUEDAS', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('parede') - .1, 'TESTE REAL', None, 'white'), (l_('parede') - .1, l_('Da'), 'PAREDE!', None, 'acc'), (l_('Da'), l_('E', 1), 'LEVA CAIXA', None, 'white'), (l_('E', 1), D - LOOPEND, 'CAPA OU BOTÃO?', None, 'acc'), (D - LOOPEND, D + 1, 'BATMAN', 'A CAPA PLANA?', 'white')]
needle = N.needle_from([(0, .5), (g('plana'), .9), (g('problema'), .4), (g('dá'), .5), (v_('planaria'), .8), (v_('acertou'), .95), (a_('metade'), .6), (h_('cento'), .3), (h_('atropelado'), .05), (x_('conseguiu'), .6), (x_('Não'), .3), (n_('parte'), .5)])
N.WATT_T0 = 0.; WXY = N.WATT_XY; N.WATT_JUMPS = [g('abre'), g('Uót'), v_('trezentos'), v_('acertou'), h_('cento'), h_('chão', 1), x_('conseguiu'), x_('dezoito'), n_('parte'), l_('parede'), l_('Comenta')]

# ---------------- cenários ----------------
def predios(im, seed, col, base, h0, h1, jan=.4, w0=24, w1=44):
    r = np.random.default_rng(seed); x = -6
    while x < AW:
        w = int(r.integers(w0, w1)); h = int(r.integers(h0, h1)); a, b = max(0, x), min(AW, x + w); im[base - h:base, a:b] = K[col]
        for wy in range(base - h + 6, base - 4, 10):
            for wx in range(x + 5, x + w - 5, 8):
                if r.random() < jan and 0 <= wx < AW - 3: rect(im, wx, wy, 3, 5, K['jan'])
        x += w + 1
def ceu():
    im = C.novo_fundo('#131c3c'); im[140:] = K['ceu']; im[200:] = K['ceu2']; im[262:] = K['ceu3']; C.estrelas(im, 90, 230, 60, 2); disc(im, 96, 196, 34, K['lua']); return im
def telhado():
    im = ceu(); predios(im, 5, 'pred2', 480, 170, 230, .3); predios(im, 9, 'pred', 480, 130, 175, .4)
    im[GROUND:, :150] = K['laje']; rect(im, 0, GROUND, 150, 5, K['laje2']); rect(im, 146, GROUND, 4, 140, K['pred']); 
    for y in range(GROUND + 14, 480, 14): rect(im, 0, y, 146, 1, K['pred2'])
    return im
def dia():
    im = C.novo_fundo('#24506e'); im[140:] = K['dia']; im[230:] = K['dia2']
    for x, y, r in ((40, 176, 12), (58, 170, 15), (78, 178, 11), (178, 214, 10), (194, 208, 13)): disc(im, x, y, r, K['nuv'])
    im[GROUND:] = K['grama']; im[GROUND:GROUND + 4] = K['grama2']; return im
BG = dict(ceu=ceu(), telhado=telhado(), dia=dia())
_far = np.zeros((AH, 540, 3), np.uint8)
def _faixa():
    a = np.zeros((AH, AW, 3), np.uint8); predios(a, 21, 'pred2', 480, 160, 225, .3); b = a.copy(); b[:] = 0; predios(b, 22, 'pred', 480, 90, 150, .5); return a, b
FA, FB = _faixa()
def cidade(img, d):                                                           # cidade rolando embaixo de quem voa (2 camadas)
    for im, v in ((FA, .35), (FB, 1.)):
        r = np.roll(im, -int(d * v), 1); m = r.any(-1); img[m] = r[m]

def capaVoo(img, cx, cy, t, k=1., s=1.):
    """capa aberta vista de lado: arco com pontas batendo no vento"""
    f = lambda i: 2 * math.sin(t * 16 + i * 1.3); q = s
    top = [(cx + 34 * q, cy - 6 * q), (cx + 16 * q, cy - 26 * k * q), (cx - 14 * q, cy - 33 * k * q), (cx - 44 * q, cy - 24 * k * q + f(0)), (cx - 66 * q, cy - 4 * q + f(1))]
    low = [(cx - 46 * q, cy - 10 * q + f(2)), (cx - 34 * q, cy + 2 * q + f(3)), (cx - 16 * q, cy - 12 * q + f(4)), (cx, cy - 2 * q), (cx + 14 * q, cy - 12 * q)]
    b = C.poli(img, top + low, K['capa'], K['ink']); C.poli(img, [(x, y + 1) for x, y in top[:4]] + [(cx - 30 * q, cy - 20 * k * q), (cx, cy - 24 * k * q), (cx + 18 * q, cy - 14 * q)], K['capa2'])
    for x, y in (top[1], top[2], top[3]): line(img, cx + 20 * q, cy - 3 * q, x, y, K['capa0'], 1)
    return b
FLY = P(armL=(2.75, .25, .1), armR=(2.6, .3, .1), legL=(-.05, .1, .15), legR=(.08, .1, .1), head=(-.55, 0, 0), chest=(-.1, 0, 0))
def voando(img, s, cx, cy, t, build=C.remo, k=1., sc=R, capa=True):
    if capa: s.add(capaVoo(img, cx, cy - 6, t, k, sc / R))
    p = dict(FLY, legL=(-.05 + .08 * math.sin(t * 7), .1, .15), legR=(.08 - .08 * math.sin(t * 7), .1, .1)); s.add(C.put(img, build, p, cx, int(cy + 14 * sc / R), scale=sc, rot=3, shadow=False, yaw=.6)[1])
def capaPe(img, x, y, t, h=62, vento=1.):
    f = lambda i: vento * (4 * math.sin(t * 5 + i) + 6); C.poli(img, [(x - 3, y - h), (x + 5, y - h), (x + 3, y - 20), (x - 6, y - 4), (x - 16 - f(0), y - 7), (x - 24 - f(1) * 1.4, y - 14 + 2 * math.sin(t * 6)), (x - 12 - f(2) * .5, y - 40)], K['capa'], K['ink'])
def capaFrente(img, cx, y, t, w):
    """de frente: asa de ponta a ponta"""
    f = 1.5 * math.sin(t * 14); L = []
    for sg in (1, -1):
        p = [(cx, y), (cx + sg * w * .28, y - 14), (cx + sg * w * .5, y - 2 + f), (cx + sg * w * .38, y + 14), (cx + sg * w * .3, y + 10), (cx + sg * w * .2, y + 30), (cx + sg * w * .1, y + 24), (cx, y + 44)]
        C.poli(img, p, K['capa'], K['ink']); line(img, cx, y + 2, cx + sg * w * .3, y + 9, K['capa0'], 1); line(img, cx, y + 2, cx + sg * w * .2, y + 28, K['capa0'], 1); line(img, cx + sg * 4, y - 1, cx + sg * w * .28, y - 12, K['capa2'], 2)
    return (cx - w / 2, y - 16, cx + w / 2, y + 46)
def caixa(img, x, y, w=20, h=16):
    rect(img, x, y, w, h, K['caixa0']); rect(img, x + 1, y + 1, w - 2, h - 2, K['caixa']); rect(img, x + 1, y + 1, w - 2, 2, K['caixa2']); rect(img, x + w // 2 - 1, y + 1, 3, h - 2, K['caixa2'])
def pilha(img, x0, x1, n, amassa=None):
    for r in range(n):
        for x in range(x0 + (r % 2) * 9, x1 - 10, 19):
            d = 0
            if amassa: d = amassa[1] * math.exp(-((x + 9 - amassa[0]) / 22) ** 2)
            caixa(img, x, GROUND - 15 * (r + 1) + int(d * (r + 1) / n))
    return (x0, GROUND - 15 * n, x1, GROUND)
def paraquedas(img, cx, cy, t):
    for sx in (-34, -14, 14, 34): line(img, cx + sx, cy - 58, cx, cy - 4, K['white'], 1)
    m = (np.hypot((xx - cx) / 1.35, yy - (cy - 56)) < 30) & (yy < cy - 56); img[m] = K['vm2']; img[m & ((xx - int(cx) + 60) // 12 % 2 == 0)] = K['white']; return (cx - 42, cy - 88, cx + 42, cy)
def vento(img, t, n=8, v=300, y0=150, y1=330):
    for j in range(n): x = 300 - (j * 61 + t * v) % 340; rect(img, x, y0 + (j * 47) % (y1 - y0), 22, 1, K['nuv'])

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena(); N.WATT_XY = WXY
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    def inicio(img, tt): capaPe(img, 98, GROUND, tt); s.add(C.putc(img, breathe(IDLE, tt), 100, GROUND, R)[1])
    if cena == 'gancho':
        tP = g('capa'); tA = g('abre'); tO = g('O'); tR = g('Remo') - .15
        if t < g('pulasse') + .1: img = BG['telhado'].copy(); inicio(img, t)
        elif t < tP:
            img = BG['telhado'].copy(); k = cl((t - g('pulasse') - .1) / (tP - g('pulasse') - .1)); x = lerp(100, 186, k); y = GROUND - 46 * math.sin(math.pi * min(1, k * 1.05)) + 10 * k * k; capaPe(img, x - 2, y, t * 2, vento=2.2); s.add(C.putc(img, pose_for('hop', t, t), x, y, R, shadow=False)[1])
        elif t < tR:
            img = BG['ceu'].copy(); cidade(img, t * 90); vento(img, t); k = eout(cl((t - tA) / .35)); y = lerp(210, 250, ease(cl((t - tP) / (tA - tP)))) - 26 * ease(cl((t - tA) / 1.)) + 4 * math.sin(t * 2)
            voando(img, s, 118, y, t, k=.15 + .85 * k); s.humor = 'wow' if t > tA and t < tO else 'ok'
            if tA <= t < tA + .9: s.pun = (112, 226)
            if t > tO: s.add(panel(img, 'E O FIM?', 40, 160, K['vm2'])); s.humor = 'squint'
        else:
            img = BG['telhado'].copy(); u = g('Uót') - .2; capaPe(img, 98, GROUND, t); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 100, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'voo':
        img = BG['dia'].copy(); bx, topo = 34, GROUND - 96; rect(img, bx - 1, topo - 1, 26, 98, K['ink']); rect(img, bx, topo, 24, 96, K['laje'])
        for wy in range(topo + 6, GROUND - 6, 11):
            for wx in range(bx + 4, bx + 20, 7): rect(img, wx, wy, 4, 6, K['b3'])
        s.add((bx - 1, topo - 1, bx + 25, GROUND)); f = lambda q: (bx + 26 + 168 * q, topo - 4 + 92 * (q ** .85) + 8 * math.sin(q * math.pi) * -1)
        tp = v_('planaria'); q = ease(cl((t - tp + .2) / 1.7))
        if t > v_('cento') - .2: C.seta(img, bx + 34, topo + 40, bx + 34, topo + 4, K['white'], 1) if t < tp else None; s.add(panel(img, '150 M', bx + 42 if t < tp else 66, topo + 30 if t < tp else 160, K['white']))
        for i in range(int(40 * q)): p = f(i / 40); rect(img, p[0], p[1], 2, 2, K['white'])
        if t < tp - .2: capaPe(img, bx + 10, topo, t, h=26, vento=.4); s.add(C.putc(img, breathe(IDLE, t), bx + 12, topo, .36, shadow=False)[1])
        elif q < 1: p = f(q); voando(img, s, p[0], p[1] - 6, t, sc=.42)
        else: s.add(C.putc(img, breathe(IDLE, t), f(1)[0] - 2, GROUND, .36)[1])
        if t > v_('trezentos'): s.add(panel(img, '350 M', 112, 226, acc))
        if v_('trezentos') <= t < v_('São') - .2: s.pun = (138, 272)
        if t > v_('São') - .1:
            for i in range(3):
                if t > v_('São') + i * .25: x = 60 + i * 50; rect(img, x, GROUND + 0, 48, 12, K['grama2'] if i % 2 else K['grama']); rect(img, x, GROUND, 48, 1, K['white']); rect(img, x + 23, GROUND, 1, 10, K['white']); rect(img, x, GROUND, 1, 10, K['white']); rect(img, x + 47, GROUND, 1, 10, K['white'])
        if t > v_('acertou') - .1: s.add(C.ok(img, 212, 214)); s.humor = 'wow'
    elif cena == 'asa':
        img = BG['ceu'].copy(); cidade(img, t * 40); y = 218 + 3 * math.sin(t * 2.4); t4 = a_('quatro'); tm = a_('mais'); tE = a_('E', 1); w = 150
        if t < tE:
            b = capaFrente(img, 124, y, t, w); s.add(b); s.add(C.putc(img, P(armL=(.2, 1.45, .1), armR=(.2, 1.45, .1), legL=(.05, .12, .15), legR=(0, .12, .2)), 124, int(y + 52), R, yaw=0., shadow=False)[1])
            if a_('ar') - .1 <= t < t4 - .4:
                for j in range(6): q = (t * 1.5 + j / 6) % 1; x = 62 + j * 25; C.seta(img, x, 330 - q * 34, x, 306 - q * 34, K['b4'], 2)
                if t > a_('embaixo') - .1: s.add(panel(img, 'AR', 44, 286, K['white']))
            if t >= t4 - .3: rect(img, 124 - w // 2, 278, w, 2, K['white']); rect(img, 124 - w // 2, 272, 2, 13, K['white']); rect(img, 122 + w // 2, 272, 2, 13, K['white']); s.add(panel(img, '4,7 M', 98 if t < tm else 36, 290, acc))
            if t4 <= t < t4 + .9: s.pun = (124, 262)
            if t > tm: rect(img, 34, 322, 180, 8, K['ink']); rect(img, 35, 323, 178, 6, K['cz2']); rect(img, 35, 323, 89, 6, acc); s.add(panel(img, 'ASA-DELTA', 112, 290, K['white'])); s.add((34, 320, 214, 331))
        else:
            img = BG['ceu'].copy(); cidade(img, t * 260); vento(img, t, 16, 700); voando(img, s, 112, 232 + int(t * 12) % 2, t, k=.8); s.tremer = 1; s.add(panel(img, 'LENTO = CAI', 40, 162, K['vm2'])) if t > a_('segura') else None
    elif cena == 'chao':
        img = BG['ceu'].copy(); tC = h_('cento'); tE = h_('E'); tA = h_('É'); tB = h_('chão', 1)
        if t < tA:
            k = cl((t - S['chao']) / (tA - S['chao'])); cidade(img, t * 220); vento(img, t, 14, 650); v = 110 * ease(cl((t - S['chao']) / (tC + .6 - S['chao']))) if t < tE else lerp(110, 80, ease(cl((t - tE) / .9)))
            if t > tE: gy = int(lerp(480, GROUND, ease(cl((t - tE) / 1.6)))); img[gy:] = K['asf'] if 'asf' in K else K['st0']; rect(img, 0, gy, AW, 4, K['laje2'])
            voando(img, s, 108, lerp(210, 262, k), t, k=.8); s.add(panel(img, f'{int(v)} KM/H', 40, 160, acc)); s.humor = 'wow'; s.tremer = 1
        else:
            img[GROUND:] = K['st0']; cidade(img, 90); img[GROUND:] = K['st0']; rect(img, 0, GROUND, AW, 4, K['laje2']); k = cl((t - tA) / (tB - tA - .1)); hit = t > tB - .1
            if not hit: voando(img, s, lerp(40, 116, k), lerp(200, GROUND - 26, k * k), t, k=.8); s.add(panel(img, '80 KM/H', 40, 160, acc))
            else:
                u = t - tB + .1; C.poli(img, [(70, GROUND - 2), (96, GROUND - 16), (140, GROUND - 14), (168, GROUND - 2)], K['capa'], K['ink']); s.add(C.put(img, C.remo, dict(FLY, head=(-.2, 0, 0)), 122, GROUND + 2, scale=R, rot=3, shadow=False, yaw=.6)[1])
                for j in range(8): a = math.pi * (j + .5) / 8; q = cl(u / .7); disc(img, 120 + math.cos(a) * 70 * q, GROUND - 2 - math.sin(a) * 34 * q, max(1, 7 * (1 - q)), K['laje2']) if q < 1 else None
                for j in range(4): a = t * 4 + j * 1.57; rect(img, 158 + 16 * math.cos(a), 296 + 5 * math.sin(a), 3, 3, K['am2'])
                s.tremer = 3 if u < .3 else 0; s.humor = 'squint'
                if u < .8: s.pun = (120, 300)
    elif cena == 'caixas' and t < x_('Não'):
        img = BG['dia'].copy(); tU = x_('saltou'); tP = x_('pousou'); tE = x_('em', 0); tI = tE + .35
        if t < tU:
            s.add(pilha(img, 60, 214, 2)); s.add(C.putc(img, pose_for('look', t, t) if t < x_('Um') else C.waving(t), 40 if t < x_('Um') else 130, GROUND if t < x_('Um') else GROUND - 30, R, build=C.remo if t < x_('Um') else DUB)[1])
            if t < x_('Um'): s.add(panel(img, 'POUSO?', 96, 210, acc))
            else: s.add(C.ok(img, 184, 230)); s.humor = 'wow'
        else:
            s.add(pilha(img, 74, 224, 5, (150, 34 * ease(cl((t - tI) / .15))) if t > tI else None)); k = cl((t - tU) / (tI - tU)); x = lerp(20, 150, k); y = lerp(204, GROUND - 72, k ** 1.6)
            if t < tU + 1.6: hx_ = 60 - (t - tU) * 40; rect(img, hx_, 158, 34, 13, K['cz0']); rect(img, hx_ - 18, 161, 20, 4, K['cz0']); rect(img, hx_ + 22, 160, 9, 6, K['b4']); rect(img, hx_ + 14 - (22 if int(t * 12) % 2 else 8), 153, 44 if int(t * 12) % 2 else 16, 2, K['ink'])
            if t < tI:
                C.poli(img, [(x + 26, y - 4), (x - 4, y - 20), (x - 40, y - 2), (x - 6, y + 6)], hx('#5a90e0'), K['ink']); voando(img, s, x, y, t, build=DUB, capa=False)
            else:
                u = t - tI
                if u < 1.6:
                    for j in range(9): a = math.pi * (j + .5) / 9; r_ = 80 * min(u, 1.2); caixa(img, 140 + math.cos(a) * r_, GROUND - 60 - math.sin(a) * 90 * u + 90 * u * u, 14, 12)
                if u > .7: s.add(C.putc(img, C.waving(t), 150, GROUND - 42, R, build=DUB, shadow=False)[1]); s.add(pilha(img, 74, 224, 3)) if False else None
                s.tremer = 3 if u < .25 else 0; s.humor = 'wow'
                if u < .7: s.pun = (150, 262)
                if t > x_('dezoito') - .1: s.add(panel(img, '18.600', 34, 172, acc)); caixa(img, 100, 176, 16, 13)
    elif cena == 'caixas':
        img = BG['dia'].copy(); k = cl((t - x_('Não')) / 4.4); y = lerp(284, GROUND, ease(k)); x = 118 + 10 * math.sin(t * 1.6) * (1 - k); s.add(paraquedas(img, x, y - 52, t) if k < 1 else None); s.add(C.putc(img, P(armL=(2.7, .3, .3), armR=(2.7, .3, .3), legL=(.3 + .1 * math.sin(t * 3), .1, .3), legR=(.1, .1, .3)) if k < 1 else C.waving(t), x, y, R, shadow=k >= 1)[1])
        if t > x_('leva'): s.add(C.ok(img, 190, 210))
    elif cena == 'placar':
        img = BG['telhado'].copy(); tP = n_('parte'); hot = t < tP + .75; capaPe(img, 44, GROUND, t); s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - n_('pouso'), t) if t > n_('pouso') else pose_for('recoil', t - tP, t), 46, GROUND, R)[1])
        if t >= tP:
            s.add(C.carimbo(img, 'EM PARTE', 150 if hot else 128, 236 if hot else lerp(236, 172, ease(cl((t - tP - .75) / .3))), 2 if hot else 3)); s.humor = 'wow'
            if hot: s.pun = (150, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('voa') - .1: s.add(panel(img, 'VOAR', 90, 214, K['vd'])); s.add(C.ok(img, 184, 224))
        if t > n_('pouso') - .1: s.add(panel(img, 'POUSO', 90, 256, K['vm2'])); s.add(C.xis(img, 184, 266)); s.humor = 'squint'
    elif t >= D - LOOPEND: img = BG['telhado'].copy(); inicio(img, ta)
    else:
        img = BG['ceu'].copy(); tW = l_('parede') + .1; tD = l_('Da'); px = 172
        d = min(t, tW) * 200; cidade(img, d); px = lerp(420, 168, cl((t - l_('planou')) / (tW - l_('planou')))) if t < tW else 168
        rect(img, px - 2, 140, AW, 340, K['ink']); rect(img, px, 140, AW, 340, K['laje'])
        for wy in range(150, 470, 34):
            for wx in range(int(px) + 14, AW, 34): rect(img, wx, wy, 20, 22, K['ink']); rect(img, wx + 1, wy + 1, 18, 20, K['jan'])
        if t < l_('Pulou') or t < tW: vento(img, t); voando(img, s, 104, 236 + 5 * math.sin(t * 2.4), t)
        else:                                                                 # grudado na parede, escorrega até as caixas do Watt
            u = t - tW; slide = ease(cl((t - tD - 1.) / 1.6)); y = lerp(272, GROUND - 28 if t > tD else 280, slide) + (3 * u if u < 2 else 6) * (1 - slide)
            if t > tD - .3: img[GROUND:] = K['st0']; rect(img, 0, GROUND, AW, 4, K['laje2']); s.add(pilha(img, 66, 166, 2))
            if t < l_('você') or slide < 1:
                C.poli(img, [(160, y - 66), (150, y - 60), (128, y - 30 + 2 * math.sin(t * 5)), (118, y - 8), (150, y - 12), (160, y - 20)], K['capa'], K['ink']); s.add(C.putc(img, P(armL=(2.6, .9, .4), armR=(2.6, .9, .4), legL=(.1, .7, .3), legR=(.1, .7, .3), chest=(-.05, 0, 0), head=(-.1, 0, 0)), 150, y, R, shadow=False, yaw=1.35)[1])
            else: c = l_('Comenta'); capaPe(img, 116, GROUND - 28, t, vento=.3); s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 118, GROUND - 28, R, yaw=0., shadow=False)[1])
            s.tremer = 3 if u < .3 else 0; s.humor = 'squint' if t < tD else 'wow'
            if u < .9: s.pun = (140, 236)
            if t > l_('Uót') - .2 and t < D - 1.3: q = ease(cl((t - l_('Uót') + .2) / .5)); N.WATT_XY = (int(lerp(WXY[0], 44, q)), int(lerp(WXY[1], GROUND - 24, q)))
            if t > l_('pulava') and t < l_('Comenta'): s.add(panel(img, 'CAPA?', 34, 160, K['roxo2'] if 'roxo2' in K else acc) if t < l_('ou') else panel(img, 'ELEVADOR?', 34, 160, K['vd']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
