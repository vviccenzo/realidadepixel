"""Casca do carro: gaiola de 13 estações x 8 linhas, alisada (subsurf) e recortada em painéis. Frente = +X, esquerda = +Y, metros."""
from base import *

#        0 fundo          1 soleira        2 lateral baixa  3 vinco          4 ombro          5 borda do teto  6 faixa do teto   7 centro
EST = [
 [(2.02,.66,.24),(2.02,.76,.25),(2.02,.835,.35),(2.02,.855,.50),(2.02,.835,.605),(2.05,.60,.625),(2.09,.25,.64),(2.10,0,.643)],
 [(1.68,.70,.18),(1.68,.80,.20),(1.68,.885,.35),(1.68,.91,.565),(1.68,.88,.665),(1.68,.61,.69),(1.70,.25,.708),(1.70,0,.712)],
 [(1.25,.72,.17),(1.25,.82,.19),(1.25,.895,.35),(1.25,.925,.585),(1.25,.89,.715),(1.25,.63,.745),(1.26,.25,.763),(1.26,0,.768)],
 [(.88,.72,.17),(.88,.82,.19),(.88,.895,.35),(.88,.93,.60),(.88,.895,.74),(.90,.66,.775),(.94,.26,.80),(.95,0,.805)],
 [(.62,.72,.17),(.62,.82,.19),(.62,.895,.35),(.62,.93,.605),(.62,.895,.75),(.68,.70,.79),(.77,.27,.82),(.78,0,.825)],
 [(.33,.72,.17),(.33,.82,.19),(.33,.895,.35),(.33,.93,.61),(.31,.895,.76),(.31,.645,.955),(.37,.255,.99),(.38,0,.995)],
 [(.04,.72,.17),(.04,.82,.19),(.04,.895,.35),(.04,.93,.615),(0,.895,.77),(-.06,.585,1.085),(-.02,.24,1.12),(-.01,0,1.125)],
 [(-.22,.72,.17),(-.22,.82,.19),(-.22,.895,.35),(-.23,.93,.62),(-.28,.895,.78),(-.34,.575,1.105),(-.34,.235,1.14),(-.34,0,1.145)],
 [(-.45,.72,.17),(-.45,.82,.19),(-.47,.895,.35),(-.50,.93,.625),(-.55,.895,.79),(-.64,.575,1.095),(-.64,.23,1.13),(-.64,0,1.135)],
 [(-.76,.72,.17),(-.76,.82,.19),(-.77,.90,.35),(-.80,.93,.635),(-.84,.90,.81),(-.90,.585,1.055),(-.90,.24,1.085),(-.90,0,1.09)],
 [(-1.16,.72,.17),(-1.16,.82,.19),(-1.16,.90,.35),(-1.16,.93,.645),(-1.18,.90,.825),(-1.24,.62,.985),(-1.24,.25,1.01),(-1.24,0,1.015)],
 [(-1.60,.70,.20),(-1.60,.80,.22),(-1.60,.885,.36),(-1.60,.915,.65),(-1.60,.885,.83),(-1.62,.655,.905),(-1.62,.26,.92),(-1.62,0,.925)],
 [(-2.03,.66,.26),(-2.03,.76,.27),(-2.03,.845,.38),(-2.03,.875,.645),(-2.00,.85,.815),(-1.99,.66,.835),(-1.99,.26,.845),(-1.99,0,.85)]]
R_FR, R_TR, X_FR, X_TR, Z_FR, Z_TR = .372, .392, 1.25, -1.16, .32, .33   # caixas de roda
HY, HZ = .225, 1.128    # dobradiça da porta asa de gaivota
REG = ['lateral', 'capo', 'parabrisa', 'porta_E', 'porta_D', 'vidro_E', 'vidro_D', 'teto', 'traseira', 'saia', 'saiaP_E', 'saiaP_D', 'nada']

def regiao(i, j):
    esq = j < 7; j = j if esq else 13 - j; L = 'E' if esq else 'D'
    if j == 0: return 'nada' if 4 <= i < 8 else 'saia'
    if 4 <= i < 8:
        if j == 1: return 'saiaP_' + L
        if j in (2, 3): return 'porta_' + L
        if j == 4: return 'vidro_' + L
        if i < 6: return 'parabrisa'
        return 'porta_' + L if j == 5 else 'teto'
    if j == 1: return 'saia'
    if i < 4: return 'capo' if j >= 5 else 'lateral'
    if j < 5: return 'traseira'
    return 'traseira' if i == 8 else 'nada'

