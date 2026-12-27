from base import *
import carroceria as cc

def curva_para(pts, m_, h): return pts

def segue(lado, pts, s, fora, sub=6):
    """pontos (x, z) projetados na lataria, afastados 'fora' metros"""
    c = curva([(x, 0, z) for x, z in pts], sub); return [lado(p.x, p.z, s, fora) for p in c]

def faixa(g, lado, pts, s, larg, r):
    """a faixa de fluxo: dois tubos de aço, cabo preto no meio e abraçadeiras"""
    C = curva([(x, 0, z) for x, z in pts], 8); A = []; B = []; Mm = []
    for i, p in enumerate(C):
        t = (C[min(i + 1, len(C) - 1)] - C[max(i - 1, 0)]).normalized(); n = V((-t.z, 0, t.x)) * larg / 2
        A.append(lado(p.x + n.x, p.z + n.z, s, r)); B.append(lado(p.x - n.x, p.z - n.z, s, r)); Mm.append(lado(p.x, p.z, s, r * .7))
    def liso(P):
        for _ in range(2): P = [P[0]] + [(P[i-1] + P[i] * 2 + P[i+1]) / 4 for i in range(1, len(P) - 1)] + [P[-1]]
        return P
    A, B, Mm = liso(A), liso(B), liso(Mm)
    g.tubo(A, r, 'aco2', n=10, suave=False); g.tubo(B, r, 'aco2', n=10, suave=False); g.tubo(Mm, r * .95, 'faixa', n=8, suave=False)
    for i in range(4, len(C) - 2, 9):
        a, b = A[i], B[i]; d = (b - a).normalized(); t = (A[i + 1] - A[i - 1]).normalized(); T = quadro((a + b) / 2 + t.cross(d) * 0, d, t)
        g.caixa((0, 0, 0), (larg + r * 2.6, .022, r * 2.7), 'chapa', T=T, b=.004)
        for k in (-1, 1): g.cil(T @ V((k * larg * .28, 0, -r * 1.6)), T @ V((k * larg * .28, 0, r * 1.6)), .005, 'cromo', n=8)

