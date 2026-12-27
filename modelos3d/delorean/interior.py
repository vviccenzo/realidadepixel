from base import *
SEG = {**{str(i): c for i, c in enumerate(('abcdef', 'bc', 'abged', 'abgcd', 'fgbc', 'afgcd', 'afgedc', 'abc', 'abcdefg', 'abcdfg'))},
       'O': 'abcdef', 'C': 'afed', 'T': 'atb_', 'N': 'efbcxy', 'V': 'fezw', 'J': 'bcde', 'A': 'abcefg', 'U': 'bcdef', ' ': ''}
SEG['T'] = 'atu'
def digito(g, T, x, y, w, h, ch, m):
    q = {'a': ((0, 1), (1, 1)), 'b': ((1, 1), (1, .5)), 'c': ((1, .5), (1, 0)), 'd': ((0, 0), (1, 0)), 'e': ((0, .5), (0, 0)), 'f': ((0, 1), (0, .5)), 'g': ((0, .5), (1, .5)), 't': ((.5, 1), (.5, .5)), 'u': ((.5, .5), (.5, 0)), 'x': ((0, 1), (.5, .5)), 'y': ((.5, .5), (1, 0)), 'z': ((0, 0), (.5, .5)), 'w': ((.5, .5), (1, 1))}
    e = w * .17
    for k, (a, b) in q.items():
        on = k in SEG.get(ch, '')
        if not on and k in 'tuxyzw': continue
        A = V((x + (a[0] - .5) * w, y + (a[1] - .5) * h, 0)); B = V((x + (b[0] - .5) * w, y + (b[1] - .5) * h, 0)); d = (B - A); u = d.normalized(); n = V((-u.y, u.x, 0)); A += u * e * .35; B -= u * e * .35
        vs = [A + n*0, A + u*e*.5 + n*e*.5, B - u*e*.5 + n*e*.5, B, B - u*e*.5 - n*e*.5, A + u*e*.5 - n*e*.5]; z = .0012 if on else .0006
        g.add([p + V((0, 0, z)) for p in vs], [[5, 4, 3, 2, 1, 0]], m if on else 'D_off', T)

def relogio(g, T, r, rot, m='D_branco', a0=2.4, a1=.74, marcas=20, pont=.55, fundo='preto', aro='preto'):
    g.torno([(0, .0), (r, 0), (r * 1.02, .003), (r * 1.10, .006), (r * 1.14, .004), (r * 1.16, -.004)], (0, 0, 0), (0, 0, 1), aro, T=T); g.cil((0, 0, 0), (0, 0, .002), r, fundo, T=T, n=36)
    for i in range(marcas + 1):
        a = a0 + (a1 - a0) * i / marcas; k = .74 if i % 5 == 0 else .82; c, s = math.cos(a), math.sin(a); p = V((c, s, 0)) * r * (k + .92) / 2 + V((0, 0, .0026)); g.caixa((0, 0, 0), (r * (.92 - k), r * .025, .0006), m, b=0, T=T @ M.Translation(p) @ M.Rotation(a, 4, 'Z'))
    a = a0 + (a1 - a0) * pont; g.caixa((0, 0, 0), (r * .8, r * .035, .001), 'laranja' if fundo == 'preto' else 'preto', b=0, T=T @ M.Translation((math.cos(a) * r * .32, math.sin(a) * r * .32, .004)) @ M.Rotation(a, 4, 'Z')); g.cil((0, 0, 0), (0, 0, .006), r * .08, 'preto', T=T, n=12)
    if rot: g.texto(rot, r * .26, m if fundo == 'preto' else 'preto', T @ M.Translation((0, -r * .45, .003)), .0003)

