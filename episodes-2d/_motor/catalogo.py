"""Catálogo do diretor: cenários, objetos, poses e trajes prontos, cada um com as palavras que o chamam no roteiro.
Objeto novo:  @obj('nome', largura, altura, 'palavras que chamam', chao=True, som='whoosh', arg=(padrões,))
              def _(g, t, u, *arg): ...     g = lápis já na posição e no tamanho certos (y negativo = para cima);
              t = relógio do vídeo; u = segundos desde que o objeto entrou (use para encher, crescer, quebrar)"""
from roda import *
CAT, TRAJES, POR_PALAVRA, CENARIOS = {}, {'remo': REMO}, {}, {}
class Peca:
    def __init__(s, **k): s.__dict__.update(k)
class G:
    """lápis: desenha em coordenadas do objeto, com escala"""
    def __init__(g, img, x, y, s): g.i, g.x, g.y, g.s = img, x, y, s
    def q(g, a, b): return g.x + a * g.s, g.y + b * g.s
    def b(g, x, y, w, h, c): X, Y = g.q(x, y); return bloco(g.i, X, Y, max(2, w * g.s), max(2, h * g.s), c)
    def r(g, x, y, w, h, c): X, Y = g.q(x, y); rect(g.i, X, Y, max(1, w * g.s), max(1, h * g.s), k_(c))
    def e(g, x, y, a, b, c, borda='ink'): return elipse(g.i, *g.q(x, y), max(1, a * g.s), max(1, b * g.s), c, borda)
    def d(g, x, y, r, c, ol='ink'): return disc(g.i, *g.q(x, y), max(1, r * g.s), k_(c), K[ol] if ol else None)
    def f(g, x, y, r, c): ep.disc(g.i, *g.q(x, y), max(.8, r * g.s), k_(c))
    def P(g, c, *p, borda='ink'): return P2(g.i, [g.q(*a) for a in p], c, borda)
    def l(g, c, w, *p, ink=0):
        for W_, C_ in (((w + ink) * g.s, 'ink'), (w * g.s, c)) if ink else ((w * g.s, c),): [line(g.i, *g.q(*a), *g.q(*b), k_(C_), max(1, int(round(W_)))) for a, b in zip(p, p[1:])]
    def o(g, c, *L, tex=None, borda=True): return organico(g.i, [(*g.q(a, b), r * g.s, *g.q(e, f), k * g.s) for a, b, r, e, f, k in ((*q, *q) if len(q) == 3 else q for q in L)], c, tex, borda)
    def t(g, s, x, y, c='ink', sc=1, ol=False): return texto(g.i, str(s), *g.q(x, y), c, max(1, int(round(sc * g.s))), ol)
    def h(g, x, y, r, c, k=.45): halo(g.i, *g.q(x, y), r * g.s, k_(c), k)
    def z(g, x, y, r, olha=.25, pisca=False): olho_(g.i, *g.q(x, y), r * g.s, olha, pisca)
def tm(c, i): return tons(k_(c))[i]
def obj(nome, w, h, palavras='', chao=True, som=None, arg=(), fixo=False):
    def d(fn):
        def f(img, x, y, t, u, s, *a):
            fn(G(img, x, y, s), t, u, *a); return None if fixo else (x - w * s / 2, y - h * s, x + w * s / 2, y) if chao else (x - w * s / 2, y - h * s / 2, x + w * s / 2, y + h * s / 2)
        CAT[nome] = Peca(f=f, w=w, h=h, chao=chao, som=som, arg=arg, fixo=fixo); [POR_PALAVRA.setdefault(p, nome) for p in palavras.split()]; return fn
    return d
def cen(nome, palavras=''):
    def d(f): CENARIOS[nome] = f; palavras and LEX_FUNDO.setdefault(nome, set()).update(palavras.split()); return f
    return d
LEX_FUNDO = {}
def fundo_ok(n):
    if n not in CENARIOS and n not in FUNDOS: raise SystemExit(f'NÃO TENHO O CENÁRIO "{n}"; tenho: ' + ', '.join(sorted(CENARIOS)))
def garante(n): fundo_ok(n); n in FUNDOS or FUNDOS.update({n: CENARIOS[n]})
def mola(k): return 1 + math.exp(-5 * k) * -math.cos(9 * k) * .7 if k > .05 else .35
# ================= poses =================
LEX_POSE = {'corre': {'corre', 'correr', 'correu', 'corria', 'fugir', 'foge', 'corridinha', 'corrida'}, 'anda': {'anda', 'andar', 'caminha', 'passear', 'foi'}, 'soco': {'soco', 'golpe', 'bate', 'socar'}, 'treme': {'medo', 'treme', 'frio', 'nervoso', 'susto'}, 'forca': {'forca', 'puxa', 'puxar', 'segura', 'aguenta', 'carrega'}, 'festa': {'ganhou', 'conseguiu', 'arrasar', 'rico'}, 'cai': {'cai', 'caiu', 'cair', 'queda', 'pula'}, 'dorme': {'dorme', 'dormir', 'dormindo'}, 'pensa': {'pensa', 'lembrar', 'sera', 'acha'}, 'desmaia': {'desmaiou', 'apagou', 'morre'}, 'flex': {'forte', 'musculo', 'superforte'}, 'nada': {'nada-na-agua', 'nadar', 'mergulha', 'mergulhador'}, 'aponta': {'olha', 'veja'}, 'voa': {'voa', 'voar', 'voando'}}
PENSA = P(armL=(1.7, .1, 2.3), armR=(.5, .1, 1.7), head=(.1, .25, .12)); CRUZA = P(armL=(.75, -.15, 1.9), armR=(.7, -.15, 1.9), head=(-.05, .1, 0)); TOCA = P(pel=(.5, 0, 0), chest=(.65, .1, 0), legL=(1.5, .1, 1.7), legR=(.2, .1, 1.6), armL=(1.05, .1, .1), armR=(.3, .3, .9), head=(-.4, 0, 0)); ERGUE = P(armL=(2.85, .3, .1), armR=(2.85, .3, .1), legL=(.1, .3, .2), legR=(-.1, .3, .2)); GRUDA = P(armL=(2.3, .5, .5), armR=(2.0, .5, .8), legL=(.9, .4, 1.4), legR=(.3, .4, .7), chest=(.1, 0, 0), head=(-.35, 0, 0)); SURPR = P(armL=(1.5, .7, 1.5), armR=(1.5, .7, 1.5), head=(-.2, 0, 0), chest=(-.12, 0, 0)); MAOS = P(armL=(.95, -.2, 1.75), armR=(.95, -.2, 1.75), legL=(.2, .15, .4), legR=(-.2, .15, .3)); TOCAF = P(armL=(1.5, .1, .1), armR=(.3, .2, .6), chest=(.12, .2, 0))
_DEIT = {'dorme': -88, 'deita': -88, 'desmaia': -88, 'flexao': 70, 'nada': 78, 'voa': 74, 'boia': -84}
def pose_(n, t, u):
    sw = math.sin(t * 6)
    return {'parado': lambda: breathe(IDLE, t), 'olha': lambda: pose_for('look', u, t), 'cima': lambda: pose_for('lookup', u, t), 'aponta': lambda: keyp([(0, breathe(IDLE, t)), (.2, C.POINT), (9, C.POINT)], u), 'camera': lambda: keyp([(0, breathe(IDLE, t)), (.2, C.POINTC), (9, C.POINTC)], u), 'anda': lambda: andar(t, 1.1), 'corre': lambda: correr(t, 1.9), 'ninja': lambda: correr(t, 2, True), 'soco': lambda: soco((u * .85) % 1, t), 'socou': lambda: C.tremble(SOCO1, t), 'festa': lambda: dict(FESTA, armL=(2.7 + .2 * sw, .35, .2), armR=(2.7 - .2 * sw, .35, .2)), 'cai': lambda: cair(t), 'segura': lambda: breathe(SEGURA, t), 'treme': lambda: C.tremble(C.HUG, t, .07), 'forca': lambda: pose_for('strain', u, t), 'recua': lambda: pose_for('recoil', u, t), 'puxa': lambda: pose_for('pull', u, t), 'flex': lambda: pose_for('flex', .7 + .5 * abs(math.sin(u * 1.5)) % .6, t), 'acena': lambda: C.waving(t), 'ajoelha': lambda: breathe(C.KNEEL, t), 'toca': lambda: breathe(TOCA, t), 'tocaf': lambda: breathe(TOCAF, t), 'senta': lambda: breathe(SENTA, t), 'pensa': lambda: breathe(PENSA, t), 'cruza': lambda: breathe(CRUZA, t), 'cansado': lambda: pose_for('pant', u, t), 'ombros': lambda: pose_for('shrug', u, t), 'ergue': lambda: C.tremble(ERGUE, t, .03), 'gruda': lambda: C.keyp([(0, GRUDA), (.4, dict(GRUDA, armL=GRUDA['armR'], armR=GRUDA['armL'], legL=GRUDA['legR'], legR=GRUDA['legL'])), (.8, GRUDA)], t * .8 % .8), 'surpresa': lambda: C.tremble(SURPR, t, .03), 'maos': lambda: breathe(MAOS, t), 'pula': lambda: pose_for('hop', u, t), 'agacha': lambda: P(legL=(.7 + .7 * sw, .15, 1. + sw), legR=(.65 + .65 * sw, .15, 1. + sw), armL=(1.4, .1, .2), armR=(1.4, .1, .2), chest=(.3, 0, 0)), 'cego': lambda: pose_for('blind', u, t), 'danca': lambda: C.keyp([(0, P(armL=(2.6, .5, .5), armR=(.4, .7, 1.2), chest=(0, .2, .12), legL=(.3, .2, .5), legR=(-.1, .2, .1))), (.3, P(armR=(2.6, .5, .5), armL=(.4, .7, 1.2), chest=(0, -.2, -.12), legR=(.3, .2, .5), legL=(-.1, .2, .1))), (.6, P(armL=(2.6, .5, .5), armR=(.4, .7, 1.2), chest=(0, .2, .12), legL=(.3, .2, .5), legR=(-.1, .2, .1)))], t % .6), 'dorme': lambda: DEITA, 'deita': lambda: breathe(DEITA, t), 'desmaia': lambda: breathe(DEITA, t), 'boia': lambda: breathe(P(armL=(.4, .8, .3), armR=(.4, .8, .3), legL=(.2, .2, .2), legR=(-.1, .2, .2)), t), 'flexao': lambda: P(armL=(1.55, .1, .5 + .45 * sw), armR=(1.55, .1, .5 + .45 * sw), head=(-.3, 0, 0)), 'nada': lambda: P(armL=(2.6 + .4 * sw, .3, .3), armR=(1.2 - .9 * sw, .3, .3), legL=(.35 * sw, .1, .3), legR=(-.35 * sw, .1, .3), head=(-.6, 0, 0)), 'voa': lambda: P(armL=(2.9, .12, .05), armR=(.2, .2, .3), legL=(.1 * sw, .05, .15), legR=(-.1 * sw, .05, .25), head=(-.6, 0, 0))}.get(n, lambda: C.falta_pose(n))()
def falta_pose(n): raise SystemExit(f'NÃO TENHO A POSE "{n}"')
C.falta_pose = falta_pose
_LARG = {'corre': 66, 'ninja': 70, 'soco': 60, 'socou': 64, 'aponta': 58, 'camera': 56, 'tocaf': 58, 'segura': 56, 'toca': 66, 'recua': 58, 'puxa': 56, 'anda': 52, 'forca': 56, 'ergue': 52, 'festa': 54}
def dims(x):
    if x.tipo == 'obj': return CAT[x.nome]
    p = x.op['pose']; pose_(p, 0, 0); dt = p in _DEIT; return Peca(w=100 if dt else _LARG.get(p, 44), h=44 if dt else 112 if p in ('ergue', 'festa') else 94, chao=p not in ('nada', 'voa', 'boia', 'cai', 'gruda'), fixo=False)
