"""Dragon Ball: gritar deixa mais forte? Kiai +8%, pupila, 50 -> 54 kg (um gato), corpo que brilha 1000x abaixo do visível."""
from roda import *
cores(luzr='#a0e8ff', aura='#ffe860', aura2='#fff8b8', aura0='#f0a820', kim='#f07020', gato='#d89050', gato2='#f0c088', des='#d8a060', des2='#f0c488', des0='#a87040')
C.material('laran', ['#9c3010', '#dc6018', '#f88c30', '#ffc470']); C.material('loir', ['#a87010', '#e8a820', '#ffdc48', '#fffab8']); C.material('azn', ['#141c44', '#243c88', '#3c60c4', '#84a8f4'])
_GI = ({'preto2': 'laran', 'preto': 'laran', 'bota_': 'azn'}, lapela('azn'), cinto('azn', 'azn'), gola('azn'), botas('azn', 'ouro_m', .5), luvas('pele', None, .1), emblema('branco_', 'circulo', 2, .8), saiote('laran', 6))
KIM = traje('kimono', *_GI); GOK = traje('dourado', *_GI, cabelo('loir', 'saiyajin'))
FUNDOS.update(des=f_canyon, dojo=f_dojo, lab=f_lab, noite=lambda: f_liso('#14102c', 'ceun', 'ceun2', 'roxo'), casa=lambda: f_quarto())
def aura(img, x, y, t, h=136, w_=48, k=1.):
    halo(img, x, y - h * .5, h * .95, (255, 214, 90), .42)
    for c, q in (('aura0', 1.), ('aura', .86), ('aura2', .6)):
        pts = [(x - w_ * q * .8, y)]; n = 13
        for i in range(n): a = i / (n - 1); X = x - w_ * q + 2 * w_ * q * a; H = h * q * (.4 + .6 * math.sin(math.pi * a) ** .7); up = (22 if i % 2 else 0) * q + 7 * math.sin(t * 22 + i * 2.3); pts.append((X + 3 * math.sin(t * 15 + i), y - H - up))
        C.poli(img, pts + [(x + w_ * q * .8, y)], K[c], None)
    [line(img, x - 34 + j * 14, y - 20 - (t * 160 + j * 41) % 110, x - 34 + j * 14, y - 32 - (t * 160 + j * 41) % 110, K['white'], 1) for j in range(6)]; raio(img, x - 30, y - 90, x - 44, y - 20, t, 'luzr', 1, 3, 7); raio(img, x + 32, y - 104, x + 40, y - 30, t, 'luzr', 1, 5, 7)
    [line(img, x + 26 * math.cos(q), y + 3 + 4 * math.sin(q), x + 74 * math.cos(q), y + 3 + 13 * math.sin(q), K['ink'], 1) for q in (.3, .9, 2.2, 2.9)]
GRITO = P(armL=(.35, .75, 1.3), armR=(.35, .75, 1.3), chest=(-.18, 0, 0), head=(-.35, 0, 0), legL=(.3, .35, .5), legR=(-.1, .35, .5))
def grita(t): return dict(GRITO, chest=(-.18 + .05 * (1 if int(t * 12) % 2 else -1), 0, 0))
def som_(img, x, y, t, c='branco', n=3): [[line(img, x + r * math.cos(a), y + r * math.sin(a), x + r * math.cos(a + .2), y + r * math.sin(a + .2), K[c], 3) for a in np.linspace(-.6, .4, 5)] for r in [14 + ((t * 60 + i * 18) % (18 * n)) for i in range(n)]]
@abertura
def ini(s, t): img = s.fundo('des'); aura(img, 118, GROUND, t); s.remo(118, grita(t), sc=1.2, build=GOK); [P2(img, [(X, Y), (X + 5 + j % 3 * 2, Y - 3), (X + 8, Y + 3), (X + 2, Y + 6)], 'des0') for j in range(9) for X, Y in ((30 + (j * 53) % 184, GROUND - (t * 60 + j * 31) % 130),)]; s.tremer = 1; s.humor = 'wow'
@cena('gancho', '#ffe050')
def _(s, t, w):
    d, c, r = w('Será'), w('Cientistas'), w('Remo'); s.humor = 'wow'
    if t < d: ini(s, t); s.tremer = 2 if w('mais') < t < w('mais') + .4 else 1
    elif t < c: s.fundo('des'); s.remo(118, grita(t), sc=1.2, build=KIM); som_(s.img, 134, 244, t); s.painel('??', 180, 200, 'white'); s.humor = 'squint'
    elif t < r: s.fundo('dojo'); s.remo(74, grita(t), build=KIM); som_(s.img, 88, 250, t, 'verm'); e = t > w('E'); s.d(cx_medidor, 172, 246, 60 + (24 * surge(t, w('E')) if e else 0) + 2 * math.sin(t * 9), 100, 'KG', 38); e and s.painel('DEU CERTO!', 160, 296)
    else: s.fundo('dojo'); s.remo(104, C.waving(t) if t < w('berrar') else grita(t) if t < w('Uót') else C.apontar(t, w('Uót')), build=KIM); w('berrar') < t < w('Uót') and som_(s.img, 120, 250, t, 'verm')
