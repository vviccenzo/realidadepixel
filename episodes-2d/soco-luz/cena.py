"""Cavaleiros do Zodíaco: soco na velocidade da luz. 33 km/h x 300 mil km/s; 90% da luz > maior bomba; 100% = infinito."""
from roda import *
cores(cos='#4c2c94', cos2='#6c48bc', arq='#d8cca8', arq2='#f0e8cc', arq0='#a89870', luz='#a0e8ff', luz2='#e8fcff')
C.material('verl', ['#6c1420', '#b42c34', '#e8504c', '#ff9c8c']); C.material('arm', ['#7c5410', '#d09828', '#f8d058', '#fff4b0']); C.material('tun', ['#8c2030', '#c83848', '#e86878', '#f8b0b8'])
CAV = traje('cavaleiro', {'preto2': 'tun', 'preto': 'tun', 'bota_': 'arm'}, capa('branco_', 1.05, 1.), placa_peito('arm', 'ferro_'), ombreiras('arm', 'ferro_', 7.4), cinto('arm', 'ferro_', 0, 2.6), saiote('arm', 8, True, 'ferro_'), botas('arm', 'ferro_', .92), luvas('arm', 'ferro_', .9), faixa('arm', False, 'arm'))
BOX = traje('boxeador', {'preto2': 'pele', 'preto': 'pele', 'bota_': 'verl'}, saiote('verl', 13, True, 'branco_'), cinto('branco_', 'ouro_m', 0, 2.6), luvas('verl', 'branco_', .3), botas('verl', 'branco_', .4))
FUNDOS.update(templo=f_santuario, gin=f_ginasio, espaco=espaco, cid=lambda: f_cidade(True, 6), lab=f_lab)
def punho(img, x, y, r, c='arm', dir=1): return punho_(img, x, y, r, 'ouro' if c == 'arm' else 'verm', dir)
def riscos(img, t, v=500, c='luz', n=14): [rect(img, AW - (t * v * (1 + j % 3 * .4) + j * 61) % (AW + 90), 146 + (j * 43) % 192, 60, 2 + j % 2, K[c]) for j in range(n)]
def mundo(img, u, cx=116, cy=250): explode_grande(img, u, cx, cy)
def estouro(img, x, y, t, k=1.):
    """luz na ponta do punho: raios de tamanhos diferentes, anel, faíscas"""
    halo(img, x, y, 100 * k, (150, 220, 255), .6); [C.poli(img, [(x + 9 * math.cos(a - .16), y + 9 * math.sin(a - .16)), (x + k * (44 + 24 * (j % 3) + 6 * math.sin(t * 20 + j)) * math.cos(a), y + k * (44 + 24 * (j % 3) + 6 * math.sin(t * 20 + j)) * math.sin(a)), (x + 9 * math.cos(a + .16), y + 9 * math.sin(a + .16))], K['luz2' if j % 2 else 'white'], None) for j in range(14) for a in (j * .4488 + t * .9,)]; [ep.disc(img, x, y, r + 2 * math.sin(t * 20), K[c]) for r, c in ((22 * k, 'luz'), (15 * k, 'luz2'), (9 * k, 'white'))]; d = np.hypot((xx - x) * 1., yy - y); R = 24 + (t * 90) % 60; img[(np.abs(d - R) < 1.2) & (yy >= 140)] = K['luz2']; [rect(img, x + (20 + (t * 90 + j * 13) % 66) * math.cos(j * 1.3), y + (20 + (t * 90 + j * 13) % 66) * math.sin(j * 1.3), 2, 2, K['white']) for j in range(16)]
@abertura
def ini(s, t): img = s.fundo('templo'); s.remo(100, C.tremble(SOCO1, t), sc=1.25, build=CAV); estouro(img, 158, 258, t); s.humor = 'wow'; s.tremer = 1
@cena('gancho', '#80e0ff')
def _(s, t, w):
    a, b, r = w('se'), w('Não'), w('Remo'); s.humor = 'wow'
    if t < a: ini(s, t)
    elif t < b: s.fundo('templo'); s.remo(100, SOCO0, sc=1.25, build=CAV); s.painel('??', 170, 210, 'white'); s.humor = 'squint'
    elif t < r: img = s.fundo('cid'); u = cl((t - w('cidade') + .3) / .7); t > w('cidade') - .3 and mundo(img, u, 116, 330); s.tremer = 3 if u > 0 else 0; u < .1 and s.remo(80, 'lookup', build=CAV)
    else: s.fundo('gin'); s.remo(100, SOCO0 if t < w('Uót') else C.apontar(t, w('Uót')), build=CAV)