def roda(g, br, c, s, r, larg):
    """pneu com sulcos, aro de turbina e o braço dobrável do modo voador (face externa = s*Y)"""
    e = V((0, s, 0)); h = larg / 2; k = r - .325 + .0
    ar = r * .655   # raio do aro
    p = [(ar, -h * .8), (ar + .012, -h * .93), (r - .055, -h), (r - .018, -h * .93), (r - .003, -h * .78)]
    for i in range(5):
        y = -h * .62 + i * h * .31; p += [(r, y - .012), (r, y - .004), (r - .008, y - .003), (r - .008, y + .003), (r, y + .004), (r, y + .012)]
    p += [(r - .003, h * .78), (r - .018, h * .93), (r - .055, h), (ar + .012, h * .93), (ar, h * .8)]
    g.torno(p, c, e, 'borracha', n=72)
    q = e.to_track_quat('Z', 'Y').to_matrix(); P = lambda R, a, y: V(c) + q @ V((math.cos(a) * R, math.sin(a) * R, y))
    for i in range(54):     # blocos do ombro do pneu
        a = 2 * math.pi * i / 54
        for y in (-h * .86, h * .86): T = quadro(P(r - .009, a, y), P(1, a, 0) - V(c), e); g.caixa((0, 0, 0), (.010, h * .2, r * .055), 'borracha', b=.002, seg=1, T=T)
    g.torno([(ar, h * .84), (ar - .012, h * .86), (ar - .02, h * .74), (ar - .024, h * .3), (ar - .024, -h * .7), (ar - .01, -h * .84), (ar, -h * .82)], c, e, 'aco', n=64)
    g.torno([(ar - .022, h * .36), (.075, h * .52)], c, e, 'preto', n=48)
    for i in range(40):     # aletas de turbina
        a = 2 * math.pi * i / 40; A = P(.078, a, h * .66); B = P(ar - .024, a, h * .60); rd = (B - A).normalized()
        g.caixa(((A + B) / 2), ((B - A).length, .010, .030), 'aco', b=.002, seg=1, T=M.Translation((0, 0, 0)) if 0 else None) if 0 else g.add_caixa_dir(A, B, e, .009, .030, 'aco')
    g.torno([(.0, h * .76), (.030, h * .75), (.038, h * .70), (.07, h * .69), (.082, h * .64), (.084, h * .4)], c, e, 'aco2', n=40)
    for i in range(4): a = math.pi / 4 + i * math.pi / 2; g.cil(P(.055, a, h * .66), P(.055, a, h * .78), .009, 'cromo', n=6)
    # lado de dentro: disco furado, engrenagem e braço hidráulico
    y0 = -h * .55
    g.torno([(ar - .026, y0), (ar - .045, y0 - .010), (ar - .075, y0 - .010), (ar - .08, y0), (.0, y0)], c, e, 'aco2', n=48)
    for i in range(20): a = 2 * math.pi * i / 20; g.cil(P(ar - .06, a, y0 - .011), P(ar - .06, a, y0 - .016), .009, 'preto', n=10)
    g.torno([(.085, y0), (.085, y0 - .03), (.075, y0 - .036), (.0, y0 - .036)], c, e, 'chapa', n=32)
    dentro = -e; U = V((0, 0, 1)); F = V((1, 0, 0)); c = V(c); b0 = c + e * (y0 - .03)
    for k in (-1, 1):
        br.prisma_dir([(0, .035), (-.05, .05), (-.13, .115), (-.2, .10), (-.21, .06), (-.14, .045), (-.07, -.03), (0, -.035)], b0 + F * k * .042, e, U, F, .016, 'aco2')
        br.cil(b0 + dentro * .165 + U * .082 + F * (k * .03), b0 + dentro * .165 + U * .082 + F * (k * .062), .026, 'chapa', n=16)
    br.cil(b0 + dentro * .165 + U * .082 - F * .07, b0 + dentro * .165 + U * .082 + F * .07, .013, 'cromo', n=14)
    br.cil(b0 - U * .02, b0 + dentro * .10 + U * .045, .019, 'chapa', n=16); br.cil(b0 + dentro * .09 + U * .04, b0 + dentro * .19 + U * .09, .010, 'cromo', n=12)
    br.cil(b0 + e * .01, b0 + dentro * .035, .055, 'aco2', n=24)
    br.tubo([b0 + F * .06, b0 + F * .09 + dentro * .08 + U * .04, b0 + F * .05 + dentro * .2 + U * .12], .007, 'preto')

def _caixa_dir(g, A, B, e, esp, alt, m):
    d = (B - A); T = quadro((A + B) / 2, d, e); g.caixa((0, 0, 0), (d.length, alt, esp), m, b=.002, seg=1, T=T)
Grupo.add_caixa_dir = _caixa_dir
def _prisma_dir(g, pts, o, a, b, n, esp, m):
    T = M.Translation(o) @ M((a, n, b)).transposed().to_4x4(); g.prisma(pts, -esp / 2, esp / 2, m, b=.003, T=T)
Grupo.prisma_dir = _prisma_dir

