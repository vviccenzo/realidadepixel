# Renderiza o episódio no Blender, em segundo plano, a partir dos dados de "ponte.mjs video".
#   blender -b --python video.py -- <pasta> <cena ou "tudo"> [passo] [lista de quadros]
# LEVE=1 no ambiente: menos amostras e 1 s de pausa por quadro. Nunca rode dois ao mesmo tempo: 8 GB de placa não bastam.
import sys, os, json, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector, Quaternion
import cena as C, pessoa as P, corpo as K

FLORESTA = ('hook', 'ask', 'eyeB', 'loop')
MUNDO = {**{k: ('forest', 'monster') for k in FLORESTA}, 'fiction': ('lab',), 'bill': ('lab',), 'virus': ('virus', 'cell'), 'eyeA': ('eye',), 'muscle': ('track',), 'heart': ('track',), 'reflex': ('track',), 'ladder': ('stairs',)}
COM_HEROI = FLORESTA + ('fiction', 'muscle', 'heart', 'reflex', 'ladder')
sm = lambda u: (lambda v: v * v * (3 - 2 * v))(max(0, min(1, u)))

def luz(s, nome, tipo, pos, alvo, e, c, tam=1, **kw):
    l = bpy.data.lights.new(nome, tipo); l.energy, l.color = e, c
    if tipo == 'SUN': l.angle = math.radians(tam)
    elif tipo == 'AREA': l.size = tam
    else: l.shadow_soft_size = tam
    for k, v in kw.items(): setattr(l, k, v)
    o = bpy.data.objects.new(nome, l); s.collection.objects.link(o); mirar(o, pos, alvo); return o
def mirar(o, pos, alvo): o.location = pos; o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()

def material(grupo, ramp, bias, em, o):
    k = max(.22, 1 + bias * 2.2); c = C.cor(C.RAMPAS[ramp], k); alto = o.dimensions
    if em: return C.material('em', c, .4, {'bone': 14, 'gold': 22, 'red': 2.2}.get(ramp, 1.5))
    if grupo in ('forest', 'monster'):
        if ramp == 'hair': return C.material('casca', c, .85, 0, ((9, 9, 1.6), .75, .9))
        if ramp in ('green', 'teal'): return C.material('verde', tuple(v * .8 for v in c[:3]) + (1,), .85, 0, ((7, 7, 7), .6, .5))
        if ramp == 'metal': return C.material('pedra', tuple(v * .8 for v in c[:3]) + (1,), .85, 0, ((4, 4, 4), .5, .7))
        return C.material('x', c, .6)
    if grupo == 'lab':
        if ramp == 'metal': return C.material('pedra', (.16 * k, .15 * k, .145 * k, 1), .78, 0, ((5, 5, 5), .55, .9))
        if ramp == 'hair': return C.material('madeira', (.13 * k, .065 * k, .03 * k, 1), .6, 0, ((2.5, 26, 26), .6, .6))
        if ramp == 'ink': return C.material('ferro', (.05, .05, .055, 1), .42, 0, ((14, 14, 14), .5, .5), .85)
        if ramp in ('green', 'red', 'lav') and alto.z < 1.2: return C.material('vidro', C.cor({'green': '1d9a46', 'red': 'b0202a', 'lav': '6a55c0'}[ramp]), .07, .25)
        return C.material('x', c, .75, 0, ((20, 20, 20), .4, .4))
    if grupo in ('virus', 'cell', 'eye'): 
        m = C.material('org', c, .28, 0, ((3.5,) * 3 if grupo == 'cell' else (7,) * 3, .28, .55)); p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Subsurface Weight'].default_value = .25; p.inputs['Subsurface Radius'].default_value = (1, .4, .3); p.inputs['Subsurface Scale'].default_value = .15; p.inputs['Coat Weight'].default_value = .5; p.inputs['Coat Roughness'].default_value = .12; return m
    if grupo == 'track':
        if ramp == 'green': return C.material('gramado', (.03, .085, .022, 1), .95, 0, ((3, 3, 3), .5, .6))
        if ramp == 'bone': return C.material('linha', (.7, .7, .66, 1), .8, 0, ((12, 12, 12), .15, .2))
        if ramp == 'metal': return C.material('concreto', (.2, .2, .205, 1), .85, 0, ((2, 2, 2), .25, .4))
        if ramp == 'red' and alto.x > 40: return C.material('tartan', (.3, .055, .032, 1), .9, 0, ((45, 45, 45), .25, .5))
        if ramp == 'red' and alto.z > 2.4 and alto.y > 4: return C.material('muro', (.3, .035, .025, 1), .8, 0, ((6, 6, 6), .4, .8))
        if ramp == 'ink': return C.material('ferro', (.06, .06, .07, 1), .4, 0, ((10, 10, 10), .4, .4), .8)
        if ramp in ('red', 'blue', 'gold'): 
            m = C.material('carne', C.cor({'red': '8f1d1d', 'blue': '2b3f86', 'gold': 'b98a3c'}[ramp], max(.6, k)), .25, 0, ((6, 6, 6), .4, .7)); p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); p.inputs['Coat Weight'].default_value = .6; p.inputs['Subsurface Weight'].default_value = .2; p.inputs['Subsurface Scale'].default_value = .05; return m
    if grupo == 'stairs':
        if ramp == 'metal': return C.material('pedra', (.2, .195, .19, 1), .85, 0, ((4, 4, 4), .5, .9))
        if ramp == 'ink': return C.material('piso', (.035, .035, .05, 1), .35, 0, ((2, 2, 2), .4, .4))
        if o.dimensions.x > 1.5: return C.material('tampa', C.cor({'green': '1d7a46', 'gold': 'c8952a', 'teal': '1f8f88', 'red': 'a82a2a'}[ramp], .8), .6, 0, ((5, 5, 5), .35, .6))
    return C.material('x', c, .8, 0, ((8, 8, 8), .4, .5))

