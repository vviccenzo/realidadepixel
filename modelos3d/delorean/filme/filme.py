"""Curta "88": python filme.py <pasta> <plano>[,<plano>] [largura] [amostras]   (um quadro parado por plano)
Planos: 1 roda, 2 lanternas, 3 lateral, 4 frente, 5 painel, 6 velocimetro, 7 capacitor, 8 turbina, 9 carro, 10 corte, 11a clarao, 11b fogo"""
import bpy, sys, os, math, random
from mathutils import Vector as V, Matrix as M
AQ = os.path.dirname(os.path.abspath(__file__)); MOD = os.path.dirname(AQ); sys.path.insert(0, MOD)
import base, interior
FPS = 24; MPH = .44704; AZUL = (.16, .45, 1)

# câmera e alvo em relação ao carro (frente = +X); g = brilho das faixas, tb = turbina, fl = capacitor, circ = mostradores acesos
P = {
 '1':  dict(cam=(-2.55, 1.72, .17), alvo=(-1.22, .86, .40), lente=36, v=3, giro=34, f=2.8, spray=1, luz=[((-.2, 3.2, 1.5), (-1.2, .9, .35), .8, 130, (.55, .72, 1)), ((-3.6, .5, 1.3), (-1.5, .8, .3), .5, 26, (1, .16, .08))]),
 '2':  dict(cam=(-5.7, -1.05, .48), alvo=(-2.0, .0, .84), lente=34, v=11, f=4, spray=.5, poste=1, luz=[((-3.4, 3.6, 3.0), (-1.7, 0, .9), 1.4, 330, (.5, .68, 1)), ((-.5, -3.5, 2.6), (-1.6, -.4, .8), 1.0, 170, (.5, .68, 1)), ((5, 0, 2.2), (0, 0, 1.1), 1.2, 260, (1, .86, .66))]),
 '3':  dict(cam=(1.75, 2.05, .86), alvo=(-.55, .80, .66), lente=42, v=18, f=2.8, poste=1, luz=[((-2.2, 3.6, 1.9), (-.4, .9, .6), 1.0, 120, (.55, .72, 1)), ((2.0, 3.4, 2.6), (.3, .9, .7), .5, 60, (1, .62, .28))]),
 '4':  dict(cam=(6.6, 1.25, .30), alvo=(1.6, .0, .72), lente=36, v=24, f=4, spray=.6, poste=1, luz=[((-3, 3.5, 3), (0, 0, 1), 1.5, 260, (.5, .68, 1)), ((3.5, -3.5, 2.6), (1.6, 0, .6), 1.5, 80, (.5, .68, 1))]),
 '5':  dict(cam=(-.20, .035, .80), alvo=(.34, .0, .668), lente=34, v=24, f=2.4, luz=[((-.25, .32, 1.0), (.34, 0, .66), .22, 2.6, (.55, .72, 1))]),
 '6':  dict(cam=(.17, .272, .868), alvo=(.42, .2445, .836), lente=46, v=29, mph=65, f=1.8, luz=[((.05, .05, .98), (.42, .22, .83), .16, 1.5, (.55, .72, 1))]),
 '7':  dict(cam=(.02, .03, .755), alvo=(-.6, .0, .738), lente=46, v=31, fl=12, f=2.8, luz=[((-.25, .12, 1.03), (-.6, 0, .75), .18, 1.5, (.55, .72, 1))]),
 '8':  dict(cam=(-3.75, 1.62, 1.42), alvo=(-1.95, .38, .93), lente=40, v=34, tb=1.6, g=1.2, f=3.2, vapor=1, luz=[((-.6, 3.0, 2.6), (-1.8, .4, .9), .9, 120, (.5, .68, 1))]),
 '9':  dict(cam=(5.6, 3.05, .50), alvo=(.35, .02, .78), lente=30, v=37, tb=3, g=5, arco=34, spray=.8, f=5.6, poste=1, luz=[((-3, 4, 3.2), (0, 0, .8), 1.5, 190, (.5, .68, 1)), ((2, 5, 2.4), (.4, .6, .6), 1.4, 70, (.5, .68, 1))]),
 '10': dict(cam=(2.65, 1.75, .36), alvo=(1.22, .84, .44), lente=36, v=38.9, g=6, arco=22, spray=.7, f=2.8, luz=[((.2, 3.0, 1.6), (1.2, .9, .4), .7, 90, (.4, .62, 1))]),
 '11a':dict(cam=(9.5, 2.1, .62), alvo=(1.0, .0, .95), lente=36, v=39.3, g=9, arco=70, clarao=1, f=8, luz=[]),
 '11b':dict(cam=(-7.4, .22, .78), alvo=(6, .0, .80), lente=34, v=0, fogo=1, f=5.6, luz=[])}

def no(nt, t, **k):
    n = nt.nodes.new('ShaderNode' + t)
    for a, b in k.items(): setattr(n, a, b)
    return n
