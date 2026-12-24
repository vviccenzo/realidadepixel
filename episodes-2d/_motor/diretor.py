"""DIRETOR: o episódio se monta a partir do roteiro.

Um arquivo só, roteiro.txt, na pasta do episódio:

  arquivo: one-piece-mar-gelo-narrado
  titulo: CONGELAR O MAR / ONE PIECE
  grafia: UAN=ONE; PÍCE=PIECE              (como a voz lê = como aparece na legenda)
  traje vilao: preto2=azul, preto=branco; capa('azul'); botas('breu')
  mundo: mar, polo, lab                    (cenários do episódio, em rodízio quando a frase não pede um)
  cena calor: O CALOR                      (nome do capítulo no selo)
  # gancho
  [@mar; vilao:toca; gelo] Em Uan Píce, um vilão encosta no mar... [+ "GELO!"] e o mar inteiro vira gelo!

Marca [..] = novo quadro naquela palavra; [+ ..] = entra mais uma coisa no quadro atual. Dentro, separado por ';':
  @cenario            nome em CENARIOS
  ator:pose           remo ou um traje; pose em POSES; opcional >x (lugar), a>b (anda de a até b), *1.3 (tamanho)
  objeto(arg, ..)     nome em CATALOGO; opcional >x,y  a>b  *tam
  "TEXTO":cor         painel (acha lugar sozinho)
  t"TÍTULO"           troca o título de cima ('*' no fim = cor de destaque)
  ok xis              selo de certo / errado no último objeto
  !                   treme + som forte       ~humor   cara do Watt (ok, wow, squint)      $som
Frase sem marca: o diretor decide (cenário, objeto, pose e número saem das palavras; ver LEXICO e CATALOGO).
O resto é sempre automático: distribuição na tela, tamanho, entrada, sombra, sons, ponteiro e pulos do Watt, selo, placar e loop.

  python3 _motor/fabrica.py plano PASTA    mostra o que o diretor decidiu, frase por frase
"""
import json, math, os, re, sys, unicodedata
_LER = lambda p: open(p, encoding='utf-8').read()
def le_roteiro(tx):
    """-> (cabeçalho, [(cena, cor, [('txt', palavra) | ('marca', conteudo)])])"""
    cab, cenas = {'traje': {}, 'cena': {}}, []
    for ln in tx.splitlines():
        ln = ln.rstrip()
        if not ln.strip() or ln.startswith('//'): continue
        if ln.startswith('# '): p = ln[2:].split(); cenas.append((p[0], p[1] if len(p) > 1 else None, [])); continue
        if not cenas:
            k, v = [q.strip() for q in ln.split(':', 1)]; a, _, b = k.partition(' ')
            if b: cab.setdefault(a, {})[b] = v
            else: cab[a] = v
            continue
        for m in re.finditer(r'\[([^\]]*)\]|([^\s\[]+)', ln): cenas[-1][2].append(('marca', m[1].strip()) if m[1] is not None else ('txt', m[2]))
    return cab, cenas
def fala(tx):
    """só o que a voz lê, no formato de voz/roteiro.txt"""
    _, c = le_roteiro(tx); return '\n'.join(f'# {n}\n' + ' '.join(x for k, x in it if k == 'txt') for n, _, it in c) + '\n'
