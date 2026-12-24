"""Quadro comum: o episódio só escreve rótulos, fundos e uma função por cena.

  from roda import *
  cores(meu='#aabbcc')                      # cores extras do episódio (C.material / C.variante também)
  FUNDOS.update(lago=lambda: mar_bg(...))    # feitos uma vez
  @cena('gancho', '#4ce0cc')                 # cor de destaque da cena
  def _(s, t, w): ...                        # s = Cena; t = segundos; w('palavra', k) = quando ela é falada (0,1 s antes)
  @abertura                                  # quadro do começo: repetido no fim para emendar o loop
  def _(s, t): ...
  roda(selos='lagarto=1 O LAGARTO; ...', rotulos='gancho | 0 TÍTULO / SUBTÍTULO ; Tem OUTRO *', agulha='gancho .5; placar .1', pulos='gancho Tem; ...')
"""
from objetos import *
from pecas import *
from heroi import *
from trajes import *
import comum as C, novo as N, epsm as _E, sys, re
_LONGE = [None]
def _espia(nome, mod):
    f = getattr(mod, nome)
    def g(im, *a, **k): r = f(im, *a, **k); _LONGE[0] = (im, im.copy()); return r
    setattr(mod, nome, g)
[_espia(n, R_) for n in ('ceu', 'nuvem', 'cadeia')]
CAMADAS = {}                    # cenário -> (camada distante, máscara do que está perto)
def _camadas(k, f):
    """desenha o cenário e separa céu/montanha (longe) de prédio/árvore/chão (perto), para o cenário andar com o personagem"""
    _LONGE[0] = None; im = f(); q = _LONGE[0]
    if q is not None: CAMADAS[k] = (q[1], (im != q[1]).any(-1))
    return im
DENTRO = {'quarto', 'sala', 'lab', 'ginasio', 'gin', 'dojo', 'hospital', 'papel', 'oficina', 'estudio', 'sala-aula', 'banheiro', 'castelo', 'palco', 'piscina', 'disco'}
def rolar(base, k, px):
    """o cenário passa: longe a 12%, perto a 60%, chão a 100% e mais rápido quanto mais perto da câmera"""
    if k not in CAMADAS: im = base.copy(); im[GROUND:] = np.roll(base[GROUND:], -int(px), 1); return im
    lg, m = CAMADAS[k]; a, b = -int(px * .12), -int(px * .6); im = np.roll(lg, a, 1); im[:140] = base[:140]; n = np.roll(base, b, 1); mm = np.roll(m, b, 1); mm[:140] = False; mm[GROUND:] = False; im[mm] = n[mm]
    im[GROUND:] = np.roll(base[GROUND:], -int(px), 1); return im
def esteira(img, x, y, t, v=1.):
    """esteira de academia: em lugar fechado ele corre sem sair do lugar"""
    line(img, x + 40, y - 4, x + 54, y - 62, K['ink'], 6); line(img, x + 40, y - 4, x + 54, y - 62, K['aco'], 3); bloco(img, x + 42, y - 72, 24, 12, 'aco0'); rect(img, x + 45, y - 69, 18, 6, (90, 240, 150)); line(img, x + 34, y - 48, x + 54, y - 52, K['ink'], 5); bloco(img, x - 50, y - 7, 100, 11, 'aco0'); rect(img, x - 48, y - 7, 96, 4, K['ink']); [rect(img, x - 48 + (j * 12 - t * 130 * v) % 94, y - 6, 3, 2, K['aco2']) for j in range(8)]; [disc(img, x + a, y, 4, K['aco'], K['ink']) for a in (-44, 44)]
_MOV = [None]                   # movimento pedido pelas poses do quadro: ('corre', velocidade) ou ('cai', 1)
FUNDOS, _CENAS, _ACC, _VD = {}, {}, {}, {}; S = ST; _PX = {}
C.cores(OBJ)
def cores(**k): C.cores({**OBJ, **_PX, **k}); _PX.update(k)
def cena(nome, cor):
    def d(f): _CENAS[nome] = f; _ACC[nome] = cor; return f
    return d
