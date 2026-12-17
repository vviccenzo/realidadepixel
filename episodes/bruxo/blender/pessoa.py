# Bruxo realista feito com o MPFB (extensão do Blender) + pacote "makehuman_system_assets" (CC0).
# Uso: s = montar_rosto(). Recria só a cena "bruxo_rosto".
import bpy, math, importlib
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

CENA = 'bruxo_rosto'
ROSTO = {   # ajustes de rosto do MPFB (0 a 1): adulto marcado, maxilar forte, nariz com calombo
    'head-rectangular': .55, 'head-fat-decr': .2, 'forehead-temple-decr': .25,
    'chin-width-incr': .4, 'chin-prominent-incr': .35, 'chin-height-incr': .2, 'chin-bones-incr': .5, 'chin-cleft-incr': .25,
    'l-cheek-bones-incr': .6, 'r-cheek-bones-incr': .6, 'l-cheek-volume-decr': .3, 'r-cheek-volume-decr': .3,
    'nose-hump-incr': .5, 'nose-scale-vert-incr': .25, 'nose-width1-incr': .2, 'nose-point-width-decr': .2, 'nose-trans-in': .08,
    'eyebrows-trans-down': .45, 'eyebrows-trans-forward': .4, 'eyebrows-angle-down': .2,
    'l-eye-height2-incr': .25, 'r-eye-height2-incr': .25, 'l-eye-scale-incr': .8, 'r-eye-scale-incr': .8,
    'mouth-lowerlip-middle-up': .4, 'mouth-upperlip-middle-down': .12, 'mouth-angles-down': .2, 'head-scale-vert-decr': .2, 'neck-scale-horiz-incr': .3,
}

def servico(nome, classe):
    if not any(a.module.endswith('.mpfb') for a in bpy.context.preferences.addons): bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
    raiz = next(a.module for a in bpy.context.preferences.addons if a.module.endswith('.mpfb'))
    return getattr(importlib.import_module(f'{raiz}.services.{nome}'), classe)

def criar_pessoa(rig='default', rosto=None, nome='bruxo', **extra):
    HS = servico('humanservice', 'HumanService'); info = HS._create_default_human_info_dict()
    info['phenotype'].update(gender=1.0, age=.62, muscle=.78, weight=.45, height=.6, proportions=.75)
    info['phenotype']['race'] = {'caucasian': 1.0, 'african': 0.0, 'asian': 0.0}
    info.update(name=nome, rig=rig, eyes='high-poly/high-poly.mhclo', eyebrows='eyebrow001/eyebrow001.mhclo', eyelashes='eyelashes02/eyelashes02.mhclo',
                teeth='teeth_base/teeth_base.mhclo', tongue='tongue01/tongue01.mhclo', skin_mhmat='young_caucasian_male/young_caucasian_male.mhmat',
                skin_material_type='ENHANCED_SSS', eyes_material_type='MAKESKIN', targets=[{'target': k, 'value': v} for k, v in (ROSTO if rosto is None else rosto).items()]); info['phenotype'].update(extra.pop('fenotipo', {})); info.update(extra)
    cfg = HS.get_default_deserialization_settings(); cfg['subdiv_levels'] = 2
    return HS.deserialize_from_dict(info, cfg)

