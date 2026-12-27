"""Ferramentas de modelagem: cada Grupo acumula geometria e vira UM objeto no fim."""
import bpy, bmesh, math
from mathutils import Vector as V, Matrix as M, Euler
from mathutils.bvhtree import BVHTree
from mathutils.geometry import interpolate_bezier

MATS = {}
def mat(nome, cor, metal=0., rug=.5, emite=0., vidro=0., alfa=1., escovado=False):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); I = b.inputs
    c = (*cor, 1); I['Base Color'].default_value = c; I['Metallic'].default_value = metal; I['Roughness'].default_value = rug
    if emite: I['Emission Color'].default_value = c; I['Emission Strength'].default_value = emite
    if vidro: I['Transmission Weight'].default_value = vidro; I['IOR'].default_value = 1.05
    I['Alpha'].default_value = alfa; m.diffuse_color = (*cor, alfa); m.metallic = metal; m.roughness = rug
    if escovado:   # aço escovado: ruído bem esticado mexendo só na rugosidade
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); no = nt.nodes.new('ShaderNodeTexNoise'); mr = nt.nodes.new('ShaderNodeMapRange')
        mp.inputs['Scale'].default_value = (3, 260, 260); no.inputs['Scale'].default_value = 1.5
        mr.inputs['To Min'].default_value = rug - .06; mr.inputs['To Max'].default_value = rug + .08
        nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector'])
        nt.links.new(no.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], I['Roughness'])
    MATS[nome] = m; return m

