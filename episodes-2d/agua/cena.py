"""Naruto: dá pra correr em cima da água? Lagarto que corre na água, tapa/buraco de ar, tamanho e a conta da pessoa."""
from roda import *
cores(lag='#58b048', lag2='#a0e070', lag0='#2c6c34', cueca='#f08030')
RIO = 304
C.material('laran', ['#8c2c14', '#d0541c', '#f48434', '#fcc070']); C.material('azn', ['#141c3c', '#243868', '#3c5898', '#7c9cd8'])
NIN = traje('ninja', {'preto2': 'laran', 'preto': 'laran', 'bota_': 'azn'}, faixa('azn', True, 'ferro_'), cinto('breu', 'ferro_', 1), ombreiras('breu', None, 5.6), gola('branco_', True), listra('breu', 6, 1.2), botas('azn', None, .35), luvas('azn', None, .2))
ATL = traje('atleta', {'preto2': 'laran', 'preto': 'pele', 'bota_': 'branco_'}, emblema('branco_', 'circulo', 2, .9), listra('branco_', -6, 1.), saiote('azn', 9))
FUNDOS.update(lago=f_lago, corte=f_corte_agua, noite=lambda: f_liso('#143044', 'fund2', 'fund0', 'fund'), pista=lambda: f_campo(seed=1))
def ondas(img, t, v=1., y0=270):
    for j in range(15): x = (j * 71 - t * v * (60 + j % 4 * 25)) % (AW + 50) - 40; q = y0 + (j * 47) % 200; rect(img, x, q, 18 + j % 3 * 8, 1, tons(K['agua2'])[3]); rect(img, x + 4, q + 1, 12 + j % 3 * 6, 1, K['agua2'])
def splash(img, x, y, t, k=1.):
    e = (.6 + .4 * math.sin(t * 20)) * k; [img.__setitem__((np.abs(np.hypot((xx - x) / 2.6, yy - y - 2) - r * k) < .8) & (yy > 262), K['agua3']) for r in (7 + 3 * ((t * 3) % 1), 13 + 4 * ((t * 3) % 1))]; P2(img, [(x - 15 * k, y + 2), (x - 20 * k, y - 15 * e), (x - 9 * k, y - 6), (x - 8 * k, y - 25 * e), (x, y - 5), (x + 7 * k, y - 18 * e), (x + 8 * k, y - 4), (x + 18 * k, y - 11 * e), (x + 14 * k, y + 2)], 'agua3', None)
    for j in range(13): u = (t * 2.6 + j * .37) % 1; a = 2.4 + (j % 9) * .22; r = max(1, 3.4 * (1 - u)); disc(img, x + k * 38 * u * math.cos(a) * 1.4, y - k * (52 * u - 52 * u * u) * abs(math.sin(a)) * 1.6, r, K['branco'] if j % 3 == 0 else K['agua3'])
