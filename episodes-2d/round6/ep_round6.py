"""Round 6: dá pra passar na ponte de vidro? Obra citada no nome; ponte, cenário e fila nossos (sem uniforme, máscara ou símbolo da série)."""
from comum import *
import comum as C
C.cores(dict(ceu='#5a5a9c', ceu2='#7474b8', ceu3='#46467e', cort='#8c5a94', cort2='#a874ac', luz='#ffe49a', viga='#d89a4c', viga2='#f4c47c', viga0='#8a5a2c', abis='#1c1a38', abis2='#2a2850', vid='#a4e0ec', vid2='#dcf8fc', vid0='#5ca4c0', lab='#cfe0dc', lab2='#b0c8c4', azj='#dcecf0', azj2='#b8d4dc', fogo='#ff8a3c', fogo2='#ffd060', frio='#6cc4ff', moeda='#f4c43c', moeda2='#fff09c', moeda0='#a87818', arco1='#e878c8', arco2='#78e8a8', arco3='#f4e070', p1='#e06060', p2='#60a0e0', p3='#70c070', p4='#e0a050', pele='#e0a878'))
S = ST; R = .84
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, f_, v_, k_, n_, l_ = [_w(k) for k in ('gancho', 'sorte', 'fila', 'vidro', 'truque', 'placar', 'loop')]
ACCS = dict(hook='#ff8ad0', ch1='#ffd34d', ch2='#7ee08a', ch3='#6fd8ff', ch4='#ff9a5a', score='#ffd34d', joke='#ff8ad0')
CH = dict(gancho='hook', sorte='ch1', fila='ch2', vidro='ch3', truque='ch4', placar='score', loop='joke')
SEALS = {S['sorte']: '1 A SORTE', S['fila']: '2 A FILA', S['vidro']: '3 O VIDRO', S['truque']: '4 O TRUQUE'}; SD = N.SEAL_DUR; T1, T2 = 'ROUND 6', 'A PONTE DE VIDRO'
LAB = [(0, g('Dá') - .1, T1, T2, 'white'), (g('Dá') - .1, g('Remo') - .2, 'DÁ PRA PASSAR?', None, 'acc'), (g('Remo') - .2, g('Uót') - .2, 'COBAIA: REMO', None, 'white'), (g('Uót') - .2, S['sorte'], 'MEDIDOR: WATT', None, 'acc'),
       (S['sorte'] + SD, a_('Acertar', 1), 'CARA OU COROA', None, 'white'), (a_('Acertar', 1), a_('Ser'), '18 SEGUIDOS', None, 'acc'), (a_('Ser'), S['fila'], 'PÉSSIMO LUGAR', None, 'white'),
       (S['fila'] + SD, f_('Na'), 'QUEM VEM ATRÁS', None, 'white'), (f_('Na'), f_('Ou'), '9 CAEM, 7 PASSAM', None, 'acc'), (f_('Ou'), S['vidro'], 'SEJA O ÚLTIMO', None, 'white'),
       (S['vidro'] + SD, v_('Ele'), 'VIDRO TEMPERADO', None, 'white'), (v_('Ele'), v_('A'), 'QUENTE E FRIO', None, 'acc'), (v_('A'), S['truque'], 'BEM MAIS FORTE', None, 'white'),
       (S['truque'] + SD, k_('Mas'), 'MARCA ESCONDIDA', None, 'white'), (k_('Mas'), k_('Na'), 'ÓCULOS DE SOL!', None, 'acc'), (k_('Na'), S['placar'], 'A RESPOSTA', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('errado') - .1, 'TESTE REAL', None, 'white'), (l_('errado') - .1, l_('E', 1), 'NO ESCURO...', None, 'acc'), (l_('E', 1), D - LOOPEND, 'E VOCÊ?', None, 'acc'), (D - LOOPEND, D + 1, T1, T2, 'white')]
needle = N.needle_from([(0, .5), (g('Pulou'), .15), (g('truque'), .6), (a_('Metade'), .5), (a_('duzentas'), .03), (f_('sete'), .45), (f_('último'), .7), (v_('forte'), .6), (k_('aparecem'), .85), (n_('possível'), .8)])
N.WATT_T0 = 0.; N.WATT_JUMPS = [g('quebra'), g('caiu'), g('Uót'), a_('duzentas'), a_('péssimo'), f_('nove'), v_('forte'), k_('aparecem'), n_('possível'), l_('errado'), l_('Comenta')]