def shader(nome, monta):
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); s = no(nt, 'OutputMaterial'); nt.links.new(monta(nt), s.inputs[0]); return m
def conta(nt, op, a, b=None, c=None, lim=False):
    n = no(nt, 'Math', operation=op, use_clamp=lim)
    for i, x in enumerate((a, b, c)):
        if x is None: continue
        if isinstance(x, (int, float)): n.inputs[i].default_value = x
        else: nt.links.new(x, n.inputs[i])
    return n.outputs[0]
def bsdf(nome): return next(n for n in bpy.data.materials[nome].node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs
def brilho(nome, forca, cor=None):
    I = bsdf(nome); I['Emission Strength'].default_value = forca
    if cor: I['Emission Color'].default_value = (*cor, 1)

def objeto(nome, vs, fs, m, pai=None, uv=None, suave=False):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(m)
    if suave: me.polygons.foreach_set('use_smooth', [True] * len(fs))
    if uv:
        for k, dados in uv.items():
            l = me.uv_layers.new(name=k)
            for p in me.polygons:
                for li in p.loop_indices: l.data[li].uv = dados[me.loops[li].vertex_index]
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.parent = pai; return o

# ------------------------------------------------ materiais
def materiais():
    R = {}
    def asfalto(nt):
        tc = no(nt, 'TexCoord'); gr = no(nt, 'TexNoise'); gr.inputs['Scale'].default_value = 130; gr.inputs['Detail'].default_value = 4; po = no(nt, 'TexNoise'); po.inputs['Scale'].default_value = .55; po.inputs['Detail'].default_value = 5
        mp = no(nt, 'Mapping'); mp.inputs['Scale'].default_value = (.35, 1, 1); nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(tc.outputs['Object'], gr.inputs['Vector']); nt.links.new(mp.outputs[0], po.inputs['Vector'])
        seco = no(nt, 'MapRange', interpolation_type='SMOOTHSTEP'); nt.links.new(po.outputs[0], seco.inputs[0]); seco.inputs[1].default_value = .44; seco.inputs[2].default_value = .60     # 0 = poça
        b = no(nt, 'BsdfPrincipled'); b.inputs['Base Color'].default_value = (.012, .013, .016, 1); b.inputs['IOR'].default_value = 1.5
        nt.links.new(conta(nt, 'MULTIPLY_ADD', seco.outputs[0], .20, .035), b.inputs['Roughness'])
        on = no(nt, 'TexNoise'); on.inputs['Scale'].default_value = 9; nt.links.new(tc.outputs['Object'], on.inputs['Vector'])
        h = conta(nt, 'ADD', conta(nt, 'MULTIPLY', gr.outputs[0], conta(nt, 'MULTIPLY_ADD', seco.outputs[0], .9, .03)), conta(nt, 'MULTIPLY', on.outputs[0], .10))
        bp = no(nt, 'Bump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .012; nt.links.new(h, bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal']); return b.outputs[0]
    R['asfalto'] = shader('f_asfalto', asfalto)
    def simples(cor, rug, metal=0., em=0.):
        def f(nt):
            b = no(nt, 'BsdfPrincipled'); b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rug; b.inputs['Metallic'].default_value = metal
            b.inputs['Emission Color'].default_value = (*cor, 1); b.inputs['Emission Strength'].default_value = em; return b.outputs[0]
        return f
    R['tinta'] = shader('f_tinta', simples((.55, .55, .52), .18)); R['amarela'] = shader('f_amarela', simples((.6, .36, .03), .18)); R['mato'] = shader('f_mato', simples((.006, .009, .008), .6)); R['guarda'] = shader('f_guarda', simples((.3, .31, .33), .3, 1.))
    R['poste'] = shader('f_poste', simples((1, .55, .2), .3, 0, 60)); R['bokeh1'] = shader('f_b1', simples((1, .5, .18), .3, 0, 14)); R['bokeh2'] = shader('f_b2', simples((.6, .8, 1), .3, 0, 10)); R['bokeh3'] = shader('f_b3', simples((1, .1, .05), .3, 0, 10))
    R['arco'] = shader('f_arco', simples((.14, .38, 1), .3, 0, 26)); R['branco'] = shader('f_branco', simples((.8, .9, 1), .3, 0, 60))
    def agua(nt):
        fr = no(nt, 'Fresnel'); fr.inputs[0].default_value = 1.7; g = no(nt, 'BsdfGlossy'); g.inputs['Roughness'].default_value = .04; tr = no(nt, 'BsdfTransparent'); tr.inputs[0].default_value = (.93, .95, 1, 1); mx = no(nt, 'MixShader')
        nt.links.new(fr.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(g.outputs[0], mx.inputs[2]); return mx.outputs[0]
    R['agua'] = shader('f_agua', agua)
    def chuva(nt):
        t = no(nt, 'BsdfTranslucent'); d = no(nt, 'BsdfDiffuse'); t.inputs[0].default_value = d.inputs[0].default_value = (.85, .92, 1, 1); a = no(nt, 'AddShader'); nt.links.new(t.outputs[0], a.inputs[0]); nt.links.new(d.outputs[0], a.inputs[1])
        tr = no(nt, 'BsdfTransparent'); mx = no(nt, 'MixShader'); mx.inputs[0].default_value = .8; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(a.outputs[0], mx.inputs[2]); return mx.outputs[0]
    R['chuva'] = shader('f_chuva', chuva)
    def carta(nt):     # comum às cartas: u em -1..1, v em 0..1, semente
        uv = no(nt, 'UVMap', uv_map='uv'); s = no(nt, 'UVMap', uv_map='semente'); a = no(nt, 'SeparateXYZ'); b = no(nt, 'SeparateXYZ'); nt.links.new(uv.outputs[0], a.inputs[0]); nt.links.new(s.outputs[0], b.inputs[0])
        u = conta(nt, 'MULTIPLY_ADD', a.outputs[0], 2, -1); return u, a.outputs[1], b.outputs[0], b.outputs[1]
    def ruido(nt, x, y, z, esc, det=3):
        c = no(nt, 'CombineXYZ')
        for i, k in enumerate((x, y, z)): nt.links.new(k, c.inputs[i])
        n = no(nt, 'TexNoise'); n.inputs['Scale'].default_value = esc; n.inputs['Detail'].default_value = det; nt.links.new(c.outputs[0], n.inputs['Vector']); return n.outputs[0]
    def nevoa(dens, emite=None):
        def f(nt):
            u, v, s, o = carta(nt); w = conta(nt, 'MULTIPLY_ADD', v, 2, -1); r = conta(nt, 'SQRT', conta(nt, 'ADD', conta(nt, 'MULTIPLY', u, u), conta(nt, 'MULTIPLY', w, w)))
            q = conta(nt, 'SUBTRACT', 1, r, lim=True); q = conta(nt, 'MULTIPLY', conta(nt, 'POWER', q, 1.4), conta(nt, 'MULTIPLY_ADD', ruido(nt, u, w, conta(nt, 'MULTIPLY', s, 40), 1.6, 5), 2.6, -.75, True))
            al = conta(nt, 'MULTIPLY', conta(nt, 'MULTIPLY', q, dens), o, lim=True); tr = no(nt, 'BsdfTransparent'); mx = no(nt, 'MixShader'); nt.links.new(al, mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1])
            if emite: e = no(nt, 'Emission'); e.inputs[0].default_value = (*emite[:3], 1); e.inputs[1].default_value = emite[3]
            else:
                e = no(nt, 'AddShader'); 
                for i, k in enumerate(('BsdfDiffuse', 'BsdfTranslucent')): d = no(nt, k); d.inputs[0].default_value = (.5, .54, .6, 1); nt.links.new(d.outputs[0], e.inputs[i])
            nt.links.new(e.outputs[0], mx.inputs[2]); return mx.outputs[0]
        return f
    R['nevoa'] = shader('f_nevoa', nevoa(.55)); R['vapor'] = shader('f_vapor', nevoa(.5, (.20, .45, 1, .9))); R['halo'] = shader('f_halo', nevoa(.8, (.28, .52, 1, 2.6)))
    def fogo(nt):
        u, v, s, o = carta(nt); n = ruido(nt, conta(nt, 'MULTIPLY', u, .8), conta(nt, 'SUBTRACT', v, conta(nt, 'MULTIPLY', o, 3)), conta(nt, 'MULTIPLY', s, 60), 2.3, 4)
        uu = conta(nt, 'ABSOLUTE', conta(nt, 'ADD', u, conta(nt, 'MULTIPLY', conta(nt, 'SUBTRACT', n, .5), conta(nt, 'MULTIPLY_ADD', v, 2.6, .5))))
        larg = conta(nt, 'MULTIPLY', conta(nt, 'POWER', conta(nt, 'SUBTRACT', 1, v, lim=True), .9), .62); f_ = conta(nt, 'MULTIPLY', conta(nt, 'SUBTRACT', larg, uu), 2.2, lim=True)
        rp = no(nt, 'ValToRGB'); nt.links.new(f_, rp.inputs[0]); e = rp.color_ramp.elements; e[0].position = 0; e[0].color = (.6, .03, .0, 1); e[1].position = .9; e[1].color = (1, .62, .22, 1); k = e.new(.35); k.color = (1, .17, .015, 1)
        em = no(nt, 'Emission'); nt.links.new(rp.outputs[0], em.inputs[0]); nt.links.new(conta(nt, 'MULTIPLY_ADD', f_, 3.6, .9), em.inputs[1]); tr = no(nt, 'BsdfTransparent'); mx = no(nt, 'MixShader')
        nt.links.new(conta(nt, 'MULTIPLY', conta(nt, 'MULTIPLY', f_, 3.2, lim=True), conta(nt, 'MULTIPLY', v, 5, lim=True)), mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); return mx.outputs[0]
    R['fogo'] = shader('f_fogo', fogo)
    return R