def lagarto(img, x, y, t, s=1., v=9., corre=True):
    """basilisco: crista tripla, cauda listrada, dedos com franjas, papo claro, escamas"""
    q = lambda a, b: (x + a * s, y + b * s); f = math.sin(t * v); L = lambda *p: [(*q(a, b), r * s, *q(c, d), k * s) for a, b, r, c, d, k in p]
    def perna(g, c, fr):
        kx, ky = 5 + 13 * g, -14; fx, fy = 1 + 21 * g, -2 - 8 * max(0, -g * fr); organico(img, L((-1, -22, 5.5, kx, ky, 3.6), (kx, ky, 3.6, fx, fy, 2.2)), c, 'folha'); [organico(img, L((fx, fy, 1.5, fx + e, fy + 1 + abs(d), .8)), c) for e, d in ((9, 0), (7, 1.5), (4, 2))]; s > 1 and [rect(img, *q(fx + e, fy + 2), 2, 2, K['lag2']) for e in (3, 6, 9)]
    perna(-f, 'lag0', -1); tail = [q(-6, -24), q(-20, -28 + 3 * f), q(-34, -27 - 1 * f), q(-48, -27 - 5 * f), q(-62, -32 + 6 * f), q(-76, -37 + 9 * f)]; organico(img, curva(tail, 6.2 * s, 1. * s), 'lag', 'folha')
    for i in range(1, 5):
        for e in (.25, .75): a, b = tail[i - 1], tail[i]; X, Y = a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e; r = (5.6 - (i - 1 + e) * 1.05) * s; r > 1.5 and line(img, X, Y - r, X + 1, Y + r, K['lag0'], max(1, int(1.6 * s)))
    P2(img, [q(-34, -28 - f), q(-28, -38 + f), q(-20, -36), q(-14, -40), q(-8, -30)], 'lag0'); organico(img, L((8, -34, 2.6, 14 + 5 * f, -27, 2), (14 + 5 * f, -27, 2, 20 + 4 * f, -29, 1.3)), 'lag0'); P2(img, [q(-12, -26), q(-12, -39), q(-3, -46), q(4, -47), q(10, -52), q(9, -38), q(0, -28)], 'lag0'); [line(img, *q(-9 + k * 4.5, -28 - k * 3.4), *q(-10 + k * 4.5, -37 - k * 3.6), tons(K['lag'])[3], 1) for k in range(4)]
    organico(img, L((-5, -23, 8, 5, -33, 8.4), (5, -33, 8.4, 13, -43, 5.4)), 'lag', 'folha'); organico(img, L((3, -21, 3.4, 11, -30, 3.8), (11, -30, 3.8, 16, -39, 2.8)), 'lag2', None, False); [line(img, *q(4 + k * 3, -20 - k * 4.5), *q(10 + k * 2.6, -23 - k * 4.4), K['lag'], 1) for k in range(4)]
    P2(img, [q(8, -48), q(-1, -62), q(9, -66), q(18, -61), q(20, -50)], 'lag0'); [line(img, *q(11 + k * 2, -50), *q(4 + k * 5, -62 - k), tons(K['lag'])[3], 1) for k in range(3)]; ab = 1.6 if corre and f > .3 else 0; organico(img, L((20, -42 + ab, 3.2, 32, -41 + ab, 1.8)), 'lag2'); organico(img, L((14, -48, 6.6, 20, -48, 6), (20, -48, 5.6, 33, -45, 2.8)), 'lag', 'folha'); line(img, *q(20, -43.5), *q(34, -43.5), K['ink'], max(1, int(s))); disc(img, *q(33, -46), max(.8, .8 * s), K['ink'])
    ep.disc(img, *q(19, -50), 4.4 * s, K['ink']); ep.disc(img, *q(19, -50), 3.6 * s, (252, 208, 72)); ep.disc(img, *q(20, -50), 1.7 * s, K['ink']); ep.disc(img, *q(18.4, -51.4), max(.8, .9 * s), K['branco']); organico(img, L((7, -33, 3, 15 - 5 * f, -26, 2.2), (15 - 5 * f, -26, 2.2, 21 - 5 * f, -29, 1.4)), 'lag', 'folha'); perna(f, 'lag', 1); return (x - 78 * s, y - 67 * s, x + 37 * s, y)