# ---------------- cenários ----------------
def arena():
    im = C.novo_fundo('#2c1c3c'); im[140:] = K['ceu']; im[(xx % 46 < 20) & (yy > 140)] = K['ceu2']
    for x in range(-10, AW, 46):
        m = (yy > 140) & (yy < 164 + 10 * np.sin((xx - x) / 46. * math.pi)) & (xx >= x) & (xx < x + 46); im[m] = K['cort']; im[m & (xx % 12 < 4)] = K['cort2']
    return im
def lab():
    im = C.novo_fundo('#24383e'); im[140:] = K['lab']; im[(yy > 140) & (yy < GROUND) & ((yy % 22 == 0) | (xx % 30 == 0))] = K['lab2']; im[GROUND:] = K['st0']; im[GROUND:GROUND + 3] = K['st1']; return im
def banheiro():
    im = C.novo_fundo('#1c3a48'); im[140:] = K['azj']; im[(yy > 140) & (yy < GROUND) & ((yy % 16 == 0) | (xx % 16 == 0))] = K['azj2']; im[GROUND:] = K['azj2']; im[GROUND:GROUND + 3] = K['vid0']; return im
BG = dict(arena=arena(), lab=lab(), banheiro=banheiro())
YF, YN, PW = 292, 316, 46   # chão da faixa de trás, da frente e largura de cada par
def lampadas(img, t):
    for i, x in enumerate(range(6, AW, 23)): disc(img, x, 176 + 5 * math.sin(i * 1.7), 3, K['luz'] if (i + int(t * 3)) % 3 else K['viga'], K['ink'])
def placa(img, x, fr, est, t=0, u=9.):
    """uma placa; fr = 1 faixa da frente; est: 'ok','quebrada','marca','verde'"""
    y = (YN if fr else YF) - 5; h = 14; sk = 7; p = [(x + 4 + sk, y - h / 2), (x + PW - 4 + sk, y - h / 2), (x + PW - 4 - sk + 3, y + h / 2), (x + 4 - sk + 3, y + h / 2)]
    if est == 'quebrada':
        for j in range(7): q = [(0, 0), (9, 0), (4, 5)]; ox = x + 4 + j * 5.6; C.poli(img, [(ox, y - h / 2 + (0 if j % 2 else h - 4)), (ox + 6, y - h / 2 + (0 if j % 2 else h - 4)), (ox + 3, y - h / 2 + (5 if j % 2 else h - 8))], K['vid0'])
        if u < 1.2:
            for j in range(16): a = j * 2.4; X = x + PW / 2 + math.cos(a) * (6 + 40 * u) * (j % 3 + 1) / 3; Y = y - 30 * u * (j % 4) / 3 + 150 * u * u; Y < 338 and C.poli(img, [(X, Y), (X + 5, Y + 2), (X + 1, Y + 5)], K['vid2'])
        return
    C.poli(img, p, K['vd'] if est == 'verde' else K['vid'], K['ink']); C.poli(img, [(x + 12 + sk, y - 5), (x + 18 + sk, y - 5), (x + 12, y + 5), (x + 6, y + 5)], K['vid2']); rect(img, x + 6 - sk, y + h / 2, PW - 8, 2, K['vid0'])
    if est == 'marca':
        for i in range(5):
            for j in range(2): disc(img, x + 10 + i * 7 + (3 if j == 0 else 0), y - 3 + j * 6, 2, K[('arco1', 'arco2', 'arco3')[(i + j) % 3]])
