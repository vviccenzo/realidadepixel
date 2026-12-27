"""Anima a curta "88".   python animar.py <pasta> <cortes: 0,1,2 ou todos> [largura] [amostras] [passo] [quadros: f0-f1 do corte]
Grava <pasta>/q00000.png com a numeração do filme inteiro (24 q/s). Quadro já pronto é pulado: dá para parar e retomar."""
import sys, os, math, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from filme import *
from mathutils import noise
from mathutils.bvhtree import BVHTree

lim = lambda x, a=0., b=1.: max(a, min(b, x))
def rampa(u, a, b): x = lim((u - a) / (b - a)); return x * x * (3 - 2 * x)
def mix(a, b, k): return V(a).lerp(V(b), k)
# (plano, duração s, extras). O roteiro está em docs/roteiros/delorean-88.md
CORTES = [('1', 2.5, {}), ('2', 1.5, {}), ('3', 1.5, {}), ('4', 1.5, {}), ('5', 2., {}), ('6', 1., dict(n0=55, n1=65)), ('7', 3., {}), ('8', 2.5, {}), ('9', 2.5, {}),
          ('10', 11/24, {}), ('7', 8/24, dict(rapido=1)), ('6', 8/24, dict(n0=86, n1=86)), ('8', 7/24, dict(rapido=1)), ('9', 7/24, dict(rapido=1)), ('6', 7/24, dict(n0=87, n1=87)),
          ('6', .5, dict(n0=88, n1=88)), ('11a', 1., {}), ('11b', 3.5, {})]
INI = [0]
for c in CORTES: INI.append(INI[-1] + round(c[1] * FPS))

def vel(pl, u, d, ex):
    """velocidade do carro (m/s) dentro do corte"""
    if pl == '1': return 5 * rampa(u, 1.5, 2.6)
    if pl == '2': return 1.5 + 9 * rampa(u, .2, 1.5)
    if pl == '11b': return 0
    return P[pl]['v'] * (.93 + .1 * u / d)
def giro_tras(pl, u, v): return 46 * rampa(u, .75, 1.35) if pl == '1' else v / .33

def camera(pl, u, d, ex):
    """(posição, alvo, lente, presa ao carro?, tremor)"""
    p = P[pl]; c, a, l = V(p['cam']), V(p['alvo']), p['lente']; k = u / d; s = rampa(u, 0, d)
    if ex.get('rapido'):
        if pl == '7': return mix((-.10, .02, .75), (-.22, .01, .745), k), a, l, True, .004
        if pl == '9': return mix((4.9, 1.9, .42), (4.4, 1.6, .40), k), V((.9, 0, .66)), 32, True, .05
        return mix((-3.4, 1.2, 1.25), (-3.15, 1.05, 1.2), k), a, l, True, .03
    if pl == '1': return mix((-2.62, 1.78, .20), (-2.42, 1.62, .15), s), a, l, True, .004 + .016 * rampa(u, .75, 1.3)
    if pl == '2': return mix((-5.2, -1.05, .46), (-4.9, -.9, .50), s), a, l, False, .012
    if pl == '3': return mix((2.05, 2.05, .90), (1.05, 2.10, .80), k), mix((-.2, .8, .68), (-1.05, .8, .64), k), l, True, .02
    if pl == '4': return mix((8.6, 1.5, .28), (5.3, 1.05, .32), k), a, l, True, .035
    if pl == '5': return mix((-.27, .05, .82), (-.17, .03, .79), s), a, l, True, .0022
    if pl == '6': return mix(c + V((-.03, .01, .004)), c + V((.02, 0, 0)), k), a, l, True, .0014 + (.0012 if ex.get('n0', 0) > 80 else 0)
    if pl == '7': return mix((.10, .05, .765), (-.17, .01, .745), rampa(u, 0, d * 1.1)), a, l, True, .0016
    if pl == '8': return mix((-3.95, 1.95, 1.50), (-3.45, 1.15, 1.32), s), a, l, True, .02
    if pl == '9': return mix((3.6, 4.6, .60), (5.5, 2.7, .44), s), mix((.0, .1, .74), (.45, .0, .78), s), l, True, .04
    if pl == '10': return mix((2.75, 1.85, .38), (2.5, 1.7, .34), k), a, l, True, .035
    if pl == '11a': return mix((9.0, 2.0, .60), (7.6, 1.7, .56), k), a, l, True, .06
    return mix((-7.2, .20, .66), (-7.6, .22, .86), s), a, l, False, .003

