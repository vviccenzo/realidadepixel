# Personagem final: pessoa do MPFB + guarda-roupa preso ao esqueleto + cópia das poses do motor (quadros.json).
import bpy, math, os, sys
import numpy as np
from mathutils import Matrix, Vector, Quaternion
from mathutils.bvhtree import BVHTree
import pessoa as P

ESC = .92                                    # altura dos olhos igual à do boneco do motor: câmeras e rótulos continuam valendo
A = Matrix.Rotation(math.pi / 2, 3, 'Z')     # o MPFB olha para -Y; o motor, para +X
C3 = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))   # motor (Y para cima) -> Blender (Z para cima)
BAIXO = Vector((0, 0, -1))
TORNOZELO = .0256                            # altura do tornozelo do boneco do motor em pé

def mat4(e):
    """matriz em colunas do three.js -> Matrix do Blender, já com Z para cima"""
    m = Matrix([[e[c * 4 + r] for c in range(4)] for r in range(4)]); c4 = C3.to_4x4(); return c4 @ m @ c4.inverted()
def rot(e): return mat4(e).to_3x3().normalized().to_quaternion()

# ---------- materiais de roupa ----------
def tecido(nome, c1, c2, escala=40, rug=.8, trama=0, graos=0, brilho=.4):
    m, nt, p = P.nos(nome); L = nt.links.new; r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .33, .7
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = c1 + (1,), c2 + (1,); L(P.ruido(nt, escala * .45, 9), r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
    p.inputs['Roughness'].default_value = rug; p.inputs['Specular IOR Level'].default_value = brilho; n = P.relevo(nt, P.ruido(nt, escala, 8), .005, .55)
    if trama: n = P.relevo(nt, P.ruido(nt, trama, 2), .0012, .8, n)
    if graos:
        v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = graos; co = nt.nodes.new('ShaderNodeTexCoord'); L(co.outputs['Object'], v.inputs['Vector']); n = P.relevo(nt, v.outputs[0], .0007, .6, n)
    L(n, p.inputs['Normal']); return m

def metal(nome, c, rug=.35):
    m, nt, p = P.nos(nome); p.inputs['Base Color'].default_value = c + (1,); p.inputs['Metallic'].default_value = 1; p.inputs['Roughness'].default_value = rug
    nt.links.new(P.relevo(nt, P.ruido(nt, 60, 8), .002, .35), p.inputs['Normal']); return m

# ---------- guarda-roupa ----------
class Base:
    """Malha de repouso do corpo, sem auxiliares, com o osso dominante de cada vértice."""
    def __init__(s, corpo, arm):
        s.corpo, s.arm, me = corpo, arm, corpo.data
        k = corpo.shape_key_add(name='tmp', from_mix=True); s.V = np.array([d.co for d in k.data]); corpo.shape_key_remove(k)
        s.gr = [g.name for g in corpo.vertex_groups]; ossos = {b.name for b in arm.data.bones}; s.pesos = [[(s.gr[g.group], g.weight) for g in v.groups if s.gr[g.group] in ossos] for v in me.vertices]
        s.dom = np.array([max(w, key=lambda x: x[1])[0] if w else '' for w in s.pesos]); mk = next(m for m in corpo.modifiers if m.type == 'MASK'); idx = corpo.vertex_groups[mk.vertex_group].index
        corpo_v = np.array([any(g.group == idx and g.weight > .5 for g in v.groups) for v in me.vertices]); s.F = [list(p.vertices) for p in me.polygons if corpo_v[list(p.vertices)].all()]
        s.osso = {b.name: np.array(b.head_local) for b in arm.data.bones}
    def eh(s, *pref): return np.array([d.startswith(pref) for d in s.dom])

def malha(s, nome, V, F, mat):
    me = bpy.data.meshes.new(P.CENA + '_' + nome); me.from_pydata(np.asarray(V).tolist(), [], [list(map(int, f)) for f in F]); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.materials.append(mat); me.update()
    o = bpy.data.objects.new(nome, me); s.collection.objects.link(o); return o

def pesar(o, pesos):
    for i, w in enumerate(pesos):
        for nome, v in w: (o.vertex_groups.get(nome) or o.vertex_groups.new(name=nome)).add([i], v, 'REPLACE')

def vestir(o, arm, dobra=0, escala=.06, espessura=.003, sub=1):
    o.parent = arm; a = o.modifiers.new('arm', 'ARMATURE'); a.object = arm; b = o.modifiers.new('sub', 'SUBSURF'); b.levels = b.render_levels = sub
    if dobra:
        n = '%s_dobra%d' % (P.CENA, escala * 1000); t = bpy.data.textures.get(n) or bpy.data.textures.new(n, 'CLOUDS'); t.noise_scale = escala; t.noise_depth = 3
        d = o.modifiers.new('dobras', 'DISPLACE'); d.texture = t; d.strength = dobra; d.mid_level = .5
    if espessura: e = o.modifiers.new('esp', 'SOLIDIFY'); e.thickness = espessura; e.offset = 1

def casca(s, b, nome, mask, folga, mat, alisa=4, **kw):
    F = [f for f in b.F if mask[f].all()]; us = np.unique(np.concatenate(F)); pos = {v: i for i, v in enumerate(us)}
    o = malha(s, nome, b.V[us], [[pos[v] for v in f] for f in F], mat); pesar(o, [b.pesos[v] for v in us])
    if alisa: m = o.modifiers.new('alisa', 'SMOOTH'); m.iterations = alisa; m.factor = .5
    d = o.modifiers.new('folga', 'DISPLACE'); d.strength = folga; d.mid_level = 0; vestir(o, b.arm, **kw); return o

def anel(s, b, nome, bvh, centro, eixo, altura, folga, mat, n=96, espessura=.005):
    """Cinta em volta do tronco, no plano perpendicular a 'eixo'."""
    e = Vector(eixo).normalized(); u = e.orthogonal().normalized(); w = e.cross(u); V = []; c = Vector(centro); r = []
    for i in range(n):
        a = i / n * math.tau; d = u * math.cos(a) + w * math.sin(a); hit = bvh.ray_cast(c + d * .6, -d); r.append((hit[0] - c).length if hit[0] else .16)
    r = np.array(r); r = np.max([np.roll(r, k) for k in range(-2, 3)], axis=0); r = sum(np.roll(r, k) for k in range(-2, 3)) / 5
    for i in range(n):
        a = i / n * math.tau; d = u * math.cos(a) + w * math.sin(a)
        for k in (-1, -.4, .4, 1): V.append(c + d * (r[i] + folga - (.002 if abs(k) == 1 else 0)) + e * altura / 2 * k)
    F = [(i * 4 + j, (i + 1) % n * 4 + j, (i + 1) % n * 4 + j + 1, i * 4 + j + 1) for i in range(n) for j in range(3)]; o = malha(s, nome, V, F, mat)
    tr = np.where(b.eh('spine', 'pelvis', 'clavicle'))[0]; T = b.V[tr]; pesar(o, [b.pesos[tr[np.argmin(((T - np.array(v)) ** 2).sum(1))]] for v in V]); vestir(o, b.arm, espessura=espessura); return o

def prender(o, arm, osso, M=None):
    """Prende um objeto rígido a um osso; M é a posição em repouso, no espaço do esqueleto."""
    M = M if M is not None else o.matrix_world.copy(); o.parent = arm; o.parent_type = 'BONE'; o.parent_bone = osso; bn = arm.data.bones[osso]
    o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = (bn.matrix_local @ Matrix.Translation((0, bn.length, 0))).inverted() @ M

def caixa(s, nome, t, mat, chanfro=.15):
    x, y, z = (v / 2 for v in t); V = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; o = malha(s, nome, V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat)
    b = o.modifiers.new('ch', 'BEVEL'); b.width = min(t) * chanfro; b.segments = 2; return o

def torno(s, nome, perfil, mat, n=32, esc=(1, 1)):
    V = [(r * math.cos(i / n * math.tau) * esc[0], r * math.sin(i / n * math.tau) * esc[1], z) for r, z in perfil for i in range(n)]; k = len(perfil)
    return malha(s, nome, V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)], mat)