def importar(s, pasta, grupos):
    antes = set(s.collection.all_objects)
    with bpy.context.temp_override(scene=s, view_layer=s.view_layers[0]): bpy.ops.import_scene.gltf(filepath=pasta + '/mundo.glb')
    objs = {}
    for o in [o for o in s.collection.all_objects if o not in antes and o.type == 'MESH']:
        g, i = o.name.split('.')[0].rsplit('_', 1); ramp, bias, em = o.data.materials[0].name.split('|')[:3]; plateia = g == 'track' and o.dimensions.x > 40 and o.dimensions.z > 2 and ramp not in ('metal', 'bone')
        if g not in grupos or plateia: bpy.data.objects.remove(o, do_unlink=True); continue
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bm.to_mesh(o.data); bm.free(); o.data.polygons.foreach_set('use_smooth', [True] * len(o.data.polygons)); o.data.set_sharp_from_angle(angle=math.radians(180 if g in ('monster', 'virus', 'cell', 'eye') else 38))
        if g == 'monster' and o.dimensions.z < .35 and o.dimensions.y > .15 and min(v[2] for v in o.bound_box) > 2.6: o.data.transform(Matrix.Translation((0, 0, -.42)))   # cogumelos do ombro flutuavam
        o.data.materials[0] = material(g, ramp, float(bias), em[0] == '1', o); o.rotation_mode = 'QUATERNION'; o.parent = None; o['g'], o['ramp'], o['em'] = g, ramp, em[0] == '1'; objs[int(i)] = o
        if g in ('virus', 'cell', 'eye') or (g == 'track' and o.dimensions.x < 3 and ramp in ('red', 'blue') and len(o.data.vertices) > 60): x = o.modifiers.new('sub', 'SUBSURF'); x.levels = x.render_levels = 2 if len(o.data.vertices) < 3000 else 1
        if g == 'lab' and o.dimensions.z < 1.3 and ramp in ('green', 'red', 'lav', 'ink'): x = o.modifiers.new('sub', 'SUBSURF'); x.levels = x.render_levels = 2; o.data.set_sharp_from_angle(angle=math.radians(180))
    return objs