def casca():
    vs = []; fs = []; mi = []
    for e in EST: vs += list(e) + [(x, -y, z) for x, y, z in e[6::-1]]
    W = 15
    for i in range(12):
        for j in range(14): fs.append([i*W+j, i*W+j+1, (i+1)*W+j+1, (i+1)*W+j]); mi.append(REG.index(regiao(i, j)))
    me = bpy.data.meshes.new('casca'); me.from_pydata(vs, [], fs); me.polygons.foreach_set('material_index', mi)
    for _ in REG: me.materials.append(None)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum(f.normal.z for f in bm.faces if f.calc_center_median().z > 1) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    cr = bm.edges.layers.float.new('crease_edge'); bm.verts.ensure_lookup_table()
    for e in bm.edges:
        a, b = sorted(v.index for v in e.verts); ia, ja, ib, jb = a // W, a % W, b // W, b % W
        if ja == jb:      # aresta ao longo do carro
            j = min(ja, 14 - ja); e[cr] = {1: .7, 2: .6, 3: .95, 4: .8, 5: .85, 6: .15}.get(j, 0)
        else:
            j = min(ja, jb, 14 - ja, 14 - jb)
            if ia == 4 and j >= 5: e[cr] = 1
            if ia in (6, 8) and j >= 4: e[cr] = .75
            if ia in (4, 8) and j < 4: e[cr] = .4
        if len(e.link_faces) == 1: e[cr] = .9
    bm.to_mesh(me); bm.free(); ob = temp(me); md = ob.modifiers.new('s', 'SUBSURF'); md.levels = 3
    r = aplica(ob); bpy.data.objects.remove(ob); return r

def pega(me, nomes, folga=.0028):
    ids = [REG.index(n) for n in nomes]; bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.material_index not in ids], context='FACES')
    if folga:
        r = bmesh.ops.inset_region(bm, faces=bm.faces[:], thickness=folga, use_boundary=True, use_even_offset=True); bmesh.ops.delete(bm, geom=r['faces'], context='FACES')
    for f in bm.faces: f.material_index = 0
    return bm

def painel(g, bm, m, dentro='preto', esp=.03, cortes=()):
    me = bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free(); me.materials.clear(); me.materials.append(None); me.materials.append(None)
    ob = temp(me); s = ob.modifiers.new('s', 'SOLIDIFY'); s.thickness = esp; s.offset = -1; s.material_offset = 1; s.use_even_offset = False
    for c in cortes:
        b = ob.modifiers.new('b', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = c; b.solver = 'EXACT'
    g.add_me(aplica(ob), [m, dentro]); bpy.data.objects.remove(ob)

def cortador(pts, y0, y1):
    bm = bmesh.new(); n = len(pts); a = [bm.verts.new((x, y0, z)) for x, z in pts]; c = [bm.verts.new((x, y1, z)) for x, z in pts]
    bm.faces.new(a); bm.faces.new(c)
    for i in range(n): bm.faces.new((a[i], c[i], c[(i+1) % n], a[(i+1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); me.materials.append(None); return temp(me)

JAN = [(-.80, .995), (-.735, .985), (-.70, .855), (-.715, .835), (-1.40, .862), (-1.43, .878), (-1.40, .90)]   # janela lateral de trás

def monta(car, pE, pD):
    me = casca(); bv = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices for p in me.polygons])
    circ = lambda x, z, r: [(x + math.cos(a * math.pi / 32) * r, z + math.sin(a * math.pi / 32) * r) for a in range(64)]
    cor = []
    for s in (1, -1):
        cor += [cortador(circ(X_FR, Z_FR, R_FR), s*.44, s*1.2), cortador(circ(X_TR, Z_TR, R_TR), s*.44, s*1.2), cortador(JAN, s*.3, s*1.2)]
    painel(car, pega(me, ['lateral']), 'aco', cortes=cor); painel(car, pega(me, ['capo']), 'aco')
    painel(car, pega(me, ['traseira']), 'aco', cortes=cor); painel(car, pega(me, ['teto']), 'aco')
    painel(car, pega(me, ['saia'], 0), 'plastico', cortes=cor)
    # forro escuro atrás das frestas
    for r in (['lateral', 'capo'],):
        bm = pega(me, r, 0);
        for v in bm.verts: v.co -= v.normal * .032
        painel(car, bm, 'preto', esp=.006, cortes=cor)
    # para-brisa: moldura preta + vidro
    def vidro(g, reg, m, borda, mb):
        bm = pega(me, [reg]); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); r = bmesh.ops.inset_region(bm, faces=bm.faces[:], thickness=borda, use_boundary=True, use_even_offset=True); anel = set(r['faces'])
        b2 = bm.copy(); b2.faces.ensure_lookup_table(); idx = {f.index for f in anel}; bm.faces.index_update()
        idx = {f.index for f in anel}; b2.faces.index_update()
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index not in idx], context='FACES'); bmesh.ops.delete(b2, geom=[f for f in b2.faces if f.index in idx], context='FACES')
        painel(g, bm, mb, esp=.022)
        for v in b2.verts: v.co -= v.normal * .006
        g.add_bm(b2, m)
    vidro(car, 'parabrisa', 'vidro', .022, 'preto')
    for g, L in ((pE, 'E'), (pD, 'D')):
        painel(g, pega(me, ['porta_' + L]), 'aco', dentro='forro', esp=.045); painel(g, pega(me, ['saiaP_' + L]), 'plastico', esp=.045)
        vidro(g, 'vidro_' + L, 'vidro', .026, 'aco')
    for c in cor: bpy.data.objects.remove(c)
    def lado(x, z, s=1, fora=0.):
        """ponto da lataria visto de lado em (x, z)"""
        h = bv.ray_cast(V((x, s * 3, z)), V((0, -s, 0)))
        return (h[0] + h[1] * fora * (1 if h[1].y * s > 0 else -1)) if h[0] else V((x, s * .85, z))
    return lado
