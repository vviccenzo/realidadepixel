"""Ficar gigante e verde de raiva — PADRÃO V2 (piloto). Motor 2D, narração edge-tts, legenda com efeito de leitura.
Design original: o Remo inflado (verde-oliva com sombra roxa, regata cinza rasgada só na gola, calça cargo cinza).
Nada de franquia: sem short roxo, sem verde-esmeralda, sem símbolo no peito.
Layout v2: GROUND 340, cena na faixa y 140..345, canto do Watt (x >= 232, y 136..166) livre.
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
from kit import seg, panel, icon_ok, icon_x, POINT, react

# ---------------- paleta do episódio ----------------
E.COLS = list(E.COLS)
NOVAS = (('ol0', '#46702a'), ('ol1', '#6fa83a'), ('ol2', '#a8d468'), ('rd0', '#d85a5a'), ('rd1', '#ff8080'), ('rd2', '#ffb0a0'),
         ('asf', '#3a3a44'), ('gr1', '#6b6f78'), ('yel', '#f0c030'),
         # o Remo ficando vermelho em 3 passos (o tom avança)
         ('r1b', '#cc7a62'), ('r1c', '#eb9a80'), ('r1d', '#fbd0a8'),
         ('r2a', '#8a3a3a'), ('r2b', '#cf5a50'), ('r2c', '#f07a6a'), ('r2d', '#ffb09a'),
         ('r3a', '#7a2030'), ('r3b', '#c03038'), ('r3c', '#f04a48'), ('r3d', '#ff8a7a'))
for nome, cor in NOVAS:
    if cor not in E.COLS: E.COLS.append(cor)
    K[nome] = hx(cor)
ep.BASE = E.COLS
ep.K.clear(); ep.K.update(K)

# sprites: tela de desenho proporcional à escala (nada de braço cortado quando ergue o carro)
_SPB = {}
def sprite_big(build, pose, scale, yaw, flip=False):
    Wd, H = int(150 * scale) + 12, int(150 * scale) + 12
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
_m('pele1', ['#8a4e44', '#cc7a62', '#eb9a80', '#fbd0a8'])     # o Remo ficando vermelho (3 passos)
_m('pele2', ['#8a3a3a', '#cf5a50', '#f07a6a', '#ffb09a'])
_m('pele3', ['#7a2030', '#c03038', '#f04a48', '#ff8a7a'])
_m('macacao', ['#10142e', '#1e2e5e', '#3456a0', '#6e98d8'])
_m('peleA', ['#46282e', '#6a4232', '#946244', '#bf8c5c'])
_m('tenis', ['#525a6a', '#d4dce6', '#fff8e7', '#fff8e7'])
_m('cinto', ['#160c1c', '#46282e', '#6a4232', '#946244'])
_m('aco', ['#6a4232', '#e07a44', '#f0c030', '#fbe2a0'])        # armadura de engenharia (amarelo de máquina)
_m('motor', ['#160c1c', '#2e1e36', '#525a6a', '#8e98a8'])
_m('vidro', ['#10142e', '#3456a0', '#6e98d8', '#a8dcff'])


def _giant_parts(P, skin='verde', shirt='regata', pants='cargo', shin=None, bulk=True, eyes='olhoG', hair='cabelo', shoes='preto', face=None):
    L, J_ = rig.parts(P); out = []; nsc = nrb = nlt = 0
    shin = shin or pants; face = face or skin
    for m, f in L:
        if m in ('wool', 'inside', 'cape'): continue
        if m == 'scarf':
            nsc += 1
            if nsc <= 2: continue
            m = skin
        elif m == 'robe':
            nrb += 1; m = shirt if nrb in (1, 3) else pants if nrb == 2 else skin
        elif m == 'leath':
            nlt += 1; m = shin if nlt in (1, 4) else shoes if nlt <= 7 else skin
        elif m == 'skin': m = skin
        elif m == 'face': m = face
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
            add(shin, lambda p, a=J_['kn' + s], b=J_['an' + s]: sd_capsule(p, a, b, 4.8, 3.8))                      # canela
            if pants == 'cargo':
                add(pants, lambda p, c=(J_['hp' + s] + J_['kn' + s]) / 2 + Rpel @ V(sg * 5.6, 0, 0.8): sd_box(p, c, (1.4, 3.4, 3.0), 0.6, Rpel))  # bolso cargo
        add(skin, lambda p, c=J_['neck'] + Rch @ V(0, -1.0, 0): sd_ell(p, c, V(11.0, 5.0, 6.6), Rch))                  # trapézio
        if shirt == 'regata':   # gola rasgada: a pele aparece num V irregular na frente da regata
            add(skin, lambda p, c=J_['chest'] + Rch @ V(0, 7.6, 8.4): sd_ell(p, c, V(4.6, 3.6, 2.2), Rch))
            add(skin, lambda p, c=J_['chest'] + Rch @ V(-3.0, 4.8, 9.0): sd_ell(p, c, V(1.6, 2.4, 1.2), Rch))
            add(skin, lambda p, c=J_['chest'] + Rch @ V(2.4, 4.2, 9.1): sd_ell(p, c, V(1.3, 2.0, 1.1), Rch))
    if hair == 'cabelo':   # cabelo escuro arrepiado em 3 pontas
        add('cabelo', lambda p, c=hc + Rh @ V(0, 3.6, -1.2): sd_ell(p, c, V(7.0, 5.6, 7.2), Rh))
        add('cabelo', lambda p, c=hc + Rh @ V(0, -0.6, -4.8): sd_ell(p, c, V(6.4, 5.0, 3.4), Rh))
        for x, z in ((-4.2, 1.0), (0.0, 0.0), (4.2, 1.0)):
            add('cabelo', lambda p, a=hc + Rh @ V(x * 0.6, 6.5, z), b=hc + Rh @ V(x * 1.35, 12.5, z - 1.0): sd_capsule(p, a, b, 2.6, 0.7))
        add('cabelo', lambda p, c=hc + Rh @ V(0, 4.6, 5.2): sd_ell(p, c, V(5.6, 1.6, 1.6), Rh))   # franja curta
    elif hair == 'curto':   # cabelo raspado curto (atleta)
        add('cabelo', lambda p, c=hc + Rh @ V(0, 2.6, -1.0): sd_ell(p, c, V(6.9, 6.2, 7.3), Rh))
    if eyes == 'olhoG':   # contorno roxo atrás dos olhos brancos
        for sg in (1, -1):
            add('roxo', lambda p, c=hc + Rh @ V(sg * 2.6, 1.4, 5.9): sd_ell(p, c, V(1.9, 1.5, 0.9), Rh))
    return out, J_


def gigante(P): return _giant_parts(P)
def meio(P):
    """meio caminho: o corpo do Remo, pele já verde"""
    out, J_ = remo(P)
    return [({'pele': 'verde', 'barba': 'verde'}.get(m, m), f) for m, f in out], J_
def _rem_tone(nome):
    def b(P):
        out, J_ = remo(P)
        return [({'pele': nome}.get(m, m), f) for m, f in out], J_
    b.__name__ = 'remo_' + nome
    return b
remo_r1, remo_r2, remo_r3 = _rem_tone('pele1'), _rem_tone('pele2'), _rem_tone('pele3')
RED = [remo, remo_r1, remo_r2, remo_r3]


def atleta(P):
    """levantador original: grande, macacão azul de alça, pele morena, cabelo raspado, cinto e tênis brancos"""
    out, J_ = _giant_parts(P, skin='peleA', shirt='macacao', pants='macacao', shin='peleA', eyes='eyeD', hair='curto', shoes='tenis')
    Rpel = J_['Rpel']
    out.append(('cinto', lambda p, c=J_['pelvis'] + Rpel @ V(0, 6.5, 0): sd_box(p, c, (13.6, 2.6, 9.0), 1.2, Rpel)))
    return out, J_


def armadura(P):
    """exoesqueleto de engenharia: aço, motores nas juntas, janela no peito (o Remo vai dentro)"""
    out, J_ = _giant_parts(P, skin='aco', shirt='aco', pants='aco', eyes='vidro', hair='nenhum', shoes='aco', face='aco')
    Rch = J_['Rch']; add = lambda m, f: out.append((m, f))
    for s in 'LR':
        for j, r in (('sh', 5.2), ('el', 4.2), ('kn', 4.4), ('hp', 4.6)):
            add('motor', lambda p, c=J_[j + s] + Rch @ V(0, 0, 4.0), r=r: sd_ell(p, c, V(r, r, 3.0), Rch))
    add('vidro', lambda p, c=J_['head'] + J_['Rhd'] @ V(0, 1.0, 5.2): sd_box(p, c, (5.0, 1.6, 2.0), 0.8, J_['Rhd']))   # viseira
    return out, J_


def putc(img, build, pose, x, ground=GROUND, scale=0.8, yaw=None, **kw):
    """put com as articulações na posição real do desenho (o info do rig não multiplica pela escala)"""
    yw = E.YAW if yaw is None else yaw
    inf, bb = put(img, build, pose, x, ground, scale=scale, yaw=yaw, **kw)
    im, info, bot = E.sprite(build, pose, scale, yw)
    Hh, Wd = im.shape[:2]; X = int(round(x - Wd / 2)); Y = int(round(ground - bot)); ox, oy = Wd // 2, 4
    return {k: (X + ox + (v[0] - ox) * scale, Y + Hh - oy - (Hh - oy - v[1]) * scale) for k, v in info.items()}, bb


P = E.P; IDLE = E.IDLE; breathe = E.breathe; pose_for = E.pose_for
eout = ep.eout
YF = math.pi / 2 * 0.3          # quase de frente (mostra a largura)
YC = 0.0                        # de frente para a câmera
RS = 0.8                        # Remo: a mesma escala em todas as cenas (82 px de altura)
GS = 1.36                       # gigante (3 m contra 1,75 m: 141 px)
ROAR = P(armL=(0.5, 1.0, 1.4), armR=(0.5, 1.0, 1.4), chest=(-0.15, 0, 0), head=(-0.3, 0, 0), legL=(0.2, 0.2, 0.3), legR=(-0.2, 0.2, 0.3))
GRAB = P(pel=(0.35, 0, 0), chest=(0.3, 0, 0), head=(-0.3, 0, 0), armL=(1.2, 0.15, 0.3), armR=(1.2, 0.15, 0.3), legL=(0.75, 0.18, 1.0), legR=(0.45, 0.18, 1.0))
HALF = P(armL=(0.5, 1.6, 1.2), armR=(0.5, 1.6, 1.2), chest=(-0.1, 0, 0), head=(-0.15, 0, 0), legL=(0.3, 0.35, 0.4), legR=(-0.25, 0.35, 0.35))
OVER = P(armL=(0.3, 2.5, 0.5), armR=(0.3, 2.5, 0.5), chest=(-0.1, 0, 0), head=(-0.15, 0, 0), legL=(0.3, 0.35, 0.4), legR=(-0.25, 0.35, 0.35))   # carro acima da cabeça, rosto à mostra
ANGRY = P(armL=(0.25, 0.35, 1.5), armR=(0.25, 0.35, 1.5), chest=(0.12, 0, 0), head=(0.15, 0, 0), legL=(0.2, 0.2, 0.3), legR=(-0.15, 0.2, 0.3))
FIST = P(armL=(1.1, 0.2, 2.0), armR=(0.8, 0.2, 2.2), chest=(0.15, 0.2, 0), head=(0.1, 0.1, 0), legL=(0.35, 0.2, 0.4), legR=(-0.3, 0.2, 0.3))
PUFF = P(armL=(0.1, 0.55, 1.2), armR=(0.1, 0.55, 1.2), chest=(-0.25, 0, 0), head=(-0.15, 0, 0), legL=(0.2, 0.22, 0.25), legR=(-0.15, 0.22, 0.25), hips_y=0.6)
TUG = P(armL=(0.45, 0.25, 0.15), armR=(0.45, 0.25, 0.15), chest=(0.18, 0, 0), head=(0.35, 0, 0))
TUG2 = P(armL=(0.3, 0.25, 0.1), armR=(0.3, 0.25, 0.1), chest=(0.05, 0, 0), head=(0.25, 0, 0), hips_y=0.5)
CHEST = P(armL=(0.9, 0.1, 2.0), armR=(0.2, 0.3, 0.4), chest=(0.15, 0.1, 0), head=(0.2, 0.1, 0))
SNAP = P(armL=(1.3, 0.3, 1.4), armR=(0.2, 0.3, 0.4), chest=(-0.05, 0.1, 0), head=(-0.05, 0.2, 0))
WAVE = P(armL=(2.6, 0.5, 0.6), armR=(0.2, 0.3, 0.4))
WAVE2 = P(armL=(2.6, 0.9, 1.2), armR=(0.2, 0.3, 0.4))
POINTC = P(armL=(1.7, 0.1, 0.05), armR=(0.15, 0.25, 0.4), chest=(0.1, 0, 0))      # aponta para quem assiste (de frente)
SHOCK = P(chest=(-0.3, -0.1, 0), head=(-0.25, 0, 0), armL=(0.9, 0.9, 1.6), armR=(0.9, 0.9, 1.6), legL=(0.3, 0.15, 0.4), legR=(-0.2, 0.15, 0.3))
EAT = P(armL=(1.2, 0.2, 2.3), armR=(0.2, 0.3, 0.4), chest=(0.05, 0, 0), head=(0.1, 0.0, 0))
FLEX = P(armL=(1.5, 1.2, 2.2), armR=(1.5, 1.2, 2.2), chest=(-0.05, 0, 0), head=(0.0, 0, 0), legL=(0.15, 0.25, 0.3), legR=(-0.1, 0.25, 0.3))
# levantamento terra visto de frente: barra comprida na altura das mãos
DLB = P(pel=(0.9, 0, 0), chest=(0.25, 0, 0), head=(-0.8, 0, 0), legL=(1.4, 0.35, 1.9), legR=(1.4, 0.35, 1.9), armL=(1.15, 0.1, 0.15), armR=(1.15, 0.1, 0.15))
DLM = P(pel=(0.45, 0, 0), chest=(0.1, 0, 0), head=(-0.4, 0, 0), legL=(0.8, 0.32, 1.0), legR=(0.8, 0.32, 1.0), armL=(0.55, 0.1, 0.15), armR=(0.55, 0.1, 0.15))
DLT = P(pel=(-0.05, 0, 0), chest=(-0.1, 0, 0), head=(0.0, 0, 0), legL=(0.05, 0.28, 0.12), legR=(0.05, 0.28, 0.12), armL=(0.08, 0.1, 0.15), armR=(0.08, 0.1, 0.15))

# ---------------- tempo, cores, títulos ----------------
S = ST
D = DURATION
def g(p, k=0): return W(p, 'gancho', k)
def a_(p, k=0): return W(p, 'adrenalina', k)
def m_(p, k=0): return W(p, 'massa', k)
def f_(p, k=0): return W(p, 'forca', k)
def v_(p, k=0): return W(p, 'volta', k)
def p_(p, k=0): return W(p, 'placar', k)
def l_(p, k=0): return W(p, 'loop', k)
LOOPEND = 1.0                  # último segundo: volta ao 1º quadro (loop)

ACCS = dict(hook='#6fa83a', ch1='#ff3b3b', ch2='#4da3ff', ch3='#ffb000', ch4='#6fa83a', score='#ffd34d', joke='#ff3b3b')
CH = dict(gancho='hook', adrenalina='ch1', massa='ch2', forca='ch3', volta='ch4', placar='score', loop='joke')
SEALS = {S['adrenalina']: '1 RAIVA', S['massa']: '2 MASSA', S['forca']: '3 FORÇA', S['volta']: '4 VOLTA'}
SD = N.SEAL_DUR
# títulos de cima: só o número ou a ideia-chave (a frase fica na legenda)
LAB = [(0.0, g('Três') - 0.1, 'GIGANTE', 'DE RAIVA?', 'white'),
       (g('Três') - 0.1, g('O') - 0.1, '3 M', None, 'acc'),
       (g('O') - 0.1, g('Remo') - 0.1, '430 KG?', None, 'acc'),
       (g('Remo') - 0.1, g('Uót') - 0.2, 'COBAIA: REMO', None, 'white'),
       (g('Uót') - 0.2, S['adrenalina'], 'MEDIDOR: WATT', None, 'acc'),
       (S['adrenalina'] + SD, a_('adrenalina'), 'RAIVA NO CORPO', None, 'white'),
       (a_('adrenalina'), a_('coração') + 0.6, 'ADRENALINA', None, 'acc'),
       (a_('coração') + 0.6, a_('Mas'), '150 BPM', None, 'acc'),
       (a_('Mas'), S['massa'], 'CRESCE: 0 MM', None, 'white'),
       (S['massa'] + SD, m_('Saindo'), '3 M = 500 KG', None, 'acc'),
       (m_('Saindo'), m_('Nenhum'), '+430 KG', None, 'acc'),
       (m_('Nenhum'), m_('O'), 'DO NADA: 0 KG', None, 'white'),
       (m_('O'), S['forca'], 'COMER 430 KG', None, 'acc'),
       (S['forca'] + SD, f_('O'), 'CARRO: 1.000 KG', None, 'white'),
       (f_('O'), f_('metade'), 'RECORDE: 511 KG', None, 'acc'),
       (f_('metade'), f_('E', 1), '511 = METADE', None, 'acc'),
       (f_('E', 1), f_('não'), 'TREINO', None, 'white'),
       (f_('não'), S['volta'], 'RAIVA: 0 KG', None, 'acc'),
       (S['volta'] + SD, v_('Não'), '430 KG', None, 'acc'),
       (v_('Não'), v_('Pra', 1), 'EVAPORAR? NÃO', None, 'white'),
       (v_('Pra', 1), v_('aí') - 0.1, 'ARMADURA', None, 'white'),
       (v_('aí') - 0.1, S['placar'], 'ENGENHARIA', None, 'acc'),
       (S['placar'], S['loop'], 'VEREDITO', None, 'white'),
       (S['loop'], l_('só'), 'TESTE REAL', None, 'white'),
       (l_('só'), l_('A'), 'SÓ VERMELHO', None, 'acc'),
       (l_('A'), l_('E', 1), 'CAMISA INTEIRA', None, 'white'),
       (l_('E', 1), D - LOOPEND, 'PRÓXIMO PODER?', None, 'acc'),
       (D - LOOPEND, D + 1, 'GIGANTE', 'DE RAIVA?', 'white')]
needle = N.needle_from([(0, 0.5), (g('transformasse'), 0.85), (g('voltando'), 0.6), (g('quatrocentos'), 0.35), (g('dá'), 1.0), (g('nota') + 0.4, 0.5),
                        (a_('coração'), 0.6), (a_('milímetro'), 0.3), (m_('quinhentos'), 0.25), (m_('Nenhum'), 0.1), (m_('hambúrgueres'), 0.05),
                        (f_('quinhentos'), 0.2), (f_('não'), 0.1), (v_('evaporar'), 0.04), (v_('armadura'), 0.3), (p_('impossível'), 0.0),
                        (D - LOOPEND, 0.5)])
# o Watt pula nos momentos grandes
N.WATT_T0 = 0.0
N.WATT_JUMPS = [g('transformasse') + 0.1, g('carro') + 0.1, g('Uót'), g('medidor') + 0.2, m_('quinhentos'), m_('hambúrgueres') + 0.1,
                f_('quinhentos') + 0.3, v_('sumir') + 0.2, v_('engenharia'), p_('impossível'), l_('vermelho'), l_('Comenta'), l_('aí')]

# ---------------- cenários (fundo claro atrás do Remo: roupa preta sempre com contraste) ----------------
bands = E.bands
def build_city():
    img = np.zeros((AH, AW, 3), np.uint8)
    bands(img, [(0, 'b2'), (110, 'b3'), (205, 'b4')])
    rng = np.random.default_rng(5)
    x = -6
    while x < AW:   # fileira de trás (mais clara)
        w = int(rng.uniform(22, 34)); h = int(rng.uniform(70, 130))
        rect(img, x, 300 - h, w, h, K['b3']); x += w + int(rng.uniform(2, 8))
    x = -10
    for k in range(9):   # fileira da frente com janelas
        w = int(rng.uniform(26, 38)); h = int(rng.uniform(40, 92))
        rect(img, x, 300 - h, w, h, K['st1']); rect(img, x, 300 - h, w, 2, K['st2'])
        for r in range((h - 6) // 10):
            for c in range((w - 4) // 8):
                rect(img, x + 4 + c * 8, 300 - h + 6 + r * 10, 3, 5, K['b2'] if (r + c + k) % 4 else K['f2'])
        x += w + int(rng.uniform(1, 6))
    rect(img, 0, 300, AW, 8, K['st0'])   # mureta
    for x in range(0, AW, 12): rect(img, x, 300, 1, 8, K['ink'])
    img[yy >= 308] = K['st2']   # chão de concreto claro (o Remo não some)
    img[(yy >= 308) & ((xx * 3 + yy * 7) % 29 == 0)] = K['st1']
    for x in range(10, AW + 40, 64): line(img, x, 309, x - 14, 346, K['f2'], 2)   # faixas da vaga
    rect(img, 0, 308, AW, 1, K['st1'])
    img[yy >= 346] = K['gr1']; img[(yy >= 346) & ((xx + yy) % 7 == 0)] = K['st0']
    return img

def build_clinic(stripe='b3'):
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['st2']
    img[(yy < 322) & ((xx % 24 == 0) | (yy % 24 == 8))] = K['white']    # azulejo
    rect(img, 0, 246, AW, 8, K[stripe]); rect(img, 0, 254, AW, 2, K['b2'] if stripe == 'b3' else K['br2'])
    rect(img, 0, 322, AW, 5, K['st1'])   # rodapé
    img[yy >= 327] = K['haze']; img[(yy >= 327) & ((xx + 2 * yy) % 22 == 0)] = K['purp']
    img[yy >= 346] = K['purp']
    return img

def build_warehouse():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['sk2']
    img[(yy < 318) & (xx % 18 == 0)] = K['sk1']                           # tábuas
    for x in range(0, AW, 16):   # faixa de atenção
        for k in range(8): rect(img, x + k, 304 + k % 2, 8, 1, K['ink'])
    rect(img, 0, 304, AW, 8, K['f2']); img[(yy >= 304) & (yy < 312) & (((xx + yy) // 6) % 2 == 0)] = K['ink']
    img[yy >= 318] = K['br2']; img[(yy >= 318) & (yy % 9 == 0)] = K['br1']
    img[yy >= 346] = K['br1']
    return img

def build_diner():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['white']
    rect(img, 0, 236, AW, 10, K['f0']); rect(img, 0, 246, AW, 2, K['ink'])
    img[(yy >= 248) & (yy < 320) & (((xx // 12) + (yy // 12)) % 2 == 0)] = K['rd2']   # azulejo rosado
    rect(img, 0, 318, AW, 4, K['st0'])
    img[yy >= 322] = K['white']; img[(yy >= 322) & (((xx // 14) + (yy // 7)) % 2 == 0)] = K['ink']   # piso xadrez
    img[yy >= 346] = K['deep']
    rect(img, 30, 150, 70, 40, K['ink']); rect(img, 32, 152, 66, 36, K['deep'])   # cardápio na parede
    for k in range(3): rect(img, 58, 158 + k * 10, 34, 2, K['st1'])
    return img

def build_gym():
    img = np.zeros((AH, AW, 3), np.uint8)
    img[:] = K['st1']
    img[(yy < 320) & (yy % 20 == 0)] = K['st2']
    rect(img, 0, 186, AW, 74, K['b4']); rect(img, 0, 186, AW, 2, K['st0']); rect(img, 0, 258, AW, 2, K['st0'])   # espelho
    for x in range(12, AW, 52): line(img, x, 190, x + 18, 255, K['white'], 2)
    rect(img, 0, 320, AW, 4, K['st0'])
    img[yy >= 324] = K['deep']; img[(yy >= 324) & (((xx // 24) + (yy // 11)) % 2 == 0)] = K['purp']   # piso de borracha
    img[yy >= 346] = K['ink']
    return img

def _header(img, col='b0'):
    img[:136] = K[col]; img[134:136] = K['ink']
    return img
BG = dict(city=build_city(), clinic=_header(build_clinic()), warehouse=_header(build_warehouse(), 'br0'), diner=_header(build_diner(), 'deep'),
          gym=_header(build_gym(), 'deep'), verdict=_header(build_clinic('f2'), 'deep'))

def place_at(cena, t):
    if cena in ('gancho', 'volta', 'loop'): return 'city'
    if cena == 'adrenalina': return 'clinic'
    if cena == 'massa': return 'warehouse' if t < m_('Nenhum') else 'diner'
    if cena == 'forca': return 'gym'
    return 'verdict'

def cloud(img, x, y, s=1.0, col=None):
    col = K['white'] if col is None else col
    for dx, dy, r in ((0, 0, 7), (8, -3, 8), (17, 0, 7), (9, 3, 6)):
        disc(img, x + dx * s, y + dy * s, r * s, col)

def ambient(img, place, t):
    rng = np.random.default_rng(2)
    if place == 'city':
        for k in range(3):   # nuvens só à esquerda do canto do Watt e longe do título
            x = (rng.uniform(0, 200) + t * (3 + k * 2)) % 230 - 30
            cloud(img, x, 182 + k * 16, 0.9, K['white'] if k % 2 else K['st2'])
        if int(t * 1.5) % 2: rect(img, 6, 292, 3, 3, K['f0'])   # luz da cancela piscando
    else:
        for k in range(14):   # poeira no ar
            x = (rng.uniform(0, 225) + math.sin(t * 0.7 + k) * 8) % 225; y = (rng.uniform(170, 320) + t * 3) % 150 + 170
            img[int(y), int(x)] = K['white'] if place != 'gym' else K['st2']

# ---------------- objetos ----------------
def car(img, x, yb, col, spin=0.0, w=96):
    """carro compacto de lado (frente para a direita), desenhado no tamanho nativo: x = canto esquerdo, yb = base das rodas"""
    h = int(w * 0.46); r = int(w * 0.09)
    body = int(h * 0.42); cab = h - body - 4
    rect(img, x - 1, yb - body - r // 2 - 1, w + 2, body + 2, K['ink']); rect(img, x, yb - body - r // 2, w, body, col)
    cx0, cx1 = x + int(w * 0.2), x + int(w * 0.72)
    rect(img, cx0 - 1, yb - h, cx1 - cx0 + 2, cab + 2, K['ink']); rect(img, cx0, yb - h + 1, cx1 - cx0, cab + 1, col)
    rect(img, cx0 + 3, yb - h + 4, (cx1 - cx0) // 2 - 5, cab - 5, K['b4']); rect(img, cx0 + (cx1 - cx0) // 2 + 2, yb - h + 4, (cx1 - cx0) // 2 - 5, cab - 5, K['b4'])
    rect(img, cx0 + 4, yb - h + 5, 3, cab - 7, K['white'])
    rect(img, x, yb - body - r // 2 + 3, w, 1, K['rd1'])
    rect(img, x + w - 5, yb - body - r // 2 + 3, 5, 4, K['f2']); rect(img, x, yb - body - r // 2 + 3, 3, 4, K['rd0'])
    for wx in (x + int(w * 0.2), x + int(w * 0.8)):
        disc(img, wx, yb - r, r, K['ink']); disc(img, wx, yb - r, r * 0.45, K['st2'])
        rect(img, wx + r * 0.45 * math.cos(spin) - 1, yb - r + r * 0.45 * math.sin(spin) - 1, 2, 2, K['ink'])
    return (int(x - 2), int(yb - h - 1), int(x + w + 2), int(yb + 1))

def steam(img, hx_, hy_, t, n=3, col=None):
    """fumacinha de raiva saindo da cabeça"""
    col = K['white'] if col is None else col
    for k in range(n):
        a = (t * 1.6 + k / n) % 1.0
        for sg in (-1, 1):
            disc(img, hx_ + sg * (5 + a * 8), hy_ - 8 - a * 16, 1.5 + a * 2.5, col if a < 0.7 else K['st1'])

def drop(img, x, y, s=1):
    """gota de suor grande: contorno escuro, azul-claro e brilho branco"""
    x, y = int(x), int(y)
    for dy, w in ((0, 1), (1, 1), (2, 3), (3, 3), (4, 5), (5, 5), (6, 5), (7, 3)):
        rect(img, x - w // 2 - 1, y + dy - 1, w + 2, 3, K['ink'])
    for dy, w in ((0, 1), (1, 1), (2, 3), (3, 3), (4, 5), (5, 5), (6, 5), (7, 3)):
        rect(img, x - w // 2, y + dy, w, 1, K['b4'])
    rect(img, x - 1, y + 4, 1, 2, K['white'])

def sweat(img, inf, t, k=1.0):
    """gotas grandes saltando da cabeça e escorrendo (k = quantidade 0..1)"""
    hx_, hy_ = inf['head']
    n = int(round(5 * k))
    for i in range(n):
        a = (t * 1.1 + i * 0.21) % 1.0
        sg = -1 if i % 2 else 1
        x = hx_ + sg * (6 + a * (12 + 4 * i)); y = hy_ - 6 - 14 * math.sin(a * math.pi) + a * 30
        drop(img, x, y)
    for i in range(2):   # escorrendo no rosto
        a = (t * 0.7 + i * 0.5) % 1.0
        drop(img, hx_ + (-4 if i else 5), hy_ - 2 + a * 10)

def shards(img, cx, cy, k, col):
    """pedacinhos da gola rasgando"""
    if k < 0 or k > 1: return
    rng = np.random.default_rng(11)
    for i in range(12):
        a = rng.uniform(-math.pi, 0); v = rng.uniform(20, 46)
        rect(img, cx + math.cos(a) * v * k, cy + math.sin(a) * v * k + 30 * k * k, 2, 2, col)

def ghost(img, build, pose, scale, x, ground, col, t, yaw=None):
    """silhueta do gigante que não existe: contorno cheio e hachura diagonal"""
    im, info, bot = E.sprite(build, pose, scale, E.YAW if yaw is None else yaw)
    a = im[..., 3] > 0; edge = a & ~(np.roll(a, 1, 0) & np.roll(a, -1, 0) & np.roll(a, 1, 1) & np.roll(a, -1, 1))
    X = int(x - im.shape[1] / 2); Y = int(ground - bot)
    ys, xs = np.nonzero(a)
    ph = int(t * 8)
    for y_, x_ in zip(ys, xs):
        if 0 <= Y + y_ < AH and 0 <= X + x_ < AW:
            if edge[y_, x_]: img[Y + y_, X + x_] = col
            elif (x_ + y_ + ph) % 3 == 0: img[Y + y_, X + x_] = col
    return (X + xs.min(), Y + ys.min(), X + xs.max() + 1, Y + ys.max() + 1)

def ecg(u):
    if 0.10 < u < 0.16: return -0.25 * math.sin((u - 0.10) / 0.06 * math.pi)
    if 0.20 < u < 0.23: return 0.3 * (u - 0.20) / 0.03
    if 0.23 <= u < 0.27: return 0.3 - 1.6 * (u - 0.23) / 0.04
    if 0.27 <= u < 0.31: return -1.3 + 1.3 * (u - 0.27) / 0.04
    if 0.42 < u < 0.55: return -0.35 * math.sin((u - 0.42) / 0.13 * math.pi)
    return 0.0

def monitor(img, x, y, bpm, t, acc, press=0.0, alarm=False):
    """monitor cardíaco no pedestal: traço rolando, batimentos e pressão"""
    w, h = 86, 66
    rect(img, x + w // 2 - 2, y + h, 4, GROUND - y - h, K['st0']); rect(img, x + w // 2 - 12, GROUND - 3, 24, 3, K['st0'])
    rect(img, x - 2, y - 2, w + 4, h + 4, K['ink']); rect(img, x - 1, y - 1, w + 2, h + 2, K['st0'] if not (alarm and int(t * 6) % 2) else acc)
    rect(img, x, y, w, h, K['b0'])
    per = 60.0 / bpm
    for i in range(w - 4):
        tt = t - (w - 4 - i) * 0.012
        v = ecg((tt / per) % 1.0)
        rect(img, x + 2 + i, y + 18 - v * 11, 1, 2, K['ol2'])
    beat = (t / per) % 1.0
    E.heart_icon(img, x + 10, y + 38, 4.2 if 0.2 < beat < 0.35 else 3.4, acc, K['ink'])
    n = f'{int(bpm)}'; draw_text(img, n, x + 22, y + 32, acc if bpm > 100 else K['white'], 2); draw_text(img, 'BPM', x + 24 + tw(n, 2), y + 39, K['st2'], 1)
    draw_text(img, 'PRESSÃO', x + 4, y + 54, K['st2'], 1)
    bw = int(30 * press)
    rect(img, x + 48, y + 54, 32, 6, K['deep']); rect(img, x + 49, y + 55, max(1, bw), 4, acc if press > 0.6 else K['ol1'])
    return (x - 3, y - 3, x + w + 3, GROUND)

def big_heart(img, x, y, s, acc):
    E.heart_icon(img, x, y, s + 1.2, K['ink']); E.heart_icon(img, x, y, s, acc)
    rect(img, x - s * 0.7, y - s * 0.3, 2, 2, K['white'])
    return (int(x - s * 1.8), int(y - s * 1.4), int(x + s * 1.8), int(y + s * 1.6))

def adr_drop(img, x, y, col):
    """gota grande de adrenalina (14 x 20)"""
    x, y = int(x), int(y)
    ws = [1, 1, 3, 3, 5, 5, 7, 7, 9, 9, 11, 11, 13, 13, 13, 13, 11, 11, 9, 5]
    for dy, w in enumerate(ws): rect(img, x - w // 2 - 1, y + dy - 1, w + 2, 3, K['ink'])
    for dy, w in enumerate(ws): rect(img, x - w // 2, y + dy, w, 1, col)
    rect(img, x - 4, y + 10, 2, 5, K['white'])
    return (x - 8, y - 1, x + 8, y + 21)

def ruler(img, x, y_top, ppm, t, top_y, acc):
    """régua ao lado do Remo: o ponteiro treme no topo da cabeça e não sobe nada"""
    rect(img, x - 1, y_top - 1, 10, GROUND - y_top + 1, K['ink']); rect(img, x, y_top, 8, GROUND - y_top, K['f2'])
    for k in range(0, int((GROUND - y_top) / ppm) + 1):
        yk = GROUND - k * ppm; rect(img, x, yk, 4 if k % 5 else 8, 1, K['ink'])
    py = top_y + (1 if int(t * 12) % 2 else 0)
    for k in range(5): rect(img, x + 10 + k, py - k, 1, 2 * k + 1, acc)
    rect(img, x - 26, py, 26, 1, acc)
    return (x - 27, y_top - 2, x + 16, GROUND)

def person(img, x, yb, col, h=28):
    """boneco simples de adulto (cabeça, tronco, braços e pernas)"""
    x, yb = int(x), int(yb)
    r = int(h * 0.15)
    disc(img, x, yb - h + r, r + 1, K['ink']); disc(img, x, yb - h + r, r, col)
    bw = int(h * 0.36); ty = yb - h + 2 * r + 1; th = int(h * 0.42)
    rect(img, x - bw // 2 - 1, ty - 1, bw + 2, th + 2, K['ink']); rect(img, x - bw // 2, ty, bw, th, col)
    rect(img, x - bw // 2 - 3, ty, 2, th - 2, K['ink']); rect(img, x + bw // 2 + 1, ty, 2, th - 2, K['ink'])   # braços
    lt = ty + th; lh = yb - lt
    rect(img, x - bw // 2, lt, bw // 2 - 1, lh, K['ink']); rect(img, x + 1, lt, bw // 2 - 1, lh, K['ink'])
    rect(img, x - bw // 2 + 1, lt, bw // 2 - 2, lh - 1, col); rect(img, x + 2, lt, bw // 2 - 2, lh - 1, col)
    return (x - bw // 2 - 4, yb - h - 1, x + bw // 2 + 4, yb)

def seesaw(img, cx, ang, acc, L=100):
    """gangorra: devolve a função altura da tábua em x"""
    py = GROUND - 24
    for k in range(20): rect(img, cx - k, py + k + 2, 2 * k + 1, 1, K['st0'])   # base triangular
    rect(img, cx - 20, py + 21, 40, 3, K['ink'])
    dx, dy = math.cos(ang) * L, math.sin(ang) * L
    line(img, cx - dx, py - dy, cx + dx, py + dy, K['ink'], 6); line(img, cx - dx, py - dy - 1, cx + dx, py + dy - 1, K['st2'], 3)
    disc(img, cx, py, 4, acc, K['ink'])
    return lambda x: py - 3 + (x - cx) * math.tan(ang)

def stopwatch(img, cx, cy, t, acc):
    disc(img, cx, cy, 15, K['ink']); disc(img, cx, cy, 13, K['white']); rect(img, cx - 3, cy - 20, 6, 4, K['ink'])
    a = t * 9 - math.pi / 2
    line(img, cx, cy, cx + math.cos(a) * 10, cy + math.sin(a) * 10, acc, 2); disc(img, cx, cy, 2, K['ink'])
    return (cx - 16, cy - 21, cx + 16, cy + 16)

def big_x(img, cx, cy, r, col, w=3):
    line(img, cx - r, cy - r, cx + r, cy + r, K['ink'], w + 3); line(img, cx + r, cy - r, cx - r, cy + r, K['ink'], w + 3)
    line(img, cx - r, cy - r, cx + r, cy + r, col, w); line(img, cx + r, cy - r, cx - r, cy + r, col, w)
    return (int(cx - r - 3), int(cy - r - 3), int(cx + r + 3), int(cy + r + 3))

def arrow(img, x0, y0, x1, y1, col, w=2):
    line(img, x0, y0, x1, y1, K['ink'], w + 2); line(img, x0, y0, x1, y1, col, w)
    a = math.atan2(y1 - y0, x1 - x0)
    for s_ in (-1, 1): line(img, x1, y1, x1 - 7 * math.cos(a + s_ * 0.5), y1 - 7 * math.sin(a + s_ * 0.5), col, w)
    return (int(min(x0, x1) - 4), int(min(y0, y1) - 4), int(max(x0, x1) + 4), int(max(y0, y1) + 4))

def burger(img, x, y):
    """hambúrguer reconhecível (14 x 11): pão com gergelim, alface, queijo, carne, pão de baixo. (x, y) = canto de cima"""
    x, y = int(x), int(y)
    rect(img, x + 1, y - 1, 12, 1, K['ink']); rect(img, x - 1, y + 1, 16, 10, K['ink']); rect(img, x, y, 14, 1, K['ink'])
    rect(img, x + 2, y, 10, 1, K['sk1']); rect(img, x, y + 1, 14, 3, K['sk1']); rect(img, x + 1, y + 1, 4, 1, K['sk2'])   # pão de cima
    for gx in (3, 7, 10): rect(img, x + gx, y + 2, 1, 1, K['white'])                                           # gergelim
    for gx in range(0, 14, 2): rect(img, x + gx, y + 4, 2, 1, K['ol1']); rect(img, x + gx + 1, y + 5, 1, 1, K['ol1'])   # alface
    rect(img, x, y + 5, 14, 1, K['yel']); rect(img, x + 2, y + 6, 2, 1, K['yel'])                             # queijo
    rect(img, x, y + 6, 14, 2, K['br1']); rect(img, x + 1, y + 6, 12, 1, K['br2'])                            # carne
    rect(img, x, y + 8, 14, 2, K['sk1'])                                                                         # pão de baixo
    return (x - 1, y - 1, x + 15, y + 11)

def barbell(img, cx, y, half=48):
    """barra comprida com anilhas nas pontas (vista de frente)"""
    y = int(y)
    rect(img, cx - half - 2, y - 2, 2 * half + 4, 4, K['ink']); rect(img, cx - half, y - 1, 2 * half, 2, K['st2'])
    for sg in (-1, 1):
        px_ = cx + sg * (half - 8)
        rect(img, px_ - 4, y - 15, 9, 30, K['ink']); rect(img, px_ - 3, y - 14, 7, 28, K['b1']); rect(img, px_ - 2, y - 13, 2, 26, K['b2'])
        rect(img, px_ + sg * 6 - 2, y - 11, 5, 22, K['ink']); rect(img, px_ + sg * 6 - 1, y - 10, 3, 20, K['b2'])
        rect(img, px_ - sg * 6 - 1, y - 4, 3, 8, K['ink'])   # presilha
    return (int(cx - half - 3), y - 16, int(cx + half + 3), y + 16)

def calendar(img, x, y, n, k, acc):
    """calendário passando folhas: 'ANO' em cima, número grande embaixo"""
    rect(img, x - 1, y - 1, 56, 52, K['ink']); rect(img, x, y, 54, 50, K['white']); rect(img, x, y, 54, 13, acc)
    draw_text(img, 'ANO', x + 27 - tw('ANO', 1) // 2 - 1, y + 3, K['ink'], 1)
    for j in range(3): rect(img, x + 10 + j * 16, y - 4, 3, 7, K['st0'])
    s_ = str(n); draw_text(img, s_, x + 27 - tw(s_, 3) // 2, y + 20, K['ink'], 3)
    if k > 0:   # folha voando
        fx = x + 40 + k * 30; fy = y - 2 - k * 20
        rect(img, fx - 10, fy, 20, 8 * (1 - k) + 3, K['st2']); rect(img, fx - 10, fy, 20, 1, K['ink'])
    return (x - 2, y - 6, x + 58, y + 52)

def steak(img, cx, cy):
    """bife cru com osso: borda de gordura, carne vermelha com veios"""
    m1 = ((xx - cx) / 17) ** 2 + ((yy - cy) / 11) ** 2
    m2 = ((xx - cx - 9) / 9) ** 2 + ((yy - cy + 5) / 7) ** 2
    m = np.minimum(m1, m2)
    img[m <= 1.3] = K['ink']; img[m <= 1.12] = K['f2']; img[m <= 0.85] = K['r3b']; img[m <= 0.45] = K['rd0']
    for k in range(3): line(img, cx - 10 + k * 7, cy + 4, cx - 4 + k * 7, cy - 3, K['rd2'], 1)   # veios
    disc(img, cx - 15, cy + 2, 4, K['ink']); disc(img, cx - 15, cy + 2, 3, K['white'])         # osso
    rect(img, cx - 23, cy, 9, 4, K['ink']); rect(img, cx - 22, cy + 1, 8, 2, K['white'])
    disc(img, cx - 23, cy - 1, 2.5, K['white']); disc(img, cx - 23, cy + 5, 2.5, K['white'])
    return (int(cx - 27), int(cy - 13), int(cx + 20), int(cy + 13))

def smoke(img, cx, cy, k, t):
    if k <= 0: return None
    r = 6 + 12 * k
    for i in range(8):
        a = i * math.tau / 8 + t * 0.6
        disc(img, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.6, 6 + 3 * math.sin(t * 2 + i) + 1, K['ink'])
    for i in range(8):
        a = i * math.tau / 8 + t * 0.6
        disc(img, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.6, 6 + 3 * math.sin(t * 2 + i), K['st1'] if i % 2 else K['white'])
    disc(img, cx, cy, 10, K['st2'])
    return (int(cx - r - 10), int(cy - r * 0.6 - 10), int(cx + r + 10), int(cy + r * 0.6 + 10))

def effort(img, cx, cy, t, col=None):
    """traços de esforço em volta de um ponto (o carro pesa)"""
    col = K['white'] if col is None else col
    f = int(t * 12) % 2
    for sg in (-1, 1):
        for k in range(3):
            x0 = cx + sg * (16 + 4 * k + 2 * f); y0 = cy - 8 + 7 * k
            line(img, x0, y0, x0 + sg * 5, y0 - 2, col, 1)

def motor_ticks(img, inf, t):
    """os motores das juntas girando (marquinha preta rodando no disco laranja)"""
    for j in ('shL', 'shR', 'elL', 'elR', 'knL', 'knR'):
        x, y = inf[j]; a = t * 14 + hash(j) % 7
        rect(img, x + 2.5 * math.cos(a) - 1, y + 2.5 * math.sin(a) - 1 + 1, 2, 2, K['ink'])

def window_remo(img, inf, t, ground_remo, x_remo):
    """janela no peito da armadura: o Remo (na mesma escala) aparece lá dentro"""
    cx, cy = inf['chest']; cy = int(cy) + 3; cx = int(cx)
    rx, ry = 11, 12
    m = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    tmp = img.copy(); tmp[m < 1.0] = K['b0']
    pz = breathe(WAVE if int(t * 3) % 2 else WAVE2, t)
    putc(tmp, remo, pz, x_remo, ground=ground_remo, scale=RS, shadow=False)
    img[m < 1.3] = K['ink']
    sel = m < 1.0; img[sel] = tmp[sel]
    for k in range(3): rect(img, cx - rx + 4 + k * 2, cy - ry + 4 + k, 2, 1, K['white'])
    return (cx - rx - 1, cy - ry - 1, cx + rx + 1, cy + ry + 1)

def big_check(img, x, y):
    """visto verde grande com contorno"""
    for col, w in ((K['ink'], 6), (K['ol1'], 3)):
        line(img, x - 8, y, x - 2, y + 6, col, w); line(img, x - 2, y + 6, x + 9, y - 7, col, w)
    return (x - 11, y - 10, x + 12, y + 9)

def swatch(img, x, y, col, lbl):
    """disco de cor com o nome ao lado (escala 2)"""
    disc(img, x, y, 13, K['ink']); disc(img, x, y, 11, col); rect(img, x - 5, y - 6, 3, 3, K['white'])
    w = tw(lbl, 2); rect(img, x + 16, y - 9, w + 8, 18, K['ink']); draw_text(img, lbl, x + 20, y - 7, K['white'], 2)
    return (x - 14, y - 14, x + 24 + w, y + 14)

# ---------------- quadro ----------------
def sc_at(t):
    nome = [k for k in N.ORDEM if ST[k] <= t][-1]
    return nome, ST[nome]

STEPS = [(remo, RS), (meio, 0.95), (meio, 1.1), (gigante, 1.22), (gigante, GS)]   # cresce em passos (pixel do mesmo tamanho)
STEP = 2 / 12
CAR_X = 108; CAR_W = 96; CAR_C = CAR_X + CAR_W // 2
XR = 95                          # o Remo na cidade (gancho, volta e loop): mesma posição, mesma escala
Y0, Y1 = 140, 346                # faixa do mundo (punch só aqui)

def angry(t):
    """parado vivo de raiva: punhos fechados, peito tremendo"""
    p = breathe(ANGRY, t)
    f = int(math.floor(t * 12)) % 4
    p['chest'] = (ANGRY['chest'][0] + [0, 0.04, -0.02, 0.05][f], 0, 0)
    p['head'] = (ANGRY['head'][0], 0.08 * math.sin(t * 9), 0)
    return p

def tremble(p, t, amp=0.03):
    return dict(p, chest=(p['chest'][0] + amp * (1 if int(math.floor(t * 12)) % 2 else -1), p['chest'][1], p['chest'][2]))

def grow_idx(t, t_up):
    """índice do passo de tamanho subindo a partir de t_up (e se este quadro é o 'pop' de um passo)"""
    if t < t_up: return 0, False
    k = min(4, int((t - t_up) / STEP) + 1); pop = (t - t_up) % STEP < 1 / 12 and t - t_up < 5 * STEP
    return k, pop

def shrink_idx(t, t_down):
    if t < t_down: return 4, False
    k = max(0, 3 - int((t - t_down) / STEP)); pop = (t - t_down) % STEP < 1 / 12 and t - t_down < 4 * STEP
    return k, pop

def red_build(level): return RED[max(0, min(3, level))]

def frame(t, check=None):
    ep.BOXES.clear()
    cena, t0 = sc_at(t)
    ch = CH[cena]
    if t >= D - LOOPEND: ch = 'hook'
    acc = hx(ACCS[ch]); ep.ACC = acc
    place = place_at(cena, t)
    ta = t - D if cena == 'loop' else t          # no loop final, o ambiente anda no mesmo tempo do 1º quadro
    img = BG[place].copy()
    ambient(img, place, ta)
    occ = []; wmood = 'ok'; shake = 0; pun = None
    if cena == 'gancho':
        tTr = g('transformasse'); tGi = g('gigante'); tTres = g('Três'); tLev = g('levantando'); tVo = g('voltando')
        tO = g('O'); tCo = g('corpo'); tRe = g('Remo'); tTe = g('testa'); tUo = g('Uót'); tDa = g('dá')
        tGrab = tLev + 0.3; tUp = tLev + 1.1; tS = tVo + 0.35
        if t < tO:
            if t < tS: k, pop = grow_idx(t, tTr)
            else: k, pop = shrink_idx(t, tS)
            b, s = STEPS[k]
            if t < tTr: pose = angry(t)
            elif t < tGi: pose = tremble(breathe(PUFF, t), t, 0.05)
            elif t < tLev: pose = tremble(breathe(ROAR, t), t) if t < tTres else breathe(mixp(ROAR, IDLE, 0.5), t)
            elif t < tVo:
                pose = E.keyp([(0, breathe(mixp(ROAR, IDLE, 0.5), t)), (0.3, GRAB), (0.55, GRAB), (0.85, HALF), (1.1, OVER), (9, OVER)], t - tLev)
                if t > tUp: pose = tremble(pose, t, 0.04)
            elif t < tS: pose = E.keyp([(0, OVER), (0.18, HALF), (0.35, breathe(IDLE, t))], t - tVo)
            elif t < tS + 1.2: pose = pose_for('recoil', t - tS, t)
            else: pose = pose_for('look', t, t)
            sq = 1.08 if pop else 1.0
            if pop: shake = 2
            lifted = tGrab <= t < tVo + 0.3
            if not lifted: occ.append(car(img, CAR_X, GROUND, K['f0'], 0))
            inf, bb = putc(img, b, pose, XR, scale=s, sq=sq, yaw=YF if b is gigante else None); occ.append(bb)
            if t < tTr + 0.2: steam(img, *inf['head'], t)
            shards(img, inf['neck'][0] + 4, inf['neck'][1] + 8, (t - tTr - 0.5) / 0.7, K['st1'])
            if tTr <= t < tS + 0.7: wmood = 'wow'
            if tTres - 0.1 <= t < tLev and k == 4:   # régua de 3 metros
                top = bb[1]
                rect(img, 64, top, 2, GROUND - top, K['white']); rect(img, 60, top, 10, 2, K['white']); rect(img, 60, GROUND - 2, 10, 2, K['white'])
                occ.append(panel(img, '3 M', 26, (top + GROUND) // 2 - 10, acc)); occ.append((58, top - 1, 72, GROUND))
            if lifted:   # o carro sobe nas mãos e fica acima da cabeça
                hxm = (inf['wrL'][0] + inf['wrR'][0]) / 2; hy = min(min(inf['wrL'][1], inf['wrR'][1]) - 7, inf['head'][1] - 16)
                if t < tUp:
                    kl = ease(cl((t - tGrab - 0.2) / (tUp - tGrab - 0.2)))
                    cxm = lerp(CAR_C, hxm, kl); yb = lerp(GROUND, hy, kl) if t > tGrab + 0.2 else GROUND
                elif t < tVo:
                    cxm, yb = hxm, hy
                else:
                    kd = ease(cl((t - tVo) / 0.28)); cxm = lerp(hxm, CAR_C, kd); yb = lerp(hy, GROUND, kd * kd)
                yb = min(yb, GROUND)
                occ.append(car(img, cxm - CAR_W / 2, yb, K['f0'], t * 4))
                if tUp <= t < tVo:
                    effort(img, cxm, yb - 20, t)
                    for sg in (-1, 1): rect(img, inf['head'][0] + sg * 9, inf['head'][1] - 2 + (int(t * 12) % 2), 2, 3, K['b4'])   # suor do esforço
                if tGrab - 0.05 < t < tGrab + 0.4:   # poeira do arranque
                    for j in range(6): rect(img, CAR_X + j * 16 + (t - tGrab) * 20, GROUND - 2 - (t - tGrab) * 30 * (j % 2), 3, 2, K['st1'])
            if tUp <= t < tUp + 0.2: shake = 2
            if tVo + 0.28 <= t < tVo + 0.45: shake = 3
            if tTr <= t < tTr + 1.1: pun = (XR, 252)
            if tUp - 0.15 <= t < tVo: pun = (100, 195)
        else:   # o Remo e o gigante que não existe
            occ.append(car(img, CAR_X, GROUND, K['f0'], 0))
            if t < tRe - 0.1:
                occ.append(ghost(img, gigante, IDLE, GS, XR, GROUND, acc, t, yaw=YF))
                if t > g('quatrocentos'): occ.append(panel(img, '+430 KG', 140, 178, acc))
                pose = pose_for('lookup', t, t) if t < tCo else pose_for('shrug', t - tCo, t)
                wmood = 'squint'
            elif t < tTe: pose = breathe(WAVE if int(t * 4) % 2 else WAVE2, t)
            elif t < tUo - 0.15: pose = E.keyp([(0, breathe(IDLE, t)), (0.2, FIST), (9, tremble(FIST, t))], t - tTe)
            else:
                pose = E.keyp([(0, breathe(IDLE, t)), (0.2, POINT), (9, POINT)], t - tUo + 0.15)
                if t < tDa + 1.2:
                    occ.append(arrow(img, 196, 190, 228, 170, acc))
                wmood = 'wow'
            inf, bb = putc(img, remo, pose, XR, scale=RS); occ.append(bb)
    elif cena == 'adrenalina':
        tQu = a_('Quando'); tBr = a_('bravo'); tAd = a_('adrenalina'); tCo = a_('coração'); tPr = a_('pressão'); tTu = a_('tudo')
        tMa = a_('Mas'); tNe = a_('Nem'); tMi = a_('milímetro')
        RX = 60
        if t < tBr: bpm = 68
        elif t < tCo: bpm = 68 + 24 * ease(cl((t - tBr) / (tCo - tBr)))
        else: bpm = 92 + 58 * ease(cl((t - tCo) / 0.8)) + (2 if int(t * 3) % 2 else 0)
        press = 0.3 + 0.15 * cl((t - tBr) / 2) + 0.5 * ease(cl((t - tPr) / 0.6))
        if t < tQu: pose = pose_for('idle', t, t)
        elif t < tBr: pose = pose_for('look', t, t)
        elif t < tCo: pose = angry(t)
        elif t < tTu: pose = tremble(E.keyp([(0, angry(t)), (0.25, CHEST), (9, CHEST)], t - tCo), t)
        elif t < tMa: pose = E.keyp([(0, CHEST), (0.25, FIST), (9, FIST)], t - tTu); pose = dict(pose, hips_y=-0.8 * (int(t * 6) % 2))
        elif t < tMi + 0.3: pose = tremble(E.keyp([(0, FIST), (0.3, PUFF), (9, PUFF)], t - tMa), t, 0.05)
        else: pose = pose_for('shrug', t - tMi - 0.3, t)
        occ.append(monitor(img, 140, 152, bpm, t, acc, cl(press), alarm=bpm > 120))
        inf, bb = putc(img, remo, pose, RX, scale=RS); occ.append(bb)
        if t >= tBr: steam(img, *inf['head'], t)
        if tAd - 0.2 <= t < tMa:   # gota de ADRENALINA entrando no coração
            hxh, hyh = 128, 282
            beat = (t / (60 / bpm)) % 1
            s_ = 13 + (3 if 0.15 < beat < 0.35 else 0)
            occ.append(big_heart(img, hxh, hyh, s_, K['f0']))
            pa = panel(img, 'ADRENALINA', 76, 226, K['yel'], 2); occ.append(pa)
            kd = cl((t - tAd) / 0.9)
            if kd < 1:
                dx_, dy_ = lerp(80, hxh, ease(kd)), lerp(292, hyh - 14, ease(kd)) - 22 * math.sin(math.pi * kd)
                occ.append(adr_drop(img, dx_, dy_, K['yel']))
            else:   # já entrou: ondas de batimento
                if 0.15 < beat < 0.4:
                    for sg in (-1, 1): line(img, hxh + sg * 26, hyh - 8, hxh + sg * 31, hyh - 13, K['f0'], 2)
            if t > tCo: wmood = 'wow'
        if t >= tMa:   # régua: CRESCE 0 MM
            occ.append(ruler(img, 92, 226, 8, t, bb[1], acc))
            if t >= tNe: occ.append(panel(img, '0 MM', 112, 238, acc))
            if t >= tMi: wmood = 'squint'
        if tCo <= t < tCo + 0.25: shake = 1
    elif cena == 'massa' and t < m_('Nenhum'):
        tGi = m_('gigante'); tQq = m_('quinhentos'); tSa = m_('Saindo'); tFa = m_('faltam'); tPe = m_('peso'); tAp = m_('aparecendo')
        RSS, GSS = 0.62, 1.02
        land = tGi + 0.1
        if t < land: ang = -0.2 + 0.015 * math.sin(t * 3)
        else:
            k = t - land; ang = 0.2 - 0.4 * math.exp(-k * 4) * math.cos(k * 12)
        TI = [tPe + 0.05 + i * 0.27 for i in range(6)]
        for ti in TI:
            if 0 < t - ti < 0.4: ang += 0.025 * math.sin((t - ti) * 25) * (1 - (t - ti) / 0.4)
        hy = seesaw(img, 135, ang, acc)
        occ.append((32, 290, 240, GROUND))
        xr = 135 - 78 * math.cos(ang)
        pose = pose_for('look', t, t) if t < tGi else pose_for('lookup', t, t) if t < tSa else react(t, t, [tSa + 0.1, tFa + 0.2])
        inf, bb = putc(img, remo, pose, xr, ground=hy(xr) + 1, scale=RSS); occ.append(bb)
        p70 = panel(img, '70 KG', int(xr) - 22, bb[1] - 26, K['white'] if not (tSa <= t < tFa and int(t * 6) % 2) else acc); occ.append(p70)
        xg = 135 + 74 * math.cos(ang)
        if t < tGi - 0.25: pass   # só o Remo na gangorra
        elif t < tFa:   # o gigante cai no outro lado
            kd = ease(cl((t - tGi + 0.25) / 0.35))
            gyb = lerp(hy(xg) - 40, hy(xg) + 1, kd * kd)
            inf2, bb2 = putc(img, gigante, breathe(ROAR if land + 0.1 < t < tGi + 0.9 else IDLE, t), xg, ground=gyb, scale=GSS, yaw=YF); occ.append(bb2)
            if t > tGi + 0.15: occ.append(panel(img, '500 KG', 176, bb2[1] - 26, acc))
            if land <= t < land + 0.25: shake = 2
            if tQq <= t < tQq + 1.2: wmood = 'wow'
        elif t < tPe - 0.05:   # faltam 430: o gigante vira contorno
            gb = ghost(img, gigante, IDLE, GSS, xg, hy(xg) + 1, acc, t, yaw=YF); occ.append(gb)
            occ.append(panel(img, '500 KG', 176, gb[1] - 26, acc))
            occ.append(panel(img, '+430 KG', 104, 244, acc))
        else:   # 6 pessoas separadas, uma a uma, em pé na tábua inclinada
            for i, ti in enumerate(TI):
                if t < ti - 0.25: continue
                fall = ease(cl((t - ti + 0.25) / 0.25))
                px_ = 135 + (20 + 15 * i) * math.cos(ang); yb = hy(px_) + 1
                occ.append(person(img, px_, lerp(yb - 70, yb, fall), K['b2'], 26))
                if fall >= 1:
                    s_ = str(i + 1); ep.text(img, s_, int(px_) - tw(s_, 1) // 2, int(yb) - 36, K['white'], 1, record=False)
            if t < tAp: occ.append(panel(img, '+430 KG', 104, 244, acc))
            else: occ.append(stopwatch(img, 136, 250, t, acc)); wmood = 'squint'
    elif cena == 'massa':
        tNe = m_('Nenhum'); tNa = m_('nada'); tO = m_('O'); tCm = m_('comer'); tUn = m_('uns'); tHa = m_('hambúrgueres')
        RX = 56
        if t < tO:
            pose = pose_for('shrug', t - tNe, t)
            occ.append(panel(img, '0 KG', 84, 206, K['white']))
            occ.append(arrow(img, 128, 216, 156, 216, K['white']))
            occ.append(panel(img, '430 KG', 162, 206, acc))
            if t > tNa: occ.append(big_x(img, 142, 216, 12, K['f0'], 2))
            wmood = 'squint'
        else:
            kb = ease(cl((t - tCm + 0.1) / (tHa + 0.4 - tCm)))
            nb = int(round(70 * kb))
            for i in range(nb):
                r, c = divmod(i, 7)
                occ.append(burger(img, 104 + c * 17, GROUND - 12 * (r + 1)))
            num = int(round(1700 * kb / 10) * 10) if kb < 1 else 1700
            if t >= tCm - 0.1:
                cs = f'{num:,}'.replace(',', '.')
                occ.append(burger(img, 112, 202)); occ.append(panel(img, cs, 130, 199, acc))
            if t < tUn: pose = pose_for('lookup', t, t)
            elif t < tHa + 0.7: pose = E.keyp([(0, pose_for('look', t, t)), (0.2, SHOCK), (9, tremble(SHOCK, t))], t - tUn - 0.9)
            else:
                pose = E.keyp([(0, SHOCK), (0.3, EAT), (9, EAT)], t - tHa - 0.7)
                if int((t - tHa) * 4) % 2: pose = dict(pose, head=(0.25, 0.0, 0))   # mastiga
            if tHa - 0.2 <= t < tHa + 1.4: wmood = 'wow'
            elif t >= tHa + 1.4: wmood = 'squint'
        inf, bb = putc(img, remo, pose, RX, scale=RS); occ.append(bb)
        if t >= tHa + 0.9:   # hambúrguer na mão
            occ.append(burger(img, inf['wrL'][0] - 4, inf['wrL'][1] - 8))
    elif cena == 'forca':
        tEo = f_('E'); tMil = f_('mil'); tO = f_('O'); tQ = f_('quinhentos'); tMe = f_('metade'); tE1 = f_('E', 1)
        tAn = f_('anos'); tNa = f_('não')
        CW = 124; cxs = lerp(300, 138, eout(cl((t - tEo) / 0.7)))
        cb = car(img, cxs, GROUND, K['f0'], -t * 8 if t < tEo + 0.7 else 0, w=CW); occ.append(cb)
        if tMil - 0.05 <= t < tE1: occ.append(panel(img, '1.000 KG', int(cxs) + 18, 234, K['white']))
        if tMe <= t < tE1:   # metade de um carro: a frente vira contorno
            mid = int(cxs + CW / 2)
            reg = img[cb[1]:cb[3], mid:cb[2]]
            bgreg = BG['gym'][cb[1]:cb[3], mid:cb[2]]
            keep = ((np.arange(reg.shape[0])[:, None] + np.arange(reg.shape[1])[None, :]) % 4 == 0)
            msk = ~keep & ~np.all(reg == K['ink'], -1)
            reg[msk] = bgreg[msk]
            for yk in range(cb[1], cb[3], 4): rect(img, mid, yk, 1, 2, K['white'])
            occ.append(panel(img, '511 KG', int(cxs) + 2, 258, acc))
        if t < tNa:
            AX = 76
            if t < tO + 0.4:
                xa = lerp(-30, AX, ease(cl((t - tO + 0.25) / 0.6)))
                pose = pose_for('walk', t, t) if t < tO + 0.35 else breathe(IDLE, t); yaw = None
            else:
                xa = AX; yaw = YF
                if t < tQ: pose = E.keyp([(0, breathe(IDLE, t)), (0.5, DLB), (9, DLB)], t - tO - 0.4)
                elif t < tE1: pose = E.keyp([(0, DLB), (0.3, DLM), (0.6, DLT), (99, DLT)], t - tQ)
                elif t < tE1 + 0.6: pose = E.keyp([(0, DLT), (0.3, DLM), (0.55, DLB), (9, DLB)], t - tE1)
                else: pose = E.keyp([(0, DLB), (0.35, breathe(IDLE, t)), (0.6, breathe(WAVE, t)), (9, breathe(WAVE if int(t * 3) % 2 else WAVE2, t))], t - tE1 - 0.6)
                if tQ + 0.6 <= t < tE1: pose = tremble(pose, t, 0.02)
            if t >= tO - 0.25:
                inf, bb = putc(img, atleta, pose, xa, scale=1.25, yaw=yaw); occ.append(bb)
                holding = tO + 0.9 <= t < tE1 + 0.55
                if holding:
                    hxm = (inf['wrL'][0] + inf['wrR'][0]) / 2; byy = min((inf['wrL'][1] + inf['wrR'][1]) / 2 + 4, GROUND - 15)
                else: hxm, byy = AX + 10, GROUND - 15
                occ.append(barbell(img, hxm, byy))
                occ.append(panel(img, '511 KG', 30, 180, acc))
            if tQ + 0.4 <= t < tQ + 1.3: pun = (AX + 6, 262)
            if tQ + 0.6 <= t < tQ + 0.8: shake = 2
            if tQ <= t < tE1: wmood = 'wow'
            if t >= tAn - 0.5:
                q = (t - tAn) / 0.08; yr = max(1, min(15, 1 + int(q))) if t > tAn else 1; kf = (q % 1) if 1 < yr < 15 else 0
                occ.append(calendar(img, 160, 178, yr, kf, acc))
        else:   # o Remo com raiva tenta e a barra nem sai do chão
            k = t - tNa
            pose = E.keyp([(0, angry(t)), (0.35, DLB), (9, DLB)], k)
            if k > 0.35: pose = tremble(pose, t, 0.05)
            inf, bb = putc(img, remo_r2, pose, 76, scale=RS, yaw=YF); occ.append(bb)
            occ.append(barbell(img, 84, GROUND - 15))
            occ.append(panel(img, '511 KG', 30, 180, acc))
            steam(img, *inf['head'], t)
            if int(t * 6) % 2: occ.append(panel(img, 'ERGUEU: 0 KG', 112, 214, acc))
            else: occ.append((111, 213, 200, 236))
            wmood = 'squint'
    elif cena == 'volta':
        tOs = v_('Os'); tSu = v_('sumir'); tPr = v_('Pra'); tNa = v_('Não'); tEs = v_('estalo'); tP2 = v_('Pra', 1)
        tAr = v_('armadura'); tMo = v_('motores'); tVe = v_('vestida'); tAi = v_('aí'); tEn = v_('engenharia')
        occ.append(car(img, CAR_X, GROUND, K['f0'], 0))
        if t < tNa:
            k, pop = shrink_idx(t, tSu)
            b, s = STEPS[k]
            pose = breathe(mixp(ROAR, IDLE, 0.5), t) if t < tSu else (pose_for('recoil', t - tSu, t) if t < tSu + 1.2 else pose_for('look', t, t))
            inf, bb = putc(img, b, pose, XR, scale=s, sq=1.08 if pop else 1.0, yaw=YF if b is gigante else None); occ.append(bb)
            if pop: shake = 2
            if tSu <= t < tSu + 0.9:   # ar saindo
                for j in range(6):
                    a = ((t - tSu) * 2 + j / 6) % 1
                    rect(img, bb[2] + 2 + a * 20, inf['chest'][1] - 8 + j * 4, 4, 1, K['white'])
                wmood = 'wow'
            if t >= tOs:
                occ.append(panel(img, '430 KG', 124, 178, acc))
                if t >= tSu + 0.6:
                    occ.append(arrow(img, 194, 188, 208, 188, K['white']))
                    big = t >= tPr and int(t * 4) % 2
                    ep.text(img, '?', 213, 178 - (2 if big else 0), acc, 3, record=False); occ.append((211, 174, 228, 202))
        elif t < tP2:   # evaporar carne num estalo: não
            pose = E.keyp([(0, pose_for('look', t, t)), (tEs - 0.3 - tNa, pose_for('look', t, t)), (tEs - tNa - 0.1, SNAP), (tEs - tNa + 0.05, dict(SNAP, armL=(1.3, 0.3, 1.0))),
                           (tEs - tNa + 0.5, SNAP), (tEs - tNa + 1.0, pose_for('shrug', t, t)), (99, pose_for('shrug', t, t))], t - tNa)
            inf, bb = putc(img, remo, pose, XR, scale=RS); occ.append(bb)
            if t < tEs: occ.append(steak(img, 168, 236))
            else:
                sm = smoke(img, 168, 236, cl((t - tEs) / 0.4), t)
                if sm: occ.append(sm)
                if t > tEs + 0.3: occ.append(big_x(img, 168, 236, 16, K['f0'], 3)); wmood = 'squint'
            if tEs <= t < tEs + 0.15:   # estalo
                for j in range(5): line(img, inf['wrL'][0] + 3, inf['wrL'][1] - 3, inf['wrL'][0] + 3 + 8 * math.cos(j * 1.2), inf['wrL'][1] - 3 + 8 * math.sin(j * 1.2), K['white'], 1)
        else:   # armadura com motores, vestida por fora
            inf0, bb0 = putc(img, remo, pose_for('look', t, t), XR, scale=RS)
            if t >= tAr - 0.1:
                tmp = img.copy()
                ap = breathe(IDLE, t) if t < tAi else E.keyp([(0, breathe(IDLE, t)), (0.3, ROAR), (9, tremble(breathe(ROAR, t), t, 0.02))], t - tAi)
                inf, bb = putc(tmp, armadura, ap, XR, scale=GS, yaw=YF)
                nstep = min(4, int((t - tAr + 0.1) / 0.25) + 1)
                cut = [GROUND, int(lerp(bb[3], bb[1], 0.3)), int(lerp(bb[3], bb[1], 0.55)), int(lerp(bb[3], bb[1], 0.78)), 0][nstep]
                img[cut:Y1] = tmp[cut:Y1]
                if (t - tAr + 0.1) % 0.25 < 1 / 12 and nstep < 4: shake = 1
                occ.append((bb[0], max(bb[1], cut), bb[2], bb[3]))
                if nstep >= 4:
                    motor_ticks(img, inf, t)
                    occ.append(window_remo(img, inf, t, int(inf['chest'][1]) + 3 + 66, int(inf['chest'][0])))
                    if tMo <= t < tAi:
                        occ.append(panel(img, 'MOTOR', 160, 200, K['f1']))
                        occ.append(arrow(img, 160, 214, int(inf['shL'][0]) + 6, int(inf['shL'][1]), K['f1']))
                        if t >= tVe: occ.append(panel(img, 'POR FORA', 156, 256, K['white']))
                    if t >= tAi: wmood = 'wow'
            else:
                occ.append(bb0)
    elif cena == 'placar':
        tNo = p_('Nota'); tIm = p_('impossível'); tA = p_('A'); tVm = p_('vermelho'); tVd = p_('verde')
        lvl = 0 if t < tA + 0.1 else 1 + min(2, int((t - tA - 0.1) / 0.2))
        if t < tIm: pose = E.keyp([(0, pose_for('look', t, t)), (0.25, POINT), (9, POINT)], t - tNo)
        elif t < tA: pose = pose_for('recoil', t - tIm, t)
        else: pose = angry(t)
        inf, bb = putc(img, red_build(lvl), pose, 50, scale=RS); occ.append(bb)
        if lvl > 0: steam(img, *inf['head'], t)
        if t >= tIm:
            if t < tIm + 0.7:   # carimbo batendo (com punch)
                sc_ = 2; cxs, cys = 150, 236
                pun = (cxs, cys); shake = 3 if t < tIm + 0.2 else 0
            else:
                sc_ = 3; cxs = 132; cys = lerp(236, 178, ease(cl((t - tA + 0.3) / 0.4)))
            w = tw('IMPOSSÍVEL', sc_) + 12; h = 7 * sc_ + 10
            x0 = int(cxs - w / 2); y0 = int(cys - h / 2)
            rect(img, x0 - 2, y0 - 2, w + 4, h + 4, K['ink']); rect(img, x0, y0, w, h, K['f0']); rect(img, x0 + 2, y0 + 2, w - 4, h - 4, K['white'])
            draw_text(img, 'IMPOSSÍVEL', x0 + 6, y0 + 5, K['f0'], sc_)
            occ.append((x0 - 2, y0 - 2, x0 + w + 2, y0 + h + 2))
            wmood = 'squint'
        if t >= tVm - 0.1:
            occ.append(swatch(img, 92, 238, K['r3c'], 'VERMELHO'))
            if t >= tVm + 0.2: occ.append(big_check(img, 222, 238))
        if t >= tVd - 0.1:
            occ.append(swatch(img, 92, 284, K['ol1'], 'VERDE'))
            if t >= tVd + 0.1: occ.append(big_x(img, 176, 284, 7, K['f0'], 3))
    else:   # loop: o Remo só fica vermelho, sua e termina igual ao 1º quadro
        tFi = l_('Ficou'); tSo = l_('só'); tVe = l_('vermelho'); tA = l_('A'); tRa = l_('rasgou'); tSu = l_('suou')
        tE1 = l_('E', 1); tCo = l_('Comenta')
        tBack = D - 1.35; tSame = D - 0.8
        occ.append(car(img, CAR_X, GROUND, K['f0'], 0))
        if t < tSo + 0.05: lvl = 0
        elif t < tBack: lvl = 1 + min(2, int((t - tSo - 0.05) / 0.25))
        else: lvl = max(0, 2 - int((t - tBack) / 0.18))
        yaw = None
        if t < tFi: pose = pose_for('look', t, t)
        elif t < tSo: pose = angry(t)
        elif t < tA: pose = tremble(breathe(PUFF, t), t, 0.05) if int((t - tSo) * 2) % 2 else angry(t)
        elif t < tSu: pose = breathe(TUG if int(t * 3) % 2 else TUG2, t)
        elif t < tE1: pose = pose_for('shrug', t - tSu, t)
        elif t < tCo: pose = breathe(IDLE, t); yaw = YC
        elif t < tBack: pose = E.keyp([(0, breathe(IDLE, t)), (0.2, POINTC), (9, POINTC)], t - tCo); yaw = YC
        else: pose = angry(ta)
        if t >= tSame: pose = angry(ta); lvl = 0; yaw = None
        inf, bb = putc(img, red_build(lvl), pose, XR, scale=RS, yaw=yaw); occ.append(bb)
        if tFi <= t < tA or t >= tBack: steam(img, *inf['head'], ta if t >= tBack else t)
        if tSu - 0.2 <= t < tBack + 0.3:
            sweat(img, inf, t, 1.0 if t < tBack else cl(1 - (t - tBack) / 0.3))
        if tRa <= t < tSu + 0.3:   # camisa inteira
            cx_, cy_ = inf['chest']; occ.append(big_check(img, int(cx_) + 30, int(cy_) - 2))
        if tCo <= t < tBack:   # aponta para quem assiste
            hx_, hy_ = inf['wrL']; hy_ -= 4
            r0 = 7 if int(t * 6) % 2 else 9
            for j in range(8):   # estouro em volta da mão: o dedo vem na direção de quem assiste
                a = j * math.pi / 4 + 0.39
                line(img, hx_ + r0 * math.cos(a), hy_ + r0 * math.sin(a), hx_ + (r0 + 4) * math.cos(a), hy_ + (r0 + 4) * math.sin(a), K['white'], 1)
            wmood = 'wow'
        if tVe - 0.05 <= t < tVe + 0.9: pun = (XR, 290)
        if tSo <= t < tSo + 0.15: shake = 1
    if pun is not None:
        img = N.punch(img, pun[0], pun[1], 2, Y0, Y1); occ = []
    if shake: img = np.roll(img, int(round(shake * (1 if int(t * 24) % 2 else -1))), 0)
    return N.finish(img, t, ch, ACCS, occ, wmood, needle(t), SEALS, LAB, 0, check, tw_=ta)

if __name__ == '__main__':
    N.checar_titulos(LAB)
    N.main(frame)