# ---- materiais ----
def nos(nome):
    m = bpy.data.materials.get(CENA + '|' + nome) or bpy.data.materials.new(CENA + '|' + nome); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    p = nt.nodes.new('ShaderNodeBsdfPrincipled'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(p.outputs[0], o.inputs[0]); return m, nt, p

def ruido(nt, escala, detalhe=6):
    co = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = detalhe
    nt.links.new(co.outputs['Object'], n.inputs['Vector']); return n.outputs[0]

def relevo(nt, altura, dist, forca=1, antes=None):
    b = nt.nodes.new('ShaderNodeBump'); b.inputs['Distance'].default_value = dist; b.inputs['Strength'].default_value = forca; nt.links.new(altura, b.inputs['Height'])
    if antes: nt.links.new(antes, b.inputs['Normal'])
    return b.outputs[0]

CICATRIZ = ((.046, -.022), (.051, -.045), (.049, -.068), (.056, -.092))   # (x, z) a partir do meio dos olhos: bochecha, longe do olho
def dist_cicatriz(Q):
    d = np.full(len(Q), 1.0)
    for (x0, z0), (x1, z1) in zip(CICATRIZ, CICATRIZ[1:]):
        a, b = np.array([x0, z0]), np.array([x1, z1]) - np.array([x0, z0]); q = Q[:, [0, 2]] - a; t = np.clip(q @ b / (b @ b), 0, 1); d = np.minimum(d, np.linalg.norm(q - t[:, None] * b, axis=1))
    return np.where(Q[:, 1] < .09, d, 1)

def pele(corpo, c, imagem):
    m, nt, p = nos('pele'); L = nt.links.new
    me = corpo.data
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = imagem
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = .92; hs.inputs['Value'].default_value = .78; L(im.outputs[0], hs.inputs['Color'])
    # cicatriz: distância até a linha, calculada nos nós para ficar nítida
    co = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); L(co.outputs['Object'], sep.inputs[0])
    def mat(op, a, b=0.0, k=0.0):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b, k)):
            if hasattr(v, 'links'): L(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    tremor = mat('MULTIPLY', mat('SUBTRACT', ruido(nt, 140), .5), .006); x = mat('ADD', mat('SUBTRACT', sep.outputs[0], c[0]), tremor); z = mat('SUBTRACT', sep.outputs[2], c[2]); d = None
    for (x0, z0), (x1, z1) in zip(CICATRIZ, CICATRIZ[1:]):
        bx, bz = x1 - x0, z1 - z0; qx, qz = mat('SUBTRACT', x, x0), mat('SUBTRACT', z, z0)
        t = mat('DIVIDE', mat('ADD', mat('MULTIPLY', qx, bx), mat('MULTIPLY', qz, bz)), bx * bx + bz * bz); t = mat('MINIMUM', mat('MAXIMUM', t, 0.0), 1.0)
        ex, ez = mat('SUBTRACT', qx, mat('MULTIPLY', t, bx)), mat('SUBTRACT', qz, mat('MULTIPLY', t, bz)); dd = mat('SQRT', mat('ADD', mat('MULTIPLY', ex, ex), mat('MULTIPLY', ez, ez))); d = dd if d is None else mat('MINIMUM', d, dd)
    k = mat('MULTIPLY', mat('MAXIMUM', mat('SUBTRACT', 1.0, mat('DIVIDE', d, .0019)), 0.0), mat('LESS_THAN', sep.outputs[1], c[1] + .09))
    mx = nt.nodes.new('ShaderNodeMixRGB'); L(mat('MINIMUM', mat('MULTIPLY', k, 1.1), .6), mx.inputs[0]); liso = nt.nodes.new('ShaderNodeMixRGB'); liso.inputs[0].default_value = .5; L(hs.outputs[0], liso.inputs[1]); liso.inputs[2].default_value = (.56, .3, .2, 1); L(liso.outputs[0], mx.inputs[1]); mx.inputs[2].default_value = (.62, .3, .25, 1); L(mx.outputs[0], p.inputs['Base Color'])
    bw = nt.nodes.new('ShaderNodeRGBToBW'); L(im.outputs[0], bw.inputs[0])
    n = relevo(nt, bw.outputs[0], .0005, .4); n = relevo(nt, mat('MULTIPLY', k, -1.0), .0006, .8, n); L(n, p.inputs['Normal'])
    r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value, r.inputs[4].default_value = .36, .62; L(ruido(nt, 60), r.inputs[0]); L(r.outputs[0], p.inputs['Roughness'])
    p.inputs['Subsurface Weight'].default_value = .18; p.inputs['Subsurface Scale'].default_value = .006; p.inputs['Subsurface Radius'].default_value = (1, .35, .2); p.inputs['Specular IOR Level'].default_value = .42
    me.materials.clear(); me.materials.append(m)

def olho_de_gato(olhos):
    """Copia a textura CC0 do olho: íris âmbar e pupila vertical."""
    m = olhos.data.materials[0]; nt = m.node_tree; no = next(n for n in nt.nodes if n.type == 'TEX_IMAGE'); src = no.image; w, h = src.size
    a = np.empty(w * h * 4, np.float32); src.pixels.foreach_get(a); a = a.reshape(h, w, 4); o = a.copy(); e = w / 800
    for cx, cy in ((566, 237), (233, 565)):
        cx, cy, R = cx * e, h - cy * e, 95 * e; yy, xx = np.mgrid[0:h, 0:w]; dx, dy = xx - cx, yy - cy; r = np.hypot(dx, dy); dentro = r < R
        rr = 33 * e + r / R * (R - 33 * e); sx = np.clip(cx + dx / np.maximum(r, 1) * rr, 0, w - 1).astype(int); sy = np.clip(cy + dy / np.maximum(r, 1) * rr, 0, h - 1).astype(int)
        l = np.clip(a[sy, sx, :3].max(2) * 1.9, 0, 1)[..., None]; amb = np.array([.16, .06, .008]) * (1 - l) + np.array([.9, .58, .16]) * l
        fenda = np.clip(((np.abs(dx) / (15 * e)) ** 1.6 + (np.abs(dy) / (70 * e)) ** 2 - .85) / .3, 0, 1)[..., None]; borda = np.clip((R - r) / (7 * e), 0, 1)[..., None]
        o[..., :3] = np.where(dentro[..., None], amb * fenda * borda + o[..., :3] * (1 - borda) * .5, o[..., :3])
    im = bpy.data.images.get(CENA + '_olho'); 
    if im: bpy.data.images.remove(im)
    im = bpy.data.images.new(CENA + '_olho', w, h, alpha=True); im.pixels.foreach_set(o.ravel()); im.update(); im.pack(); no.image = im
    p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = .06; p.inputs['Specular IOR Level'].default_value = .6

# ---- pelos: curvas de cabelo do Blender, penteadas por código ----
def superficie(corpo, sub=2):
    mod = next(x for x in corpo.modifiers if x.type == 'SUBSURF'); antes = mod.levels; mod.levels = sub
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); ev = corpo.evaluated_get(dg); me = ev.to_mesh(); me.calc_loop_triangles()
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); T = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3)
    ev.to_mesh_clear(); mod.levels = antes; return V, T

