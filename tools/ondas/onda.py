"""Monta a pasta do artefato de uma onda:  python3 tools/ondas/onda.py 1 TEMAS.json SAIDA/
Junta tools/ondas/ondaN.py, episodes-2d/<pasta>/{leve.mp4,capa.png,scenes.json,voz/roteiro.txt} e os fatos do tema no acervo.
Gera SAIDA/{index.html,videos.json,capas.json,v/*.mp4} e conhecimento/episodios/ondaN.md. Vídeo ainda sem render fica de fora."""
import base64, importlib, json, os, re, shutil, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, '..', '..'); sys.path.insert(0, A)
n, temas, S = int(sys.argv[1]), json.load(open(sys.argv[2], encoding='utf-8')), sys.argv[3]; T = {t['id']: t for t in temas}
COM = ' #ciencia #curiosidades #pixelart #shorts'; os.makedirs(os.path.join(S, 'v'), exist_ok=True); V = []; C = {}; falta = []
for i, (d, tid, tit, per, tags, ext) in enumerate(importlib.import_module(f'onda{n}').ONDA, 1):
    p = os.path.join(R, 'episodes-2d', d); f = json.load(open(os.path.join(p, 'ficha.json'), encoding='utf-8')); arq = f['arquivo']; m = os.path.join(p, 'leve.mp4')
    fatos = [dict(t=x['t'], s=x['s'], c='conta' if x['k'] == 'conta' else '') for x in T.get(tid, {'f': []})['f'] if x['s'] or x['k'] == 'conta'] + [dict(t=t, s=[dict(n=a, u=b) for a, b in s], c=c) for t, s, c in ext]
    fala = [re.sub(r'\bUót\b', 'Watt', ' '.join(b.split('\n')[1:]).strip()) for b in re.split(r'\n(?=# )', '\n' + open(os.path.join(p, 'voz', 'roteiro.txt'), encoding='utf-8').read().strip()) if b.strip()]
    for a, b in json.load(open(os.path.join(p, 'grafia.json'), encoding='utf-8')).items() if os.path.exists(os.path.join(p, 'grafia.json')) else []: fala = [re.sub(rf'\b{a}\b', b.capitalize(), x, flags=re.I) for x in fala]
    f.update(titulo=tit, pergunta=per, tags=tags + COM, tema=tid, onda=n, fatos=fatos); json.dump(f, open(os.path.join(p, 'ficha.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not os.path.exists(m) or not os.path.exists(os.path.join(p, 'capa.png')): falta.append(d); continue
    v = f'v/{arq}.mp4'; q = os.path.join(S, v)
    if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(m): shutil.copy2(m, q)
    V.append(dict(id=d, ordem=i, titulo=tit, pergunta=per, tags=tags + COM, seg=round(json.load(open(os.path.join(p, 'scenes.json')))['_end']), video=v, fala=fala, fatos=fatos)); C[d] = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(p, 'capa.png'), 'rb').read()).decode()
open(os.path.join(S, 'videos.json'), 'w', encoding='utf-8').write('[' + ',\n'.join(json.dumps(v, ensure_ascii=False) for v in V) + ']'); json.dump(C, open(os.path.join(S, 'capas.json'), 'w'), indent=0)
open(os.path.join(S, 'index.html'), 'w', encoding='utf-8').write(open(os.path.join(A, 'pagina.html'), encoding='utf-8').read().replace('{N}', str(n)))
L = [f'# Onda {n}: fatos e fontes\n', 'Gerado por `tools/ondas/onda.py`. Fontes lidas pelos resumos da busca; abrir o link antes de reutilizar um número.\n']
for d, tid, tit, per, tags, ext in importlib.import_module(f'onda{n}').ONDA:
    L.append(f'\n## {tit}: {per}\n\nPasta `episodes-2d/{d}`, tema {tid}.\n')
    for x in json.load(open(os.path.join(R, 'episodes-2d', d, 'ficha.json'), encoding='utf-8'))['fatos']: L.append(f"- {x['t']}" + (' (conta nossa)' if x['c'] else '') + ''.join(f" [{s['n']}]({s['u']})" for s in x['s']))
open(os.path.join(R, 'conhecimento', 'episodios', f'onda{n}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(len(V), 'vídeos;', 'faltam:', ' '.join(falta) or 'nenhum', ';', round(sum(os.path.getsize(os.path.join(S, v['video'])) for v in V) / 1e6, 1), 'MB')