class Grupo:
    todos = {}
    def __init__(s, nome, pai=None, origem=(0, 0, 0)):
        s.nome, s.pai, s.o = nome, pai, V(origem); s.v, s.f, s.m, s.mats = [], [], [], []; Grupo.todos[nome] = s
    def add(s, vs, fs, m, T=None):
        n = len(s.v); s.v += [(T @ V(p)) if T else V(p) for p in vs]
        if m not in s.mats: s.mats.append(m)
        k = s.mats.index(m); s.f += [[i + n for i in f] for f in fs]; s.m += [k] * len(fs)
    def add_me(s, me, ms, T=None):
        """malha pronta; ms = lista de nomes de material por slot"""
        n = len(s.v); s.v += [(T @ v.co) if T else v.co.copy() for v in me.vertices]
        for m in ms:
            if m not in s.mats: s.mats.append(m)
        for p in me.polygons:
            s.f.append([i + n for i in p.vertices]); s.m.append(s.mats.index(ms[min(p.material_index, len(ms) - 1)]))
    def add_bm(s, bm, m, T=None):
        me = bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); s.add_me(me, [m], T); bpy.data.meshes.remove(me)
    def fim(s, col):
        me = bpy.data.meshes.new(s.nome); me.from_pydata([v - s.o for v in s.v], [], s.f)
        for m in s.mats: me.materials.append(MATS[m])
        me.polygons.foreach_set('material_index', s.m); me.polygons.foreach_set('use_smooth', [True] * len(s.f)); me.validate(); me.update()
        me.set_sharp_from_angle(angle=math.radians(32))
        ob = bpy.data.objects.new(s.nome, me); col.objects.link(ob); ob.location = s.o
        if s.pai: ob.parent = s.pai; ob.location = s.o - V(s.pai['repouso_v'][:])
        return ob

    # ---------- primitivas
    def caixa(s, c, t, m, rot=(0, 0, 0), b=.006, seg=2, T=None):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=V(t), verts=bm.verts)
        b = min(b, min(t) * .45)
        if b > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, affect='EDGES', profile=.5)
        L = M.Translation(V(c)) @ Euler(rot).to_matrix().to_4x4(); s.add_bm(bm, m, T @ L if T else L)
    def cil(s, a, b, r, m, r2=None, n=20, T=None, cap=True):
        a, b = V(a), V(b); d = b - a; r2 = r if r2 is None else r2; q = d.to_track_quat('Z', 'Y').to_matrix(); vs = []; h = d.length
        for z, R in ((0, r), (h, r2)):
            vs += [a + q @ V((math.cos(2 * math.pi * i / n) * R, math.sin(2 * math.pi * i / n) * R, z)) for i in range(n)]
        fs = [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
        if cap: fs += [list(range(n))[::-1], list(range(n, 2 * n))]
        s.add(vs, fs, m, T)
    def torno(s, perfil, c, eixo, m, n=48, T=None):
        """perfil = [(raio, altura)] girado em volta do eixo"""
        q = V(eixo).to_track_quat('Z', 'Y').to_matrix(); c = V(c); vs = []; k = len(perfil)
        for i in range(n):
            a = 2 * math.pi * i / n; vs += [c + q @ V((math.cos(a) * r, math.sin(a) * r, h)) for r, h in perfil]
        fs = [[i * k + j, ((i + 1) % n) * k + j, ((i + 1) % n) * k + j + 1, i * k + j + 1] for i in range(n) for j in range(k - 1)]
        s.add(vs, fs, m, T)
    def tubo(s, pts, r, m, n=10, sub=8, fechado=False, T=None, suave=True):
        P = curva(pts, sub, fechado) if suave else [V(p) for p in pts]; s.varre(P, [(math.cos(2 * math.pi * i / n) * r, math.sin(2 * math.pi * i / n) * r) for i in range(n)], m, fechado, T)
    def mangueira(s, pts, r, m, passo=.012, T=None):
        """tubo corrugado"""
        P = curva(pts, 40); L = [0]
        for a, b in zip(P, P[1:]): L.append(L[-1] + (b - a).length)
        k = max(4, int(L[-1] / passo) * 2); Q = []; j = 0
        for i in range(k + 1):
            d = L[-1] * i / k
            while j < len(L) - 2 and L[j + 1] < d: j += 1
            Q.append(P[j].lerp(P[j + 1], (d - L[j]) / max(1e-9, L[j + 1] - L[j])))
        s.varre(Q, [(math.cos(2 * math.pi * i / 12) * r, math.sin(2 * math.pi * i / 12) * r) for i in range(12)], m, False, T, esc=[1 if i % 2 else .8 for i in range(k + 1)])
    def varre(s, P, perfil, m, fechado=False, T=None, esc=None, cima=None):
        n = len(perfil); vs = []; up = None
        for i, p in enumerate(P):
            a = P[i - 1] if i or fechado else p; b = P[(i + 1) % len(P)] if i < len(P) - 1 or fechado else p
            t = (b - a).normalized()
            if cima: up = V(cima)
            elif up is None: up = V((0, 0, 1)) if abs(t.z) < .9 else V((1, 0, 0))
            lat = t.cross(up).normalized(); u2 = lat.cross(t).normalized(); up = u2 if not cima else up; e = esc[i] if esc else 1
            vs += [p + lat * x * e + u2 * y * e for x, y in perfil]
        k = len(P); fs = [[i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + (j + 1) % n, ((i + 1) % k) * n + j] for i in range(k if fechado else k - 1) for j in range(n)]
        if not fechado: fs += [list(range(n))[::-1], [(k - 1) * n + j for j in range(n)]]
        s.add(vs, fs, m, T)
    def prisma(s, pts, y0, y1, m, b=.004, T=None):
        """polígono em (x, z) puxado de y0 até y1"""
        bm = bmesh.new(); a = [bm.verts.new((x, y0, z)) for x, z in pts]; c = [bm.verts.new((x, y1, z)) for x, z in pts]; n = len(pts)
        bm.faces.new(a); bm.faces.new(c[::-1])
        for i in range(n): bm.faces.new((a[i], c[i], c[(i + 1) % n], a[(i + 1) % n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=2, affect='EDGES')
        s.add_bm(bm, m, T)
    def texto(s, t, tam, m, T, prof=.0008, alinha='CENTER', esp=1.):
        cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.size = tam; cu.extrude = prof; cu.align_x = alinha; cu.align_y = 'CENTER'; cu.resolution_u = 2; cu.space_character = esp
        ob = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(ob); dg = bpy.context.evaluated_depsgraph_get()
        s.add_me(bpy.data.meshes.new_from_object(ob.evaluated_get(dg)), [m], T); bpy.data.objects.remove(ob)
    def rebites(s, pts, eixo, m, r=.006, T=None):
        for p in pts: s.cil(p, V(p) + V(eixo).normalized() * r * .7, r, m, r * .6, n=8, T=T)

def curva(pts, sub=8, fechado=False):
    """Catmull-Rom centrípeta simples"""
    P = [V(p) for p in pts]; n = len(P); R = []
    if n < 3 and not fechado: return P
    for i in range(n if fechado else n - 1):
        g = (lambda k: P[k % n]) if fechado else (lambda k: P[max(0, min(n - 1, k))])
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); h = (c - b).length
        t1 = (c - a).normalized() * h if (c - a).length else c - b; t2 = (d - b).normalized() * h if (d - b).length else c - b
        for k in range(sub):
            t = k / sub; R.append(b * (2*t**3 - 3*t*t + 1) + t1 * (t**3 - 2*t*t + t) + c * (3*t*t - 2*t**3) + t2 * (t**3 - t*t))
    if not fechado: R.append(P[-1])
    return R

def quadro(o, x, y):
    """matriz com eixos x, y no plano e z saindo dele"""
    x, y = V(x).normalized(), V(y); z = x.cross(y).normalized(); y = z.cross(x)
    return M.Translation(V(o)) @ M((x, y, z)).transposed().to_4x4()

def aplica(ob):
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); return me
def temp(me):
    ob = bpy.data.objects.new('tmp', me); bpy.context.scene.collection.objects.link(ob); return ob