_AB = [None]
def abertura(f): _AB[0] = f; return f
class Q(C.Cena):
    """um quadro: s.fundo('x'), s.d(função, ...) desenha e registra a caixa; atalhos remo/num/painel/seta"""
    def __init__(s, t, acc): super().__init__(); s.mov = None; s.preso = False; s.t = t; s.acc = acc; s.img = None; s.box = {}
    def fundo(s, k): s.base = FUNDOS[k]; s.k = k; d_ = k in DENTRO; s.img = rolar(s.base, k, s.mov[1] * s.t * 150) if s.mov and s.mov[0] == 'corre' and not d_ else s.base.copy(); _VD.get(k) and vida(s.img, _VD[k], s.t); return s.img
    def d(s, f, *a, **k):
        b = s.add(f(s.img, *a, **k))
        if b is not None and abs(b[3] - GROUND) < 5 and b[2] - b[0] < 200: y = int(b[3]); m = (((xx - (b[0] + b[2]) / 2 - 3) / ((b[2] - b[0]) * .54)) ** 2 + ((yy - y) / 6) ** 2 < 1) & (yy >= y); s.img[m] = (s.img[m] * .62).astype(np.uint8)      # sombra no chão
        return b
    def remo(s, x, pose=None, y=GROUND, sc=1.12, yaw=None, build=None, **k):
        build = build or REMO; m_ = _MOV[0]
        if s.mov and s.mov[0] == 'corre' and m_ and m_[0] == 'corre' and abs(y - GROUND) < 6:
            if s.k in DENTRO: x < 172 and s.mov[1] > .5 and (esteira(s.img, x, GROUND, s.t, s.mov[1]), None); y = y - 7 if x < 172 and s.mov[1] > .5 else y
            elif s.mov[1] > .5: [disc(s.img, x - 16 - 46 * q, GROUND - 3 - 12 * q + 3 * math.sin(j * 4), 2 + 5 * q * (1 - q) * 3, tuple(int(v) for v in np.clip(s.base[GROUND + 12, 40].astype(int) + 46, 0, 255))) for j in range(5) for q in ((s.t * 2.2 + j / 5) % 1,)]
        u = k.pop('u', s.t); p = pose if isinstance(pose, dict) else breathe(IDLE, s.t) if pose is None else pose_for(pose, u, s.t); J, b = C.putc(s.img, p, x, y, sc, yaw=yaw, build=build, **k); s.add(b); s.box['remo'] = b; return J
    def painel(s, tx, cx, y, col=None, sc=2):
        w_ = tw(tx, sc) + 10; x = int(min(max(cx - w_ / 2, 8), 222 - w_)); return s.add(panel(s.img, tx, x, y, s.acc if col in (None, 'acc') else (K[col] if isinstance(col, str) else col), sc))
    def zoom(s, x, y): s.pun = (x, y)
def desde(t, a, d=.4): return ease(cl((t - a) / d))
REMO = traje('remo', {}, cinto('couro_', 'ferro_'), gola('cinza_'), botas('breu', 'cinza_', .4), bolso('cinza_'))
def surge(t, a, d=.3): return eout(cl((t - a) / d))
def conta(t, a, v, d=1.): return v * eout(cl((t - a) / d))
def milhar(n): return f'{int(n):,}'.replace(',', '.')
def andar(t, v=1.): _MOV[0] = _MOV[0] or ('corre', .38 * v); return pose_for('walk', t * v, t)
_R1 = P(pel=(.2, -.12, .03), chest=(.3, .15, 0), head=(-.25, 0, 0), legL=(1.15, .04, .75), legR=(-.75, .04, 1.0), footR=.5, armL=(-.7, .15, 1.1), armR=(.9, .15, 1.3)); _R2 = P(pel=(.2, .12, -.03), chest=(.3, -.15, 0), head=(-.25, 0, 0), legR=(1.15, .04, .75), legL=(-.75, .04, 1.0), footL=.5, armR=(-.7, .15, 1.1), armL=(.9, .15, 1.3))
def correr(t, v=1.6, ninja=False):
    _MOV[0] = ('corre', v / 1.6)
    u = (t * v % .8); p = C.keyp([(0, _R1), (.4, _R2), (.8, _R1)], u); return dict(p, armL=(-1.25, .25, .1), armR=(-1.25, .25, .1), chest=(.5, 0, 0)) if ninja else p