def ponte(img, t, d, est={}, us={}):
    """a ponte de lado, com duas faixas; d = quanto já andou"""
    img[(yy > 324)] = K['abis']; img[(yy > 300) & (yy <= 324)] = K['abis2']; i0 = int(d // PW) - 1
    for x in range(-(int(d) % 92) - 92, AW, 92): rect(img, x + 40, 324, 6, 60, K['viga0'])
    for y in (YF - 15, YF + 5, YN + 4): rect(img, 0, y, AW, 4, K['ink']); rect(img, 0, y + 1, AW, 2, K['viga2'])
    for i in range(i0, i0 + 9): x = i * PW - d; line(img, x + 6, YF - 13, x - 7, YN + 5, K['viga'], 3)
    for fr in (0, 1):
        for i in range(i0, i0 + 9): placa(img, i * PW - d, fr, est.get((i, fr), 'ok'), t, us.get((i, fr), 9.))
def frente(img): img[338:] = K['abis']; rect(img, 0, 336, AW, 3, K['ink']); rect(img, 0, 337, AW, 1, K['viga2'])
def pulo(img, s, x, fr0, fr1, q, t, build=remo, h=26):
    """Remo pulando de uma placa pra outra; q 0..1"""
    y = lerp(YN if fr0 else YF, YN if fr1 else YF, q) - h * math.sin(math.pi * q); inf, bb = C.putc(img, pose_for('hop', t, t) if 0 < q < 1 else breathe(IDLE, t), x, y - 3, R, build=build, shadow=False); s.add((bb[0], bb[1], bb[2], min(bb[3], 340))); return bb
def oculos(img, bb):
    x, y = (bb[0] + bb[2]) / 2 + 2, bb[1] + 9; rect(img, x - 5, y - 1, 13, 5, K['ink']); rect(img, x + 3, y, 4, 2, K['vid0']); rect(img, x - 3, y, 3, 2, K['vid0'])
def oculosg(img, cx, cy, sc=1.):
    for sg in (-1, 1): C.poli(img, [(cx + sg * 4 * sc, cy - 9 * sc), (cx + sg * 30 * sc, cy - 10 * sc), (cx + sg * 27 * sc, cy + 8 * sc), (cx + sg * 10 * sc, cy + 9 * sc)], K['st0'], K['ink']); C.poli(img, [(cx + sg * 17 * sc - 5 * sc, cy - 7 * sc), (cx + sg * 17 * sc + 1 * sc, cy - 7 * sc), (cx + sg * 17 * sc - 5 * sc, cy + 5 * sc), (cx + sg * 17 * sc - 8 * sc, cy + 5 * sc)], K['vid0'])
    rect(img, cx - 5 * sc, cy - 8 * sc, 10 * sc, 3 * sc, K['ink']); return (cx - 31 * sc, cy - 11 * sc, cx + 31 * sc, cy + 10 * sc)
def boneco(img, x, y, i, t, sc=1., cinza=False):
    b = 1 if int(t * 4 + i * .7) % 2 else 0; c = K['cz'] if cinza else K[('p1', 'p2', 'p3', 'p4')[i % 4]]; w, h = 5 * sc, 13 * sc
    rect(img, x - w - 1, y - h - 7 * sc - b, 2 * w + 2, h + 1, K['ink']); rect(img, x - w, y - h - 6 * sc - b, 2 * w, h - 1, c); rect(img, x - w, y - 7 * sc, 4 * sc, 7 * sc, K['ink']); rect(img, x + w - 4 * sc, y - 7 * sc, 4 * sc, 7 * sc, K['ink']); disc(img, x, y - h - 11 * sc - b, 5 * sc, K['cz2'] if cinza else K['pele'], K['ink']); rect(img, x - 5 * sc, y - h - 16 * sc - b, 10 * sc, 4 * sc, K['ink']); return (x - w - 1, y - h - 17 * sc, x + w + 1, y)
def moeda(img, cx, cy, r, a):
    w = max(2, abs(math.cos(a)) * r); m = ((xx - cx) / (w + 2)) ** 2 + ((yy - cy) / (r + 2)) ** 2 < 1; img[m] = K['ink']; m = ((xx - cx) / w) ** 2 + ((yy - cy) / r) ** 2 < 1; img[m] = K['moeda']; m = ((xx - cx) / (w * .78)) ** 2 + ((yy - cy) / (r * .78)) ** 2 < 1; img[m] = K['moeda2'] if math.cos(a) > 0 else K['moeda0']
    if w > r * .6: C.ok(img, cx, cy) if math.cos(a) > 0 else C.xis(img, cx, cy, 8)
    return (cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2)
CAM = [0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0]
def mapa(img, t, n, y=212, marca=False, todos=False):
    """a ponte vista de cima: 18 pares; n = pulos já feitos"""
    rect(img, 34, y - 4, 188, 50, K['ink']); rect(img, 35, y - 3, 186, 48, K['abis2'])
    for i in range(18):
        for fr in (0, 1):
            x = 38 + i * 10; yy_ = y + fr * 23; bom = CAM[i] == fr; c = K['vd'] if (i < n and bom) else K['vid']; rect(img, x, yy_, 8, 19, c); rect(img, x + 1, yy_ + 1, 2, 5, K['vid2'])
            if marca and bom: [disc(img, x + 4, yy_ + 4 + q * 6, 1.6, K[('arco1', 'arco3', 'arco1')[q]]) for q in range(3)]
    if 0 < n <= 18: i = int(math.ceil(n)) - 1; x = 42 + i * 10; Y = y + CAM[i] * 23 + 8 - 6 * abs(math.sin(n * math.pi)); disc(img, x, Y, 5, K['ink']); disc(img, x, Y, 3, K['am2'])
    return (34, y - 4, 222, y + 46)
def vidraca(img, x, y, w, h, marca=0., cor='vid'):
    rect(img, x - 2, y - 2, w + 4, h + 4, K['ink']); rect(img, x, y, w, h, K[cor]); C.poli(img, [(x + w * .2, y), (x + w * .38, y), (x + w * .12, y + h), (x, y + h), (x, y + h * .9)], K['vid2'])
    if marca > 0:
        for j in range(int(h // 14)):
            for i in range(int(w // 14)):
                if (i + j) / (w / 14 + h / 14) < marca: X, Y = x + 9 + i * 14 + (j % 2) * 3, y + 9 + j * 14; disc(img, X, Y, 5, K[('arco1', 'arco3', 'arco2')[(i + j) % 3]]); disc(img, X, Y, 2.5, K['vid0'])
    return (x - 2, y - 2, x + w + 2, y + h + 2)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena()
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    VEL = PW / .9
    def corrida(img, tt, est={}, us={}):
        """Remo avança um par a cada 0,9 s; volta o par em que está"""
        i = math.floor(tt / .9); q = tt / .9 - i; qq = cl(q / .55); d = (i + ease(qq)) * PW - 70; ponte(img, tt, d, est, us); lampadas(img, tt); pulo(img, s, 70 + PW / 2 + 2, CAM[i % 18], CAM[(i + 1) % 18], qq if qq < 1 else 1, t); return i, d
    if cena == 'gancho':
        tU = g('Um') - .1; tP = g('Pulou') - .1; tD = g('Dá') - .1; tV = g('Dá', 1) - .1; tR = g('Remo') - .15; tt = min(t, tU)
        if t < tP:
            img = BG['arena'].copy(); tq = g('quebra') - .1; i, d = corrida(img, tt)
            if t > tU:
                i1 = math.floor(tU / .9) + 2; est = {(i1, 0): 'verde' if t > g('aguenta') - .1 else 'ok'}; us = {}
                if t > tq: est[(i1, 1)] = 'quebrada'; us[(i1, 1)] = t - tq
                img = BG['arena'].copy(); s.occ = []; i, d = corrida(img, tt, est, us); X = i1 * PW - d + PW / 2
                if t > g('aguenta') - .1: s.add(C.ok(img, X + 8, YF - 22)) 
                if t > tq: s.tremer = 3 if t < tq + .25 else 0; s.humor = 'wow'
                if tq + .5 < t: s.add(C.xis(img, X, YN - 5, 7))
                if tq <= t < tq + .8: s.pun = (X - 8, 290)
            frente(img)
        elif t < tD:
            u = t - tP; img = BG['arena'].copy(); cai = g('errado') - tP; est = {(2, 1): 'quebrada'} if u > cai else {}; ponte(img, t, 0, est, {(2, 1): u - cai}); lampadas(img, t); q = cl(u / cai)
            if u < cai: pulo(img, s, lerp(1.5 * PW, 2.5 * PW, q), 0, 1, max(.01, min(.99, q)), t)
            else: v = u - cai; y = YN - 3 + 150 * v * v; y < 460 and C.putc(img, pose_for('recoil', v, t), 2.5 * PW, y, R, shadow=False); s.humor = 'wow'; s.tremer = 3 if v < .25 else 0
            frente(img)
            if cai + .1 <= u < cai + .9: s.pun = (118, 292)
            if u > cai + .9: s.add(panel(img, 'AAAAH', 90, 300, K['vm2']))
        elif t < tR:
            img = BG['arena'].copy(); lampadas(img, t); s.add(mapa(img, t, 0, 206)); rect(img, 0, GROUND, AW, 140, K['abis2']); rect(img, 0, GROUND, AW, 3, K['viga2'])
            s.add(C.putc(img, pose_for('shrug', t - tD, t) if t < tV else C.waving(t), 64, GROUND, R)[1]); s.humor = 'squint' if t < tV else 'ok'
            if t > g('truque') - .15: s.add(oculosg(img, 150, 294, 1.1)); s.humor = 'wow'
            if g('truque') - .1 <= t < g('truque') + .7: s.pun = (150, 290)
        else: img = BG['arena'].copy(); lampadas(img, t); rect(img, 0, GROUND, AW, 140, K['abis2']); rect(img, 0, GROUND, AW, 3, K['viga2']); u = g('Uót') - .2; s.add(vidraca(img, 150, 264, 54, 74)); s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 86, GROUND, R)[1]); s.humor = 'wow' if t > u else 'ok'
    elif cena == 'sorte':
        tc = a_('cada') - .1; t1 = a_('Acertar') - .1; t2 = a_('Acertar', 1) - .1; t3 = a_('Ser') - .1; t18 = a_('dezoito') - .1
        img = BG['lab'].copy()
        if t < tc: s.add(mapa(img, t, 0, 196)); s.add(C.putc(img, C.apontar(t, S['sorte']), 70, GROUND, R)[1]); s.add(panel(img, '18 PULOS', 118, 280, acc)) if t > t18 else None
        elif t < t2:
            s.add(C.putc(img, pose_for('lookup', t - tc, t), 62, GROUND, R)[1]); para = a_('Metade') - .1; u = t - tc; a = u * 11 if t < para else round(((para - tc) * 11) / math.tau) * math.tau; y = 236 - 34 * abs(math.sin(u * 2.2)) if t < para else 236; s.add(moeda(img, 150, y, 26, a)); s.humor = 'ok'
            if t > para: s.add(panel(img, '1 EM 2', 124, 276, acc)); s.humor = 'wow'
            if para <= t < para + .8: s.pun = (146, 252)
        elif t < t3:
            t0 = a_('seguidos'); t1_ = a_('mil') - .3; n = 18 * cl((t - t0) / (t1_ - t0)); k = int(math.ceil(n)); s.add(mapa(img, t, n, 184)); v = 2 ** k if k else 1; tx = f'{v:,}'.replace(',', '.'); s.add(panel(img, '1 CHANCE EM', 128 - (tw('1 CHANCE EM', 2) + 10) // 2, 250, K['white'])); w = tw(tx, 4); rect(img, 128 - w // 2 - 6, 274, w + 12, 38, K['ink']); draw_text(img, tx, 128 - w // 2, 279, acc, 4); s.add((128 - w // 2 - 6, 274, 128 + w // 2 + 6, 312)); s.humor = 'wow' if k > 9 else 'ok'; s.tremer = 2 if n >= 18 and t < t1_ + .3 else 0
        else:
            img = BG['arena'].copy(); ponte(img, t, 0); lampadas(img, t); rect(img, 0, YF - 16, 104, 60, K['ink']); rect(img, 0, YF - 15, 103, 60, K['viga0']); rect(img, 0, YF - 15, 103, 4, K['viga2'])
            for i in range(3): s.add(boneco(img, 14 + i * 20, YN - 12, i, t, 1.3))
            s.add(C.putc(img, C.tremble(pose_for('look', t, t), t, .07), 86, YN - 12, R)[1]); frente(img); s.humor = 'squint'; s.add(panel(img, 'PRIMEIRO!', 100, 216, K['vm2'])) if t > a_('primeiro') - .1 else None
    elif cena == 'fila':
        tM = f_('Na') - .1; tO = f_('Ou') - .1
        if t < tM:
            img = BG['arena'].copy(); tv = f_('quebrou') - .2; tp = f_('pula') - .1; q = cl((t - tp) / .6) if t > tp else 0; ponte(img, t, 0, {(3, 1): 'quebrada', (3, 0): 'verde' if q >= 1 else 'ok'}); lampadas(img, t); s.add(boneco(img, .5 * PW, YN - 4, 1, t, 1.3)); pulo(img, s, lerp(2.5 * PW, 3.5 * PW + 4, q), 1, 0, q, t); frente(img); s.humor = 'wow' if t > tv else 'ok'
            if tv < t < tp + .6: C.seta(img, 3.5 * PW, 236, 3.5 * PW, 296, K['vm2'], 2)
            if q >= 1: s.add(C.ok(img, 3.5 * PW + 34, 270))
            if tv <= t < tp: s.pun = (150, 288)
        elif t < tO:
            img = BG['lab'].copy(); tn = f_('nove') - .1; ts = f_('sete') - .1
            for i in range(16):
                r_, c = divmod(i, 8); x = 44 + c * 23; y = 232 + r_ * 62; cai = i < 9; u = t - tn - i * .07
                if cai and u > 0:
                    if u < .9: boneco(img, x + 3 * math.sin(u * 20), y + 70 * u * u, i, t, 1.5, True) if y + 70 * u * u < 338 else None
                    if u > .3: C.xis(img, x, y - 14, 6)
                else: bb = boneco(img, x, y - (6 * abs(math.sin(t * 7 + i)) if t > ts and not cai else 0), i, t, 1.5)
            s.add((32, 188, 220, 296)); s.humor = 'wow'
            if t > tn: s.add(panel(img, '9 CAEM', 40, 308, K['vm2']))
            if t > ts: s.add(panel(img, '7 PASSAM', 124, 308, K['vd']))
        else:
            img = BG['arena'].copy(); lampadas(img, t); rect(img, 0, GROUND, AW, 140, K['viga0']); rect(img, 0, GROUND, AW, 4, K['viga2']); tl = f_('último') - .1
            for i in range(6): s.add(boneco(img, 92 + i * 24, GROUND, i, t, 1.8))
            x = 50; s.add(C.putc(img, C.waving(t) if t > tl else breathe(IDLE, t), x, GROUND, R)[1]); s.humor = 'wow' if t > tl else 'ok'
            if t > tl: s.add(panel(img, 'O ÚLTIMO', 26, 226, acc)); C.seta(img, 50, 250, 50, 262, acc, 2)
            s.add(panel(img, '1º', 0, 0, acc)) if False else None
            if tl <= t < tl + .8: s.pun = (78, 276)
    elif cena == 'vidro':
        tE = v_('Ele') - .1; tA = v_('A') - .1; tF = v_('ele') - .1
        if t < tE:
            img = BG['banheiro'].copy(); rect(img, 150, 178, 5, 40, K['cz']); rect(img, 118, 176, 36, 5, K['cz']); rect(img, 112, 178, 16, 6, K['cz0'])
            for j in range(18): x = 106 + (j * 7) % 28; y = 186 + ((t * 150 + j * 31) % 150); rect(img, x, y, 1, 7, K['frio'])
            m = (xx > 84) & (xx < 176) & (yy > 190) & (yy < GROUND); C.mistura(img, m, K['vid'], .45); [line(img, 100 + q * 26, 330, 122 + q * 26, 200, K['vid2'], 2) for q in range(3)]; rect(img, 82, 188, 96, 3, K['cz0']); rect(img, 82, 188, 3, 152, K['cz0']); rect(img, 176, 188, 3, 152, K['cz0']); disc(img, 168, 266, 3, K['ink']); s.add((82, 188, 179, 340)); s.add(C.putc(img, C.apontar(t, v_('temperado')), 56, GROUND, R)[1]); s.humor = 'wow' if t > v_('boxe') else 'ok'
            if v_('boxe') - .1 <= t < v_('boxe') + .8: s.pun = (138, 256)
        elif t < tA:
            img = BG['lab'].copy(); tc = v_('esfriado') - .1; k = cl((t - tc) / .5) if t > tc else 0
            rect(img, 86, 290, 100, 10, K['ink']); rect(img, 92, 300, 6, 40, K['ink']); rect(img, 174, 300, 6, 40, K['ink']); s.add(vidraca(img, 106, 208, 60, 80, 0, 'fogo' if k < .5 else 'vid')); s.humor = 'wow'
            for j in range(7):
                if k == 0: h = 12 + 9 * abs(math.sin(t * 9 + j * 1.3)); x = 92 + j * 14; C.poli(img, [(x, 334), (x + 6, 334 - h * 1.6), (x + 12, 334)], K['fogo']); C.poli(img, [(x + 3, 334), (x + 6, 334 - h * .8), (x + 9, 334)], K['fogo2'])
                else:
                    for sg in (-1, 1): q = (t * 3 + j * .29) % 1; x = 136 + sg * (96 - 60 * q); y = 214 + j * 11; rect(img, x - 3, y, 7, 2, K['frio'])
            s.add(panel(img, '620 GRAUS', 0, 0, acc)) if False else None; s.add(panel(img, 'QUENTE' if k == 0 else 'FRIO!', 40, 180, K['fogo'] if k == 0 else K['frio'])); s.tremer = 2 if 0 < k < .6 else 0
            if tc <= t < tc + .55: s.pun = (136, 250)
        elif t < tF:
            img = BG['lab'].copy(); u = t - tA; te = v_('espremida') - .15; p = 5 * abs(math.sin(u * 5)) if t > te else 0; x0, y0, w, h = 78, 214, 108, 90; rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['ink']); rect(img, x0, y0, w, h, K['vid0']); rect(img, x0 + 14, y0 + 14, w - 28, h - 28, K['vid2']); s.add((x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2))
            if t > te:
                for q in (.2, .5, .8): C.seta(img, x0 + w * q, y0 - 24 + p, x0 + w * q, y0 + 5 + p, acc, 2); C.seta(img, x0 + w * q, y0 + h + 24 - p, x0 + w * q, y0 + h - 5 - p, acc, 2)
                C.seta(img, x0 - 26 + p, 259, x0 + 5 + p, 259, acc, 2); C.seta(img, x0 + w + 26 - p, 259, x0 + w - 5 - p, 259, acc, 2); s.humor = 'squint'
            s.add(panel(img, 'CASCA', 102, 250, acc)) if False else None; w_ = tw('CASCA', 2); draw_text(img, 'CASCA', 132 - w_ // 2, y0 + 1, K['ink'], 2) if t < te else None
        else:
            img = BG['lab'].copy(); k = ease(cl((t - v_('quatro')) / .8)); k2 = ease(cl((t - v_('dez')) / .5)); h = 14; hh = h + 3 * h * k + 0; hx_ = hh + (6 * h - 0) * k2
            rect(img, 65, 318 - h, 48, h, K['ink']); rect(img, 66, 319 - h, 46, h - 1, K['cz']); s.add(panel(img, 'COMUM', 89 - (tw('COMUM', 2) + 10) // 2, 320, K['white'])); rect(img, 145, 318 - hx_, 48, hx_, K['ink']); rect(img, 146, 319 - hx_, 46, hx_ - 1, K['vid']); rect(img, 146, 319 - min(hh, hx_), 46, min(hh, hx_) - 1, K['vid0']); s.add((145, 318 - hx_, 193, 318)); s.add(panel(img, 'TEMPER.', 169 - (tw('TEMPER.', 2) + 10) // 2, 320, acc)); s.add(panel(img, '1X', 78, 280, K['white']))
            draw_text(img, '4X', 169 - tw('4X', 2) // 2, 318 - 46, K['white'], 2) if k > .9 else None; draw_text(img, '10X', 169 - tw('10X', 2) // 2, int(318 - hx_ + 8), K['ink'], 2) if k2 > .9 else None; s.humor = 'wow'
    elif cena == 'truque':
        tm = k_('Mas') - .1; ta_ = k_('aparecem') - .3; tn = k_('Na') - .1; img = BG['lab'].copy()
        if t < tn:
            u = t - tm; k = cl((t - ta_) / .7) if t > ta_ else 0; esc = k_('escondidas') - .1; flash = (.0 if not (esc < t < esc + .5) else .6); s.add(vidraca(img, 122, 200, 86, 126, k if k > 0 else flash)); _, bb = C.putc(img, pose_for('look', t, t) if t < k_('olho') else pose_for('shrug', t - k_('nu'), t) if k_('nu') < t < tm else C.apontar(t, ta_) if t > ta_ else breathe(IDLE, t), 66, GROUND, R); s.add(bb); to = k_('óculos') - .1
            if t > to:
                q = eout(cl((t - to) / .35))
                if q >= 1: oculos(img, bb)
                else: oculosg(img, 68, lerp(200, bb[1] + 9, q), lerp(1., .3, q))
            if k_('olho') < t < tm: s.add(panel(img, 'CADÊ?', 36, 226, K['white'])); s.humor = 'squint'
            if k > 0: s.humor = 'wow'
            if to + .35 <= t < to + 1.2: s.pun = (72, 288)
            if ta_ + .3 <= t < ta_ + 1.1: s.pun = (150, 262)
        else:
            tp = k_('entrega') - .2; n = 18 * cl((t - tp) / 1.) if t > tp else 0; s.add(mapa(img, t, n, 196, True)); _, bb = C.putc(img, C.apontar(t, tn) if n < 18 else C.waving(t), 70, GROUND, R); s.add(bb); oculos(img, bb); s.humor = 'wow'; s.add(panel(img, 'POR AQUI!', 112, 276, K['vd'])) if n > 0 else None
            if tn + .1 <= t < tn + .9: s.pun = (112, 220)
    elif cena == 'placar':
        img = BG['arena'].copy(); lampadas(img, t); rect(img, 0, GROUND, AW, 140, K['abis2']); rect(img, 0, GROUND, AW, 3, K['viga2']); tP = n_('possível'); hot = t < tP + .75; _, bb = C.putc(img, C.apontar(t, S['placar']) if t < tP else pose_for('shrug', t - n_('Na'), t) if n_('Na') < t < n_('mas') else C.waving(t), 50, GROUND, R); s.add(bb)
        if t > n_('óculos') - .1: oculos(img, bb)
        if t >= tP: s.add(C.carimbo(img, 'POSSÍVEL', 146 if hot else 128, 240 if hot else lerp(240, 190, ease(cl((t - tP - .75) / .3))), 2, K['vd'])); s.humor = 'wow'
        if tP <= t and hot: s.pun = (146, 240); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('Na') - .1: s.add(panel(img, 'NA SORTE', 88, 226, K['vm2'])); s.add(C.xis(img, 206, 236))
        if t > n_('óculos') - .1: s.add(panel(img, 'DE ÓCULOS', 88, 268, K['vd'])); s.add(C.ok(img, 212, 278))
    elif t >= D - LOOPEND: img = BG['arena'].copy(); corrida(img, ta + 9); frente(img)
    else:
        tac = l_('achou') - .1; tp = l_('pulou') - .1; te = l_('errado') + .1; tE = l_('E', 1) - .1; c = l_('Comenta'); img = BG['arena'].copy()
        if t < tE:
            q = cl((t - tp) / (te - tp)) if t > tp else 0; est = {(3, 0): 'marca'} if t > tac else {}
            if t > te: est[(3, 1)] = 'quebrada'
            ponte(img, t, 0, est, {(3, 1): t - te}); lampadas(img, t)
            if tac < t < tp: s.add(panel(img, 'É ESSE!', 128, 236, K['vd'])); C.seta(img, 168, 258, 168, 276, K['vd'], 2)
            if t < te:
                bb = pulo(img, s, lerp(2.5 * PW, 3.5 * PW, q), 1, 1, q, t); oculos(img, bb) if t > l_('óculos') - .2 else None; s.humor = 'ok'
            else:
                v = t - te; y = YN - 3 + 130 * v * v
                if y < 460: _, bb = C.putc(img, pose_for('recoil', v, t), 3.5 * PW, y, R, shadow=False)
                s.humor = 'wow'; s.tremer = 3 if v < .25 else 0
                if v > .9: s.add(panel(img, 'OPS', 146, 296, K['vm2']))
            frente(img)
            if l_('óculos') <= t < l_('óculos') + .7: s.pun = (118, 270)
            if te + .05 <= t < te + .85: s.pun = (150, 290)
            if t > l_('porque') - .1: m = (yy >= 140) & (yy < 346) & (np.hypot(xx - 160, (yy - 300)) > 46); C.mistura(img, m, K['ink'], .6 * cl((t - l_('porque') + .1) / .3))
        else:
            lampadas(img, t); rect(img, 0, GROUND, AW, 140, K['viga0']); rect(img, 0, GROUND, AW, 4, K['viga2']); tl = l_('lugar') - .1
            for i in range(5): s.add(boneco(img, 104 + i * 25, GROUND - (6 * abs(math.sin(t * 6 + i)) if int(t * 2) % 5 == i else 0), i, t, 1.8))
            s.add(C.putc(img, breathe(IDLE, t) if t < c else C.apontar(t, c, POINTC), 52, GROUND, R, yaw=0. if t >= c else None)[1]); s.humor = 'wow'
            if t > tl: s.add(panel(img, '1º?' if False else 'PRIMEIRO?', 134, 238, acc))
            if t > l_('fila'): s.add(panel(img, 'ÚLTIMO?', 24, 214, K['vd']))
    return C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