def juntar(s, nome, partes):
    v = bpy.data.objects.new(nome, None); s.collection.objects.link(v)
    for o in partes: o.parent = v
    return v

def espada(s, nome, bainha=False):
    aco, couro, lat = metal('aco', (.55, .57, .6), .22), tecido('cabo', (.02, .011, .007), (.07, .035, .018), 90, .6), metal('latao', (.42, .27, .1), .38)
    ps = [torno(s, nome + '_cabo', [(.0, -.1), (.0165, -.1), (.0135, -.05), (.016, 0), (.014, .05), (.0, .05)], couro, 14, (1, .75)), torno(s, nome + '_pomo', [(0, -.14), (.02, -.134), (.026, -.12), (.02, -.104), (0, -.1)], lat, 16, (1, .7)), caixa(s, nome + '_guarda', (.2, .024, .02), lat, .4)]
    ps[2].location.z = .06
    if bainha: b = torno(s, nome + '_bainha', [(0, .07), (.03, .07), (.029, .5), (.024, .86), (.008, .93), (0, .93)], tecido('bainha', (.018, .01, .007), (.06, .032, .018), 30, .45, graos=380), 20, (1, .42)); ps.append(b)
    else:
        n = 14; V, F = [], []
        for i in range(n + 1):
            u = i / n; w = .0235 * (1 - .25 * u) * (1 if u < .9 else max(0, 1 - ((u - .9) / .1) ** 1.6)); z = .07 + u * .86; V += [(-w, 0, z), (0, .0042 * (1 - u * .4), z), (w, 0, z), (0, -.0042 * (1 - u * .4), z)]
            if i: F += [((i - 1) * 4 + k, (i - 1) * 4 + (k + 1) % 4, i * 4 + (k + 1) % 4, i * 4 + k) for k in range(4)]
        l = malha(s, nome + '_lamina', V, F, aco); l.data.polygons.foreach_set('use_smooth', [False] * len(F)); ps.append(l)
    return juntar(s, nome, ps)