@cena('real', '#ff8a5a')
def _(s, t, w):
    a, b = w('uns'), w('É'); img = s.fundo('gin'); u = (t * 1.2) % 1; h = .36 < u < .6; t < b and s.d(saco, 186, 286, 98, 14 if h else 4 * math.sin(t * 6)); h and t < b and [line(img, 166 + 8 * math.cos(q), 246 + 8 * math.sin(q), 166 + 26 * math.cos(q), 246 + 26 * math.sin(q), K['ouro2'], 3) for q in np.linspace(1.9, 4.4, 6)]
    if t < b: s.remo(112, soco(u, t), sc=1.3, build=BOX); t > a and s.painel('33 KM/H', 90, 176); h and s.painel('POF', 200, 290, 'white') if t > w('Já') else None
    else:
        img = s.fundo('cid'); x = 118; [rect(img, (j * 67 - t * 300) % 320 - 30, 176 + j * 21, 22, 1, K['white']) for j in range(7)]; s.d(bicicleta, x, 342, t); s.remo(x - 12, P(legL=(1.1 + .4 * math.sin(t * 9), .05, 1.2), legR=(1.1 - .4 * math.sin(t * 9), .05, 1.2), armL=(1.1, .1, .3), armR=(1.1, .1, .3), chest=(.4, 0, 0), head=(-.3, 0, 0)), 310, 1.1, shadow=False); s.painel('33 KM/H', 118, 170) if t < w('Já') else s.painel('JÁ MACHUCA!', 118, 170)
@cena('luz', '#ffe060')
def _(s, t, w):
    a, b, c = w('Trezentos'), w('No'), w('É'); s.humor = 'wow'
    if t < a: img = s.fundo('espaco'); s.d(sol, 60, 240, 34, t); [rect(img, 100 + ((t * 200 + j * 40) % 160), 236 + (j % 3 - 1) * 14, 24, 3, K['ouro2']) for j in range(5)]
    elif t < b: img = s.fundo('espaco'); riscos(img, t, 900, 'ouro2', 9); s.painel(milhar(conta(t, a, 300000, .9)), 120, 206, sc=4); s.painel('KM POR SEGUNDO', 120, 250, 'white')
    elif t < c: img = s.fundo('espaco'); s.d(terra, 118, 246, 58, t); u = (t - b) * 5; [disc(img, 118 + 82 * math.cos(u - k * .1), 246 + 34 * math.sin(u - k * .1), 6 - k * .5, K['ouro2'] if k else K['white']) for k in range(10, -1, -1) if math.sin(u - k * .1) > -.15 or abs(math.cos(u - k * .1)) > .72]; n = int(2.5 * cl((t - w('piscar')) / 1.6) * 10) / 10; s.painel(f'{n:.1f} VOLTAS'.replace('.', ','), 118, 312)
    else: img = s.fundo('espaco'); punho(img, 60, 300, 15, 'luva'); s.add((24, 284, 76, 316)); riscos(img, t, 900, 'ouro2', 6); s.painel('30 MILHÕES X', 118, 190, sc=2); s.painel('MAIS RÁPIDA', 118, 216, 'white')
@cena('quase', '#ff5a5a')
def _(s, t, w):
    a, m, o = w('noventa'), w('maior'), w('O', 0); o = w('ar'); s.humor = 'wow'
    if t < w('Só'): img = s.fundo('espaco'); riscos(img, t, 700); s.d(punho, 124, 246, 40); [P2(img, [(172 + k * 9, 246 - 34 + k * 6), (186 + k * 9, 246), (172 + k * 9, 246 + 34 - k * 6)], 'luz', None) for k in (0, 1)]; t > a and s.painel('90% DA LUZ', 118, 176); s.tremer = 1
    elif t < o - .2:
        img = s.fundo('lab'); q = surge(t, w('Só') + .3, .5); q2 = surge(t, m, .5) if t > m else 0; s.d(barra, 56, 322 - 90 * q, 42, 90 * q, K['cinza']) if q > .05 else None; q2 > .05 and s.d(barra, 142, 322 - 146 * q2, 42, 146 * q2, K['verm']); texto(img, 'BOMBA', 77, 326, 'white', 2); texto(img, 'SOCO', 163, 326, 'white', 2); s.tremer = 2 if q2 and t < m + .3 else 0; texto(img, 'RECORDE', 77, 300, 'white', 1)
    else: img = s.fundo('espaco'); s.d(punho, 96, 246, 34); halo(img, 150, 246, 70, (255, 170, 90), .6); [disc(img, 136 + (j % 5) * 9 + 2 * math.sin(t * 30 + j) + abs((j * 13) % 78 - 39) * -.3, 206 + (j * 13) % 78, 4 + j % 3, K[('fogo2', 'white', 'lar')[j % 3]], K['fogo0']) for j in range(34)]; [line(img, 196 + j % 3 * 6, 206 + j * 9, 226, 200 + j * 10, K['fogo2'], 1) for j in range(9)]; s.tremer = 2; s.painel('AR ESMAGADO', 120, 306)