def floresta(s, objs):
    rng = np.random.default_rng(7); m = C.material
    for o in [o for o in objs.values() if o['g'] == 'monster']:
        if o['ramp'] == 'hair':
            t = bpy.data.textures.get('casca') or bpy.data.textures.new('casca', 'CLOUDS'); t.noise_scale, t.noise_depth = .16, 3; x = o.modifiers.new('sub', 'SUBSURF'); x.levels = x.render_levels = 1; d = o.modifiers.new('casca', 'DISPLACE'); d.texture = t; d.strength = .13; d.mid_level = .5
    # copas: subdivididas e deformadas, com tufos de folha, para sumirem os triângulos grandes
    t = bpy.data.textures.get('copa') or bpy.data.textures.new('copa', 'CLOUDS'); t.noise_scale, t.noise_depth = .55, 3; folha = [m('folha%d' % i, C.cor(h, k), .8) for i, (h, k) in enumerate((('1d7a46', .55), ('1d7a46', .95), ('1f7f7a', .5)))]
    for o in [o for o in objs.values() if o['g'] == 'forest' and o['ramp'] in ('green', 'teal') and o.dimensions.z > 4]:
        a, b = C.amostra(o, 16000, rng); C.fios(s, 'copa', a, b + [0, 0, -.5 * np.linalg.norm(b, axis=1).mean()], .42, .06, .5, folha, rng); x = o.modifiers.new('sub', 'SUBSURF'); x.levels = x.render_levels = 1 if len(o.data.vertices) > 4000 else 2; d = o.modifiers.new('copa', 'DISPLACE'); d.texture = t; d.strength = .5; d.mid_level = .4; s.view_layers[0].update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; print('RES copa', len(me.vertices))
    verde = [m('fio%d' % i, C.cor(h, k), .7) for i, (h, k) in enumerate((('1d7a46', .5), ('1d7a46', .9), ('0d2a1e', 1.4), ('1f7f7a', .45)))]; musgo = [m('musgo%d' % i, C.cor(h, k), .85) for i, (h, k) in enumerate((('1d7a46', .6), ('1d7a46', 1.15), ('3a6a2a', .9)))]
    n = 110000; p = np.stack([rng.uniform(-6, 22, n), rng.uniform(-9, 11, n), np.zeros(n)], 1); tufo = np.sin(p[:, 0] * 2.1 + np.sin(p[:, 1] * 1.7)) * np.sin(p[:, 1] * 2.6) > rng.uniform(-1.3, .7, n); livre = ((p[:, 0] > -1.2) | (np.abs(p[:, 1] + 1) > 1.5)); p = p[tufo & livre]
    C.fios(s, 'grama', p, np.tile([0, 0, 1.0], (len(p), 1)) + rng.normal(0, .18, (len(p), 3)), .24, .009, .45, verde, rng)
    for o in [o for o in objs.values() if o['g'] == 'monster' and o['ramp'] == 'green']:
        a, b = C.amostra(o, 26000 if len(o.data.vertices) > 1500 else 5000, rng); f = C.fios(s, 'musgo', a, b + [0, 0, -.35], .11, .008, .9, musgo, rng); f.parent = o
    for o in [o for o in objs.values() if o['g'] == 'forest' and len(o.data.vertices) > 2000 and o['ramp'] in ('hair', 'green', 'teal') and o.dimensions.z > 4]:
        for x, y, g in ((42, 6, .7), (44, -14, 2.1), (4, 44, 1.2), (-12, 40, 4)): c = o.copy(); s.collection.objects.link(c); c.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(g, 4, 'Z')
    b = C.material('lua', (.8, .85, 1, 1), 1, 2.2); l = K.torno(s, 'lua', [(5 * math.sin(a), 5 * math.cos(a)) for a in np.linspace(0, math.pi, 30)], b, 48); l.location = (140, -12, 52); l.visible_shadow = False
    neblina(s, (12, 8, 5), (90, 90, 10.5), .009, (.42, .36, .85))

def neblina(s, pos, tam, dens, c):
    o = K.caixa(s, 'neblina', tam, None); o.modifiers.clear(); o.location = pos; m = bpy.data.materials.new('neblina'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); sa, vo = nt.nodes.new('ShaderNodeOutputMaterial'), nt.nodes.new('ShaderNodeVolumePrincipled')
    vo.inputs['Density'].default_value = dens; vo.inputs['Color'].default_value = c + (1,); vo.inputs['Anisotropy'].default_value = .45; nt.links.new(vo.outputs[0], sa.inputs['Volume']); o.data.materials.clear(); o.data.materials.append(m)