def guarda_roupa(s, corpo, arm, c):
    b = Base(corpo, arm); z = b.V[:, 2]; couro = tecido('couro', (.05, .022, .011), (.095, .043, .021), 14, .5); escuro = tecido('couro_escuro', (.016, .011, .011), (.035, .023, .018), 18, .45)
    la = tecido('calca', (.012, .013, .018), (.035, .037, .046), 60, .92, trama=900, brilho=.15); lat = metal('latao', (.42, .27, .1), .38); aco = metal('aco_fosco', (.2, .21, .23), .42)
    O = b.osso; cint = O['pelvis'][2] + .07
    casca(s, b, 'calca', b.eh('thigh', 'calf', 'pelvis') & (z < cint + .06), .008, la, dobra=.016, escala=.07)
    casca(s, b, 'casaco', (b.eh('spine', 'clavicle', 'upperarm', 'lowerarm', 'neck') & (z < c[2] - .163) | b.eh('pelvis') & (z > cint - .08)), .02, couro, alisa=18, dobra=.017, escala=.075, espessura=.004)
    # saia do casaco: sai da cintura, abre na frente e acompanha as coxas
    tronco = [f for f in b.F if (b.eh_tronco if hasattr(b, 'eh_tronco') else b.__dict__.setdefault('eh_tronco', b.eh('spine', 'pelvis', 'thigh', 'clavicle')))[f].all()]; bvh = BVHTree.FromPolygons(b.V.tolist(), tronco)
    eixo_y = (O['thigh_l'][1] + O['thigh_r'][1]) / 2; N, M = 72, 9; V, W = [], []
    for j in range(M):
        k = j / (M - 1); zz = cint + .02 - .5 * k
        for i in range(N):
            a = -math.pi / 2 + .12 + .1 * k + i / (N - 1) * (math.tau - .24 - .2 * k); d = Vector((math.cos(a), math.sin(a), 0)); h = bvh.ray_cast(Vector((0, eixo_y, max(zz, cint - .16))) + d * .7, -d); r = (h[0] - Vector((0, eixo_y, max(zz, cint - .16)))).length if h[0] else .17
            r = max(r, .13) + .021 + .05 * k + .013 * k * math.sin(a * 9 + 1.3) + .006 * k * math.sin(a * 17); V.append((d.x * r, eixo_y + d.y * r, zz)); lado = .5 + .5 * math.tanh(d.x * r / .05); t = min(.8, k * 1.1); W.append([('pelvis', 1 - t), ('thigh_l', t * lado), ('thigh_r', t * (1 - lado))])
    F = [(j * N + i, j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i) for j in range(M - 1) for i in range(N - 1)]
    o = malha(s, 'saia', V, F, couro); pesar(o, W); o.shape_key_add(name='base')
    for nome, fn in (('tras', lambda k, a: (0, .3 * k * k)), ('lado', lambda k, a: (.22 * k * k, 0)), ('onda0', lambda k, a: (math.cos(a) * .05 * k * math.sin(a * 3 - k * 3), math.sin(a) * .05 * k * math.sin(a * 3 - k * 3))), ('onda1', lambda k, a: (math.cos(a) * .05 * k * math.cos(a * 3 - k * 3), math.sin(a) * .05 * k * math.cos(a * 3 - k * 3)))):
        sk = o.shape_key_add(name=nome); sk.slider_min, sk.slider_max = -2, 2
        for i, v in enumerate(V): d = fn(i // N / (M - 1), math.atan2(v[1] - eixo_y, v[0])); sk.data[i].co = Vector(v) + Vector((d[0], d[1], .25 * (d[0] ** 2 + d[1] ** 2)))
    vestir(o, arm, dobra=.012, escala=.09, espessura=.004)
    for l in 'lr':
        kn, an = O['calf_' + l][2], O['foot_' + l][2]; casca(s, b, 'cano_' + l, b.eh('calf_' + l, 'foot_' + l) & (z < kn - .05) & (z > an - .005), .0165, escuro, alisa=10, dobra=.008, escala=.04, espessura=.004)
        E, H = O['lowerarm_' + l], O['hand_' + l]; t = ((b.V - E) @ (H - E)) / ((H - E) @ (H - E)); casca(s, b, 'bracelete_' + l, b.eh('lowerarm_' + l) & (t > .34) & (t < .97), .021, escuro, alisa=6, espessura=.004)
        casca(s, b, 'luva_' + l, b.eh('hand_' + l), .0035, escuro, alisa=1, espessura=.0015)
        sh = Vector(O['upperarm_' + l]); dr = (Vector(O['lowerarm_' + l]) - sh).normalized()
        if l == 'l':   # ombreira de três placas, só no ombro esquerdo
            q = Vector((0, 0, 1)).rotation_difference(-dr)
            for k in range(3):
                R = .088 - .006 * k; pl = torno(s, 'placa%d' % k, [(R * math.sin(x), R * math.cos(x)) for x in np.linspace(.05 if k == 0 else .75, 1.45, 9)], aco if k != 1 else escuro, 36, (1, 1.12)); e = pl.modifiers.new('e', 'SOLIDIFY'); e.thickness = .004
                prender(pl, arm, 'upperarm_l', Matrix.LocRotScale(sh + dr * (.018 + .036 * k) + Vector((0, 0, .004)), q, None))
    tz = lambda nome: O[nome][2]; anel(s, b, 'cinto', bvh, (0, eixo_y, cint), (0, 0, 1), .045, .025, escuro)
    fr = bvh.ray_cast(Vector((0, -1, cint)), Vector((0, 1, 0)))[0]; f = caixa(s, 'fivela', (.058, .009, .05), lat, .3); f.modifiers.new('w', 'WIREFRAME').thickness = .009; prender(f, arm, 'pelvis', Matrix.Translation(fr + Vector((0, -.031, 0))))
    peito = Vector((0, (O['spine_02'][1] + O['spine_03'][1]) / 2 - .01, (tz('spine_02') + tz('spine_03')) / 2 + .03)); anel(s, b, 'correia', bvh, peito, (.62, 0, -.78), .034, .024, escuro)
    fr = bvh.ray_cast(peito + Vector((0, -.6, 0)), Vector((0, 1, 0)))[0]; f = caixa(s, 'fivela2', (.042, .008, .042), lat, .3); f.modifiers.new('w', 'WIREFRAME').thickness = .007; prender(f, arm, 'spine_03', Matrix.Translation(fr + Vector((0, -.03, 0))) @ Matrix.Rotation(-.67, 4, 'Y'))
    costas = bvh.ray_cast(peito + Vector((0, .6, 0)), Vector((0, -1, 0)))[0]; bai = espada(s, 'espada_costas', True); prender(bai, arm, 'spine_03', Matrix.Translation(costas + Vector((-.17, .052, .27))) @ Matrix.Rotation(math.pi + -.5, 4, 'Y') @ Matrix.Rotation(.0, 4, 'Z'))
    vis = (b.eh('head', 'neck', 'index', 'middle', 'ring', 'pinky', 'thumb', 'hand')) | (z > c[2] - .2); g = corpo.vertex_groups.new(name='visivel'); g.add(np.where(vis)[0].tolist(), 1, 'REPLACE'); mk = corpo.modifiers.new('so_visivel', 'MASK'); mk.vertex_group = 'visivel'
    while corpo.modifiers[-2].type == 'SUBSURF': 
        with bpy.context.temp_override(object=corpo): bpy.ops.object.modifier_move_up(modifier='so_visivel')
    return b

# ---------- vida: atraso, balanço e exagero por cima das poses do motor ----------
MOLAS = {'spine': (5, .55), 'head': (3.4, .45), 'shR': (4.2, .42), 'shL': (4.2, .42), 'elR': (3.4, .36), 'elL': (3.4, .36), 'wrR': (2.8, .34), 'wrL': (2.8, .34)}   # (frequência Hz, amortecimento)

def vida(Q):
    """Percorre a cena inteira em ordem (as molas têm memória) e guarda em q['vivo'] as rotações soltas e o balanço da saia."""
    est, ant, saia, vs, fase, dt, n = {}, None, Vector((0, 0)), Vector((0, 0)), 0, 1 / 30, 6; vel = Vector((0, 0, 0))
    for q in Q:
        h = q['heroi']
        if not h: ant = None; continue
        j = {k: rot(v) for k, v in h['j'].items()}; quad = mat4(h['j']['hips']).translation; corte = ant is None or q['f'] != ant[0] + 1 or (quad - ant[1]).length > .5
        v = Vector((0, 0, 0)) if corte else (quad - ant[1]) / dt; vel = v if corte else vel.lerp(v, .35); ant = (q['f'], quad); X = Vector((1, 0, 0)); frente = j['hips'] @ X; pe = max(0, min(1, ((j['hips'] @ Vector((0, 0, 1))).z - .5) / .3))
        sp = Vector((vel.x, vel.y)).length; w = min(1, sp / .9) * pe; wa = w * (1 - min(1, max(0, sp - 1.4) / 1.2)); passo = ((j['thR'] @ BAIXO) - (j['thL'] @ BAIXO)).dot(frente); dob = lambda L: (j['th' + L] @ BAIXO).angle(j['kn' + L] @ BAIXO); rola = dob('R') - dob('L')
        Z = Vector((0, 0, 1)); Y = Z.cross(frente).normalized(); g = Quaternion(Z, .28 * passo * w) @ Quaternion(frente, .09 * rola * w); t = Quaternion(Z, -.34 * passo * w) @ Quaternion(frente, -.07 * rola * w)
        j['hips'] = g @ j['hips']; j['spine'] = t @ j['spine']; j['head'] = Quaternion(frente, .05 * rola * w) @ j['head']
        for L, sg in (('R', 1), ('L', -1)):
            b = Quaternion(Y, .2 * sg * passo * wa)
            for k in ('sh', 'el', 'wr'): j[k + L] = b @ j[k + L]
            b = Quaternion(Y, -(.22 + max(0, -.4 * sg * passo)) * wa)
            for k in ('el', 'wr'): j[k + L] = b @ j[k + L]
        for k, (fr, am) in MOLAS.items():
            if corte or k not in est: est[k] = [j[k].copy(), Vector((0, 0, 0))]; continue
            r, o = est[k]; om = math.tau * fr
            for _ in range(n):
                e = j[k] @ r.inverted(); e = -e if e.w < 0 else e; eixo, a = e.to_axis_angle(); o = o + (eixo * a * om * om - o * 2 * am * om) * (dt / n); r = (Quaternion(o.normalized(), o.length * dt / n) if o.length > 1e-6 else Quaternion()) @ r
            est[k] = [r.normalized(), o]; j[k] = est[k][0].copy()
        fr2 = Vector((frente.x, frente.y)).normalized(); lat = Vector((-fr2.y, fr2.x)); vl = Vector((vel.x, vel.y)); alvo = Vector((max(-.8, min(.8, vl.dot(fr2) * .22)) + .12 * abs(passo) * w, max(-.8, min(.8, -vl.dot(lat) * .25)) + .35 * rola * w))
        if corte: saia, vs = alvo.copy(), Vector((0, 0))
        for _ in range(n): vs = vs + ((alvo - saia) * 130 - vs * 5.5) * (dt / n); saia = saia + vs * (dt / n)
        fase += dt * (2.5 + 5 * min(1.5, sp)); amp = .25 + min(1, sp / 1.5); q['vivo'] = {'j': j, 'sobe': .06 * (.35 - abs(passo)) * w, 'saia': {'tras': saia.x, 'lado': saia.y, 'onda0': amp * math.sin(fase), 'onda1': amp * math.cos(fase)}}

# ---------- pose ----------
CARTUM = {'head': 1.27, 'hand_l': 1.16, 'hand_r': 1.16, 'foot_l': 1.12, 'foot_r': 1.12}   # cabeça, mãos e pés maiores
class Boneco:
    def __init__(s, arm):
        s.chao = 0; s.cartum = False; s.arm, B = arm, arm.data.bones; s.rest = {b.name: b.matrix_local.copy() for b in B}; s.pai = {b.name: b.parent.name if b.parent else None for b in B}; s.ordem = []
        fila = [b for b in B if not b.parent]
        while fila: b = fila.pop(0); s.ordem.append(b.name); fila += list(b.children)
        h = lambda n: s.rest[n].translation; s.S = {}; s.dedo = {}
        for l in 'lr':
            for n, f in (('upperarm_', 'lowerarm_'), ('lowerarm_', 'hand_'), ('hand_', 'middle_01_'), ('thigh_', 'calf_'), ('calf_', 'foot_')): s.S[n + l] = (h(f + l) - h(n + l)).rotation_difference(BAIXO)
            ao, at = (h('middle_01_' + l) - h('hand_' + l)).normalized(), (h('index_01_' + l) - h('pinky_01_' + l)).normalized(); palma = ao.cross(at); dentro = Vector((-1 if l == 'l' else 1, 0, -1)); palma = palma if palma.dot(dentro) > 0 else -palma
            e = ao.cross(palma).normalized(); s.dedo[l] = (e, ao, at, palma)   # girar em torno de e leva o dedo para a palma
        for p in arm.pose.bones: p.rotation_mode = 'QUATERNION'
        s.alt_quadril = h('pelvis').z; s.tornozelo = min(h('foot_l').z, h('foot_r').z)
    def posar(s, q, vivo=None):
        j = vivo['j'] if vivo else {k: rot(v) for k, v in q['j'].items()}; pos = {k: mat4(v).translation for k, v in q['j'].items()}; base = Vector((q['base'][0], -q['base'][2], q['base'][1])); Aq = A.to_quaternion()
        D = {'pelvis': j['hips'], 'spine_01': j['hips'].slerp(j['spine'], .35), 'spine_02': j['hips'].slerp(j['spine'], .7), 'spine_03': j['spine'], 'neck_01': j['spine'].slerp(j['head'], .45), 'head': j['head']}
        D = {k: v @ Aq for k, v in D.items()}
        for l, L in (('l', 'L'), ('r', 'R')):
            up = j['sh' + L] @ BAIXO; loc = j['spine'].inverted() @ up; ang = max(0, math.acos(max(-1, min(1, -loc.z))) - .5)
            D['clavicle_' + l] = j['spine'] @ Quaternion().slerp(BAIXO.rotation_difference(loc), min(.2, ang * .13)) @ Aq
            for n, m in (('upperarm_', 'sh'), ('lowerarm_', 'el'), ('hand_', 'wr'), ('thigh_', 'th'), ('calf_', 'kn'), ('foot_', 'an')): D[n + l] = j[m + L] @ Aq @ s.S.get(n + l, Quaternion())
            D['ball_' + l] = D['foot_' + l]; e, ao, at, palma = s.dedo[l]; c = max(.12, q['curl' + L])
            for d, k in (('index', .95), ('middle', 1), ('ring', 1.03), ('pinky', 1.06)):
                for n in (1, 2, 3): D['%s_0%d_%s' % (d, n, l)] = D['hand_' + l] @ Quaternion(e, k * c * (1.0 * n - .1))
            for n in (1, 2, 3): D['thumb_0%d_%s' % (n, l)] = D['hand_' + l] @ Quaternion(ao, (.35 if l == 'l' else -.35) * min(1, c)) @ Quaternion(e, .28 * c * n)
        M = {}; fat = {}
        for n in s.ordem:
            p = s.pai[n]; m = (M[p] @ s.rest[p].inverted() @ s.rest[n]) if p else s.rest[n].copy()
            if n in D: m = Matrix.LocRotScale(m.translation, D[n] @ s.rest[n].to_quaternion(), None)
            if n == 'pelvis':
                r = s.rest[n].translation; d = (pos['hips'] - base - Vector((0, 0, .8768))) / ESC; yaw = D['pelvis'] @ Vector((r.x, r.y, 0)); m.translation = Vector((yaw.x + d.x, yaw.y + d.y, r.z + d.z))
            M[n] = m
        # pernas por cinemática inversa: o pé fica onde o motor plantou e nunca abaixo do chão
        rf, rb, alvo = {}, {}, {}; chao = s.chao / ESC
        for l, L in (('l', 'L'), ('r', 'R')):
            p = (pos['an' + L] - base) / ESC; F = s.rest['foot_' + l].translation; ponta = D['foot_' + l] @ (s.rest['ball_' + l].translation - F); p.z = max(p.z - TORNOZELO / ESC, 0) + F.z + chao
            p.z = max(p.z, s.rest['ball_' + l].translation.z + chao - ponta.z); alvo[l] = p
        comp = {l: sum((s.rest[c + l].translation - s.rest[d + l].translation).length for c, d in (('thigh_', 'calf_'), ('calf_', 'foot_'))) for l in 'lr'}
        dz = (vivo['sobe'] if vivo else 0); dz = max(dz, .13 - M['pelvis'].translation.z); baixo = min('lr', key=lambda l: alvo[l].z); v = alvo[baixo] - M['thigh_' + baixo].translation; h2 = v.x ** 2 + v.y ** 2; mx = .993 * comp[baixo]
        if h2 < mx * mx: dz = max(-.12, min(dz, v.z + math.sqrt(mx * mx - h2)))   # perna de apoio não descola: o corpo desce
        for n in M: M[n].translation.z += dz if n != 'Root' else 0
        for l in 'lr':
            T, C, P_ = M['thigh_' + l], M['calf_' + l], M['foot_' + l]; H, J, F = T.translation.copy(), C.translation.copy(), P_.translation.copy(); a, b = (J - H).length, (F - J).length; d = alvo[l] - H; c = max(abs(a - b) + .01, min(d.length, .998 * (a + b))); d.normalize()
            fr = D['pelvis'] @ Vector((0, -1, 0)); polo = J - H; polo = polo - d * polo.dot(d) + fr * .02; polo = (polo - d * polo.dot(d)).normalized(); ca = (a * a + c * c - b * b) / (2 * a * c); J2 = H + d * (a * ca) + polo * (a * math.sqrt(max(0, 1 - ca * ca))); F2 = H + d * c
            M['thigh_' + l] = Matrix.LocRotScale(H, (J - H).rotation_difference(J2 - H) @ T.to_quaternion(), None); M['calf_' + l] = Matrix.LocRotScale(J2, (F - J).rotation_difference(F2 - J2) @ C.to_quaternion(), None)
            G = Matrix.Translation(F2 - F); M['foot_' + l] = G @ P_; M['ball_' + l] = G @ M['ball_' + l]
        br = 1 + .42 * (q['braco'] - 1)
        for n in s.ordem:
            p = s.pai[n]; loc = (M[p] @ s.rest[p].inverted() @ s.rest[n]) if p else s.rest[n]; b = loc.inverted() @ M[n]; pb = s.arm.pose.bones[n]; pb.location, pb.rotation_quaternion = b.translation, b.to_quaternion()
            if n.startswith('upperarm_'): pb.scale = (br, 1, br)
            if n.startswith('lowerarm_'): s.arm.data.bones[n].inherit_scale = 'NONE'; k = 1 + (br - 1) * .45; pb.scale = (k, 1, k)
            if n.startswith('hand_'): s.arm.data.bones[n].inherit_scale = 'NONE'
            if n in CARTUM and s.cartum: pb.scale = (CARTUM[n],) * 3
        s.arm.matrix_world = Matrix.LocRotScale(base, None, (ESC,) * 3)

# ---------- montagem ----------
def olhos_grandes(corpo, outros, olhos, k=.42, alcance=.034):
    """Incha a região dos olhos (pálpebra, globo e cílios juntos): é o que mais tira o rosto do realismo."""
    P_ = np.array([v.co for v in olhos.data.vertices]); cs = [P_[P_[:, 0] > 0], P_[P_[:, 0] < 0]]; cs = [(p.min(0) + p.max(0)) / 2 for p in cs]
    def delta(X): return sum((X - e) * (k * np.exp(-(((X - e) ** 2).sum(1) / alcance ** 2)))[:, None] for e in cs)
    for o in [corpo] + outros:
        ks = o.data.shape_keys
        if ks: t = o.shape_key_add(name='tmp', from_mix=True); X = np.array([d.co for d in t.data]); o.shape_key_remove(t)
        else: X = np.array([v.co for v in o.data.vertices])
        dx = delta(X)
        for dados in ([b.data for b in ks.key_blocks] if ks else [o.data.vertices]): a = np.empty(len(X) * 3, np.float32); dados.foreach_get('co', a); dados.foreach_set('co', (a + dx.ravel()).astype(np.float32))
        o.data.update()

def piscada(s, corpo, cilios):
    """Formas 'fechar olhos' e 'abrir boca' do MPFB; os cílios são reajustados com o olho fechado."""
    TS, HS, LS = P.servico('targetservice', 'TargetService'), P.servico('humanservice', 'HumanService'), P.servico('locationservice', 'LocationService'); d = os.path.join(LS.get_mpfb_data('targets'), 'expression', 'units', 'caucasian'); ks = corpo.data.shape_keys.key_blocks
    def carregar(nomes, forma):
        n0 = set(ks.keys())
        for n in nomes: TS.load_target(corpo, os.path.join(d, n + '.target.gz'), weight=0.0)
        novos = [k for k in corpo.data.shape_keys.key_blocks if k.name not in n0]; return novos
    fecha = carregar(('eye-left-closure', 'eye-right-closure'), 'fechar'); boca = carregar(('mouth-open',), 'boca'); sobr = carregar(('eyebrows-left-inner-up', 'eyebrows-right-inner-up'), 's')
    return {'fechar': [k.name for k in fecha], 'boca': [k.name for k in boca], 'susto': [k.name for k in sobr]}

def montar(s):
    win = bpy.context.window_manager.windows[0] if bpy.context.window_manager.windows else None
    corpo = P.criar_pessoa('game_engine', clothes=[]); arm = corpo.parent if corpo.parent and corpo.parent.type == 'ARMATURE' else next(o for o in s.collection.all_objects if o.type == 'ARMATURE')
    s.view_layers[0].update(); acha = lambda t: next((o for o in s.collection.all_objects if o.type == 'MESH' and t in o.name), None); olhos = acha('high-poly'); c = sum((olhos.matrix_world @ Vector(v) for v in olhos.bound_box), Vector()) / 8
    imgs = [n.image for g in [corpo.data.materials[0].node_tree] for t in [g] + [n.node_tree for n in g.nodes if n.type == 'GROUP'] for n in t.nodes if n.type == 'TEX_IMAGE' and n.image]; print('RES texturas', [i.name for i in imgs]); img = next(i for i in imgs if 'diffuse' in i.name.lower())
    olhos_grandes(corpo, [o for o in (olhos, acha('eyelashes')) if o], olhos)
    P.pele(corpo, c, img); normal = next(n for n in olhos.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE').image; P.olho_de_gato(olhos)
    antes = set(s.collection.all_objects); V, T, rng = P.cabeleira(s, corpo, c)
    for o in set(s.collection.all_objects) - antes: prender(o, arm, 'head', Matrix.Identity(4))
    antes = set(s.collection.all_objects); P.roupa(s, V, T, c, rng); bpy.data.objects.remove(s.objects['couro'], do_unlink=True)
    for o in s.collection.all_objects:
        if o not in antes: prender(o, arm, 'spine_03', Matrix.Identity(4))
    acha('eyebrow').hide_render = True
    HS, AS = P.servico('humanservice', 'HumanService'), P.servico('assetservice', 'AssetService'); bota = HS.add_mhclo_asset(AS.find_asset_absolute_path('shoes03/shoes03.mhclo', asset_subdir='clothes'), corpo, subdiv_levels=1)
    bota = bota or acha('shoes03'); bota.data.materials.clear(); bota.data.materials.append(tecido('bota', (.012, .008, .006), (.05, .027, .016), 30, .4, graos=420))
    g = guarda_roupa(s, corpo, arm, c); formas = piscada(s, corpo, acha('eyelashes'))
    # olho humano -> olho de gato
    nt = olhos.data.materials[0].node_tree; gato = next(n for n in nt.nodes if n.type == 'TEX_IMAGE'); hum = nt.nodes.new('ShaderNodeTexImage'); hum.image = normal; mx = nt.nodes.new('ShaderNodeMixRGB'); mx.name = 'gato'; alvo = [l.to_socket for l in gato.outputs['Color'].links]
    nt.links.new(hum.outputs[0], mx.inputs[1]); nt.links.new(gato.outputs[0], mx.inputs[2]); [nt.links.new(mx.outputs[0], a) for a in alvo]
    p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); nt.links.new(gato.outputs[0], p.inputs['Emission Color'])
    # objetos de mão
    bon = Boneco(arm); bon.cartum = True; bon.chao = .012; e, ao, at, palma = bon.dedo['r']; mao = bon.rest['hand_r'].translation; pega = mao + ao * .088 + palma * .03
    def eixo(zv, yv): z = zv.normalized(); x = yv.cross(z).normalized(); return Matrix((x, z.cross(x), z)).transposed().to_4x4()
    esp = espada(s, 'espada_mao'); prender(esp, arm, 'hand_r', Matrix.Translation(pega) @ eixo(at + ao * .45, palma))
    preto, vidro = tecido('plastico', (.008, .008, .01), (.012, .012, .015), 20, .3), tecido('conta_gotas', (.03, .16, .15), (.05, .25, .22), 20, .15); lz, nt2, pr = P.nos('led'); pr.inputs['Emission Color'].default_value = (1, .95, .85, 1); pr.inputs['Emission Strength'].default_value = 30
    led = caixa(s, 'led', (.012, .012, .004), lz); led.location = (0, .05, -.006); cel = juntar(s, 'celular', [caixa(s, 'aparelho', (.074, .15, .009), preto, .4), led]); prender(cel, arm, 'hand_r', Matrix.Translation(mao + ao * .1 + palma * .035) @ eixo(-ao, at))
    got = juntar(s, 'conta_gotas', [torno(s, 'frasco', [(0, -.035), (.016, -.035), (.016, .02), (.006, .03), (.005, .05), (0, .055)], vidro, 20)]); prender(got, arm, 'hand_r', Matrix.Translation(mao + ao * .1 + palma * .04) @ eixo(at * -1 + ao * .2, palma))
    return {'corpo': corpo, 'arm': arm, 'boneco': bon, 'formas': formas, 'olhos': olhos, 'itens': {'sword': esp, 'phone': cel, 'dropper': got}, 'costas': s.objects['espada_costas'], 'saia': s.objects['saia'], 'c': c, 'cilios': acha('eyelashes')}

def mostrar(o, v):
    for k in [o] + list(o.children_recursive): k.hide_render = not v

def aplicar(H, q, susto=0, vivo=None):
    H['boneco'].posar(q, vivo)
    for k, v in (vivo or {'saia': {}})['saia'].items(): H['saia'].data.shape_keys.key_blocks[k].value = v
    ks = H['corpo'].data.shape_keys.key_blocks
    for n in H['formas']['fechar']: ks[n].slider_max = 2; ks[n].value = 1.38 * min(1, q['lid'])
    for n in H['formas']['boca']: ks[n].value = .35 * susto
    for n in H['formas']['susto']: ks[n].value = .8 * susto
    nt = H['olhos'].data.materials[0].node_tree; nt.nodes['gato'].inputs[0].default_value = min(1, q['olho']); next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'].default_value = .55 * min(1, q['olho'])
    for k, o in H['itens'].items(): mostrar(o, q['item'] == k)
    mostrar(H['costas'], q['item'] != 'sword')