def pe(img, x, y):
    """pata de trás em detalhe: escamas, garras e as franjas que abrem no tapa"""
    organico(img, [(x - 8, y - 190, 22, x - 20, y - 40, 11), (x - 20, y - 40, 11, x - 16, y - 12, 10)], 'lag', 'folha')
    for i, (ex, ey, c) in enumerate(((30, -13, 'lag0'), (46, -8, 'lag'), (40, -3, 'lag'))): organico(img, [(x - 14, y - 11, 8 - i, x + ex * .5, y + ey - 3, 5.4), (x + ex * .5, y + ey - 3, 5.4, x + ex, y + ey, 3.6)], c, 'folha'); P2(img, [(x + ex + 1, y + ey - 3), (x + ex + 11, y + ey + 2), (x + ex + 1, y + ey + 3)], 'branco'); [P2(img, [(x + 2 + k * 8, y + ey - 1), (x + 9 + k * 8, y + ey - 1), (x + 6 + k * 8, y + ey + 7)], 'lag2') for k in range(int(ex // 9))]
    organico(img, [(x - 16, y - 7, 7, x - 32, y - 3, 3.5)], 'lag', 'folha'); [line(img, x - 28 + 2 * (k % 2), y - 80 + k * 9, x - 10, y - 78 + k * 9, K['lag0'], 1) for k in range(6)]; return (x - 37, y - 90, x + 58, y + 4)
def corre(s, x, y, t, k=1.): splash(s.img, x - 6, y, t, k); s.remo(x, correr(t, 2.2, True), y, 1.2, build=NIN, shadow=False); splash(s.img, x + 10, y + 2, t + .3, k * .7)
@abertura
def ini(s, t): s.fundo('lago'); ondas(s.img, t, 3); corre(s, 116 + 4 * math.sin(t * 2), RIO + 14, t, 1.3)
@cena('gancho', '#ffa040')
def _(s, t, w):
    if t < w('Dá'): ini(s, t); s.humor = 'wow'
    elif t < w('Tem'): s.fundo('lago'); ondas(s.img, t, 3); corre(s, 116 + 4 * math.sin(t * 2), RIO + 14, t, 1.3); s.painel('??', 176, 206, 'white'); s.humor = 'squint'
    elif t < w('O', 0) or t < w('Remo'): s.fundo('lago'); ondas(s.img, t, 2); splash(s.img, 126, RIO + 18, t, 1.2); s.d(lagarto, 120 + 5 * math.sin(t * 2), RIO + 18, t, 1.9, 16); s.humor = 'wow'; s.tremer = 1 if t < w('Tem') + .3 else 0
    else:
        s.fundo('lago'); ondas(s.img, t, .3); rect(s.img, 0, 316, 132, 40, K['ink']); [bloco(s.img, x, 317, 24, 40, 'mad', 'mad2') for x in range(2, 130, 26)]; u = t - w('molha')
        s.remo(98, P(armL=(.6, .4, .3), armR=(.3, .6, .3), legL=(.9, .05, .2), chest=(-.1, 0, 0)) if u > 0 else C.waving(t), 317, 1.2, build=NIN); u > 0 and splash(s.img, 142, 318, t, .5); s.humor = 'wow' if t > w('Uót') else 'ok'
@cena('lagarto', '#8ce060')
def _(s, t, w):
    if t < w('Quando'): s.fundo('lago'); rect(s.img, 34, 306, 190, 18, K['ink']); bloco(s.img, 36, 307, 186, 18, 'mad', 'mad2'); s.d(lagarto, 126, 308, 0, 2.0, 0)
    elif t < w('Ele'):
        a = w('quatro'); s.fundo('lago'); u = cl((t - w('correndo')) / (w('afundar') - w('correndo') + .3)); X = lerp(40, 196, u); f = t > w('afundar') + .1; ondas(s.img, t, .5); Y = 312 + (min(60, (t - w('afundar')) * 90) if f else 0)
        lagarto(s.img, X, Y, t, 1.25, 16); s.img[max(RIO, 313):] = s.base[313:]; ondas(s.img, t, .5, 316); splash(s.img, X, 312, t, 1.3); s.add((X - 60, 240, X + 40, 312)) if not f else None
        if t > a: line(s.img, 40, 330, X, 330, s.acc, 3); s.painel('4,5 METROS', 126, 188)
    else: s.fundo('pista'); s.d(lagarto, 70 + 4 * math.sin(t * 3), GROUND, t, 1.3, 13); s.remo(176, andar(t, 1.1), build=NIN); s.humor = 'ok'; t > w('caminha') and s.painel('EMPATE!', 120, 186)
@cena('tapa', '#5cd0ff')
def _(s, t, w):
    s.fundo('corte'); img = s.img; k = 0 if t < w('bate') else 1 if t < w('Aí') else 2 if t < w('Tapa') else None; s.humor = 'wow'
    if k is None:
        fs = [w('Tapa'), w('buraco', 1), w('puxa', 1), w('Perdeu'), w('Afundou')]; i = sum(t > a for a in fs); k = [0, 1, 1, 2, 2, 3][i]; i in (1, 2, 3) and s.painel(['TAPA', 'BURACO', 'PUXA!'][i - 1], 60, 164)
    y = {0: 206 - 6 * abs(math.sin(t * 5)), 1: 290, 2: 236 + 8 * math.sin(t * 9), 3: 318}[k]
    if k in (1, 2):
        d = 1. if k == 1 else .6 + .3 * math.sin(t * 9); m = (np.abs(xx - 126) < 52 * d * (1 - .25 * np.clip((yy - 240) / 60, 0, 1))) & (yy >= 240) & (yy < 294); img[m] = (img[m] * .2 + np.array(K['ceu2']) * .8).astype(np.uint8); m2 = (np.abs(xx - 126) < 55 * d) & (yy >= 240) & (yy < 297) & ~m & (np.abs(xx - 126) < 55 * d * (1 - .22 * np.clip((yy - 240) / 60, 0, 1))); img[m2] = K['agua3']; k == 1 and t < w('Aí') and s.painel('AR', 196, 252, 'white')
        [disc(img, 126 + sg * (58 + 14 * ((t * 2 + j * .3) % 1)), 238 - 26 * math.sin(math.pi * ((t * 2 + j * .3) % 1)), 3, K['agua3']) for sg in (-1, 1) for j in range(4)]
    if k == 3: bolhas(img, t, 9, 90, 170, 300, 244)
    s.d(pe, 122, y); s.tremer = 2 if k == 1 and int(t * 3) % 3 == 0 else 0
@cena('peso', '#ffd34d')
def _(s, t, w):
    s.fundo('corte'); img = s.img; ondas(img, t, .6, 250); a, b = w('dois'), w('duzentos'); q = t > w('Quanto')
    if t > a - .3: s.d(lagarto, 62, 242, t, .62, 16); s.d(barra, 26, 326 - 60, 26, 60, K['vd']); texto(img, '2 G', 74, 276, 'white'); t > w('dobro') and s.painel('SOBRA!', 82, 300, 'vd')
    else: s.d(lagarto, 126, 244, t, 1.4, 16)
    if t > b: s.d(lagarto, 176, 242 + 3 * math.sin(t * 8), t, 1.35, 16); s.d(barra, 138, 326 - 24, 26, 24, K['lar']); texto(img, '200 G', 194, 276, 'white'); t > w('raspando') - .4 and s.painel('QUASE', 194, 300, 'lar')
    s.humor = 'squint' if q else 'ok'
@cena('pessoa', '#ff7050')
def _(s, t, w):
    tm = w('mais'); tp = w('pernas') - .3
    if t < tm: s.fundo('lago'); ondas(s.img, t, 6); corre(s, 74, RIO + 14, t * 1.6, 1.6); s.d(cx_medidor, 178, 236, 98 * desde(t, w('quase'), 1.) + 2 * math.sin(t * 20), 120, 'KM/H', 38); s.painel('100', 178, 280); s.humor = 'wow'; s.tremer = 1
    elif t < tp: s.fundo('pista'); q = surge(t, tm, .6); tabela(s.img, 28, 176, 150, [('RECORDE', 44, 'ouro', '44 KM/H'), ('NA ÁGUA', 100, 'agua', '100 KM/H')], 100, 20, 8, q); s.add((28, 176, 216, 262)); s.remo(194, 'lookup', sc=.9, build=ATL); s.humor = 'wow'
    else:
        s.fundo('pista'); n = 1 + int(14 * cl((t - w('quinze')) / .9)) if t > w('quinze') else 1; [C.putc(s.img, pose_for('flex', .8, t + i * .2), 32 + (i % 5) * 42 + (i // 5) * 8, 262 + (i // 5) * 38, .62, build=ATL, shadow=False) for i in range(n)]; s.add((14, 204, 224, 340)); s.painel(f'{n}X', 126, 172); s.humor = 'wow'
@cena('placar', '#ffd34d')
def _(s, t, w):
    p = w('impossível') + .1; s.fundo('lago'); ondas(s.img, t); 
    if t < w('só'): s.remo(58, 'recoil' if t > p else None, 318, 1.15, build=NIN, u=t - p) if t > p else s.remo(58, None, 318, 1.15, build=NIN); splash(s.img, 58, 320, t, .3)
    else: R_.solo(s.img, 300, K['areia'], 'areia'); elipse(s.img, 74, 332, 66, 11, 'agua2', 'areia0'); [rect(s.img, 34 + k * 16, 330 + k % 3 * 3, 10, 1, K['agua3']) for k in range(5)]; s.remo(74, andar(t, 1.3), 328, build=NIN); splash(s.img, 74, 326, t, .8)
    if t > p: hot = t < p + .7; s.d(C.carimbo, 'IMPOSSÍVEL', 128, 226 if hot else lerp(226, 178, desde(t, p + .7, .3)), 2); s.humor = 'wow'; hot and s.zoom(128, 226); s.tremer = 3 if t < p + .2 else 0
@cena('loop', '#ffa040')
def _(s, t, w):
    a, b, c = w('atravessou'), w('Por'), w('você') - .2
    if t < b: s.fundo('lago'); ondas(s.img, t, 3); corre(s, lerp(60, 170, cl((t - S['loop']) / (b - S['loop']))), RIO + 14, t, 1.3); s.humor = 'wow'
    elif t < c: s.fundo('corte'); bolhas(s.img, t, 12, 60, 200, 330, 246); s.remo(lerp(90, 160, cl((t - b) / 1.6)), andar(t, .8), 340, build=NIN, shadow=False); s.img[:] = s.img; s.painel('GLUB', 60, 262, 'white'); s.humor = 'squint'
    else: s.fundo('lago'); ondas(s.img, t, .4); rect(s.img, 0, 316, 200, 40, K['ink']); [bloco(s.img, x, 317, 24, 40, 'mad', 'mad2') for x in range(2, 190, 26)]; s.remo(110, C.apontar(t, w('Comenta'), C.POINTC), 317, 1.2, build=NIN); s.humor = 'wow'
roda('lagarto=1 O LAGARTO; tapa=2 O TRUQUE; peso=3 O PESO; pessoa=4 E VOCÊ?', '''
gancho | 0 NARUTO NA ÁGUA/DÁ PRA CORRER? ; Tem UM BICHO CORRE! * ; Remo COBAIA: REMO ; Uót MEDIDOR: WATT *
lagarto | 0 FOGE NA ÁGUA ; Ele NEM É RÁPIDO *
tapa | 0 O PÉ BATE ; Aí E SAI RÁPIDO * ; Tapa OLHA O RITMO
peso | 0 SÓ PRA LEVE ; Quanto CRESCEU, PIOROU *
pessoa | 0 QUE VELOCIDADE? ; mais O DOBRO DO RECORDE * ; pernas 15 ATLETAS
placar | 0 VEREDITO
loop | 0 TESTE REAL ; Por POR BAIXO! * ; você E VOCÊ?''', 'gancho .5; gancho Dá .3; gancho Tem .8; tapa .7; peso .5; pessoa .2; placar .05', 'gancho Tem Uót; tapa bate Afundou; pessoa quase quinze; placar impossível; loop Por Comenta')