def aperto(img, x, y, f, t):
    """dinamômetro sendo apertado por uma mão, com mola, visor e dedos"""
    k = 14 * f; halo(img, x, y, 60, (255, 240, 200), .18); bloco(img, x - 50, y - 56, 100, 14, 'aco'); bloco(img, x - 50, y + 38 - k, 100, 13, 'aco'); [bloco(img, x + a, y - 43, 8, 82 - k, 'aco0') for a in (-48, 40)]; n = 9; H = 80 - k; [line(img, x - 10 + 20 * (i % 2), y - 42 + H * i / n, x + 10 - 20 * (i % 2), y - 42 + H * (i + 1) / n, K['ink'], 4) or line(img, x - 10 + 20 * (i % 2), y - 42 + H * i / n, x + 10 - 20 * (i % 2), y - 42 + H * (i + 1) / n, K['aco2'], 2) for i in range(n)]
    organico(img, [(x + 4, y + 92, 20, x, y + 66 - k, 22)], 'sk2'); [(organico(img, [(x - 27 + i * 18, y + 62 - k, 8.6, x - 27 + i * 18, y - 40 + abs(i - 1.4) * 4, 7.6)], 'sk2'), [line(img, x - 32 + i * 18, y + d - k * .5, x - 23 + i * 18, y + d - k * .5, tons(K['sk2'])[0], 1) for d in (-14, 14)], bloco(img, x - 31 + i * 18, y - 45 + abs(i - 1.4) * 4, 8, 7, 'rosa2')) for i in range(4)]; bloco(img, x - 24, y - 66, 48, 13, 'ink'); ep.draw_text(img, f'{int(f * 60)} KG', int(x - 15), int(y - 63), (120, 250, 150), 1); return (x - 51, y - 67, x + 51, y + 90)