def raizes(V, T, filtro, n, rng):
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ok = filtro((a + b + c) / 3); a, b, c = a[ok], b[ok], c[ok]
    nn = np.cross(b - a, c - a); ar = np.linalg.norm(nn, axis=1); k = rng.choice(len(a), n, p=ar / ar.sum()); u, v = rng.random((2, n, 1)); t = (u + v) > 1; u = np.where(t, 1 - u, u); v = np.where(t, 1 - v, v)
    return a[k] + (b[k] - a[k]) * u + (c[k] - a[k]) * v, nn[k] / np.maximum(ar[k][:, None], 1e-12)

def pelos(s, nome, P, N, fluxo, comp, raio, mat, rng, sobe=.35, bagunca=.25, mecha=.012, bvh=None, K=7):
    """fluxo(P) dá a direção do penteado; mechas vizinhas dividem o mesmo desvio."""
    n = len(P); F = fluxo(P); F = F - N * (F * N).sum(1, keepdims=True); F /= np.maximum(np.linalg.norm(F, axis=1, keepdims=True), 1e-9)
    cel = np.floor(P / mecha + rng.normal(0, .18, P.shape)).astype(np.int64); h = (cel @ np.array([73856093, 19349663, 83492791])) % 4096
    tab = rng.normal(size=(4096, 3)); cmp = rng.uniform(.72, 1.15, 4096); D = F + tab[h] * bagunca + rng.normal(size=(n, 3)) * bagunca * .3
    L = (comp(P) if callable(comp) else np.full(n, comp)) * cmp[h] * rng.uniform(.75, 1.1, n); pts = [P - N * .0008]; dirn = N * sobe + D * .55
    onda = tab[h][:, [1, 2, 0]] * .3
    for k in range(1, K):
        u = k / (K - 1); dirn = dirn + D * .35 + onda * math.sin(u * 5) * .3 + np.array([0, 0, -.1 * u]); dirn /= np.linalg.norm(dirn, axis=1, keepdims=True); q = pts[-1] + dirn * (L / (K - 1))[:, None]
        if bvh:
            for i in range(n):   # não atravessa a pele
                hit, nor, _, dist = bvh.find_nearest(q[i]); fora = (Vector(q[i]) - hit).dot(nor); alvo = .0012 + .004 * u * sobe
                if fora < alvo: q[i] += np.array(nor) * (alvo - fora)
        pts.append(q)
    pos = np.stack(pts, 1).reshape(-1, 3).astype(np.float32); hc = bpy.data.hair_curves.new(CENA + '_' + nome); hc.add_curves([K] * n)
    (hc.attributes.get('position') or hc.attributes.new('position', 'FLOAT_VECTOR', 'POINT')).data.foreach_set('vector', pos.ravel())
    rd = np.tile(raio * np.array([1, 1, .95, .9, .75, .5, .15])[:K], n).astype(np.float32); (hc.attributes.get('radius') or hc.attributes.new('radius', 'FLOAT', 'POINT')).data.foreach_set('value', rd)
    hc.materials.append(mat); o = bpy.data.objects.new(nome, hc); s.collection.objects.link(o); return o