def espelha(P): return P + [V((p.x, -p.y, p.z)) for p in P[::-1] if abs(p.y) > 1e-6]
def parachoque(g, plano, perfil, m):
    """varre o perfil (fora, z) ao longo do contorno visto de cima"""
    P = espelha(curva([(x, y, 0) for x, y in plano], 8)); sx = 1 if P[len(P) // 2].x > 0 else -1; vs = []; n = len(perfil)
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); no = V((t.y, -t.x, 0))
        if no.x * sx < -.01 or (abs(no.x) <= .01 and no.y * p.y < 0): no = -no
        vs += [V((p.x + no.x * a, p.y + no.y * a, z)) for a, z in perfil]
    k = len(P); fs = [[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in range(k - 1) for j in range(n)] + [list(range(n)), [(k-1)*n+j for j in range(n)][::-1]]
    bm = bmesh.new(); w = [bm.verts.new(v) for v in vs]
    for f in fs: bm.faces.new([w[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g.add_bm(bm, m)

def faz(G, corpo, lado, pes):
    fr = G('Frente', corpo); tr = G('Traseira', corpo); fx = G('Faixas_de_fluxo', corpo); mt = G('Motor_e_Mr_Fusion', corpo); sd = G('Saidas_de_ar', corpo); cx = G('Caixas_de_roda', corpo)
    # ---------------- frente
    pl = [(1.66, .905), (1.86, .90), (2.02, .868), (2.09, .79), (2.115, .60), (2.135, .3), (2.14, 0)]
    parachoque(fr, pl, [(-.03, .335), (.035, .335), (.05, .35), (.052, .395), (.046, .40), (.046, .412), (.052, .417), (.052, .47), (.04, .49), (-.03, .495)], 'chapa')
    parachoque(fr, pl, [(.03, .399), (.058, .400), (.058, .413), (.03, .414)], 'preto')
    parachoque(fr, [(1.635, .885), (1.90, .875), (2.05, .80), (2.11, .5), (2.13, 0)], [(-.05, .17), (.0, .165), (.03, .185), (.0, .26), (-.01, .34), (-.05, .34)], 'plastico')   # saia dianteira
    parachoque(fr, [(1.98, .835), (2.035, .80), (2.055, .60), (2.085, .25), (2.09, 0)], [(-.04, .47), (.0, .47), (.002, .627), (-.04, .627)], 'preto')
    xg = lambda y: 2.092 - .037 * (abs(y) / .6) ** 1.6   # curva da frente
    for i in range(8):
        P = [V((xg(y) + .006, y, .505 + i * .0145)) for y in [(-.40 + .8 * k / 12) for k in range(13)]]; fr.varre(P, [(-.006, -.0035), (.012, -.0035), (.012, .0035), (-.006, .0035)], 'aco2', cima=(0, 0, 1))
    for y in (-.415, .415): fr.caixa((xg(y), y, .555), (.03, .012, .13), 'plastico')
    T = quadro((xg(0) + .026, 0, .556), (0, 1, 0), (0, 0, 1)); fr.texto('DMC', .075, 'cromo', T, .004, esp=1.05)
    for s in (1, -1):
        for y in (.515, .715):
            T = quadro((xg(y) - .002, s * y, .553), (-.10 * s if y < .6 else -.22 * s, 1, 0), (0, 0, 1))
            fr.caixa((0, 0, .004), (.185, .118, .02), 'plastico', T=T); fr.caixa((0, 0, .013), (.165, .098, .012), 'farol', T=T, b=.004)
            for k in range(-4, 5): fr.caixa((k * .018, 0, .0195), (.002, .094, .002), 'cromo', T=T, b=0)
            fr.caixa((0, 0, .021), (.166, .099, .003), 'vidro_claro', T=T, b=.001)
        # caixinha técnica no para-lama da frente
        for dx, dz, a, b in ((0, 0, .11, .055), (-.10, .035, .07, .04), (-.09, -.03, .06, .045), (.05, .05, .05, .03)):
            p = lado(1.80 + dx, .53 + dz, s, .02); fr.caixa(p, (a, .05, b), 'chapa'); fr.rebites([p + V((q * a * .35, s * .025, 0)) for q in (-1, 1)], (0, s, 0), 'cromo', .005)
        for k in range(3): p = lado(1.82 - .03 * k, .57, s, .05); fr.cil(p, p + V((0, 0, .045)), .010, 'cobre')
        for x in (1.0,): pass
        # sinaleira lateral
        p = lado(1.80, .43, s, .055); fr.caixa(p, (.12, .012, .04), 'L_ambar')
    # cabo com abraçadeiras contornando o para-choque
    P = espelha(curva([(1.66, .955, .50), (1.88, .95, .505), (2.06, .915, .505), (2.14, .80, .508), (2.17, .6, .51), (2.19, .3, .512), (2.195, 0, .512)], 6)); fr.tubo(P, .010, 'aco2', suave=False)
    for i in range(4, len(P) - 3, 6): fr.caixa(P[i], (.034, .034, .034), 'chapa', b=.007)
    # limpadores, vincos do capô
    for s in (1, -1): fr.tubo([(.83, s * .30 + .1, .828), (.70, s * .30 - .08, .853), (.63, s * .30 - .26, .873)], .006, 'preto')
    P = [V((.80 - .10 * (abs(y) / .62) ** 2, y, .828 - .03 * (abs(y) / .62) ** 2)) for y in [-.6 + 1.2 * k / 16 for k in range(17)]]; fr.varre(P, [(-.03, 0), (.03, 0), (.03, .008), (-.03, .008)], 'plastico', cima=(0, 0, 1))
    # ---------------- faixas de fluxo e friso preto
    for s in (1, -1):
        faixa(fx, lado, [(1.72, .50), (1.655, .60), (1.50, .672), (1.25, .705), (1.00, .672), (.865, .58), (.80, .42), (.77, .22)], s, .034, .0105)
        faixa(fx, lado, [(-.715, 1.045), (-.665, .92), (-.655, .82), (-.74, .775), (-1.00, .775), (-1.30, .775), (-1.52, .74), (-1.625, .62), (-1.655, .45), (-1.66, .24)], s, .05, .015)
        faixa(fx, lado, [(-.53, .74), (-.535, .60), (-.515, .45), (-.50, .22)], s, .034, .0105)
        for a, b, g in ((1.60, 1.80, fx), (.68, .84, fx), (-.42, .58, pes['E' if s > 0 else 'D']), (-.74, -.60, fx), (-2.0, -1.72, fx)):
            P = [lado(a + (b - a) * k / 14, .603 + .012 * (1.25 - (a + (b - a) * k / 14)) / 1.0, s, .004) for k in range(15)]; g.varre(P, [(-.006, -.016), (.006, -.016), (.006, .016), (-.006, .016)], 'preto', cima=(0, 0, 1))
        # cabos soltos perto da porta
        for k, (m, d) in enumerate((('vermelho', 0), ('preto', .012), ('cobre', .022))): fx.tubo([lado(-.60 + d, .74, s, .03), lado(-.585 + d, .60, s, .045), lado(-.56 + d, .42, s, .04), lado(-.62 + d, .25, s, .035), V((-.66 + d, s * .74, .18))], .006, m)
        # caixas de roda
        for x, z, r in ((cc.X_FR, cc.Z_FR, cc.R_FR), (cc.X_TR, cc.Z_TR, cc.R_TR)):
            A = [i * math.pi / 24 for i in range(-4, 29)]; n = len(A); vs = []
            for y in (.905, .46): vs += [(x + math.cos(a) * (r + .001), s * y, z + math.sin(a) * (r + .001)) for a in A]
            cx.add(vs, [[i, i + 1, n + i + 1, n + i] for i in range(n - 1)] + [list(range(n, 2 * n))], 'preto')
            P = [lado(x + math.cos(a) * (r + .012), z + math.sin(a) * (r + .012), s, .004) for a in A]; cx.tubo(P, .011, 'aco2', suave=False)
    # ---------------- traseira
    pr = [(-1.66, .90), (-1.86, .90), (-2.02, .872), (-2.085, .80), (-2.10, .6), (-2.11, 0)]
    parachoque(tr, pr, [(-.03, .27), (.02, .27), (.045, .30), (.055, .40), (.06, .50), (.045, .525), (-.03, .535)], 'plastico')
    parachoque(tr, pr, [(.05, .505), (.064, .507), (.062, .516), (.045, .519)], 'preto')
    parachoque(tr, [(-1.97, .845), (-2.035, .80), (-2.045, .6), (-2.045, 0)], [(-.03, .52), (.0, .52), (-.015, .822), (-.04, .822)], 'preto')
    T = quadro((-2.169, .40, .435), (0, -1, 0), (0, 0, 1)); tr.texto('DELOREAN', .085, 'chapa', T, .003, esp=1.12)
    for s in (1, -1):     # lanternas em grade
        for i in range(6):
            for j in range(3):
                y = .455 + i * .061; z = .592 + j * .068; m = 'L_verm' if i < 3 else 'L_ambar'
                if i == 0 : m = 'L_re'
                tr.caixa((-2.052 + (z - .59) * .05 + max(0, i - 4) * .006, s * y, z), (.03, .052, .059), m, b=.006)
                tr.caixa((-2.069 + (z - .59) * .05 + max(0, i - 4) * .006, s * y, z), (.004, .036, .042), m, b=.002)
        tr.caixa((-2.05, s * .575, .695), (.014, .31, .225), 'aco2', b=.004)
        tr.torno([(.045, 0), (.05, .09), (.044, .10), (.040, .09), (.036, 0)], (-2.08, s * .52, .235), (-1, 0, 0), 'aco2', n=28); tr.cil((-2.09, s * .52, .235), (-2.10, s * .52, .235), .038, 'preto')
    tr.caixa((-2.052, 0, .66), (.02, .42, .20), 'plastico'); tr.caixa((-2.066, 0, .665), (.008, .32, .15), 'placa')
    import random; R = random.Random(7); y = -.135
    while y < .13: w = R.choice((.004, .007, .011)); tr.caixa((-2.0715, y, .675), (.002, w, .085), 'preto', b=0); y += w + R.choice((.005, .008, .012))
    tr.rebites([(-2.07, a, b) for a in (-.145, .145) for b in (.60, .73)], (-1, 0, 0), 'cromo', .007)
    for m, d in (('vermelho', 0), ('cobre', .014), ('preto', -.014), ('branco', .024)):
        tr.tubo([(-2.10, .50, .24 + d), (-2.17, .36, .29 + d), (-2.185, .18, .32 - d), (-2.185, 0, .325 + d), (-2.185, -.2, .33 - d), (-2.18, -.42, .315 + d), (-2.16, -.56, .30 + d), (-2.10, -.62, .24)], .006, m)
    for y in (.27, .02, -.25, -.5): tr.caixa((-2.172, y, .315), (.03, .03, .05), 'chapa')
    # ---------------- compartimento do motor
    mt.caixa((-1.32, 0, .74), (1.24, 1.16, .02), 'preto')                       # fundo
    for s in (1, -1): mt.caixa((-1.45, s * .60, .82), (.95, .02, .16), 'preto')
    mt.caixa((-1.76, 0, .875), (.40, .66, .16), 'chapa', b=.02); mt.caixa((-1.76, 0, .958), (.34, .60, .012), 'aco2')
    mt.rebites([(-1.76 + a * .15, b * .27, .965) for a in (-1, -.33, .33, 1) for b in (-1, -.6, -.2, .2, .6, 1) if abs(a) == 1 or abs(b) == 1], (0, 0, 1), 'cromo', .008)
    mt.rebites([(-1.965, y, z) for y in (-.28, -.14, 0, .14, .28) for z in (.82, .92)], (-1, 0, 0), 'cromo', .007)
    # Mr. Fusion
    X, Y = -1.60, .0; E = (0, 0, 1)
    mt.torno([(.0, .955), (.175, .955), (.18, .965), (.18, .985), (.165, .995), (.0, .995)], (X, Y, 0), E, 'aco2')
    mt.torno([(.145, .99), (.155, 1.0), (.155, 1.07), (.135, 1.10), (.12, 1.105)], (X, Y, 0), E, 'aco2')
    for i in range(28): a = i * math.pi / 14; mt.caixa((X + math.cos(a) * .158, Y + math.sin(a) * .158, 1.036), (.024, .010, .075), 'chapa', rot=(0, 0, a), b=.003)
    mt.torno([(.0, 1.095), (.135, 1.095), (.14, 1.11), (.132, 1.125), (.098, 1.14), (.092, 1.155), (.090, 1.40), (.096, 1.405), (.096, 1.425), (.086, 1.437), (.0, 1.44)], (X, Y, 0), E, 'branco')
    vs = []; n = 14      # janela oval escura na frente do reator
    for k, R_ in ((0, .0925),):
        for i in range(n + 1):
            u = -1 + 2 * i / n; a = math.pi + .25 + u * .75; hh = .048 * math.sqrt(max(0, 1 - u * u)) + .012; vs += [(X + math.cos(a) * R_, Y + math.sin(a) * R_, 1.285 - hh), (X + math.cos(a) * R_, Y + math.sin(a) * R_, 1.285 + hh)]
    fs = [[2*i, 2*i+1, 2*i+3, 2*i+2] for i in range(n)]; mt.add(vs, fs, 'preto')
    T = quadro((X - .0955, .012, 1.205), (0, -1, 0), (0, 0, 1)); mt.texto('MR. FUSION', .021, 'preto', T, .001)
    for a in (.6, 2.4, 4.4): mt.caixa((X + math.cos(a) * .165, Y + math.sin(a) * .165, 1.08), (.04, .03, .05), 'cobre' if a > 4 else 'chapa', rot=(0, 0, a))
    # blocos, canos e mangueiras
    mt.caixa((-1.05, 0, .86), (.36, .50, .20), 'aco2', b=.02); mt.caixa((-1.05, .12, .985), (.22, .14, .07), 'azul', b=.015); mt.caixa((-1.06, -.13, .985), (.24, .15, .06), 'chapa', b=.015)
    for i in range(6): mt.caixa((-.94 - i * .045, -.13, 1.02), (.012, .14, .02), 'aco2', b=.003)
    for i in range(5): mt.caixa((-.96 - i * .045, .12, 1.024), (.02, .13, .012), 'cromo', b=.003)
    for s in (1, -1):
        mt.tubo([(-.80, s * .16, 1.05), (-.95, s * .22, 1.09), (-1.15, s * .24, 1.07), (-1.30, s * .24, .98), (-1.42, s * .30, .90)], .030, 'chapa', n=16)
        for p, d in (((-.97, s * .224, 1.09), (1, 0, .1)), ((-1.2, s * .242, 1.05), (1, 0, .5))): mt.cil(V(p) - V(d).normalized() * .013, V(p) + V(d).normalized() * .013, .036, 'cromo', n=20)
        mt.tubo([(-1.18, s * .05, 1.0), (-1.28, s * .07, 1.07), (-1.42, s * .06, 1.06)], .022, 'preto', n=14)
        mt.mangueira([(-.80, s * .36, 1.045), (-.98, s * .43, 1.06), (-1.15, s * .46, 1.02), (-1.33, s * .47, .97), (-1.46, s * .44, .90)], .021, 'chapa')
        mt.tubo([(-.86, s * .30, .95), (-1.0, s * .34, .98), (-1.2, s * .36, .90), (-1.4, s * .40, .84)], .018, 'preto', n=12)
        mt.torno([(.0, .0), (.06, 0), (.065, .01), (.065, .05), (.055, .06), (0, .06)], (-.92, s * .40, .86), (0, 0, 1), 'preto', n=28)
        for m, d in (('vermelho', 0), ('azul', .015), ('amarelo', .03)): mt.tubo([(-.90, s * (.10 + d), 1.0), (-1.02, s * (.18 + d), 1.07 + d), (-1.22, s * (.13 + d), 1.0), (-1.40, s * (.2 + d), .985), (-1.55, s * (.24 + d), .975)], .005, m)
        # janela lateral: grade preta e quatro cilindros de cobre
        mt.caixa((-1.06, s * .70, .800), (.74, .22, .012), 'preto')
        for i in range(17): mt.caixa((-.72 - i * .042, s * .755, .836 + .0), (.006, .15, .006), 'aco2', b=.001)
        for i in range(5): mt.caixa((-1.06, s * (.69 + i * .034), .839), (.72, .006, .006), 'aco2', b=.001)
        for i in range(4):
            x = -.86 - i * .075; mt.torno([(.0, 0), (.030, 0), (.034, .006), (.034, .012), (.026, .016), (.026, .08), (.032, .084), (.032, .095), (.018, .10), (0, .10)], (x, s * .715, .842), (0, 0, 1), 'cobre', n=24)
            for m, d in (('vermelho', .006), ('preto', -.006)): mt.tubo([(x + d, s * .715, .94), (x + d - .02, s * .69, .965), (x - .03 + d, s * .64, .94), (x - .03, s * .60, .86)], .0035, m)
        for i in range(5): mt.torno([(.022, 0), (.03, .004), (.03, .014), (.022, .018), (.01, .018)], (-.86 - i * .1, s * .79, .842), (0, 0, 1), 'aco2', n=18)
    # caixa transparente no fim do teto
    mt.caixa((-.80, 0, 1.112), (.17, .36, .025), 'chapa'); mt.caixa((-.80, 0, 1.15), (.11, .24, .06), 'vidro_claro', b=.008)
    for y in (-.08, 0, .08): mt.cil((-.80, y, 1.125), (-.80, y, 1.165), .014, 'aco2'); mt.torno([(.018, 0), (.022, .004), (.018, .008)], (-.80, y, 1.145), (0, 0, 1), 'cobre', n=16)
    for y in (-.155, .155): mt.caixa((-.80, y, 1.145), (.13, .035, .05), 'aco2'); mt.rebites([(-.80 + q, y, 1.17) for q in (-.045, .045)], (0, 0, 1), 'cromo', .006)
    for s in (1, -1): mt.tubo([(-.80, s * .17, 1.15), (-.82, s * .28, 1.12), (-.80, s * .42, 1.10), (-.76, s * .54, 1.085)], .013, 'preto')
    # ---------------- as duas saídas de ar
    for s in (1, -1):
        y0, y1 = (.335, .635) if s > 0 else (-.635, -.335); w = .011
        per = [(-1.36, .93), (-1.45, 1.00), (-1.88, 1.215), (-2.03, 1.205), (-2.135, .64), (-2.07, .64), (-2.00, .87), (-1.40, .87)]
        for y in (y0, y1): sd.prisma(per, y - w / 2, y + w / 2, 'aco2', b=.003)
        def chapa(a, b, m='aco2', e=.010): c = V(((a[0] + b[0]) / 2, (y0 + y1) / 2, (a[1] + b[1]) / 2)); d = V((b[0] - a[0], 0, b[1] - a[1])); sd.caixa((0, 0, 0), (d.length, y1 - y0, e), m, b=.002, T=quadro(c, d, (0, 1, 0)))
        for a, b in zip(per[:3], per[1:4]): chapa(a, b)
        chapa((-1.90, 1.17), (-1.97, .66), 'turbina'); chapa(per[5], per[4]); chapa((-1.37, .925), (-1.40, .87))
        A, B = V((-2.03, 0, 1.205)), V((-2.135, 0, .64)); t = (B - A).normalized()
        for k in range(5):      # prateleiras saindo para trás
            p = A.lerp(B, k / 4); a = p + V((.12, 0, .02)); b = p + V((-.075 if 0 < k else -.02, 0, -.022 if k else 0)); chapa((a.x, a.z), (b.x, b.z), e=.008)
        for ym in ((y0 + y1) / 2,): sd.add_caixa_dir(A + V((.055, ym, -.01)), B + V((.055, ym, .01)), V((1, 0, 0)), .008, .11, 'aco2')
        for y, e in ((y0 - w / 2, -1), (y1 + w / 2, 1)): sd.rebites([(x, y, z) for x, z in ((-1.46, .92), (-1.46, .98), (-1.65, .90), (-1.65, 1.07), (-1.85, .90), (-1.85, 1.17), (-1.98, 1.17), (-2.0, .95), (-2.05, .80))], (0, e, 0), 'cromo', .007)
        ye = y1 + .012 if s > 0 else y0 - .012; sd.caixa((-1.74, ye, 1.0), (.18, .012, .10), 'chapa'); sd.rebites([(-1.74 + a, ye + s * .006, 1.0 + b) for a in (-.075, .075) for b in (-.038, .038)], (0, s, 0), 'cromo', .006)
        sd.tubo([(-1.40, s * .5, .92), (-1.30, s * .53, .95), (-1.18, s * .50, .93)], .02, 'cromo', n=14)
    # espelhos nas portas
    for L, s in (('E', 1), ('D', -1)):
        g = pes[L]; g.caixa((.40, s * .945, .79), (.05, .09, .03), 'preto', b=.01); g.caixa((.38, s * 1.025, .83), (.075, .155, .10), 'preto', b=.022, seg=3); g.caixa((.342, s * 1.025, .83), (.004, .13, .08), 'cromo', b=.001)
        p = lado(-.33, .67, s, .002); g.caixa(p, (.14, .012, .035), 'preto')
