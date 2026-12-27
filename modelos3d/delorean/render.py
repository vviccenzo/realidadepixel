"""python render.py saida_dir vista[,vista] [larg] [amostras] [argila]   vistas: tras frente baixo painel fluxo lado chao"""
import bpy, sys, math, os
from mathutils import Vector as V
D = os.path.dirname(os.path.abspath(__file__))
VIS = {  # câmera, alvo, lente, portas, hover
 'tras': ((-3.75, 2.45, 1.40), (-.45, .10, .72), 36, 1, 1), 'frente': ((4.6, 2.95, 2.25), (.1, .05, .68), 41, 1, 1), 'baixo': ((.9, 1.7, -4.3), (-.1, 0, .3), 38, 0, 1),
 'painel': ((-.62, .02, .98), (.5, -.03, .70), 24, 0, 0), 'fluxo': ((.12, .06, .74), (-.6, -.0, .70), 45, 0, 0), 'lado': ((0, 8, .9), (0, 0, .62), 55, 0, 0), 'chao': ((4.3, 3.6, 1.25), (0, 0, .55), 42, 0, 0), 'z_teto': ((2.2, 1.6, 2.0), (-.2, 0, 1.0), 50, 0, 0), 'z_frente': ((3.6, 1.9, .75), (1.8, .55, .45), 60, 0, 0), 'z_roda': ((-3.0, 2.6, 1.5), (-1.3, .75, .5), 50, 1, 1), 'z_motor': ((-2.6, 1.3, 2.3), (-1.3, 0, .95), 42, 0, 0), 'costas': ((-5.2, -2.2, 1.7), (-.6, 0, .7), 45, 0, 0)}
def luz(n, loc, alvo, tam, w, cor=(1, 1, 1)):
    l = bpy.data.lights.new(n, 'AREA'); l.energy = w; l.size = tam; l.color = cor; o = bpy.data.objects.new(n, l); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (V(alvo) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def main():
    a = sys.argv[1:]; out = a[0]; vs = a[1].split(','); w = int(a[2]) if len(a) > 2 else 800; sm = int(a[3]) if len(a) > 3 else 32; arg = 'argila' in a
    bpy.ops.wm.open_mainfile(filepath=os.path.join(D, 'delorean.blend')); sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.render.resolution_x = w; sc.render.resolution_y = w * 3 // 4; sc.render.resolution_percentage = 100
    sc.cycles.max_bounces = 8; sc.view_settings.view_transform = 'AgX'
    raiz = bpy.data.objects['DeLorean']; cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.clip_start = .02
    if arg:
        m = bpy.data.materials.new('argila'); m.use_nodes = True; bpy.context.view_layer.material_override = m
    ex = []
    for v in vs:
        p, t, l, po, ho = VIS[v]; raiz['portas'] = float(po); raiz['hover'] = float(ho); raiz.update_tag(); sc.frame_set(1)
        for o in ex: bpy.data.objects.remove(o)
        ex = []; dz = .42 * ho if v != 'baixo' else .42; cam.location = V(p) + V((0, 0, dz)); cam.rotation_euler = (V(t) + V((0, 0, dz)) - cam.location).to_track_quat('-Z', 'Y').to_euler(); cam.data.lens = l
        ch = bpy.data.objects.get('Chao');
        if ch: ch.hide_render = v == 'baixo'
        if v in ('painel', 'fluxo'):
            s = -1 if v == 'painel' else 1; ex += [luz('i', (-.3 * -s, .25, 1.05), (.4 * -s, 0, .7), .3, 3.5)]
        if v == 'baixo': ex += [luz('b1', (3, 3, -4), (0, 0, .3), 3, 380), luz('b2', (-4, -2, -3), (0, 0, .3), 2, 160)]
        if v == 'tras': ex += [luz('t1', (-5, 1, 3.2), (-1.5, 0, 1), 2, 160)]
        sc.render.filepath = os.path.join(out, v + '.png'); bpy.ops.render.render(write_still=True)
main()
