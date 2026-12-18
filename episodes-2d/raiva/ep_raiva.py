"""Ficar gigante e verde de raiva — motor 2D, narração edge-tts e legenda com efeito de leitura.
Design original: o Remo inflado (verde-oliva com sombra roxa, regata cinza rasgada só na gola, calça cargo cinza).
Nada de franquia: sem short roxo, sem verde-esmeralda, sem símbolo no peito.
python3 ep_raiva.py --frames 1,9.5   |   python3 ep_raiva.py A END tag"""
import math
import numpy as np
import epsm as E
import ep
from ep import rect, line, disc, ease, cl, lerp, tw, draw_text, hx, mixp
import novo as N
from novo import W, ST, K, AW, AH, GROUND, DURATION, put, yy, xx
import aliens, rig
from rig import V, sd_box, sd_ell, sd_capsule, rotz
from remo import remo
from kit import J, seg, darken, panel, hbar, icon_ok, icon_x, icon_meio, react, POINT

E.COLS = list(E.COLS)
for nome, cor in (('ol0', '#46702a'), ('ol1', '#6fa83a'), ('ol2', '#a8d468'), ('rd0', '#d85a5a'), ('rd1', '#ff8080'), ('rd2', '#ffb0a0'),
                  ('asf', '#3a3a44'), ('gr1', '#6b6f78')):
    E.COLS.append(cor); K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# sprites maiores que o canvas padrão (o gigante é largo e passa de escala 0,8)
