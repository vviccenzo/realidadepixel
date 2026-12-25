"""Monta a agenda e a página:  python3 publicacao/agenda.py ACERVO/ SAIDA/
Lê ACERVO/onda1..7/videos.json; grava SAIDA/{index.html,agenda.json,capas.json,kit/*}. Horários de Brasília.
SAIDA/kit/{contas,agenda-slug}.txt são escritos à mão (contas do usuário e id da página) e ficam fora do git."""
import base64, datetime as dt, io, json, os, sys
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); B, S = sys.argv[1:3]; os.makedirs(os.path.join(S, 'kit'), exist_ok=True)
INICIO, HORAS = dt.date(2027, 1, 5), ['12:00', '18:00']; L = []; C = {}
LINK = json.load(open(os.path.join(A, '..', 'tools', 'canais', 'links.json')))
for n in range(1, 8):
    c = json.load(open(os.path.join(B, f'onda{n}', 'capas.json')))
    for v in json.load(open(os.path.join(B, f'onda{n}', 'videos.json'), encoding='utf-8')):
        i = len(L); tags = list(dict.fromkeys(v['tags'].split())); per = v['pergunta'][0].upper() + v['pergunta'][1:]; tit = f"{v['titulo']}: {v['pergunta']}"
        L.append(dict(id=v['id'], canal='realidadepixel', data=str(INICIO + dt.timedelta(i // 2)), hora=HORAS[i % 2], onda=n, arquivo=v['id'] + '.mp4', titulo=tit, descricao=f"{per}\n\nFicção científica na vida real, em pixel art.\n\n{' '.join(tags)}", tiktok=f"{tit} {' '.join([t for t in tags if t != '#shorts'][:5])}", url=f"{LINK[f'onda{n}']}#{v['id']}"))
        q = io.BytesIO(); Image.open(io.BytesIO(base64.b64decode(c[v['id']].split(',', 1)[1]))).convert('RGB').resize((135, 240), Image.BOX).save(q, 'WEBP', quality=70); C[v['id']] = 'data:image/webp;base64,' + base64.b64encode(q.getvalue()).decode()
assert len({x['id'] for x in L}) == len({x['arquivo'] for x in L}) == len(L) and all(len(x['titulo']) <= 100 for x in L)
W = lambda p, L: open(p, 'w', encoding='utf-8').write('[' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in L) + ']')
W(os.path.join(S, 'agenda.json'), L); json.dump(C, open(os.path.join(S, 'capas.json'), 'w'), indent=0)
for f in os.listdir(os.path.join(A, 'kit')):  # tudo vira .txt na página; o zip devolve o nome certo. .bat sai com CRLF
    t = open(os.path.join(A, 'kit', f), encoding='utf-8').read(); t = t.replace('\n', '\r\n').replace('@echo off\r\n', '@echo off\r\nchcp 65001 >nul\r\n', 1) if f.endswith('.bat') else t
    open(os.path.join(S, 'kit', f + '.txt'), 'w', encoding='utf-8', newline='').write(t)
h = open(os.path.join(A, 'pagina.html'), encoding='utf-8').read().replace('{ONDAS}', json.dumps([LINK[f'onda{n}'] for n in range(1, 8)])).replace('{ZIP}', open(os.path.join(A, 'zip.js')).read()); open(os.path.join(S, 'index.html'), 'w', encoding='utf-8').write(h)
print(len(L), L[0]['data'], L[-1]['data'], round(os.path.getsize(os.path.join(S, 'capas.json')) / 1e6, 1), 'MB')