@cena('teste', '#ff8a4a')
def _(s, t, w):
    a, b, c, d = w('Uma'), w('outra'), w('Com'), w('oito') - .2; s.fundo('dojo')
    if t < a: n = min(10, 1 + int((t - S['teste']) / .14)); [C.putc(s.img, breathe(IDLE, t + i), 26 + (i % 5) * 44, 262 + (i // 5) * 76, .8, build=KIM, shadow=False) for i in range(n)]; s.add((10, 186, 226, 340)); t > w('apertaram') - .3 and s.painel('50 LUTADORES', 110, 150)
    elif t < c: g = t > b; f = .5 + .06 * math.sin(t * 14) + (.4 if g else 0); s.d(aperto, 78, 254, f, t); s.d(cx_medidor, 178, 250, 54 if g else 50, 60, None, 34); s.painel('GRITANDO' if g else 'SILÊNCIO', 110, 160, 'verm2' if g else 'white'); g and som_(s.img, 130, 206, t, 'verm'); s.humor = 'wow' if g else 'ok'
    else:
        q1 = surge(t, c, .4); q2 = surge(t, d, .4) if t > d else 0; img = s.img; s.d(barra, 60, 326 - 100 * q1, 40, 100 * q1, K['cinza']); q2 and s.d(barra, 140, 326 - 108 * q2, 40, 108 * q2, K['lar']); texto(img, 'QUIETO', 80, 306, 'white'); q2 and (texto(img, 'GRITO', 160, 306, 'white'), s.painel('+8%', 160, 176)); s.humor = 'wow' if q2 else 'ok'; s.tremer = 2 if 0 < t - d < .25 else 0
def detalhe_olho(img, x, y, g):
    """íris com fibras, veias, pálpebra, cílios e sobrancelha"""
    [line(img, x + s_ * 80 * math.cos(a), y + 48 * math.sin(a), x + s_ * 56 * math.cos(a * 1.4), y + 34 * math.sin(a * 1.4), (232, 130, 130), 1) for s_ in (-1, 1) for a in (-.45, -.15, .2, .5)]; ep.disc(img, x, y, 45, K['ink']); ep.disc(img, x, y, 43, tons(K['azul'])[1]); d = np.hypot(xx - x, yy - y); a = np.arctan2(yy - y, xx - x); m = d < 41; img[m] = K['azul']; q = np.floor(a * 14 + np.sin(d * .3)).astype(int); img[m & (q % 3 == 0)] = K['azul2']; img[m & (q % 5 == 0) & (d < 34)] = tons(K['azul2'])[3]; img[m & (d > 37)] = tons(K['azul'])[1]; img[(d < 20 + 15 * g) & (d > 13 + 15 * g) & (q % 2 == 0)] = (250, 206, 110); ep.disc(img, x, y, 13 + 15 * g, K['ink']); ep.disc(img, x + 14, y - 17, 7, K['white']); ep.disc(img, x - 14, y + 16, 3, tons(K['azul2'])[4])
    P = [(x + 88 * math.cos(q_), y - 2 + 57 * math.sin(q_)) for q_ in np.linspace(3.2, 6.22, 22)]; [line(img, *p, *r, K['ink'], 10) or line(img, p[0], p[1] - 2, r[0], r[1] - 2, K['sk2'], 6) for p, r in zip(P, P[1:])]; [line(img, x + 88 * math.cos(q_), y - 6 + 57 * math.sin(q_), x + 104 * math.cos(q_), y - 4 + 78 * math.sin(q_), K['ink'], 3) for q_ in np.linspace(3.5, 5.9, 11)]
@cena('corpo', '#5cd0ff')
def _(s, t, w):
    a, b, c = w('pupila'), w('É'), w('O'); img = s.fundo('lab')
    if t < b:
        g = desde(t, a, .6); elipse(img, 122, 244, 84, 54, 'branco'); detalhe_olho(img, 122, 244, g); s.add((30, 176, 214, 300)); t > a and s.painel('ABRIU!', 122, 310); s.humor = 'wow'
    elif t < c: al = int(t * 6) % 2; img[140:] = (img[140:] * (.45 if al else .62) + np.array((220, 48, 56)) * (.5 if al else .3)).astype(np.uint8); [(bloco(img, x - 9, 160, 18, 5, 'aco0'), disc(img, x, 156, 8, K['verm2'], K['ink']), halo(img, x, 156, 54, (255, 90, 80), .6 if al else .25)) for x in (52, 190)]; [line(img, 120 + 66 * math.cos(q), 262 + 66 * math.sin(q), 120 + (92 + 10 * al) * math.cos(q), 262 + (92 + 10 * al) * math.sin(q), K['ouro2'], 2) for q in np.linspace(-2.9, -.25, 8)]; s.remo(120, grita(t), sc=1.25, build=KIM); s.painel('ALERTA!', 120, 170, 'verm2'); s.humor = 'wow'
    else: p = t > w('turbo') - .1; r = 44 if t < w('só') else lerp(44, 12, desde(t, w('só'))); y = 270 + (5 if p and t < w('turbo') + .4 else 0); bloco(img, 122 - r * 1.3, 274, r * 2.6, r * .7, 'aco0', 'aco'); elipse(img, 122, y, r, r * .55, 'verm'); elipse(img, 122, y - r * .1, r * .8, r * .36, 'verm2', None); s.add((122 - r * 1.3, 230, 122 + r * 1.3, 310)); s.painel('TURBO', 122, 186 if r > 20 else 226); s.humor = 'squint' if r < 20 else 'wow'
def gato(img, x, y, t, s=1.):
    """gato rajado: focinho, bigodes, listras, coleira com guizo, rabo que balança"""
    q = lambda a, b: (x + a * s, y + b * s); L = lambda *p: [(*q(a, b), r * s, *q(c, d), k * s) for a, b, r, c, d, k in p]; f = math.sin(t * 4); organico(img, curva([q(-24, -20), q(-36, -26), q(-42, -38 + 2 * f), q(-38 + 4 * f, -52)], 4.6 * s, 3 * s), 'gato', 'pelo'); [organico(img, L((a, -16, 4.6, a, -4, 4)), 'gato', 'pelo') for a in (-20, 13)]; organico(img, L((-16, -21, 12.6, 12, -23, 12)), 'gato', 'pelo'); [organico(img, L((a, -14, 4.6, a + 1, -4, 4.2)), 'gato', 'pelo') or organico(img, L((a + 1, -3, 4, a + 4, -3, 3.4)), 'gato2') for a in (-12, 20)]
    [line(img, *q(a, -34), *q(a - 2, -22), tons(K['gato'])[0], max(1, int(2.4 * s))) for a in (-20, -12, -4, 4)]; [P2(img, [q(26 + a - 7, -46), q(26 + a * 1.3, -62), q(26 + a + 7, -46)], 'gato') or P2(img, [q(26 + a - 3, -48), q(26 + a * 1.25, -57), q(26 + a + 3, -48)], 'rosa2', None) for a in (-8, 8)]; elipse(img, *q(26, -38), 16 * s, 13.5 * s, 'gato'); elipse(img, *q(27, -31), 8 * s, 5.4 * s, 'gato2', None); [line(img, *q(26 + a, -51), *q(26 + a * .8, -45), tons(K['gato'])[0], max(1, int(2 * s))) for a in (-4, 0, 4)]; ps = int(t * 2.4) % 7 == 0; [olho_(img, *q(26 + a, -39), 3.4 * s, .2, ps) for a in (-6, 7)]
    P2(img, [q(25, -34), q(30, -34), q(27.5, -31)], 'rosa'); line(img, *q(27.5, -31), *q(24, -28.5), K['ink'], 1); line(img, *q(27.5, -31), *q(31, -28.5), K['ink'], 1); [line(img, *q(27 + d * 8, -31 + a), *q(27 + d * 22, -33 + a * 2.4), K['branco'], 1) for d in (-1, 1) for a in (-1, 1)]; line(img, *q(15, -26), *q(34, -25), K['verm'], max(2, int(3 * s))); disc(img, *q(26, -22), 2.8 * s, K['ouro2'], K['ink']); return (x - 46 * s, y - 62 * s, x + 49 * s, y)
@cena('conta', '#ffd34d')
def _(s, t, w):
    a, b, c, n = w('cinquenta'), w('gritando'), w('É', 0), w('Não'); 
    if t < c: s.fundo('dojo'); g = t > b; v = 54 if t > w('cinquenta', 1) else 50; s.d(cx_medidor, 122, 238, v if t > a else 0, 60, None, 60); texto(s.img, f'{v} KG' if t > a else '0 KG', 122, 262, 'ink', 3, False); g and som_(s.img, 178, 200, t, 'verm'); g and t > w('Quatro') and s.painel('+4 KG', 122, 312); s.humor = 'wow' if g else 'ok'
    elif t < n: s.fundo('casa'); s.d(gato, 120, 310, t, 1.7); s.painel('4 KG', 196, 292); rect(s.img, 40, 310, 170, 6, K['ink']); s.humor = 'ok'
    else:
        img = s.fundo('des'); mont(img, [(176, 170, 74)], 'rocha', 'neve'); s.add((104, 172, 230, 340)); u = (t - n) % 1.1; s.remo(56, 'lookup' if u > .5 else SOCO1, build=KIM); img_ = img; gx = lerp(70, 150, cl(u / .4)) if u < .4 else 150 - 40 * (u - .4); s.add(gato(img, gx, 270 + (90 * max(0, u - .4) ** 2), t, .7)); s.humor = 'squint'; .36 < u < .5 and s.painel('MIAU', 150, 200, 'white')
@cena('brilho', '#c0a0ff')
def _(s, t, w):
    m, v = w('mil') - .2, w('Você'); img = s.fundo('noite'); 
    if t < m: k = .5 + .5 * math.sin(t * 5); [halo(img, 120, 266, r, (190, 150, 255), q) for r, q in ((104 + 6 * k, .4), (70 + 5 * k, .5))]; [rect(img, 120 + (46 + 22 * math.sin(j * 1.9)) * math.cos(j * .7 + t * .8), 262 + (64 + 14 * math.cos(j)) * math.sin(j * .7 + t * .8), 2 + j % 2, 2 + j % 2, K['roxo2' if j % 3 else 'white']) for j in range(26)]; s.remo(120, breathe(P(armL=(.5, .9, .3), armR=(.5, .9, .3)), t), sc=1.2, build=KIM); t > w('Essa') - .1 and s.painel('EXISTE!', 120, 158); s.humor = 'wow'
    elif t < v: s.remo(80, 'look', build=KIM); s.d(elipse, 176, 250, 38, 24, 'branco'); olho_(img, 176, 250, 15, 0); s.painel('1.000X FRACO', 124, 176); int(t * 3) % 2 and texto(img, '?', 176, 284, 'white', 3); s.humor = 'squint'
    else: s.remo(76, 'shrug', build=KIM, u=t - v); on = int(t * 9) % 5 == 0; s.d(lampada_, 172, 300, 1.4, on, True); s.humor = 'ok'
@cena('placar', '#ffd34d')
def _(s, t, w):
    p = w('parte'); hot = p < t < p + .7; c = w('cabelo') - .3; img = s.fundo('des'); s.humor = 'wow'; g = p + .7 < t < c; s.remo(66, 'recoil' if p < t < p + .7 else grita(t) if g else None, build=KIM, u=t - p); g and som_(img, 82, 250, t)
    if t > p: s.d(C.carimbo, 'EM PARTE', 122, 230 if hot else lerp(230, 170, desde(t, p + .7, .3)), 2); s.tremer = 3 if t < p + .2 else 0; hot and s.zoom(122, 230)
    if t > c: s.remo(166, breathe(IDLE, t), build=GOK); s.d(C.xis, 166, 214, 12)
@cena('loop', '#ffe050')
def _(s, t, w):
    a, b = w('perdeu') - .2, w('você') - .2; img = s.fundo('des'); s.humor = 'wow'
    if t < a: s.remo(118, grita(t), sc=1.2, build=KIM); som_(img, 134, 240, t, 'branco', 4); m = min(10, 1 + int((t - w('Gritou')) * 4)); s.painel(f'{max(1, m)} MIN', 180, 190)
    elif t < b: s.remo(84, pose_for('strain', t - a, t), sc=1.15, build=KIM); texto(img, '...', 118, 230, 'white', 2); s.remo(182, breathe(FESTA, t), sc=1., yaw=-.9); s.humor = 'squint'
    else: s.remo(118, C.apontar(t, w('Comenta'), C.POINTC), sc=1.2, build=KIM)
roda('teste=1 O TESTE; corpo=2 O MOTIVO; conta=3 O TAMANHO; brilho=4 A LUZ', '''
gancho | 0 GRITO DO GOKU/DÁ FORÇA MESMO? ; Cientistas MEDIRAM ISSO! * ; Remo COBAIA: REMO ; Uót MEDIDOR: WATT *
teste | 0 APERTA E COMPARA ; Com RESULTADO *
corpo | 0 OLHA O OLHO ; É CORPO ACORDADO * ; O BOTÃO PEQUENO
conta | 0 FORÇA DA MÃO ; É O PESO DE UM GATO * ; Não SÓ ISSO?
brilho | 0 SEU CORPO BRILHA! ; mil NINGUÉM ENXERGA * ; Você LÂMPADA FRACA
placar | 0 VEREDITO
loop | 0 TESTE REAL ; perdeu SEM VOZ! * ; você E VOCÊ?''', 'gancho .6; teste .5; teste oito .8; conta .5; conta Não .2; brilho mil .2; placar parte .5', 'gancho mais Uót; teste oito; corpo pupila turbo; conta Quatro; brilho Essa; placar parte; loop perdeu Comenta')
