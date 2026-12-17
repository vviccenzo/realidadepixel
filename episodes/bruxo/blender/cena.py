# Monta no Blender a abertura do bruxo a partir do cena.glb exportado por ponte.mjs.
# Uso: montar(r"<pasta>/cena.glb"). Recria só a cena "bruxo_hook"; o resto do arquivo aberto não é tocado.
import bpy, bmesh, math
import numpy as np
from mathutils import Matrix, Vector

RAMPAS = {'ink': '14112b', 'lav': '8b7fd0', 'skin': 'c27a55', 'hair': '5e3d2e', 'blue': '2f62d6', 'gold': 'f0b93a',
          'red': 'd93a3a', 'bone': 'c9b88f', 'teal': '1f7f7a', 'metal': '5e6384', 'green': '1d7a46', 'outro': '8b7fd0'}
NOME = 'bruxo_hook'

def cor(h, k=1.0):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(min(1, k * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)) for v in c) + (1,)

def material(nome, c, rug=.8, emite=0, textura=None, metal=0):
    """textura = (escala xyz, contraste de cor, força do relevo)"""
    m = bpy.data.materials.new(NOME + '|' + nome); m.use_nodes = True
    nt = m.node_tree; p = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = c; p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = metal
    if emite:
        p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = emite
    if textura:
        esc, contraste, relevo = textura
        co = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = esc
        no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1; no.inputs['Detail'].default_value = 8
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .68
        r.color_ramp.elements[0].color = tuple(v * (1 - contraste) for v in c[:3]) + (1,)
        r.color_ramp.elements[1].color = tuple(min(1, v * (1 + contraste)) for v in c[:3]) + (1,)
        b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = relevo; b.inputs['Distance'].default_value = .08
        L = nt.links.new
        L(co.outputs['Object'], mp.inputs['Vector']); L(mp.outputs['Vector'], no.inputs['Vector'])
        L(no.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
        L(no.outputs[0], b.inputs['Height']); L(b.outputs['Normal'], p.inputs['Normal'])
    return m

def fios(cena, nome, pts, nor, comp, larg, curva, mats, rng):
    """Uma malha só com milhares de fios curvos (grama ou musgo)."""
    n = len(pts); nor = nor / np.maximum(np.linalg.norm(nor, axis=1, keepdims=True), 1e-6)
    lado = np.cross(nor, rng.normal(size=(n, 3))); lado /= np.maximum(np.linalg.norm(lado, axis=1, keepdims=True), 1e-6)
    tomba = np.cross(lado, nor); L = (comp * rng.uniform(.5, 1.25, n))[:, None]; v = []
    for u, w in ((0, 1), (.5, .75), (1, 0)):
        c = pts + nor * L * u + tomba * L * curva * u * u
        v += [c - lado * larg * w, c + lado * larg * w] if w else [c]
    v = np.stack(v, 1).reshape(-1, 3); i = np.arange(n)[:, None] * 5
    f = np.concatenate([i + [0, 1, 3], i + [0, 3, 2], i + [2, 3, 4]], 1).reshape(-1, 3)
    me = bpy.data.meshes.new(NOME + '_' + nome); me.from_pydata(v.tolist(), [], f.tolist())
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', np.repeat(rng.integers(0, len(mats), n), 3).astype(np.int32)); me.update()
    o = bpy.data.objects.new(nome, me); cena.collection.objects.link(o); return o

def amostra(o, n, rng):
    """Pontos e normais ao acaso na superfície, proporcionais à área."""
    me = o.data; me.calc_loop_triangles(); t = np.array([x.vertices[:] for x in me.loop_triangles])
    p = np.array([o.matrix_world @ v.co for v in me.vertices]); a, b, c = p[t[:, 0]], p[t[:, 1]], p[t[:, 2]]
    nn = np.cross(b - a, c - a); ar = np.linalg.norm(nn, axis=1); k = rng.choice(len(t), n, p=ar / ar.sum())
    u, v = rng.random((2, n, 1)); troca = (u + v) > 1; u = np.where(troca, 1 - u, u); v = np.where(troca, 1 - v, v)
    return a[k] + (b[k] - a[k]) * u + (c[k] - a[k]) * v, nn[k]

def limpar():
    s = bpy.data.scenes.get(NOME)
    if s:
        for o in list(s.collection.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.scenes.remove(s)
    for col in (bpy.data.meshes, bpy.data.materials, bpy.data.worlds, bpy.data.lights, bpy.data.textures):
        for d in list(col):
            if d.name.startswith(NOME) and d.users == 0: col.remove(d)

def montar(glb):
    win = bpy.context.window_manager.windows[0]
    if win.scene.name == NOME: win.scene = next(s for s in bpy.data.scenes if s.name != NOME)
    limpar(); rng = np.random.default_rng(7)
    s = bpy.data.scenes.new(NOME); win.scene = s
    with bpy.context.temp_override(window=win, scene=s, view_layer=s.view_layers[0]): bpy.ops.import_scene.gltf(filepath=glb)
    s.view_layers[0].update()
    objs = [o for o in s.collection.all_objects if o.type == 'MESH']; cache = {}
    for o in objs:
        o.data.name = NOME + '_' + o.name; velho = o.data.materials[0]; ramp, bias, em = velho.name.split('|')[:3]
        bias, em, grupo = float(bias), em[0] == '1', o.name.split('_')[0]
        chave = (ramp, bias, em, grupo)
        if chave not in cache:
            k = max(.25, 1 + bias * 2.2); tx = None
            if ramp == 'hair' and grupo != 'heroi': tx = ((9, 9, 1.6), .75, .9)
            elif ramp in ('green', 'teal') and not em: tx = ((7, 7, 7), .6, .5); k *= .8
            elif ramp == 'metal' and grupo == 'forest': tx = ((4, 4, 4), .5, .7); k *= .8
            elif grupo == 'heroi' and not em: tx = ((30, 30, 30), .2, .15)
            cache[chave] = material('|'.join(map(str, chave)), cor(RAMPAS[ramp], k), .35 if ramp == 'metal' and grupo == 'heroi' else .8,
                                    (2.2 if ramp == 'red' else 1.2) if em else 0, tx, .8 if ramp == 'metal' and grupo == 'heroi' else 0)
        o.data.materials[0] = cache[chave]
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(o.data); bm.free()
        if hasattr(o.data, 'free_normals_split'): o.data.free_normals_split()
        o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o['ramp'], o['grupo'] = ramp, grupo
        if grupo == 'forest' and o.dimensions.z < .02: o.name = 'chao'   # fora do contorno: visto de lado, o degrau de profundidade vira mancha preta
        if grupo == 'monster' and ramp == 'hair':   # casca com sulcos de verdade na silhueta
            t = bpy.data.textures.new(NOME + '_casca', 'CLOUDS'); t.noise_scale = .16; t.noise_depth = 3
            sub = o.modifiers.new('sub', 'SUBSURF'); sub.levels = sub.render_levels = 2
            d = o.modifiers.new('casca', 'DISPLACE'); d.texture = t; d.strength = .13; d.mid_level = .5
    verde = [material('fio%d' % i, cor(h, k), .7) for i, (h, k) in enumerate((('1d7a46', .5), ('1d7a46', .9), ('0d2a1e', 1.4), ('1f7f7a', .45)))]
    musgo = [material('musgo%d' % i, cor(h, k), .85) for i, (h, k) in enumerate((('1d7a46', .6), ('1d7a46', 1.15), ('3a6a2a', .9)))]
    cabelo = [material('cabelo%d' % i, cor('c9b88f', k), .5) for i, k in enumerate((.55, .9, 1.25))]
    # chão da floresta: grama densa perto da câmera, rala no caminho do herói
    n = 90000; p = np.stack([rng.uniform(-4, 22, n), rng.uniform(-9, 11, n), np.zeros(n)], 1)
    tufo = np.sin(p[:, 0] * 2.1 + np.sin(p[:, 1] * 1.7)) * np.sin(p[:, 1] * 2.6) > rng.uniform(-1.3, .7, n)
    cam_livre = (p[:, 0] > -1.2) | (np.abs(p[:, 1] + 1) > 1.5); p = p[tufo & cam_livre]
    fios(s, 'grama', p, np.tile([0, 0, 1.0], (len(p), 1)) + rng.normal(0, .18, (len(p), 3)), .24, .009, .45, verde, rng)
    for o in objs:
        if o['ramp'] == 'green' and o['grupo'] == 'monster':
            a, b = amostra(o, 26000 if len(o.data.vertices) > 1500 else 5000, rng); fios(s, 'musgo_' + o.name, a, b + [0, 0, -.35], .11, .008, .9, musgo, rng)
        if o['grupo'] == 'monster' and o['ramp'] in ('bone', 'red', 'teal') and min((o.matrix_world @ Vector(v)).z for v in o.bound_box) > 2.6 and o.dimensions.z < .35 and o.dimensions.y > .15:
            o.matrix_world = Matrix.Translation((0, 0, -.42)) @ o.matrix_world   # cogumelos do ombro: no modelo original flutuam
        if o['grupo'] == 'heroi' and o['ramp'] == 'bone' and (o.matrix_world @ o.data.vertices[0].co).z > 1.45:   # cabelo em fios
            a, b = amostra(o, int(min(9000, 400 + 60000 * max(o.dimensions) ** 2)), rng); b = b / np.maximum(np.linalg.norm(b, axis=1, keepdims=True), 1e-6)
            fios(s, 'cabelo_' + o.name, a, b * .45 + [-.35, 0, -.75], .075, .0022, .25, cabelo, rng)
    # mata de fundo: as mesmas árvores, deslocadas para depois do monstro
    for o in objs:
        if o['grupo'] == 'forest' and len(o.data.vertices) > 3000 and o['ramp'] in ('hair', 'green', 'teal') and o.dimensions.z > 4:
            for x, y, g in ((42, 6, .7), (44, -14, 2.1)):
                c = o.copy(); c.name = 'fundo_' + o.name; s.collection.objects.link(c); c.parent = None; c.rotation_mode = 'XYZ'; c.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(g, 4, 'Z') @ o.matrix_world
    cam = next(o for o in s.collection.all_objects if o.type == 'CAMERA'); s.camera = cam
    cam.data.sensor_fit = 'VERTICAL'; cam.data.angle_y = math.radians(30); cam.data.shift_x, cam.data.shift_y = 25 / 640, -40 / 640   # mesmo deslocamento do motor
    cam.data.clip_end = 300
    # luz: lua por trás (recorte), preenchimento azul da frente, olhos vermelhos
    def luz(nome, tipo, pos, alvo, e, c, tam=1):
        l = bpy.data.lights.new(NOME + '_' + nome, tipo); l.energy = e; l.color = c
        if tipo == 'SUN': l.angle = math.radians(2)
        elif tipo == 'AREA': l.size = tam
        else: l.shadow_soft_size = tam
        o = bpy.data.objects.new(nome, l); o.location = pos; s.collection.objects.link(o); o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); return o
    luz('lua', 'SUN', (16, 9, 12), (4, 0, 1), 5, (.6, .62, 1))
    luz('frente', 'AREA', (-3, -6, 6), (6, 1, 2), 1300, (1, .93, .85), 2.5)
    luz('heroi', 'AREA', (-1.5, 2.5, 3.2), (0, 0, 1.5), 45, (1, .85, .65), .6)
    olhos = [o for o in objs if o['grupo'] == 'monster' and o['ramp'] == 'red' and o.dimensions.z < .2]
    for i, o in enumerate(olhos):
        c = sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8; luz('olho%d' % i, 'POINT', c + Vector((-.25, 0, .02)), c, 5, (1, .08, .03), .05)
    # lua visível + neblina
    M = cam.matrix_world; dr = (M.to_3x3() @ Vector((.02, .235, -1))).normalized()
    bpy.context.view_layer.update()
    with bpy.context.temp_override(window=win, scene=s, view_layer=s.view_layers[0]): bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=5.5, location=M.translation + dr * 150)
    lua = s.view_layers[0].objects.active; lua.name = 'lua_disco'; lua.data.name = NOME + '_lua'; lua.data.materials.append(material('lua', (.8, .85, 1, 1), 1, 2.2)); lua.visible_shadow = False
    w = bpy.data.worlds.new(NOME); s.world = w; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND')
    bg.inputs[0].default_value = cor('1f1a3d'); bg.inputs[1].default_value = .3
    with bpy.context.temp_override(window=win, scene=s, view_layer=s.view_layers[0]): bpy.ops.mesh.primitive_cube_add(size=1, location=(25, 0, 5))
    nb = s.view_layers[0].objects.active; nb.name = 'neblina'; nb.scale = (64, 60, 10.5); nb.data.name = NOME + '_neblina'; nb.display_type = 'BOUNDS'
    mv = bpy.data.materials.new(NOME + '|neblina'); mv.use_nodes = True; nt = mv.node_tree; nt.nodes.clear()
    sa = nt.nodes.new('ShaderNodeOutputMaterial'); vo = nt.nodes.new('ShaderNodeVolumePrincipled'); vo.inputs['Density'].default_value = .009; vo.inputs['Color'].default_value = (.42, .36, .85, 1); vo.inputs['Anisotropy'].default_value = .45
    nt.links.new(vo.outputs[0], sa.inputs['Volume']); nb.data.materials.append(mv)
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1080, 1920, 100
    s.view_settings.view_transform = 'Standard'; s.render.image_settings.file_format = 'PNG'
    e = s.eevee
    for k, v in (('taa_render_samples', 64), ('use_raytracing', True), ('use_shadows', True), ('volumetric_end', 70)):
        if hasattr(e, k): setattr(e, k, v)
    return s