def digi(num, ant={}):
    if ant.get('n') == num: return
    o = bpy.data.objects.get('Veloc2')
    if o: bpy.data.objects.remove(o)
    digitos(str(num)); ant['n'] = num
def tira(*nomes):
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in nomes: me = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me) if me and me.users == 0 else None

VID = .42
def agua(R, raiz, cam, rodas, u, v):
    """jato contínuo: cada gota nasce, voa e renasce; névoa em cartas"""
    vs, fs, vel_, ca = [], [], [], []
    for x, y, f, w in rodas:
        if f <= .01: continue
        for i in range(int(2200 * f)):
            b = random.Random(i * 7919 + int(y * 10) + int(x * 100)); fase = b.random(); n, t = divmod(u / VID + fase, 1); t *= VID; rd = random.Random((i, int(n), int(y * 10), int(x * 100)).__hash__())
            if u - t < w: continue           # antes de a roda girar não há água
            a = rd.uniform(math.radians(8), math.radians(58)); q = rd.uniform(.5, 1.1) * 7.5; ly = rd.gauss(0, .10); vv = V((-math.cos(a) * q, ly * 9 + rd.gauss(0, .35), math.sin(a) * q)); p = V((x - .10, y + ly, .02)) + vv * t + V((0, 0, -4.9 * t * t))
            if p.z < 0 or (p - cam).length < .35: continue
            r = rd.uniform(.0012, .0045) * (1.3 - t); vv = vv + V((0, 0, -9.8 * t)); dd = vv.normalized(); e = dd.orthogonal().normalized(); g = dd.cross(e); L = r * rd.uniform(2, 7); k = len(vs)
            vs += [p + e * r, p + g * r, p - e * r, p - g * r, p + dd * L, p - dd * L]; fs += [[k+a_, k+b_, k+c_] for a_, b_, c_ in ((0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5))]; vel_ += [vv] * 6
        for i in range(24):
            n, t = divmod(u * 1.6 + i / 24, 1); rd = random.Random(i * 31 + int(n) * 977 + int(y * 10))
            if u - t / 1.6 < w: continue
            K = t * 24; c = V((x - .15 - K * .11 * (1 + v / 25), y + rd.gauss(0, .06 + K * .012), .10 + K * .035 + rd.uniform(0, .10))); dist = (c - cam).length
            ca.append((c, .35 + K * .055, .30 + K * .05, rd.random(), f * lim(t * 8) * (1 - t) * .95 * lim((dist - .5) / .9)))
    if vs:
        o = objeto('Espirro', vs, fs, R['chuva'], raiz); a = o.data.attributes.new('velocity', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', [q for w_ in vel_ for q in w_])
    if ca: cartas('Nevoa', ca, cam, R['nevoa'], raiz)

def vapor(R, raiz, cam, u, f):
    it = []
    for s in (1, -1):
        for i in range(26):
            n, t = divmod(u * 1.9 + i / 26, 1); rd = random.Random(i * 13 + int(n) * 101 + (s > 0)); K = t * 26; c = V((-2.12 - K * .065, s * .485 + rd.gauss(0, .03 + K * .010), .93 + rd.gauss(0, .10) + K * .012)); it.append((c, .22 + K * .034, .20 + K * .030, rd.random(), f * .72 * lim(t * 7) * (1 - t) * lim(((c - cam).length - .4) / .8)))
    cartas('Vapor', it, cam, R['vapor'], raiz)

def raios(R, raiz, cam, q, sem, grosso=1.):
    if q < 1: return
    rd = random.Random(sem); g = base.Grupo('arcos_tmp'); ponto = lambda: (lambda y: V((2.22 - .30 * (abs(y) / .95) ** 3, y, rd.uniform(.22, .72))))(rd.uniform(-.95, .95))
    for _ in range(int(q)):
        if rd.random() < .55: a = ponto(); b = a + V((rd.uniform(-.1, .2), rd.gauss(0, .28), rd.gauss(0, .16)))
        else: s = rd.choice((1, 1, -1)); a = V((rd.uniform(-1.8, 1.9), s * .97, rd.uniform(.3, .8))); b = a + V((-rd.uniform(.3, .9), s * rd.uniform(0, .12), rd.gauss(0, .15)))
        L = raio(rd, a, b, .13, 6)
        if min((p - cam).length for p in L) < 1.5: continue
        e = .0013 * grosso * rd.uniform(.5, 1.3); g.varre(L, [(math.cos(k * 1.571) * e, math.sin(k * 1.571) * e) for k in range(4)], 'x')
    if g.f: o = objeto('Arcos', g.v, g.f, R['arco'], raiz); o.visible_shadow = False
    del base.Grupo.todos['arcos_tmp']

def chamas(R, cam, u):
    """acende correndo para longe em 0,35 s, tremula e baixa um pouco com a chuva"""
    rd = random.Random(4); it = []
    for y in (-.80, .80):
        x = 46.
        while x > -6.6:
            h = rd.uniform(.28, .62) * (1 + .15 * math.sin(x * 2.1)); w = h * rd.uniform(.7, 1.); dy = rd.gauss(0, .05); s, o = rd.random(), rd.random(); passo = rd.uniform(.07, .15) * (1 + max(0, x + 5) / 28)
            nasce = (x + 6.6) / 150; k = rampa(u, nasce, nasce + .18) * (1 + .5 * math.exp(-max(0, u - nasce) * 3)) * (1 - .30 * rampa(u, 1.2, 3.5)) * (1 + .16 * math.sin(u * 13 + s * 40)); h *= k
            if k > .03: it.append(((x, y + dy, h / 2 - .03), w * (.6 + .4 * lim(k)), h, s, o + u * .85))
            x -= passo
    it.sort(key=lambda i: -(V(i[0]) - cam).length); cartas('Fogo', it, cam, R['fogo'], vertical=True)
    cartas('Fumaca', [((x + u * .5, rd.uniform(-1.3, 1.3) + .1 * u, rd.uniform(.5, 1.5) + u * .25), 1.8, 1.5, rd.random(), .30 * lim(u * 2)) for x in range(-1, 40, 2)], cam, R['nevoa'])

def escorre(R, corpo, u, ctx={}):
    """gotas que correm para trás na lateral, com o vento"""
    if 'bv' not in ctx:
        vs, fs = [], []
        for n in ('Carroceria', 'Porta_E'):
            o = bpy.data.objects[n]; b = len(vs); vs += [o.matrix_world @ v.co for v in o.data.vertices]; fs += [[b + i for i in p.vertices] for p in o.data.polygons]
        ctx['bv'] = BVHTree.FromPolygons(vs, fs); x0 = bpy.data.objects['DeLorean'].matrix_world.translation.x; ctx['x0'] = x0
    vs, fs = [], []
    for i in range(420):
        b = random.Random(i); vv = b.uniform(.25, 1.1); x = 1.5 - (b.uniform(0, 2.6) + u * vv) % 2.6; z = b.uniform(.32, .98) + .012 * math.sin(x * 9 + i); h = ctx['bv'].ray_cast(V((x + ctx['x0'], 3, z)), V((0, -1, 0)))
        if h[0] is None or h[1].y < .2: continue
        c = h[0] - V((ctx['x0'], 0, 0)); r = b.uniform(.0014, .0034); cd = r * (1.5 + vv * 9); nn = h[1]; d = V((1, 0, 0)); d = (d - nn * nn.dot(d)).normalized(); e = nn.cross(d); k = len(vs); m = 6
        for j in range(m + 1):          # corpo em forma de lágrima: cabeça atrás, rabo na frente
            q = j / m; rr = r * math.sin(math.pi * q ** .55) ; vs += [c + d * cd * (q - .2) + e * math.cos(w) * rr + nn * max(0, math.sin(w)) * rr * .6 for w in [2 * math.pi * z_ / 6 for z_ in range(6)]]
        fs += [[k + j * 6 + a, k + j * 6 + (a + 1) % 6, k + (j + 1) * 6 + (a + 1) % 6, k + (j + 1) * 6 + a] for j in range(m) for a in range(6)]
    objeto('Escorre', vs, fs, R['agua'], corpo, suave=True)

def curva_luz(nome, k, B={}):
    """multiplica as luzes cujo nome começa com 'nome'"""
    for o in bpy.data.objects:
        if o.type == 'LIGHT' and o.name.split('.')[0] == nome:
            if 'b' not in o: o['b'] = o.data.energy
            o.data.energy = o['b'] * k

def corte(ic, out, larg, sm, passo, faixa_q=None):
    pl, dur, ex = CORTES[ic]; N = INI[ic + 1] - INI[ic]; quad = [f for f in range(N) if (INI[ic] + f) % passo == 0 and (not faixa_q or faixa_q[0] <= f <= faixa_q[1]) and not os.path.exists(os.path.join(out, f'q{INI[ic] + f:05d}.png'))]
    if not quad: return
    if ex.get('rapido') and pl == '9': P['9']['f'] = 4
    sc, R, raiz, corpo = monta(pl, anima=True); digi.__defaults__[0].clear(); escorre.__defaults__[0].clear(); p = P[pl]; dentro = pl in '567'
    r = sc.render; r.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; r.use_persistent_data = True; cy.samples = sm; cy.use_denoising = True; cy.max_bounces = 6; cy.transparent_max_bounces = 40; cy.sample_clamp_indirect = 6; cy.caustics_reflective = cy.caustics_refractive = False
    if os.environ.get('GPU'):
        pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = os.environ['GPU']; pr.get_devices()
        for d in pr.devices: d.use = d.type == os.environ['GPU']
        if not any(d.use for d in pr.devices): raise SystemExit('A placa nao apareceu para o Blender em modo ' + os.environ['GPU'])
        cy.device = 'GPU'; import vigia
    r.use_motion_blur = True; r.motion_blur_shutter = .5; r.motion_blur_position = 'START'; r.resolution_x = larg; r.resolution_y = larg * 16 // 9 // 2 * 2; r.resolution_percentage = 100; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    # trajetória quadro a quadro (quadro do Blender = f + 10)
    xs, gt, gd = [0.], [0.], [0.]
    for f in range(N + 2): u = f / FPS; v = vel(pl, u, dur, ex); xs.append(xs[-1] + v / FPS); gt.append(gt[-1] + giro_tras(pl, u, v) / FPS); gd.append(gd[-1] + v / .315 / FPS)
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c; c.rotation_mode = 'QUATERNION'; c.data.clip_start = .02; c.data.clip_end = 900; c.data.dof.use_dof = True; c.data.dof.aperture_fstop = p['f']
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; giros = [o for o in bpy.data.objects if o.name.startswith('Giro_')]; CAM = {}; ch = None
    if not dentro:
        xa = V(p['cam']).x; vai = xs[-1] if camera(pl, 0, dur, ex)[3] else 0; ch = bpy.data.objects.new('Chuva', None); sc.collection.objects.link(ch); tmp = chuva(R, V((xa, p['cam'][1], 0)), 0, 0); me = tmp.children[0].data
        for o in list(tmp.children): bpy.data.objects.remove(o)
        bpy.data.objects.remove(tmp)
        for i in range(math.floor((xa - 14) / 7), math.floor((xa + vai + 14) / 7) + 1):
            for j in range(-2, 2):
                for k in range(0, math.ceil((9 * dur + 8) / 6)): o = bpy.data.objects.new('ch', me); o.location = (i * 7 + 1.2 * dur * .5, p['cam'][1] + j * 7, k * 6); o.parent = ch; o.visible_shadow = False; sc.collection.objects.link(o)
    ant = None
    for f in range(-1, N + 2):
        u = f / FPS; F = f + 10; i = max(0, f); pos_, alvo, lente, presa, tr = camera(pl, max(0, u), dur, ex); raiz.location.x = xs[i] + (0 if f >= 0 else -vel(pl, 0, dur, ex) / FPS); raiz.keyframe_insert('location', frame=F); dx = V((raiz.location.x if presa else 0, 0, 0))
        al = alvo + (V((raiz.location.x * .9, 0, 0)) if pl == '2' else dx); q = u * 7 + ic * 13; trem = V((noise.noise((q, 0, 1)), noise.noise((q, 5, 2)), noise.noise((q, 9, 3)))) * tr; trem2 = V((noise.noise((q * 1.3, 20, 1)), noise.noise((q * 1.3, 25, 2)), noise.noise((q * 1.3, 29, 3)))) * tr
        P0 = pos_ + dx + trem; P0.z = max(.07, P0.z); c.location = P0; Q = (al + trem2 - P0).to_track_quat('-Z', 'Y')
        if ant and ant.dot(Q) < 0: Q.negate()
        ant = Q.copy(); c.rotation_quaternion = Q; c.keyframe_insert('location', frame=F); c.keyframe_insert('rotation_quaternion', frame=F); CAM[f] = (P0 - V((raiz.location.x, 0, 0)), (al - P0).length * (.5 if pl == '11b' else 1), lente)
        for o in giros: g = gt if 'Tras' in o.name else gd; o.rotation_euler.y = g[i] - (0 if f >= 0 else (g[1] - g[0])); o.keyframe_insert('rotation_euler', index=1, frame=F)
        if ch: ch.location = (-1.2 * u, 0, -9 * u); ch.keyframe_insert('location', frame=F)
    if p.get('balanco', 1) and not dentro: pass
    for f in quad:
        if os.environ.get('GPU'): vigia.cuida(os.path.dirname(os.path.abspath(out)))
        t0 = time.time(); u = f / FPS; k = u / dur; sc.frame_set(f + 10); cam, foco, lente = CAM[f]; c.data.lens = lente; c.data.dof.focus_distance = foco; branco = escuro = 0; fr = INI[ic] + f; rd = random.Random(fr // 2); tira('Espirro', 'Nevoa', 'Vapor', 'Arcos', 'Fogo', 'Fumaca', 'Halo', 'Escorre')
        v = vel(pl, u, dur, ex)
        if pl == '1': agua(R, raiz, cam, [(-1.16, .80, .72, .82)], u, v); escuro = 1 - rampa(u, 0, .45)
        if pl == '2':
            on = rampa(u, .16, .22) * (.35 if .24 < u < .30 else 1); brilho('L_verm', .15 + 9 * on); brilho('farol', 9 * on, (1, .93, .8)); curva_luz('fr', on); curva_luz('cin', .30 + .70 * on); agua(R, raiz, cam, [(-1.16, .80, .5, .1), (-1.16, -.80, .5, .1)], u, v)
        if pl == '3': escorre(R, corpo, u)
        if pl == '4': agua(R, raiz, cam, [(-1.16, .80, .5, -9), (-1.16, -.80, .5, -9), (1.25, .80, .3, -9), (1.25, -.80, .3, -9)], u, v)
        if pl == '5':
            for m, a, s in (('C_verm', .35, 4), ('C_verde', .85, 3), ('C_amb', 1.35, 3)): d = u - a; brilho(m, 0 if d < 0 else s * (1 + 1.6 * math.exp(-d * 14)) * (.25 if .06 < d < .11 else 1))
        if pl == '6': digi(round(ex['n0'] + (ex['n1'] - ex['n0']) * k)); brilho('D_verm', 6 + (5 * math.exp(-u * 9) if ex['n0'] > 80 else 0))
        if pl == '7':
            fase = (1.4 * u + 1.05 * u * u) if not ex.get('rapido') else u * 11 + .5; pu = .5 + .5 * math.cos(2 * math.pi * fase + math.pi); pu = pu ** 1.6; fim = rampa(u, .6, dur) if not ex.get('rapido') else 1; brilho('fluxo', .03 + (1.6 + 13 * fim) * pu + 1.2 * fim * fim, (.50, .74, 1)); curva_luz('cin', .55 + .3 * fim); luz_f = bpy.data.lights.get('fluxoL')
            if not luz_f: luz_f = bpy.data.lights.new('fluxoL', 'POINT'); luz_f.color = (.55, .75, 1); luz_f.shadow_soft_size = .02; o = bpy.data.objects.new('fluxoL', luz_f); sc.collection.objects.link(o); o.parent = raiz; o.location = (-.52, 0, .735)
            luz_f.energy = (.1 + .7 * fim) * pu
        if pl == '8':
            on = 1.15 if ex.get('rapido') else rampa(u, .55, 1.5) * (1 if u > 1.2 or rd.random() > .35 else .25); brilho('turbina', 1.7 * on, (.05, .24, 1)); curva_luz('tb', on); brilho('faixa', 1.2 * on, AZUL); vapor(R, raiz, cam, u, on)
            if ex.get('rapido'): raios(R, raiz, cam, 24, fr // 2)
        if pl in ('9', '10', '11a'):
            on = 1 if ex.get('rapido') or pl != '9' else rampa(u, .35, 1.3) * (1 if u > 1.1 or rd.random() > .3 else .3); fl = .8 + .4 * rd.random(); brilho('faixa', p['g'] * on * fl, AZUL); curva_luz('gl', on * fl); curva_luz('gf', on * fl); curva_luz('tb', max(.5, on)); q = p['arco'] * (rampa(u, .9, 2.3) if pl == '9' and not ex.get('rapido') else 1); cresce = rampa(u, 0, .7) if pl == '11a' else 0
            raios(R, raiz, cam, q * (1 + cresce), fr // 2, 1 + 1.4 * (pl == '11a')); agua(R, raiz, cam, [(-1.16, .80, .6, -9), (-1.16, -.80, .5, -9), (1.25, .80, .35, -9)], u, v)
        if pl == '11a':
            e = .5 + 4.5 * rampa(u, 0, .62) ** 2; cartas('Halo', [((2.5, 0, .62), 1.6 * e, 1.25 * e, .3 + u * .1, 1), ((2.45, 0, .62), 1. * e, .8 * e, .6 - u * .1, 1), ((2.4, 0, .62), 4.2 * e, 3. * e, .1, .4)], cam, R['halo'], raiz); curva_luz('cl', .3 + 9 * rampa(u, .1, .7)); branco = rampa(u, .42, .74)
        if pl == '11b': chamas(R, cam, u); curva_luz('lf', rampa(u, 0, .3) * (.85 + .3 * rd.random()) * (1 - .25 * rampa(u, 1.2, 3.5))); branco = 1 - rampa(u, .0, .55); escuro = rampa(u, 3.0, 3.46)
        arq = os.path.join(out, f'q{fr:05d}.png'); r.filepath = arq + '.tmp.png'; bpy.ops.render.render(write_still=True); pos(r.filepath, branco=branco, escuro=escuro, gr=fr); os.replace(r.filepath, arq); print(f'PRONTO {ic}:{pl} {f + 1}/{N} {time.time() - t0:.1f}s', flush=True)

if __name__ == '__main__':
    A = sys.argv; out = A[1]; os.makedirs(out, exist_ok=True); L = int(A[3]) if len(A) > 3 else 1080; sm = int(A[4]) if len(A) > 4 else 64; ps = int(A[5]) if len(A) > 5 else 1; fq = tuple(map(int, A[6].split('-'))) if len(A) > 6 else None
    for i in (range(len(CORTES)) if A[2] == 'todos' else map(int, A[2].split(','))): corte(i, out, L, sm, ps, fq)