def figurante(s, nome, q, roupa, cabelo, genero, pele, idade=.5, reduz=1):
    """Pessoa estática (amigo e plateia): corpo e roupa do MPFB já na pose, numa malha só."""
    antes = set(s.collection.all_objects); fem = genero < .5
    corpo = P.criar_pessoa('game_engine', {}, nome, fenotipo={'gender': genero, 'age': idade, 'muscle': .55, 'weight': .5}, clothes=[], skin_mhmat=pele, skin_material_type='MAKESKIN', hair=cabelo, eyes='low-poly/low-poly.mhclo')
    HS, AS = P.servico('humanservice', 'HumanService'), P.servico('assetservice', 'AssetService')
    for r in (roupa, 'shoes04'): HS.add_mhclo_asset(AS.find_asset_absolute_path('%s/%s.mhclo' % (r, r), asset_subdir='clothes'), corpo, subdiv_levels=0)
    novos = [o for o in s.collection.all_objects if o not in antes]; arm = next(o for o in novos if o.type == 'ARMATURE'); b = K.Boneco(arm); b.posar(q); s.view_layers[0].update(); dg = bpy.context.evaluated_depsgraph_get(); inv = Matrix.Translation(-arm.matrix_world.translation); partes = []
    for o in novos:
        if o.type != 'MESH': continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(inv @ o.matrix_world); n = bpy.data.objects.new('parte', me); s.collection.objects.link(n); partes.append(n)
    for o in novos: bpy.data.objects.remove(o, do_unlink=True)
    with bpy.context.temp_override(scene=s, view_layer=s.view_layers[0], active_object=partes[0], object=partes[0], selected_objects=partes, selected_editable_objects=partes): bpy.ops.object.join()
    f = partes[0]; f.name = nome
    if reduz < 1:
        d = f.modifiers.new('d', 'DECIMATE'); d.ratio = reduz; s.view_layers[0].update(); f.data = bpy.data.meshes.new_from_object(f.evaluated_get(bpy.context.evaluated_depsgraph_get())); f.modifiers.clear()
        for m in f.data.materials:   # cada pessoa com uma cor de camisa (só acima da cintura)
            p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None) if m and 'suit' in m.name else None
            if not p or not p.inputs['Base Color'].is_linked: continue
            nt = m.node_tree; L = nt.links.new; de = p.inputs['Base Color'].links[0].from_socket; h = nt.nodes.new('ShaderNodeHueSaturation'); i = nt.nodes.new('ShaderNodeObjectInfo'); co = nt.nodes.new('ShaderNodeTexCoord'); se = nt.nodes.new('ShaderNodeSeparateXYZ'); g = nt.nodes.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .98
            L(co.outputs['Object'], se.inputs[0]); L(se.outputs[2], g.inputs[0]); L(g.outputs[0], h.inputs['Fac']); L(i.outputs['Random'], h.inputs['Hue']); h.inputs['Saturation'].default_value = .8; L(de, h.inputs['Color']); L(h.outputs[0], p.inputs['Base Color'])
    return f

def plateia(s, Q):
    parado, festa = Q[5]['heroi'], next(q for q in Q if q['S'] == 'muscle' and q['u'] > 2)['heroi']; M, F = 'young_caucasian_male/young_caucasian_male.mhmat', 'young_african_female/young_african_female.mhmat'; rng = np.random.default_rng(11)
    tipos = [(figurante(s, 'p0', parado, 'male_casualsuit04', 'short02/short02.mhclo', 1, M, reduz=.3), 0), (figurante(s, 'p1', parado, 'female_casualsuit01', 'bob01/bob01.mhclo', 0, F, reduz=.3), 0), (figurante(s, 'p2', festa, 'male_casualsuit02', 'short04/short04.mhclo', 1, 'young_african_male/young_african_male.mhmat', reduz=.3), 1.4), (figurante(s, 'p3', parado, 'male_casualsuit05', 'short01/short01.mhclo', 1, 'middleage_asian_male/middleage_asian_male.mhmat', reduz=.3), 0), (figurante(s, 'p4', festa, 'female_sportsuit01', 'ponytail01/ponytail01.mhclo', 0, 'young_asian_female/young_asian_female.mhmat', reduz=.3), 1.4)]
    gente = []
    for k in range(6):
        for i in range(48):
            if rng.random() > .66: continue
            t, g = tipos[rng.choice(5, p=[.26, .24, .14, .24, .12])]; o = bpy.data.objects.new('gente', t.data); s.collection.objects.link(o)
            o.location = (-22 + i * .85 + rng.uniform(-.15, .15), 9 + k * 1.2 - 200, .5 + k * .5); o.scale = (rng.uniform(.88, 1.02),) * 3; o.rotation_euler.z = -math.pi / 2 + g + rng.normal(0, .25); gente.append((o, o.location.z, rng.uniform(0, 6.28), g > 0))
    for t, _ in tipos: t.hide_render = True
    return gente

