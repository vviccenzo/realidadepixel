"""Monta a central que junta os dois canais:  python3 tools/canais/central.py ACERVO/ SAIDA/
ACERVO/ tem vivo2/ (cópia do acervo no ar), onda1..onda7/ e jogos/. SAIDA/ recebe index.html, itens.json, temas.json e capas-*.json (capas em webp, por pasta)."""
import base64, io, json, os, re, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); B, S = sys.argv[1:3]; os.makedirs(S, exist_ok=True)
ler = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8')); canais = ler(A, 'canais.json'); LINK = ler(A, 'links.json'); I = []; C = {}
def capa(pasta, i, uri):
    q = io.BytesIO(); Image.open(io.BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGB').resize((270, 480), Image.NEAREST).save(q, 'WEBP', quality=72); C.setdefault(pasta, {})[i] = 'data:image/webp;base64,' + base64.b64encode(q.getvalue()).decode(); return pasta
def junta(canal, col, pasta, link, filtro=lambda v: True):
    c = ler(B, pasta, 'capas.json')
    for v in ler(B, pasta, 'videos.json'):
        if filtro(v): I.append(dict(c=canal, col=col, id=v['id'], t=v['titulo'], p=v['pergunta'], s=v['seg'], k=capa(pasta, v['id'], c[v['id']]) if v['id'] in c else '', u=f"{LINK[link]}#{v['id']}", g=v['tags'], v=1 if v.get('video') or v.get('pub') else 0))
junta('jogos', 'Prévias e roteiros', 'jogos', 'jogos'); junta('ficcao', 'Primeiros vídeos', 'vivo2', 'acervo', lambda v: v['grupo'] != 'antes')
for n in range(1, 8): junta('ficcao', f'Onda {n}', f'onda{n}', f'onda{n}')
junta('ficcao', 'Versões anteriores', 'vivo2', 'acervo', lambda v: v['grupo'] == 'antes')
T = [dict(n=t['n'], t=t['t'], o=t['o'], m=t['m'], g=t['g']) for t in ler(B, 'jogos', 'temas.json')]
W = lambda n, L: open(os.path.join(S, n), 'w', encoding='utf-8').write('[' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in L) + ']'); W('itens.json', I); W('temas.json', T)
for k, v in C.items(): json.dump(v, open(os.path.join(S, f'capas-{k}.json'), 'w'), indent=0)
J = canais['jogos']; h = open(os.path.join(A, 'central.html'), encoding='utf-8').read(); q = lambda c, v=None: sum(x['c'] == c and (v is None or x['v'] == v) for x in I)
for a, b in {'{JOGOS}': J['nome'] or J['provisorio'], '{NOTA}': '' if J['nome'] else 'O nome ainda está em aberto.', '{NF}': sum(x['c'] == 'ficcao' and x['col'] != 'Versões anteriores' for x in I), '{NJ}': q('jogos', 1), '{RJ}': q('jogos', 0), '{TJ}': len(T), '{LA}': LINK['acervo'], '{LJ}': LINK['jogos'], '{LP}': LINK['plano'], '{LC}': LINK['como'], '{LE}': LINK['esbocos']}.items(): h = h.replace(a, str(b))
open(os.path.join(S, 'index.html'), 'w', encoding='utf-8').write(h); print(len(I), 'itens', len(T), 'temas', {k: len(v) for k, v in C.items()})
