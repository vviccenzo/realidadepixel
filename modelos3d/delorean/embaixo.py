from base import *
def faz(G, corpo):
    g = G('Assoalho', corpo); Z = .165
    g.caixa((0, 0, .19), (3.9, .90, .03), 'aco2', b=.004); g.caixa((.06, 0, .188), (1.52, 1.50, .03), 'aco2', b=.004); g.caixa((1.86, 0, .20), (.42, 1.46, .03), 'aco2'); g.caixa((-1.82, 0, .225), (.42, 1.46, .03), 'aco2')
    B = lambda x, y, tx, ty, h, m='chapa', b=.006: g.caixa((x, y, .175 - h / 2), (tx, ty, h), m, b=b)
    para = lambda pts, m='chapa': g.rebites(pts, (0, 0, -1), m, .010)
    # bloco dianteiro e bloco de energia traseiro com aletas
    B(1.44, 0, .28, .30, .07, 'aco2', .03); B(1.44, 0, .17, .19, .095, 'chapa', .025)
    for k in range(5): B(1.385 + k * .028, 0, .012, .13, .11, 'aco2', .003)
    B(-1.02, 0, .36, .44, .09, 'aco2', .03); B(-1.02, 0, .22, .24, .115, 'chapa', .05)
    for k in range(3): B(-1.08 + k * .06, 0, .035, .10, .13, 'aco2')
    B(-1.27, 0, .06, 1.02, .07, 'chapa', .012); para([(-1.27, -.46 + k * .092, .105) for k in range(11)], 'cromo')
    for s in (1, -1):
        for k in range(12): g.caixa((-1.14 + k * .022, s * .245, .125), (.008, .09, .06), 'chapa', b=.002)
        # tanque arredondado com serpentina
        g.varre([V((-.14, s * .185, .165)), V((.30, s * .185, .165))], [(math.cos(a) * .165, -abs(math.sin(a)) * .085 if 1 else 0) for a in [-math.pi * k / 16 for k in range(17)]], 'chapa', cima=(0, 0, 1))
        for a in (-.10, .26): g.varre([V((a - .015, s * .185, .165)), V((a + .015, s * .185, .165))], [(math.cos(t) * .172, -math.sin(t) * .092) for t in [math.pi * k / 16 for k in range(17)]], 'aco2', cima=(0, 0, 1))
        for k in range(9): g.caixa((.00 + k * .018, s * .185, .075), (.008, .08, .012), 'preto', b=.002)
        for k in range(4): d = k * .013; g.tubo([(-.04 - d * .5, s * (.10 - d * .3), .088 + d * .1), (.18 + d, s * (.10 - d * .3), .088 + d * .1), (.21 + d, s * .15, .080), (.21 + d, s * .22, .080), (.18 + d, s * (.27 + d * .3), .088)], .005, 'aco2')
        # placa de furos
        g.caixa((-.36, s * .24, .145), (.34, .28, .06), 'aco2', b=.012)
        for a in range(5):
            for b in range(3): p = (-.485 + a * .062, s * (.155 + b * .083), .115); g.torno([(.024, 0), (.024, .004), (.019, .004), (.019, -.012), (0, -.012)], p, (0, 0, -1), 'preto', n=20)
        # placas nervuradas
        B(.64, s * .17, .46, .27, .035, 'aco2', .010)
        for k in range(5): B(.46 + k * .09, s * .17, .055, .20, .05, 'chapa', .02)
        # caixas perto da soleira
        B(-.10, s * .56, .36, .20, .075, 'chapa', .010); para([(-.10 + a * .14, s * (.56 + b * .07), .10) for a in (-1, 0, 1) for b in (-1, 1)], 'cromo')
        for k in range(4): B(-.24 + k * .018, s * .60, .008, .05, .082, 'preto', .001)
        for x, y in ((-.44, .55), (.95, .62)): xb = min(x, .72); B(xb, s * y, .19, .20, .03, 'aco2', .01); g.torno([(.055, 0), (.055, .012), (.045, .014), (.043, .004), (0, .004)], (xb, s * y, .145), (0, 0, -1), 'chapa', n=30)
        B(-.60, s * .62, .10, .16, .045, 'chapa')
        for k in range(3): B(.36 + k * .065, s * .47, .045, .20, .04, 'chapa', .006); para([(.36 + k * .065, s * (.47 + q), .133) for q in (-.07, .07)], 'cromo')
        for a in range(5):
            for b in range(2): g.torno([(.012, 0), (.012, .012), (.007, .012), (.007, 0)], (.56 + a * .030, s * (.42 + b * .035), .165), (0, 0, -1), 'chapa', n=14)
        for k in range(7): d = k * .013; g.tubo([(.08, s * (.42 + d), .155), (.30, s * (.42 + d), .155)], .004, 'aco2', suave=False)
        # tubulações
        for k, (r, m) in enumerate(((.014, 'chapa'), (.011, 'aco2'), (.014, 'chapa'))):
            d = k * .035; g.tubo([(-.20, s * (.36 + d * .2), .15), (-.24, s * .39, .12), (-.34, s * (.40 + d * .1), .10), (-.52, s * (.34 - d), .115), (-.62, s * (.20 - d), .13), (-.86, s * (.16 - d), .14)], r, m); g.tubo([(-1.30, s * (.10 + d * 1.6), .14), (-1.45, s * (.10 + d * 1.6), .14), (-1.56, s * (.16 + d * 1.6), .14), (-1.75, s * (.18 + d * 1.6), .17)], r, m)
            g.tubo([(.86, s * (.10 + d), .15), (1.0, s * (.10 + d), .15), (1.12, s * (.05 + d), .14), (1.30, s * (.04 + d), .14)], r * .8, m)
        for k in range(5): g.tubo([(1.18 + k * .025, s * .10, .13), (1.18 + k * .025, s * .48, .13)], .010, 'chapa', suave=False); g.tubo([(-1.12 - k * .025, s * .20, .12), (-1.12 - k * .025, s * .48, .12)], .010, 'chapa', suave=False)
        for k in range(6): g.tubo([(1.58, s * (.28 + k * .035), .16), (1.72, s * (.28 + k * .035), .155)], .010, 'chapa', suave=False)
        B(1.78, s * .37, .12, .24, .03, 'chapa'); para([(1.78 + a * .04, s * (.37 + b * .09), .142) for a in (-1, 1) for b in (-1, 1)], 'cromo')
        g.tubo([(-.78, s * .40, .15), (-.60, s * .40, .13), (.1, s * .70, .155), (.45, s * .72, .15), (.70, s * .60, .15)], .012, 'chapa')
        g.caixa((-1.0, s * .36, .145), (.16, .22, .05), 'chapa', b=.01); g.cil((-1.0, s * .38, .12), (-1.0, s * .38, .10), .028, 'cromo', n=6)
        g.caixa((-1.85, s * .42, .185), (.24, .30, .08), 'chapa', b=.015); para([(-1.85 + a * .09, s * (.42 + b * .11), .143) for a in (-1, 1) for b in (-1, 1)], 'cromo')
    g.tubo([(-1.36, -.42, .14), (-1.36, .42, .14), (-1.62, .42, .15), (-1.62, -.42, .15)], .016, 'aco2', fechado=True, suave=False)
    para([(1.95, -.6 + k * .1, .183) for k in range(13)], 'cromo')