def montar(nome, pasta, Q):
    s = bpy.data.scenes.new('v_' + nome)
    if bpy.context.window: bpy.context.window.scene = s
    P.CENA = 'v_' + nome; E = {'s': s, 'nome': nome}; H = K.montar(s) if nome in COM_HEROI else None; E['H'] = H; E['objs'] = importar(s, pasta, MUNDO[nome]); s.view_layers[0].update()
    w = bpy.data.worlds.new(nome); s.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); fundo, forca = {'lab': ((.02, .022, .04), .5), 'track': ((.09, .15, .34), 1.0), 'stairs': ((.02, .02, .05), .7), 'virus': ((.012, .014, .05), .8), 'eye': ((.012, .014, .05), .8)}.get(MUNDO[nome][0], ((.014, .011, .045), .35)); bg.inputs[0].default_value = fundo + (1,); bg.inputs[1].default_value = forca
    g = MUNDO[nome][0]
    if g == 'forest':
        floresta(s, E['objs']); luz(s, 'lua_luz', 'SUN', (16, 9, 12), (4, 0, 1), 4.5, (.6, .62, 1), 2); luz(s, 'frente', 'AREA', (-3, -6, 6), (6, 1, 2), 900, (1, .93, .85), 2.5); E['seguir'] = [(luz(s, 'h1', 'AREA', (0, 0, 0), (0, 0, 1), 45, (1, .86, .7), .7), (1.9, -1.5, 2.6)), (luz(s, 'h2', 'AREA', (0, 0, 0), (0, 0, 1), 60, (.5, .58, 1), .6), (-1.6, 1.6, 2.6))]
        if nome in ('hook', 'loop'): E['olhos_m'] = [luz(s, 'om%d' % i, 'POINT', (0, 0, 0), (0, 0, 1), 5, (1, .08, .03), .05) for i in range(2)]
        if nome == 'loop': E['lanterna'] = luz(s, 'lanterna', 'SPOT', (0, 0, 0), (1, 0, 0), 2600, (1, .95, .85), .02, spot_size=math.radians(30), spot_blend=.5)
        if nome == 'eyeB': E['amigo'] = figurante(s, 'amigo', Q[5]['heroi'], 'male_casualsuit04', 'short02/short02.mhclo', 1, 'young_caucasian_male/young_caucasian_male.mhmat')
    elif g == 'lab':
        X = 100; luz(s, 'caldeirao', 'POINT', (X, 0, 1.75), (0, 0, 0), 130, (.2, 1, .8), .5); E['velas'] = [luz(s, 'vela%d' % i, 'POINT', (X + x, y, 1.42), (0, 0, 0), 38, (1, .52, .18), .06) for i, (x, y) in enumerate(((2.2, 1.1), (4.2, .6), (-3.5, 2.8)))]
        luz(s, 'janela', 'AREA', (X - 4, -6, 6), (X, 1, .8), 520, (.62, .72, 1), 2.5); luz(s, 'quente', 'AREA', (X + 5, -5, 4.5), (X + 2, 1, 1), 260, (1, .78, .55), 2); neblina(s, (X, 0, 2.5), (14, 12, 5), .012, (.8, .85, 1)); E['seguir'] = [(luz(s, 'h1', 'AREA', (0, 0, 0), (0, 0, 1), 40, (1, .85, .68), .7), (1.6, -2.0, 2.4))]
    elif g in ('virus', 'eye'):
        c = (204, 0, 10) if g == 'virus' else (300, 0, 10); R = 14; v = Vector(c); luz(s, 'a', 'AREA', v + Vector((-9, -12, 10)), v, 5200, (1, .94, .88), 5); luz(s, 'b', 'AREA', v + Vector((12, 8, 4)), v, 4200, (.45, .6, 1), 4); luz(s, 'c', 'AREA', v + Vector((4, -10, -8)), v, 1100, (1, .5, .45), 5)
        rng = np.random.default_rng(3); m = C.material('poeira', (.35, .6, .9, 1), .5, .6); E['poeira'] = []
        for i in range(70): o = K.torno(s, 'po', [(.05 * math.sin(a), .05 * math.cos(a)) for a in np.linspace(0, math.pi, 6)], m, 8) if not i else E['poeira'][0][0].copy(); i and s.collection.objects.link(o); b = v + Vector(rng.uniform(-1, 1, 3) * (14, 9, 9)); o.scale = (rng.uniform(.4, 1.4),) * 3; E['poeira'].append((o, b, rng.uniform(0, 6)))
    elif g == 'track':
        E['gente'] = plateia(s, Q); luz(s, 'sol', 'SUN', (-9, -10, 8), (0, 0, 0), 3.6, (1, .82, .62), 1.5); luz(s, 'ceu', 'SUN', (10, 8, 12), (0, 0, 0), 1.0, (.5, .62, 1), 20); E['seguir'] = [(luz(s, 'h1', 'AREA', (0, 0, 0), (0, 0, 1), 70, (1, .9, .78), 1), (.6, -3, 2.6))]
    elif g == 'stairs':
        luz(s, 'chave', 'AREA', (396, -9, 11), (403, 0, 1.5), 1900, (1, .9, .78), 3); luz(s, 'contra', 'AREA', (410, 8, 8), (403, 0, 2), 1900, (.45, .55, 1), 3); neblina(s, (403, 0, 5), (34, 34, 10.4), .006, (.5, .5, 1)); E['seguir'] = [(luz(s, 'h1', 'AREA', (0, 0, 0), (0, 0, 1), 60, (1, .88, .72), .8), (1, -2.6, 2.5))]
    cd = bpy.data.cameras.new(nome); cam = bpy.data.objects.new('cam', cd); s.collection.objects.link(cam); s.camera = cam; cam.rotation_mode = 'QUATERNION'; cd.sensor_fit = 'VERTICAL'; cd.angle_y = math.radians(30); cd.shift_x, cd.shift_y = 25 / 640, -40 / 640; cd.clip_start, cd.clip_end = .03, 300; E['cam'] = cam
    if H and g == 'track': H['boneco'].chao = .04
    r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 540, 960, 100; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 30; r.use_persistent_data = True; s.view_settings.view_transform = 'AgX'
    e = s.eevee; e.taa_render_samples = 24; e.use_raytracing = g not in ('forest',); e.volumetric_end = 70; e.volumetric_samples = 48
    if os.environ.get('LEVE'): e.taa_render_samples = 12; e.volumetric_samples = 24; e.use_raytracing = False
    return E