P_ = P
QUEDA = P(armL=(2.4, .6, .3), armR=(2.2, .6, .3), legL=(.5, .3, .6), legR=(-.4, .3, .5))
def cair(t): _MOV[0] = _MOV[0] or ('cai', 1.); return dict(QUEDA, armL=(2.4 + .4 * math.sin(t * 20), .6, .3), armR=(2.2 - .4 * math.sin(t * 20), .6, .3))
FESTA = P(armL=(2.7, .35, .2), armR=(2.7, .35, .2), head=(-.2, 0, 0)); SEGURA = P(armL=(1.4, .1, .25), armR=(1.35, .1, .25), chest=(.05, 0, 0)); SOCO0 = P(armL=(.2, .3, 1.9), armR=(.6, .2, 1.8), chest=(-.1, -.3, 0), legL=(.3, .1, .4), legR=(-.3, .1, .3)); SOCO1 = P(armL=(1.55, .05, .02), armR=(.5, .3, 1.9), chest=(.2, .35, 0), legL=(.5, .1, .5), legR=(-.5, .1, .15)); DEITA = P(armL=(.1, .2, .1), armR=(.1, .2, .1)); SENTA = P(legL=(1.5, .12, 1.5), legR=(1.5, .12, 1.5), armL=(.7, .1, .6), armR=(.7, .1, .6))
def soco(u, t): return C.keyp([(0, SOCO0), (.25, SOCO0), (.36, SOCO1), (.7, SOCO1), (1., SOCO0)], u)
def nota(s, t, p, selo, build=None, x=74, cy=168, remo=True, pose=None, sc=1.12):
    """placar: carimbo grande que bate em p, treme, dá zoom e sobe"""
    hot = p < t < p + .7; s.humor = 'wow' if t > p else 'ok'
    if remo: s.remo(x, 'recoil' if p < t < p + 1.2 else pose, build=build, u=t - p, sc=sc)
    if t > p: s.d(C.carimbo, selo, 122, 232 if hot else lerp(232, cy, desde(t, p + .7, .3)), 2); s.tremer = 3 if t < p + .2 else 0; hot and s.zoom(122, 232)
    return t - p
def _parse(tx): return [(a.strip(), b.strip()) for a, b in (l.split('|', 1) for l in tx.strip().splitlines() if l.strip())]
def _w(p, cn, k=0):
    """tempo da palavra; nos testes, acusa palavra que só existe depois do fim da cena"""
    x = W(p, cn, k)
    if '--testa' in sys.argv or '--frames' in sys.argv:
        o = N.ORDEM; f = S[o[o.index(cn) + 1]] if cn != o[-1] else D
        if x is None or x > f: raise SystemExit(f'PALAVRA FORA DA CENA: {cn} / {p} #{k}')
    return x
def _q(cn, w):
    if w == '0': return S[cn]
    m = re.match(r'([^#+\-]+)(?:#(\d+))?([+-][\d.]+)?$', w); return _w(m[1], cn, int(m[2] or 0)) - .1 + float(m[3] or 0)
