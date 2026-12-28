"""Remo de blocos (design original em estilo de jogo de blocos): modelo, cenário, animação e render.
python blocos.py <pasta> [largura] [amostras] [f0-f1 | f,f,f]   (30 q/s; pula quadros prontos)"""
import bpy, sys, os, random, math, time
from math import sin, cos, pi, radians as rad, exp
from mathutils import Vector as V, Matrix as M, Euler, Quaternion as Q
FPS, N = 30, 186
lin = lambda h: tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))) + (1,)
R = lambda a, b, x: max(0., min(1., (x - a) / (b - a))); S = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(R(a, b, x))
# ---------- materiais e peças
MT = {}
def mat(cor, rug=.38, emi=0):
    k = (cor, rug, emi)
    if k not in MT:
        m = bpy.data.materials.new(cor); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(cor); b.inputs['Roughness'].default_value = rug; b.inputs['Coat Weight'].default_value = .25; b.inputs['Coat Roughness'].default_value = .2
        if emi: b.inputs['Emission Color'].default_value = lin(cor); b.inputs['Emission Strength'].default_value = emi
        MT[k] = m
    return MT[k]
def bloco(pai, c, t, cor, ch=.03, rot=(0, 0, 0), rug=.38, emi=0):
    x, y, z = (a / 2 for a in t); me = bpy.data.meshes.new('b')
    me.from_pydata([(i * x, j * y, k * z) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    o = bpy.data.objects.new('b', me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat(cor, rug, emi)); o.parent = pai; o.location = c; o.rotation_euler = rot
    if ch: b = o.modifiers.new('c', 'BEVEL'); b.width = min(ch, min(t) * .45); b.segments = 4; [setattr(p, 'use_smooth', True) for p in me.polygons]; o.modifiers.new('n', 'WEIGHTED_NORMAL')
    return o
def espeto(pai, base, ponta, r, cor):
    base, ponta = V(base), V(ponta); d = ponta - base; me = bpy.data.meshes.new('e'); me.from_pydata([(-r, -r, 0), (r, -r, 0), (r, r, 0), (-r, r, 0), (0, 0, d.length)], [], [(3, 2, 1, 0), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    o = bpy.data.objects.new('e', me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat(cor)); o.parent = pai; o.location = base; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); b = o.modifiers.new('c', 'BEVEL'); b.width = .018; b.segments = 3
def vazio(n, pai=None):
    o = bpy.data.objects.new(n, None); bpy.context.scene.collection.objects.link(o); o.parent = pai; o.rotation_mode = 'QUATERNION'; return o
PELE, BARBA, CAB, ROUPA, CALCA, AZUL, LAR = '#f0b48c', '#6a3f2a', '#17161f', '#2a2a38', '#454a63', '#2f74e0', '#ff7a1c'
# junta de cada peça (posição no corpo parado, com o quadril em z=0) e metade da altura/centro para o desmonte
LEG, COXA = .64, .31
def remo():
    P = {}
    t = P['tronco'] = vazio('tronco')          # origem no quadril
    bloco(t, (0, 0, .30), (.30, .54, .54), ROUPA, .05); bloco(t, (0, 0, .055), (.31, .55, .07), '#15151d', .015); bloco(t, (.158, 0, .055), (.02, .09, .055), '#b9bcc8', .008)
    bloco(t, (.163, 0, .325), (.03, .19, .235), LAR, .015); bloco(t, (.181, 0, .315), (.01, .14, .15), '#fff4e2', .004); bloco(t, (.188, 0, .335), (.006, .055, .06), CAB, .002); bloco(t, (.188, 0, .272), (.006, .10, .018), '#c9b8a0', .002)
    for s in (-1, 1): bloco(t, (.156, s * .055, .50), (.012, .02, .14), LAR, .004, (rad(s * 16), 0, 0))
    h = P['cabeca'] = vazio('cabeca')          # origem no pescoço
    bloco(h, (0, 0, .25), (.44, .46, .44), PELE, .075); bloco(h, (.012, 0, .115), (.455, .475, .17), BARBA, .07); bloco(h, (.212, 0, .155), (.05, .20, .10), PELE, .025)
    bloco(h, (-.03, 0, .43), (.46, .50, .15), CAB, .06); bloco(h, (-.17, 0, .30), (.14, .50, .32), CAB, .05)
    for y in (-.225, .225): bloco(h, (.03, y, .345), (.22, .06, .13), CAB, .025)
    # franja: cobre a testa e meio olho direito dele; mecha azul
    bloco(h, (.225, -.15, .375), (.07, .16, .20), CAB, .025, (rad(-14), 0, 0)); bloco(h, (.232, -.02, .405), (.07, .15, .13), CAB, .025, (rad(-20), 0, 0)); bloco(h, (.225, .13, .425), (.06, .18, .09), CAB, .02, (rad(8), 0, 0)); bloco(h, (.262, -.075, .372), (.03, .06, .22), AZUL, .013, (rad(-24), 0, 0), emi=.12)
    for b, p, r in (((.10, .10, .48), (.17, .17, .70), .09), ((.08, -.08, .48), (.16, -.10, .74), .10), ((-.06, .02, .48), (-.12, .05, .77), .11), ((-.10, .15, .46), (-.24, .25, .66), .09), ((-.10, -.15, .46), (-.24, -.26, .67), .09), ((-.18, 0, .40), (-.40, -.01, .56), .10), ((-.2, .1, .28), (-.36, .14, .30), .08), ((-.2, -.1, .28), (-.36, -.14, .30), .08)): espeto(h, b, p, r, CAB)
    F = {}
    for i, y in enumerate((.105, -.105)):
        e = F[f'olho{i}'] = vazio(f'olho{i}', h); e.location = (.222, y, .285); bloco(e, (0, 0, 0), (.02, .062, .115), '#14121c', .009, rug=.15); bloco(e, (.011, .012, .028), (.006, .022, .032), '#ffffff', .003, emi=1)
        f = F[f'feliz{i}'] = vazio(f'feliz{i}', h); f.location = (.224, y, .285); [bloco(f, (0, s * .026, 0), (.016, .068, .022), '#14121c', .008, (rad(-s * 34), 0, 0)) for s in (-1, 1)]
        x = F[f'xis{i}'] = vazio(f'xis{i}', h); x.location = (.224, y, .285); [bloco(x, (0, 0, 0), (.016, .10, .022), '#14121c', .008, (rad(s * 45), 0, 0)) for s in (-1, 1)]
        g = F[f'sobr{i}'] = vazio(f'sobr{i}', h); g.location = (.226, y, .37); bloco(g, (0, 0, 0), (.02, .10, .024), CAB, .008)
    b = F['sorriso'] = vazio('sorriso', h); b.location = (.238, 0, .158); bloco(b, (0, 0, 0), (.012, .135, .062), '#5a1420', .02); bloco(b, (.004, 0, .018), (.01, .115, .02), '#ffffff', .005)
    b = F['oh'] = vazio('oh', h); b.location = (.238, 0, .152); bloco(b, (0, 0, 0), (.012, .085, .092), '#5a1420', .03); bloco(b, (.004, 0, -.024), (.01, .05, .03), '#d8606a', .01)
    b = F['reta'] = vazio('reta', h); b.location = (.238, 0, .155); [bloco(b, (0, y, 0), (.01, .042, .016), '#5a1420', .005, (rad(a), 0, 0)) for y, a in ((-.05, 28), (-.017, -28), (.017, 28), (.05, -28))]
    for l, s in (('E', 1), ('D', -1)):
        a = P['braco' + l] = vazio('braco' + l); bloco(a, (0, 0, -.10), (.23, .20, .28), ROUPA, .045); bloco(a, (0, 0, -.235), (.18, .165, .09), PELE, .03)
        a = P['mao' + l] = vazio('mao' + l); bloco(a, (0, 0, -.135), (.19, .175, .30), PELE, .045)
        a = P['coxa' + l] = vazio('coxa' + l); bloco(a, (0, 0, -.145), (.255, .25, .33), CALCA, .045)
        a = P['pe' + l] = vazio('pe' + l); bloco(a, (0, 0, -.10), (.245, .245, .26), CALCA, .04); bloco(a, (.04, 0, -.25), (.33, .255, .12), '#1d1d28', .035); bloco(a, (.04, 0, -.31), (.345, .265, .045), '#f4f4f8', .015)
    return P, F
# ---------- cenário
def cenario():
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree; bg = n.nodes['Background']; tc = n.nodes.new('ShaderNodeTexCoord'); sp = n.nodes.new('ShaderNodeSeparateXYZ'); rp = n.nodes.new('ShaderNodeValToRGB'); mr = n.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -.6; mr.inputs[2].default_value = .8
    n.links.new(tc.outputs['Generated'], sp.inputs[0]); n.links.new(sp.outputs['Z'], mr.inputs[0]); n.links.new(mr.outputs[0], rp.inputs[0]); n.links.new(rp.outputs[0], bg.inputs[0]); e = rp.color_ramp.elements; e[0].color = lin('#8fd9ff'); e[1].color = lin('#1c62d8'); k = e.new(.43); k.color = lin('#c4ecff'); k = e.new(.62); k.color = lin('#4fa8f4'); bg.inputs[1].default_value = .85
    s = bpy.data.lights.new('sol', 'SUN'); s.energy = 4.2; s.angle = .05; s.color = (1, .92, .78); o = bpy.data.objects.new('sol', s); sc.collection.objects.link(o); o.rotation_euler = (rad(38), rad(18), rad(40))
    rd = random.Random(5); cores = ['#ff6b5e', '#ffc93c', '#2ec4a6', '#8b6cf0']
    def pista(x0, x1, cor, larg=3.6):
        q = .9; a = x0; i = 0; L = larg / 4
        n = max(1, round((x1 - x0) / q)); q = (x1 - x0) / n
        for i in range(n):
            for j in range(4): bloco(None, (x0 + (i + .5) * q, (j - 1.5) * L, -.15), (q, L, .30), cor[(i + j) % 2], .025, rug=.5)
        bloco(None, ((x0 + x1) / 2, 0, -.62), (x1 - x0 - .3, larg - .3, .66), cor[2], .08, rug=.6)
    pista(-9, 6.3, ('#ffd65c', '#ffc02e', '#e08a1e')); pista(8.7, 14.1, ('#5fe0c0', '#35c9a6', '#1f8f7c')); pista(14.1, 27, ('#a98cff', '#8f6df2', '#5f45b8'))
    for x in (6.18, 8.82): bloco(None, (x, 0, .012), (.20, 3.6, .03), '#ffffff', .01)
    for x in (-5.4, -1.8, 1.8, 5.4, 16.5, 20.1, 23.7):          # postes baixos nas bordas
        for y in ((-1.95, 1.95) if x < 9 else (1.95,)): bloco(None, (x, y, .2), (.22, .22, .75), '#ffffff', .04); bloco(None, (x, y, .66), (.26, .26, .2), '#ff5a52', .05)
    # pórtico do pêndulo
    for y in (2.05,): bloco(None, (PX, y, 3.0), (.42, .42, 7.2), '#ff5a52', .06); [bloco(None, (PX, y, z), (.45, .45, .5), '#ffffff', .05) for z in (.7, 2.1, 3.5, 4.9)]
    bloco(None, (PX, .8, PZ), (.55, 3.1, .55), '#ffc93c', .08)
    # ilhas, árvores e nuvens
    def ilha(c, s):
        x, y, z = c; bloco(None, (x, y, z), (3 * s, 3 * s, .7 * s), '#6fd05a', .1 * s, rug=.7); bloco(None, (x, y, z - .8 * s), (2.5 * s, 2.5 * s, 1.1 * s), '#a8734a', .1 * s, rug=.8); bloco(None, (x + .2 * s, y, z - 1.7 * s), (1.5 * s, 1.6 * s, 1.0 * s), '#8a5a3a', .1 * s, rug=.8)
        for dx, dy, h in ((-.7, .5, 1), (.75, -.4, .75)): bloco(None, (x + dx * s, y + dy * s, z + .8 * s * h), (.3 * s, .3 * s, 1.2 * s * h), '#8a5a3a', .04); bloco(None, (x + dx * s, y + dy * s, z + 1.75 * s * h), (1.1 * s * h,) * 3, '#3fae5a', .12 * s, rug=.7); bloco(None, (x + dx * s, y + dy * s, z + 2.4 * s * h), (.7 * s * h,) * 3, '#57c86a', .1 * s, rug=.7)
    for c, s in (((-6, 11, -1), 1.5), ((3, 14, 1.5), 1.7), ((-14, 5, 0), 1.6), ((-16, -7, 2), 1.7), ((12, 13, -1.5), 1.5), ((21, 12, .5), 1.7), ((29, 7, -2), 1.5), ((-25, 1, 4), 2.2), ((16, 19, 4), 2)): ilha(c, s)
    for i in range(34):
        a = rd.uniform(0, 2 * pi); d = rd.uniform(24, 60); c = V((8 + d * cos(a), d * sin(a), rd.uniform(-9, 17))); s = rd.uniform(1.2, 2.6)
        for k in range(4): bloco(None, c + V(((k - 1.5) * 1.3 * s, rd.uniform(-.5, .5) * s, rd.uniform(-.2, .5) * s)), (rd.uniform(1.4, 2.3) * s, 1.5 * s, rd.uniform(.8, 1.5) * s), '#ffffff', .22 * s, rug=.9, emi=.25)
    p = vazio('pendulo'); p.location = (PX, 0, PZ); bloco(p, (0, 0, -PL / 2), (.13, .13, PL), '#c8ccd8', .02)
    me = bpy.data.meshes.new('bola'); import bmesh; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=RB); bm.to_mesh(me); [setattr(f, 'use_smooth', True) for f in me.polygons]; me.materials.append(mat('#ff3b4e', .3)); b = bpy.data.objects.new('bola', me); sc.collection.objects.link(b); b.parent = p; b.location = (0, 0, -PL)
    # cara brava na bola: olha para onde ela bate (+x)
    for s in (-1, 1): bloco(b, (RB * .90, s * .27, .16), (.14, .20, .24), '#ffffff', .05, (0, rad(-10), s * .28)); bloco(b, (RB * .985, s * .245, .13), (.10, .09, .13), '#17161f', .03, (0, rad(-10), s * .28)); bloco(b, (RB * .93, s * .28, .345), (.14, .30, .075), '#17161f', .03, (rad(s * 24), rad(-18), s * .28))
    bloco(b, (RB * .95, 0, -.24), (.10, .34, .07), '#17161f', .03, (0, rad(14), 0)); return p
# ---------- tempos da história (s)
PX, PZ, PL, RB = 10.36, 6.6, 5.55, .82
PULO, POUSO, PARA, HIT, CAI, QUICA = .93, 1.55, 2.25, 3.30, 3.93, 5.22
CUT = [0, 60 / FPS, 105 / FPS, 137 / FPS, N / FPS]
VEL = 6.0
def xis(t):
    if t < POUSO: return VEL * t
    a = VEL * POUSO; d = PARA - POUSO
    if t < PARA: u = (t - POUSO) / d; return a + VEL * d * (u - u * u / 2)
    b = a + VEL * d / 2
    return b if t < HIT else b + (17.4 - b) * R(HIT, CAI, t)
def angulo(t):     # do pêndulo; positivo = para frente (+x)
    if t < 2.62: return -76 + 1.2 * sin(t * 2)
    if t < HIT: return -76 * cos(pi / 2 * ((t - 2.62) / (HIT - 2.62)) ** 1.55)
    u = t - HIT; return 36 * sin(u * 2.2) * exp(-.35 * u)
# ---------- atuação: canais em graus. b=braço frente, l=braço lateral, c=cotovelo, p=perna frente, j=joelho
CH = ['cE', 'cD', 'bE', 'bD', 'lE', 'lD', 'pE', 'pD', 'jE', 'jD', 'inc', 'gir', 'cab', 'cgir', 'crol', 'rol', 'qz']
def corrida(t):
    f = t * 2.55 * 2 * pi; s = sin(f); c = cos(f); jo = lambda q: 18 + 78 * max(0, sin(q)) ** 1.3
    return dict(pE=8 + 50 * s, pD=8 - 50 * s, jE=jo(f + 2.35 + pi / 2 - .9), jD=jo(f + 2.35 + pi / 2 - .9 + pi), bE=-62 * s, bD=62 * s, cE=75 + 15 * s, cD=75 - 15 * s, lE=10, lD=10, inc=15, gir=11 * s, cab=-9 + 4 * cos(2 * f), cgir=-9 * s, crol=0, rol=4 * c, qz=.07 * abs(cos(f)))
def pose(**k): return {**{c: 0 for c in CH}, **k}
K = [(PULO, None), (PULO + .10, pose(pE=62, pD=-46, jE=60, jD=22, bE=150, bD=160, lE=26, lD=26, cE=16, cD=16, inc=4, cab=6)), (1.30, pose(pE=74, pD=34, jE=82, jD=70, bE=120, bD=130, lE=62, lD=62, cE=22, cD=22, inc=14, cab=-4)), (POUSO - .05, pose(pE=36, pD=20, jE=16, jD=24, bE=70, bD=75, lE=70, lD=70, cE=20, cD=20, inc=6, cab=6)),
     (POUSO + .08, pose(pE=64, pD=28, jE=78, jD=80, bE=-40, bD=-46, lE=28, lD=28, cE=30, cD=30, inc=28, cab=12)), (1.80, pose(pE=60, pD=6, jE=16, jD=66, bE=35, bD=-30, lE=62, lD=70, cE=26, cD=26, inc=-24, cab=14)), (2.12, pose(pE=48, pD=4, jE=20, jD=54, bE=55, bD=20, lE=55, lD=60, cE=35, cD=35, inc=-15, cab=8)), (2.34, pose(pE=20, pD=18, jE=36, jD=36, bE=20, bD=20, lE=10, lD=10, cE=120, cD=120, inc=16, cab=8)),
     (2.52, pose(pE=0, pD=0, jE=2, jD=2, bE=168, bD=168, lE=24, lD=24, cE=6, cD=6, inc=-9, cab=-12, crol=9)), (2.70, pose(pE=22, pD=22, jE=40, jD=40, bE=140, bD=140, lE=34, lD=34, cE=70, cD=70, inc=8, cab=2, crol=-9)), (2.86, pose(bE=170, bD=170, lE=22, lD=22, cE=5, cD=5, inc=-9, cab=-12, crol=-11)), (3.04, pose(pE=20, pD=20, jE=36, jD=36, bE=140, bD=140, lE=34, lD=34, cE=68, cD=68, inc=6, cab=2, crol=8)), (3.19, pose(bE=168, bD=168, lE=24, lD=24, cE=6, cD=6, inc=-6, cab=-8, crol=4)), (HIT, pose(bE=165, bD=165, lE=26, lD=26, cE=8, cD=8, inc=-6, cab=-6)),
     (HIT + .07, pose(pE=-50, pD=-66, jE=30, jD=50, bE=70, bD=60, lE=60, lD=66, cE=20, cD=30, inc=-34, cab=-46)), (HIT + .30, pose(pE=-20, pD=-52, jE=60, jD=20, bE=150, bD=120, lE=40, lD=60, cE=20, cD=50, inc=-20, cab=-26, crol=12)), (CAI, pose(pE=-26, pD=-14, jE=50, jD=62, bE=160, bD=150, lE=36, lD=40, cE=10, cD=10, inc=-8, cab=-30))]
def alvo(t):
    if t <= PULO: return corrida(t)
    a = [i for i, (q, _) in enumerate(K) if q <= t][-1]
    if a == len(K) - 1: return K[-1][1]
    (t0, p0), (t1, p1) = K[a], K[a + 1]; p0 = p0 or corrida(PULO); u = S(t0, t1, t); return {c: p0[c] + (p1[c] - p0[c]) * u for c in CH}
def simula():
    """mola por canal: mãos e cabeça chegam depois do tronco e passam um pouco do ponto"""
    W = {'c': (24, .55), 'b': (30, .62), 'l': (26, .6), 'p': (48, .85), 'j': (44, .8), 'i': (36, .8), 'g': (34, .8), 'q': (60, 1)}; sub = 16; dt = 1 / FPS / sub; x = dict(alvo(0)); v = {c: 0 for c in CH}; out = {}
    for i in range(-FPS * sub // 2, N * sub):
        t = i * dt; T = alvo(t) if t > 0 else corrida(t)
        for c in CH:
            w, z = (26, .6) if c in ('cab', 'cgir', 'crol') else (60, 1) if c == 'rol' else W[c[0]]; acc = w * w * (T[c] - x[c]) - 2 * z * w * v[c]; v[c] += acc * dt; x[c] += v[c] * dt
        if i >= 0 and i % sub == 0: out[i // sub] = dict(x)
    return out
def ry(a): return M.Rotation(rad(a), 4, 'Y')
def rx(a): return M.Rotation(rad(a), 4, 'X')
def rz(a): return M.Rotation(rad(a), 4, 'Z')
tr = lambda *a: M.Translation(V(a))
def corpo(q):
    """matrizes de cada peça com o quadril na origem (frente +X, esquerda +Y)"""
    m = {}; T = m['tronco'] = rz(q['gir']) @ rx(q['rol']) @ ry(q['inc']); m['cabeca'] = T @ tr(0, 0, .575) @ rz(q['cgir']) @ rx(q['crol']) @ ry(q['cab'])
    for l, s in (('E', 1), ('D', -1)):
        A = m['braco' + l] = T @ tr(0, s * .375, .47) @ rx(s * q['l' + l] * cos(rad(q['b' + l]))) @ ry(-q['b' + l]); m['mao' + l] = A @ tr(0, 0, -.255) @ ry(-q['c' + l])
        C = m['coxa' + l] = rz(-q['gir'] * .5) @ tr(0, s * .137, 0) @ ry(-q['p' + l]); m['pe' + l] = C @ tr(0, 0, -COXA) @ ry(q['j' + l])
    return m
SOLA = [V((x, y, -.3325)) for x in (-.13, .21) for y in (-.13, .13)]
def amassa(t):     # esticar e achatar
    s = 1 + .16 * S(PULO, PULO + .08, t) * (1 - S(PULO + .08, 1.30, t)); d = t - POUSO
    if d > 0: s -= .24 * exp(-d * 9) * cos(d * 24) * min(1, d * 30)
    for h in (2.36, 2.70, 3.04):
        d = t - h
        if d > 0: s += .06 * exp(-d * 8) * sin(d * 20)
    d = t - HIT
    if d > 0: s += .22 * exp(-d * 9)
    return s
def altura_ar(t):  # pulo grande e dois pulinhos da comemoração
    if PULO < t < POUSO: u = (t - PULO) / (POUSO - PULO); return 1.25 * 4 * u * (1 - u)
    for a, b, h in ((2.40, 2.66, .24), (2.75, 3.01, .26), (3.09, HIT + .1, .2)):
        if a < t < b: u = (t - a) / (b - a); return h * 4 * u * (1 - u)
    return 0
def matrizes(t, q):
    m = corpo(q); s = amassa(t); e = 1 / math.sqrt(s); E = M.Diagonal((e, e, s, 1)); m = {k: E @ a for k, a in m.items()}
    if t < HIT:
        lo = min((m['pe' + l] @ c).z for l in 'ED' for c in SOLA); ar = altura_ar(t)
        return {k: tr(xis(t), 0, ar + (q['qz'] if t < PULO else 0) - lo) @ a for k, a in m.items()}
    u = R(HIT, CAI, t); lo0 = LEG + .08; z = lo0 + (.30 - lo0) * u + 1.5 * 4 * u * (1 - u) * .62; return {k: tr(xis(t), 0, z) @ ry(100 * S(0, .75, u) + 10 * u) @ rx(20 * sin(u * 5)) @ a for k, a in m.items()}
# ---------- desmonte: cada peça tem ponto de parada, altura de repouso e giro final
CEN = {'tronco': V((0, 0, .30)), 'cabeca': V((0, 0, .24)), 'braco': V((0, 0, -.12)), 'mao': V((0, 0, -.135)), 'coxa': V((0, 0, -.145)), 'pe': V((.03, 0, -.18))}
cen = lambda k: CEN[k.rstrip('ED')]
FIM = {  # x, y, altura do centro, rotação final (graus XYZ), tempo do 1º voo, voltas
    'tronco': (18.6, .95, .15, (0, 90, 24), .42, 0), 'cabeca': (19.15, -.55, .24, (0, 0, -52), .50, 1), 'bracoE': (17.6, 1.35, .115, (0, 90, 70), .46, 1), 'bracoD': (17.7, -1.1, .10, (90, 0, 30), .40, -1), 'maoE': (19.9, 1.1, .095, (0, 90, -35), .58, 2), 'maoD': (18.05, -.25, .095, (0, 90, 110), .44, -1),
    'coxaE': (17.0, .45, .125, (90, 0, -20), .38, 1), 'coxaD': (17.2, -.55, .125, (0, 90, 15), .36, -1), 'peE': (19.75, .15, .133, (90, 0, 60), .52, 1), 'peD': (18.72, -1.08, .133, (90, 0, 25), QUICA - CAI, 3)}
def solta(M0):
    I = {}
    for k, a in M0.items(): l, q, _ = a.decompose(); I[k] = (a @ cen(k), q)
    return I
def peca(k, t, I):
    c0, q0 = I[k]; x, y, h, r, T1, vol = FIM[k]; u = t - CAI; qf = Euler([rad(a) for a in r]).to_quaternion(); alvo_ = V((x, y, h)); g = 13.; T2 = .26 if k != 'peD' else .40; T3 = .13
    if k == 'peD': q1 = V((19.15, -.55, .24 + .52))      # bate no topete antes de ir ao chão
    else: q1 = V((c0.x + (x - c0.x) * .78, c0.y + (y - c0.y) * .78, h + .04))
    arco = lambda a, b, T, s: V((a.x + (b.x - a.x) * s / T, a.y + (b.y - a.y) * s / T, a.z + (b.z - a.z) * s / T + g / 2 * s * (T - s)))
    if u < T1: p = arco(c0, q1, T1, u)
    elif u < T1 + T2: p = arco(q1, alvo_, T2, u - T1)
    elif u < T1 + T2 + T3: p = arco(alvo_, alvo_, T3, u - T1 - T2)
    else: p = alvo_.copy()
    s = R(0, T1 + T2, u); s = 1 - (1 - s) ** 1.5; q = Quaternion_(V((.3, 1, .15)).normalized(), 2 * pi * vol * (1 - s)) @ q0.slerp(qf, s)
    if k == 'cabeca':
        d = t - QUICA; w = 0
        if u > T1 + T2: w = 9 * exp(-(u - T1 - T2) * 4) * sin((u - T1 - T2) * 17)
        if d > 0: w += 15 * exp(-d * 4.5) * sin(d * 19); p.z -= .035 * exp(-d * 12)
        q = q @ Quaternion_(V((1, 0, 0)), rad(w)); p += q @ V((0, 0, .24)) - V((0, 0, .24)) if u > T1 + T2 else V((0, 0, 0))
    return M.LocRotScale(p - q @ cen(k), q, V((1, 1, 1)))
Quaternion_ = lambda eixo, a: Q(eixo, a)
# ---------- rosto
def rosto(t):
    f = dict(olho0=1, olho1=1, feliz0=0, feliz1=0, xis0=0, xis1=0, sorriso=1, oh=0, reta=0); sob = (0, 0); ol = (0, 0); esc = 1
    def boca(b): f.update(sorriso=0, oh=0, reta=0); f[b] = 1
    def olhos(o): f.update(olho0=0, olho1=0, feliz0=0, feliz1=0, xis0=0, xis1=0); f[o + '0'] = f[o + '1'] = 1
    if t < PULO: sob = (-12, -.012)
    elif t < POUSO + .03: boca('oh'); sob = (10, .03); esc = 1.2
    elif t < 2.36: boca('reta'); sob = (14, .02); esc = 1.1
    elif t < HIT: olhos('feliz'); sob = (8, .03)
    elif t < CAI: boca('oh'); sob = (22, .045); esc = 1.45
    elif t < 4.72: olhos('xis'); boca('reta')
    elif t < QUICA:
        boca('reta'); sob = (16, .015); esc = 1.05; ol = (0, .03 * S(4.98, 5.08, t))
        if S(4.98, 5.06, t) > .5: boca('oh'); esc = 1.25
        for b in (4.80, 4.93): esc *= 1 - .92 * max(0, 1 - abs(t - b) / .05)
    elif t < 5.62: olhos('xis'); boca('reta')
    else: boca('reta'); sob = (18, 0); esc = .62 * (1 - .75 * max(0, 1 - abs(t - 5.88) / .07))
    return f, sob, ol, esc
# ---------- câmeras: (posição, alvo, lente)
def camera(t):
    if t < CUT[1]:
        x = xis(t); z = .28 * altura_ar(t); k = S(0, 2, t); return V((x + 3.5 - .5 * k, -3.6 + .3 * k, 1.25 + z)), V((x + .25, 0, .98 + z)), 35
    if t < CUT[2]:
        k = S(CUT[1], HIT, t); c = V((15.1 - .35 * k, -.55, .62)); a = V((11.3, 0, 1.42 + .22 * k)); return c, a, 33
    if t < CUT[3]:
        x = min(xis(t), 17.4) + .55 + .75 * S(CAI - .1, CAI + .35, t); return V((x + .9, -4.9, 1.95)), V((x, .1, .95 + .1 * S(CAI, CAI + .3, t))), 36
    k = S(CUT[3], 6.1, t); return V((21.0 - .28 * k, -2.75 + .2 * k, .56)), V((19.08, -.50, .43)), 48
# ---------- monta tudo em quadros-chave e renderiza
def monta():
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; sc = bpy.context.scene; P, F = remo(); pend = cenario(); q = simula(); I = solta(matrizes(CAI, q[round(CAI * FPS)]))
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c; c.rotation_mode = 'QUATERNION'; c.data.dof.use_dof = True; c.data.dof.aperture_fstop = 1.6; ant = {}
    # peças de poeira/estrelinhas das batidas
    rd = random.Random(2); FX = []
    for t0, x, y, z, n, cor, vel in ((PULO, 5.6, 0, .05, 7, '#ffffff', 1.6), (POUSO, 9.4, 0, .05, 12, '#ffffff', 2.4), (1.72, 10.3, 0, .05, 6, '#ffffff', 1.5), (1.86, 11.0, 0, .05, 6, '#ffffff', 1.5), (HIT, 11.6, 0, 1.0, 16, '#ffd23c', 5), (CAI, 17.5, 0, .1, 18, '#ffffff', 3.6), (QUICA, 19.15, -.55, .72, 8, '#ffd23c', 2.2)):
        for i in range(n): a = 2 * pi * (i + rd.random() * .6) / n; e = vazio('fx'); s = rd.uniform(.07, .16); bloco(e, (0, 0, 0), (s, s, s), cor, .02, rug=.8, emi=.3 if cor == '#ffffff' else 1.2); FX.append((e, t0, V((x, y, z)), V((cos(a) * vel * rd.uniform(.5, 1), sin(a) * vel * rd.uniform(.5, 1), rd.uniform(.5, 1.3) * vel * .6)), rd.uniform(.28, .5)))
    for f in range(N):
        t = f / FPS; B = f + 10; m = matrizes(t, q[f]) if t < CAI else {k: peca(k, t, I) for k in P}
        for k, o in P.items():
            l, r, s = m[k].decompose()
            if k in ant and ant[k].dot(r) < 0: r.negate()
            ant[k] = r.copy(); o.location = l; o.rotation_quaternion = r; o.scale = s; [o.keyframe_insert(d, frame=B) for d in ('location', 'rotation_quaternion', 'scale')]
        fr, sob, ol, esc = rosto(t)
        for k, v in fr.items():
            o = F[k]; o.scale = V((1, 1, 1)) * max(v, .0001); z = .285 + ol[1] if 'olho' in k else None
            if 'olho' in k and v: o.scale = (1, min(esc, 1.25), esc)
            if z: o.location.z = z; o.keyframe_insert('location', frame=B)
            o.keyframe_insert('scale', frame=B)
        for i, s in ((0, 1), (1, -1)): o = F[f'sobr{i}']; o.location.z = .372 + sob[1]; o.rotation_quaternion = Q((1, 0, 0), rad(-s * sob[0])); o.keyframe_insert('location', frame=B); o.keyframe_insert('rotation_quaternion', frame=B)
        pend.rotation_quaternion = Q((0, 1, 0), rad(-angulo(t))); pend.keyframe_insert('rotation_quaternion', frame=B)
        for e, t0, p, v, dur in FX: u = t - t0; e.scale = V((1, 1, 1)) * (max(.0001, (1 - u / dur) ** .7) if 0 <= u < dur else .0001); u = max(0, min(u, dur)); e.location = p + v * u * (1 - .4 * u / dur) - V((0, 0, 3 * u * u)); e.location.z = max(.05, e.location.z); e.rotation_quaternion = Q((.4, .8, .3), u * 9); [e.keyframe_insert(d, frame=B) for d in ('location', 'rotation_quaternion', 'scale')]
        a, b, l = camera(t); c.location = a; r = (b - a).to_track_quat('-Z', 'Y'); r.negate() if 'cam' in ant and ant['cam'].dot(r) < 0 else None; ant['cam'] = r.copy(); c.rotation_quaternion = r; c.data.lens = l; hd = m['cabeca'].translation; c.data.dof.focus_distance = (hd - a).length; c.keyframe_insert('location', frame=B); c.keyframe_insert('rotation_quaternion', frame=B); c.data.keyframe_insert('lens', frame=B); c.data.dof.keyframe_insert('focus_distance', frame=B)
    # troca de rosto e de câmera sem interpolar no meio do quadro
    for o in [c, c.data] + list(F.values()):
        for l in o.animation_data.action.layers:
            for s in l.strips:
                for bag in s.channelbags:
                    for fc in bag.fcurves:
                        for kp in fc.keyframe_points:
                            t = (kp.co.x - 9) / FPS
                            if o not in (c, c.data) or any(abs((kp.co.x - 9) - round(x * FPS)) < .1 for x in CUT): kp.interpolation = 'CONSTANT'
def main():
    out = sys.argv[1]; larg = int(sys.argv[2]) if len(sys.argv) > 2 else 540; am = int(sys.argv[3]) if len(sys.argv) > 3 else 16; fx = sys.argv[4] if len(sys.argv) > 4 else f'0-{N - 1}'; os.makedirs(out, exist_ok=True); monta(); sc = bpy.context.scene; r = sc.render
    r.engine = 'CYCLES'; cy = sc.cycles; cy.samples = am; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 5; cy.diffuse_bounces = 3; cy.glossy_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4; r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .45; r.motion_blur_position = 'START'
    r.resolution_x = larg; r.resolution_y = larg * 16 // 9 // 2 * 2; r.resolution_percentage = 100; sc.view_settings.view_transform = 'Khronos PBR Neutral'; sc.view_settings.exposure = float(os.environ.get('EXPO', 0))
    if os.environ.get('FIOS'): r.threads_mode = 'FIXED'; r.threads = int(os.environ['FIOS'])
    a = [int(x) for x in fx.split(',')] if '-' not in fx else range(int(fx.split('-')[0]), int(fx.split('-')[1]) + 1)
    for f in a:
        p = os.path.join(out, f'q{f:05d}.png')
        if os.path.exists(p): continue
        t0 = time.time(); sc.frame_set(f + 10); r.filepath = p + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p + '.tmp.png', p); print(f'PRONTO {f} {time.time() - t0:.1f}s', flush=True)
if __name__ == '__main__': main()