def quadro(E, q):
    s, u, S = E['s'], q['u'], q['S']; vis = {int(k): v for k, v in q['obj'].items()}; ant = E.setdefault('ant', {})
    for i, o in E['objs'].items():
        v = i in vis
        if v and ant.get(i) != vis[i]: o.matrix_world = K.mat4(vis[i]); ant[i] = vis[i]
        if o.hide_render == v: K.mostrar(o, v)
    M = K.mat4(q['cam']) @ Matrix.Rotation(math.pi / 2, 4, 'X'); E['cam'].matrix_world = M; pos = M.translation; cd = E['cam'].data; cd.dof.use_dof = False; expo = 0
    if E['H']:
        h = q['heroi']; susto = {'hook': 0, 'ask': sm((u - 1.75) / .15) * (1 - sm((u - 2.8) / .4)), 'loop': sm((u - 1.42) / .12), 'reflex': sm((u - 2.28) / .08) * (1 - .6 * sm((u - 3.2) / .5))}.get(S, 0); K.aplicar(E['H'], h, susto, q.get('vivo')); b = Vector((h['base'][0], -h['base'][2], h['base'][1])); yaw = K.rot(h['j']['hips']) @ Vector((1, 0, 0)); g = math.atan2(yaw.y, yaw.x)
        for l, d in E.get('seguir', ()): mirar(l, b + (Vector(d) if S in ('muscle', 'ask', 'reflex', 'ladder', 'fiction', 'heart') else Matrix.Rotation(g, 3, 'Z') @ Vector(d)), b + Vector((0, 0, 1.25)))
        cab = K.mat4(h['j']['head']).translation; d = (cab - pos).length
        if S in ('hook', 'eyeB') and u < 1.45: cd.dof.use_dof = True; cd.dof.focus_distance = max(.3, d - .1); cd.dof.aperture_fstop = 4
    if S in ('hook', 'eyeB'): expo = -.9 * (1 - sm((u - 1.6) / .4)) + (.35 if S == 'eyeB' else 0)
    if S == 'loop': expo = -1.0
    s.view_settings.exposure = expo
    if E.get('amigo') and q['amigo']: m = K.mat4(q['amigo']); E['amigo'].matrix_world = Matrix.LocRotScale(m.translation, m.to_quaternion(), None)
    if 'olhos_m' in E:
        ol = [o for i, o in E['objs'].items() if o['g'] == 'monster' and o['ramp'] == 'red' and o['em']]; s.view_layers[0].update()
        ps = [o.matrix_world @ (sum((Vector(v) for v in o.bound_box), Vector()) / 8) for o in ol]
        for l, p in zip(E['olhos_m'], ps): l.location = p + Vector((-.25, 0, .02)); l.data.energy = 5 + 1.2 * math.sin(q['f'] * .9)
        if 'lanterna' in E:
            c = E['H']['itens']['phone'].matrix_world.translation; alvo = sum(ps, Vector()) / len(ps); dr = (alvo - c).normalized(); mirar(E['lanterna'], c + dr * .12, alvo + Vector((0, 0, -.35))); E['lanterna'].data.energy = 2600 * (0 if u < .6 else .8 if q['f'] % 7 == 0 else 1)
    for i, l in enumerate(E.get('velas', ())): l.data.energy = 38 * (1 + .12 * math.sin(q['f'] * .73 + i * 2) + .08 * math.sin(q['f'] * 1.9 + i))
    for o, b, f in E.get('poeira', ()): o.location = b + Vector((math.sin(q['f'] * .012 + f), math.cos(q['f'] * .01 + f * 2), math.sin(q['f'] * .009 + f * 3))) * .5
    for o, z, f, pula in E.get('gente', ()): o.location.z = z + (max(0, math.sin(q['f'] * .22 + f)) * .13 if pula else .012 * math.sin(q['f'] * .1 + f))