def profundidade(s, arquivo):
    """Mapa de profundidade em 360x640 (R = byte alto, G = byte baixo) para o contorno do filtro pixel; sem grama, fios e fundo."""
    vl, r = s.view_layers[0], s.render
    m = bpy.data.materials.get(NOME + '|prof') or bpy.data.materials.new(NOME + '|prof'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    def mat(op, a, b=0.0):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        for i, v in enumerate((a, b)):
            if hasattr(v, 'links'): nt.links.new(v, n.inputs[i])
            else: n.inputs[i].default_value = v
        return n.outputs[0]
    z = mat('MULTIPLY', mat('DIVIDE', mat('SUBTRACT', nt.nodes.new('ShaderNodeCameraData').outputs['View Z Depth'], .02), 59.98), 65535.0)
    hi = mat('FLOOR', mat('DIVIDE', z, 256.0)); lo = mat('FLOOR', mat('SUBTRACT', z, mat('MULTIPLY', hi, 256.0)))
    c = nt.nodes.new('ShaderNodeCombineColor'); nt.links.new(mat('DIVIDE', hi, 255.0), c.inputs[0]); nt.links.new(mat('DIVIDE', lo, 255.0), c.inputs[1])
    e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(c.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], o.inputs[0])
    fora = [x for x in s.collection.all_objects if x.name.split('_')[0].split('.')[0] in ('chao', 'grama', 'musgo', 'cabelo', 'fundo', 'lua', 'neblina') and not x.hide_render]
    antes = (r.resolution_x, r.resolution_y, r.film_transparent, r.filter_size, s.eevee.taa_render_samples, s.view_settings.view_transform, r.dither_intensity, r.filepath, r.image_settings.color_mode)
    try:
        for x in fora: x.hide_render = True
        vl.material_override = m
        r.resolution_x, r.resolution_y, r.film_transparent, r.filter_size, s.eevee.taa_render_samples, s.view_settings.view_transform, r.dither_intensity, r.filepath, r.image_settings.color_mode = 360, 640, True, 0, 1, 'Raw', 0, arquivo, 'RGBA'
        bpy.ops.render.render(write_still=True, scene=s.name)
    finally:
        vl.material_override = None
        for x in fora: x.hide_render = False
        r.resolution_x, r.resolution_y, r.film_transparent, r.filter_size, s.eevee.taa_render_samples, s.view_settings.view_transform, r.dither_intensity, r.filepath, r.image_settings.color_mode = antes