def faz(G, corpo, pes):
    it = G('Interior', corpo); bc = G('Bancos', corpo); pn = G('Painel', corpo); ct = G('Circuitos_do_tempo', corpo); fc = G('Capacitor_de_fluxo', corpo); vo = G('Volante', corpo, (.36, .37, .70))
    TR = lambda x, y, z, inc=0.: quadro((x, y, z), (0, -1, 0), (math.sin(inc), 0, math.cos(inc)))    # virado para trás
    # ---- banheira
    it.caixa((.08, 0, .20), (1.50, 1.50, .03), 'forro'); it.caixa((.80, 0, .45), (.02, 1.0, .52), 'forro'); it.caixa((-.645, 0, .62), (.03, 1.22, .84), 'forro')
    for s in (1, -1):
        it.caixa((.08, s * .78, .26), (1.06, .16, .15), 'forro', b=.02); it.caixa((.08, s * .80, .338), (1.04, .10, .008), 'aco2'); it.prisma([(-.66, .2), (-.47, .2), (-.50, .60), (-.55, .74), (-.66, .76)], s * .60, s * .86, 'forro')
        it.prisma([(.82, .2), (.64, .2), (.66, .74), (.82, .78)], s * .48, s * .87, 'forro')
        for x in (.60, .70): it.caixa((.66, .37 + (x - .65) * 1.4, .30), (.012, .06, .09), 'borracha', rot=(0, -.4, 0)) if s > 0 else None
    it.caixa((.0, 0, .30), (1.3, .24, .18), 'forro', b=.03)
    it.caixa((-.34, 0, 1.095), (.56, .30, .012), 'forro')
    # ---- bancos
    for s in (1, -1):
        y = s * .385
        bc.caixa((-.10, y, .33), (.50, .47, .13), 'couro', rot=(0, -.10, 0), b=.045, seg=4); bc.caixa((-.42, y, .62), (.13, .46, .60), 'couro', rot=(0, -.38, 0), b=.05, seg=4)
        for k in range(-2, 3):
            bc.caixa((-.10, y + k * .070, .378), (.44, .062, .07), 'couro', rot=(0, -.10, 0), b=.028, seg=3); bc.caixa((-.383, y + k * .070, .60), (.08, .062, .46), 'couro', rot=(0, -.38, 0), b=.03, seg=3)
        for k in (-1, 1): bc.caixa((-.09, y + k * .205, .39), (.46, .07, .10), 'couro', rot=(0, -.10, 0), b=.032, seg=3); bc.caixa((-.375, y + k * .20, .60), (.11, .07, .50), 'couro', rot=(0, -.38, 0), b=.032, seg=3)
        bc.caixa((-.525, y, .925), (.10, .30, .17), 'couro', rot=(0, -.34, 0), b=.045, seg=4)
    # ---- painel do carro
    pn.prisma([(.36, .60), (.40, .74), (.47, .785), (.80, .785), (.80, .42), (.50, .42), (.42, .52)], -.84, .84, 'plastico', b=.015)
    pn.prisma([(.345, .60), (.35, .775), (.40, .815), (.60, .80), (.60, .60)], .13, .62, 'plastico', b=.014)
    T0 = TR(.343, .375, .695, .03); pn.caixa((0, 0, 0), (.44, .145, .006), 'preto', T=T0, b=.004)
    for x, r, rot, p in ((-.075, .052, 'MPH', .02), (.055, .052, 'RPM', .1), (-.178, .029, 'VOLTS', .5), (.150, .029, 'OIL', .6), (-.178, -.029, 'TEMP', .4), (.150, -.029, 'FUEL', .7)):
        yy = .0 if r > .04 else (.034 if r > 0 else -.036); relogio(pn, T0 @ M.Translation((x, yy, .004)), abs(r), rot, pont=p, a0=3.9 if abs(r) > .04 else 2.6, a1=-.75 if abs(r) > .04 else .5, marcas=20 if abs(r) > .04 else 10)
    for k in range(4): pn.caixa((.200, .045 - k * .028, .005), (.015, .010, .001), 'D_branco' if k else 'D_amb', T=T0, b=0)
    # volante
    q = quadro((.255, .375, .665), (0, -1, 0), (.42, 0, .9)); R = .175; vo.tubo([q @ V((math.cos(a) * R, math.sin(a) * R, 0)) for a in [i * math.pi / 12 for i in range(24)]], .0145, 'couro', n=14, sub=3, fechado=True)
    vo.caixa((0, -.01, -.012), (.13, .10, .035), 'couro', T=q, b=.015, seg=3)
    for a in (.12, math.pi - .12, -1.15, math.pi + 1.15): vo.add_caixa_dir(q @ V((math.cos(a) * .04, math.sin(a) * .035, -.012)), q @ V((math.cos(a) * R * .97, math.sin(a) * R * .97, -.002)), q.to_3x3() @ V((-math.sin(a), math.cos(a), 0)), .014, .034, 'couro')
    vo.cil(q @ V((0, 0, -.02)), q @ V((0, 0, -.14)), .028, 'plastico'); vo.cil(q @ V((.03, .0, -.07)), q @ V((.18, .02, -.07)), .007, 'plastico')
    # ---- pilha central: rádio, circuitos do tempo, teclado, ar
    I = .10; Tc = TR(.325, 0, .655, I); ct.caixa((0, 0, -.06), (.268, .205, .12), 'chapa', T=Tc, b=.006)
    linhas = (('C_verm', 'OCT', '26', '1985', '09', '00', 'DESTINATION TIME'), ('C_verde', 'OCT', '26', '2015', '09', '00', 'PRESENT TIME'), ('C_amb', 'NOV', '05', '1955', '09', '00', 'LAST TIME DEPARTED'))
    for i, (m, me_, di, an, ho, mi, nome) in enumerate(linhas):
        T = Tc @ M.Translation((0, .067 - i * .067, .001)); ct.caixa((0, 0, 0), (.260, .063, .010), 'aco2', T=T, b=.003); T = T @ M.Translation((0, 0, .005))
        for tx, x, rot in ((me_, -.097, 'MONTH'), (di, -.046, 'DAY'), (an, .015, 'YEAR'), (ho, .070, 'HOUR'), (mi, .108, 'MIN')):
            w = len(tx) * .0142 + .005; ct.caixa((x, 0, .0002), (w, .026, .002), 'preto', T=T, b=0); ct.caixa((x, .0205, .0004), (max(.022, len(rot) * .0058), .0085, .0016), 'vermelho', T=T, b=0); ct.texto(rot, .0082, 'D_branco', T @ M.Translation((x, .0204, .0014)), .0001)
            for k, ch in enumerate(tx): digito(ct, T @ M.Translation((0, 0, .0012)), x + (k - (len(tx) - 1) / 2) * .0142, 0, .0092, .0185, ch, m)
        for k in (-1, 1): ct.cil((.0485, k * .0055, .0), (.0485, k * .0055, .003), .0026, m if k > 0 else 'D_off', T=T, n=12)
        ct.texto('PM', .0062, 'D_branco', T @ M.Translation((.0485, .0135, .001)), .0001)
        ct.caixa((0, -.0225, .0004), (len(nome) * .0063 + .01, .0095, .0016), 'preto', T=T, b=0); ct.texto(nome, .0088, 'D_branco', T @ M.Translation((0, -.0225, .0014)), .0001)
        ct.rebites([(a, b, 0) for a in (-.125, .125) for b in (-.025, .025)], (0, 0, 1), 'cromo', .003, T=T)
    Tr = TR(.34, 0, .79, .05); ct.caixa((0, 0, -.05), (.215, .052, .11), 'preto', T=Tr)
    for x in (-.085, .085): ct.cil((x, 0, 0), (x, 0, .02), .015, 'plastico', T=Tr, n=24); ct.torno([(.019, .004), (.021, .006), (.019, .008)], (x, 0, 0), (0, 0, 1), 'cromo', n=24, T=Tr)
    ct.caixa((0, .008, .005), (.10, .018, .004), 'D_off', T=Tr, b=.001); ct.texto('101.5', .013, 'D_verde', Tr @ M.Translation((0, .008, .0075)), .0002)
    for k in range(6): ct.caixa((-.04 + k * .016, -.012, .005), (.011, .006, .006), 'aco2', T=Tr, b=.001)
    # teclado e comandos do ar
    Tk = TR(.345, 0, .505, .10); ct.caixa((0, 0, -.05), (.25, .085, .11), 'plastico', T=Tk); ct.caixa((-.075, 0, .008), (.085, .082, .012), 'chapa', T=Tk); ct.caixa((-.062, 0, .015), (.050, .068, .004), 'branco', T=Tk, b=.002)
    for a in range(3):
        for b in range(4): ct.caixa((-.077 + a * .015, .024 - b * .016, .018), (.011, .011, .006), 'chapa', T=Tk, b=.002)
    for b, m in enumerate(('D_verm', 'D_amb', 'D_verde', 'branco')): ct.caixa((-.104, .026 - b * .017, .016), (.011, .012, .005), m, T=Tk, b=.001)
    for x, r in ((.025, .026), (.088, .018)):
        ct.cil((x, -.006, .004), (x, -.006, .024), r, 'plastico', T=Tk, n=28); ct.caixa((x, -.006, .026), (.007, r * 1.8, .012), 'preto', T=Tk)
        for i in range(9): a = -.6 + i * .54; ct.caixa((x + math.cos(a) * (r + .008), -.006 + math.sin(a) * (r + .008), .0055), (.003, .003, .001), 'D_branco', T=Tk, b=0)
    # ---- em cima do painel: relógio digital, despertador, bobinas vermelhas, bússola
    vl = G('Velocimetro', corpo); T = TR(.42, .245, .832); pn.caixa((0, 0, 0), (.085, .028, .05), 'branco', T=T, b=.003); pn.caixa((.008, 0, .0252), (.055, .021, .001), 'preto', T=T, b=0)
    for k, c in enumerate('88'): digito(vl, T @ M.Translation((0, 0, .0262)), .0 + k * .017, 0, .009, .015, c, 'D_verm')
    T = TR(.42, .150, .855); g = pn; g.torno([(0, -.018), (.030, -.018), (.036, -.012), (.036, .010), (.033, .014), (.030, .012)], (0, 0, 0), (0, 0, 1), 'ouro', n=36, T=T); g.cil((0, 0, .008), (0, 0, .0095), .031, 'creme', T=T, n=36)
    for i in range(12): a = i * math.pi / 6; g.caixa((0, 0, 0), (.006, .002, .001), 'preto', b=0, T=T @ M.Rotation(a, 4, 'Z') @ M.Translation((.025, 0, .0102)))
    for a, l in ((2.3, .018), (.6, .024)): g.caixa((0, 0, 0), (l, .002, .001), 'preto', b=0, T=T @ M.Rotation(a, 4, 'Z') @ M.Translation((l / 2, 0, .011)))
    for k in (-1, 1): g.torno([(0, .016), (.008, .014), (.015, .005), (.016, 0), (0, 0)], T @ V((k * .021, .034, 0)), T.to_3x3() @ V((k * .5, 1, 0)), 'ouro', n=24); g.cil(T @ V((k * .016, -.03, 0)), T @ V((k * .024, -.044, 0)), .003, 'ouro', n=8)
    g.tubo([T @ V(p) for p in ((-.012, .046, 0), (-.012, .062, 0), (.012, .062, 0), (.012, .046, 0))], .0022, 'ouro', n=8)
    for y in (.04, -.05):
        pn.caixa((.43, y, .853), (.04, .052, .052), 'vermelho', b=.008)
        for d in (-.012, .012): pn.cil((.43, y + d, .878), (.43, y + d, .888), .006, 'cromo', n=12)
    for i, m in enumerate(('amarelo', 'azul', 'vermelho', 'branco')):
        z = i * .008; pn.tubo([(.405, .015, .84 + z), (.40, -.005, .842 + z), (.405, -.024, .84 + z)], .0025, m); pn.tubo([(.41, .066, .838 + z), (.39, .10, .826 + z * .5), (.40, .19, .822 + z * .4)], .0025, m); pn.tubo([(.41, -.076, .838 + z), (.40, -.10, .83), (.36, -.135, .80), (.335, -.142 - z * .5, .70), (.33, -.142 - z * .5, .52), (.30, -.135 - z * .5, .36), (.24, -.15 - z * .5, .24), (.10, -.16 - z * .5, .222)], .003, m)
        pn.tubo([(.33, .142 + z * .4, .52), (.30, .15 + z * .4, .42), (.18, .13 + z * .3, .39), (.05, .115 + z * .3, .385)], .003, m)
    T = TR(.355, -.130, .803); pn.caixa((0, 0, 0), (.036, .026, .02), 'preto', T=T); pn.texto('S', .012, 'D_branco', T @ M.Translation((0, -.004, .011)), .0002)
    for k in range(-4, 5): pn.caixa((k * .0035, .008, .0105), (.0007, .004 if k % 2 else .006, .0005), 'D_branco', T=T, b=0)
    # caixa de medidores do passageiro
    T = TR(.36, -.40, .80); pn.caixa((0, 0, -.05), (.43, .125, .11), 'chapa', T=T); pn.rebites([(-.205 + k * .041, .056, .005) for k in range(11)] + [(-.205 + k * .041, -.056, .005) for k in range(11)], (0, 0, 1), 'cromo', .0045, T=T)
    for x, r in ((-.115, ('PRIMARY',)), (.0, ('PERCENT', 'POWER')), (.115, ('ROENTGENS',))):
        Tm = T @ M.Translation((x, 0, .007)); relogio(pn, Tm, .040, None, m='preto', a0=2.5, a1=.64, fundo='D_branco', pont=.35)
        pn.caixa((0, -.022, .003), (.062, .020, .002), 'preto', T=Tm, b=0)
        for k, t in enumerate(r): pn.texto(t, .0098, 'D_branco', Tm @ M.Translation((0, -.022 + (.0045 - k * .009 if len(r) > 1 else 0), .0045)), .0002)
    # ---- console: câmbio, câmara de plutônio, chave geral
    it.torno([(.045, 0), (.034, .02), (.022, .05), (.012, .075)], (.17, 0, .385), (0, 0, 1), 'couro', n=20); it.cil((.17, 0, .45), (.155, 0, .515), .006, 'cromo'); it.torno([(0, .024), (.012, .021), (.021, .011), (.024, 0), (.021, -.011), (.010, -.022), (0, -.022)], (.153, 0, .528), (0, 0, 1), 'cromo', n=24)
    it.caixa((-.10, 0, .42), (.24, .17, .09), 'branco', b=.006); it.rebites([(-.10 + a, b, .465) for a in (-.105, 0, .105) for b in (-.07, .07)], (0, 0, 1), 'cromo', .006)
    Tb = quadro((-.17, 0, .49), (0, -1, 0), (.25, 0, 1)); it.caixa((0, 0, 0), (.11, .12, .006), 'aco', T=Tb, b=.003); it.caixa((0, .045, .0), (.10, .05, .007), 'cromo', T=Tb, b=.003)
    for s in (1, -1): it.cil((s * .026, -.01, 0), (s * .026, -.01, .010), .009, 'cobre', T=Tb); it.tubo([Tb @ V(p) for p in ((s * .026, -.01, .008), (s * .03, -.02, .04), (s * .02, -.05, .045), (s * .025, -.075, .02))], .005, 'vermelho')
    it.torno([(0, 0), (.042, 0), (.042, .12), (0, .12)], (-.16, 0, .515), (1, 0, .12), 'vidro_claro', n=36); it.torno([(0, .005), (.026, .005), (.026, .115), (0, .115)], (-.16, 0, .515), (1, 0, .12), 'aco2', n=28)
    for a in (.0, .035, .115): it.torno([(.043, a - .004), (.046, a - .004), (.046, a + .006), (.043, a + .006)], (-.16, 0, .515), (1, 0, .12), 'vermelho' if a == .035 else 'chapa', n=36)
    it.cil((-.19, .055, .465), (-.19, .055, .485), .012, 'vermelho')
    # ---- parede de trás: capacitor de fluxo e fiação
    TF = lambda x, y, z: quadro((x, y, z), (0, 1, 0), (0, 0, 1)); T = TF(-.60, 0, .74); W, H = .25, .33
    fc.caixa((0, 0, -.02), (W, H, .05), 'chapa', T=T, b=.012, seg=3); fc.caixa((0, -.013, .0055), (W * .80, H * .72, .004), 'forro', T=T, b=.001)
    arr = lambda a, b, r: [(sx * (a - r) + math.cos(t) * r, sy * (b - r) + math.sin(t) * r, .012) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for t in [t0 * math.pi / 2 + k * math.pi / 8 for k in range(5)]]
    fc.tubo([T @ (V(p) + V((0, -.013, .004))) for p in arr(W * .42, H * .375, .035)], .0105, 'borracha', fechado=True, suave=False)
    C0 = V((0, -.008, .016))
    for ang in (math.radians(135), math.radians(45), math.radians(-90)):
        u = V((math.cos(ang), math.sin(ang), 0)); n = V((-u.y, u.x, 0)); F = C0 + u * .100; q = lambda p: T @ p
        fc.cil(q(F + V((0, 0, -.010))), q(F + V((0, 0, -.003))), .023, 'chapa', n=28); fc.torno([(0, .024), (.008, .022), (.0115, .014), (.012, 0)], q(F + V((0, 0, -.003))), T.to_3x3() @ V((0, 0, 1)), 'cobre', n=20)
        fc.cil(q(F - u * .002 + V((0, 0, .006))), q(F - u * .024 + V((0, 0, .001))), .0065, 'cobre', n=14)
        fc.cil(q(C0 + u * .012), q(C0 + u * .078), .0030, 'fluxo', n=10)
        for k in (-1, 1): fc.add_caixa_dir(q(C0 + u * .016 + n * k * .0075), q(C0 + u * .078 + n * k * .0075), T.to_3x3() @ V((0, 0, 1)), .0022, .006, 'cromo')
        fc.cil(q(C0 + u * .01), q(C0 + u * .08), .0065, 'vidro_claro', n=16, cap=False)
        d = V((-.018, -.06, 0)) if ang > 2 else (V((-.006, -.06, 0)) if ang > 0 else V((.055, .004, 0))); fc.tubo([q(F + V((0, 0, .018))), q(F + d * .25 + V((0, 0, .026))), q(F + d * .8 + V((0, 0, .016))), q(F + d + V((0, 0, -.004)))], .0042, 'creme', n=10)
    fc.torno([(0, -.007), (.005, -.005), (.007, 0), (.005, .005), (0, .007)], T @ C0, (1, 0, 0), 'fluxo', n=20)
    fc.caixa((0, -.013, .031), (W * .80, H * .72, .002), 'vidro_claro', T=T, b=0)
    for y, t, w in ((.152, 'DISCONNECT CAPACITOR DRIVE', .165), (.139, 'BEFORE OPENING', .10), (-.082, 'SHIELD EYES FROM LIGHT', .150)):
        z = .0055 if y > 0 else .0325; fc.caixa((0, y, z), (w, .0125, .0015), 'vermelho', T=T, b=0); fc.texto(t, .0098, 'D_branco', T @ M.Translation((0, y, z + .001)), .0001)
    for s in (1, -1):
        T2 = TF(-.615, s * .20, .84); fc.caixa((0, 0, 0), (.075, .22, .02), 'aco2', T=T2)
        for k in range(9):
            fc.caixa((0, .09 - k * .0225, .012), (.052, .010, .008), 'preto', T=T2, b=.002)
            for a in (-.018, .018): fc.cil((a, .09 - k * .0225, .014), (a, .09 - k * .0225, .019), .003, 'cromo', T=T2, n=8)
        for k, m in enumerate(('vermelho', 'azul', 'amarelo', 'vermelho', 'azul')): fc.tubo([T2 @ V(p) for p in ((s * .02, .08 - k * .03, .018), (s * (.048 + k * .004), .06 - k * .03, .035), (s * (.055 + k * .005), -.08, .025), (s * (.045 + k * .006), -.24, .02), (s * .03, -.42, .02))], .003, m)
        fc.tubo([(-.58, s * .13, .68), (-.565, s * .19, .685), (-.58, s * .225, .62), (-.59, s * .23, .42)], .010, 'borracha'); fc.caixa((-.62, s * .42, .95), (.03, .24, .10), 'aco2'); fc.rebites([(-.603, s * (.42 + a), .95 + b) for a in (-.1, .1) for b in (-.035, .035)], (1, 0, 0), 'cromo', .005)
    # forro das portas
    for L, s in (('E', 1), ('D', -1)):
        g = pes[L]; g.caixa((.08, s * .845, .56), (.62, .035, .06), 'forro', b=.015); g.caixa((.06, s * .85, .45), (.56, .02, .12), 'couro', b=.009); g.tubo([(-.12, s * .835, .585), (-.05, s * .80, .60), (.08, s * .80, .60), (.15, s * .835, .585)], .010, 'preto'); g.caixa((.28, s * .848, .66), (.10, .015, .03), 'chapa')
        g.cil((-.28, s * .85, .46), (-.28, s * .842, .46), .055, 'preto', n=28)