def cor_pelo(nome, c1, c2):
    m, nt, p = nos(nome); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = c1 + (1,), c2 + (1,)
    i = nt.nodes.new('ShaderNodeHairInfo'); nt.links.new(i.outputs['Random'], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .42; p.inputs['Specular IOR Level'].default_value = .35; return m

def cabeleira(s, corpo, c):
    rng = np.random.default_rng(11); V, T = superficie(corpo); C = np.array(c); bvh = BVHTree.FromPolygons(V.tolist(), T.tolist())
    orelha = lambda Q: (np.abs(Q[:, 0]) > .0775) & (Q[:, 2] > -.06) & (Q[:, 2] < .034) & (Q[:, 1] > .05) & (Q[:, 1] < .135)
    linha = lambda Q: np.interp(Q[:, 1], [-.03, .0, .03, .055, .075, .11, .14, .18], [.066, .066, .05, .012, .012, -.005, -.05, -.07]) + .004 * np.sin(Q[:, 0] * 260) + .003 * np.sin(Q[:, 0] * 610 + 1)
    def couro(X): Q = X - C; return (Q[:, 2] > linha(Q)) & ~orelha(Q) & (Q[:, 2] < .3) & (Q[:, 2] > -.08)
    P, N = raizes(V, T, couro, 15000, rng)
    def pent(X): Q = X - C; lado = np.tanh((Q[:, 0] + .03) / .03); topo = np.clip((Q[:, 2] - .03) / .03, 0, 1) * (Q[:, 1] < .12); return np.stack([lado * (.4 - .28 * topo), .8 + .3 * topo, -.9 * (1 - topo)], 1)
    def comp(X): Q = X - C; return np.interp(Q[:, 2], [-.07, 0, .05, .09], [.012, .02, .04, .075])
    cab = cor_pelo('cabelo', (.075, .042, .02), (.24, .15, .075)); bar = cor_pelo('barba', (.06, .03, .014), (.22, .115, .05))
    pelos(s, 'cabelo', P, N, pent, comp, .00024, cab, rng, sobe=.6, bagunca=.16, mecha=.022, bvh=bvh)
    def barba(X):
        Q = X - C; ax = np.abs(Q[:, 0]); teto = np.interp(ax, [0, .012, .026, .036, .05, .062, .075], [-.058, -.057, -.064, -.066, -.055, -.03, .012]); labio = (ax / .031) ** 2 + ((Q[:, 2] + .0775) / .0115) ** 2 < 1
        return (Q[:, 2] < teto + .002 * np.sin(Q[:, 0] * 500)) & (Q[:, 2] > -.15) & (Q[:, 1] < np.interp(Q[:, 2], [-.15, -.1, -.03, .015], [.05, .075, .078, .07])) & (Q[:, 1] > -.06) & ~labio & ~orelha(Q) & (dist_cicatriz(Q) > .0016)
    P, N = raizes(V, T, barba, 15000, rng); ext = P[:, 1] - C[1] < .09; P, N = P[ext], N[ext]
    pelos(s, 'barba', P, N, lambda X: np.stack([np.sign(X[:, 0] - C[0]) * .25, np.full(len(X), .05), np.full(len(X), -1.0)], 1), lambda X: np.interp(X[:, 2] - C[2], [-.13, -.1, -.06, 0], [.02, .022, .011, .007]), .00018, bar, rng, sobe=.45, bagunca=.2, mecha=.011, bvh=bvh)
    def sobr(X): Q = X - C; ax = np.abs(Q[:, 0]); meio = np.interp(ax, [.012, .035, .054], [.0165, .0235, .017]); return (ax > .011) & (ax < .055) & (np.abs(Q[:, 2] - meio) < np.interp(ax, [.011, .03, .055], [.0066, .006, .0026])) & (Q[:, 1] < .03)
    P, N = raizes(V, T, sobr, 700, rng); pelos(s, 'sobrancelha', P, N, lambda X: np.stack([np.sign(X[:, 0] - C[0]), np.full(len(X), .2), np.full(len(X), .25)], 1), .011, .00016, bar, rng, sobe=.25, bagunca=.2, mecha=.003, bvh=bvh)
    return V, T, rng

# ---- roupa ----
def roupa(s, V, T, c, rng):
    C = np.array(c); Q = V - C; f = T[(Q[T][:, :, 2] < -.165).all(1) & (Q[T][:, :, 2] > -.62).all(1)]; us, inv = np.unique(f, return_inverse=True)
    me = bpy.data.meshes.new(CENA + '_couro'); me.from_pydata(V[us].tolist(), [], inv.reshape(-1, 3).tolist()); me.update(); o = bpy.data.objects.new('couro', me); s.collection.objects.link(o)
    me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); sm = o.modifiers.new('a', 'SMOOTH'); sm.iterations = 12; sm.factor = .5
    d = o.modifiers.new('folga', 'DISPLACE'); d.strength = .014; d.mid_level = 0
    t = bpy.data.textures.get(CENA + '_dobras') or bpy.data.textures.new(CENA + '_dobras', 'CLOUDS'); t.noise_scale = .07; d = o.modifiers.new('dobras', 'DISPLACE'); d.texture = t; d.strength = .016
    m, nt, p = nos('couro'); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (.016, .009, .006, 1), (.075, .038, .02, 1); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .7
    nt.links.new(ruido(nt, 22, 9), r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .48
    v = nt.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 420; co = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'], v.inputs['Vector']); n = relevo(nt, v.outputs[0], .0008, .6); nt.links.new(relevo(nt, ruido(nt, 35, 8), .006, .7, n), p.inputs['Normal']); me.materials.append(m)
    # cachecol de lã: duas voltas em torno do pescoço, com fiapos
    m, nt, p = nos('la'); r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (.012, .05, .055, 1), (.035, .13, .13, 1); nt.links.new(ruido(nt, 90), r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95; p.inputs['Sheen Weight'].default_value = .06
    uv = nt.nodes.new('ShaderNodeTexCoord'); on = nt.nodes.new('ShaderNodeTexWave'); on.inputs['Scale'].default_value = 9; on.inputs['Distortion'].default_value = 5; on.inputs['Detail Scale'].default_value = 4; nt.links.new(uv.outputs['UV'], on.inputs['Vector']); nt.links.new(relevo(nt, on.outputs[1], .003, .5, relevo(nt, ruido(nt, 260, 8), .003, .9)), p.inputs['Normal'])
    for k, (z, rx, ry, g) in enumerate(((-.168, .089, .1, .027), (-.2, .112, .118, .034))):
        A, B = 160, 28; vs, us_ = [], []
        for i in range(A):
            a = i / A * math.tau; dob = 1 + .16 * math.sin(a * 5 + k * 2) + .08 * math.sin(a * 11 + k)
            for j in range(B):
                b = j / B * math.tau; gg = g * dob * (1 + .1 * math.sin(b * 4 + a * 7)); R = math.cos(b) * gg * .85
                vs.append((c[0] + math.cos(a) * (rx + R), c[1] + .088 + math.sin(a) * (ry + R), c[2] + z + .022 * math.sin(a) + .007 * math.sin(a * 3 + k) + math.sin(b) * gg)); us_.append((i / A * 6, j / B))
        fs = [(i * B + j, (i + 1) % A * B + j, (i + 1) % A * B + (j + 1) % B, i * B + (j + 1) % B) for i in range(A) for j in range(B)]
        me = bpy.data.meshes.new(CENA + '_la'); me.from_pydata(vs, [], fs); uvl = me.uv_layers.new(); uvl.data.foreach_set('uv', np.array([us_[l.vertex_index] for l in me.loops], np.float32).ravel()); me.polygons.foreach_set('use_smooth', [True] * len(fs)); me.materials.append(m); me.update()
        o = bpy.data.objects.new('cachecol', me); s.collection.objects.link(o); tri = np.array([t for q in fs for t in ((q[0], q[1], q[2]), (q[0], q[2], q[3]))])
        P, N = raizes(np.array(vs), tri, lambda X: np.ones(len(X), bool), 9000, rng); pelos(s, 'fiapos', P, N, lambda X: rng.normal(size=X.shape), .006, .00012, m, rng, sobe=.5, bagunca=.6, mecha=.002)

def luz(s, nome, pos, alvo, e, c, tam):
    l = bpy.data.lights.new(CENA + '_' + nome, 'AREA'); l.energy, l.color, l.size = e, c, tam
    o = bpy.data.objects.new(nome, l); o.location = pos; o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(o)

def floresta(s, c):
    """Aproveita as árvores da cena bruxo_hook (cena.py), giradas para o fundo do close."""
    h = bpy.data.scenes.get('bruxo_hook')
    if not h: return
    G = Matrix.Rotation(math.radians(112), 4, 'Z') @ Matrix.Translation((-6, 0, 0))
    for o in h.collection.all_objects:
        if o.type == 'MESH' and (o.name.startswith('fundo_') or (o.get('grupo') == 'forest' and o.get('ramp') in ('hair', 'green', 'teal') and o.dimensions.z > 4)):
            k = o.copy(); k.name = 'mata_' + o.name; k.parent = None; s.collection.objects.link(k); k.matrix_world = G @ o.matrix_world
    nb = next((o for o in h.collection.all_objects if o.name.startswith('neblina')), None)
    if nb: k = nb.copy(); k.name = 'nevoa'; s.collection.objects.link(k); k.matrix_world = Matrix.Translation((-12, 34, 5)) @ Matrix.Diagonal((70, 62, 12, 1))
    luz(s, 'lua_fundo', (-22, 48, 16), (-6, 14, 2), 45000, (.5, .55, 1), 8)

def montar_rosto():
    win = bpy.context.window_manager.windows[0]; velha = bpy.data.scenes.get(CENA)
    if velha:
        if win.scene == velha: win.scene = next(x for x in bpy.data.scenes if x != velha)
        for o in list(velha.collection.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.scenes.remove(velha)
    s = bpy.data.scenes.new(CENA); win.scene = s
    with bpy.context.temp_override(window=win, scene=s, view_layer=s.view_layers[0]): corpo = criar_pessoa()
    s.view_layers[0].update()
    olhos = next(o for o in s.collection.all_objects if o.type == 'MESH' and 'high-poly' in o.name)
    c = sum((olhos.matrix_world @ Vector(v) for v in olhos.bound_box), Vector()) / 8
    img = next(n.image for g in [corpo.data.materials[0].node_tree] for t in [g] + [n.node_tree for n in g.nodes if n.type == 'GROUP'] for n in t.nodes if n.type == 'TEX_IMAGE' and n.image)
    pele(corpo, c, img); olho_de_gato(olhos); V, T, rng = cabeleira(s, corpo, c); roupa(s, V, T, c, rng)
    for o in s.collection.all_objects:
        if 'eyebrow' in o.name: o.hide_render = o.hide_viewport = True   # a sobrancelha em fios substitui a chapada
    cd = bpy.data.cameras.new(CENA); cam = bpy.data.objects.new('cam', cd); s.collection.objects.link(cam); s.camera = cam
    cd.lens = 62; cd.sensor_fit = 'VERTICAL'; cd.clip_start = .01
    cam.location = c + Vector((.38, -.95, .02)); cam.rotation_euler = (c + Vector((0, .04, -.05)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
    cd.dof.use_dof = True; cd.dof.focus_distance = (cam.location - c).length - .01; cd.dof.aperture_fstop = 4
    luz(s, 'principal', c + Vector((-.9, -.8, .7)), c, 17, (1, .88, .76), .6)
    luz(s, 'recorte', c + Vector((.8, .9, .6)), c, 20, (.5, .6, 1), .5)
    luz(s, 'preenche', c + Vector((1.2, -1, -.1)), c, 3, (.6, .65, 1), 1)
    floresta(s, c)
    w = bpy.data.worlds.get(CENA) or bpy.data.worlds.new(CENA); w.use_nodes = True; s.world = w
    bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.012, .012, .035, 1)
    r = s.render; r.resolution_x, r.resolution_y = 1080, 1920; r.image_settings.file_format = 'PNG'; s.view_settings.view_transform = 'AgX'
    s.eevee.taa_render_samples = 96; s.eevee.use_raytracing = True
    return s