def ator(s, x, X, Y, t, u, entra, sc):
    p = x.op['pose']; b = TRAJES[x.nome]; po = pose_(p, t, u); e = max(.55, entra)
    if p in _DEIT:
        g = _DEIT[p] * (cl(u / .35) ** 2 if p == 'desmaia' else 1); h = 44 * sc; Y2 = Y - 6 if x.c.chao else Y + 3 * math.sin(t * 3); px = X + (46 * sc if g < 0 else -46 * sc)
        if p == 'flexao': Y2 -= 6 + 5 * math.sin(t * 6)
        s.add(girado(s.img, lambda im: C.putc(im, po, px, Y2, sc, build=b, shadow=False), px, Y2 - 4, g)); p == 'dorme' and [texto(s.img, 'Z', X - 30 + 13 * i + 4 * math.sin(t * 2 + i), Y - 50 - i * 17 - (t * 12) % 12, 'white', 1 + i // 2 + 1) for i in range(3)]; return
    a = x.x; vira = p in ('corre', 'anda', 'ninja') and a[-1] < a[0]; y = Y + (47 * sc if not x.c.chao else 0)
    if p == 'pula': y -= 34 * abs(math.sin(u * 4))
    if p in ('corre', 'ninja') and abs(a[-1] - a[0]) < 5: [rect(s.img, AW - (t * 230 + j * 71) % (AW + 60), GROUND - 4 + (j * 9) % 26, 26, 2, K['branco']) for j in range(5)]
    x.J = s.remo(X, po, y, sc * e, build=b, u=u, shadow=x.c.chao, **({'yaw': 2 * math.pi - (E_YAW)} if vira else {}))
import epsm as _ES; E_YAW = _ES.YAW
# ================= trajes de uso geral =================
def _tr(n, *a): TRAJES[n] = traje(n, *a)
_tr('cientista', {'preto2': 'branco_', 'preto': 'cinza_'}, saiote('branco_', 13), lapela('branco_'), gola('azul'), oculos(), bolso('branco_')); _tr('bombeiro', {'preto2': 'laranja', 'preto': 'laranja'}, listra('ouro_m', 1), chapeu('vermelho', 'ouro_m', 10, 6), luvas('breu'), botas('breu', 'ouro_m', .8), cinto('breu', 'ferro_', 2)); _tr('rei', {'preto2': 'vermelho', 'preto': 'cinza_'}, capa('vermelho', 1.05, 1.1, 'branco_'), gola('branco_', True), cinto('ouro_m'), saiote('vermelho', 15, True, 'ouro_m'), emblema('ouro_m')); _tr('astronauta', {'preto2': 'branco_', 'preto': 'branco_'}, mochila_gas('branco_', 'cinza_'), luvas('cinza_'), botas('cinza_', 'laranja', .5), listra('laranja', 2), cinto('cinza_', 'ferro_', 2), gola('cinza_', True)); _tr('gente1', {'preto2': 'verde', 'preto': 'azul'}, cinto('couro_'), gola('branco_'), bolso('verde')); _tr('gente2', {'preto2': 'laranja', 'preto': 'cinza_'}, cachecol('vermelho'), cinto('couro_')); _tr('gente3', {'preto2': 'roxo', 'preto': 'breu'}, gola('branco_'), cinto('ouro_m')); _tr('atleta', {'preto2': 'vermelho', 'preto': 'breu'}, faixa('branco_', False), listra('branco_', 2), luvas('breu', None, .1), botas('branco_', 'vermelho', .2)); _tr('mergulhador', {'*': 'breu'}, mochila_gas('ouro_m', 'cinza_'), listra('azul', 2), cinto('cinza_', 'ferro_', 2), luvas('azul'), botas('azul'), oculos('azul')); _tr('jaleco', {'preto2': 'branco_', 'preto': 'verde'}, saiote('branco_', 14), lapela('verde'), mascara('branco_'))
C.cores(dict(cos2='#6c48bc', arq='#d8cca8', arq2='#f0e8cc', des='#d8a060', gota='#70c8f0', pedra='#8c8ca0', rosa='#e88098', rosa2='#f8c0c8', telh='#c05844', tij='#b8604c', muco='#f0d020', dina='#d03830'))
# ================= cenários =================
for _n, _f, _p in (('mar', f_mar, 'mar oceano barco'), ('mar-tarde', lambda: f_mar('#5c2418', True), ''), ('polo', f_polo, 'polos polo antartida geleira geleiras'), ('bambu', f_bambu, ''), ('selva', f_selva, 'selva floresta borneu'), ('disco', f_disco, 'danca dancar pista'), ('estadio', f_estadio, 'futebol estadio campeao'), ('piscina', f_piscina, 'mergulhador piscina'), ('cidade', lambda: f_cidade(seed=3), 'cidade rua predio'), ('noite', lambda: f_cidade(True, 4), 'noite'), ('quarto', lambda: f_quarto('par1', 'par2'), 'quarto casa'), ('sala', lambda: f_quarto('azul2', 'ceu', 'mad', 'mad2'), 'sala'), ('campo', f_campo, 'campo'), ('tarde', lambda: f_campo('tarde', 'tarde2'), ''), ('fundo-mar', f_fundo_mar, 'peixe peixes'), ('praia', f_praia, 'praia areia'), ('dojo', f_dojo, 'luta lutador lutadores mestre'), ('lab', f_lab, 'cientista cientistas estudo'), ('neve', f_neve, 'neve gelo'), ('palco', f_palco, 'palco'), ('lago', f_lago, 'lago'), ('canyon', f_canyon, 'deserto montanha'), ('santuario', f_santuario, 'templo'), ('ginasio', f_ginasio, 'treino treinar academia'), ('oficina', oficina, 'oficina'), ('espaco', lambda: com_vida(espaco(), 'pisca'), 'espaco universo')): cen(_n, _p)(_f)
def _base(topo, c, c2, y1=GROUND, n=8): im = C.novo_fundo(topo); R_.ceu(im, 140, y1, k_(c), k_(c2), n); return im
def _fim(im, topo, chao=None, tipo=None, *v): chao is not None and R_.solo(im, GROUND, k_(chao), tipo or 'piso'); topo_(im, topo); return com_vida(im, *v)
@cen('papel', '')
def _():
    """quadro de explicação: parede com malha técnica, régua e luz de estúdio"""
    im = _base('#1c2c4c', (44, 72, 120), (72, 108, 160)); m = (yy >= 140) & (yy < GROUND); im[m & ((xx % 18 == 0) | (yy % 18 == 5))] = (84, 122, 176); im[m & ((xx % 90 == 0) | (yy % 90 == 59))] = (120, 160, 208); [rect(im, 0, y, 4 if y % 36 else 9, 1, K['white']) for y in range(144, GROUND, 9)]; [rect(im, x, GROUND - (5 if x % 45 else 10), 1, 5 if x % 45 else 10, K['white']) for x in range(0, AW, 9)]; [(bloco(im, x - 13, 141, 26, 7, 'aco0'), halo(im, x, 158, 52, (255, 250, 220), .22)) for x in (52, 190)]; [C.poli(im, p, None, K['white']) if False else None for p in ()]; return _fim(im, '#1c2c4c', (56, 72, 108), 'metal', 'poeira')
@cen('hospital', 'hospital medico medicos infarto ambulancia')
def _():
    im = _base('#1c3c44', (196, 228, 224), (226, 244, 240)); m = (yy >= 288) & (yy < GROUND); im[m] = (104, 176, 172); im[286:289] = (240, 250, 250); [rect(im, x, 289, 1, 51, (84, 150, 148)) for x in range(0, AW, 27)]; bloco(im, 10, 158, 66, 58, 'branco'); rect(im, 14, 162, 58, 50, k_('ceu2')); R_.predio_rico(im, 22, 212, 20, 34, (130, 150, 190), 3, False, False); R_.predio_rico(im, 46, 212, 22, 24, (150, 160, 200), 5, False, False); [bloco(im, 40, 160, 4, 54, 'branco'), bloco(im, 12, 184, 62, 4, 'branco')]; [rect(im, 12, 162 + k * 5, 62, 2, (244, 248, 248)) for k in range(5)]
    bloco(im, 170, 168, 48, 34, 'aco0'); rect(im, 174, 172, 40, 26, (12, 40, 36)); P_ = [(174 + k, 186 - (0 if k % 20 not in (8, 9, 10, 11) else (-3, 10, -8, 2)[k % 20 - 8])) for k in range(40)]; [line(im, *a, *b, (90, 240, 150), 1) for a, b in zip(P_, P_[1:])]; line(im, 236, 164, 236, 336, K['aco'], 3); bloco(im, 228, 172, 16, 26, 'azul2'); line(im, 236, 198, 226, 262, K['white'], 1); bloco(im, 222, 334, 30, 5, 'aco0'); disc(im, 122, 178, 15, k_('branco'), K['ink']); rect(im, 119, 168, 7, 21, K['verm']); rect(im, 112, 175, 21, 7, K['verm']); [halo(im, x, 146, 40, (255, 255, 240), .3) for x in (60, 180)]; return _fim(im, '#1c3c44', (150, 196, 200), 'piso', 'poeira')
@cen('estudio', 'televisao tv programa')
def _():
    im = _base('#28183c', (56, 40, 92), (96, 60, 128)); [im.__setitem__((yy >= 140) & (yy < GROUND) & (np.abs(xx - x - (yy - 140) * d) < 6 + (yy - 140) * .16), (im[(yy >= 140) & (yy < GROUND) & (np.abs(xx - x - (yy - 140) * d) < 6 + (yy - 140) * .16)] * .74 + np.array((255, 236, 180)) * .26).astype(np.uint8)) for x, d in ((30, .35), (210, -.3))]; [(bloco(im, x - 8, 142, 16, 12, 'ink'), ep.disc(im, x, 156, 5, (255, 244, 200))) for x in (30, 78, 210)]; bloco(im, 0, 141, AW, 5, 'aco0'); bloco(im, 62, 168, 116, 84, 'roxo'); [rect(im, 66 + (k % 9) * 12, 172 + (k // 9) * 11, 10, 9, [(255, 120, 160), (120, 190, 255), (255, 214, 110), (160, 120, 230)][(k * 7 + k // 9) % 4]) for k in range(63)]; [bloco(im, x, 176, 14, 164, 'roxo2') for x in (40, 186)]
    P2(im, [(224, 340), (238, 270), (252, 340)], 'ink'); line(im, 238, 340, 238, 266, K['aco'], 3); bloco(im, 216, 236, 42, 30, 'aco0'); bloco(im, 204, 242, 12, 18, 'ink'); ep.disc(im, 206, 251, 6, (120, 190, 230)); disc(im, 228, 230, 9, K['ink']); disc(im, 246, 230, 9, K['ink']); ep.disc(im, 252, 241, 2, (255, 60, 60)); return _fim(im, '#28183c', (92, 72, 120), 'metal', 'poeira')
@cen('sala-aula', 'escola estudantes aula conta')
def _():
    im = _base('#1c3828', (236, 220, 180), (246, 234, 204)); bloco(im, 26, 156, 186, 104, 'mad'); rect(im, 32, 162, 174, 92, (40, 92, 72)); [im.__setitem__((yy >= 162) & (yy < 254) & (xx >= 32) & (xx < 206) & (R_.ruido(xx // 2, yy, 3) > .93), (64, 118, 96))]; [ep.draw_text(im, tx, x, y, (214, 232, 220), 1) for tx, x, y in (('E=MC²', 38, 168), ('2+2=4', 170, 168), ('X÷Y', 40, 240), ('9,8', 182, 240))]; bloco(im, 26, 260, 186, 5, 'mad2'); [rect(im, 60 + k * 14, 257, 9, 3, c) for k, c in enumerate(((255, 255, 255), (255, 220, 120), (255, 150, 150)))]; bloco(im, 226, 176, 34, 26, 'branco'); [rect(im, 230, 180 + k * 5, 26, 2, (140, 160, 190)) for k in range(4)]; m = (yy >= 298) & (yy < GROUND); im[m] = (180, 132, 88); [rect(im, x, 298, 1, 42, (140, 96, 64)) for x in range(0, AW, 18)]; rect(im, 0, 296, AW, 3, (120, 80, 56)); esfera(im, 14, 280, 9, 9, (80, 150, 210)); bloco(im, 8, 290, 13, 8, 'mad'); return _fim(im, '#1c3828', 'mad', 'mad', 'poeira')
@cen('castelo', 'castelo palacio principe rei muralha')
def _():
    im = _base('#30203c', (120, 100, 128), (166, 140, 150)); R_.textura if False else None; [(bloco(im, x + (12 if (y // 12) % 2 else 0) - 12, y, 24, 12, (138, 120, 140))) for y in range(140, GROUND, 12) for x in range(0, AW + 24, 24)]; [(P2(im, [(x - 20, 262), (x - 20, 190), (x - 12, 174), (x, 166), (x + 12, 174), (x + 20, 190), (x + 20, 262)], (72, 64, 96)), im.__setitem__(((np.abs(xx - x) < 16) & (yy > 188) & (yy < 258)) | (np.hypot((xx - x) / 16, (yy - 188) / 17) < 1), (250, 190, 130)), im.__setitem__((np.abs(xx - x) < 16) & (yy > 232) & (yy < 258) & (yy > 244 - 8 * np.sin(xx * .16)), (150, 110, 130)), rect(im, x - 1, 172, 3, 88, K['ink']), rect(im, x - 16, 214, 32, 2, K['ink'])) for x in (52, 182)]; [(bloco(im, x - 13, 156, 26, 92, 'verm'), P2(im, [(x - 13, 248), (x - 13, 262), (x, 252), (x + 13, 262), (x + 13, 248)], 'verm'), disc(im, x, 196, 8, K['ouro2'], K['ink']), P2(im, [(x - 5, 192), (x - 5, 200), (x + 5, 200), (x + 5, 192), (x + 2, 196), (x, 190), (x - 2, 196)], 'ouro')) for x in (117, 240)]; [(bloco(im, x - 2, 224, 4, 20, 'mad'), halo(im, x, 216, 30, (255, 180, 90), .5), fogo(im, x, 226, 16, 0, .4)) for x in (86, 214)]; m = (yy >= GROUND); R_.solo(im, GROUND, (150, 134, 150), 'piso'); im[m & (np.abs(xx - 135) < 50 + (yy - GROUND) * .5)] = (176, 52, 60); im[m & (np.abs(np.abs(xx - 135) - 50 - (yy - GROUND) * .5) < 3)] = (240, 196, 96); topo_(im, '#30203c'); return com_vida(im, 'poeira')
@cen('caverna', 'buraco fundura tunel fundo')
def _():
    im = _base('#1c1420', (52, 36, 48), (96, 56, 52)); g = np.random.default_rng(3); n = R_.ruido(xx // 9, yy // 7, 5); m = (yy >= 140) & (yy < GROUND); im[m & (n > .72)] = (84, 58, 66); im[m & (n < .16)] = (44, 30, 42); [P2(im, [(x - w, 140), (x + w, 140), (x + g.uniform(-3, 3), 140 + h)], (92, 68, 78)) for x, w, h in zip(range(6, 230, 26), g.uniform(8, 16, 9), g.uniform(16, 52, 9))]; [P2(im, [(x - w, 340), (x + w, 340), (x, 340 - h)], (104, 74, 80)) for x, w, h in ((14, 14, 40), (250, 18, 58), (226, 10, 26))]; [(P2(im, [(x, y), (x - 5, y - 12), (x + 1, y - 20), (x + 6, y - 11)], c), halo(im, x, y - 9, 18, k_(c), .3)) for x, y, c in ((30, 340, 'azul2'), (38, 341, 'roxo2'), (238, 341, 'verde'), (70, 341, 'azul2'))]; [(line(im, x, 160 + 6 * math.sin(x), x + 46, 160 + 6 * math.sin(x + 46), K['ink'], 1), ep.disc(im, x, 164 + 6 * math.sin(x), 3, (255, 226, 140)), halo(im, x, 164, 22, (255, 210, 120), .35)) for x in range(20, 230, 46)]; return _fim(im, '#1c1420', (110, 80, 84), 'pedra', 'poeira')
@cen('posto', 'gasolina posto')
def _():
    im = f_cidade(seed=6); bloco(im, 0, 176, 150, 20, 'verm'); rect(im, 0, 182, 150, 6, K['white']); ep.draw_text(im, 'POSTO', 40, 181, K['verm'], 1); [bloco(im, x, 196, 9, 144, 'branco') for x in (12, 128)]
    for x in (52, 92): bloco(im, x - 13, 268, 26, 70, 'verm'); bloco(im, x - 9, 274, 18, 15, 'ink'); [rect(im, x - 6 + k * 5, 279, 3, 5, (130, 255, 160)) for k in range(3)]; bloco(im, x - 9, 294, 18, 20, 'branco'); line(im, x + 13, 282, x + 19, 300, K['ink'], 2); line(im, x + 19, 300, x + 14, 318, K['ink'], 2)
    return com_vida(im, 'passaros')
@cen('blocos', 'maincreft bloco blocos')
def _():
    """mundo de cubos desenhado por nós"""
    im = _base('#1c4468', 'ceu', 'ceu2'); g = np.random.default_rng(6); [bloco(im, x, 164 + y, w, 10, 'nuv') for x, y, w in ((24, 0, 44), (34, -10, 24), (140, 14, 50), (152, 4, 26))]; bloco(im, 196, 178, 22, 22, 'ouro2'); H = [276, 264, 264, 252, 252, 264, 276, 288, 288, 276, 264, 252]
    for i, h in enumerate(H):
        for j, y in enumerate(range(h, GROUND + 12, 24)): c = (108, 184, 84) if j == 0 else (140, 100, 72) if j < 3 else (140, 140, 150); bloco(im, i * 24 - 8, y, 24, 24, c); [rect(im, i * 24 - 8 + int(a) * 4 + 1, y + int(b) * 4 + 1, 4, 4, tons(c)[k]) for a, b, k in zip(g.integers(0, 6, 8), g.integers(1 if j == 0 else 0, 6, 8), g.choice([1, 3], 8))]; j == 0 and rect(im, i * 24 - 7, y + 9, 23, 15, (140, 100, 72)) or j == 0 and [rect(im, i * 24 - 7 + k * 4, y + 8, 4, 3 + 3 * (k % 2), (108, 184, 84)) for k in range(6)]
    for x, y in ((40, 252), (214, 264)): [bloco(im, x + 8, y - k * 14, 12, 14, 'mad') for k in range(1, 4)]; [bloco(im, x - 10 + a * 12, y - 78 + b * 12, 12, 12, (80, 160, 76)) for a in range(4) for b in range(4) if not (b == 0 and a in (0, 3))]
    topo_(im, '#1c4468'); m = yy >= GROUND
    for j in range(7):
        for i in range(12): c = (108, 184, 84) if j == 0 else (140, 100, 72) if j < 4 else (120, 120, 132); bloco(im, i * 24 - 8, GROUND + j * 24, 24, 24, c); [rect(im, i * 24 - 8 + int(a) * 4 + 1, GROUND + j * 24 + int(b) * 4 + 1, 4, 4, tons(c)[k]) for a, b, k in zip(g.integers(0, 6, 7), g.integers(0, 6, 7), g.choice([1, 3], 7))]
    return com_vida(im, 'passaros')
@cen('rio', 'amazonia rio')
def _():
    im = f_lago('#143828', 262); [P2(im, [(x, 141), (x + 20, 141), (x + 14, 262), (x + 26, 270), (x - 10, 270), (x + 4, 262)], (96, 74, 60)) for x in (0, 236)]; [[line(im, x + 4 * math.sin(k * .3), 141 + k * 6, x + 4 * math.sin(k * .3 + .3), 147 + k * 6, (64, 132, 72), 2) for k in range(n)] for x, n in ((40, 9), (70, 5), (190, 11), (216, 7))]; return com_vida(im, 'agua', 'folhas')
@cen('fundo-rio', '')
def _():
    im = _base('#10302c', (60, 124, 104), (28, 68, 72), 330); [im.__setitem__((yy >= 140) & (yy < 330) & (np.abs(xx - x - (yy - 140) * .35) < 8 + (yy - 140) * .1), (im[(yy >= 140) & (yy < 330) & (np.abs(xx - x - (yy - 140) * .35) < 8 + (yy - 140) * .1)] * .82 + np.array((220, 250, 190)) * .18).astype(np.uint8)) for x in (20, 90, 160)]; [organico(im, curva([(x, 140), (x + d, 200), (x + d * 1.6, 262), (x + d * 3, 330)], 9, 5), (92, 72, 60)) for x, d in ((18, 6), (46, -6), (206, 8), (246, -10))]; [organico(im, curva([(x + 4 * math.sin(k + x), 336 - k * 12) for k in range(n)], 3, 1), (72, 140, 84)) for x, n in ((30, 7), (74, 5), (150, 4), (196, 8), (222, 6), (120, 3))]; R_.solo(im, 330, (132, 108, 84), 'areia'); [esfera(im, x, 336, r, r * .6, (110, 104, 108), 'pedra') for x, r in ((60, 14), (100, 9), (176, 17), (240, 12))]; topo_(im, '#10302c'); return com_vida(im, 'poeira')
@cen('anemona', 'anemona')
def _():
    im = f_fundo_mar(4)
    for x0, c in ((40, (232, 132, 172)), (196, (150, 220, 160))): organico(im, [(x0 - 22, 334, 14, x0 + 22, 334, 14)], tons(c)[1]); [organico(im, curva([(x0 + k * 5.6, 332), (x0 + k * 7, 306), (x0 + k * 8.4 + 5 * math.sin(k * 2), 282 + abs(k) * 2.4)], 4, 3), c) or ep.disc(im, x0 + k * 8.4 + 5 * math.sin(k * 2), 282 + abs(k) * 2.4, 3, tons(c)[4]) for k in range(-6, 7)]
    return com_vida(im, 'poeira')
@cen('vidro', '')
def _():
    """fachada de vidro vista de fora, cidade lá embaixo"""
    im = _base('#1c3c5c', 'ceu', 'ceu2'); nuvens(im, [(30, 170, 9), (230, 200, 8)]); R_.skyline(im, 340, False, 4, k_('pred'), 30, 70, 20, 34); x0, x1 = 56, 196; bloco(im, x0, 141, x1 - x0, 260, 'aco')
    for j, y in enumerate(range(144, 340, 40)):
        for i in range(4): X = x0 + 4 + i * 34; rect(im, X, y, 31, 37, K['ink']); m = (xx > X) & (xx < X + 30) & (yy > y) & (yy < y + 36); im[m] = (120, 176, 214); im[m & ((xx - X + yy - y) % 46 < 12)] = (170, 214, 238); im[m & (yy > y + 30)] = (92, 140, 184); (i * 3 + j) % 5 == 0 and [rect(im, X + 8, y + 18, 14, 14, (72, 96, 140)), ep.disc(im, X + 15, y + 14, 4, (72, 96, 140))]
    return _fim(im, '#1c3c5c', 'asf', 'asfalto', 'passaros')
@cen('torre', 'torre')
def _():
    im = f_campo('tarde', 'tarde2', 'gra', 'gra2', 3); x0, x1 = 150, 226; [bloco(im, x + (9 if (y // 11) % 2 else 0), y, 18, 11, 'pedra') for y in range(168, 344, 11) for x in range(x0, x1 - 18, 18)]; bloco(im, x0 - 7, 160, x1 - x0 + 5, 10, 'pedra'); P2(im, [(x0 - 12, 162), (187, 124), (x1 + 6, 162)], 'roxo'); P2(im, [(170, 222), (170, 196), (178, 184), (187, 180), (196, 184), (204, 196), (204, 222)], 'ink'); im[(np.abs(xx - 187) < 13) & (yy > 196) & (yy < 220)] = (255, 214, 130); bloco(im, 164, 220, 46, 7, 'mad'); [esfera(im, x, y, r, r, (92, 156, 84), 'folha') for x, y, r in ((156, 330, 13), (170, 318, 10), (220, 326, 14), (214, 306, 8), (152, 306, 7))]; topo_(im, '#48283c'); return com_vida(im, 'passaros', 'folhas')
@cen('acelerador', 'acelerador')
def _():
    """túnel do acelerador em perspectiva"""
    im = _base('#141c34', (72, 84, 112), (104, 112, 136)); d = np.hypot((xx - 176) / 1.05, yy - 236); m = (yy >= 140) & (yy < 480); [im.__setitem__(m & (d < r) & (d > r - 5), c) for r, c in ((40, (60, 72, 100)), (62, (90, 100, 128)), (90, (110, 118, 146)), (128, (128, 136, 164)), (176, (140, 148, 176)))]; im[m & (d < 34)] = (24, 30, 56); R_.solo(im, 330, (110, 112, 128), 'metal'); im[m & (d < 34)] = (24, 30, 56); [C.poli(im, [(168, 222 + a), (168, 236 + b), (-20, 262 + b * 5), (-20, 190 + a * 5)], c, K['ink']) for a, b, c in ((0, 8, (60, 110, 190)), (3, 4, (110, 160, 230)))]; [bloco(im, x, 214 - w * .55, w * .45, w * 1.7, 'aco') for x, w in ((130, 18), (92, 28), (40, 42))]; [(ep.disc(im, 176 + 100 * math.cos(a), 236 + 90 * math.sin(a), 3, (255, 244, 190)), halo(im, 176 + 100 * math.cos(a), 236 + 90 * math.sin(a), 22, (255, 240, 180), .4)) for a in (-2.2, -1.7, -1.2)]; topo_(im, '#141c34'); return com_vida(im, 'pisca')
@cen('banheiro', 'banheiro')
def _():
    im = _base('#1c4450', (190, 224, 232), (220, 240, 244)); m = (yy >= 140) & (yy < GROUND); im[m & ((xx % 16 == 0) | (yy % 16 == 4))] = (156, 200, 212); im[m & (yy // 16 == 14)] = (90, 160, 190); bloco(im, 26, 168, 52, 62, 'mad'); rect(im, 31, 173, 42, 52, (196, 226, 236)); C.poli(im, [(36, 220), (54, 176), (62, 176), (44, 220)], (232, 246, 250)); bloco(im, 20, 262, 64, 16, 'branco'); bloco(im, 40, 278, 24, 62, 'branco'); line(im, 52, 262, 52, 248, K['aco'], 4); line(im, 52, 248, 62, 248, K['aco'], 4); bloco(im, 170, 262, 44, 34, 'branco'); elipse(im, 188, 312, 28, 12, 'branco'); bloco(im, 176, 312, 26, 28, 'branco'); bloco(im, 224, 230, 14, 16, 'branco'); return _fim(im, '#1c4450', (170, 204, 214), 'piso', 'poeira')
# ================= objetos =================
@obj('gelo', 1, 1, 'gelo congela congelar congelou', fixo=True, som='shatter')
def _(g, t, u, x=104, alvo=1.): gelo_(g.i, x, alvo * cl(u / 1.4) if alvo > .3 else alvo + .02 * math.sin(t * 6)); alvo > .5 and [cristal(g.i, a, 268, h * surge(u, .8 + i * .12)) for i, (a, h) in enumerate(((130, 40), (158, 64), (190, 46), (218, 54)))]
@obj('pier', 1, 1, fixo=True)
def _(g, t, u, w=96, y=300): pier_(g.i, 0, w, y)
@obj('calor', 1, 1, 'calor quente', fixo=True, som='whoosh')
def _(g, t, u, x=118, y=262, a=-90, d=80, vai=1): calor_(g.i, x, y, t, 9, math.radians(a), d, vai)
@obj('bolhas', 1, 1, 'afunda afundou', fixo=True, som='bounce')
def _(g, t, u, n=14): bolhas(g.i, t, n)
@obj('raios', 1, 1, 'raio trovao choque', fixo=True, som='zap')
def _(g, t, u, x=118, y=250, r=70, n=4): [raio(g.i, x, y, x + r * math.cos(k * 1.7 + int(t * 5)), y + r * .8 * math.sin(k * 1.7 + int(t * 5)), t, 'ouro2', 3, k) for k in range(n)]
@obj('brilho', 1, 1, fixo=True)
def _(g, t, u, x=118, y=250, r=56, c='ouro2'): halo(g.i, x, y, r * 1.4, k_(c), .4); [line(g.i, x + r * math.cos(a + t), y + r * math.sin(a + t), x + r * 1.25 * math.cos(a + t), y + r * 1.25 * math.sin(a + t), k_(c), 3) for a in np.linspace(0, 6.28, 10)[:-1]]
@obj('explosao', 150, 130, 'explode explosao explodiu estoura estourou explodir', False, 'avalanche')
def _(g, t, u, r=66): explosao(g.i, g.x, g.y, min(.82, u * .8 + .05), r * g.s)
@obj('fogo', 60, 70, 'fogo queima fogueira incendio', som='whoosh')
def _(g, t, u, h=66): fogo(g.i, g.x, g.y, h * g.s, t)
@obj('fumaca', 80, 100, 'fumaca vapor', False)
def _(g, t, u, c='branco'): [g.f(-26 + (j * 23) % 52 + 6 * math.sin(t * 2 + j), 46 - 92 * ((t * .5 + j / 11) % 1), 5 + 11 * ((t * .5 + j / 11) % 1), tm(c, 3 if j % 2 else 2)) for j in range(11)]
@obj('olho', 120, 84, 'olho olhos olhar', False)
def _(g, t, u, cor='mad', m=0): olho_grande(g.i, g.x, g.y, 34 * g.s, t, cor, m, 1. if int(t * 1.3) % 4 else .92)
@obj('pulmao', 116, 132, 'pulmao respirar respira respirando', False, 'whoosh')
def _(g, t, u): pulmao_(g.i, g.x, g.y + 18 * g.s, 56 * g.s, .5 + .5 * math.sin(t * 3))
@obj('halter', 150, 60, 'peso musculacao', False, 'stamp')
def _(g, t, u, n=3): halter_(g.i, g.x, g.y, n, g.s, 2 * math.sin(t * 9))
@obj('gota', 84, 116, 'gota suor saliva agua', False, 'bounce')
def _(g, t, u, c='azul2', cara='ok'): gota_(g.i, g.x, g.y + 16 * g.s, 38 * g.s, c, cara or None, t)
@obj('chuva', 1, 1, fixo=True)
def _(g, t, u, x=118, y=212, c='azul2', n=8): [gota_(g.i, x + (j * 29) % 40 - 20, y + 78 * ((t * .8 + j / n) % 1), 4, c) for j in range(n)]
@obj('formiga', 108, 62, 'formiga formigueiro', som='step')
def _(g, t, u, incha=0, d=1, c='form'): formiga_(g.i, g.x, g.y, t, g.s, c if c in K else 'verm', cl(u / 1.6) * incha, d)
@obj('formigueiro', 150, 112)
def _(g, t, u): g.P('marr2', (-74, 0), (-52, -44), (-30, -78), (-8, -108), (10, -104), (34, -70), (54, -38), (74, 0)); [g.e(a, b, r, r * .7, 'ink') for a, b, r in ((-20, -40, 9), (20, -56, 7), (0, -84, 6), (34, -20, 8))]; [g.f((k * 37) % 120 - 60 + (k * 7) % 9, -4 - (k * 13) % 34, 1.6, tm('marr2', 3 if k % 2 else 1)) for k in range(24)]; [formiga_(g.i, g.x + (-58 + 29 * k + 14 * math.sin(t * .8 + k)) * g.s, g.y - (4 + 12 * (k % 3)) * g.s, t + k, .26 * g.s, 'verm', 0, 1 if k % 2 else -1) for k in range(5)]
@obj('dinamite', 64, 82, 'dinamite explosivo bomba tnt', som='squeak')
def _(g, t, u): dinamite_(g.i, g.x, g.y, t, g.s)
@obj('extintor', 60, 138, 'extintor apaga')
def _(g, t, u, jato=1): extintor(g.i, g.x - 10, g.y, t); jato and [g.f(36 + 40 * q, -76 + 60 * q + 5 * math.sin(j * 3), 3 + 9 * q, (240, 248, 252)) for j in range(9) for q in ((t * 1.5 + j / 9) % 1,)]
@obj('panela', 108, 130, 'ferver ferve fervendo')
def _(g, t, u): panela(g.i, g.x, g.y - 28, t)
@obj('termometro', 48, 134, 'graus temperatura termometro', som='scan')
def _(g, t, u, q=.8, c='verm2'): termometro_(g.i, g.x, g.y - 20, 98, q * eout(cl(u / .9)), c)
@obj('relogio', 110, 110, 'tempo hora horas minutos relogio segundos', False, 'scan')
def _(g, t, u, v=1., txt=None): g.d(0, 0, 54, 'ouro'); C.relogio(g.i, g.x, g.y, 46 * g.s, u * 6.28 * v, ep.ACC); g.b(-7, -62, 14, 8, 'ouro'); g.f(-22, -24, 5, 'white'); txt and g.t(txt, 0, 12, 'ink', 1)
@obj('ampulheta', 60, 110, 'esperar paciencia demora', som='scan')
def _(g, t, u):
    q = (u * .16) % 1; g.P('ceu2', (-22, -100), (22, -100), (20, -78), (4, -56), (4, -52), (20, -30), (22, -8), (-22, -8), (-20, -30), (-4, -52), (-4, -56), (-20, -78)); g.P('ouro2', (-19 + 14 * q, -80 + 22 * q), (19 - 14 * q, -80 + 22 * q), (3, -56), (-3, -56), borda=None); g.P('ouro2', (-20, -9), (20, -9), (16 * q + 3, -10 - 24 * q), (-16 * q - 3, -10 - 24 * q), borda=None); g.l('ouro2', 2, (0, -56), (0, -12)); [g.b(-28, y, 56, 9, 'mad') for y in (-109, -9)]; [g.b(x, -101, 4, 93, 'mad2') for x in (-27, 23)]
@obj('folhinha', 66, 76, 'ano anos meses semanas dias dia', False, 'step')
def _(g, t, u, tx='1', sub=''): g.b(-31, -32, 62, 66, 'branco'); g.b(-31, -36, 62, 17, 'verm'); [g.l('aco', 3, (x, -41), (x, -30), ink=2) for x in (-17, 17)]; tx = str(tx); g.t(tx, 0, -12 if sub else -8, 'ink', 3 if len(tx) < 4 else 2); sub and g.t(sub, 0, 16, 'verm', 1); g.P('par2', (31, 34), (18, 34), (31, 21))
@obj('conta', 200, 44, '', False, 'scan')
def _(g, t, u, v=100, un='', de=0, d=1.6, sc=3): n = de + (v - de) * eout(cl(u / d)); tx = (milhar(n) if abs(v) >= 100 or isinstance(v, int) else f'{n:.1f}'.replace('.', ',')) + (f' {un}' if un else ''); k = next((q for q in range(int(sc), 0, -1) if tw((milhar(v) if abs(v) >= 100 or isinstance(v, int) else str(v)) + ' ' + un, q) < 190), 1); panel(g.i, tx, int(g.x - (tw(tx, k) + 10) / 2), int(g.y - 7 * k / 2 - 5), ep.ACC, k)
@obj('barras', 190, 160, '', som='scan')
def _(g, t, u, *a):
    """barras(NOME=valor, NOME=valor) em quadro branco; o maior valor enche a altura"""
    L = [str(q).split('=') for q in a]; V = [(n.strip(), float(v)) for n, v in L]; m = max(v for _, v in V); quadro_(g.i, g.x - 92 * g.s, g.y - 154 * g.s, 184 * g.s, 142 * g.s); n = len(V); w = min(48, 150 / n - 10); cs = ['azul2', 'ouro2', 'verde', 'verm2', 'roxo2']
    for i, (nm, v) in enumerate(V): x = -92 + 184 * (i + .5) / n; h = max(3, 100 * v / m * eout(cl((u - i * .35) / .7))); g.b(x - w / 2, -34 - h, w, h, cs[i % 5]); g.r(x - w / 2 + 3, -32 - h, 3, h - 4, tm(cs[i % 5], 4)); k = 2 if tw(nm, 2) < 184 / n - 4 else 1; g.t(nm, x, -28, 'ink', k)
    g.l('ink', 2, (-88, -34), (88, -34))
@obj('grafico', 190, 160, 'curva', som='scan')
def _(g, t, u, tipo='satura', eixo=''):
    quadro_(g.i, g.x - 92 * g.s, g.y - 154 * g.s, 184 * g.s, 142 * g.s); g.l('ink', 3, (-80, -146), (-80, -30), (84, -30)); f = dict(satura=lambda k: 1 - math.exp(-k * 3.6), explode=lambda k: (math.exp(k * 5) - 1) / 147, cai=lambda k: 1 - k ** 1.6)[tipo]; L = [(-80 + 156 * k, -32 - 104 * f(k)) for k in np.linspace(0, cl(u / 2.2), 30)]; len(L) > 1 and L[0] != L[-1] and (g.l('verde', 4, *L, ink=3), g.d(*L[-1], 6, 'ouro2')); eixo and g.t(eixo, 0, -26, 'ink', 1)
@obj('medidor', 100, 100, 'mede medidor', False, 'scan')
def _(g, t, u, v=80, vmax=100, lbl=''): cx_medidor(g.i, g.x, g.y, v * eout(cl(u / .9)) + vmax * .012 * math.sin(t * 20), vmax, lbl or None, 42 * g.s)
@obj('altura', 200, 170, '', som='scan')
def _(g, t, u, *a):
    """altura(OBJETO=metros, ...): coisas lado a lado na mesma escala, com régua"""
    un = 'KM' if 'KM' in str(a[-1]) else 'M'; V = [(str(q).split('=')[0].strip(), float(str(q).split('=')[1].replace('KM', ''))) for q in a] or [('GELO', 10.)]; m = max(v for _, v in V); n = len(V); [(g.r(-98, -8 - 146 * k / 10, 7 if k % 5 == 0 else 4, 1, 'white')) for k in range(11)]; g.l('white', 1, (-98, -6), (-98, -156))
    for i, (nm, v) in enumerate(V): x = -84 + 184 * (i + .5) / n; h = 146 * v / m * eout(cl((u - i * .4) / .7)); ({'GELO': lambda: muro_gelo(g, x, h, 62), 'PRÉDIO': lambda: h > 8 and predio(g.i, *g.q(x, 0), 44 * g.s, h * g.s), 'TORRE': lambda: g.b(x - 14, -h, 28, h, 'pedra'), 'MONTE': lambda: g.P('rocha' if 'rocha' in K else 'pedra', (x - 44, 0), (x - 8, -h), (x + 6, -h * .92), (x + 44, 0)), 'BURACO': lambda: g.b(x - 7, -h, 14, h, 'ink')
        , **{k: (lambda: gente_(g, x, h, ['verm', 'azul', 'ouro'][i % 3])) for k in ('GENTE', 'VOCÊ', 'GIGANTE')}, **{k: (lambda: (g.l('white', 1, (x, 0), (x, -h)), g.o('branco', (x - 26, -h, 6, x + 22, -h, 6)), g.P('verm', (x - 34, -h - 16), (x - 26, -h - 16), (x - 16, -h - 4), (x - 30, -h - 3)), g.P('aco2', (x - 2, -h + 2), (x + 10, -h + 2), (x - 6, -h + 16), (x - 14, -h + 16)))) for k in ('AVIÃO', 'AVIÃO COMUM', 'ESPIÃO')}}.get(nm, lambda: g.b(x - 16, -h, 32, h, ['verm', 'azul', 'ouro'][i % 3])))(); g.t(f'{v:,.2f}'.rstrip('0').rstrip('.').translate(str.maketrans(',.', '.,')) + ' ' + un, x, -h - 18 - 14 * ('AVI' in nm or nm == 'ESPIÃO'), 'white', 2, True)
def gente_(g, x, h, c):
    if h < 12: return
    k = h / 100; g.o('sk2', (x, -h + 11 * k, 11 * k)); g.o(c, (x, -h + 34 * k, 12 * k, x, -h + 52 * k, 11 * k)); [(g.o(c, (x + z * 15 * k, -h + 30 * k, 5 * k, x + z * 19 * k, -h + 56 * k, 4 * k)), g.o('ink', (x + z * 6 * k, -h + 64 * k, 6 * k, x + z * 7 * k, -6 * k, 6 * k))) for z in (-1, 1)]
def muro_gelo(g, x, h, w):
    if h < 6: return
    c = (170, 214, 240); g.P(c, (x - w / 2, 0), (x - w * .44, -h * .97), (x - w * .2, -h), (x + w * .1, -h * .98), (x + w * .42, -h), (x + w / 2, 0)); [g.l(tons(c)[1 + 2 * (k % 2)], 1, (x - w * .4 + k * w * .16, -h * .95), (x - w * .43 + k * w * .165, -3)) for k in range(6)]; [g.l(tons(c)[1], 1, (x - w * .47, -h * q), (x + w * .46, -h * q - 3)) for q in (.25, .5, .75)]; g.P('white', (x - w * .45, -h * .95), (x - w * .2, -h - 3), (x + w * .12, -h - 1), (x + w * .43, -h - 2), (x + w * .44, -h * .95 + 1), borda=None)
@obj('muralha', 200, 172, 'muralha paredao', som='stamp')
def _(g, t, u, escorre=0):
    """a muralha de gelo; escorre: 0..1 = engorda embaixo e encolhe em cima"""
    e = escorre * ease(cl(u / 3)); h = 168 * (1 - .5 * e); a = 98; b = 98 + 0 * e; c = (156, 206, 238); top = 98 - 46 * e; g.P(c, (-b, 0), (-b, -18 * e - 2), (-top, -h * .9), (-top + 6, -h), (top - 6, -h), (top, -h * .9), (b, -18 * e - 2), (b, 0)); L = lambda k: (-top + 2 * top * k, -h + 3), ; [g.l(tons(c)[(1, 3, 4)[k % 3]], 2 if k % 3 else 1, (-top + 2 * top * (k + .5) / 13, -h + 4), (-top + 2 * top * (k + .5) / 13 + 3 * math.sin(k * 2), -h * .5), (-b + 2 * b * (k + .5) / 13, -3)) for k in range(13)]; [g.P(tons(c)[1], (x, y), (x + 10, y - 7), (x + 17, y + 2), (x + 7, y + 7), borda=None) for x, y in ((-70 + 20 * e, -h * .7), (-20, -h * .5), (30, -h * .76), (54 - 20 * e, -h * .34), (-46, -h * .26), (10, -h * .2))]; [g.P(tons(c)[4], (x, y), (x + 5, y - 9), (x + 8, y - 1), borda=None) for x, y in ((-50, -h * .5), (18, -h * .62), (0, -h * .3), (62 - 26 * e, -h * .55))]
    g.b(-top + 3, -h - 5, 2 * top - 6, 7, 'white'); [g.b(x * top / 98 - 5, -h - 13, 10, 9, 'mad') for x in (-80, -48, -16, 16, 48, 80)]; g.b(-8, -46 * (1 - .3 * e), 16, 46 * (1 - .3 * e), 'mad0'); [g.r(-7, -44 + k * 9, 14, 1, 'ink') for k in range(5)]; g.l('mad2', 2, (24, -4), (24, -h + 2)); [g.r(20, -8 - k * 9, 9, 1, 'mad2') for k in range(int(h / 9) - 1)]; e > .2 and [g.e(-b + 12 + k * 29, -2, 13, 4 + 2 * e, c) for k in range(7)]
@obj('mel', 90, 120, 'mel', som='squeak')
def _(g, t, u): g.b(-34, -34, 68, 6, 'mad') if False else None; g.o('ouro', (0, -96, 12, 0, -20, 4 + 2 * math.sin(t * 2))); g.e(0, -5, 14 + 24 * cl(u / 2.5), 6, 'ouro'); g.P('mad', (-3, -120), (3, -120), (3, -96), (-3, -96)); g.o('mad2', (0, -100, 10, 0, -88, 10)); [g.l('ink', 1, (-10, -102 + k * 5), (10, -102 + k * 5)) for k in range(4)]; g.f(-4, -60, 2, (255, 246, 190))
@obj('carro', 94, 40, 'carro carros', som='whoosh')
def _(g, t, u, c='verm', furo=0): carro_(g, t, c); [(g.d(-24 + k * 15, -15, 2.4, 'ink'), k == furo - 1 and None) for k in range(int(min(furo, 1 + u * 3)))]
def carro_(g, t, c='verm', gira=0, ombro=0):
    g.P('ceu2', (-24, -23), (-14, -38), (13, -38), (26, -23)); g.P(c, (-26, -22), (-15, -40), (14, -40), (28, -22), (23, -22), (12, -36), (2, -36), (2, -22), (-2, -22), (-2, -36), (-13, -36), (-21, -22)); g.P(c, (-46, -20), (-38, -24), (28, -24), (43, -20), (47, -9), (44, -6), (-45, -6)); g.r(-44, -13, 88, 1, tm(c, 1)); g.r(-40, -22, 66, 1, tm(c, 4)); [g.l('ink', 1, (x, -23), (x, -8)) for x in (-24, 2, 27)]; [g.r(x, -18, 6, 2, 'ink') for x in (-8, 17)]; g.b(40, -18, 6, 5, 'ouro2'); g.b(-46, -18, 4, 5, 'verm'); g.b(-48, -9, 8, 4, 'aco'); g.b(40, -9, 9, 4, 'aco'); g.P('white', (-10, -34), (-4, -34), (-8, -25), (-14, -25), borda=None)
    for x in (-27, 27): g.d(x, -8, 10, 'ink'); g.d(x, -8, 6, 'aco2'); [g.l('aco0', 1, (x, -8), (x + 5 * math.cos(t * gira + k), -8 + 5 * math.sin(t * gira + k))) for k in np.linspace(0, 6.28, 6)[:-1]]; g.f(x, -8, 1.6, 'ink')
@obj('pilha-carros', 104, 170, 'empilhar', som='bounce')
def _(g, t, u, n=5): [carro_(G(g.i, g.x + 3 * math.sin(k * 2 + t) * g.s, g.y - k * 32 * g.s - 60 * g.s * (1 - eout(cl((u - k * .22) / .25))), g.s * .86), t, ['verm', 'azul', 'ouro', 'verde', 'roxo'][k % 5]) for k in range(int(n)) if u > k * .22]
@obj('tanque', 170, 110, 'tanque lata')
def _(g, t, u, furos=0, dentro='', vazio=0):
    """tanque de gasolina; furos = tiros que vazam; dentro = 'vapor' mostra em corte"""
    g.b(-84, -92, 168, 74, 'verm'); [g.b(x, -96, 8, 82, 'aco0') for x in (-56, 48)]; g.b(-12, -104, 24, 14, 'aco'); g.d(0, -106, 9, 'aco0')
    if dentro: g.r(-78, -86, 156, 62, 'ink'); g.r(-76, -84, 152, 58, (250, 226, 190)); g.r(-76, -46, 152, 20, (232, 172, 60)); g.r(-76, -46, 152, 2, (255, 226, 140)); [g.f(-70 + (j * 31 + t * 14) % 140, -78 + (j * 17) % 30 + 3 * math.sin(t * 3 + j), 3, (244, 150, 96)) for j in range(22)]
    else: g.b(-40, -74, 80, 28, 'branco'); g.t('GASOLINA', 0, -64, 'verm', 1); [g.r(-80 + k * 20, -88, 2, 2, tm('verm', 4)) for k in range(9)]
    [(g.d(x, y, 4, 'ink'), g.l('ouro2', 3, (x, y + 2), (x + 8, y + 16), (x + 11, -2), ink=2), g.f(x + 11, -3 - (t * 30 + k * 9) % 14, 2, 'ouro2')) for k, (x, y) in enumerate(((-62, -40), (30, -36), (66, -50))) if k < furos and u > k * .35]; furos and g.e(6, -1, 20 + 60 * cl(u / 2.5), 6, 'ouro2')
    [g.b(x, -18, 12, 18, 'aco0') for x in (-70, 58)]
@obj('poca', 150, 26, 'poca vazou escorre')
def _(g, t, u, c='ouro2'): g.e(0, -7, 30 + 42 * cl(u / 1.2), 9, c); g.e(-18, -9, 14, 2.4, tm(c, 4), None); [g.f(-40 + j * 16, -18 - (t * 22 + j * 13) % 34, 3, tm('par1', 2 if j % 2 else 3)) for j in range(6)]
@obj('bala', 74, 26, 'bala tiro tiros atirou', False, 'zap')
def _(g, t, u, d=1): g.o('ouro', (-14, 0, 9, 12, 0, 9)); g.o('lar', (12, 0, 9, 25, 0, 2.5)); g.b(-24, -10, 8, 20, 'ouro'); g.r(-12, -6, 22, 2, tm('ouro', 4)); [g.l('white', 2, (-30 - k * 3, -8 + k * 8), (-48 - 6 * math.sin(t * 30 + k), -8 + k * 8)) for k in range(3)]
@obj('bomba', 70, 86, 'hora-marcada')
def _(g, t, u): dinamite_(g.i, g.x, g.y, t, g.s)
@obj('vela', 90, 130, 'vela')
def _(g, t, u, apaga=1.6):
    """vela dentro de um pote: apaga depois de alguns segundos"""
    ac = u < apaga; g.b(-10, -56, 20, 48, 'par1'); g.o('par1', (-8, -52, 3, -8, -38, 3)); g.l('ink', 2, (0, -56), (0, -63)); ac and (fogo(g.i, *g.q(0, -61), (24 - 12 * cl(u / apaga)) * g.s, t, .35)); not ac and [g.f(3 * math.sin(t * 3 + j), -66 - (t * 16 + j * 9) % 30, 2 + j % 3, (170, 170, 186)) for j in range(5)]; P_ = ((-34, -112), (-38, -100), (-38, -8), (-30, -2), (30, -2), (38, -8), (38, -100), (34, -112)); g.l('white', 2, *P_, ink=2); g.l((226, 244, 250), 4, (-28, -92), (-28, -24)); g.b(-40, -124, 80, 13, 'aco'); [g.r(-36 + k * 9, -122, 1, 9, 'aco0') for k in range(9)]
@obj('mira', 90, 90, 'medida', False)
def _(g, t, u): [g.d(0, 0, r, c) for r, c in ((42, 'verm'), (30, 'branco'), (18, 'verm'), (7, 'ouro2'))]
@obj('faixa', 200, 60, 'por-cento', False, 'scan')
def _(g, t, u, a=1, b=8, vmax=16, cima='', un='%'): g.b(-96, -14, 192, 26, 'aco0'); A, B = -92 + 184 * a / vmax, -92 + 184 * b / vmax; g.r(-92, -10, 184, 18, (72, 84, 120)); g.b(A, -12, (B - A) * eout(cl(u / .7)), 22, 'verm2'); g.t(f'{a}{un}', A, 16, 'white', 2, True); g.t(f'{b}{un}', B, 16, 'white', 2, True); cima and g.t(cima, (A + B) / 2, -34, 'white', 2, True)
@obj('bombeiros', 130, 70, 'bombeiro', som='whoosh')
def _(g, t, u): g.b(-62, -46, 86, 34, 'verm'); g.b(24, -40, 36, 28, 'verm'); g.P('ceu2', (40, -36), (54, -36), (58, -24), (40, -24)); g.r(-62, -26, 122, 4, 'white'); g.b(-56, -62, 90, 6, 'branco'); [g.b(-54 + k * 11, -61, 3, 14, 'branco') for k in range(8)]; g.b(28, -47, 14, 7, 'azul2' if int(t * 6) % 2 else 'verm2'); g.h(35, -46, 26, 'azul2' if int(t * 6) % 2 else 'verm2', .5); [(g.d(x, -9, 11, 'ink'), g.d(x, -9, 6, 'aco2')) for x in (-40, -14, 40)]; [g.b(-56 + k * 15, -42, 12, 12, 'aco') for k in range(5)]
@obj('multa', 60, 74, 'multa', False, 'stamp')
def _(g, t, u): g.P('branco', (-28, -36), (28, -36), (28, 32), (20, 36), (12, 32), (4, 36), (-4, 32), (-12, 36), (-20, 32), (-28, 36)); g.r(-28, -36, 56, 12, 'ouro2'); g.t('MULTA', 0, -33, 'ink', 1); [g.r(-20, -16 + k * 7, 40 - (k * 11) % 17, 2, (150, 156, 176)) for k in range(4)]; g.t('R', -6, 16, 'verm', 2)
# --- corpo ---
@obj('coracao', 108, 122, 'coracao', False, 'bounce')
def _(g, t, u, pote=0, bate=1.):
    """coração de verdade: vasos, ventrículos, coronárias; pote = 0..1 incha a ponta"""
    k = 1 + .05 * abs(math.sin(t * 5 * bate)); p = pote * ease(cl(u / 1.4)); f = G(g.i, g.x, g.y, g.s * k); f.o('azul', (-24, -46, 8, -20, -12, 9)); f.o('azul', (-24, 30, 7, -22, 0, 8)); f.o('verm2', (2, -22, 11, 0, -44, 10), (0, -44, 10, 16, -52, 9), (16, -52, 9, 32, -40, 8)); [f.o('verm2', (x, -50, 4, x + 1, -61, 4)) for x in (-2, 9, 20)]; f.o('azul2', (4, -20, 9, 16, -34, 8), (16, -34, 8, 36, -28, 6)); f.o('verm', (-20, -8, 19, -8, 12, 24), (18, -6, 20, 10, 18, 24), (-4, 14, 26, 12, 36, 11 + 17 * p), *([(8, 22, 24, 12, 34, 28)] if p > .1 else [])); c = tm('ouro', 3); f.l(tm('verm', 0), 3, (2, -22), (-2, 0), (6, 20), (12, 40)); f.l(c, 2, (2, -22), (-2, 0), (6, 20), (12, 40)); [f.l(c, 1, *q) for q in (((-2, 0), (-16, 8), (-22, 20)), ((6, 20), (22, 14), (30, 4)), ((2, 10), (-10, 24)), ((8, 28), (24, 28)))]; f.l(tm('azul', 3), 2, (-30, -4), (-22, 14), (-10, 28)); f.f(-20, -14, 4, tm('verm', 4)); f.f(22, -12, 3, tm('verm', 4)); p > .5 and [f.l('white', 2, (44, 24 + a), (50 + 3 * math.sin(t * 8), 24 + a)) for a in (0, 10, 20)]
@obj('ecg', 190, 70, 'dispara batimento', False, 'scan')
def _(g, t, u, v=1., reto=0): g.b(-95, -35, 190, 70, 'aco0'); g.r(-90, -30, 180, 60, (10, 36, 34)); [g.r(-90, -30 + k * 12, 180, 1, (24, 68, 60)) for k in range(5)]; [g.r(-90 + k * 15, -30, 1, 60, (24, 68, 60)) for k in range(12)]; f = lambda x: 0 if reto and x / 180 > .5 - u * .3 else {0: -5, 1: 22, 2: -14, 3: 4}.get(int(((x * v + t * 70 * v) % 46) / 4) - 4, 0); g.l((96, 250, 160), 2, *[(-90 + x, 4 - f(x)) for x in range(0, 181, 3)])
@obj('adrenalina', 90, 110, 'adrenalina', False, 'zap')
def _(g, t, u): g.o('ouro', (0, -40, 9, 0, 32, 9)); g.o((230, 240, 250), (0, -30, 6, 0, 26, 6), borda=False); g.r(-6, 0, 12, 28, 'verm2'); g.b(-14, -52, 28, 7, 'aco'); g.b(-3, -64, 6, 14, 'aco2'); g.b(-12, -68, 24, 6, 'aco'); g.l('aco2', 2, (0, 40), (0, 54), ink=1); [g.l('ouro2', 3, (s_ * 18, y), (s_ * (30 + 4 * math.sin(t * 9 + y)), y - 4), ink=2) for s_ in (-1, 1) for y in (-26, 0, 24)]
@obj('pote', 90, 110, 'pote armadilha', som='bounce')
def _(g, t, u, polvo=1):
    """pote de barro de pegar polvo, com corda e polvo espiando"""
    g.P('telh' if 'telh' in K else 'lar', (-16, -84), (16, -84), (18, -74), (36, -56), (42, -32), (34, -8), (18, 0), (-18, 0), (-34, -8), (-42, -32), (-36, -56), (-18, -74)); g.e(0, -86, 20, 6, 'mad0'); g.e(0, -87, 15, 4, 'ink'); [g.l(tm('lar', 1), 1, (-36, y), (0, y + 3), (36, y)) for y in (-54, -34, -14)]; [g.r(-19, -79 + k * 3, 38, 2, 'par2') for k in range(2)]; g.l('par2', 3, (20, -78), (34, -96), (46, -110), ink=1); y = -98 + 4 * math.sin(t * 2)
    if polvo: g.o('verm2', (0, y - 2, 13, 0, y + 6, 11)); [g.o('verm2', *[(*G(g.i, 0, 0, 1).q(a, b), r, c, d, q) for a, b, r, c, d, q in ((s_ * 8, y + 8, 4, s_ * 24, -84 + 3 * math.sin(t * 3 + s_), 3.4), (s_ * 24, -84, 3.4, s_ * 27, -70, 2))]) for s_ in (-1, 1)]; [g.z(s_ * 5, y, 3.6, .2 * math.sin(t)) for s_ in (-1, 1)]
@obj('pescoco', 120, 150, 'pescoco', som='scan')
def _(g, t, u, sensor=1, dedo=0):
    """cabeça e pescoço de perfil em corte, com a artéria e o sensor"""
    g.P('sk2', (-44, 0), (-40, -16), (-20, -26), (-22, -58), (-34, -78), (-34, -108), (-20, -128), (6, -134), (28, -124), (34, -104), (34, -94), (44, -78), (35, -74), (36, -66), (31, -62), (33, -54), (22, -48), (10, -50), (12, -26), (34, -16), (42, 0)); g.P('ink', (-36, -78), (-37, -110), (-22, -132), (8, -139), (32, -127), (36, -108), (16, -116), (-8, -112), (-14, -96), (-20, -92), (-24, -76)); g.e(-10, -88, 5, 8, 'sk1'); g.z(25, -96, 3.4, .4); g.l('ink', 2, (18, -104), (31, -105)); g.l(tm('verm', 1), 2, (22, -58), (32, -60)); a = [(-2, 0), (-4, -26), (-4, -46)]; g.l('verm', 6, *a, ink=2); g.l('verm', 4, (-4, -46), (-12, -66), ink=2); g.l('verm', 4, (-4, -46), (6, -62), ink=2); [g.f(-3, -(t * 26 + k * 12) % 46, 1.6, (255, 190, 170)) for k in range(4)]
    if sensor: q = .5 + .5 * math.sin(t * 7); g.h(-4, -46, 22 + 8 * q, 'ouro2', .5); g.d(-4, -46, 6 + 1.5 * q, 'ouro2'); [g.l('ouro2', 2, (-10 - k * 5, -50 - k * 4), (-13 - k * 5, -44 - k * 2)) for k in range(3)]
    if dedo: x = 46 - 34 * cl(u / .5); g.o('sk1', (x, -40, 6, x + 30, -34, 7), (x + 30, -34, 7, x + 50, -28, 11))
@obj('cerebro', 120, 116, 'cerebro neuronios cabeca', False, 'holo')
def _(g, t, u, q=1., modo=''):
    """cérebro de perfil: lobos coloridos, sulcos, cerebelo e tronco; q = quanto acende; modo 'turnos' ou 'tudo'"""
    LOB = [((-34, -8), 'azul2', ((-40, -10, 17, -22, -28, 17), (-22, -28, 17, -14, -4, 16), (-40, -10, 17, -30, 6, 13))), ((8, -32), 'ouro2', ((-8, -34, 17, 14, -36, 17), (14, -36, 17, 12, -12, 14))), ((36, -16), 'verde', ((32, -24, 15, 42, -8, 14),)), ((2, 14), 'verm2', ((-20, 12, 12, 16, 12, 13), (16, 12, 13, 26, 6, 10)))]; g.o('par1', (12, 26, 8, 16, 54, 6)); g.o('roxo2', (32, 22, 13, 24, 26, 11)); [g.l(tm('roxo2', 1), 1, (18, 18 + k * 4), (44, 16 + k * 4)) for k in range(5)]
    n = max(1, round(q * 4 + .01)); at = lambda i: modo == 'tudo' and int(t * 14 + i) % 2 or modo == 'turnos' and int(t * 2.2) % 4 == i or not modo and i < q * 4
    for i, ((cx, cy), c, L) in enumerate(LOB): on = at(i); on and g.h(cx, cy, 34, c, .4); g.o(c if on else (150, 124, 140), *L)
    s_ = tm('rosa' if 'rosa' in K else 'verm2', 0); [g.l((92, 52, 76), 2, *q_) for q_ in (((-52, -4), (-40, -12), (-44, -24)), ((-34, -40), (-26, -28), (-32, -18), (-22, -10)), ((-6, -50), (-4, -34), (-12, -22), (-4, -10), (20, 0), (34, 2)), ((8, -50), (12, -38), (6, -28), (14, -18)), ((26, -40), (24, -28), (32, -18), (28, -6)), ((44, -28), (40, -16), (50, -8)), ((-28, 12), (-10, 8), (4, 14), (18, 10)), ((-14, 22), (4, 20)))]; modo == 'tudo' and [raio(g.i, *g.q(-40 + k * 26, -20 + 9 * (k % 2)), *g.q(-26 + k * 26, 8 - 8 * (k % 2)), t, 'ouro2', 2, k, 5) for k in range(3)]
@obj('lampada', 60, 100, 'lampada luz conta-de-luz', False, 'holo')
def _(g, t, u, on=1): on and g.h(0, -8, 62, (255, 230, 130), .5 + .08 * math.sin(t * 12)); g.d(0, -10, 28, (255, 236, 150) if on else (190, 204, 214)); g.P((255, 236, 150) if on else (190, 204, 214), (-18, 8), (18, 8), (11, 26), (-11, 26)); g.l('lar' if on else 'ink', 2, (-6, 20), (-10, -10), (-4, -4), (0, -12), (4, -4), (10, -10), (6, 20)); [g.b(-11, 26 + k * 6, 22, 6, 'aco') for k in range(3)]; g.d(0, 46, 5, 'ink'); g.f(-12, -20, 5, 'white'); on and [g.l('ouro2', 3, (38 * math.cos(a), -10 + 38 * math.sin(a)), (47 * math.cos(a), -10 + 47 * math.sin(a))) for a in np.linspace(-3.6, .45, 7)]
@obj('orquestra', 200, 120, 'orquestra musica', som='holo')
def _(g, t, u, junto=0):
    """músicos com instrumento; junto=1: todos tocam ao mesmo tempo (barulho)"""
    for i in range(6):
        x = -82 + i * 33; y = -8 - 16 * (i % 2); on = junto or int(t * 2.2) % 6 == i; b = 4 * abs(math.sin(t * (14 if junto else 7) + i)) if on else 0; f = G(g.i, *g.q(x, y - b), g.s); f.b(-10, -30, 20, 30, 'ink'); f.P('branco', (-4, -30), (4, -30), (0, -18)); f.d(0, -39, 9, ('sk1', 'sk2', 'br2')[i % 3]); f.P(('ink', 'marr2', 'ouro')[i % 3], (-9, -40), (-8, -48), (0, -51), (8, -48), (9, -40), (4, -44), (-4, -44))
        if i % 3 == 0: f.e(8, -18, 7, 11, 'mad'); f.b(6, -44, 4, 18, 'mad0'); f.l('par1', 1, (-4 + 6 * math.sin(t * 9) * on, -24), (22 + 6 * math.sin(t * 9) * on, -14), ink=1)
        elif i % 3 == 1: f.P('ouro2', (4, -32), (16, -36), (24, -42), (24, -26), (16, -31))
        else: f.e(6, -10, 13, 7, 'verm'); f.b(-7, -10, 26, 10, 'verm'); [f.l('par1', 2, (6 + s_ * 4, -14 - 6 * abs(math.sin(t * 9 + s_)) * on), (6 + s_ * 14, -26)) for s_ in (-1, 1)]
        on and (g.t('!' if junto else ')', x + 10, y - 72 - 5 * math.sin(t * 6), 'white', 2, True), g.h(x, y - 34, 26, 'ouro2', .28))
    g.b(-6, -8, 12, 8, 'mad'); f = G(g.i, *g.q(0, 0), g.s)
@obj('chave', 80, 36, 'chave', False, 'holo')
def _(g, t, u): g.d(-24, 0, 14, 'ouro'); g.f(-24, 0, 6, 'ink'); g.b(-12, -4, 48, 8, 'ouro'); g.b(22, 3, 6, 9, 'ouro'); g.b(31, 3, 6, 12, 'ouro'); g.f(-29, -6, 2.5, 'white')
@obj('caderno', 86, 108, 'caderno', som='scan')
def _(g, t, u, nome=''):
    """caderno preto com páginas, costura e caneta"""
    g.P('ink', (-38, -100), (34, -104), (40, -2), (-34, 0)); g.P((44, 40, 60), (-35, -97), (31, -101), (37, -5), (-31, -3)); g.r(-34, -96, 6, 92, (72, 66, 96)); [g.r(-33, -92 + k * 11, 4, 3, (150, 144, 170)) for k in range(8)]; [g.P((240, 234, 214), (36, -98 + k), (40, -96 + k), (42, -4 + k), (38, -4 + k), borda=None) for k in (0, 2)]; g.l((120, 112, 150), 1, (-22, -90), (26, -93), (31, -12), (-17, -9), (-22, -90)); g.t('NOMES', 3, -84, 'white', 1); g.P((180, 40, 50), (-6, -58), (8, -64), (14, -46), (4, -34), (-8, -42)); g.f(-2, -50, 2.5, 'ink'); g.f(7, -53, 2.5, 'ink'); g.o('aco', (28, -24, 3, 46, -62, 3)); g.P('ouro', (24, -18), (30, -24), (26, -26))
@obj('lista', 84, 110, 'lista compras', False, 'scan')
def _(g, t, u, *L):
    g.P('branco', (-38, -52), (38, -52), (38, 40), (26, 52), (-38, 52)); g.P('par2', (38, 40), (26, 40), (26, 52)); [g.r(-36, -34 + k * 15, 72, 1, (150, 190, 230)) for k in range(6)]; g.r(-28, -51, 1, 102, (240, 130, 130)); L = L or ('PÃO', 'LEITE', 'TOMATE'); [u > i * .4 and (g.t(tx, 4, -30 + i * 22, 'ink', 1 if len(str(tx)) > 5 else 2), g.f(-32, -24 + i * 22, 2.4, 'verm')) for i, tx in enumerate(L)]
@obj('tomate', 70, 70, 'tomate')
def _(g, t, u, triste=1): g.o('verm', (-9, -28, 25, 9, -28, 25)); [g.P('verde', (0, -52), (16 * math.cos(a), -52 + 8 * math.sin(a) + 3), (7 * math.cos(a + .4), -51)) for a in np.linspace(0, 6.28, 7)[:-1]]; g.l('verde', 4, (0, -52), (3, -62), ink=2); g.f(-16, -42, 4, tm('verm', 4)); [g.z(s_ * 9, -30, 4.6, .2) for s_ in (-1, 1)]; g.l('ink', 2, (-6, -14), (0, -18), (6, -14)) if triste else g.l('ink', 2, (-6, -18), (0, -14), (6, -18)); triste and gota_(g.i, *g.q(17, -22 + (t * 20) % 16), 3 * g.s)
@obj('mao', 100, 120, 'mao dedo dedos toque encostou', False)
def _(g, t, u, dedo=0, gruda=0):
    """mão de frente; dedo=1 aponta com um dedo"""
    D = [(-22, 0, -30, -36), (-8, -6, -10, -50), (7, -6, 9, -48), (21, 0, 26, -36)]; g.o('azul', (0, 46, 20, 0, 60, 20)); g.b(-24, 40, 48, 8, 'branco'); g.o('sk2', (-12, 12, 17, 12, 12, 17), (-8, 28, 16, 8, 28, 16), (-18, 24, 9, -42, 4, 7), *[(a, b, 7.4, c, d, 6.4) if not dedo or i == 1 else (a, b, 7.4, a * .9, b - 8, 7) for i, (a, b, c, d) in enumerate(D)]); [g.l(tm('sk2', 1), 1, (a + (c - a) * .5 - 5, b + (d - b) * .5), (a + (c - a) * .5 + 5, b + (d - b) * .5)) for i, (a, b, c, d) in enumerate(D) if not dedo or i == 1]; g.l(tm('sk2', 1), 1, (-18, 8), (0, 16), (18, 6)); g.l(tm('sk2', 1), 1, (-16, 18), (-4, 30), (-2, 40)); gruda and [g.P('verde', *[(c + 5 * math.cos(z), d + 5 * math.sin(z)) for z in np.linspace(0, 6.28, 7)[:-1]]) for a, b, c, d in D]
@obj('mestre', 60, 110, 'mestre')
def _(g, t, u): C.putc(g.i, breathe(TOCAF, t), g.x, g.y, 1.15 * g.s, build=TRAJES.get('mestre', TRAJES['gente1']))
@obj('fila-cai', 200, 110, 'alunos', som='whoosh')
def _(g, t, u):
    for i, n in enumerate(('gente1', 'gente2', 'gente3', 'atleta')): k = cl((u - .4 - i * .28) / .35) ** 2; x, y = g.q(-66 + i * 46, 0); girado(g.i, lambda im: C.putc(im, breathe(IDLE, t) if k == 0 else cair(t), x, y, .95 * g.s, build=TRAJES[n], shadow=False), x, y - 3, 84 * k) if k else C.putc(g.i, breathe(IDLE, t + i), x, y, .95 * g.s, build=TRAJES[n])
@obj('panda', 100, 124, 'panda kung', som='step')
def _(g, t, u):
    """panda gorducho desenhado por nós, com calção e faixa, em guarda"""
    b = 1.5 * math.sin(t * 3); g.o('ink', (-20, -10, 11, -18, -30, 12)); g.o('ink', (20, -10, 11, 18, -30, 12)); g.o('ink', (-24, -4, 7, -14, -4, 7)); g.o('ink', (16, -4, 7, 26, -4, 7)); g.o('branco', (0, -46 + b, 32, 0, -56 + b, 28)); g.P('ouro', (-32, -46 + b), (32, -46 + b), (30, -26), (10, -20), (0, -28), (-10, -20), (-30, -26)); g.b(-32, -50 + b, 64, 6, 'verm'); g.P('verm', (-26, -46 + b), (-34, -28 + b), (-26, -30 + b)); g.o('ink', (-26, -70 + b, 11, -40, -58 + b, 10), (-40, -58 + b, 10, -30, -78 + b, 9)); g.o('ink', (26, -70 + b, 11, 44, -78 + b, 10), (44, -78 + b, 10, 46, -92 + b, 8)); [g.d(s_ * 19, -112 + b, 8, 'ink') for s_ in (-1, 1)]; g.o('branco', (-6, -94 + b, 20, 6, -94 + b, 20)); [(g.o('ink', (s_ * 9, -98 + b, 6, s_ * 12, -92 + b, 6)), g.f(s_ * 9, -96 + b, 2.6, 'white'), g.f(s_ * 9 + 1, -96 + b, 1.4, 'ink')) for s_ in (-1, 1)]; g.e(0, -87 + b, 4, 3, 'ink'); g.l('ink', 1, (-6, -81 + b), (0, -79 + b), (6, -81 + b))
# --- prédio, natureza, bichos ---
@obj('predio', 60, 160, 'predio predios andares')
def _(g, t, u, h=156, w=56): predio(g.i, g.x, g.y, w * g.s, h * g.s * eout(cl(u / .5)) + 12)
@obj('terra', 130, 130, 'terra mundo planeta', False, 'holo')
def _(g, t, u, corte=0, tunel=0):
    """a Terra; corte=1 mostra as camadas; tunel=1 fura de lado a lado com alguém caindo"""
    r = 62 * g.s; terra(g.i, g.x, g.y, r, t * 2)
    if corte:
        m0 = (xx > g.x) & (np.hypot(xx - g.x, yy - g.y) < r) if not tunel else np.hypot(xx - g.x, yy - g.y) < r - 3; d = np.hypot(xx - g.x, yy - g.y) / r
        for a, c in ((1, (150, 104, 72)), (.94, (214, 96, 56)), (.72, (240, 140, 60)), (.5, (252, 196, 84)), (.27, (255, 240, 180))): m = m0 & (d < a); g.i[m] = c; g.i[m & (d > a - .04)] = tons(c)[1]; g.i[m & (R_.ruido(xx // 3, yy // 3 + int(t * 3), 4) > .92)] = tons(c)[3]
        not tunel and g.l('ink', 1, (0, -62), (0, 62))
    if tunel: g.r(-7, -64, 14, 128, 'ink'); g.r(-5, -64, 10, 128, (52, 40, 60)); y = -58 * math.cos(u * 1.3); g.f(0, y - 4, 4, 'sk1'); g.r(-3, y, 6, 8, 'azul2'); [g.l('white', 1, (a, y - 14 * (1 if math.sin(u * 1.3) > 0 else -1)), (a, y - 24 * (1 if math.sin(u * 1.3) > 0 else -1))) for a in (-3, 0, 3)]
@obj('buraco', 150, 150, 'cavar cavou', som='avalanche')
def _(g, t, u, prof=1.):
    """corte do solo com camadas, fósseis e o poço com a broca descendo"""
    L = [(0, 16, (104, 168, 84)), (16, 30, (150, 108, 76)), (46, 34, (172, 128, 92)), (80, 34, (132, 108, 112)), (114, 34, (188, 92, 64))]; g.r(-75, -150, 150, 150, 'ink'); [g.b(-74, -149 + y, 148, h, c) for y, h, c in L]; [g.f(-66 + (k * 41) % 132, -128 + (k * 29) % 118, 2 + k % 3, tons(L[1 + ((k * 29) % 118) // 34 if (k * 29) % 118 < 118 else 4][2])[1 + 2 * (k % 2)]) for k in range(34)]; [g.l('par1', 2, (-52, -84), (-40, -80), (-30, -84)), g.d(-54, -84, 4, 'par1')]; h = 126 * prof * eout(cl(u / 2.2)) + 14; g.r(-7, -149, 14, h, 'ink'); g.r(-5, -149, 10, h, (46, 36, 56)); g.b(-2, -149, 4, h - 6, 'aco'); g.P('aco', (-6, -156 + h), (6, -156 + h), (0, -145 + h)); [g.f(8 * math.sin(k * 2 + t * 20), -147 + h, 1.5, 'ouro2') for k in range(4)]; g.h(0, -10, 40, (255, 120, 50), .4)
@obj('broca', 60, 150, 'broca maquina-de-cavar', som='squeak')
def _(g, t, u, mole=0): g.b(-10, -150, 20, 70, 'aco'); [g.b(-15, y, 30, 8, 'aco0') for y in (-140, -100)]; g.P('ouro', (-26, -82), (26, -82), (20, -40), (6, -8), (0, 0), (-6, -8), (-20, -40)); [g.P(tm('ouro', 1), (-24 + k * 2, -78 + k * 17), (24 - k * 3, -84 + k * 17 + (t * 40) % 8), (22 - k * 3, -78 + k * 17 + (t * 40) % 8), (-22 + k * 3, -72 + k * 17), borda=None) for k in range(4)]; mole and [g.o((250, 130, 60), (a, -70 + b, 5, a + 2, -54 + b + 8 * math.sin(t * 3 + a), 3)) for a, b in ((-18, 0), (14, 6), (0, 26))]; mole and g.h(0, -40, 50, (255, 120, 50), .5)
@obj('forno', 150, 124, 'forno pizza', som='whoosh')
def _(g, t, u): [g.b(-74 + (k % 6) * 25 + (0 if (k // 6) % 2 else -0), -118 + (k // 6) * 20, 24, 19, 'tij' if 'tij' in K else 'telh' if 'telh' in K else 'verm') for k in range(36)]; g.P('ink', (-48, -14), (-48, -60), (-34, -84), (0, -94), (34, -84), (48, -60), (48, -14)); g.h(0, -40, 60, (255, 150, 60), .6); [fogo(g.i, *g.q(x, -18), h * g.s, t + x, .5) for x, h in ((-30, 34), (28, 40), (0, 26))]; g.e(0, -20, 30, 8, 'ouro'); g.e(0, -21, 25, 6, 'verm2'); [g.e(x, y, 4, 2, 'par1') for x, y in ((-12, -22), (4, -19), (14, -22), (-2, -24))]; g.b(-78, -14, 156, 14, 'pedra')
@obj('prato', 90, 90, 'prato boca-do-buraco', False)
def _(g, t, u): g.d(0, 0, 42, 'branco'); g.d(0, 0, 28, 'white', None); g.l((180, 200, 220), 1, *[(28 * math.cos(a), 28 * math.sin(a)) for a in np.linspace(0, 6.28, 22)]); [g.f(36 * math.cos(a), 36 * math.sin(a), 2.4, 'azul2') for a in np.linspace(0, 6.28, 13)[:-1]]
@obj('pa', 40, 110, 'pa', som='step')
def _(g, t, u): g.o('mad', (0, -100, 3, 0, -40, 3)); g.b(-11, -108, 22, 8, 'verm'); g.P('aco', (-15, -44), (15, -44), (16, -18), (0, 0), (-16, -18)); g.l('white', 2, (-9, -38), (-9, -20))
@obj('boia', 90, 60, 'boia', False)
def _(g, t, u): [g.o('verm' if k % 2 else 'branco', (36 * math.cos(a), 18 * math.sin(a), 10, 36 * math.cos(a + .52), 18 * math.sin(a + .52), 10), borda=True) for k, a in enumerate(np.linspace(0, 6.28, 13)[:-1])]
@obj('tubarao', 200, 100, 'tubarao megatubarao megalodonte', False, 'whoosh')
def _(g, t, u, d=1, boca=1):
    """tubarão gigante com barriga clara, guelras, cicatrizes e fileiras de dentes"""
    w = 5 * math.sin(t * 5); q = lambda *p: [(a * d, b) for a, b in p]; c = (104, 124, 156); m = boca * (.5 + .5 * math.sin(t * 4)); g.P(c, *q((-66, -4), (-98, -42 + w), (-86, 0 + w), (-96, 30 + w), (-66, 8))); g.P(c, *q((-16, -28), (-24, -58), (16, -30))); g.o(c, (-64 * d, 2, 9, -20 * d, -4, 26), (-20 * d, -4, 26, 34 * d, -6, 28), (34 * d, -6, 28, 80 * d, -12, 13)); g.o((226, 232, 238), (-50 * d, 10, 5, -10 * d, 13, 11), (-10 * d, 13, 11, 40 * d, 14, 10), borda=False); g.P(c, *q((14, 14), (-10, 46), (34, 20))); g.P(tons(c)[1], *q((-34, 14), (-46, 28), (-22, 18)))
    A, B = q((40, 6), (86, -2)); g.P((120, 24, 36), A, B, (80 * d, 8 + 10 * m), (52 * d, 18 + 10 * m)); [(g.P('white', *q((44 + k * 7, 6 - k * 1.2), (50 + k * 7, 5 - k * 1.2), (47 + k * 7, 13 - k * 1.2)), borda=None), k < 5 and g.P('white', *q((52 + k * 6, 17 + 10 * m - k * 1.8), (57 + k * 6, 16 + 10 * m - k * 1.8), (55 + k * 6, 10 + 8 * m - k * 1.6)), borda=None)) for k in range(6)]; [g.l(tons(c)[0], 2, *q((22 - k * 6, -14), (19 - k * 6, 0), (21 - k * 6, 10))) for k in range(4)]; g.f(62 * d, -14, 4.4, 'ink'); g.f(63 * d, -15.4, 1.4, 'white'); g.l(tons(c)[0], 2, *q((55, -21), (68, -18))); [g.l(tons(c)[3], 1, *q(a, b)) for a, b in (((-6, -20), (6, -12)), ((-2, -22), (10, -14)), ((-40, -8), (-32, -2)))]; [g.f(((k * 23) % 90 - 50) * d, -24 + (k * 7) % 12, 1.3, tons(c)[3]) for k in range(12)]
@obj('dente', 80, 110, 'dente dentes fosseis fossil', False, 'stamp')
def _(g, t, u): c = (232, 218, 190); g.P((128, 112, 108), (-38, -44), (-14, -52), (0, -42), (14, -52), (38, -44), (34, -18), (0, -26), (-34, -18)); g.P(c, (-34, -20), (0, -28), (34, -20), (22, 14), (0, 54), (-22, 14)); [g.P(tons(c)[1], (s_ * (33 - k * 3.2), -14 + k * 8), (s_ * (36 - k * 3.2), -10 + k * 8), (s_ * (31 - k * 3.2), -8 + k * 8), borda=None) for s_ in (-1, 1) for k in range(7)]; [g.l(tons(c)[1], 1, (x, -20), (x * .4, 30)) for x in (-16, -4, 10)]; g.l('white', 3, (-18, -14), (-8, 24)); [g.f(-24 + k * 9, -36 + (k * 5) % 9, 1.6, (92, 78, 80)) for k in range(6)]
@obj('onibus', 128, 60, 'onibus', som='whoosh')
def _(g, t, u, andares=1, c='ouro', v=8): onibus(g.i, g.x, g.y, t, c, c + '2' if c + '2' in K else c, int(andares), g.s, v); g.b(-62, -20, 124, 3, 'branco'); g.b(56, -18, 7, 6, 'ouro2'); g.b(-26, -10 - 44 * andares, 52, 11, 'ink'); g.t('CENTRO', 0, -7 - 44 * andares, 'ouro2', 1)
@obj('onibus2', 128, 104, 'onibus-de-dois', som='whoosh')
def _(g, t, u): CAT['onibus'].f(g.i, g.x, g.y, t, u, g.s, 2, 'verm', 5)
@obj('palhaco', 90, 60, 'nemo marlin peixe-palhaco macho femea', False, 'bounce')
def _(g, t, u, tam=1., d=1, coroa=0, chapeu_=0):
    """peixe-palhaço com faixas brancas de borda preta, nadadeiras com raios; coroa=1 é a chefe"""
    f = G(g.i, g.x, g.y, g.s * tam); w = 4 * math.sin(t * 8); c = 'lar'; q = lambda *p: [(a * d, b) for a, b in p]; f.P(c, *q((-28, 0), (-46, -15 + w), (-42, 0 + w), (-46, 15 + w))); f.P(c, *q((-20, -14), (-10, -29), (4, -22), (14, -27), (20, -13))); f.P(c, *q((-10, 14), (-4, 26), (10, 15))); [f.l(tm(c, 1), 1, *q((-10 + k * 7, -16), (-8 + k * 7, -24))) for k in range(4)]; f.o(c, (-18 * d, 0, 12, 4 * d, 0, 19), (4 * d, 0, 19, 24 * d, 1, 13)); m = np.zeros(g.i.shape[:2], bool); X, Y = f.x, f.y; Z = f.s; e = ((xx - X - 2 * d * Z) / (36 * Z)) ** 2 + ((yy - Y) / (18.6 * Z)) ** 2 < 1
    for a, b in ((14, 4.4), (-6, 4), (-25, 2.4)): k = np.abs((xx - X) * d - (a + 2.2 * np.cos((yy - Y) / (9 * Z))) * Z); g.i[e & (k < (b + 1.5) * Z)] = K['ink']; g.i[e & (k < b * Z)] = (248, 248, 244)
    f.P(c, *q((0, 3), (-14, 12 + w * .6), (-3, 13))); f.z(24 * d, -4, 4.4, .3 * d, int(t * 1.1) % 5 == 0); f.l('ink', 1, *q((29, 6), (34, 4))); f.f(4 * d, -12, 2, tm(c, 4)); coroa and f.P('ouro2', *q((10, -17), (8, -31), (14, -24), (18, -33), (22, -24), (28, -30), (26, -15))); chapeu_ and (f.b(8 * d - 10, -36, 20, 16, 'ink'), f.b(8 * d - 16, -21, 32, 4, 'ink'))
@obj('fila-peixes', 200, 80, 'fila grupo', False, 'step')
def _(g, t, u, some=0, promove=0):
    """fila da anêmona por tamanho; some=1: a chefe vai embora e a fila anda"""
    k = ease(cl((u - .3) / .9)); T = [1.15, .85, .62, .46]; X = [-58, 14, 56, 84]
    for i in range(4):
        if i == 0 and (some or promove): x, y, s_ = -62 - 90 * k, -70 * k * some, T[0]
        elif promove: x, s_, y = lerp(X[i], X[i - 1], k), lerp(T[i], T[i - 1], k), 0
        else: x, s_, y = X[i], T[i], 0
        x > -100 - 60 * bool(promove) and (not promove or i or k < .6) and CAT['palhaco'].f(g.i, *g.q(x, y + 4 * math.sin(t * 3 + i)), t + i, u, g.s * s_ * .92, 1., -1, int(i == 0 or bool(promove) and i == 1 and k > .7))
@obj('anemona', 120, 84, 'anemona-objeto')
def _(g, t, u): g.o((150, 80, 130), (-32, -8, 13, 32, -8, 13)); [(g.o('rosa' if 'rosa' in K else 'verm2', *curva([(k * 7, -12), (k * 8.6 + 3 * math.sin(t * 2 + k), -40), (k * 9.6 + 7 * math.sin(t * 2 + k), -66 + abs(k) * 3)], 5, 3.4)), g.f(k * 9.6 + 7 * math.sin(t * 2 + k), -67 + abs(k) * 3, 3, (255, 236, 200))) for k in range(-5, 6)]
@obj('poraque', 200, 70, 'poraque peixe pikachu', False, 'zap')
def _(g, t, u, corte=0, choque=0):
    """peixe elétrico comprido; corte=1 mostra as células em série; choque=1 solta raios"""
    L = [(-92 + k * 14, 9 * math.sin(k * .7 - t * 3)) for k in range(13)]; c = (110, 104, 84); g.P(tons(c)[1], *[(a, b + 6) for a, b in L[:11]], *[(a, b + 19 + 2 * math.sin(t * 9 + a)) for a, b in L[:11][::-1]]); g.o(c, *curva(L, 6, 14)); g.o((222, 146, 84), (60, L[11][1] + 9, 6, 78, L[12][1] + 8, 8), borda=False); x, y = L[12]; g.o(c, (x - 6, y, 14, x + 12, y + 1, 11)); g.f(x + 9, y - 6, 2.4, 'ink'); g.f(x + 9.6, y - 6.6, .9, 'white'); g.l('ink', 2, (x + 22, y + 3), (x + 12, y + 6), (x + 5, y + 5)); [g.f(a + (k * 5) % 9, b - 4 + (k * 7) % 9, 1.2, tons(c)[3]) for k, (a, b) in enumerate(L)]
    if corte: [(g.b(a - 5, b - 7, 10, 14, 'ouro2' if int(t * 10) % 13 != k else 'white'), g.r(a - 5, b - 7, 3, 14, 'verm')) for k, (a, b) in enumerate(L[1:11])]
    if choque or corte and u > 2: [raio(g.i, *g.q(*L[k]), *g.q(L[k][0] + 12, L[k][1] - 44 * (1 if k % 2 else -1)), t, 'ouro2', 2, k, 6) for k in (2, 5, 8, 11)]
@obj('tomada', 70, 84, 'tomada', False, 'zap')
def _(g, t, u, v='220 V'): g.b(-32, -38, 64, 76, 'branco'); g.e(0, -4, 23, 17, (220, 226, 232)); [g.f(x, -4, 3.6, 'ink') for x in (-11, 0, 11)]; [g.d(0, y, 2.4, 'aco') for y in (-31, 31)]; g.t(v, 0, 17, 'ink', 1); raio(g.i, *g.q(10, -4), *g.q(34, -34), t, 'ouro2', 2, 3, 5)
@obj('pilhas', 190, 60, 'pilha pilhas bateria celulas lanterna', False, 'holo')
def _(g, t, u, n=5):
    for k in range(int(min(n, 1 + u * 4))): x = -82 + k * 31; g.b(x - 14, -12, 24, 24, 'ink'); g.b(x - 14, -12, 9, 24, 'ouro'); g.b(x + 10, -5, 4, 10, 'aco'); g.t('+', x + 3, -4, 'white', 1); g.r(x - 13, -9, 23, 2, (120, 116, 150))
    f = cl((u - n / 4) * 3); f and (g.h(80, 0, 36, (255, 230, 130), .7 * f), [g.l('ouro2', 3, (88, a * .4), (98, a), ink=1) for a in (-16, -6, 6, 16)]); g.P('verm', (68, -9), (74, -9), (86, -17), (86, 17), (74, 9), (68, 9)); f and g.f(87, 0, 5, (255, 246, 190))
@obj('rato', 90, 74, 'rato ratinho fofo', som='squeak')
def _(g, t, u, raio_=0):
    """ratinho amarelo original: orelhas redondas, cauda em laço (não é o personagem)"""
    b = 1.5 * abs(math.sin(t * 5)); g.o('ouro', *curva([(-26, -12), (-40, -18), (-44, -32), (-34, -38), (-30, -30)], 3, 2)); g.o('ouro', (-10, -20 - b, 18, 8, -22 - b, 17)); g.o('ouro', (20, -34 - b, 15, 27, -31 - b, 12)); [(g.d(x, -52 - b, 8.5, 'ouro'), g.f(x, -52 - b, 5, (250, 190, 170))) for x in (12, 29)]; g.o((255, 240, 200), (2, -14 - b, 10, 10, -14 - b, 9), borda=False); g.z(27, -37 - b, 3.4, .3, int(t) % 4 == 0); g.f(39, -30 - b, 2.4, (230, 110, 120)); [g.l('ink', 1, (33, -28 - b), (44, -30 + k * 4 - b)) for k in range(3)]; g.f(20, -29 - b, 3.4, (244, 140, 110)); [g.o('ouro', (x, -6, 4, x + 5, -3, 3.6)) for x in (-14, 10)]; raio_ and [raio(g.i, *g.q(-6 + k * 12, -40), *g.q(-22 + k * 24, -66), t, 'ouro2', 2, k, 5) for k in range(3)]
@obj('bolinha', 60, 60, 'bolinha', False, 'bounce')
def _(g, t, u, abre=0): g.o('azul', (0, 0, 26, .1, 0, 26)); m = np.hypot(xx - g.x, yy - g.y) < 25 * g.s; g.i[m & (yy > g.y + 2 * g.s)] = (238, 236, 230); g.r(-26, -2, 52, 5, 'ink'); g.d(0, 0, 8, 'ouro2'); g.f(-10, -13, 4, 'white')
@obj('lagartixa', 180, 90, 'lagartixa', False, 'step')
def _(g, t, u, d=1):
    """lagartixa vista de cima, subindo: dedos em almofada, manchas, cauda"""
    f = math.sin(t * 6); c = (140, 184, 96); q = lambda a, b: (a * d, b); pes = [(38, -26, 58 + 5 * f, -38), (38, 26, 52 - 5 * f, 38), (-22, -22, -38 - 5 * f, -38), (-22, 22, -30 + 5 * f, 38)]; g.o(c, *curva([q(-30, 0), q(-52, 7 * f), q(-72, 10 * math.sin(t * 6 + 1)), q(-90, 14 * math.sin(t * 6 + 2))], 9, 2)); [(g.o(c, (*q(a, b * .4), 7, *q(a, b), 5), (*q(a, b), 5, *q(e, h), 4)), [(g.o(c, (*q(e, h), 3, *q(e + 9 * math.cos(z), h + 9 * math.sin(z)), 2)), g.d(*q(e + 10 * math.cos(z), h + 10 * math.sin(z)), 3.2, (236, 222, 160))) for z in np.linspace(-1.4, 1.4, 5) + (math.atan2(h - b, e - a))]) for a, b, e, h in pes]; g.o(c, (*q(-26, 0), 13, *q(10, 0), 17), (*q(10, 0), 17, *q(40, 0), 13), (*q(40, 0), 13, *q(60, 0), 15), (*q(60, 0), 15, *q(74, 0), 9)); [g.e(*q(a, b), 5, 3.4, tons(c)[1], None) for a, b in ((-18, -5), (-4, 6), (8, -8), (20, 5), (34, -3), (-30, 3), (56, 0))]; [(g.z(*q(64, s_ * 11), 5, .3 * d)) for s_ in (-1, 1)]; g.l('ink', 1, q(80, -3), q(82, 0), q(80, 3))
@obj('pelinhos', 190, 130, 'pelinhos cola atomo', False, 'scan')
def _(g, t, u):
    """zoom no pé: pelinhos que se dividem e encostam no vidro, com forcinhas"""
    g.b(-95, 34, 190, 16, 'ceu2'); g.r(-92, 36, 184, 2, 'white'); g.t('VIDRO', 0, 52, 'white', 1, True); g.b(-95, -62, 190, 26, (140, 184, 96)); g.t('PÉ', 0, -56, 'white', 2, True)
    for k in range(9): x = -84 + k * 21; w = 3 * math.sin(t * 2 + k); g.o((222, 196, 130), *curva([(x, -36), (x + w * .4, -8), (x + w, 10)], 3, 2)); [(g.l((222, 196, 130), 1, (x + w, 10), (x + w + a, 31), ink=1), g.e(x + w + a, 32, 3, 1.6, 'ouro')) for a in (-7, 0, 7)]; int(t * 3 + k) % 3 == 0 and g.t('+', x + w, 18, 'ouro2', 1, True)
@obj('luva', 110, 120, 'luva placa ladrilhos', False, 'stamp')
def _(g, t, u):
    g.P('aco0', *[(52 * math.cos(a), 6 + 50 * math.sin(a)) for a in np.linspace(0, 6.28, 7)[:-1]]); n = int(min(24, 1 + u * 16)); [(g.b(-36 + (k % 6) * 12.4 - 0, -26 + (k // 6) * 17, 11, 14, 'verde'), [g.r(-34 + (k % 6) * 12.4 + a * 3, -23 + (k // 6) * 17, 1, 8, tm('verde', 4)) for a in range(3)]) for k in range(n)]; g.b(-10, -60, 20, 18, 'aco'); g.o('ink', (-14, -58, 4, 14, -58, 4)); [g.l('aco2', 2, (x, 44), (x + 3, 50), (x - 3, 56), (x, 60)) for x in (-20, 0, 20)]
@obj('sapatao', 150, 80, 'sapato pe', som='bounce')
def _(g, t, u, k=1.): f = G(g.i, g.x, g.y, g.s * (.4 + .6 * ease(cl(u / 1.4)))); f.o('verm', (-52, -30, 17, -44, -16, 15), (-44, -16, 15, 44, -18, 17), (44, -18, 17, 56, -22, 15)); f.b(-70, -8, 142, 8, 'ouro'); [f.l('white', 3, (-22 + a * 12, -36 + a * 2), (-14 + a * 12, -28 + a), ink=1) for a in range(4)]; f.b(-68, -56, 32, 18, 'azul'); f.d(48, -26, 6, 'ouro2'); f.f(30, -30, 4, tm('verm', 4))
@obj('palhaco-pe', 1, 1, fixo=True)
def _(g, t, u): pass
@obj('cachorro', 100, 74, 'cachorro', som='bounce')
def _(g, t, u): c = (196, 140, 88); b = math.sin(t * 8); g.o(c, (-34, -38, 4, -46, -52 + 5 * b, 3)); [g.o(c, (x, -22, 6, x + 1, -4, 5)) for x in (-26, -14, 14, 24)]; g.o(c, (-22, -32, 14, 18, -34, 14)); g.o(c, (26, -50, 12, 32, -46, 11), (34, -44, 8, 44, -42, 6)); g.o(tons(c)[1], (18, -58, 5, 14, -42, 6)); g.z(34, -52, 3.4, .3); g.f(49, -44, 3.4, 'ink'); g.l('verm2', 4, (42, -36), (43, -30 + b)); g.b(16, -40, 14, 4, 'azul')
@obj('cadeira', 50, 80, 'cadeira')
def _(g, t, u): g.b(-20, -76, 6, 76, 'mad'); g.b(-20, -74, 8, 34, 'mad'); g.b(-20, -40, 40, 8, 'mad'); [g.b(x, -32, 5, 32, 'mad') for x in (-19, 14)]
@obj('teia', 1, 1, 'teia', fixo=True)
def _(g, t, u, x=118, y=250): [g.l if False else line(g.i, x, y, x + 60 * math.cos(a), y + 60 * math.sin(a), K['white'], 1) for a in np.linspace(0, 6.28, 9)]
# --- escudo, ouro, cabelo, espaço ---
@obj('escudo', 116, 116, 'escudo', False, 'stamp')
def _(g, t, u, c='azul', gira=0):
    """escudo redondo original: anéis de metal, rebites e gema (sem estrela)"""
    a0 = u * gira; [g.d(0, 0, r, k) for r, k in ((56, 'aco'), (49, c), (37, 'branco'), (27, 'verm'), (15, 'aco'))]; [g.f(52.5 * math.cos(a + a0), 52.5 * math.sin(a + a0), 1.8, tm('aco', 0)) for a in np.linspace(0, 6.28, 17)[:-1]]; g.P('ouro2', (0, -10), (9, 0), (0, 10), (-9, 0)); [g.l(tm('aco', 4), 1, (r * math.cos(z), r * math.sin(z)), (r * math.cos(z + .35), r * math.sin(z + .35))) for r in (46, 34, 24) for z in (3.6, 4.0, 4.4)]; g.P((250, 252, 255), (-32, -34), (-24, -40), (-10, -14), (-16, -10), borda=None)
@obj('lapis', 180, 36, 'lapis grafite', False, 'scan')
def _(g, t, u): g.b(-90, -11, 14, 22, 'verm2'); g.b(-77, -12, 12, 24, 'aco'); g.b(-65, -11, 108, 22, 'ouro'); g.r(-64, -4, 106, 2, tm('ouro', 1)); g.r(-64, 4, 106, 2, tm('ouro', 1)); g.P('par1', (43, -11), (70, -3), (70, 3), (43, 11)); g.P('ink', (68, -4), (86, 0), (68, 4)); g.t('2B', -20, -4, 'ink', 1)
@obj('grafeno', 190, 120, 'grafeno carbono folha', False, 'holo')
def _(g, t, u, camadas=1, tiro=0):
    """rede de hexágonos com átomos; camadas empilhadas; tiro=1: a bolinha estica a folha"""
    for c in range(int(camadas)):
        oy = 26 - c * 24 if camadas > 1 else 6; af = 30 * cl((u - .5) * 3) * math.exp(-max(0, u - .8) * .6) if tiro else 0; at = {}
        for j in range(4):
            for i in range(-7, 8): x = i * 12 + (j - 1.5) * -5; at[(i, j)] = (x, oy + (j - 1.5) * 17 + (4 if (i + j) % 2 else -4) + af * math.exp(-(x / 34) ** 2) + 1.2 * math.sin(t * 3 + i * .6))
        for (i, j), q in at.items(): [z in at and g.l((90, 150, 220) if c % 2 == 0 else (120, 200, 190), 2, q, at[z], ink=1) for z in ([(i + 1, j)] + ([(i, j + 1)] if (i + j) % 2 else []))]
        [g.d(*q, 3.6, (84, 92, 128)) for q in at.values()]
    if tiro: y = -58 + 80 * cl(u * 2) - max(0, u - .9) * 14; g.d(0, y if u < .5 else 6 + 20 * math.exp(-max(0, u - .8) * .6), 9, 'ouro2')
@obj('capacete', 90, 76, 'capacete espuma')
def _(g, t, u, corte=1): g.o('verm', (-14, -38, 30, 12, -38, 30)); g.r(-46, -20, 92, 20, 'ink') if False else None; g.P('verm', (-44, -36), (44, -36), (40, -10), (-40, -10)); corte and g.P((250, 240, 200), (0, -62), (24, -52), (34, -34), (32, -12), (0, -12)); corte and [g.f(6 + (k * 11) % 24, -48 + (k * 7) % 34, 2, (222, 200, 150)) for k in range(12)]; g.l('ink', 3, (-30, -10), (-14, 0), (14, 0), (30, -10)); g.r(-30, -54, 4, 24, tm('verm', 4)); g.b(-42, -14, 84, 5, 'ink')
@obj('carro-bate', 130, 80, 'batida amassa amassar', som='shatter')
def _(g, t, u): k = cl((u - .4) / .25); [g.b(44 + (j % 2) * 9 - 9, -78 + j * 13, 22, 12, 'tij' if 'tij' in K else 'verm') for j in range(6)]; f = G(g.i, *g.q(-46 + 30 * k, 0), g.s * .95); carro_(f, t, 'azul'); k > .9 and (f.P('azul', (22, -26), (30, -34), (36, -24), (44, -30), (47, -12), (30, -8)), [f.f(38 + 6 * math.sin(j), -38 - (t * 22 + j * 8) % 26, 4 + j % 3, (190, 190, 204)) for j in range(6)], [f.l('ouro2', 2, (48, -16), (48 + 16 * math.cos(z), -16 + 20 * math.sin(z))) for z in (-1.2, -.5, .3)] if u < 1.2 else None)
@obj('cubo-ouro', 90, 96, 'ouro bloco-de-ouro', som='stamp')
def _(g, t, u, c='ouro', L=36): cubo_(g, 0, -L * 1.4, L, c)
def cubo_(g, x, y, L, c):
    f = G(g.i, *g.q(x, y), g.s * L); f.P(tm(c, 3), (-1, 0), (0, .5), (1, 0), (0, -.5)); f.P(c, (-1, 0), (0, .5), (0, 1.4), (-1, .9)); f.P(tm(c, 1), (1, 0), (0, .5), (0, 1.4), (1, .9)); [f.P(tm(c, k), (a, b + .5 * (1 + a) if a <= 0 else b + .5 * (1 - a)), (a + .2, b + .5 * (1.2 + a) if a < 0 else b), (a + .2, b + .18 + (.5 * (1.2 + a) if a < 0 else 0)), (a, b + .18 + .5 * (1 + a)), borda=None) for a, b, k in ((-.9, .12, 3), (-.6, .5, 4), (-.35, .2, 1), (-.8, .6, 1), (-.4, .64, 3))]; [f.P(tm(c, 4), (a, b), (a + .18, b + .09), (a, b + .18), (a - .18, b + .09), borda=None) for a, b in ((-.3, -.12), (.25, -.22), (.1, .12))]; f.f(-.55, .3, .07, 'white')
@obj('muitos-cubos', 200, 160, 'blocos', som='bounce')
def _(g, t, u, c='ouro', n=18): L = 17; P_ = [(x, z, y) for y in range(4) for z in range(3) for x in range(3)][:int(min(n, 1 + u * 14))]; [cubo_(g, (x - z) * L * 1.04, -30 + (x + z) * L * .52 - y * L * .92 - 14, L, c) for x, z, y in sorted(P_, key=lambda q: (q[2], q[0] + q[1]))]
@obj('mochila', 100, 120, 'mochila bolso espacos', som='bounce')
def _(g, t, u, incha=0): k = 1 + .25 * incha * cl(u / 1.5); f = G(g.i, g.x, g.y, g.s * k); f.o('ink', (-20, -104, 4, 0, -114, 4), (0, -114, 4, 20, -104, 4)); f.o('mad', (-20, -78, 24, 20, -78, 24), (-24, -26, 24, 24, -26, 24)); f.P('mad2', (-44, -84), (-32, -102), (32, -102), (44, -84), (40, -56), (-40, -56)); f.b(-28, -46, 56, 34, 'mad2'); [f.b(x, -62, 7, 18, 'ouro') for x in (-24, 17)]; [f.l('par1', 1, (-24, -42 + k_ * 26), (24, -42 + k_ * 26)) for k_ in (0, 1)]; [f.b(s_ * 46 - 6, -48, 12, 34, 'mad') for s_ in (-1, 1)]; f.f(-24, -92, 3, tm('mad2', 4)); incha and [cubo_(f, -18 + k_ * 18, -116 - 4 * math.sin(t * 5 + k_), 9, 'ouro') for k_ in range(3)]
@obj('navio', 200, 110, 'titanic navio', False, 'avalanche')
def _(g, t, u):
    """transatlântico: casco preto, convés branco, quatro chaminés, vigias, mastros"""
    g.P('ink', (-98, 8), (94, 8), (84, 40), (-84, 40)); g.P((44, 44, 60), (-96, 10), (91, 10), (83, 38), (-83, 38)); g.P('verm', (-87, 32), (86, 32), (83, 40), (-83, 40)); g.r(-95, 10, 186, 2, 'ouro2'); [g.f(-80 + k * 12, 20, 1.8, (255, 230, 150)) for k in range(14)]; g.b(-72, -8, 142, 16, 'branco'); g.b(-58, -20, 112, 13, 'branco'); [g.r(-68 + k * 9, -3, 5, 5, (72, 90, 130)) for k in range(15)]; [g.r(-54 + k * 9, -16, 5, 5, (72, 90, 130)) for k in range(12)]; [(g.P('lar', (x, -20), (x + 4, -52), (x + 18, -52), (x + 14, -20)), g.P('ink', (x + 3, -44), (x + 4, -54), (x + 18, -54), (x + 17, -44)), [g.f(x + 12 + q * 24, -58 - q * 12, 3 + 6 * q, (190, 194, 206)) for q in ((t * .5 + k * .25 + j * .5) % 1 for j in range(2))]) for k, x in enumerate((-46, -20, 6, 32))]; [g.l('mad', 2, (x, 8), (x, -56)) for x in (-80, 76)]; g.l((160, 170, 190), 1, (-80, -56), (0, -54), (76, -56))
@obj('trem', 200, 70, 'trem', som='whoosh')
def _(g, t, u): g.r(-100, -3, 200, 3, 'aco0'); [(g.b(-98 + k * 50, -36, 46, 24, 'mad'), g.o('marr2', (-90 + k * 50, -36, 6, -60 + k * 50, -36, 6), borda=False), [(g.d(-88 + k * 50 + a, -8, 7, 'ink'), g.f(-88 + k * 50 + a, -8, 3, 'aco2')) for a in (0, 26)]) for k in range(3)]; g.b(52, -40, 32, 26, 'verm'); g.b(50, -60, 20, 24, 'verm'); g.b(54, -56, 12, 11, 'ceu2'); g.b(74, -54, 8, 16, 'ink'); g.P('aco', (84, -16), (98, -4), (84, -4)); [(g.d(x, -9, 9, 'ink'), g.f(x, -9, 5, 'verm2')) for x in (58, 78)]; [g.f(78 - q * 50, -60 - 16 * q, 4 + 8 * q, (222, 226, 236)) for q in ((t * .7 + j / 4) % 1 for j in range(4))]
@obj('prego', 40, 100, 'prego', som='stamp')
def _(g, t, u): g.P('aco', (-5, -88), (5, -88), (4, -18), (0, 0), (-4, -18)); g.b(-15, -96, 30, 9, 'aco'); g.r(-2, -84, 1, 60, 'white')
@obj('panqueca', 110, 40, 'panqueca')
def _(g, t, u): g.e(0, -8, 52, 9, 'branco'); [g.e(0, -14 - k * 7, 42 - k, 8, 'ouro') for k in range(3)]; g.e(0, -31, 20, 4, 'mad'); g.b(-8, -41, 16, 9, (255, 236, 150))
@obj('cabelo', 60, 160, 'cabelo cabelos', False, 'squeak')
def _(g, t, u): x = 4 * math.sin(t * 2); g.l((214, 150, 60), 3, (0, -78), (x * .4, -40), (x, 0), (x, 30), ink=2)
@obj('fio-choco', 80, 160, 'fio chocolate', False, 'bounce')
def _(g, t, u):
    """um fio de cabelo segurando uma barra de chocolate"""
    a = 5 * math.sin(t * 2.2); g.b(-24, -80, 48, 10, (232, 182, 150)); [g.f(-18 + k * 9, -76, 1.5, (190, 130, 110)) for k in range(5)]; g.l((236, 170, 70), 2, (0, -70), (a * .5, -30), (a, 12), ink=2); g.P('verm', (a - 26, 44), (a + 26, 44), (a + 26, 78), (a - 26, 78)); g.b(a - 26, 12, 52, 34, (124, 72, 48)); [g.b(a - 24 + (k % 4) * 12.5, 14 + (k // 4) * 15, 11, 13, (146, 88, 58)) for k in range(8)]; g.P('aco2', (a - 28, 44), (a - 16, 38), (a - 4, 45), (a + 8, 38), (a + 20, 45), (a + 28, 40), (a + 28, 50), (a - 28, 50)); g.t('100 G', a, 58, 'white', 1)
@obj('tranca', 40, 170, 'tranca trancas', False, 'squeak')
def _(g, t, u, h=170):
    """trança grossa com mechas cruzadas e laço"""
    c = (240, 188, 76); n = int(h / 13); [(g.e(-6 + 2 * math.sin(k * .5 + t * 2), -h / 2 + 8 + k * 13, 11, 9, c), g.e(6 + 2 * math.sin(k * .5 + t * 2), -h / 2 + 14 + k * 13, 11, 9, c), g.l(tons(c)[1], 1, (-14, -h / 2 + 6 + k * 13), (2, -h / 2 + 12 + k * 13))) for k in range(n - 1)]; y = h / 2 - 12; g.P('roxo2', (0, y), (-15, y - 8), (-15, y + 8)); g.P('roxo2', (0, y), (15, y - 8), (15, y + 8)); g.d(0, y, 4, 'roxo'); [g.l(c, 2, (a, y + 4), (a * 1.6, y + 14)) for a in (-4, 0, 4)]
@obj('raiz', 150, 140, 'raiz couro pele', False, 'scan')
def _(g, t, u, solta=0):
    """corte da pele com fios e raízes; solta=1 a raiz escapa"""
    g.b(-74, -14, 148, 22, (240, 190, 158)); g.b(-74, 8, 148, 34, (226, 140, 130)); g.b(-74, 42, 148, 24, (250, 214, 130)); [g.d(-60 + k * 17, 53, 6, (255, 228, 150)) for k in range(8)]
    for k in range(5): x = -56 + k * 28; d = -34 * cl((u - .8) / .5) * (k == 2) * solta; g.e(x, 30, 8, 12, (180, 84, 96)); g.o((150, 92, 50), *curva([(x, 30 + d), (x + 2, 0 + d), (x + 6, -36 + d), (x + 12, -66 + d)], 3.4, 2)); g.e(x, 32 + d, 5, 6, (236, 200, 160)); solta and k == 2 and g.l('white', 2, (x - 12, -20 + d), (x - 14, -30 + d))
    [g.l('verm', 1, (-70 + k * 28, 40), (-60 + k * 28, 32), (-50 + k * 28, 40)) for k in range(5)]
@obj('gancho', 70, 90, 'gancho', False, 'stamp')
def _(g, t, u): g.b(-30, -44, 60, 12, 'pedra'); g.o('aco', *curva([(0, -32), (0, 0), (10, 20), (26, 14), (26, 0)], 5, 4)); g.d(0, -26, 7, 'aco0')
@obj('peruca', 80, 70, 'peruca', False)
def _(g, t, u): c = (240, 188, 76); g.o(c, (-14, -10, 20, 14, -10, 20)); [g.o(c, *curva([(x, -6), (x * 1.3, 14), (x * 1.2 + 3 * math.sin(t * 3 + x), 32)], 7, 3)) for x in (-26, -14, 14, 26)]
@obj('visor', 110, 120, 'mascara espaco-capacete', False, 'scan')
def _(g, t, u, tira=0): y = -50 * ease(cl((u - .6) / .7)) * tira; g.o('sk2', (0, 0, 24, 0, 8, 22)); [g.z(s_ * 9, 0, 5, .1) for s_ in (-1, 1)]; g.P('ink', (-25, -4), (-22, -24), (0, -30), (22, -24), (25, -4), (14, -14), (-14, -14)); g.l('ink', 2, (-6, 17), (6, 17)); f = G(g.i, *g.q(0, y), g.s); [f.l('branco', 7, *[(44 * math.cos(a), 4 + 44 * math.sin(a)) for a in np.linspace(0, 6.3, 30)], ink=3)]; f.l((230, 250, 255), 4, (-28, -16), (-20, -26)); f.b(-50, -8, 9, 24, 'aco'); f.b(41, -8, 9, 24, 'aco'); f.b(-34, 46, 68, 10, 'aco')
@obj('camara', 170, 160, 'camara sala-sem-ar', som='scan')
def _(g, t, u, vaza=1):
    """câmara de vácuo com porta redonda, janela e técnico de traje dentro"""
    g.b(-84, -156, 168, 156, 'aco'); [g.d(-76 + (k % 2) * 152, -146 + (k // 2) * 34, 3, 'aco0') for k in range(10)]; g.d(0, -80, 66, 'aco0'); g.f(0, -80, 58, (30, 40, 66)); [g.f(-40 + (k * 31) % 80, -120 + (k * 17) % 70, 1.2, (120, 140, 180)) for k in range(12)]; C.putc(g.i, cair(t) if vaza and u > 1.2 else breathe(IDLE, t), g.x, g.y - 30 * g.s, .92 * g.s, build=TRAJES['astronauta'], shadow=False); g.l((200, 230, 245), 3, (-38, -110), (-26, -122)); g.l('lar', 4, (58, -60), (34, -76), (22 + 6 * math.sin(t * 9) * vaza, -64), ink=2); vaza and [g.f(22 + 26 * q, -64 + 20 * q * math.sin(j), 2 + 5 * q, (230, 244, 250)) for j in range(6) for q in ((t * 1.6 + j / 6) % 1,)]; cx_medidor(g.i, *g.q(62, -26), 8 + 80 * (1 - cl(u / 1.5)), 100, None, 15 * g.s)
@obj('lingua', 120, 100, 'lingua', False, 'squeak')
def _(g, t, u): g.o((180, 40, 60), (-30, -14, 26, 30, -14, 26)); g.r(-42, -30, 84, 9, 'white'); [g.r(-42 + k * 12, -30, 1, 9, (170, 180, 200)) for k in range(8)]; g.o((240, 120, 130), (0, -4, 22, 0, 28, 20)); g.l((200, 80, 100), 2, (0, -10), (0, 34)); [(g.d(-14 + (k * 11) % 30, 20 - (t * 26 + k * 13) % 38, 2 + k % 3, (210, 240, 252))) for k in range(8)]; [g.f(-20 + k * 13 + 4 * math.sin(t * 3 + k), -44 - (t * 14 + k * 9) % 20, 4, (232, 240, 248)) for k in range(4)]
@obj('veia', 190, 80, 'veias sangue veia', False, 'scan')
def _(g, t, u): g.b(-95, -34, 190, 68, 'verm'); g.r(-94, -22, 188, 44, (150, 24, 40)); g.r(-94, -26, 188, 4, tm('verm', 4)); [(g.e(x, y, 10, 7, 'verm2'), g.e(x, y, 5, 3, tm('verm2', 1), None)) for k in range(9) for x, y in ((-90 + (k * 43 + t * 50) % 180, -13 + (k * 17) % 28),)]; [g.l('white', 3, (x, s_ * 48), (x, s_ * 38), ink=2) for x in (-60, 0, 60) for s_ in (-1, 1)]
@obj('termica', 60, 120, 'garrafa termica cafe', som='bounce')
def _(g, t, u): g.b(-22, -92, 44, 92, 'azul'); g.b(-22, -30, 44, 10, 'aco'); g.b(-16, -106, 32, 14, 'aco'); g.b(-12, -118, 24, 13, 'verm'); g.r(-17, -86, 3, 52, tm('azul', 4)); g.l('aco', 4, (22, -78), (34, -72), (34, -44), (22, -38), ink=2)
@obj('nave', 120, 150, 'porta foguete')
def _(g, t, u): g.b(-56, -146, 112, 146, 'aco'); g.b(-40, -130, 80, 130, 'aco0'); g.d(0, -96, 18, 'azul'); g.f(-6, -102, 5, 'white'); [g.r(-36 + k * 14, -14, 8, 6, 'ouro2' if k % 2 else 'ink') for k in range(6)]; g.d(26, -56, 6, 'verm' if int(t * 3) % 2 else 'verm2'); [g.d(x, y, 3, 'aco2') for x in (-49, 49) for y in (-138, -90, -40)]
@obj('atomo', 130, 130, 'protons proton nucleo chumbo miolo', False, 'holo')
def _(g, t, u, n=20, tira=0, nome=''):
    """núcleo com prótons e nêutrons + elétrons em órbita; tira = prótons que saem voando"""
    [(g.l((130, 170, 230), 1, *[(60 * math.cos(a) * math.cos(z) - 20 * math.sin(a) * math.sin(z), 60 * math.cos(a) * math.sin(z) + 20 * math.sin(a) * math.cos(z)) for a in np.linspace(0, 6.3, 30)]), g.d(60 * math.cos(t * 3 + z) * math.cos(z) - 20 * math.sin(t * 3 + z) * math.sin(z), 60 * math.cos(t * 3 + z) * math.sin(z) + 20 * math.sin(t * 3 + z) * math.cos(z), 4, 'azul2')) for z in (0, 1.05, 2.1)]; [g.d(6.2 * math.sqrt(k) * math.cos(k * 2.4) + .6 * math.sin(t * 9 + k), 6.2 * math.sqrt(k) * math.sin(k * 2.4), 6, 'verm2' if k % 2 else (170, 176, 200)) for k in range(int(n) - 1, -1, -1)]; q = eout(cl((u - .7) / .8)); [g.d((20 + 46 * q) * math.cos(a), (20 + 46 * q) * math.sin(a), 6.5, 'verm2') for a in (-.6, -1.4, .3)[:int(tira)]]; nome and g.t(nome, 0, -7, 'white', 2, True)
@obj('anel', 80, 80, 'anel', False, 'holo')
def _(g, t, u): g.d(0, 8, 30, 'ouro'); m = np.hypot(xx - g.x, yy - g.y - 8 * g.s) < 20 * g.s; g.P('ceu2', (-12, -26), (12, -26), (18, -16), (0, 0), (-18, -16)); g.l('white', 1, (-12, -26), (-4, -16), (0, 0), (4, -16), (12, -26)); g.f(0, 8, 21, 'ink'); g.f(0, 8, 19.5, tm('roxo', 0)); g.f(-20, 0, 2.4, 'white')
@obj('ouro-mesa', 180, 90, 'pao travesseiro comida', som='bounce')
def _(g, t, u): g.b(-88, -36, 176, 10, 'mad'); [g.b(x, -26, 10, 26, 'mad0') for x in (-78, 68)]; c = lambda k: 'ouro2' if u > .5 + k * .6 else ((214, 150, 90), 'ceu2', 'branco')[k]; g.o(c(0), (-62, -46, 11, -40, -46, 11)); [g.l(tm(c(0), 1), 2, (-60 + k * 9, -54), (-55 + k * 9, -47)) for k in range(3)]; g.b(-12, -64, 22, 28, c(1)); g.o(c(2), (34, -46, 11, 66, -46, 11)); [u > .5 + k * .6 and u < 1. + k * .6 and [g.l('white', 2, (x, -76), (x + 12 * math.cos(a), -60 + 22 * math.sin(a))) for a in (-2.4, -1.6, -.8)] for k, x in enumerate((-50, 0, 50))]
@obj('moedas', 120, 90, 'dinheiro moedas', som='bounce')
def _(g, t, u): [g.e(-40 + (k % 5) * 20 + (k // 5) * 3 - 0, -8 - (k // 5) * 7 - 30 * max(0, 1 - u * 3 + k * .05), 13, 6, 'ouro') for k in range(int(min(30, 5 + u * 20)))]
@obj('nariz', 200, 120, 'nariz pinoquio mentira mentiras', False, 'squeak')
def _(g, t, u, L=60, de=18, quebra=0):
    """boneco de madeira de perfil; o nariz cresce de `de` até L"""
    n = de + (L - de) * eout(cl(u / .9)); f = G(g.i, *g.q(-62, 0), g.s); c = (214, 156, 100); a = .5 * cl((u - .9) / .3) * quebra; R = lambda x, y: (x * math.cos(a) - (y - 40) * math.sin(a), 40 + x * math.sin(a) + (y - 40) * math.cos(a)); f.o('azul', (0, 58, 20, 0, 66, 20)); f.o(tons(c)[1], (0, 36, 9, 0, 48, 9)); f.P('verm', (-14, 42), (14, 42), (18, 52), (0, 47), (-18, 52)); f.o(c, (*R(-4, 0), 28, *R(4, 4), 28)); [f.l(tons(c)[1], 1, R(-26, y), R(-8, y + 2)) for y in (-8, 0, 8)]; f.P('ouro', R(-32, -14), R(-24, -34), R(-2, -44), R(22, -32), R(30, -14)); f.P('verm', R(-22, -32), R(-34, -54), R(-14, -40)); f.b(*R(-33, -17), 64, 5, 'verm') if a < .05 else None; x, y = R(14, -2); f.z(x, y, 6, .4, int(t * 1.2) % 4 == 0); f.l('ink', 2, R(10, 20), R(26, 18)); f.f(*R(2, 12), 4, (236, 140, 110)); x, y = R(28, 6); X, Y = R(28 + n, 4); f.o(c, (x, y, 7, X, Y, 6)); f.l(tons(c)[3], 1, (x, y - 3), (X, Y - 3)); [f.l(tons(c)[1], 1, R(36 + k * 18, 1), R(37 + k * 18, 9)) for k in range(int(n / 18))]; n > 40 and [(f.P('verde', R(28 + n - 8, 0), R(28 + n - 2, -14), R(28 + n + 4, -4)))]; quebra and u > .9 and [f.l('white', 3, (-16 * s_, 36), (-28 * s_, 30), ink=2) for s_ in (-1, 1)]
@obj('regua', 200, 40, 'regua centimetros mede-nariz', False)
def _(g, t, u): g.b(-98, -14, 196, 28, 'ouro2'); [g.r(-94 + k * 6, -13, 1, 12 if k % 5 == 0 else 7, 'ink') for k in range(32)]; [g.t(k * 10, -94 + k * 30, 2, 'ink', 1) for k in range(7)]
@obj('diario', 100, 90, 'diario estudo', False, 'scan')
def _(g, t, u): g.P('branco', (-48, -34), (0, -28), (0, 40), (-48, 34)); g.P('branco', (48, -34), (0, -28), (0, 40), (48, 34)); [(g.r(-42, -20 + k * 10, 34, 2, (150, 160, 190)), g.r(8, -20 + k * 10, 34 - (k * 7) % 12, 2, (150, 160, 190))) for k in range(5)]; g.l('ink', 2, (0, -28), (0, 40)); g.P('verm', (20, -32), (28, -33), (28, 0), (24, -5), (20, 0))
@obj('tv', 140, 116, 'video televisao', som='scan')
def _(g, t, u, oque=''):
    tv(g.i, g.x, g.y, 126 * g.s, 88 * g.s); g.r(-62, -96, 124, 86, (72, 60, 130)); [g.r(-62, -96 + k * 4, 124, 1, (92, 80, 150)) for k in range(22)]
    if oque in CAT: c = CAT[oque]; k = min(110 / c.w, 78 / c.h); c.f(g.i, *g.q(0, -12 if c.chao else -52), t, u, g.s * k, *c.arg)
    elif oque: C.putc(g.i, pose_(oque, t, u), *g.q(0, -14), .74 * g.s, shadow=False)
    [g.l('white', 2, (-56, -88 + k * 5), (-46, -92 + k * 5)) for k in range(2)]
@obj('plateia', 220, 60, 'plateia pessoas gente', som='bounce')
def _(g, t, u): [(g.b(x - 11, -30, 22, 30, c), g.d(x, -40 - 2 * abs(math.sin(t * 5 + x)), 9, s_), g.P(h, (x - 9, -42), (x - 7, -51), (x + 7, -51), (x + 9, -42))) for x, c, s_, h in zip(range(-90, 100, 30), ('verm', 'azul', 'verde', 'ouro', 'roxo', 'lar', 'azul2'), ('sk1', 'sk2', 'br2') * 3, ('ink', 'marr2', 'ouro', 'ink', 'marr2', 'ink', 'ouro'))]
@obj('garrafa', 60, 130, 'cheia', som='bounce')
def _(g, t, u, cheia=1): c = (120, 200, 236); (g.P(c, (-9, -116), (9, -116), (10, -96), (24, -80), (24, -6), (18, 0), (-18, 0), (-24, -6), (-24, -80), (-10, -96)), [g.r(-22, y, 44, 1, tons(c)[1]) for y in (-62, -40, -20)], g.b(-24, -56, 48, 22, 'azul'), g.b(-11, -128, 22, 13, 'verm'), g.r(-18, -76, 3, 60, 'white')) if cheia else (g.P(c, (-9, -84), (9, -88), (8, -72), (18, -58), (6, -40), (20, -22), (14, 0), (-16, 0), (-8, -24), (-20, -42), (-6, -58), (-14, -70)), g.b(-10, -98, 22, 13, 'verm'))
@obj('espada-agua', 150, 130, 'espada', False, 'whoosh')
def _(g, t, u): [[g.f((44 + 8 * k + 4 * math.sin(a * 5 + t * 6)) * math.cos(a), (44 + 8 * k + 4 * math.sin(a * 5 + t * 6)) * .85 * math.sin(a), 7 - k * 1.8, c) for a in np.linspace(-2.4 + t * 3, .8 + t * 3, 34)] for k, c in ((0, (44, 104, 190)), (1, (110, 190, 236)), (2, (240, 250, 255)))]
@obj('sol', 80, 80, 'sol', False)
def _(g, t, u): sol(g.i, g.x, g.y, 28 * g.s, t)
@obj('campo-fut', 220, 110, 'campo-de-futebol', False, 'stamp')
def _(g, t, u, tipo='grama', alto=0):
    c = dict(grama='gra', gelo=(196, 232, 248), agua=(70, 150, 210))[tipo]; q = lambda a, b: (a * 80 + b * 24, b * 38 - 6); h = 20 * alto * eout(cl(u / .6)); g.P(c, q(-1, -1), q(1, -1), q(1, 1), q(-1, 1)); tipo == 'grama' and [g.P(tm(c, 3), q(-1 + k * .25, -1), q(-.875 + k * .25, -1), q(-.875 + k * .25, 1), q(-1 + k * .25, 1), borda=None) for k in range(8)]; W_ = lambda *p: g.l('white', 2, *[q(*a) for a in p]); W_((-.92, -.86), (.92, -.86), (.92, .86), (-.92, .86), (-.92, -.86)); W_((0, -.86), (0, .86)); W_(*[(.17 * math.cos(z), .4 * math.sin(z)) for z in np.linspace(0, 6.3, 18)]); W_((-.92, -.5), (-.68, -.5), (-.68, .5), (-.92, .5)); W_((.92, -.5), (.68, -.5), (.68, .5), (.92, .5)); h > 1 and (g.P(c, q(-1, 1), q(1, 1), (q(1, 1)[0], q(1, 1)[1] + h), (q(-1, 1)[0], q(-1, 1)[1] + h)), g.P(tm(c, 1), q(1, -1), q(1, 1), (q(1, 1)[0], q(1, 1)[1] + h), (q(1, -1)[0], q(1, -1)[1] + h)), [g.l('white', 1, (q(-1 + k * .24, 1)[0], q(0, 1)[1] + 2), (q(-1 + k * .24, 1)[0] + 5, q(0, 1)[1] + h - 2)) for k in range(1, 9)]); [g.P('white', *[(x + a, y) for a, y in ((-1, q(0, 0)[1] - 14), (1, q(0, 0)[1] - 14), (1, q(0, 0)[1] + 6), (-1, q(0, 0)[1] + 6))]) for x in (-78, 78)]; tipo == 'agua' and [(g.f(-70 + (j * 37) % 140, 24 - (j * 17) % 56, 2 + 2 * (int(t * 6 + j) % 2), 'white'), g.f(-60 + (j * 41) % 120, -40 - (t * 36 + j * 19) % 40, 5 + j % 4, (228, 238, 246))) for j in range(12)]
@obj('cubo-agua', 90, 110, 'quilo-de-agua', False, 'scan')
def _(g, t, u, gela=0): k = cl((u - .3) / 1.2) * gela; c = tuple(int(a + (b - a) * k) for a, b in zip((66, 148, 214), (196, 232, 248))); cubo_(g, 0, -14, 38, c); k > .5 and [g.l('white', 1, (-20 + a, 4 + b), (-10 + a, 18 + b)) for a, b in ((0, 0), (12, 14), (30, 4))]
@obj('pinguins', 90, 60, 'pinguim pinguins', som='step')
def _(g, t, u): [(lambda f: (f.o('ink', (0, -12, 11, 0, -26, 10)), f.o('branco', (2, -11, 8, 2, -22, 7), borda=False), f.o('ink', (0, -40, 9, 1, -40, 9)), f.e(4, -39, 5, 6, 'branco', None), f.f(4, -42, 1.8, 'ink'), f.P('lar', (8, -40), (17, -37), (8, -35)), f.f(-2, -31, 3, 'ouro2'), f.o('ink', (-9, -26, 3, -13 - 2 * math.sin(t * 6 + d), -12, 2)), [f.b(a, -3, 7, 3, 'lar') for a in (-7, 1)]))(G(g.i, *g.q(x + 1.5 * math.sin(t * 4 + d), 0), g.s * q)) for x, q, d in ((-26, 1., 0), (4, 1.1, 1), (30, .7, 2))]
@obj('pipoca', 90, 124, 'pipoca balde', som='bounce')
def _(g, t, u): [g.d(34 * math.cos(j * 2.4) * (.5 + .5 * q), -64 - 56 * math.sin(math.pi * q), 6, (255, 244, 208)) for j in range(16) for q in ((t * 1.3 + j / 16) % 1,)]; g.P('verm', (-36, -66), (36, -66), (27, 0), (-27, 0)); [g.P('branco', (-28 + k * 20, -65), (-18 + k * 20, -65), (-14 + k * 14, -1), (-21 + k * 14, -1), borda=None) for k in range(3)]; g.e(0, -66, 37, 7, (255, 236, 180)); [g.d(-30 + k * 10, -70 + 3 * (k % 2), 6, (255, 246, 214)) for k in range(7)]
@obj('vazio', 1, 1, fixo=True)
def _(g, t, u): pass
@obj('caixa-regra', 180, 60, '', False)
def _(g, t, u, tx=''): g.b(-88, -22, 176, 44, 'mad'); g.r(-84, -18, 168, 36, (244, 236, 214)); g.t(tx, 0, -7, 'ink', 2)
@obj('ambulancia', 120, 74, 'ambulancia', som='zap')
def _(g, t, u): g.b(-58, -56, 82, 46, 'branco'); g.P('branco', (24, -46), (42, -46), (56, -26), (58, -10), (24, -10)); g.P('ceu2', (28, -42), (40, -42), (50, -27), (28, -27)); g.r(-58, -28, 115, 5, 'verm'); g.r(-22, -50, 6, 18, 'verm'); g.r(-28, -44, 18, 6, 'verm'); a = int(t * 7) % 2; g.b(-8, -65, 16, 8, 'verm2' if a else 'azul2'); g.h(0, -62, 34, 'verm2' if a else 'azul2', .55); [(g.d(x, -9, 10, 'ink'), g.d(x, -9, 5, 'aco2')) for x in (-34, 36)]; g.b(54, -20, 5, 6, 'ouro2')
@obj('saco-pancada', 60, 180, 'pancada', som='bounce')
def _(g, t, u, modo=0): saco(g.i, g.x, g.y - 34, 88, (0, 26 * abs(math.sin(u * 3)) , -30 * abs(math.sin(cl(u * 1.6) * 3.1)))[int(modo)])
@obj('pedala', 120, 124, 'ciclista ciclistas pedalando bicicleta', som='step')
def _(g, t, u, quem='ciclista'):
    bicicleta(g.i, g.x, g.y, t); w = .5 * math.sin(t * 9); C.putc(g.i, P(legL=(1.15 + w, .05, 1.25), legR=(1.15 - w, .05, 1.25), armL=(1.15, .1, .25), armR=(1.15, .1, .25), chest=(.45, 0, 0), head=(-.35, 0, 0)), g.x - 10 * g.s, g.y - 26 * g.s, 1.15 * g.s, build=TRAJES.get(quem, REMO), shadow=False)
@obj('aparelho', 90, 90, 'aparelho', False, 'whoosh')
def _(g, t, u): g.o('azul', (-22, 0, 17, 14, 0, 17)); g.b(12, -22, 22, 44, 'aco'); g.P('branco', (-38, -9), (-52, -6), (-52, 6), (-38, 9)); [g.r(16 + k * 5, -16, 2, 32, 'ink') for k in range(3)]; g.d(-6, 0, 9, 'branco'); g.l('verm', 2, (-6, 0), (-6 + 7 * math.cos(t * 3), 7 * math.sin(t * 3))); [g.l('ceu2', 3, (62 - 24 * q, y), (74 - 24 * q, y)) for y in (-14, 0, 14) for q in ((t * 1.6 + y * .1) % 1,)]
@obj('chuveiro', 70, 170, 'banho')
def _(g, t, u): g.l('aco', 5, (26, 0), (26, -150), (0, -150), (0, -136), ink=2); g.P('aco', (-16, -124), (16, -124), (7, -138), (-7, -138)); [g.l((150, 214, 244), 1, (-13 + k * 5, -120 + (t * 130 + k * 31) % 110), (-13 + k * 5, -112 + (t * 130 + k * 31) % 110)) for k in range(6)]; [g.f(-22 + k * 9, -3 - 3 * (k % 2), 6, (236, 246, 252)) for k in range(6)]
@obj('tubo-o2', 60, 130, 'oxigenio', som='holo')
def _(g, t, u): cilindro(g.i, g.x, g.y, g.s * 1.3, .9, 'verde', 'O2')
@obj('coluna', 130, 160, 'coluna barriga', False, 'scan')
def _(g, t, u):
    """tronco em corte: vértebras, costelas, diafragma e a bolsa de ar que empurra"""
    k = .5 + .5 * math.sin(t * 3); g.o('sk2', (-14, -52, 28, 10, -46, 30), (-12, -46, 32, -8, 10, 30), (-8, 10, 30, 0, 52, 32)); g.o((196, 92, 96), (-12, -40, 24, 0, 46, 24), borda=False); [g.b(-44 + 5 * math.sin(i * .5), -70 + i * 15, 18, 12, 'par1') for i in range(9)]; [g.l('par1', 4, (-28, -56 + i * 13), (4, -62 + i * 13), (24, -48 + i * 12), ink=2) for i in range(4)]; g.o('ceu2', (4, 14, 17 + 3 * k, 4, 34, 18 + 3 * k)); g.l('verm', 5, (-22, -4), (2, -12 + 3 * k), (28, -4), ink=2); [g.l('ouro2', 3, (4 + (24 + 4 * k) * math.cos(a), 24 + (24 + 4 * k) * math.sin(a)), (4 + (32 + 6 * k) * math.cos(a), 24 + (32 + 6 * k) * math.sin(a)), ink=2) for a in (math.pi, -.4, .5, 2.4)]
@obj('balao-remo', 130, 180, 'balao', False, 'squeak')
def _(g, t, u):
    k = .5 + .5 * ease(cl(u / .8)); y = -26 * cl(u / 2) + 3 * math.sin(t * 2); b = TRAJES.get('cacador', REMO); C.putc(g.i, P(armL=(1.5, 1.4, .1), armR=(1.5, 1.4, .1)), g.x, g.y + (56 + y) * g.s, 1.35 * g.s, build=b, shadow=False); g.o('verde', (0, 10 + y, 44 * k, 0, 14 + y, 44 * k)); m = np.hypot(xx - g.x, yy - g.y - (12 + y) * g.s) < 43 * k * g.s; q = ((xx - g.x) // 11 + (yy - g.y) // 11) % 2 == 0; g.i[m & q] = tm('verde', 1); g.f(-16 * k, -6 + y, 7 * k, tm('verde', 4)); g.b(-40 * k, 24 + y, 80 * k, 5, 'branco')
@obj('gosma', 1, 1, 'gosma', fixo=True, som='bounce')
def _(g, t, u): k = cl(u / .35); [(g.i is not None and organico(g.i, [(x0, y0, r, x0 + 1, y0 + r * .6 + (t * 7 + j * 5) % 9, r * .55)], (244, 212, 48))) for j in range(13) for x0, y0, r in ((lerp(100, 34 + (j * 47) % 170, k), lerp(270, 214 + (j * 31) % 86, k), 4 + j % 4 * 2),)]
_MOON0 = P(legL=(.35, .05, .1), legR=(-.45, .05, .9), footR=.6, chest=(.2, .1, 0), armL=(-.4, .15, .5), armR=(.5, .15, .5), head=(.2, 0, 0)); _MOON1 = P(legL=(-.45, .05, .9), legR=(.35, .05, .1), footL=.6, chest=(.2, -.1, 0), armL=(.5, .15, .5), armR=(-.4, .15, .5), head=(.2, 0, 0))
_pose_base = pose_
def pose_(n, t, u): return C.keyp([(0, _MOON0), (.5, _MOON1), (1., _MOON0)], (t * 1.3) % 1) if n == 'moon' else _pose_base(n, t, u)
@obj('cama', 190, 88, 'cama')
def _(g, t, u): cama(g.i, g.x - 95, g.y, t)
@obj('colcha', 190, 88)
def _(g, t, u): colcha(g.i, g.x - 95, g.y, t)
@obj('tronco', 170, 24, som='squeak')
def _(g, t, u):
    """nariz de madeira gigante saindo da cara, com veios e um raminho na ponta"""
    n = 170 * eout(cl(u / .8)); g.o((214, 156, 100), (-85, 0, 9, -85 + n, -2, 7)); [g.l((168, 108, 62), 1, (-80 + k * 17, -3 + k % 3 * 3), (-70 + k * 17, -3 + k % 3 * 3)) for k in range(int(n / 17.1))]; n > 150 and (g.l((168, 108, 62), 2, (62, -6), (68, -20)), g.e(74, -23, 7, 4, 'verde'))
@obj('estatua', 80, 190, 'estatua', som='stamp')
def _(g, t, u, mat='ouro'):
    """o rei virando ouro (ou chocolate, mat='choco') da cabeça aos pés"""
    base = g.i.copy(); C.putc(g.i, pose_('tocaf', 2., 9.), g.x, g.y, 1.45 * g.s, build=TRAJES['rei'], shadow=False); m = np.any(g.i != base, 2); k = cl((u - .2) / .8); w = m & (yy < g.y - 200 + 210 * k); L = g.i[..., :3].mean(2); T = np.array([(44, 24, 18), (84, 48, 32), (120, 70, 44), (156, 98, 62), (206, 150, 108)] if mat == 'choco' else [(120, 72, 24), (196, 132, 36), (240, 188, 56), (255, 224, 110), (255, 246, 190)]); g.i[w] = T[np.clip((L[w] / 46).astype(int), 0, 4)]
@obj('tampa-chao', 1, 1, fixo=True)
def _(g, t, u, cen_='campo'):
    """redesenha o chão por cima: quem está atrás parece enterrado"""
    b = CENARIOS[cen_](); m = yy >= 338; g.i[m] = b[m]; [g.f(80 + (k * 23) % 78, 338 - 3 * (k % 3), 3 + k % 3, 'terra' if 'terra' in K else 'mad') for k in range(9)]