@cena('parede', '#c8a0ff')
def _(s, t, w):
    a, i, n = w('Cada'), w('infinito') - .3, w('Nem'); img = s.fundo('lab'); s.humor = 'wow'
    if t < n:
        x0, y0 = 34, 322; line(img, x0, y0, 212, y0, K['ink'], 3); line(img, x0, y0, x0, 160, K['ink'], 3); [rect(img, 196, y, 3, 8, K['verm']) for y in range(148, 322, 14)]; texto(img, 'LUZ', 188, 326, 'verm', 2); u = .95 * cl((t - S['parede'] - .4) / (i - S['parede'] - .4)); u = u if t < i else .985; f = lambda k: 16 * (1 / math.sqrt(1.0001 - k * k) - 1); ks = np.linspace(0, u, 60); pts = [(x0 + k * 163, max(146, y0 - 4 - f(k) * 1.9)) for k in ks]; [line(img, *p, *q, K['ink'], 6) for p, q in zip(pts, pts[1:])]; [line(img, *p, *q, K['roxo2'], 3) for p, q in zip(pts, pts[1:])]; X, Y = pts[-1]; s.d(punho, X - 6, Y - 14, 11, 'luva'); texto(img, 'ENERGIA', 78, 166, 'white'); t > i and s.painel('INFINITA!', 100, 210); s.tremer = 2 if i < t < i + .4 else 0
    else: img = s.fundo('espaco'); s.remo(74, 'shrug', u=t - n, build=CAV); [img.__setitem__((np.abs(np.hypot((xx - 176) / (1 + .3 * k), (yy - 240) / (.5 + .1 * k)) - (18 + 9 * k)) < 2) & ((np.arctan2(yy - 240, xx - 176) + t * 2 + k) % 2 < 1.2), K['roxo2' if k % 2 else 'rosa2']) for k in range(4)]; disc(img, 176, 240, 9, K['white']); s.painel('SEM SALDO', 168, 296)
@cena('placar', '#ffd34d')
def _(s, t, w):
    p = w('impossível'); hot = p < t < p + .7; s.fundo('templo'); s.remo(74, 'recoil' if t > p else None, build=CAV, u=t - p)
    if t > p: s.d(C.carimbo, 'IMPOSSÍVEL', 120, 236 if hot else lerp(236, 168, desde(t, p + .7, .3)), 2); s.humor = 'wow'; s.tremer = 3 if t < p + .2 else 0; hot and s.zoom(120, 236)
    n = w('Nada')
    if t > n: s.d(balanca, 168, GROUND, 'PESO', w=74); s.d(punho, 172, 290, 16); s.d(C.xis, 196, 226, 12)
@cena('loop', '#80e0ff')
def _(s, t, w):
    d, v, a, c = w('Deu'), w('vinte'), w('A'), w('você') - .2; s.humor = 'wow'
    if t < a: img = s.fundo('gin'); s.d(saco, 184, 286, 98, 10 * math.sin((t - d) * 9) * math.exp(-max(0, t - d)) if t > d else 0); s.remo(114, soco(t - d, t) if t - d < 1 else 'look', sc=1.25, build=CAV); t > v and s.painel('20 KM/H', 80, 176); s.humor = 'squint' if t > v else 'ok'
    elif t < c: img = s.fundo('cid'); s.remo(74, C.apontar(t, a), build=CAV); x, y = 120, 256; m = (xx > x + 8) & (xx < 262) & (np.abs(yy - y) < 5 + (xx - x - 8) * .56) & (yy >= 140) & (yy < 346); img[m] = (img[m] * .35 + np.array((255, 236, 150)) * .65).astype(np.uint8); m &= np.abs(yy - y) < 3 + (xx - x - 8) * .28; img[m] = (img[m] * .5 + np.array((255, 252, 220)) * .5).astype(np.uint8); bloco(img, x - 22, y - 5, 24, 10, 'ink'); bloco(img, x, y - 8, 10, 16, 'aco'); rect(img, x - 14, y - 6, 6, 3, K['verm2']); s.add((106, 196, 222, 316)); s.painel('LANTERNA!', 160, 250, 'white')
    else: s.fundo('templo'); s.remo(110, C.apontar(t, w('Comenta'), C.POINTC), sc=1.2, build=CAV)
roda('real=1 O SOCO REAL; luz=2 A LUZ; quase=3 QUASE LÁ; parede=4 O LIMITE', '''
gancho | 0 SOCO DA LUZ/CAVALEIROS DO ZODÍACO ; Não ADEUS, CIDADE! * ; Remo COBAIA: REMO ; Uót MEDIDOR: WATT *
real | 0 BOXEADOR OLÍMPICO ; É IGUAL A UMA BIKE *
luz | 0 QUÃO RÁPIDA? ; No NUM PISCAR DE OLHO * ; É SOCO X LUZ
quase | 0 MÃO TURBINADA ; Só PIOR QUE BOMBA * ; ar E O AR?
parede | 0 POR QUE NÃO 100%? ; infinito-.3 NÃO TEM FIM * ; Nem O UNIVERSO NÃO PAGA
placar | 0 VEREDITO
loop | 0 TESTE REAL ; A GOLPE DE LUZ! * ; você E VOCÊ?''', 'gancho .9; real .3; luz .7; quase .9; parede .4; parede infinito 0.0; placar .05', 'gancho Não Uót; real uns; luz Trezentos; quase maior; parede infinito; placar impossível; loop vinte Comenta')
