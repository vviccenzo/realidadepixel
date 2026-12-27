"""DeLorean máquina do tempo, modelado do zero em código. Uso: python montar.py  -> delorean.blend e delorean.glb"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
import carroceria as cc, exterior, interior, embaixo
D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

for a in [('aco', (.62, .63, .65), 1, .30, 0, 0, 1, True), ('aco2', (.33, .34, .36), 1, .38), ('chapa', (.42, .43, .45), .9, .45), ('cromo', (.8, .8, .82), 1, .1), ('preto', (.012, .012, .014), 0, .45), ('plastico', (.022, .023, .026), 0, .55),
          ('forro', (.035, .035, .038), 0, .75), ('couro', (.028, .027, .027), 0, .42), ('borracha', (.014, .014, .015), 0, .8), ('branco', (.82, .82, .80), 0, .35), ('cobre', (.72, .27, .10), .6, .4), ('ouro', (.75, .5, .16), 1, .28),
          ('vermelho', (.55, .03, .025), 0, .4), ('azul', (.05, .16, .45), 0, .4), ('amarelo', (.72, .48, .05), 0, .4), ('laranja', (.75, .2, .04), 0, .45), ('placa', (.55, .24, .04), .5, .4), ('creme', (.75, .68, .48), 0, .5),
          ('L_ambar', (1, .42, .03), 0, .3, 1.6), ('L_verm', (.9, .03, .015), 0, .3, 1.5), ('L_re', (.8, .78, .72), 0, .25, .3), ('D_verm', (1, .05, .03), 0, .4, 5), ('D_verde', (.08, 1, .12), 0, .4, 4), ('D_amb', (1, .42, .03), 0, .4, 4), ('C_verm', (1, .05, .03), 0, .4, 5), ('C_verde', (.08, 1, .12), 0, .4, 4), ('C_amb', (1, .42, .03), 0, .4, 4), ('faixa', (.012, .012, .014), 0, .45), ('turbina', (.012, .012, .014), 0, .45), ('D_off', (.05, .045, .045), 0, .5),
          ('D_branco', (1, .97, .9), 0, .4, 1.6), ('fluxo', (.8, .9, 1), 0, .3, 14), ('farol', (.75, .78, .82), .7, .12)]: mat(*a)
mat('vidro', (.62, .66, .68), 0, .02, 0, .96); mat('vidro_claro', (.97, .98, 1), 0, .02, 0, 1.)

carro = bpy.data.collections.new('DeLorean'); sc.collection.children.link(carro)
def vazio(nome, loc, pai=None, tam=.15):
    o = bpy.data.objects.new(nome, None); o.empty_display_size = tam; carro.objects.link(o); o['repouso_v'] = V(loc)
    if pai: o.parent = pai; o.location = V(loc) - V(pai['repouso_v'][:])
    else: o.location = loc
    return o
raiz = vazio('DeLorean', (0, 0, 0), tam=.6)
for k, d in (('portas', '0 fechada, 1 aberta'), ('hover', '0 na estrada, 1 voando')):
    raiz[k] = 0.; raiz.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description=d)
def liga(o, canal, i, expr, var):
    f = o.driver_add(canal, i).driver; f.type = 'SCRIPTED'; v = f.variables.new(); v.name = 'k'; v.targets[0].id = raiz; v.targets[0].data_path = f'["{var}"]'; f.expression = expr
corpo = vazio('Corpo', (0, 0, 0), raiz, .4); liga(corpo, 'location', 2, 'k*0.42', 'hover')
G = Grupo; pais = {}
car = G('Carroceria', corpo)
pes = {}
for L, s in (('E', 1), ('D', -1)):
    e = vazio('Dobradica_' + L, (0, s * cc.HY, cc.HZ), corpo); liga(e, 'rotation_euler', 0, f'{s}*k*{math.radians(88):.4f}', 'portas'); pes[L] = G('Porta_' + L, e, (0, s * cc.HY, cc.HZ))
lado = cc.monta(car, pes['E'], pes['D'])
exterior.faz(G, corpo, lado, pes)
interior.faz(G, corpo, pes)
embaixo.faz(G, corpo)
for nome, x, z, r, larg in (('Diant', cc.X_FR, .315, .315, .20), ('Tras', cc.X_TR, .33, .33, .245)):
    for L, s in (('E', 1), ('D', -1)):
        c = V((x, s * .80, z)); e = vazio(f'Suspensao_{nome}_{L}', c, corpo)
        liga(e, 'rotation_euler', 0, f'{-s}*k*1.5708', 'hover'); liga(e, 'location', 1, f'{c.y:.3f}+k*{s*.10:.3f}', 'hover'); liga(e, 'location', 2, f'{z:.3f}-k*{z-.10:.3f}', 'hover')
        giro = vazio(f'Giro_{nome}_{L}', c, e); exterior.roda(G(f'Roda_{nome}_{L}', giro, c), G(f'Braco_{nome}_{L}', e, c), c, s, r, larg)
nf = 0
for g in list(G.todos.values()):
    if g.f: o = g.fim(carro); nf += len(o.data.polygons)
for o in carro.objects:
    if 'repouso_v' in o: del o['repouso_v']
# palco
me = bpy.data.meshes.new('Chao'); me.from_pydata([(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)], [], [[0, 1, 2, 3]]); mat('chao', (.03, .032, .045), 0, .5); me.materials.append(MATS['chao'])
pal = bpy.data.collections.new('Palco'); sc.collection.children.link(pal); pal.objects.link(bpy.data.objects.new('Chao', me))
for n, loc, tam, w, cor in (('Luz_topo', (.3, 0, 5), 4.5, 760, (1, 1, 1)), ('Luz_esq', (-2.5, 5, 2.6), 2.5, 460, (.88, .92, 1)), ('Luz_dir', (2, -5, 3), 2.5, 360, (1, .9, .93)), ('Luz_frente', (6, 2, 3), 2, 420, (.95, .96, 1))):
    l = bpy.data.lights.new(n, 'AREA'); l.size = tam; l.energy = w; l.color = cor; o = bpy.data.objects.new(n, l); pal.objects.link(o); o.location = loc; o.rotation_euler = (V((0, 0, .6)) - V(loc)).to_track_quat('-Z', 'Y').to_euler()
wd = bpy.data.worlds.new('Mundo'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.05, .055, .07, 1); bg.inputs[1].default_value = .35
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, 'delorean.blend'), compress=True)
print('faces', nf, 'objetos', len(carro.objects))
if 'glb' in sys.argv:
    bpy.ops.object.select_all(action='DESELECT')
    for o in carro.objects: o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=os.path.join(D, 'delorean.glb'), use_selection=True, export_apply=True, export_extras=True, export_animations=False, export_draco_mesh_compression_enable=False)