_sprite0 = E.sprite
_SPB = {}
def sprite_big(build, pose, scale, yaw, flip=False):
    if build is remo and scale <= 0.82: return _sprite0(build, pose, scale, yaw, flip)
    Wd, H = int(118 * scale / 0.8) + 6, int(112 * scale / 0.8) + 6
    key = (build.__name__, E._pkey(pose), scale, yaw, flip)
    if key not in _SPB:
        im, info = rig.render(pose, yaw, size=(Wd, H), origin=(Wd // 2, 4), scale=scale, build=build, flip=flip)
        a = im[..., 3] > 0
        bot = np.nonzero(a.any(1))[0].max() if a.any() else H - 1
        _SPB[key] = (im, info, bot)
    return _SPB[key]
E.sprite = sprite_big

_m = aliens._m
_m('verde', ['#4e3046', '#46702a', '#6fa83a', '#a8d468'])     # verde-oliva com sombra roxa
_m('regata', ['#3a3a44', '#6b6f78', '#8e98a8', '#d4dce6'])
_m('cargo', ['#160c1c', '#3a3a44', '#525a6a', '#6b6f78'])
_m('olhoG', ['#6e5a7e', '#fff8e7', '#fff8e7', '#fff8e7'])
_m('roxo', ['#2e1e36', '#4e3046', '#4e3046', '#6e5a7e'])
_m('pelev', ['#a8403e', '#d85a5a', '#ff8080', '#ffb0a0'])     # o Remo vermelho de raiva
_m('olhoV', ['#46702a', '#6fa83a', '#a8d468', '#a8d468'])
_m('macacao', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('peleA', ['#46282e', '#6a4232', '#946244', '#bf8c5c'])
_m('infl', ['#46702a', '#6fa83a', '#a8d468', '#a8d468'])      # armadura inflável: brilho de plástico
_m('valvula', ['#160c1c', '#525a6a', '#8e98a8', '#d4dce6'])

def _giant_parts(P, skin='verde', shirt='regata', pants='cargo', bulk=True, eyes='olhoG'):
    L, J_ = rig.parts(P); out = []; nsc = nrb = nlt = 0
    for m, f in L:
        if m in ('wool', 'inside', 'cape'): continue
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = skin
        elif m == 'robe':
            nrb += 1; m = shirt if nrb in (1, 3) else pants if nrb == 2 else skin
        elif m == 'leath':
            nlt += 1; m = pants if nlt in (1, 4) else 'preto' if nlt <= 7 else skin
        elif m in ('skin', 'face'): m = skin
        elif m == 'eye': m = eyes
        out.append((m, f))
    Rch, Rpel, Rh, hc = J_['Rch'], J_['Rpel'], J_['Rhd'], J_['head']
    add = lambda m, f: out.append((m, f))
    if bulk:
        add(shirt, lambda p, c=J_['chest'] + Rch @ V(0, 0.5, 0.6): sd_box(p, c, (15.5, 11.5, 8.8), 6.5, Rch))           # peitoral largo
        for s, sg in (('L', 1), ('R', -1)):
            add(skin, lambda p, c=J_['sh' + s] + Rch @ V(sg * 0.8, 0.6, 0): sd_ell(p, c, V(7.6, 6.6, 7.0), Rch))   # ombro redondo
            add(skin, lambda p, a=J_['sh' + s], b=J_['el' + s]: sd_capsule(p, a, b, 6.4, 5.0))                     # bíceps
            add(skin, lambda p, a=J_['el' + s], b=J_['wr' + s]: sd_capsule(p, a, b, 5.2, 4.2))                     # antebraço
            add(skin, lambda p, c=J_['wr' + s] + J_['d2' + s] * 3.4: sd_ell(p, c, V(4.0, 4.0, 3.6)))                # punho grande
            add(pants, lambda p, a=J_['hp' + s], b=J_['kn' + s]: sd_capsule(p, a, b, 6.4, 5.0))                     # coxa
            add(pants, lambda p, a=J_['kn' + s], b=J_['an' + s]: sd_capsule(p, a, b, 4.8, 3.8))                     # canela
            add(pants, lambda p, c=(J_['hp' + s] + J_['kn' + s]) / 2 + Rpel @ V(sg * 5.6, 0, 0.8): sd_box(p, c, (1.4, 3.4, 3.0), 0.6, Rpel))  # bolso cargo
        add(skin, lambda p, c=J_['neck'] + Rch @ V(0, -1.0, 0): sd_ell(p, c, V(11.0, 5.0, 6.6), Rch))                  # trapézio
        # gola rasgada: a pele aparece num V irregular na frente da regata
        add(skin, lambda p, c=J_['chest'] + Rch @ V(0, 7.6, 8.4): sd_ell(p, c, V(4.6, 3.6, 2.2), Rch))
        add(skin, lambda p, c=J_['chest'] + Rch @ V(-3.0, 4.8, 9.0): sd_ell(p, c, V(1.6, 2.4, 1.2), Rch))
        add(skin, lambda p, c=J_['chest'] + Rch @ V(2.4, 4.2, 9.1): sd_ell(p, c, V(1.3, 2.0, 1.1), Rch))
    # cabelo escuro arrepiado em 3 pontas
    add('cabelo', lambda p, c=hc + Rh @ V(0, 3.6, -1.2): sd_ell(p, c, V(7.0, 5.6, 7.2), Rh))
    add('cabelo', lambda p, c=hc + Rh @ V(0, -0.6, -4.8): sd_ell(p, c, V(6.4, 5.0, 3.4), Rh))
    for x, z, rz in ((-4.2, 1.0, 0.5), (0.0, 0.0, 0.0), (4.2, 1.0, -0.5)):
        add('cabelo', lambda p, a=hc + Rh @ V(x * 0.6, 6.5, z), b=hc + Rh @ V(x * 1.35, 12.5, z - 1.0): sd_capsule(p, a, b, 2.6, 0.7))
    add('cabelo', lambda p, c=hc + Rh @ V(0, 4.6, 5.2): sd_ell(p, c, V(5.6, 1.6, 1.6), Rh))   # franja curta
    if eyes == 'olhoG':   # contorno roxo atrás dos olhos brancos
        for sg in (1, -1):
            add('roxo', lambda p, c=hc + Rh @ V(sg * 2.6, 1.4, 5.9): sd_ell(p, c, V(1.9, 1.5, 0.9), Rh))
    return out, J_

def gigante(P): return _giant_parts(P)
def meio(P):
    """meio caminho: o corpo do Remo, pele já verde, roupa preta esticando"""
    out, J_ = remo(P)
    return [({'pele': 'verde', 'barba': 'verde'}.get(m, m), f) for m, f in out], J_
def armadura(P):
    """a armadura inflável: mesma silhueta do gigante, plástico brilhante com costuras"""
    out, J_ = _giant_parts(P, skin='infl', shirt='infl', pants='infl', eyes='roxo')
    out = [(m if m != 'cabelo' else 'infl', f) for m, f in out]
    Rch = J_['Rch']
    out.append(('valvula', lambda p, c=J_['chest'] + Rch @ V(0, 2.0, -9.4): sd_capsule(p, c, c + Rch @ V(0, 0, -4.0), 2.2, 2.0)))
    return out, J_
def remo_red(P):
    out, J_ = remo(P)
    return [({'pele': 'pelev'}.get(m, m), f) for m, f in out], J_
def remo_red_eye(P):
    out, J_ = remo(P)
    return [({'pele': 'pelev', 'eyeD': 'olhoV'}.get(m, m), f) for m, f in out] + \
        [('olhoV', lambda p, c=J_['head'] + J_['Rhd'] @ V(sg * 2.6, 1.4, 6.3): sd_ell(p, c, V(1.4, 1.1, 0.8), J_['Rhd'])) for sg in (1, -1)], J_
def atleta(P):
    """levantador genérico: grande, macacão azul-escuro, cabeça raspada sem rosto marcado"""
    out, J_ = _giant_parts(P, skin='peleA', shirt='macacao', pants='macacao', eyes='peleA')
    out = [(m if m != 'cabelo' else 'peleA', f) for m, f in out if not (m == 'cabelo')]
    return out, J_

def putc(img, build, pose, x, ground=GROUND, scale=0.8, yaw=None, **kw):
    """put com as articulações na posição real do desenho (o info do rig não multiplica pela escala)"""
    yw = E.YAW if yaw is None else yaw
    inf, bb = put(img, build, pose, x, ground, scale=scale, yaw=yaw, **kw)
    im, info, bot = E.sprite(build, pose, scale, yw)
    Hh, Wd = im.shape[:2]; X = int(round(x - Wd / 2)); Y = int(round(ground - bot)); ox, oy = Wd // 2, 4
    return {k: (X + ox + (v[0] - ox) * scale, Y + Hh - oy - (Hh - oy - v[1]) * scale) for k, v in info.items()}, bb

ACCS = dict(hook='#6fa83a', ch1='#ff3b3b', ch2='#4da3ff', ch3='#ffb000', ch4='#6fa83a', score='#ffd34d', joke='#ff3b3b')
CH = dict(gancho='hook', adrenalina='ch1', massa='ch2', forca='ch3', volta='ch4', placar='score', loop='joke')
S = ST
SEALS = {S['adrenalina']: '1 RAIVA', S['massa']: '2 MASSA', S['forca']: '3 FORÇA', S['volta']: '4 VOLTA'}
LAB = [(0.0, W('O', 'gancho') - 0.1, 'GIGANTE VERDE', 'DE RAIVA?', 'white'),
       (W('O', 'gancho') - 0.1, W('Remo', 'gancho') - 0.1, 'DE ONDE VÊM', '400 KG?', 'acc'),
       (W('Remo', 'gancho') - 0.1, S['adrenalina'], 'COBAIA: REMO', None, 'acc'),
       (S['adrenalina'] + 1.2, W('soltarem', 'adrenalina'), 'PRIMEIRO:', 'A RAIVA', 'white'),
       (W('soltarem', 'adrenalina'), W('coração', 'adrenalina'), 'ADRENALINA', 'NO SANGUE', 'acc'),
       (W('coração', 'adrenalina'), W('Só', 'adrenalina'), 'CORAÇÃO', 'DISPARA', 'acc'),
       (W('Só', 'adrenalina'), W('E', 'adrenalina', 1), 'CRESCE: 0 MM', None, 'white'),
       (W('E', 'adrenalina', 1), W('nas', 'adrenalina'), 'RISCO DE INFARTO', 'MAIS QUE DOBRA', 'acc'),
       (W('nas', 'adrenalina'), S['massa'], 'NAS 2 HORAS', 'SEGUINTES', 'white'),
       (S['massa'] + 1.2, W('Um', 'massa'), 'E O TAMANHO?', None, 'white'),
       (W('Um', 'massa'), W('quatrocentos', 'massa'), '70 KG', 'VIRA 500 KG', 'acc'),
       (W('quatrocentos', 'massa'), W('aparecendo', 'massa'), '+430 KG', '= 6 PESSOAS', 'acc'),
       (W('aparecendo', 'massa'), W('Nenhum', 'massa'), 'EM SEGUNDOS?', None, 'white'),
       (W('Nenhum', 'massa'), W('engolir', 'massa'), 'NÃO SURGE', 'DO NADA', 'white'),
       (W('engolir', 'massa'), S['forca'], 'COMER 430 KG', 'ANTES', 'acc'),
       (S['forca'] + 1.2, W('O', 'forca'), 'E A FORÇA?', None, 'white'),
       (W('O', 'forca'), W('É', 'forca'), 'RECORDE: 511 KG', 'EM 2026', 'acc'),
       (W('É', 'forca'), W('E', 'forca', 1), 'MAIS DE 7', 'ADULTOS', 'acc'),
       (W('E', 'forca', 1), W('não', 'forca'), 'ANOS DE TREINO', None, 'white'),
       (W('não', 'forca'), S['volta'], 'RAIVA NÃO BASTA', None, 'acc'),
       (S['volta'] + 1.2, W('Os', 'volta'), 'E VOLTAR?', None, 'white'),
       (W('Os', 'volta'), W('Pra', 'volta', 1), '430 KG', 'SOMEM PRA ONDE?', 'acc'),
       (W('Pra', 'volta', 1), S['placar'], 'SÓ COM ARMADURA', 'INFLÁVEL', 'white'),
       (S['placar'], W('Veredito', 'placar'), 'PLACAR DO WATT', None, 'white'),
       (W('Veredito', 'placar'), W('vermelho', 'placar'), 'VEREDITO', None, 'acc'),
       (W('vermelho', 'placar'), S['loop'], 'VERMELHO', 'NÃO VERDE', 'acc'),
       (S['loop'] + 0.2, W('A', 'loop'), 'SÓ FICOU', 'VERMELHO', 'acc'),
       (W('A', 'loop'), DURATION, 'A NÃO SER QUE...', None, 'white')]
needle = N.needle_from([(0, 0.5), (W('coração', 'adrenalina'), 0.6), (W('milímetro', 'adrenalina'), 0.35), (W('dobra', 'adrenalina'), 0.3),
                        (W('quatrocentos', 'massa'), 0.18), (W('Nenhum', 'massa'), 0.06), (W('quinhentos', 'forca'), 0.2),
                        (W('não', 'forca'), 0.1), (W('evaporar', 'volta'), 0.04), (W('armadura', 'volta'), 0.15),
                        (W('Veredito', 'placar'), 0.0)])

P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
YF = math.pi / 2 * 0.3          # gigante quase de frente (mostra a largura)
YP = math.pi / 2 * 0.82         # quase perfil (levantamento terra)
ROAR = P(armL=(0.5, 1.0, 1.4), armR=(0.5, 1.0, 1.4), chest=(-0.15, 0, 0), head=(-0.3, 0, 0), legL=(0.2, 0.2, 0.3), legR=(-0.2, 0.2, 0.3))
LIFT = P(armL=(1.45, 0.15, 0.25), armR=(1.45, 0.15, 0.25), chest=(-0.1, 0, 0), head=(-0.1, 0, 0), legL=(0.25, 0.18, 0.35), legR=(-0.2, 0.18, 0.3))
GRAB = P(pel=(0.35, 0, 0), chest=(0.3, 0, 0), head=(-0.3, 0, 0), armL=(1.2, 0.15, 0.3), armR=(1.2, 0.15, 0.3), legL=(0.75, 0.18, 1.0), legR=(0.45, 0.18, 1.0))
ANGRY = P(armL=(0.25, 0.35, 1.5), armR=(0.25, 0.35, 1.5), chest=(0.12, 0, 0), head=(0.15, 0, 0), legL=(0.2, 0.2, 0.3), legR=(-0.15, 0.2, 0.3))
PUFF = P(armL=(0.1, 0.55, 1.2), armR=(0.1, 0.55, 1.2), chest=(-0.25, 0, 0), head=(-0.15, 0, 0), legL=(0.2, 0.22, 0.25), legR=(-0.15, 0.22, 0.25), hips_y=0.6)
TUG = P(armL=(0.45, 0.25, 0.15), armR=(0.45, 0.25, 0.15), chest=(0.18, 0, 0), head=(0.35, 0, 0))
TUG2 = P(armL=(0.3, 0.25, 0.1), armR=(0.3, 0.25, 0.1), chest=(0.05, 0, 0), head=(0.25, 0, 0), hips_y=0.5)
CHEST = P(armL=(0.9, 0.1, 2.0), armR=(0.2, 0.3, 0.4), chest=(0.15, 0.1, 0), head=(0.2, 0.1, 0))
SNAP = P(armL=(1.3, 0.3, 1.4), armR=(0.2, 0.3, 0.4), chest=(-0.05, 0.1, 0), head=(-0.05, 0.2, 0))
WAVE = P(armL=(2.6, 0.5, 0.6), armR=(0.2, 0.3, 0.4))
DLB = P(pel=(0.95, 0, 0), chest=(0.15, 0, 0), head=(-0.6, 0, 0), legL=(0.95, 0.08, 0.95), legR=(0.85, 0.08, 0.95), armL=(1.05, 0.04, 0.12), armR=(1.05, 0.04, 0.12))
DLM = P(pel=(0.45, 0, 0), chest=(0.05, 0, 0), head=(-0.3, 0, 0), legL=(0.45, 0.08, 0.45), legR=(0.4, 0.08, 0.45), armL=(0.5, 0.04, 0.12), armR=(0.5, 0.04, 0.12))
DLT = P(pel=(-0.06, 0, 0), chest=(-0.12, 0, 0), head=(0.0, 0, 0), legL=(0.05, 0.08, 0.1), legR=(0.0, 0.08, 0.1), armL=(0.08, 0.04, 0.12), armR=(0.08, 0.04, 0.12))

# ---------------- cenários ----------------
bands = E.bands
def build_parking(dusk=False):
    img = np.zeros((AH, AW, 3), np.uint8)
    if dusk: bands(img, [(0, 'deep'), (110, 'purp'), (170, 'f0'), (205, 'f1')])
    else: bands(img, [(0, 'b2'), (110, 'b3'), (175, 'b4')])
    rng = np.random.default_rng(5)
    for k in range(7):   # prédios lá atrás
        x = int(k * 42 + rng.uniform(-8, 8)); w = int(rng.uniform(26, 38)); h = int(rng.uniform(30, 60))
        col = K['purp'] if dusk else K['st1']
        rect(img, x, 228 - h, w, h, col)
        for r in range(h // 9):
            for c in range(w // 8): rect(img, x + 3 + c * 8, 228 - h + 4 + r * 9, 3, 4, K['f2'] if (dusk and (r + c + k) % 3 == 0) else (K['deep'] if dusk else K['b2']))
    rect(img, 0, 228, AW, 8, K['st0'])   # mureta
    for x in range(0, AW, 12): rect(img, x, 228, 1, 8, K['ink'])
    img[yy >= 236] = K['asf']
    img[(yy >= 236) & ((xx * 3 + yy * 7) % 23 == 0)] = K['st0']
    for x in range(6, AW, 60): line(img, x, 238, x - 18, GROUND + 30, K['f2'], 1)   # faixas da vaga
    rect(img, 0, GROUND + 30, AW, 2, K['f2'])
    return img
def build_lab(tint='b1'):
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b0'), (100, tint)])
    img[(yy > 100) & (yy < GROUND) & ((xx % 30 == 0) | (yy % 30 == 10))] = K['b0']
    rect(img, 0, GROUND - 16, AW, 2, K['st0'])   # rodapé
    img[yy >= GROUND - 2] = K['st1']; img[yy >= GROUND + 6] = K['st0']; img[yy >= GROUND + 30] = K['b0']
    img[(yy >= GROUND + 6) & ((xx + yy) % 16 == 0)] = K['st1']
    return img
def build_gym():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'ink'), (110, 'deep')])
    rect(img, 0, 168, AW, 58, K['b0']); rect(img, 0, 168, AW, 2, K['st0'])   # espelho
    for x in range(10, AW, 46): line(img, x, 172, x + 16, 224, K['b1'], 2)
    for x in (14, 120, 228):   # suportes de anilhas lá atrás
        rect(img, x, 196, 4, 40, K['st0'])
        for k in range(3): rect(img, x - 6, 204 + k * 10, 16, 6, K['ink'])
    img[yy >= 236] = K['ink']; img[(yy >= 236) & ((xx // 24 + yy // 12) % 2 == 0)] = K['deep']   # piso de borracha
    rect(img, 0, GROUND - 2, AW, 1, K['purp'])
    return img
BG = dict(parking=build_parking(), dusk=build_parking(True), lab=build_lab(), labw=build_lab('b2'), gym=build_gym())
LUGAR = dict(gancho='parking', adrenalina='lab', massa='labw', forca='gym', volta='parking', placar='lab', loop='dusk')

def cloud(img, x, y, s=1.0, col=None):
    col = K['white'] if col is None else col
    for dx, dy, r in ((0, 0, 7), (8, -3, 8), (17, 0, 7), (9, 3, 6)):
        disc(img, x + dx * s, y + dy * s, r * s, col)

def ambient(img, place, t):
    rng = np.random.default_rng(2)
    if place in ('parking', 'dusk'):
        for k in range(3):
            x = (rng.uniform(0, AW) + t * (4 + k * 2)) % (AW + 60) - 30
            cloud(img, x, 162 + k * 12, 0.9, (K['white'] if k % 2 else K['st2']) if place == 'parking' else K['haze'])
        if int(t * 1.5) % 2: rect(img, 248, 214, 3, 3, K['f0'])   # luz da cancela piscando
    else:
        for k in range(14):   # poeira no ar
            x = (rng.uniform(0, AW) + math.sin(t * 0.7 + k) * 8) % AW; y = (rng.uniform(150, GROUND) + t * 3) % (GROUND - 150) + 150
            img[int(y), int(x)] = K['st2'] if place != 'gym' else K['purp']

# ---------------- objetos ----------------
def car(img, x, yb, col, t=0.0, spin=0.0):
    """carro compacto de lado (frente para a direita): x = canto esquerdo, yb = base das rodas"""
    w = 74
    rect(img, x - 1, yb - 23, w + 2, 15, K['ink']); rect(img, x, yb - 22, w, 13, col)            # carroceria
    rect(img, x + 14, yb - 35, 38, 14, K['ink']); rect(img, x + 15, yb - 34, 36, 13, col)        # cabine
    rect(img, x + 18, yb - 32, 14, 9, K['b4']); rect(img, x + 35, yb - 32, 13, 9, K['b4'])      # janelas
    rect(img, x + 19, yb - 31, 3, 7, K['white'])
    rect(img, x, yb - 15, w, 2, K['ink'])
    rect(img, x + w - 4, yb - 20, 4, 4, K['f2']); rect(img, x, yb - 20, 3, 4, K['f0'])         # farol e lanterna
    for wx in (x + 15, x + 58):
        disc(img, wx, yb - 7, 7, K['ink']); disc(img, wx, yb - 7, 3, K['st2'])
        a = spin; rect(img, wx + 3 * math.cos(a) - 1, yb - 7 + 3 * math.sin(a) - 1, 2, 2, K['ink'])
    return (int(x - 2), int(yb - 36), int(x + w + 2), int(yb + 1))

def steam(img, hx_, hy_, t, n=3, col=None):
    """fumacinha de raiva saindo da cabeça"""
    col = K['white'] if col is None else col
    for k in range(n):
        a = (t * 1.6 + k / n) % 1.0
        for sg in (-1, 1):
            disc(img, hx_ + sg * (5 + a * 8), hy_ - 6 - a * 16, 1.5 + a * 2.5, col if a < 0.7 else K['st2'])

def sweat(img, inf, t, n=4, sp=1.3):
    hx_, hy_ = inf['head']
    for k in range(n):
        a = (t * sp + k * 0.27) % 1.0
        rect(img, hx_ - 6 + k * 4 + a * (k - n / 2) * 6, hy_ - 4 + a * 22 - 10 * math.sin(a * math.pi), 1, 2, K['b4'])

def shards(img, cx, cy, k, col):
    """pedacinhos da gola rasgando"""
    if k < 0 or k > 1: return
    rng = np.random.default_rng(11)
    for i in range(12):
        a = rng.uniform(-math.pi, 0); v = rng.uniform(20, 46)
        rect(img, cx + math.cos(a) * v * k, cy + math.sin(a) * v * k + 30 * k * k, 2, 2, col)

def ghost(img, build, pose, scale, x, ground, col, t, yaw=None):
    """contorno pontilhado de um sprite (o gigante que não existe)"""
    im, info, bot = E.sprite(build, pose, scale, E.YAW if yaw is None else yaw)
    a = im[..., 3] > 0; edge = a & ~(np.roll(a, 1, 0) & np.roll(a, -1, 0) & np.roll(a, 1, 1) & np.roll(a, -1, 1))
    X = int(x - im.shape[1] / 2); Y = int(ground - bot)
    edge = edge | (np.roll(edge, 1, 1) & a)
    ys, xs = np.nonzero(a)
    for y_, x_ in zip(ys, xs):
        if 0 <= Y + y_ < AH and 0 <= X + x_ < AW:
            if edge[y_, x_]:
                if (y_ + int(t * 10)) % 4: img[Y + y_, X + x_] = col
            elif (x_ + y_) % 3 == 0 and y_ % 2 == 0: img[Y + y_, X + x_] = col
    return (X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1)

def ecg(u):
    """forma de um batimento (0..1)"""
    if 0.10 < u < 0.16: return -0.25 * math.sin((u - 0.10) / 0.06 * math.pi)
    if 0.20 < u < 0.23: return 0.3 * (u - 0.20) / 0.03
    if 0.23 <= u < 0.27: return 0.3 - 1.6 * (u - 0.23) / 0.04
    if 0.27 <= u < 0.31: return -1.3 + 1.3 * (u - 0.27) / 0.04
    if 0.42 < u < 0.55: return -0.35 * math.sin((u - 0.42) / 0.13 * math.pi)
    return 0.0

def monitor(img, x, y, bpm, t, acc, alarm=False):
    """monitor cardíaco no pedestal: traço rolando, coração pulsando e número de batimentos"""
    w, h = 86, 62
    rect(img, x + w // 2 - 2, y + h, 4, GROUND - y - h, K['st0']); rect(img, x + w // 2 - 12, GROUND - 3, 24, 3, K['st0'])
    rect(img, x - 2, y - 2, w + 4, h + 4, K['ink']); rect(img, x - 1, y - 1, w + 2, h + 2, K['st1'] if not (alarm and int(t * 6) % 2) else acc)
    rect(img, x, y, w, h, K['b0'])
    per = 60.0 / bpm
    for i in range(w - 4):
        tt = t - (w - 4 - i) * 0.012 * (1 + 0 * bpm)
        v = ecg((tt / per) % 1.0)
        rect(img, x + 2 + i, y + 22 - v * 14, 1, 2, K['ol2'])
    beat = (t / per) % 1.0
    s_ = 4.2 if 0.2 < beat < 0.35 else 3.4
    E.heart_icon(img, x + 12, y + 46, s_, acc, K['ink'])
    n = f'{int(bpm)}'; draw_text(img, n, x + 24, y + 40, acc, 2); draw_text(img, 'BPM', x + 26 + tw(n, 2), y + 47, K['st2'], 1)
    return (x - 3, y - 3, x + w + 3, GROUND)

def gland(img, x, y, col):
    for k in range(6): rect(img, x - k - 1, y + k - 1, 2 * k + 3, 1, K['ink'])
    for k in range(5): rect(img, x - k, y + k, 2 * k + 1, 1, col)
    rect(img, x - 5, y + 5, 11, 4, K['rd0'])   # rim embaixo

def ruler(img, x, y_top, ppm, t, top_y, acc):
    """régua ao lado do Remo: o ponteiro treme no topo e não sobe nada"""
    rect(img, x - 1, y_top - 1, 10, GROUND - y_top + 1, K['ink']); rect(img, x, y_top, 8, GROUND - y_top, K['f2'])
    for k in range(0, int((GROUND - y_top) / ppm) + 1):
        yk = GROUND - k * ppm; rect(img, x, yk, 4 if k % 5 else 8, 1, K['ink'])
    py = top_y + (1 if int(t * 20) % 2 else 0)
    for k in range(5): rect(img, x + 10 + k, py - k, 1, 2 * k + 1, acc)
    rect(img, x - 30, py, 30, 1, acc)
    return (x - 31, y_top - 2, x + 16, GROUND)

def person(img, x, yb, col, h=34):
    """silhueta simples de adulto"""
    r = h * 0.13
    disc(img, x, yb - h + r, r + 1, K['ink']); disc(img, x, yb - h + r, r, col)
    bw = h * 0.36
    rect(img, x - bw / 2 - 1, yb - h + 2 * r, bw + 2, h * 0.46 + 1, K['ink']); rect(img, x - bw / 2, yb - h + 2 * r + 1, bw, h * 0.46 - 1, col)
    rect(img, x - bw / 2, yb - h * 0.3, bw * 0.42, h * 0.3, col); rect(img, x + bw * 0.08, yb - h * 0.3, bw * 0.42, h * 0.3, col)
    return (int(x - bw / 2 - 2), int(yb - h - 1), int(x + bw / 2 + 2), int(yb))

def seesaw(img, cx, ang, acc):
    """balança de gangorra: devolve as pontas (x, y) onde ficam os pesos"""
    py = GROUND - 22
    for k in range(18): rect(img, cx - k, py + k + 2, 2 * k + 1, 1, K['st0'])   # base triangular
    rect(img, cx - 18, py + 19, 36, 3, K['ink'])
    L = 92
    dx, dy = math.cos(ang) * L, math.sin(ang) * L
    line(img, cx - dx, py - dy, cx + dx, py + dy, K['ink'], 6); line(img, cx - dx, py - dy - 1, cx + dx, py + dy - 1, K['st2'], 3)
    disc(img, cx, py, 4, acc, K['ink'])
    return (cx - dx * 0.78, py - dy * 0.78 - 3), (cx + dx * 0.78, py + dy * 0.78 - 3)

def stopwatch(img, cx, cy, t, acc):
    disc(img, cx, cy, 15, K['ink']); disc(img, cx, cy, 13, K['white']); rect(img, cx - 3, cy - 20, 6, 4, K['ink'])
    a = t * 9 - math.pi / 2
    line(img, cx, cy, cx + math.cos(a) * 10, cy + math.sin(a) * 10, acc, 2); disc(img, cx, cy, 2, K['ink'])
    return (cx - 16, cy - 21, cx + 16, cy + 16)

def big_x(img, cx, cy, r, col, w=3):
    line(img, cx - r, cy - r, cx + r, cy + r, K['ink'], w + 3); line(img, cx + r, cy - r, cx - r, cy + r, K['ink'], w + 3)
    line(img, cx - r, cy - r, cx + r, cy + r, col, w); line(img, cx + r, cy - r, cx - r, cy + r, col, w)

def arrow(img, x0, y0, x1, y1, col, w=2):
    line(img, x0, y0, x1, y1, col, w)
    a = math.atan2(y1 - y0, x1 - x0)
    for s_ in (-1, 1): line(img, x1, y1, x1 - 6 * math.cos(a + s_ * 0.5), y1 - 6 * math.sin(a + s_ * 0.5), col, w)

def food_tower(img, x, yb, h, t):
    """pilha de pratos de comida do tamanho de um armário"""
    n = int(h / 12)
    cols = [K['f0'], K['ol1'], K['f1'], K['br2'], K['rd1']]
    for i in range(n):
        y = yb - 12 * (i + 1); wob = int(round(1.5 * math.sin(t * 3 + i * 0.7) * (i / 8)))
        for j, dx in enumerate((-15, 0, 15)):   # montinhos de comida
            disc(img, x + dx + wob, y + 7, 7, K['ink']); disc(img, x + dx + wob, y + 7, 6, cols[(i + j * 2) % 5])
            rect(img, x + dx + wob - 2, y + 4, 2, 2, K['white'])
        rect(img, x - 29 + wob, y + 9, 58, 4, K['ink']); rect(img, x - 28 + wob, y + 9, 56, 3, K['white'])   # prato
    return (x - 30, yb - 12 * n - 6, x + 30, yb)

def plate(img, cx, cy, r=17):
    """anilha vista de lado (atleta de perfil): disco grande na ponta da barra"""
    disc(img, cx, cy, r + 1, K['ink']); disc(img, cx, cy, r, K['b1']); disc(img, cx, cy, r * 0.75, K['b2']); disc(img, cx, cy, r * 0.25, K['st2'])
    disc(img, cx, cy, 3, K['ink'])
    return (int(cx - r - 2), int(cy - r - 2), int(cx + r + 2), int(cy + r + 2))

def calendar(img, x, y, n, k, acc):
    """calendário passando folhas: mostra 'ANO n'"""
    rect(img, x - 1, y - 1, 56, 52, K['ink']); rect(img, x, y, 54, 50, K['white']); rect(img, x, y, 54, 12, acc)
    for j in range(3): rect(img, x + 10 + j * 16, y - 4, 3, 7, K['st0'])
    s_ = str(n); draw_text(img, s_, x + 27 - tw(s_, 3) // 2, y + 17, K['ink'], 3)
    draw_text(img, 'ANO', x + 27 - tw('ANO', 1) // 2, y + 41, K['st0'], 1)
    if k > 0:   # folha voando
        fx = x + 40 + k * 30; fy = y - 2 - k * 26
        rect(img, fx - 10, fy, 20, 8 * (1 - k) + 3, K['st2']); rect(img, fx - 10, fy, 20, 1, K['ink'])
    return (x - 2, y - 6, x + 58, y + 52)

def smoke(img, cx, cy, k, t):
    if k <= 0: return
    r = 8 + 12 * k
    for col, dr in ((K['ink'], 1), (None, 0)):
        for i in range(8):
            a = i * math.tau / 8 + t * 0.6
            disc(img, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.6, 7 + dr + 3 * math.sin(t * 2 + i), col if col is not None else (K['st1'] if i % 2 else K['st0']))
    disc(img, cx, cy, 12, K['st1'])

def visor_remo(img, inf, t, sc=0.36):
    """janela no peito da armadura com o Remo pequeno dentro acenando"""
    cx, cy = inf['chest']; cy += 2
    rx, ry = 14, 15
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    img[m < 1.25] = K['ink']; img[m < 1.0] = K['b3']
    tmp = img.copy()
    pz = WAVE if int(t * 4) % 2 else dict(WAVE, armL=(2.6, 0.9, 1.2))
    putc(tmp, remo, pz, cx, ground=cy + ry + 12, scale=sc, shadow=False)
    sel = m < 1.0; img[sel] = tmp[sel]
    for k in range(3): rect(img, cx - rx + 4 + k * 3, cy - ry + 3 + k, 2, 1, K['b4'])   # brilho no vidro
    return (int(cx - rx - 1), int(cy - ry - 1), int(cx + rx + 1), int(cy + ry + 1))

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

def by_scale(s):
    """1x Remo, 1,6x meio caminho, 2,4x gigante"""
    return remo if s < 0.55 else meio if s < 0.85 else gigante

def angry(u, t):
    """parado vivo de raiva: punhos fechados, peito tremendo"""
    p = breathe(ANGRY, t)
    f = int(t * 12) % 4
    p['chest'] = (ANGRY['chest'][0] + [0, 0.04, -0.02, 0.05][f], 0, 0)
    p['head'] = (ANGRY['head'][0], 0.08 * math.sin(t * 9), 0)
    return p

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t); u = t - t0
    ch = CH[cena]; acc = hx(ACCS[ch]); ep.ACC = acc
    place = LUGAR[cena]
    img = np.roll(BG[place].copy(), int(round(2 * math.sin(t * 0.4))), 1)
    ambient(img, place, t)
    occ = []; flash = 0; wmood = 'ok'; shake = 0
    w = lambda p, k=0: W(p, cena, k) - t0
    if cena == 'gancho':
        tT = w('transformasse'); tF = w('Ficar'); tL = w('levantar'); tV = w('voltar'); tO = w('O'); tR = w('Remo')
        tD = tV - 0.4                      # larga o carro
        if u < tO:
            s = seg(u, [(0, 0.425), (tT, 0.425), (tT + 0.12, 0.74), (tT + 0.25, 0.62), (tT + 0.33, 0.68), (tT + 0.55, 0.68), (tT + 0.67, 1.12),
                        (tT + 0.8, 0.97), (tT + 0.9, 1.02), (tV, 1.02), (tV + 0.2, 1.08), (tV + 0.45, 0.7), (tV + 0.6, 0.76), (tV + 0.85, 0.425),
                        (tV + 1.0, 0.46), (tV + 1.1, 0.425)])
            s = round(s * 24) / 24
            b = by_scale(s); x = 92
            if u < tT: pose = angry(u, t)
            elif u < tL: pose = breathe(ROAR, t) if u < tT + 2.2 else breathe(mixp(ROAR, IDLE, 0.5), t)
            elif u < tV: pose = E.keyp([(0, breathe(mixp(ROAR, IDLE, 0.5), t)), (0.3, GRAB), (0.7, LIFT), (tD - tL, LIFT), (tD - tL + 0.25, breathe(IDLE, t)), (9, breathe(IDLE, t))], u - tL)
            else: pose = pose_for('recoil', u - tV, t) if u < tV + 1.2 else pose_for('look', u, t)
            if tL + 0.7 < u < tD: pose = dict(pose, chest=(pose['chest'][0] + 0.03 * math.sin(t * 25), 0, 0))
            sq = 1.0 + (0.06 * math.sin((u - tV) * 30) * cl(1 - (u - tV) / 1.1) if tV < u < tV + 1.1 else 0)
            inf, bb = putc(img, b, pose, x, scale=s, sq=sq); occ.append(bb)
            if u < tT + 0.6: steam(img, *inf['head'], t)
            if tT < u < tT + 1.0: wmood = 'wow'
            shards(img, inf['neck'][0] + 4, inf['neck'][1] + 8, (u - tT - 0.67) / 0.7, K['st1'])
            if tT + 0.6 < u < tT + 0.95: shake = 2
            if tF < u < tL - 0.2 and b is gigante:   # 3 metros
                top = bb[1]
                rect(img, 136, top, 2, GROUND - top, K['white']); rect(img, 132, top, 10, 2, K['white']); rect(img, 132, GROUND - 2, 10, 2, K['white'])
                occ.append(panel(img, '3 M', 146, (top + GROUND) // 2 - 10, acc)); occ.append((130, top - 1, 144, GROUND))
            # o carro
            kl = ease(cl((u - tL - 0.35) / 0.4)) if u < tD else 1 - ease(cl((u - tD) / 0.22))
            if tL < u < tV and b is gigante and kl > 0:
                hxm = (inf['wrL'][0] + inf['wrR'][0]) / 2; hym = max(inf['wrL'][1], inf['wrR'][1])
                cx_ = lerp(150, hxm - 6, kl); cyb = lerp(GROUND, hym + 8, kl) + (1 if int(t * 14) % 2 else 0) * (kl > 0.9)
                occ.append(car(img, cx_, cyb, K['f0'], t, t * 3))
            else:
                occ.append(car(img, 150, GROUND, K['f0'], t))
            if tD + 0.2 < u < tD + 0.45: shake = 2
            if tV < u < tV + 1.1:   # ar saindo como balão
                for k in range(6):
                    a = ((u - tV) * 2 + k / 6) % 1
                    rect(img, bb[0] - 4 - a * 20, inf['chest'][1] - 6 + k * 4, 4, 1, K['white'])
            wmood = 'wow' if tT < u < tV + 1.1 else 'ok'
        else:   # o Remo e o gigante que não existe
            k = u - tO
            if k < 0.07: flash = 1
            if u < tR - 0.1: pose = pose_for('lookup', u, t)
            else: pose = E.keyp([(0, pose_for('look', u, t)), (0.25, TUG), (0.5, TUG2), (0.75, TUG), (1.0, TUG2), (1.4, breathe(IDLE, t)), (9, pose_for('look', u, t))], u - tR + 0.1)
            occ.append(ghost(img, gigante, IDLE, 1.02, 170, GROUND, acc, t))
            if u > w('quatrocentos'): occ.append(panel(img, '400 KG?', 132, 200, acc))
            inf, bb = putc(img, remo, pose, 82, scale=0.62); occ.append(bb)
            if u < tR - 0.1: wmood = 'squint'
    elif cena == 'adrenalina':
        tQ = w('Quando'); tCe = w('cérebro'); tGl = w('glândulas'); tSo = w('soltarem'); tCo = w('coração'); tSu = w('sobe')
        tS = w('Só'); tMi = w('milímetro'); tE = w('E', 1); tDo = w('dobra'); tNa = w('nas')
        bpm = 72 + 68 * ease(cl((u - tCo + 0.2) / (tSu - tCo + 0.4)))
        if u < tS:
            if u < tQ: pose = angry(u, t)
            elif u < tCo: pose = pose_for('look', u, t)
            else: pose = E.keyp([(0, pose_for('look', u, t)), (0.3, CHEST), (2.2, CHEST), (2.6, angry(u, t)), (9, angry(u, t))], u - tCo)
            inf, bb = putc(img, remo, pose, 80, scale=0.95); occ.append(bb)
            if u < tQ: steam(img, *inf['head'], t)
            hx_, hy_ = inf['head']; px_, py_ = inf['pelvis']; cx_, cy_ = inf['chest']
            if u > tCe - 0.1:   # cérebro aceso
                r = 6 + (1 if int(t * 6) % 2 else 0)
                disc(img, hx_ - 1, hy_ - 5, r, K['rd1'], K['ink']); rect(img, hx_ - 4, hy_ - 7, 6, 1, K['rd0']); rect(img, hx_ - 2, hy_ - 3, 5, 1, K['rd0'])
            gx, gy = lerp(cx_, px_, 0.55), lerp(cy_, py_, 0.55)
            if u > tGl - 0.1:   # glândulas em cima dos rins
                gland(img, gx - 7, gy - 4, K['f1']); gland(img, gx + 6, gy - 4, K['f1'])
            if tCe < u < tSo + 0.4:   # sinal do cérebro descendo
                for k in range(6):
                    a = ((u - tCe) * 1.8 + k / 6) % 1
                    rect(img, lerp(hx_ - 1, gx, a), lerp(hy_, gy, a), 2, 2, acc)
            if u > tSo:   # gotas de adrenalina no sangue
                for k in range(10):
                    a = ((u - tSo) * 0.8 + k / 10) % 1
                    if a < 0.5: X_, Y_ = lerp(gx, cx_, a * 2), lerp(gy, cy_ - 4, a * 2)
                    else: X_, Y_ = lerp(cx_, inf['knL'][0], (a - 0.5) * 2), lerp(cy_ - 4, inf['knL'][1], (a - 0.5) * 2)
                    rect(img, X_ - 1, Y_ - 1, 2, 3, K['f1']); rect(img, X_ - 1, Y_ + 2, 2, 1, K['ink'])
            if u > tCo:
                beat = (t / (60 / bpm)) % 1
                E.heart_icon(img, cx_ + 2, cy_ - 4, 4.4 if 0.2 < beat < 0.35 else 3.4, acc, K['ink'])
            occ.append(monitor(img, 140, 168, bpm, t, acc, alarm=u > tSu))
            if tCo < u < tCo + 0.25: shake = 1
        elif u < tE:   # não cresce nem um milímetro
            pose = E.keyp([(0, pose_for('look', u, t)), (0.3, P(head=(0.45, 0.1, 0), chest=(0.15, 0, 0), armL=(0.3, 0.3, 0.6), armR=(0.3, 0.3, 0.6))), (9, P(head=(0.45, 0.1, 0), chest=(0.15, 0, 0), armL=(0.3, 0.3, 0.6), armR=(0.3, 0.3, 0.6)))], u - tS)
            pose = breathe(pose, t)
            inf, bb = putc(img, remo, pose, 80, scale=0.95); occ.append(bb)
            occ.append(ruler(img, 114, 160, 56 / 10, t, bb[1], acc))
            occ.append(monitor(img, 140, 168, bpm, t, acc, alarm=True))
            if u > tMi: wmood = 'squint'
        else:   # risco de infarto mais que dobra
            k = ease(cl((u - tDo + 0.1) / 0.5))
            pose = E.keyp([(0, breathe(IDLE, t)), (tDo - tE, breathe(IDLE, t)), (tDo - tE + 0.3, CHEST), (9, CHEST)], u)
            if u > tDo: pose = breathe(pose, t)
            inf, bb = putc(img, remo, pose, 74, scale=0.95); occ.append(bb)
            occ.append(hbar(img, 122, 172, 40, K['st2'], 'NORMAL'))
            draw_text(img, '1X', 168, 171, K['white'], 2)
            wv = 40 + 52 * k + (1 if (k > 0.9 and int(t * 10) % 2) else 0)
            occ.append(hbar(img, 122, 208, wv, acc, 'COM RAIVA'))
            if k > 0.95: draw_text(img, '2X+', 122 + wv + 4, 207, acc, 2)
            occ.append((120, 168, 238, 240))
            if tDo < u < tDo + 0.3: shake = 2
            if u > tNa - 0.1:   # relógio: 2 horas
                cx_, cy_ = 168, 251; disc(img, cx_, cy_, 8, K['ink']); disc(img, cx_, cy_, 7, K['white'])
                a = (u - tNa) * 6 - math.pi / 2
                line(img, cx_, cy_, cx_ + 5 * math.cos(a), cy_ + 5 * math.sin(a), acc, 1); line(img, cx_, cy_, cx_, cy_ - 4, K['ink'], 1)
                draw_text(img, '2 H', 180, 246, K['white'], 2); occ.append((159, 242, 214, 260))
            wmood = 'squint' if u > tDo else 'ok'
    elif cena == 'massa':
        tUm = w('Um'); tGi = w('gigante'); tQq = w('quinhentos'); tQ = w('quatrocentos'); tAp = w('aparecendo'); tN = w('Nenhum')
        tEl = w('Ele'); tEn = w('engolir'); tGu = w('guardar')
        if u < tN:
            land = tGi + 0.1
            if u < land: ang = -0.16 + 0.02 * math.sin(t * 3)
            else:
                k = u - land; ang = 0.16 - 0.32 * math.exp(-k * 4) * math.cos(k * 14)
            if u > tQ:   # cada pessoa que cai balança um pouco
                for i in range(6):
                    ti = tQ + 0.2 + i * 0.35
                    if 0 < u - ti < 0.4: ang += 0.02 * math.sin((u - ti) * 25) * (1 - (u - ti) / 0.4)
            (lx, ly), (rx, ry) = seesaw(img, 135, ang, acc)
            occ.append((40, min(ly, ry) - 6, 230, GROUND))
            inf, bb = putc(img, remo, pose_for('look', u, t) if u < tGi else react(u, t, [tGi + 0.2]), lx, ground=ly, scale=0.42); occ.append(bb)
            if u > tUm: occ.append(panel(img, '70 KG', 46, 240, K['white']))
            if tGi - 0.3 < u < tQ:   # o gigante cai no outro prato
                kd = ease(cl((u - tGi + 0.3) / 0.4))
                gy = lerp(ry - 80, ry, kd)
                if u > tGi + 0.1:
                    inf2, bb2 = putc(img, gigante, breathe(IDLE if u > tGi + 0.6 else ROAR, t), rx - 6, ground=gy, scale=0.86, yaw=YF); occ.append(bb2)
                    occ.append(panel(img, '500 KG', 96, 178, acc))
                    if u < tGi + 0.4: shake = 2
                wmood = 'wow'
            elif u >= tQ:   # contorno + 6 pessoas caindo uma a uma
                occ.append(ghost(img, gigante, IDLE, 0.86, rx - 6, ry, acc, t, yaw=YF))
                for i in range(6):
                    ti = tQ + 0.2 + i * 0.35
                    if u < ti - 0.3: continue
                    fall = ease(cl((u - ti + 0.3) / 0.3))
                    row = i // 3; px_ = rx - 22 + (i % 3) * 15 + row * 7; yb = ry - row * 7
                    occ.append(person(img, px_, lerp(yb - 70, yb, fall), K['st2'] if row else K['white'], 30))
                if u < tAp: occ.append(panel(img, '+430 KG', 92, 178, acc))
                else: occ.append(stopwatch(img, 112, 194, t, acc)); wmood = 'squint'
        elif u < tEl:   # nada vira matéria
            inf, bb = putc(img, remo, pose_for('shrug', u, t), 64); occ.append(bb)
            occ.append(panel(img, '0', 104, 188, K['white']))
            arrow(img, 132, 198, 150, 198, K['white'])
            occ.append(panel(img, '430 KG', 156, 188, acc))
            if u > tN + 0.8: big_x(img, 192, 198, 22, K['f0'], 2); occ.append((168, 174, 216, 222))
            wmood = 'squint'
        else:   # engolir uma pilha de comida do tamanho de um armário
            h = 96 * ease(cl((u - tEn + 0.3) / 0.8))
            if h > 9: occ.append(food_tower(img, 176, GROUND, h, t))
            if u < tGu: pose = pose_for('lookup', u, t)
            else: pose = E.keyp([(0, pose_for('lookup', u, t)), (0.3, CHEST), (9, CHEST)], u - tGu)
            if tEn + 0.6 < u < tEn + 1.0: pose = dict(pose, head=(0.25, 0.1, 0))   # engole em seco
            inf, bb = putc(img, remo, breathe(pose, t), 82); occ.append(bb)
            if u > tGu + 0.3 and int(t * 3) % 2: E.qmark(img, bb[2] + 2, bb[1] - 2, acc)
            wmood = 'squint' if u > tGu else 'ok'
    elif cena == 'forca':
        tO = w('O'); tQ = w('quinhentos'); tE7 = w('É'); tE = w('E', 1); tA = w('anos'); tN = w('não')
        if u < tN:
            if u < tO: pose = breathe(DLT, t)
            elif u < tQ: pose = E.keyp([(0, DLT), (0.7, DLB), (9, DLB)], u - tO)
            elif u < tE - 0.6: pose = E.keyp([(0, DLB), (0.35, DLM), (0.7, DLT), (99, DLT)], u - tQ)
            else: pose = E.keyp([(0, DLT), (0.35, DLM), (0.7, DLB), (1.1, DLT), (9, breathe(DLT, t))], u - tE + 0.6)
            if tQ + 0.7 < u < tE - 0.6: pose = dict(pose, chest=(DLT['chest'][0] + 0.03 * math.sin(t * 28), 0, 0))
            inf, bb = putc(img, atleta, pose, 84, scale=0.95, yaw=YP); occ.append(bb)
            hx_, hy_ = inf['wrL']
            holding = tO + 0.6 < u < tE + 0.1
            pyc = min(hy_ + 2, GROUND - 17) if holding else GROUND - 17
            pxc = hx_ if holding else 104
            occ.append(plate(img, pxc, pyc))
            n = int(511 * ease(cl((u - tQ) / 0.9))) if u > tQ else 0
            if u > tO: occ.append(panel(img, f'{n} KG', 150, 168, acc))
            if tQ + 0.65 < u < tQ + 0.72: flash = 1
            if tQ + 0.6 < u < tQ + 0.85: shake = 2
            if tE7 - 0.1 < u < tE:   # 7 adultos em degrau
                for i in range(7):
                    ti = tE7 + 0.1 + i * 0.2
                    if u < ti: continue
                    yb = GROUND - i * 6; x_ = 134 + i * 14
                    rect(img, x_ - 7, yb, 14, GROUND - yb + 1, K['st0'])
                    occ.append(person(img, x_, yb - int(4 * max(0, math.sin(math.pi * cl((u - ti) / 0.2)))), K['st2'], 34))
                occ.append((126, GROUND - 76, 236, GROUND))
            if u > tE:   # anos de treino: calendário passando folhas
                if u < tA: yr, kf = 1, 0
                else:
                    q = (u - tA) / 0.09; yr = min(12, 1 + int(q)); kf = (q % 1) if yr < 12 else 0
                occ.append(calendar(img, 160, 192, yr, kf, acc))
                wmood = 'wow' if u < tA + 1.2 else 'ok'
            elif u > tQ: wmood = 'wow'
        else:   # o Remo com raiva tenta e a barra nem sai do chão
            k = u - tN
            pose = E.keyp([(0, breathe(IDLE, t)), (0.3, DLB), (9, DLB)], k)
            if k > 0.3: pose = dict(pose, chest=(DLB['chest'][0] + [0, 0.05, -0.03, 0.06][int(t * 12) % 4], 0, 0))
            inf, bb = putc(img, remo_red, pose, 96, scale=0.8, yaw=YP); occ.append(bb)
            occ.append(plate(img, inf['wrL'][0] if k > 0.3 else 122, GROUND - 17))
            steam(img, *inf['head'], t)
            if int(t * 8) % 2: draw_text(img, '0 KG', 150, 200, acc, 2)
            occ.append((148, 198, 200, 214))
            wmood = 'squint'
    elif cena == 'volta':
        tOs = w('Os'); tSu = w('sumir'); tPr = w('Pra'); tNa = w('Não'); tEv = w('evaporar'); tP2 = w('Pra', 1); tAr = w('armadura'); tEn = w('engenharia')
        if u < tNa:
            s = seg(u, [(0, 1.02), (tSu, 1.02), (tSu + 0.2, 1.08), (tSu + 0.45, 0.74), (tSu + 0.6, 0.8), (tSu + 0.85, 0.58), (tSu + 1.0, 0.62), (tSu + 1.1, 0.6)])
            s = round(s * 24) / 24
            b = by_scale(s); b = remo if (b is meio and u > tSu + 0.7) else b
            yaw = YF if b is gigante else None
            pose = breathe(IDLE, t) if u < tSu else (pose_for('recoil', u - tSu, t) if u < tSu + 1.3 else pose_for('look', u, t))
            sq = 1.0 + (0.07 * math.sin((u - tSu) * 30) * cl(1 - (u - tSu) / 1.1) if tSu < u < tSu + 1.1 else 0)
            inf, bb = putc(img, b, pose, 92, scale=s, sq=sq, yaw=yaw); occ.append(bb)
            if tSu < u < tSu + 1.1:
                for k in range(6):
                    a = ((u - tSu) * 2 + k / 6) % 1
                    rect(img, bb[2] + 2 + a * 22, inf['chest'][1] - 8 + k * 4, 4, 1, K['white'])
                wmood = 'wow'
            if u > tOs:
                occ.append(panel(img, '430 KG', 150, 176, acc))
                arrow(img, 186, 200, 186, 222, K['white'])
                if u > tPr - 0.1: draw_text(img, '?', 180, 228, acc, 3); occ.append((176, 196, 200, 252))
        elif u < tP2:   # evaporar carne num estalo: não
            k = u - tNa
            pose = E.keyp([(0, pose_for('look', u, t)), (0.3, SNAP), (0.6, dict(SNAP, armL=(1.3, 0.3, 1.0))), (1.2, SNAP), (9, pose_for('shrug', u, t))], k)
            inf, bb = putc(img, remo, pose, 92, scale=0.6); occ.append(bb)
            ks = cl((u - tEv) / 0.5)
            smoke(img, 168, 210, ks, t)
            if u > tEv + 0.7: big_x(img, 168, 210, 13, K['f0'], 2); wmood = 'squint'
            occ.append((138, 188, 200, 234))
        else:   # só uma armadura que infla
            if u < tAr:
                inf, bb = putc(img, remo, pose_for('look', u, t), 92, scale=0.6); occ.append(bb)
                for k in range(4):   # a roupa murcha no chão
                    rect(img, 140 + k * 6, GROUND - 6 + (k % 2), 22, 6, K['ol1'] if k % 2 else K['ol0'])
                rect(img, 140, GROUND - 7, 46, 1, K['ink']); occ.append((138, GROUND - 9, 190, GROUND))
            else:
                k = u - tAr
                s = seg(k, [(0, 0.6), (0.2, 0.9), (0.35, 0.82), (0.5, 1.08), (0.65, 0.98), (0.8, 1.02)])
                s = round(s * 24) / 24
                pose = breathe(IDLE, t) if u < tEn else E.keyp([(0, breathe(IDLE, t)), (0.3, ROAR), (9, breathe(ROAR, t))], u - tEn)
                inf, bb = putc(img, armadura, pose, 100, scale=s, yaw=YF); occ.append(bb)
                for j in range(3):   # costuras
                    rect(img, inf['chest'][0] - 16 + j * 16, inf['chest'][1] + 14, 1, 10, K['ol0'])
                if s > 0.95: occ.append(visor_remo(img, inf, t))
                for j in range(5):   # ar saindo da válvula
                    a = (t * 2.5 + j / 5) % 1
                    rect(img, bb[0] - 2 - a * 16, inf['chest'][1] - 10 - a * 6 + j, 3, 1, K['white'])
                wmood = 'wow' if k < 1.0 else 'ok'
    elif cena == 'placar':
        ts = [W('raiva', 'placar'), W('Força', 'placar'), W('Quatrocentos', 'placar')]
        tv = W('Veredito', 'placar'); tvm = W('vermelho', 'placar')
        b = remo_red if t > tvm else remo
        inf, bb = putc(img, b, pose_for('shrug' if t > tv else 'look', u, t), 48, scale=0.6); occ.append(bb)
        if t > tvm: steam(img, *inf['head'], t, 2)
        items = [('CORAÇÃO A MIL', 'ok'), ('FORÇA RECORDE', 'meio'), ('+400 KG JÁ', 'x')]
        rect(img, 66, 160, 175, 66, K['ink'])
        for i, ((nm, who), ta) in enumerate(zip(items, ts)):
            if t >= ta - 0.3:
                y = 166 + i * 20; ep.text(img, nm, 70, y, K['white'], 2, record=False)
                if t >= ta + 0.5:
                    if who == 'ok': icon_ok(img, 232, y + 7, K['ol1'])
                    elif who == 'meio': icon_meio(img, 232, y + 7, K['f2'])
                    else: icon_x(img, 232, y + 7, K['f0'])
        occ.append((64, 158, 242, 228))
        if t > tv:
            k = ease(cl((t - tv) / 0.3)); occ.append(panel(img, 'IMPOSSÍVEL', 98 + int(6 * (1 - k)), 234, K['f0']))
            if t - tv < 0.25: shake = 2
        wmood = 'squint' if t > tv else 'ok'
    elif cena == 'loop':
        tFi = w('Ficou'); tVe = w('vermelho') - 0.5; tCa = w('camisa'); tSu = w('suou'); tA = w('A'); tQu = w('que')
        if u < tFi: pose = pose_for('look', u, t)
        elif u < tCa: pose = angry(u, t) if int((u - tFi) * 2) % 2 == 0 else breathe(PUFF, t)
        else: pose = E.keyp([(0, angry(u, t)), (0.3, PUFF), (tA - tCa - 0.3, PUFF), (tA - tCa, pose_for('look', u, t)), (99, pose_for('look', u, t))], u - tCa)
        if tCa < u < tA - 0.3: pose = dict(pose, chest=(PUFF['chest'][0] + 0.04 * math.sin(t * 20), 0, 0))
        b = remo_red if u > tVe else remo
        green = tQu + 0.15 < u < tQu + 0.15 + 2 / 12
        if green: b = remo_red_eye
        if b is not remo and int(t * 6) % 2:   # calor da raiva em volta do corpo
            im_, _, bot_ = E.sprite(b, pose, 1.05, E.YAW)
            a_ = im_[..., 3] > 0; ring = (np.roll(a_, 2, 1) | np.roll(a_, -2, 1) | np.roll(a_, 2, 0)) & ~a_
            X_ = int(round(124 - im_.shape[1] / 2)); Y_ = GROUND - bot_
            ys, xs = np.nonzero(ring)
            for y_, x_ in zip(ys, xs):
                if (x_ + y_) % 2 == 0 and 0 <= Y_ + y_ < GROUND: img[Y_ + y_, X_ + x_] = K['rd0']
        inf, bb = putc(img, b, pose, 124, scale=1.05); occ.append(bb)
        if tFi < u < tA: steam(img, *inf['head'], t)
        if u > tSu - 0.2: sweat(img, inf, t, 6, 1.8)
        if green:
            x0, y0, x1, y1 = bb; sub = img[y0:y1, x0:x1]
            m = np.all(sub == K['ol2'], -1) | np.all(sub == K['ol1'], -1) | np.all(sub == K['ol0'], -1)
            ys, xs = np.nonzero(m)
            for y_, x_ in zip(ys, xs): disc(img, x0 + x_ + 0.5, y0 + y_ + 0.5, 2.2, K['ol1'])
            for y_, x_ in zip(ys, xs): img[y0 + y_, x0 + x_] = K['ol2']
        if tVe < u < tVe + 0.2: shake = 1
        wmood = 'squint' if u < tA else 'wow'
        if t > DURATION - 0.6: flash = 1
    if shake: img = np.roll(img, int(round(shake * math.sin(t * 60))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, flash, check)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
