"""Dá pra chutar uma bola que pega fogo? — narração edge-tts + legenda com efeito de leitura.
python3 epC.py --frames 1,9.5   |   python3 epC.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
from remo import remo

# paleta: base de 22 cores + 2 verdes do gramado
E.COLS = list(E.COLS)
for nome, cor in (('g0', '#2f5a34'), ('g1', '#5e9a3e')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)
ACCS = dict(hook='#ff8a3a', ch1='#ffd24a', ch2='#ff5a3a', ch3='#5ad0ff', score='#ffd24a', joke='#ff6a4a')
CH = dict(gancho='hook', velocidade='ch1', fogo='ch2', curva='ch3', placar='score', loop='joke')

S = ST
SEALS = {S['velocidade']: '1 VELOCIDADE', S['fogo']: '2 O FOGO', S['curva']: '3 A CURVA'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'CHUTE DE FOGO?', None, 'white'),
       (W('O', 'gancho') - 0.1, S['velocidade'], 'COBAIA: REMO', None, 'acc'),
       (S['velocidade'] + 1.2, W('E', 'velocidade'), '210 KM/H', 'MEDIÇÃO NÃO OFICIAL', 'acc'),
       (W('E', 'velocidade'), S['fogo'], 'E NO HUMANO COMUM?', 'MAL SAIU DA ÁREA', 'white'),
       (S['fogo'] + 1.2, W('Pra', 'fogo'), 'ATRITO COM O AR', 'MENOS DE 2 GRAUS', 'acc'),
       (W('Pra', 'fogo'), W('E', 'fogo'), 'PRA PEGAR FOGO', '~3.200 KM/H', 'acc'),
       (W('E', 'fogo'), S['curva'], 'E NO HUMANO?', '15X O RECORDE', 'white'),
       (S['curva'] + 1.2, W('Em', 'curva'), 'EFEITO MAGNUS', 'A BOLA QUE FAZ CURVA', 'acc'),
       (W('Em', 'curva'), W('E', 'curva'), '1997', 'CONTORNOU A BARREIRA', 'acc'),
       (W('E', 'curva'), S['placar'], 'ESSE DÁ PRA TREINAR', None, 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), S['loop'], 'FOGO: IMPOSSÍVEL', 'CURVA: JÁ EXISTE', 'acc'),
       (S['loop'], W('A', 'loop'), 'QUEM ESQUENTOU', 'FOI O PÉ', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('E', 'velocidade'), 0.3), (W('menos', 'fogo'), 0.12), (W('E', 'fogo'), 0.03),
                        (W('Mas', 'curva'), 0.6), (W('E', 'curva'), 0.75), (W('Veredito', 'placar'), 0.0),
                        (W('curva', 'placar', 1), 0.7)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for; keyp = ep.keyp
WIND = P(legL=(-0.8, 0.1, 1.2), armL=(0.6, 0.5, 0.4), armR=(0.9, 0.5, 0.3), chest=(-0.15, 0, 0), head=(0.1, 0, 0))
KICK = P(legL=(1.3, 0.1, 0.15), armL=(-0.4, 0.6, 0.3), armR=(1.2, 0.6, 0.3), chest=(-0.25, 0, 0), head=(0.15, 0, 0))
HOLD = P(legL=(0.9, 0.2, 1.6), armL=(1.1, 0.2, 1.4), armR=(0.8, 0.6, 0.4), chest=(0.25, 0, 0), head=(0.3, 0, 0))
eout = ep.eout

def kick_pose(k, t, fraco=False):
    """k em segundos desde o começo do chute: prepara (0-0.45), chuta (0.45-0.6), volta (0.6-1.3)"""
    kp = mixp(IDLE, KICK, 0.55) if fraco else KICK
    return keyp([(0, breathe(IDLE, t)), (0.45, WIND), (0.6, kp), (0.85, kp), (1.3, breathe(IDLE, t))], min(max(k, 0.0), 1.3))

# ---------------- cenário: estádio à noite ----------------
floor = E.floor; bands = E.bands
def build_stadium():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (100, 'b0'), (150, 'deep')])
    rng = np.random.default_rng(4)
    for k in range(30): img[int(rng.uniform(0, 90)), int(rng.uniform(0, AW))] = K['f2']
    for x0 in (14, 246):   # torres de refletor
        rect(img, x0 + 4, 20, 2, 150, K['st0'])
        rect(img, x0 - 6, 12, 22, 10, K['ink'])
        for j in range(4): rect(img, x0 - 5 + j * 5, 14, 4, 6, K['white'])
    for r in range(6):   # arquibancada com torcida
        y = 160 + r * 8; rect(img, 0, y, AW, 7, K['deep'] if r % 2 else K['purp'])
        for x in range(2 + r % 2 * 3, AW, 6):
            if rng.random() < 0.7: rect(img, x, y + 1, 2, 2, [K['haze'], K['b3'], K['sk1'], K['f1']][int(rng.integers(0, 4))])
    rect(img, 0, 208, AW, 4, K['st1'])   # placa de publicidade (lisa)
    for y in range(212, GROUND, 10):   # gramado listrado
        rect(img, 0, y, AW, 5, K['g0']); rect(img, 0, y + 5, AW, 5, K['g1'])
    rect(img, 236, 218, 2, 44, K['white']); rect(img, 236, 218, 30, 2, K['white'])   # trave
    for gy in range(222, GROUND, 6): rect(img, 238, gy, 30, 1, K['st1'])
    floor(img, GROUND, 'g0', 'deep', 'ink'); rect(img, 0, GROUND, AW, 2, K['white'])
    return img
BG = build_stadium()

def ambient(img, t):
    rng = np.random.default_rng(1)
    for k in range(25):   # torcida mexendo
        if int(t * 6 + k) % 3 == 0:
            x = int(rng.uniform(0, AW)); y = 160 + int(rng.integers(0, 6)) * 8
            rect(img, x, y, 2, 2, K['white'])

# ---------------- objetos e efeitos ----------------
def ball(img, x, y, t, r=4, spin=8.0):
    disc(img, x, y, r, K['white'], K['ink'])
    for j in range(3):
        a = t * spin + j * 2.1; rect(img, x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, 2 if r > 6 else 1, 2 if r > 6 else 1, K['ink'])

def fire_trail(img, x, y, t, dx=-1, n=10, size=5):
    rng = np.random.default_rng(int(t * 24))
    for j in range(n):
        k = j / n; px_ = x + dx * (4 + j * 4) + rng.uniform(-2, 2); py = y + rng.uniform(-3, 3) * (1 + k)
        col = K['white'] if k < 0.15 else (K['f2'] if k < 0.4 else (K['f1'] if k < 0.7 else K['f0']))
        disc(img, px_, py, size * (1 - k) + 1, col)

def speed_lines(img, x, y, n=5, L=30):
    for j in range(n): line(img, x - 6 - L, y - 6 + j * 3, x - 6 - L // 3, y - 6 + j * 3, K['white'], 1)

def panel(img, s, x, y, col, sc=2):
    w = tw(s, sc) + 10; h = 7 * sc + 6
    rect(img, x - 1, y - 1, w + 2, h + 2, K['white']); rect(img, x, y, w, h, K['ink'])
    draw_text(img, s, x + 5, y + 3, col, sc)
    return (x - 1, y - 1, x + w + 1, y + h + 1)

def thermo(img, x, y, h, fill, col, lbl):
    """termômetro vertical de altura h; fill de 0 a 1"""
    rect(img, x - 1, y - 1, 10, h + 2, K['ink']); rect(img, x, y, 8, h, K['st1'])
    f = int(h * cl(fill)); rect(img, x + 2, y + h - f, 4, f, col)
    disc(img, x + 4, y + h + 5, 7, col, K['ink'])
    draw_text(img, lbl, x + 4 - tw(lbl, 2) // 2, y + h + 15, K['white'], 2)
    return (x - 10, y - 2, x + 18, y + h + 30)

def hbar(img, x, y, w, frac, col, lbl):
    rect(img, x - 1, y - 1, w + 2, 12, K['ink']); rect(img, x, y, max(1, int(w * cl(frac))), 10, col)
    draw_text(img, lbl, x, y + 14, K['white'], 2)
    return (x - 1, y - 1, x + w + 1, y + 30)

def icon_ok(img, x, y, col):
    line(img, x - 5, y, x - 1, y + 4, col, 3); line(img, x - 1, y + 4, x + 6, y - 5, col, 3)
def icon_x(img, x, y, col):
    line(img, x - 5, y - 5, x + 5, y + 5, col, 3); line(img, x + 5, y - 5, x - 5, y + 5, col, 3)

def bez(p0, p1, p2, s):
    return ((1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * p1[0] + s * s * p2[0], (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * p1[1] + s * s * p2[1])

def mini_field(img, t, u, ciclo=3.0):
    """campo visto de cima: a bola contorna a barreira e entra no gol"""
    x0, y0, x1, y1 = 62, 164, 232, 256
    rect(img, x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4, K['ink'])
    for y in range(y0, y1, 12): rect(img, x0, y, x1 - x0, 6, K['g1']); rect(img, x0, y + 6, x1 - x0, 6, K['g0'])
    rect(img, x0, y0, x1 - x0, 1, K['white']); rect(img, 110, y0, 1, 24, K['white']); rect(img, 190, y0, 1, 24, K['white']); rect(img, 110, y0 + 24, 81, 1, K['white'])
    rect(img, 133, y0 - 6, 34, 6, K['st1'])   # gol
    for j in range(4):   # barreira
        disc(img, 150 + j * 9, 206, 4, K['b2'], K['ink']); disc(img, 150 + j * 9, 206, 1.5, K['sk1'])
    p0, p1, p2 = (192, 250), (266, 196), (150, y0 - 2)
    for j in range(0, 21):   # trilha pontilhada
        if j % 2 == 0:
            px_, py = bez(p0, p1, p2, j / 20); rect(img, px_, py, 1, 1, K['white'])
    s = cl(((u % ciclo) / ciclo) * 1.25)
    bx, by = bez(p0, p1, p2, s)
    if s >= 1.0 and (u % ciclo) / ciclo < 0.95: rect(img, 133, y0 - 6, 34, 6, ep.ACC)   # gol!
    ball(img, bx, by, t, 3, 14)
    return (x0 - 2, y0 - 8, x1 + 2, y1 + 2)

def magnus(img, t, cx=135, cy=205):
    """bola grande girando; o ar passa e é empurrado pra um lado, a bola vai pro outro"""
    for j in range(5):   # linhas de ar da direita pra esquerda, desviando pra baixo
        yy0 = cy - 30 + j * 15; ph = (t * 60 + j * 13) % 40
        for i in range(0, 120, 4):
            x = 250 - i - ph % 4; bend = 0
            if x < cx + 10: bend = (cx + 10 - x) * 0.35 * (1 if yy0 < cy + 10 else 0.4)
            if (i + int(ph)) % 8 < 5: rect(img, x, yy0 + bend, 2, 1, K['b4'])
    ball(img, cx, cy, t, 16, 6)
    for j in range(8):   # seta de giro
        a = -t * 6 + j * 0.25; rect(img, cx + math.cos(a) * 22, cy + math.sin(a) * 22, 2, 2, ep.ACC)
    line(img, cx, cy - 22, cx, cy - 40, ep.ACC, 3); line(img, cx - 5, cy - 34, cx, cy - 41, ep.ACC, 3); line(img, cx + 5, cy - 34, cx, cy - 41, ep.ACC, 3)
    return (cx - 26, cy - 44, 255, cy + 40)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    img = np.roll(BG.copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, t)
    occ = []; flash = 0; wmood = 'ok'
    x = 50; bx0 = x + 20; by0 = GROUND - 4
    if cena == 'gancho':
        tO = W('O', 'gancho') - t0
        if u < tO:   # o sonho: chute que vira bola de fogo
            k = u - 0.3
            inf, bb = put(img, remo, kick_pose(k, t), x); occ.append(bb)
            if k < 0.55: ball(img, bx0, by0, t, 4, 0)
            else:
                f = (k - 0.55) / 1.6; bxx = lerp(bx0, 300, f); byy = by0 - 70 * math.sin(math.pi * cl(f * 0.8))
                if bxx < AW + 10:
                    fire_trail(img, bxx, byy, t, n=12); ball(img, bxx, byy, t, 5); occ.append((bxx - 50, byy - 10, bxx + 6, byy + 10))
            if 0.55 < k < 0.65: flash = 1
            wmood = 'wow'
        else:
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
            ball(img, bx0 + 10, by0, t, 4, 0)
            if u > W('testar', 'gancho') - t0: E.qmark(img, bb[2] + 2, bb[1] - 4, acc)
    elif cena == 'velocidade':
        tE = W('E', 'velocidade') - t0; tR = W('chutou', 'velocidade') - t0
        if u < tE:   # bola cruza o estádio, radar conta até 210
            cyc = (u % 2.4) / 2.4; bxx = lerp(-10, 300, cl(cyc / 0.35)); byy = 200 + 20 * math.sin(cyc * 6)
            if cyc < 0.35: speed_lines(img, bxx, byy); ball(img, bxx, byy, t, 4, 20)
            n = int(210 * ease(cl((u - 1.2) / 2.0))); occ.append(panel(img, f'{n} KM/H', 140, 226, acc))
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
            wmood = 'wow'
        else:   # o Remo chuta com tudo... e a bola rola um pouquinho
            k = u - tR + 0.3
            inf, bb = put(img, remo, kick_pose(k, t, fraco=False) if k > 0 else breathe(IDLE, t), x); occ.append(bb)
            f = ease(cl((k - 0.55) / 2.5)); bxx = lerp(bx0, bx0 + 70, f)
            ball(img, bxx, by0, t * (1 - f), 4, 6)
            if k > 2.5: E.qmark(img, bxx + 4, by0 - 18, acc)
            wmood = 'squint' if k > 1.5 else 'ok'
    elif cena == 'fogo':
        tP = W('Pra', 'fogo') - t0; tE = W('E', 'fogo') - t0; tN = W('Nenhuma', 'fogo') - t0
        if u < tP:   # bola a 210: o ar esquenta quase nada
            cyc = (u % 2.0) / 2.0; bxx = lerp(-10, 300, cl(cyc / 0.4))
            if cyc < 0.4: speed_lines(img, bxx, 190); ball(img, bxx, 190, t, 4, 20)
            occ.append(thermo(img, 200, 160, 60, 0.05 * ease(cl((u - 1.5) / 1.0)), acc, '+2°C'))
            inf, bb = put(img, remo, pose_for('look', u, t), x); occ.append(bb)
        elif u < tE:   # a 3.200 km/h: a capa chega perto de 400 graus
            k = u - tP; f = ease(cl(k / 2.5))
            cyc = (k % 1.2) / 1.2; bxx = lerp(-10, 300, cl(cyc / 0.25))
            if cyc < 0.25:
                fire_trail(img, bxx, 190, t, n=12, size=4 * f + 1); ball(img, bxx, 190, t, 4, 30)
            occ.append(thermo(img, 206, 156, 60, f, K['f0'], '400°C'))
            s = f'{int(round(210 + 2990 * f, -1)):,} KM/H'.replace(',', '.')
            occ.append(panel(img, s, 56, 226, acc))
            if k > 4.5: occ.append(panel(img, '2,5X O SOM', 56, 250, K['white']))
            inf, bb = put(img, remo, pose_for('lookup', u, t), x - 20); occ.append(bb)
            wmood = 'wow'
        else:   # e no humano? 15x o recorde, 200x a energia
            k = u - tE
            occ.append(hbar(img, 120, 170, 8, 1.0, K['white'], 'RECORDE'))
            occ.append(hbar(img, 120, 206, int(120 * ease(cl((k - 0.4) / 1.4))), 1.0, acc, '15X'))
            if u > W('pede', 'fogo') - t0: occ.append(panel(img, '200X ENERGIA', 104, 244, K['f2']))
            inf, bb = put(img, remo, pose_for('strain', u, t) if u < tN else pose_for('shrug', u, t), x); occ.append(bb)
            wmood = 'squint'
    elif cena == 'curva':
        tEm = W('Em', 'curva') - t0; tE = W('E', 'curva') - t0
        if u < tEm:
            occ.append(magnus(img, t))
            wmood = 'wow'
        elif u < tE:
            occ.append(mini_field(img, t, u - tEm))
        else:   # o Remo treina: chuta e a bola faz curva
            k = (u - tE) % 2.6
            inf, bb = put(img, remo, kick_pose(k, t), x); occ.append(bb)
            if k < 0.55: ball(img, bx0, by0, t, 4, 0)
            else:
                f = cl((k - 0.55) / 1.4); bxx = lerp(bx0, 250, f); byy = by0 - 60 * math.sin(math.pi * f) + 14 * math.sin(math.pi * f * 2)
                r = 4 - 1.5 * f
                for j in range(1, 6):   # rastro curvo
                    g = cl(f - j * 0.05); rect(img, lerp(bx0, 250, g), by0 - 60 * math.sin(math.pi * g) + 14 * math.sin(math.pi * g * 2), 1, 1, acc)
                ball(img, bxx, byy, t, r, 14); occ.append((bxx - 8, byy - 8, bxx + 8, byy + 8))
            wmood = 'wow'
    elif cena == 'placar':
        ts = [W('chute', 'placar'), W('Bola', 'placar', 0), W('Bola', 'placar', 1)]
        inf, bb = put(img, remo, pose_for('shrug' if t > W('Veredito', 'placar') else 'look', u, t), 40); occ.append(bb)
        items = [('FORTE', 'ok'), ('CURVA', 'ok'), ('FOGO', 'x')]
        rect(img, 70, 158, 160, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 164 + i * 19; ep.text(img, nm, 80, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 212, y + 7, K['g1'])
                    else: icon_x(img, 212, y + 7, K['f0'])
        if t >= W('Dois', 'placar'): draw_text(img, '2/3', 150 - tw('2/3', 2) // 2, 230, acc, 2)
        occ.append((68, 156, 232, 246))
        wmood = 'squint' if t > W('Veredito', 'placar') else 'ok'
    elif cena == 'loop':
        tQ = W('quem', 'loop') - t0
        if u < tQ:
            inf, bb = put(img, remo, kick_pose(u - 0.2, t), x + 30); occ.append(bb)
            if u < 0.75: ball(img, bx0 + 30, by0, t, 4, 0)
            else: ball(img, lerp(bx0 + 30, bx0 + 60, ease(cl((u - 0.75) / 1.5))), by0, t, 4, 4)
        else:   # pulando num pé só, fumacinha saindo do pé
            k = u - tQ; hop = abs(math.sin(k * 6)) * 6
            inf, bb = put(img, remo, HOLD, x + 60, ground=GROUND - hop); occ.append(bb)
            fx, fy = inf['anL']; rng = np.random.default_rng(int(t * 10))
            for j in range(5):
                a = (t * 1.5 + j * 0.2) % 1.0
                disc(img, fx + rng.uniform(-3, 3) + 4 * math.sin(t * 3 + j), fy - 4 - a * 26, 2 + a * 4, K['haze'] if a > 0.5 else K['st1'])
            ball(img, bx0 + 90, by0, t, 4, 0)
            wmood = 'squint'
        if t > DURATION - 0.6: flash = 1
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