# ------------------------------------------------ cenário
def estrada(R):
    def plano(n, x0, x1, y0, y1, z, m): return objeto(n, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [[0, 1, 2, 3]], R[m])
    plano('Asfalto', -400, 600, -9, 5.6, 0, 'asfalto'); plano('Mato', -400, 600, -200, -9, -.05, 'mato'); plano('Mato2', -400, 600, 5.6, 200, -.05, 'mato')
    for y in (2.9, -6.6): plano('Borda', -400, 600, y - .06, y + .06, .003, 'tinta')
    vs = []; fs = []
    for i in range(-50, 90):
        n = len(vs); x = i * 6; vs += [(x, -1.90, .003), (x + 2.6, -1.90, .003), (x + 2.6, -1.78, .003), (x, -1.78, .003)]; fs.append([n, n + 1, n + 2, n + 3])
    objeto('Faixas', vs, fs, R['amarela'])
    for y in (-8.2, 5.0):      # guard-rail
        pf = [(.0, .45), (.05, .50), (.0, .56), (.0, .60), (.05, .66), (.0, .72)]; objeto('Guarda', [(x, y + a, z) for x in (-400, 600) for a, z in pf], [[i, i + 1, 6 + i + 1, 6 + i] for i in range(5)], R['guarda'])
        vs = []; fs = []
        for i in range(-60, 90):
            n = len(vs); x = i * 4; vs += [(x + a, y + b, z) for z in (0, .7) for a, b in ((0, 0), (.1, 0), (.1, .1), (0, .1))]; fs += [[n, n+1, n+5, n+4], [n+1, n+2, n+6, n+5], [n+2, n+3, n+7, n+6], [n+3, n, n+4, n+7]]
        objeto('Mourao', vs, fs, R['guarda'])
    rd = random.Random(3); vs = []; fs = []       # linha de árvores
    for s in (1, -1):
        for i in range(260):
            x = -390 + i * 3.8 + rd.uniform(-1, 1); y = s * rd.uniform(16, 34); h = rd.uniform(5, 13); r = h * .2; n = len(vs); vs += [(x + math.cos(a) * r, y + math.sin(a) * r, .2) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.24)] + [(x, y, h)]; fs += [[n + k, n + (k + 1) % 6, n + 6] for k in range(6)]
    objeto('Arvores', vs, fs, R['mato'])
    for nome, q in (('bokeh1', 80), ('bokeh2', 34), ('bokeh3', 16)):        # cidade ao longe
        vs = []; fs = []
        for _ in range(q):
            a = rd.uniform(0, 2 * math.pi); d = rd.uniform(150, 260); c = V((math.cos(a) * d, math.sin(a) * d, rd.uniform(3, 13))); r = rd.uniform(.12, .3); n = len(vs)
            vs += [c + V(p) * r for p in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]; fs += [[n+a_, n+b_, n+c_] for a_, b_, c_ in ((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
        objeto(nome, vs, fs, R[nome])
def postes(R, x0):
    for i in range(-3, 6):
        x = x0 + i * 22 + 7
        if i % 2 == 0: postes_dir(R, x - 4)
        objeto('Poste', [(x - .06, 5.7, 0), (x + .06, 5.7, 0), (x + .04, 5.7, 7), (x - .04, 5.7, 7)], [[0, 1, 2, 3]], R['guarda']); objeto('Braco', [(x - .05, 5.7, 6.9), (x + .05, 5.7, 6.9), (x + .05, 3.6, 7.2), (x - .05, 3.6, 7.2)], [[0, 1, 2, 3]], R['guarda'])
        objeto('Lampada', [(x - .15, 3.4, 7.15), (x + .15, 3.4, 7.15), (x + .15, 4.0, 7.12), (x - .15, 4.0, 7.12)], [[0, 1, 2, 3]], R['poste'])
        l = bpy.data.lights.new('Pl', 'SPOT'); l.energy = 900; l.color = (1, .56, .22); l.spot_size = 2.0; l.spot_blend = .8; l.shadow_soft_size = .2; o = bpy.data.objects.new('Pl', l); o.location = (x, 3.7, 7.05); bpy.context.scene.collection.objects.link(o)

def postes_dir(R, x):
    objeto('Poste', [(x - .06, -9.2, 0), (x + .06, -9.2, 0), (x + .04, -9.2, 7), (x - .04, -9.2, 7)], [[0, 1, 2, 3]], R['guarda']); objeto('Lampada', [(x - .15, -7.9, 6.95), (x + .15, -7.9, 6.95), (x + .15, -7.3, 6.98), (x - .15, -7.3, 6.98)], [[0, 1, 2, 3]], R['poste']); objeto('Braco', [(x - .05, -9.2, 6.9), (x + .05, -9.2, 6.9), (x + .05, -7.4, 7.1), (x - .05, -7.4, 7.1)], [[0, 1, 2, 3]], R['guarda'])
    l = bpy.data.lights.new('Pl', 'SPOT'); l.energy = 900; l.color = (1, .56, .22); l.spot_size = 2.0; l.spot_blend = .8; l.shadow_soft_size = .2; o = bpy.data.objects.new('Pl', l); o.location = (x, -7.6, 6.9); bpy.context.scene.collection.objects.link(o)

def chuva(R, cam, vel, u, n=4200):
    """gotas presas ao mundo, caindo a 9 m/s; o borrão de movimento faz o risco. Bloco 7x7x6 m repetido em volta da câmera"""
    rd = random.Random(11); vs = []; fs = []
    for _ in range(n):
        c = V((rd.uniform(0, 7), rd.uniform(0, 7), rd.uniform(0, 6))); r = rd.uniform(.0015, .0034); h = rd.uniform(.02, .05); k = len(vs)
        vs += [c + V((r, 0, 0)), c + V((-r * .5, r * .87, 0)), c + V((-r * .5, -r * .87, 0)), c + V((0, 0, h)), c - V((0, 0, h * .4))]; fs += [[k, k+1, k+3], [k+1, k+2, k+3], [k+2, k, k+3], [k+1, k, k+4], [k+2, k+1, k+4], [k, k+2, k+4]]
    me = bpy.data.meshes.new('gotas'); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(R['chuva']); pai = bpy.data.objects.new('Chuva', None); bpy.context.scene.collection.objects.link(pai)
    a, b = math.floor((cam.x - 14) / 7), math.floor((cam.x + 14) / 7)
    for i in range(a, b + 1):
        for j in range(-2, 2):
            for k in range(-1, 2): o = bpy.data.objects.new('ch', me); o.location = (i * 7, cam.y + j * 7, k * 6); o.parent = pai; o.visible_shadow = False; bpy.context.scene.collection.objects.link(o)
    return pai

def gotas_lataria(R, corpo, n, foco=None, raio=1.2):
    """gotas paradas em cima do aço e dos vidros; concentra onde a câmera olha"""
    rd = random.Random(5); T = []; tot = 0
    for nome in ('Carroceria', 'Porta_E', 'Porta_D', 'Saidas_de_ar', 'Motor_e_Mr_Fusion', 'Traseira', 'Frente'):
        o = bpy.data.objects[nome]; W = o.matrix_world; me = o.data; ok = {i for i, m in enumerate(me.materials) if m.name in ('aco', 'vidro', 'aco2', 'chapa', 'plastico', 'preto')}
        for p in me.polygons:
            if p.material_index not in ok or p.area < 2e-6: continue
            c = W @ p.center; nn = (W.to_3x3() @ p.normal).normalized()
            if nn.z < -.15 or c.z < .2: continue
            fora = nn.z > .25 or nn.y * c.y > 0 or (nn.x * c.x > 0 and abs(c.x) > 1.6)
            if not fora: continue
            pe = p.area * (1 if not foco else math.exp(-((c - V(foco)).length / raio) ** 2)); tot += pe; T.append((tot, o, p, nn))
    import bisect; cu = [t[0] for t in T]; ico = bpy.data.meshes.new('ico'); import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); iv = [v.co.copy() for v in bm.verts]; if_ = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); vs = []; fs = []
    for _ in range(n):
        _, o, p, nn = T[min(len(T) - 1, bisect.bisect(cu, rd.random() * tot))]; q = [o.data.vertices[i].co for i in p.vertices]; a, b = rd.random(), rd.random(); k = rd.randrange(1, len(q) - 1)
        if a + b > 1: a, b = 1 - a, 1 - b
        c = o.matrix_world @ (q[0] + (q[k] - q[0]) * a + (q[k + 1] - q[0]) * b); r = min(.0075, .0016 * math.exp(rd.gauss(0, .55))); z = nn; x = z.orthogonal().normalized(); y = z.cross(x); al = 1 + (1 - abs(nn.z)) * rd.random() * .8; b0 = len(vs)
        desce = V((0, 0, -1)) - z * z.dot(V((0, 0, -1))); d = desce.normalized() if desce.length > .1 else x; e = z.cross(d)
        vs += [c + d * v.x * r * al + e * v.y * r + z * (v.z * r * .5) for v in iv]; fs += [[b0 + i for i in f] for f in if_]
    return objeto('Gotas', vs, fs, R['agua'], corpo, suave=True)

def cartas(nome, itens, cam, m, pai=None, vertical=False):
    """cartas viradas para a câmera: (centro, larg, alt, semente, opacidade)"""
    vs = []; fs = []; uv = []; se = []
    for c, w, h, s, o in itens:
        c = V(c); d = (cam - c); d.z = 0 if vertical else d.z; d.normalize(); x = V((0, 0, 1)).cross(d).normalized(); y = V((0, 0, 1)) if vertical else d.cross(x); n = len(vs)
        vs += [c - x * w / 2 - y * h / 2, c + x * w / 2 - y * h / 2, c + x * w / 2 + y * h / 2, c - x * w / 2 + y * h / 2]; fs.append([n, n+1, n+2, n+3]); uv += [(0, 0), (1, 0), (1, 1), (0, 1)]; se += [(s, o)] * 4
    ob = objeto(nome, vs, fs, m, pai, {'uv': uv, 'semente': se}); ob.visible_shadow = False; return ob

def espirro(R, raiz, cam, x, y, forca, v, seed=1):
    """água jogada para trás pelo pneu: gotas balísticas + névoa"""
    rd = random.Random(seed); vs = []; fs = []; vel = []; ang = lambda: rd.uniform(math.radians(8), math.radians(58)); V0 = 7.5
    for _ in range(int(2600 * forca)):
        a = ang(); q = rd.uniform(.5, 1.1) * V0; t = rd.random() ** 1.3 * .42; ly = rd.gauss(0, .10); vv = V((-math.cos(a) * q, ly * 9 + rd.gauss(0, .35), math.sin(a) * q)); p = V((x - .10, y + ly, .02)) + vv * t + V((0, 0, -4.9 * t * t))
        if p.z < 0: continue
        r = rd.uniform(.0012, .0045) * (1.3 - t); vv = vv + V((0, 0, -9.8 * t)); d = vv.normalized(); e = d.orthogonal().normalized(); g = d.cross(e); L = r * rd.uniform(2, 7); k = len(vs)
        vs += [p + e * r, p + g * r, p - e * r, p - g * r, p + d * L, p - d * L]; fs += [[k+a_, k+b_, k+c_] for a_, b_, c_ in ((0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5))]; vel += [vv] * 6
    o = objeto('Espirro', vs, fs, R['chuva'], raiz); a = o.data.attributes.new('velocity', 'FLOAT_VECTOR', 'POINT')
    for i, w in enumerate(vel): a.data[i].vector = w
    cartas('Nevoa', [((x - .15 - k * .11 * (1 + v / 25), y + rd.gauss(0, .06 + k * .012), .10 + k * .035 + rd.uniform(0, .10)), .35 + k * .055, .30 + k * .05, rd.random(), forca * max(.12, .9 - k * .035)) for k in range(24)], cam, R['nevoa'], raiz)

def raio(rd, a, b, tort=.13, n=6):
    P = [V(a), V(b)]
    for _ in range(n):
        Q = [P[0]]
        for p, q in zip(P, P[1:]): d = (q - p).length; Q += [(p + q) / 2 + V((rd.gauss(0, 1), rd.gauss(0, 1), rd.gauss(0, 1))) * d * tort, q]
        P = Q
    return P
def arcos(R, raiz, q, seed=2, grosso=1.):
    """raios azuis abraçando a frente e correndo para trás pelos lados"""
    rd = random.Random(seed); g = base.Grupo('arcos_tmp')
    ponto = lambda: (lambda y: V((2.22 - .30 * (abs(y) / .95) ** 3, y, rd.uniform(.22, .72))))(rd.uniform(-.95, .95))
    for i in range(q):
        if rd.random() < .6: a = ponto(); b = a + V((rd.uniform(-.1, .25), rd.gauss(0, .28), rd.gauss(0, .16)))
        else: s = rd.choice((1, 1, -1)); a = V((rd.uniform(-1.8, 1.9), s * .97, rd.uniform(.3, .8))); b = a + V((-rd.uniform(.3, .9), s * rd.uniform(0, .15), rd.gauss(0, .18)))
        g.varre(raio(rd, a, b), [(math.cos(k * 1.571) * .0013 * grosso, math.sin(k * 1.571) * .0013 * grosso) for k in range(4)], 'x')
    ob = objeto('Arcos', g.v, g.f, R['arco'], raiz); del base.Grupo.todos['arcos_tmp']; ob.visible_shadow = False

def digitos(num):
    ob = bpy.data.objects['Velocimetro']; me = ob.data; g = base.Grupo('v_tmp'); T = base.quadro((.42, .245, .832), (0, -1, 0), (0, 0, 1)) @ M.Translation((0, 0, .0262))
    for k, c in enumerate(num): interior.digito(g, T, k * .017, 0, .009, .015, c, 'D_verm')
    n = objeto('Veloc2', g.v, g.f, bpy.data.materials['D_verm'], ob.parent); n.data.materials.clear()
    for m in g.mats: n.data.materials.append(bpy.data.materials[m])
    n.data.polygons.foreach_set('material_index', g.m); ob.hide_render = True; del base.Grupo.todos['v_tmp']

def fogo(R, cam, x0=-5.0, x1=42, seed=4):
    rd = random.Random(seed); it = []; x = x1
    for y in (-.80, .80):
        x = x1
        while x > x0:
            d = max(0, x - x0); h = rd.uniform(.28, .62) * (1 + .15 * math.sin(x * 2.1)); w = h * rd.uniform(.7, 1.0); it.append(((x, y + rd.gauss(0, .05), h / 2 - .02), w, h, rd.random(), rd.random())); x -= rd.uniform(.07, .15) * (1 + d / 28)
    it.sort(key=lambda i: -(V(i[0]) - cam).length); cartas('Fogo', it, cam, R['fogo'], vertical=True)
    for x in range(2, 42, 4):
        l = bpy.data.lights.new('lf', 'POINT'); l.energy = 7; l.color = (1, .36, .08); l.shadow_soft_size = .4; o = bpy.data.objects.new('lf', l); o.location = (x, 0, .45); bpy.context.scene.collection.objects.link(o)
    cartas('Fumaca', [((x, rd.uniform(-1.3, 1.3), rd.uniform(.5, 1.6)), 1.8, 1.5, rd.random(), .30) for x in range(-1, 40, 2)], cam, R['nevoa'])

# ------------------------------------------------ um plano
def monta(nome, u=.5, anima=False):
    """anima=True deixa água, raios, fogo, câmera e chuva para o animar.py"""
    p = P[nome]; bpy.ops.wm.open_mainfile(filepath=os.path.join(MOD, 'delorean.blend')); sc = bpy.context.scene; base.Grupo.todos.clear()
    for o in list(bpy.data.collections['Palco'].objects): bpy.data.objects.remove(o)
    R = materiais(); raiz = bpy.data.objects['DeLorean']; corpo = bpy.data.objects['Corpo']; sc.render.fps = FPS; bpy.context.view_layer.update()
    bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.010, .017, .034, 1); bg.inputs[1].default_value = .55
    for m in ('aco', 'aco2', 'plastico'): I = bsdf(m); I['Coat Weight'].default_value = .8; I['Coat Roughness'].default_value = .03     # lataria molhada
    estrada(R); cam_l = V(p['cam'])
    dentro = nome in ('5', '6', '7'); fora = nome == '11b'
    # luzes do carro
    aceso = nome != '1'; brilho('L_verm', 9 if aceso else 5); brilho('L_ambar', .5); brilho('L_re', .15); brilho('farol', 0 if nome == '1' else 9, (1, .93, .8)); brilho('D_verm', 6); brilho('fluxo', p.get('fl', 14)); brilho('faixa', p.get('g', 0), AZUL); brilho('turbina', p.get('tb', 0), AZUL); brilho('laranja', .0)
    if dentro: brilho('C_verm', 4); brilho('C_verde', 3); brilho('C_amb', 3); brilho('D_branco', .7)
    if fora:
        for o in list(bpy.data.collections['DeLorean'].objects): o.hide_render = True
        if not anima: fogo(R, cam_l)
    else:
        if nome != '1':
            for s in (1, -1):
                l = bpy.data.lights.new('fr', 'SPOT'); l.energy = 420; l.color = (1, .92, .78); l.spot_size = .85; l.spot_blend = .7; l.shadow_soft_size = .06; o = bpy.data.objects.new('fr', l); o.visible_glossy = False; sc.collection.objects.link(o); o.parent = raiz; o.location = (2.24, s * .62, .56); o.rotation_euler = V((1, 0, -.07)).to_track_quat('-Z', 'Y').to_euler()
        foco = {'1': None, '3': (0, .9, .7), '4': (1.8, 0, .6), '8': (-1.8, .5, 1), '9': (.8, .6, .7), '10': (1.4, .9, .6), '2': (-2, 0, .7)}.get(nome)
        if not dentro and nome != '11a': gotas_lataria(R, corpo, 16000 if foco else 9000, foco, 1.1)
        if p.get('spray') and not anima:
            vv = p['v']
            espirro(R, raiz, cam_l, -1.16, .80, p['spray'], vv, 1)
            if nome != '1': espirro(R, raiz, cam_l, -1.16, -.80, p['spray'], vv, 2); espirro(R, raiz, cam_l, 1.25, .80, p['spray'] * .5, vv, 3)
        if p.get('arco') and not anima: arcos(R, raiz, p['arco'], grosso=2.4 if nome == '11a' else 1)
        rd = random.Random(8)
        if p.get('tb'):
            for s in (1, -1):
                l = bpy.data.lights.new('tb', 'AREA'); l.energy = 5; l.size = .28; l.color = (.10, .34, 1); o = bpy.data.objects.new('tb', l); sc.collection.objects.link(o); o.parent = raiz; o.location = (-2.16, s * .485, .95); o.rotation_euler = V((-1, 0, -.1)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
        if p.get('vapor') and not anima: cartas('Vapor', [((-2.12 - k * .055, s * .485 + rd.gauss(0, .03 + k * .010), .93 + rd.gauss(0, .10) + k * .010), .22 + k * .03, .20 + k * .028, rd.random(), max(.05, .75 - k * .03)) for s in (1, -1) for k in range(24)], cam_l, R['vapor'], raiz)
        if p.get('g', 0) > 10:
            for s in (1, -1):
                for x in (1.25, -1.16): l = bpy.data.lights.new('gl', 'POINT'); l.energy = p['g'] * 1.6; l.color = (.2, .5, 1); l.shadow_soft_size = .3; o = bpy.data.objects.new('gl', l); sc.collection.objects.link(o); o.parent = raiz; o.location = (x, s * 1.25, .55)
            l = bpy.data.lights.new('gf', 'POINT'); l.energy = p['g'] * 5; l.color = (.3, .58, 1); l.shadow_soft_size = .3; o = bpy.data.objects.new('gf', l); o.visible_glossy = False; sc.collection.objects.link(o); o.parent = raiz; o.location = (2.6, 0, .35)
        if p.get('clarao'):
            if not anima: cartas('Halo', [((2.5, 0, .62), 2.6, 2.0, .3, 1), ((2.45, 0, .62), 1.5, 1.2, .6, 1), ((2.4, 0, .62), 6.5, 4.5, .1, .35)], cam_l, R['halo'], raiz)
            l = bpy.data.lights.new('cl', 'POINT'); l.energy = 420; l.color = (.6, .78, 1); l.shadow_soft_size = .5; o = bpy.data.objects.new('cl', l); o.visible_glossy = False; sc.collection.objects.link(o); o.parent = raiz; o.location = (3.0, 0, .8)
        if p.get('mph') and not anima: digitos(str(p['mph']))
    if p.get('poste'): postes(R, 0)
    # luzes de cinema presas ao carro
    for loc, al, tam, w, cor in p['luz']:
        l = bpy.data.lights.new('cin', 'AREA'); l.energy = w; l.size = tam; l.color = cor; o = bpy.data.objects.new('cin', l); sc.collection.objects.link(o); o.parent = raiz; o.location = loc; o.rotation_euler = (V(al) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = not dentro
        o.visible_camera = False
    ce = bpy.data.lights.new('ceu', 'AREA'); ce.energy = 95 if not fora else 40; ce.size = 9; ce.color = (.45, .62, 1); o = bpy.data.objects.new('ceu', ce); sc.collection.objects.link(o); o.parent = raiz; o.location = (-2, 0, 8); o.visible_camera = False
    if anima: return sc, R, raiz, corpo
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c; c.parent = raiz; c.location = cam_l; al = V(p['alvo']); c.rotation_euler = (al - cam_l).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = p['lente']; c.data.clip_start = .02; c.data.dof.use_dof = True; c.data.dof.focus_distance = (al - cam_l).length * (1 if nome != '11b' else .5); c.data.dof.aperture_fstop = p['f']; c.data.clip_end = 900
    if not dentro: ch = chuva(R, cam_l, p['v'], u)
    # movimento: três quadros em volta do instante, para o borrão sair certo
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    for f in (0, 1, 2):
        dt = (f - 1) / FPS; raiz.location.x = p['v'] * dt; raiz.keyframe_insert('location', frame=f)
        for o in bpy.data.objects:
            if o.name.startswith('Giro_'):
                w = (p['giro'] if 'giro' in p and 'Tras' in o.name else p['v'] / .325); o.rotation_euler.y = w * dt; o.keyframe_insert('rotation_euler', frame=f)
        if not dentro: ch.location.z = -9 * dt; ch.location.x = -1.2 * dt; ch.keyframe_insert('location', frame=f)
    sc.frame_set(1); return sc

def pos(arq, forca=1., branco=0., escuro=0., gr=1):
    """brilho em volta das luzes, vinheta e um pouco de grão"""
    import numpy as np; from PIL import Image, ImageFilter
    im = Image.open(arq).convert('RGB'); a = np.asarray(im, float) / 255; lum = a.max(2, keepdims=True); q = Image.fromarray((np.clip(a * np.clip((lum - .62) / .38, 0, 1), 0, 1) * 255).astype('uint8')); w, h = im.size; b = 0
    for r, k in ((.006, .5), (.02, .42), (.06, .38)): b = b + np.asarray(q.filter(ImageFilter.GaussianBlur(w * r)), float) / 255 * k * forca
    a = 1 - (1 - a) * (1 - np.clip(b, 0, 1)); y, x = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; a *= (1 - .28 * np.clip(x * x * .6 + y * y * .7 - .25, 0, 1))[..., None]; a = (a + (np.array([.93, .97, 1.]) - a) * branco) * (1 - escuro); a += np.random.default_rng(gr).normal(0, .010, (h, w, 1)); Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(arq)

if __name__ == '__main__':
    out, pl = sys.argv[1], sys.argv[2].split(','); w = int(sys.argv[3]) if len(sys.argv) > 3 else 360; sm = int(sys.argv[4]) if len(sys.argv) > 4 else 24
    for n in pl:
        sc = monta(n); r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 8; sc.cycles.transparent_max_bounces = 48; sc.cycles.sample_clamp_indirect = 6; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
        r.use_motion_blur = True; r.motion_blur_shutter = .5; r.motion_blur_position = 'START'; r.resolution_x = w; r.resolution_y = w * 16 // 9; r.resolution_percentage = 100; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
        r.filepath = os.path.join(out, f'p{n}.png'); bpy.ops.render.render(write_still=True); pos(r.filepath)