if __name__ == '__main__' and '--' in sys.argv:
    pasta, qual, *resto = sys.argv[sys.argv.index('--') + 1:]; passo = int(resto[0]) if resto else 1; lista = {int(x) for x in resto[1].split(',')} if len(resto) > 1 else None
    Q = json.load(open(pasta + '/quadros.json')); os.makedirs(pasta + '/q', exist_ok=True)
    for nome in (MUNDO if qual == 'tudo' else qual.split(',')):
        qs = [q for q in Q if q['S'] == nome and (q['f'] in lista if lista else q['f'] % passo == 0) and (lista or not os.path.exists('%s/q/%05d.png' % (pasta, q['f'])))]
        if not qs: continue
        t = time.time(); K.vida([q for q in Q if q['S'] == nome]); E = montar(nome, pasta, Q); print('RES', nome, 'montar %.0fs' % (time.time() - t), flush=True); t = time.time()
        for q in qs: quadro(E, q); tmp = '%s/q/tmp_%s.png' % (pasta, nome); E['s'].render.filepath = tmp; bpy.ops.render.render(write_still=True, scene=E['s'].name); os.replace(tmp, '%s/q/%05d.png' % (pasta, q['f'])); time.sleep(1 if os.environ.get('LEVE') else 0)
        print('RES', nome, len(qs), 'quadros, %.2fs cada' % ((time.time() - t) / len(qs)), flush=True)