def liso(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn' and (c.isalnum() or c in '-%'))
def _partes(s, sep=';'):
    out, n, asp, b = [], 0, False, ''
    for c in s:
        if c == '"': asp = not asp
        if not asp: n += c in '('; n -= c in ')'
        if c == sep and not asp and n == 0: out.append(b.strip()); b = ''
        else: b += c
    return [q for q in out + [b.strip()] if q]

if __name__ != '__main__' and os.path.exists('words.json'):
    from roda import *
    import catalogo as CT, catalogo2, catalogo3, catalogo4, catalogo5, catalogo6, catalogo7
    CORES = ['#ffd840', '#5cd0ff', '#58d070', '#ff8a4a', '#ff7098', '#a8c0ff', '#ffd34d', '#ffd840']
    VERED = [('impossivel', 'IMPOSSÍVEL', .05), ('em parte', 'EM PARTE', .5), ('ja existe', 'JÁ EXISTE', .95), ('possivel', 'POSSÍVEL', .85), ('da sim', 'DÁ SIM', .85)]
    PASSOS = [84, 132, 176, 204, 60, 40]
    class Item:
        """uma coisa em cena: tipo ator|obj|painel|selo"""
        def __init__(s, tipo, nome, t0, arg=(), op=None): s.tipo, s.nome, s.t0, s.arg, s.op = tipo, nome, t0, arg, op or {}; s.x = s.y = None; s.s = 1.; s.solto = False
    class Quadro:
        def __init__(s, t0, fundo): s.t0, s.fundo, s.it, s.trem, s.humor, s.t1, s.auto, s.fala = t0, fundo, [], [], [], None, False, ''
    def _op(tx):
        """'nome(args):pose>10>90*1.2' -> partes"""
        m = re.match(r'^([\w-]+)(?:\((.*)\))?(?::([\w-]+))?((?:>-?[\d.]+(?:,-?[\d.]+)?)*)(?:\*([\d.]+))?$', tx)
        if not m: raise SystemExit(f'MARCA QUE NÃO ENTENDI: {tx}')
        g = [tuple(float(v) for v in q.split(',')) for q in m[4].split('>')[1:]]; a = []
        for q in _partes(m[2], ',') if m[2] else []:
            q = q.strip()
            try: a.append(float(q) if '.' in q and q.replace('.', '').replace('-', '').isdigit() else int(q))
            except ValueError: a.append(q.strip('"'))
        return m[1], tuple(a), m[3], g, float(m[5]) if m[5] else None
    class Diretor:
        def __init__(d, tx):
            d.cab, d.cenas = le_roteiro(tx); d.W = json.load(open('words.json', encoding='utf-8')); d.i = 0; d.Q = []; d.lab = []; d.sons = []; d.pulos = []; d.mundo = [m.strip() for m in d.cab.get('mundo', 'cidade, quarto, lab').split(',')]; d.k = 0
            n = sum(k == 'txt' for _, _, it in d.cenas for k, _ in it)
            if n != len(d.W): raise SystemExit(f'O ROTEIRO TEM {n} PALAVRAS E A VOZ TEM {len(d.W)}: rode "fabrica.py voz" de novo')
            for nome, v in d.cab['traje'].items():
                p = _partes(v); tr = {a.strip(): b.strip() for a, b in (q.split('=') for q in p[0].split(','))} if p and '=' in p[0].split('(')[0] else {}
                CT.TRAJES[nome] = traje(nome, tr, *[eval(q, dict(globals())) for q in p[1 if tr else 0:]])
            for j, (cn, cor, it) in enumerate(d.cenas): d.cena(cn, cor or CORES[j % len(CORES)], it, j)
            for a, b in zip(d.Q, d.Q[1:]): a.t1 = b.t0
            d.Q[-1].t1 = D; [d.arruma(q) for q in d.Q]
        # ---------- leitura de uma cena ----------
        def cena(d, cn, cor, it, j):
            _ACC_[cn] = cor; ini = S[cn]; frases, at = [], []
            for k, v in it:
                if k == 'txt': at.append((v, d.W[d.i]['t0'])); d.i += 1
                else: at.append((None, v))
                if k == 'txt' and re.search(r'[.!?…]$', v): frases.append(at); at = []
            at and frases.append(at); q = None; prim = True
            if cn not in ('gancho', 'loop', 'placar'): d.sons.append((ini, 'seal', 0, False))
            for f in frases:
                txt = ' '.join(w for w, _ in f if w); L = [i for i, (w, _) in enumerate(f) if w is None]; t_ = lambda i: next((x[1] for x in f[i:] if x[0]), None)
                novas = [i for i in L if not f[i][1].startswith('+')]; ta = t_(0) - .1 if t_(0) else ini
                if prim: ta = ini
                if not novas and cn == 'placar' and prim: q = d.novo(ini, d.mundo[0], txt); q.it.append(Item('ator', d.cab.get('heroi', 'remo'), ini, (), dict(pose='olha'))); d.placar(q, f, txt)
                elif not (L and L[0] in novas and not any(w for w, _ in f[:L[0]])):
                    if not q or q.auto or cn == 'placar' and prim: q = d.auto(q, ta, f, txt, cn, prim)      # quadro dirigido à mão continua valendo
                for i in L:
                    tm = ta if not any(w for w, _ in f[:i]) else t_(i) - .1; m = f[i][1]; mais = m.startswith('+')
                    if not mais: q = d.novo(tm, None, txt)
                    d.marca(q, tm, m.lstrip('+ '), cn)
                if cn == 'placar' and not any(x.nome == 'VEREDITO' for z in d.Q if z.t0 >= ini - .01 for x in z.it): d.placar(q, f, txt)
                d.sempre(q, f, txt, cn); prim = False
        def novo(d, t, fundo, txt=''):
            ant = d.Q[-1].fundo if d.Q else d.mundo[0]; q = Quadro(t, fundo or ant); q.fala = txt; d.Q.append(q); return q
        def marca(d, q, t, m, cn):
            for p in _partes(m):
                if p.startswith('@'): q.fundo = p[1:]; CT.fundo_ok(p[1:])
                elif p.startswith('t"'): d.lab.append((t, p[2:-1].rstrip('*'), 'acc' if p.endswith('*"') else 'white', cn))
                elif p.startswith('"'): m2 = re.match(r'"([^"]*)"(?::(\w+))?(?:\*(\d))?', p); q.it.append(Item('painel', m2[1].rstrip('*'), t, (), dict(cor=m2[2], sc=int(m2[3] or 0)))); d.sons.append((t, 'stamp' if any(c.isdigit() for c in m2[1]) else 'bounce', 0, False))
                elif p == '!': q.trem.append(t); d.sons.append((t, 'avalanche', 0, True)); d.pulos.append(t)
                elif p[0] == '~': q.humor.append((t, p[1:]))
                elif p[0] == '$': d.sons.append((t, p[1:], 0, False))
                elif p in ('ok', 'xis'): q.it.append(Item('selo', p, t, (), dict(alvo=next((x for x in reversed(q.it) if x.tipo in ('obj', 'ator')), None)))); d.sons.append((t, 'holo' if p == 'ok' else 'fail', 0, False))
                else:
                    n, a, pose, g, tam = _op(p); at = n in CT.TRAJES
                    if not at and n not in CT.CAT: raise SystemExit(f'NÃO TENHO "{n}" NO CATÁLOGO')
                    q.it.append(Item('ator' if at else 'obj', n, t, a, dict(pose=pose or 'parado', lug=g, tam=tam)))
                    s_ = 'step' if at and pose in ('anda', 'corre') else None if at else CT.CAT[n].som
                    s_ and d.sons.append((t, s_, 0, False))
        # ---------- decisões automáticas ----------
        def numero(d, f):
            """primeiro número da frase, já em algarismos e com unidade -> (texto, instante)"""
            ws = [dict(w=w, t0=t, t1=t) for w, t in f if w]
            for x in N.numerar(ws) if hasattr(N, 'numerar') else __import__('padrao2').numerar(ws):
                if any(c.isdigit() for c in x['w']) and x['w'].strip('.,?:!;…') not in ('1', '2'): return x['w'].strip('.,?:!;…').upper(), x['t0'] - .1
        def auto(d, q, t, f, txt, cn, prim):
            """monta um quadro a partir das palavras"""
            pl = [liso(w) for w, _ in f if w]; ts = [x for w, x in f if w]; fun = next((c for p in pl for c, ks in CT.LEX_FUNDO.items() if p in ks), None); d.k += 1; n = d.novo(t, fun or d.mundo[(d.k // 2) % len(d.mundo)], txt); n.auto = True; objs = []
            for p, tt in zip(pl, ts):
                o = CT.POR_PALAVRA.get(p) or CT.POR_PALAVRA.get(p[:-1] if p.endswith('s') else p)
                if o and o not in [z[0] for z in objs]: objs.append((o, tt))
            pose = next((c for p in pl for c, ks in CT.LEX_POSE.items() if p in ks), None); gente = pose or any(p in ('remo', 'voce', 'gente', 'pessoa', 'ele', 'alguem') for p in pl)
            for i, (o, tt) in enumerate(objs[:2]): n.it.append(Item('obj', o, t if i == 0 else tt - .1, CT.CAT[o].arg, {})); CT.CAT[o].som and d.sons.append((n.it[-1].t0, CT.CAT[o].som, 0, False))
            if gente or not objs: n.it.insert(0, Item('ator', d.cab.get('heroi', 'remo') if d.cab.get('heroi') in CT.TRAJES else 'remo', t, (), dict(pose=pose or ('aponta' if objs else 'olha'))))
            x = d.numero(f)
            if x: n.it.append(Item('painel', x[0], x[1], (), dict(cor=None, sc=0))); d.sons.append((x[1], 'stamp', 0, False))
            return n
        def sempre(d, q, f, txt, cn):
            """o que vale para toda frase: apresentações, exclamações, humor"""
            for w, t in f:
                if not w: continue
                p = liso(w)
                if p == 'uot' and cn == 'gancho': d.pulos.append(t - .1); d.sons.append((t, 'laugh', .4, False)); d.lab.append((t - .1, 'MEDIDOR: WATT', 'acc', cn))
                if p == 'remo' and cn == 'gancho': d.lab.append((t - .1, 'COBAIA: REMO', 'white', cn))
                if p == 'comenta': d.pulos.append(t - .1); d.sons.append((t, 'laugh', .3, False))
            t0 = next(t for w, t in f if w); q and q.humor.append((t0 - .1, 'wow' if txt.rstrip().endswith('!') else 'squint' if re.search(r'\b(não|nunca|nada|ninguém|sem|pior)\b', txt.lower()) else 'ok'))
        def placar(d, q, f, txt):
            z = ' '.join(liso(w) for w, _ in f if w)
            for k, selo, ag in VERED:
                if k in z: p = next(t for w, t in f if w and liso(w) == k.split()[-1]) - .1; q.it.append(Item('painel', 'VEREDITO', p, (selo,), {})); d.agulha = (p, ag); d.pulos.append(p); q.trem.append(p); d.sons.append((p, 'stamp', 0, True)); d.vered = (selo, p); return
        # ---------- lugar e tamanho de cada coisa ----------
        def arruma(d, q):
            P_ = [x for x in q.it if x.tipo == 'painel' and x.nome != 'VEREDITO']; V = any(x.nome == 'VEREDITO' for x in q.it); L = [x for x in q.it if x.tipo in ('ator', 'obj')]; y = 162 + (26 if V else 0); linhas = []
            for x in P_:                                        # painéis: de cima para baixo, dois por linha se couberem
                sc = x.op.get('sc') or (3 if len(x.nome) <= 7 and len(P_) == 1 else 2); sc = next((k for k in range(sc, 0, -1) if tw(x.nome, k) + 10 <= 206), 1); x.s = sc; w = tw(x.nome, sc) + 10
                if linhas and linhas[-1][1] + w + 6 <= 206 and linhas[-1][2] == sc: linhas[-1][0].append(x); linhas[-1][1] += w + 6
                else: linhas.append([[x], w, sc])
            for l, w, sc in linhas:
                a = 118 - w / 2
                for x in l: ww = tw(x.nome, sc) + 10; x.x = a + ww / 2; x.y = y; a += ww + 6
                y += 7 * sc + 14
            topo = y - 6 if linhas or V else 148; livre = GROUND - topo; F = []
            for x in L:
                c = CT.dims(x); x.c = c
                if c.fixo: x.x, x.y, x.s = 135, GROUND, 1.; continue      # peça que já sabe o próprio lugar (raios, gelo, chuva)
                F.append(x)
            if any(x.nome == 'pier' for x in L):                # em cima da água, só fica de pé quem está no píer
                for x in F:
                    if x.tipo == 'ator' and x.c.chao and not x.op.get('lug'): x.op['lug'] = [(56., 300.)]; x.op['tam'] = min(x.op.get('tam') or 1.3, 1.3)
            n = len(F); soltos = [x for x in F if not x.op.get('lug')]
            for x in F:
                t_ = x.op.get('tam'); base = (1.42 if n == 1 else 1.26 if n == 2 else 1.1) if x.tipo == 'ator' else 1.25 if n == 1 else 1.; x.s = t_ if t_ and x.tipo == 'ator' else base * (t_ or 1.)
                if not t_ or x.tipo == 'obj': x.s = min(x.s, livre / x.c.h, 206 / x.c.w)
            tot = sum(x.c.w * x.s for x in soltos)
            if tot > 208:
                k = 208 / tot; ob = [x for x in soltos if x.tipo == 'obj']; 
                for x in ob or soltos: x.s *= max(.62, k)
                tot = sum(x.c.w * x.s for x in soltos)
            gap = (212 - tot) / (len(soltos) + 1) if soltos else 0; a = 10 + gap
            for x in soltos: w = x.c.w * x.s; x.x = [min(max(a + w / 2, 10 + min(w, 206) / 2), 224 - min(w, 206) / 2)] * 2; a += w + gap
            for x in F:
                g = x.op.get('lug') or []
                if g: x.x = [g[0][0], g[-1][0]]; x.y = [g[0][1], g[-1][1]] if len(g[0]) > 1 and len(g[-1]) > 1 else None
                if not x.y: yy_ = GROUND if x.c.chao else max(topo + x.c.h * x.s / 2 + 2, 254); x.y = [yy_, yy_]
            for x in F:                                         # nada passa por cima do Watt (canto x >= 232, y 136-166)
                if x.tipo != 'obj' and x.c.chao: continue
                for i in range(len(x.x)):
                    fo = 1 if x.tipo == 'obj' else 1.22; w, h = x.c.w * x.s / 2 * fo, x.c.h * x.s * fo; tp = x.y[i] - (h if x.c.chao else h / 2)
                    if x.x[i] + w <= 229 or tp >= 169: continue
                    if x.x[0] == x.x[-1] and 229 - 2 * w >= 4: x.x = [229 - w] * len(x.x)
                    elif not x.c.chao and 170 + h <= GROUND + 8: x.y[i] = 170 + h / 2
                    else: x.s *= min(1, (GROUND - 170) / h); x.y[i] = x.y[i] if x.c.chao else (170 + GROUND) / 2
        # ---------- desenho ----------
        def quadro_em(d, t): r = [q for q in d.Q if q.t0 <= t + 1e-6]; return r[-1] if r else d.Q[0]
        def desenha(d, s, t, q=None, ab=False):
            q = q or d.quadro_em(t); s.fundo(q.fundo); s.humor = ([h for a, h in q.humor if a <= t] or [q.humor[0][1] if q.humor else 'ok'])[-1]; hot = None
            for x in [z for z in q.it if z.tipo in ('ator', 'obj')]: s.img is not None and (ab and x.t0 <= q.t0 + .05 or not ab and x.t0 <= t) and d.peca(s, x, t, q, ab)
            for x in q.it:
                if x.t0 > t and not ab or ab and x.t0 > q.t0 + .05: continue
                if x.tipo == 'painel' and x.nome == 'VEREDITO':
                    p = x.t0; hot = p < t < p + .7; s.d(C.carimbo, x.arg[0], 122, 232 if hot else lerp(232, 168, desde(t, p + .7, .3)), 2); s.tremer = 3 if t < p + .2 else s.tremer; hot and s.zoom(122, 232)
                elif x.tipo == 'painel': k = cl((t - x.t0) / .16) if not ab else 1; s.painel(x.nome, x.x, x.y + (6 if k < .4 else -3 if k < .9 else 0), x.op.get('cor') or (None if len([z for z in q.it if z.tipo == 'painel']) < 3 else 'white'), sc=x.s)
                elif x.tipo == 'selo':
                    a = x.op['alvo']
                    if a is None or a.x is None: X, Y = 118, 250
                    elif a.c.fixo: X, Y = 118, 240
                    else: X = a.x[-1] + min(a.c.w * a.s * .5, 30); Y = a.y[-1] - (16 if a.c.chao else -a.c.h * a.s * .4)
                    X = min(X, 206); s.d(C.ok, X, Y) if x.nome == 'ok' else s.d(C.xis, X, Y, 11)
            if any(a < t < a + .32 for a in q.trem): s.tremer = 3
        def peca(d, s, x, t, q, ab):
            u = max(0., t - x.t0) if not ab else t % 60 + 2.; dur = max(.6, min(q.t1 - x.t0, 6.)); k = cl(u / dur) if x.x is None or isinstance(x.x, (int, float)) or x.x[0] == x.x[-1] else ease(cl(u / dur)); X, Y = (x.x, x.y) if x.c.fixo else (lerp(x.x[0], x.x[-1], k), lerp(x.y[0], x.y[-1], k)); anda = not x.c.fixo and abs(x.x[0] - x.x[-1]) > 4; entra = 1. if ab or x.c.fixo or (anda) or u > .3 else CT.mola(u / .3)
            if entra > 1 and X + x.c.w * x.s * entra / 2 > 222: entra = 1.      # a mola não passa por cima do Watt
            if x.tipo == 'ator': CT.ator(s, x, X, Y, t, u, entra, x.s)
            else:
                b = 0 if x.c.chao or x.c.fixo else 1.6 * math.sin(t * 2.4 + x.t0); s.d(x.c.f, X, Y + b, t, u, x.s * entra, *(x.arg or x.c.arg))
        # ---------- saída ----------
        def liga(d):
            o = [c[0] for c in d.cenas]
            for cn in o:
                def f(s, t, w, cn=cn): d.desenha(s, t)
                cena(cn, _ACC_[cn])(f)
            abertura(lambda s, t: d.desenha(s, t, d.Q[0], True)); [CT.garante(q.fundo) for q in d.Q]; tit = [z.strip() for z in d.cab['titulo'].split('/')]; nomes = d.cab['cena']; k = 0; selos = []; rot = []
            for cn in o:
                if cn not in ('gancho', 'placar', 'loop'): k += 1; selos.append(f'{cn}={k} {nomes.get(cn, cn.upper())}')
            LAB = [(0., tit[0], tit[1] if len(tit) > 1 else None, 'white')]; pads = {'placar': 'VEREDITO', 'loop': 'TESTE REAL'}
            for cn in o[1:]: ini = S[cn] + (N.SEAL_DUR if cn not in ('placar', 'loop') else 0); m = [l for l in d.lab if l[3] == cn and l[0] <= S[cn] + .3]; LAB.append((ini, m[0][1] if m else pads.get(cn, nomes.get(cn, cn.upper())), None, m[0][2] if m else 'white'))
            LAB += [(a, tx, None, c) for a, tx, c, cn in d.lab if a > S[cn] + .3 and not (cn not in ('gancho', 'placar', 'loop') and a < S[cn] + N.SEAL_DUR + .1)]; z = o[-1]; r = [i for i, w in enumerate(d.W) if liso(w['w']) == 'voce' and w['t0'] > S[z]]; r and LAB.append((d.W[r[0]]['t0'] - .2, 'E VOCÊ?', None, 'white')); LAB.sort(key=lambda l: l[0]); ag = getattr(d, 'agulha', (S.get('placar', 1), .5)); alvo = ag[1]; g = [S[c] for c in o[1:] if c not in ('placar', 'loop')]; ag_ = [(0, .5)] + [(t + .5, cl(.5 + (alvo - .5) * .5 * (i + 1) / len(g) + (.22 if i % 2 else -.12))) for i, t in enumerate(g)] + [ag]
            pronto(selos, LAB, ag_, d.pulos); linhas = {}
            for t, e, pan, big in sorted(d.sons): c = C.cena_em(t); (not linhas.get(c) or all(abs(t - a) > .22 for a, *_ in linhas[c])) and linhas.setdefault(c, []).append((t, e, pan, big))
            tx = ('silencio ' + next(w['w'] for w in d.W if abs(w['t0'] - .1 - ag[0]) < .02).strip('.,!?…:') + '\n' if hasattr(d, 'agulha') else '') + '\n'.join(f'{c} | ' + '; '.join(f'={t:.2f} {e}' + (f' {pan}' if pan else '') + (' !' if big else '') for t, e, pan, big in v) for c, v in linhas.items())
            open(f'som.{os.getpid()}', 'w', encoding='utf-8').write(tx + '\n'); os.replace(f'som.{os.getpid()}', 'som.txt'); return d
        def plano(d):
            for q in d.Q:
                f = lambda x: f'{x.nome}' + (f'({", ".join(map(str, x.arg))})' if x.arg else '') + (f':{x.op["pose"]}' if x.tipo == 'ator' else '') + (f' >{x.x[0]:.0f} *{x.s:.2f}' if isinstance(x.x, list) else '') + (f' +{x.t0 - q.t0:.1f}s' if x.t0 > q.t0 + .05 else ''); print(f'{q.t0:6.2f} {"auto " if q.auto else "     "}@{q.fundo:<10} {"; ".join(map(f, q.it))}\n             "{q.fala[:110]}"')
    _ACC_ = {}
    def dirige():
        """a única linha que o cena.py do episódio precisa"""
        d = Diretor(_LER('roteiro.txt'))
        if 'plano' in sys.argv: d.liga().plano(); raise SystemExit(0)
        return d.liga()
