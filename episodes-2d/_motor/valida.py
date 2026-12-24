"""valida sem renderizar: python3 _motor/valida.py PASTA...  (cenário, objeto, argumentos e pose de cada marca do roteiro; não precisa da voz)"""
import os, re, sys, traceback
eps = sys.argv[1:]; M = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(M); sys.path.insert(0, M); os.chdir(os.path.join(B, 'mar-gelo')); sys.argv = ['v']
from diretor import *; from diretor import _LER, _op, _partes, le_roteiro; import catalogo as CT; from trajes import *
im0 = np.zeros((AH, AW, 3), np.uint8)
for e in eps:
    tx = _LER(os.path.join(B, e, 'roteiro.txt')); erros = []
    for nome, v in le_roteiro(tx)[0]['traje'].items():
        try:
            q = _partes(v); tr = {a.strip(): b.strip() for a, b in (k.split('=') for k in q[0].split(','))} if q and '=' in q[0].split('(')[0] else {}; CT.TRAJES[nome] = traje(nome, tr, *[eval(k, dict(globals())) for k in q[1 if tr else 0:]])
            C.putc(im0.copy(), CT.pose_('parado', 1., 1.), 118, 330, 1.3, build=CT.TRAJES[nome])
        except BaseException as x: erros.append(('traje ' + nome, repr(x)[:140]))
    for m in re.findall(r'^cena \w+: (.*)$', tx, re.M): len(m) > 14 and erros.append(('título de capítulo grande', m))
    for bloco in re.findall(r'\[\+? ?([^\]]*)\]', tx):
        for p in _partes(bloco):
            p = p.strip()
            if p.startswith('@'):
                try: CT.fundo_ok(p[1:])
                except BaseException as x: erros.append((p, str(x)[:60]))
                continue
            if p[:1] in '!~$"' or p in ('ok', 'xis') or p.startswith('t"'): continue
            if re.match(r'\w+:\w', p):
                q = re.match(r'(\w+):(\w+)', p)[2]
                try: CT.pose_(q, 1., 1.)
                except BaseException as x: erros.append((p, 'pose ' + str(x)[:60]))
                continue
            try:
                n, a, _, _, _ = _op(p); c = CT.CAT[n]
                for u in (0., .5, 2.5): c.f(im0.copy(), 118, 300, 2.2, u, 1., *(a or c.arg))
            except BaseException as x: erros.append((p, repr(x)[:140]))
    print(e, 'ok' if not erros else '\n   ' + '\n   '.join(map(str, erros)))