_PR = [None]
def pronto(selos, lab, agulha, pulos): _PR[0] = (selos, lab, agulha, pulos)
def roda(selos='', rotulos='', agulha='', pulos='', dir_=None):
    SE = {}; ordem = N.ORDEM; fim = lambda c: S[ordem[ordem.index(c) + 1]] if c != ordem[-1] else D - LOOPEND
    for p in [q for q in selos.split(';') if q.strip()]: a, b = p.split('=', 1); SE[S[a.strip()]] = b.strip()
    LAB = []
    for cn, r in _parse(rotulos):
        it = []
        for p in r.split(';'):
            w, tx = p.strip().split(' ', 1); acc = tx.endswith('*'); tx = tx.rstrip('* '); tt, _, sb = tx.partition('/'); it.append((_q(cn, w) + (N.SEAL_DUR if w == '0' and S[cn] in SE else 0), tt.strip(), sb.strip() or None, 'acc' if acc else 'white'))
        for i, (a, m, sb, c) in enumerate(it): LAB.append((a, it[i + 1][0] if i + 1 < len(it) else fim(cn), m, sb, c))
    if LAB: p = LAB[0]; LAB.append((D - LOOPEND, D + 1, p[2], p[3], p[4])); LAB[0] = (0,) + p[1:]
    ag = [(_q(*q.split()[:2]) if len(q.split()) > 2 else S[q.split()[0]], float(q.split()[-1])) for q in agulha.split(';') if q.strip()]; needle = N.needle_from(sorted([(0, .5)] + ag) if ag and ag[0][0] > 0 else sorted(ag) or [(0, .5)])
    N.WATT_T0 = 0.; N.WATT_JUMPS = [_q(q.split()[0], w) for q in pulos.split(';') if q.strip() for w in q.split()[1:]]
    if _PR[0]:                       # montado pelo diretor.py: tempos já resolvidos
        sl, lb, aq, pj = _PR[0]; SE = {S[a]: b for a, b in (q.split('=', 1) for q in sl)}; LAB = [(a, lb[i + 1][0] if i + 1 < len(lb) else D - LOOPEND, m, sb, c) for i, (a, m, sb, c) in enumerate(lb)]; p = LAB[0]; LAB.append((D - LOOPEND, D + 1, p[2], p[3], p[4])); needle = N.needle_from(sorted(aq)); N.WATT_JUMPS = sorted(pj)
    B = {k: _camadas(k, f) for k, f in list(FUNDOS.items())}; _VD.update({k: VIDA.get(id(v), ()) for k, v in B.items()}); FUNDOS.clear(); FUNDOS.update(B)
    def frame(t, check=None):
        ep.BOXES.clear(); cn = C.cena_em(t); fimv = t >= D - LOOPEND; ch = ordem[0] if fimv else cn; acc = hx(_ACC[ch]); ep.ACC = acc; s = Q(t, acc); ta = t - D if cn == ordem[-1] else t
        _MOV[0] = None; faz = lambda s: _AB[0](s, ta) if fimv else _CENAS[cn](s, t, lambda w, k=0, dt=-.1: _w(w, cn, k) + dt); s.t = ta if fimv else t; faz(s)
        if _MOV[0] and not s.preso:                     # alguém corre ou cai: refaz o quadro com o cenário reagindo
            m = _MOV[0]; ep.BOXES.clear(); s = Q(ta if fimv else t, acc); s.mov = m; faz(s)
            m[0] == 'cai' and [line(s.img, x, 330 - (s.t * 420 + j * 67) % 190, x, 330 - (s.t * 420 + j * 67) % 190 + 22, K['white'], 1) for j, x in enumerate(range(12, 230, 19)) if 142 < 330 - (s.t * 420 + j * 67) % 190 < 316]
        s.img[:140] = s.base[:140]; s.occ = [(max(0, o[0]), max(140, o[1]), min(AW, o[2]), min(348, o[3])) if o[3] > 348 or o[1] < 140 else o for o in s.occ if o]
        return C.fechar(s.img, s, t, ta, ch, _ACC, needle, SE, LAB, check)
    if sys.argv[0].endswith('cena.py'): N.checar_titulos(LAB); N.main(frame)
    return frame
