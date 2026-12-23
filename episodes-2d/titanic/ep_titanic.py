"""Titanic: o Jack cabia na porta? Obra citada no nome; o Remo faz o Jack e um boneco de teste faz a Rose (visual nosso)."""
from comum import *
import comum as C
C.cores(dict(ceu='#1c2a5a', ceu2='#34508a', mar='#1f5f94', mar2='#3f8fc0', fundo='#143c6a', espuma='#a8dcf0', gelo='#d8f0f8', gelo2='#9cc8e0', mad='#a8703c', mad2='#d09a58', mad0='#6a4024',
             parede='#cfdde4', azul='#6fb0d8', piso='#8fa4b0', lar='#ff8a2c', navio='#0f1836'))
C.material('dummy', ['#8a5a1c', '#c88a24', '#f0c040', '#ffe890']); C.material('colete', ['#8a3a14', '#d05a1c', '#ff8a2c', '#ffc070'])
BON = C.variante('boneco', {'*': 'dummy', 'eyeD': 'eyeD', 'cabelo': 'dummy'})
COL = C.variante('colete', {'preto2': 'colete'})
S = ST; R = .84; WL = 284                                        # escala do Remo e linha d'água
def _w(c): return lambda p, k=0: W(p, c, k)
g, a_, p_, t_, j_, n_, l_ = [_w(k) for k in ('gancho', 'agua', 'porta', 'teste', 'jeito', 'placar', 'loop')]
ACCS = dict(hook='#6fd0ff', ch1='#8fe0ff', ch2='#ffb060', ch3='#ff6a5a', ch4='#58e070', score='#ffd34d', joke='#6fd0ff')
CH = dict(gancho='hook', agua='ch1', porta='ch2', teste='ch3', jeito='ch4', placar='score', loop='joke')
SEALS = {S['agua']: '1 O FRIO', S['porta']: '2 A PORTA', S['teste']: '3 O TESTE', S['jeito']: '4 O JEITO'}
SD = N.SEAL_DUR
LAB = [(0, g('Espaço') - .1, 'TITANIC', 'O JACK CABIA?', 'white'), (g('Espaço') - .1, g('O') - .1, 'SÓ 1 SE SALVOU', None, 'acc'), (g('O') - .1, g('Uót') - .2, 'COBAIA: REMO', None, 'white'),
       (g('Uót') - .2, S['agua'], 'MEDIDOR: WATT', None, 'acc'), (S['agua'] + SD, a_('Só'), '-2 GRAUS', None, 'acc'), (a_('Só'), a_('E'), 'ÁGUA SALGADA', None, 'white'),
       (a_('E'), a_('Quem'), '25X MAIS RÁPIDO', None, 'acc'), (a_('Quem'), S['porta'], '15 A 30 MIN', None, 'acc'), (S['porta'] + SD, p_('O'), '2,4 M X 1 M', None, 'white'),
       (p_('O'), p_('Cada'), 'O PROBLEMA', None, 'acc'), (p_('Cada'), p_('Sobe'), '26 KG = 1 CM', None, 'acc'), (p_('Sobe'), p_('Num'), '70 KG = 3 CM', None, 'acc'), (p_('Num'), S['teste'], 'OS 2 MOLHADOS', None, 'white'),
       (S['teste'] + SD, t_('Primeiro'), 'CENA REFEITA', None, 'white'), (t_('Primeiro'), t_('Reprovado'), 'TESTE: DEITADOS', None, 'acc'), (t_('Reprovado'), S['jeito'], 'NÃO DEU', None, 'white'),
       (S['jeito'] + SD, j_('Fora'), 'PEITO NO SECO', None, 'acc'), (j_('Fora'), j_('No'), 'TREMER AJUDA', None, 'white'), (j_('No'), j_('O'), 'COM COLETE', None, 'acc'), (j_('O'), S['placar'], 'VIVO?', None, 'white'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'), (S['loop'], l_('A'), 'TESTE REAL', None, 'white'), (l_('A'), l_('E', 1), '1 COLETE SÓ', None, 'acc'), (l_('E', 1), D - LOOPEND, 'DIVIDIA?', None, 'acc'),
       (D - LOOPEND, D + 1, 'TITANIC', 'O JACK CABIA?', 'white')]
needle = N.needle_from([(0, .5), (g('Espaço'), .8), (g('só'), .2), (g('dá'), .5), (a_('vinte'), .15), (p_('E'), .7), (p_('boiar'), .3), (p_('cobre'), .1), (t_('Reprovado'), .05), (j_('Melhorou'), .7), (j_('talvez'), .8), (n_('parte'), .55), (D - LOOPEND, .5)])
N.WATT_T0 = 0.; WXY = N.WATT_XY
N.WATT_JUMPS = [g('subido'), g('Uót'), a_('vinte'), p_('cobre'), t_('Reprovado'), j_('Melhorou'), j_('talvez'), n_('parte'), l_('Comenta')]

# ---------------- cenários ----------------
def noite():
    im = C.novo_fundo('#101a40'); im[140:] = K['ceu']; im[215:] = K['ceu2']; C.estrelas(im, 90, 225, 90, 3)
    m = (xx > 120) & (yy > 214 + np.abs(xx - 206) * .62 + 5 * np.sin(xx * .5)) & (yy < WL); im[m] = K['gelo2']; im[m & (xx < 206)] = K['gelo']      # iceberg
    x = np.arange(AW)                                                       # o navio afundando ao longe, inclinado
    for i in range(86):
        yb = int(WL - 6 - i * .42); rect(im, 14 + i, yb - 10, 1, 14 + int(i * .42), K['navio'])
        if i % 5 == 2: rect(im, 14 + i, yb - 6, 2, 2, K['am2'])
    for k in range(4): line(im, 34 + k * 14, WL - 30 - k * 6, 30 + k * 14, WL - 46 - k * 6, K['navio'], 6)
    return im[:, ::-1].copy()
def tanque():
    im = C.novo_fundo('#2a4456'); im[140:] = K['parede']; im[(yy > 140) & (yy < WL) & ((yy % 20 == 0) | (xx % 27 == 0))] = K['cz2']
    for x in (30, 120): rect(im, x, 144, 62, 8, K['white']); rect(im, x, 152, 62, 2, K['cz'])
    im[WL - 14:WL] = K['piso']; return im
def corte():
    im = C.novo_fundo('#1a2440'); im[140:] = K['parede']; return im
BG = dict(noite=noite(), tanque=tanque(), corte=corte())
def onda(x, t, a=2): return a * np.sin(x * .09 + t * 2.2) + .6 * a * np.sin(x * .21 - t * 3)
def agua(img, t, wl=WL, k=.62, a=2, cor='mar'):
    s = wl + onda(xx, t, a); m = yy >= s; C.mistura(img, m, K[cor], k); C.mistura(img, m & (yy > wl + 50), K['fundo'], .6)
    img[(yy >= s) & (yy < s + 2)] = K['espuma']
    for j in range(16):                                                      # brilhos
        x = (j * 53 + int(t * 6) * 2) % 300 - 20; y = int(wl + 12 + j * 11); rect(img, x, y, 12 - j % 5, 1, K['mar2'])
def painel(img, x, y, w=132, h=9):
    x, y = int(x), int(y); rect(img, x - 1, y - 1, w + 2, h + 2, K['ink']); rect(img, x, y, w, h, K['mad']); rect(img, x, y, w, 2, K['mad2']); rect(img, x, y + h - 2, w, 2, K['mad0'])
    for i in range(6, w - 6, 20): rect(img, x + i, y + 3, 12, 2, K['mad0'])
    return (x - 1, y - 1, x + w + 1, y + h + 1)
def deitado(img, x, y, build, t):
    return C.put(img, build, breathe(IDLE, t), x, int(y), scale=R, rot=3, shadow=False, yaw=.5)[1]
def gelos(img, t):
    for j, (x, s) in enumerate(((12, 9), (232, 11), (204, 6))): y = WL - 2 + 2 * math.sin(t * 1.7 + j); rect(img, x - 1, y - s // 2 - 1, s * 2 + 2, s + 2, K['gelo2']); rect(img, x, y - s // 2, s * 2, s - 2, K['gelo'])
def na_borda(img, x, t, pose=None):                                          # o Remo dentro da água, agarrado ao painel
    p = pose or tremble(breathe(P(armL=(1.55, .15, .2), armR=(1.45, .15, .25), chest=(.12, 0, 0), head=(-.1, .1, 0)), t), t, .04)
    return C.putc(img, p, x, WL + 56, R, shadow=False)[1]
def termometro(img, x, y, v):
    disc(img, x, y + 86, 13, K['ink']); rect(img, x - 7, y - 2, 15, 84, K['ink']); disc(img, x, y + 86, 11, K['azul']); rect(img, x - 5, y, 11, 80, K['white']); h = int(12 + 60 * v); rect(img, x - 2, y + 80 - h, 5, h, K['mar']); disc(img, x, y + 86, 8, K['mar'])
    for i in range(6): rect(img, x + 9, y + 6 + i * 13, 5, 1, K['ink'])
    return (x - 14, y - 3, x + 16, y + 100)

def frame(t, check=None):
    ep.BOXES.clear(); cena = C.cena_em(t); ch = CH[cena]; ta = t - D if cena == 'loop' else t; s = C.Cena(); N.WATT_XY = WXY
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc; bob = lambda tt: 1.5 * math.sin(tt * 2)
    def inicio(img, tt):
        y = WL - 5 + bob(tt); s.add(deitado(img, 118, y, BON, tt)); s.add(painel(img, 56, y, 124)); s.add(na_borda(img, 34, tt)); agua(img, tt); gelos(img, tt)
    if cena == 'gancho':
        img = BG['noite'].copy(); tS = g('subido'); tE = g('Espaço'); tO = g('O')
        if t < tS: inicio(img, t)
        elif t < tO:
            k = ease(cl((t - tS) / .45)); sink = 13 * ease(cl((t - tS - .4) / .8)); y = WL - 5 + bob(t) + sink
            s.add(deitado(img, 126, y, BON, t))
            if k < 1: s.add(C.putc(img, pose_for('hop', t, t), C.lerp(34, 78, k), lerp(WL + 56, y, k) - 26 * math.sin(math.pi * k), R, shadow=False)[1])
            else: s.add(C.putc(img, tremble(KNEEL, t), 78, y + 1, R, shadow=False)[1])
            s.add(painel(img, 56, y, 124)); agua(img, t); gelos(img, t); s.humor = 'wow'
            if tS + .4 < t < tS + 1.4: s.pun = (100, 268)
            if tS + .4 < t < tS + .6: s.tremer = 2
            if tE <= t < g('então'): s.add(panel(img, 'CABEM 2', 72, 176, acc))
            if t >= g('só'): s.add(panel(img, 'SÓ 1', 88, 176, K['vm2']))
        else:
            y = WL - 5 + bob(t); s.add(painel(img, 56, y, 124)); u = g('Uót') - .2
            s.add(C.putc(img, C.waving(t) if t < u else C.apontar(t, u), 110, y, R)[1]); agua(img, t); gelos(img, t)
            if t > u: s.humor = 'wow'
    elif cena == 'agua':
        img = BG['noite'].copy(); tV = a_('E'); tQ = a_('Quem')
        s.add(C.putc(img, tremble(HUG, t, .09), 110, WL + 44, R, shadow=False)[1]); agua(img, t); gelos(img, t)
        if t < tV:
            s.add(termometro(img, 48, 160, lerp(.8, .12, ease(cl((t - S['agua']) / 2.6)))))
            if t > a_('dois') - .1: s.add(panel(img, '-2 GRAUS', 136, 190, acc))
            if a_('dois') <= t < a_('zero') + .3: s.pun = (166, 200)
            if t > a_('congelava'):
                for j in range(12): q = (t * 1.1 + j / 12) % 1; rect(img, 150 + (j * 29 % 60), 224 + q * 56, 2, 2, K['white'])
                rect(img, 160, 212, 40, 12, K['ink']); s.add(panel(img, 'SAL', 164, 214, K['white']))
        elif t < tQ:
            for j in range(6):                                               # calor saindo do corpo
                q = (t * 1.4 + j / 6) % 1; an = math.pi * (1.1 + .8 * j / 5); x0, y0 = 110 + 20 * math.cos(an), 262 + 26 * math.sin(an); C.seta(img, x0, y0, x0 + (12 + 18 * q) * math.cos(an), y0 + (12 + 18 * q) * math.sin(an), K['vm2'], 2)
            if t > a_('vinte') - .2:
                k = ease(cl((t - a_('vinte') + .2) / .5)); s.add(panel(img, 'AR', 34, 156, K['white'])); rect(img, 86, 158, 6, 14, K['white']); s.add(panel(img, 'ÁGUA', 34, 182, acc)); rect(img, 86, 184, int(130 * k), 14, acc); s.add((84, 154, 220, 200)); s.humor = 'wow'
                if k >= 1: draw_text(img, '25X', 150, 185, K['ink'], 2)
        else:
            k = cl((t - a_('quinze')) / .7); m = 15 * ease(cl((t - tQ) / 1.6)) + 15 * k; s.add(C.relogio(img, 70, 196, 30, m / 60 * 2 * math.pi, K['vm'])); s.add(panel(img, f'{int(m)} MIN', 118, 186, acc)); s.humor = 'squint'
    elif cena == 'porta' and t < p_('O'):                                    # vista de cima: o tamanho
        img = BG['corte'].copy(); img[140:] = K['mar']; img[(yy > 140) & ((yy * 3 + xx + (t * 10).__int__()) % 46 < 2)] = K['mar2']; k = eout(cl((t - S['porta']) / .5)); x = int(lerp(-190, 42, k))
        rect(img, x - 2, 210, 184, 84, K['ink']); rect(img, x, 212, 180, 80, K['mad'])
        for i in range(3): rect(img, x + 8 + i * 57, 220, 50, 64, K['mad0']); rect(img, x + 11 + i * 57, 223, 44, 58, K['mad2']); rect(img, x + 15 + i * 57, 227, 36, 50, K['mad'])
        s.add((x - 2, 208, x + 184, 296))
        if t > p_('mais') - .2:
            s.add(panel(img, '2,4 M', 104, 176, acc)); C.seta(img, 120, 203, 44, 203, K['white'], 1); C.seta(img, 140, 203, 220, 203, K['white'], 1)
            bx = 62; rect(img, bx, 202 + 0, 140, 1, K['white']); 
            for q in range(0, 141, 8): rect(img, bx + q, 200, 5, 2, K['white']); rect(img, bx + q, 303, 5, 2, K['white'])
            for q in range(0, 104, 8): rect(img, bx, 200 + q, 2, 5, K['white']); rect(img, bx + 140, 200 + q, 2, 5, K['white'])
            s.add(panel(img, 'CAMA DE CASAL', 60, 312, K['white']))
    elif cena == 'porta':                                                    # corte lateral ampliado: quanto afunda
        img = BG['corte'].copy(); wl = 262; tC = p_('Cada'); tB = p_('Sobe'); tN = p_('Num'); CM = 11
        d = CM * (1 if t > p_('afunda') else 0) * ease(cl((t - p_('afunda')) / .3)) if t < tB - .3 else 0
        if t >= tB - .3: d = 2.7 * CM * ease(cl((t - p_('desce') + .2) / .9))
        top = wl - 22 + d + (1.2 * math.sin(t * 2) if t < tC else 0)
        if t >= tB - .3:
            k = ease(cl((t - tB + .3) / .5)); s.add(deitado(img, 82, top + 1, BON, t)); y = lerp(top - 34, top, k * k)
            s.add(C.putc(img, tremble(KNEEL, t) if t > p_('cobre') else KNEEL if k >= 1 else pose_for('hop', t, t), 156, y + 1, R, shadow=False)[1])
        elif t < tC: s.add(deitado(img, 82, top + 1, BON, t))
        x0, w = 30, 176; h = 34; rect(img, x0 - 1, top - 1, w + 2, h + 2, K['ink']); rect(img, x0, top, w, h, K['mad']); rect(img, x0, top, w, 4, K['mad2'])
        for i in range(4): rect(img, x0 + 8, top + 9 + i * 6, w - 16 - i * 9, 1, K['mad0'])
        s.add((x0, top, x0 + w, top + h))
        if tC <= t < tB - .3:
            kk = ease(cl((t - p_('afunda') + .4) / .4)); by = int(lerp(150, top - 26, kk)); rect(img, 92, by, 44, 26, K['ink']); rect(img, 94, by + 2, 40, 22, K['cz0']); draw_text(img, '26 KG', 97 - 2, by + 8, K['white'], 1); s.add(panel(img, '26 KG', 80, by - 26, acc)) if by - 26 > 145 else None
        agua(img, t, wl, .5, 1)
        for i in range(-2, 5): rect(img, 214, wl + i * CM, 10 if i else 16, 2, K['white'] if i else acc)                  # régua em cm
        rect(img, 212, wl - 2 * CM, 2, 6 * CM + 2, K['white']); ep.text(img, 'CM', 214, wl - 38, K['white'], 1, record=False); s.add((210, wl - 40, 232, wl + 48))
        if t > p_('afunda') and t < tB - .3: s.add(panel(img, '1 CM', 160, 306, acc)); 
        if t > p_('três'): s.add(panel(img, '3 CM', 97, 212, K['vm2'])); s.humor = 'wow'
        if p_('três') - .1 <= t < p_('três') + .9 or tN + .9 <= t < p_('cobre') + .9: s.pun = (160, 262)
        if p_('boiar') - .1 <= t < tC: s.add(panel(img, 'BOIAR', 96, 306, acc))
    elif cena in ('teste', 'jeito'):
        img = BG['tanque'].copy(); jt = cena == 'jeito'; tP = t_('Primeiro'); tA = t_('afundou')
        if not jt and t < tP:                                                # preparo: claquete, especialista, câmera
            y = WL - 5 + bob(t); s.add(painel(img, 56, y, 124)); agua(img, t, cor='azul')
            k = eout(cl((t - S['teste']) / .5)); cx = int(lerp(-60, 40, k)); clap = 0 if (t % 1.4) > .15 else 5
            rect(img, cx - 1, 189, 62, 44, K['ink']); rect(img, cx, 200, 60, 32, K['cz0']); draw_text(img, '2023', cx + 10, 208, K['white'], 2)
            for i in range(6): rect(img, cx + i * 10, 190 - clap, 6, 8, K['white']); 
            s.add((cx - 2, 184, cx + 62, 234))
            if t > t_('especialista') - .2:
                s.add(panel(img, 'EXPERT EM FRIO', 40, 156, acc)); rect(img, 118, 196, 9, 40, K['white']); disc(img, 122, 238, 8, K['mar2'], K['ink']); rect(img, 121, 206, 3, 30, K['mar2']); s.add((112, 194, 132, 247))
            if t > t_('dublês') - .3: k2 = ease(cl((t - t_('dublês') + .3) / .4)); s.add(C.putc(img, C.waving(t), lerp(222, 150, k2), y, R, shadow=False)[1]); s.add(C.putc(img, breathe(IDLE, t), 198, WL - 13, R, build=BON, shadow=False)[1])
        elif not jt:
            sink = 14 * ease(cl((t - tA + .5) / .7)); y = WL - 5 + bob(t) + sink; s.add(deitado(img, 82, y - 9, BON, t)); s.add(deitado(img, 148, y, C.remo, t)); s.add(painel(img, 40, y, 154)); agua(img, t, cor='azul')
            if t < tA: s.add(panel(img, 'TESTE 1', 34, 160, K['white']))
            else: s.humor = 'squint'
            if tA - .1 <= t < tA + .9: s.pun = (116, 280); s.tremer = 1 if t < tA + .2 else 0
            if t >= t_('Reprovado'): s.add(C.carimbo(img, 'REPROVADO', 120, 206, 2)); s.tremer = 3 if t < t_('Reprovado') + .2 else 0
        else:
            tC = j_('colete'); y = WL + 6 + bob(t); k = ease(cl((t - j_('joelhos') + .3) / .4)); tr = lambda p: tremble(p, t, .07 if t > j_('tremer') - .2 else .03)
            if k < .5: s.add(deitado(img, 82, y - 9, BON, t)); s.add(deitado(img, 148, y, C.remo, t))
            else:
                s.add(C.putc(img, tr(KNEEL), 88, y + 1, R, build=BON, shadow=False)[1]); s.add(C.putc(img, tr(KNEEL), 148, y + 1, R, build=COL if t > tC + .5 else C.remo, shadow=False)[1])
            s.add(painel(img, 40, y, 154)); agua(img, t, cor='azul')
            if j_('peito') - .1 <= t < j_('Melhorou'):
                C.seta(img, 204, 270, 204, 222, K['vd']); s.add(panel(img, 'SECO', 176, 196, K['vd']))
            if j_('Melhorou') <= t < j_('Fora') - .1: s.add(C.ok(img, 118, 190)); s.humor = 'wow'
            if j_('tremer') - .1 <= t < j_('No'):
                for j in range(5): q = (t * 1.5 + j / 5) % 1; rect(img, 70 + j * 24 + 2 * math.sin(t * 9 + j), 218 - q * 26, 3, 5, K['vm2'])
                s.add(panel(img, 'ESQUENTA', 72, 160, K['vm2']))
            if tC + .4 <= t < tC + 1.3: s.pun = (120, 258)
            if tC - .3 <= t < tC + .5: q = ease(cl((t - tC + .3) / .8)); x = lerp(96, 148, q); yv = 236 - 34 * math.sin(math.pi * q); rect(img, x - 9, yv - 9, 18, 20, K['ink']); rect(img, x - 8, yv - 8, 16, 18, K['lar']); rect(img, x - 1, yv - 8, 2, 18, K['white'])
            if t > j_('talvez') - .05: s.add(C.carimbo(img, 'TALVEZ!', 118, 178, 2, K['vd'])); s.humor = 'wow'; s.tremer = 2 if t < j_('talvez') + .2 else 0
    elif cena == 'placar':
        img = BG['tanque'].copy(); y = WL - 5 + bob(t); tP = n_('parte'); hot = t < tP + .75
        s.add(C.putc(img, C.apontar(t, S['placar']) if t < tP else KNEEL if t > n_('posição') - .2 else pose_for('recoil', t - tP, t), 60, y, R, shadow=False)[1]); s.add(painel(img, 30, y, 160)); agua(img, t, cor='azul')
        if t >= tP:
            s.add(C.carimbo(img, 'EM PARTE', 150 if hot else 128, 236 if hot else lerp(236, 178, ease(cl((t - tP - .75) / .3))), 2 if hot else 3)); s.humor = 'wow'
            if hot: s.pun = (150, 236); s.tremer = 3 if t < tP + .2 else 0
        if t > n_('posição'): s.add(panel(img, 'POSIÇÃO', 104, 214, K['vd']))
        if t > n_('sorte') - .1: s.add(panel(img, '+ SORTE', 104, 242, acc))
    else:
        img = BG['noite'].copy(); tA = l_('A'); tC = l_('colete'); tV = l_('E', 1)
        if t >= D - LOOPEND: inicio(img, ta)
        else:
            sink = 15 * ease(cl((t - l_('água') + .2) / .6)) * (1 - ease(cl((t - tC) / .6))); y = WL - 5 + bob(t) + sink; on = t > l_('Subiu') + .3
            pose = tremble(HUG, t, .07) if l_('água') < t < tC else C.apontar(t, tC) if tC <= t < tV else C.apontar(t, l_('Comenta'), POINTC) if t > l_('Comenta') else breathe(IDLE, t)
            s.add(C.putc(img, pose, 88, y, R, shadow=False, yaw=0. if t > tV else None)[1]); s.add(painel(img, 56, y, 124))
            if on and t < D - 1.6:
                q = ease(cl((t - l_('Subiu') - .3) / .4)); N.WATT_XY = (int(lerp(WXY[0], 148, q)), int(lerp(WXY[1], y - 22, q)))
            agua(img, t); gelos(img, t)
            if l_('água') - .1 <= t < l_('água') + .9: s.pun = (118, 276); s.tremer = 1
            if t > l_('você') and t < l_('Comenta'): s.add(panel(img, 'DIVIDIR?', 34, 160, K['vd']) if t < l_('ou') else panel(img, 'FICAR?', 34, 160, K['vm2']))
            if l_('água') < t < tA: s.humor = 'squint'
            if t > tC: s.humor = 'wow'
    img = C.fechar(img, s, t, ta, ch, ACCS, needle, SEALS, LAB, check)
    if cena == 'loop' and tC - .05 <= t < D - 1.6:                           # colete no Watt
        x, y = N.WATT_XY; x0, y0 = x, y + 14; rect(img, x0, y0, 19, 6, K['lar']); rect(img, x + 9, y0, 2, 6, K['white']); rect(img, x0, y0 - 1, 19, 1, K['ink'])
    return img

if __name__ == '__main__':
    N.checar_titulos(LAB); N.main(frame)
