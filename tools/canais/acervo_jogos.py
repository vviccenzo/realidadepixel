"""Monta o acervo do canal de jogos a partir da página do acervo:  python3 tools/canais/acervo_jogos.py SAIDA/
Lê canais.json (nome do canal), jogos/*/fala.json, tempos.json, verificacao.json e jogos/temas.json. SAIDA/ já tem v/*.mp4 e c/*.png."""
import base64, glob, json, os, re, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(A, '..', '..'); S = sys.argv[1]
ler = lambda *p: json.load(open(os.path.join(*p), encoding='utf-8'))
canal = ler(A, 'canais.json')['jogos']; NOME = canal['nome'] or canal['provisorio']; DEF = bool(canal['nome'])
JOGO = {n: 'counterstrike2' for n in '02-recarga 03-mira 04-freio 05-sai-dai 06-troca 07-desarme 08-dinheiro'.split()}; JOGO['01-quina'] = 'counterstrike2 #valorant'
PER = {'01-quina': 'quem está mais longe dela vê primeiro', '02-recarga': 'o pente vai embora inteiro', '03-mira': 'mira na altura da cabeça', '04-freio': 'para antes de atirar', '05-sai-dai': 'todo mundo já sabe onde você está', '06-troca': 'entra perto do seu amigo', '07-desarme': 'finge que desarma e pega ele', '08-dinheiro': 'quando guardar e quando comprar'}
dom = lambda u: re.sub(r'^www\.', '', u.split('/')[2]); V, C = [], {}
for i, (d, per) in enumerate(PER.items(), 1):
    p = os.path.join(R, 'jogos', d); f = ler(p, 'fala.json'); fatos = []
    for x in ler(p, 'verificacao.json')['fatos']: fatos.append(dict(t=x['afirmacao'], c='', s=[dict(n=dom(y['url']), u=y['url']) for k in ('v1', 'v2') for y in x[k]['fontes']]))
    tem = os.path.exists(os.path.join(S, 'v', d + '.mp4'))
    V.append(dict(id=d[3:], grupo='previa' if tem else 'roteiro', ordem=i, titulo=f['titulo'], pergunta=per, tags=f'#{JOGO[d]} #cs2 #fps #dicas #games #gamer #shorts', seg=round(ler(p, 'tempos.json')['d']), video=f'v/{d}.mp4' if tem else '', fala=[x['t'] for x in f['falas']], fatos=fatos))
    if tem: C[d[3:]] = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(S, 'c', d + '.png'), 'rb').read()).decode()
grava = lambda n, L: open(os.path.join(S, n), 'w', encoding='utf-8').write('[' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in L) + ']')
grava('videos.json', V); json.dump(C, open(os.path.join(S, 'capas.json'), 'w'), indent=0)
GR = {'soulslike': 'Soulslike', 'rpg': 'RPG', 'popular': 'Jogos populares'}; CAM = {'terceira pessoa': 'Câmera atrás do personagem', 'lateral': 'Câmera de lado', 'de cima': 'Câmera de cima', 'primeira pessoa': 'Primeira pessoa', 'turnos': 'Batalha em turnos'}
T = [dict(id=t['id'], t=t['titulo'], o=t['jogo'], c=GR[t['grupo']], m=GR[t['grupo']], x=CAM.get(t['camera'], t['camera'].capitalize()), g=t['gancho'], v=t['ideia'], cena=t['cena'], p=t['cuidado'], n=i, conf=t['confianca'], pr=t['procura'], s='livre', vd=[], l='novo', f=[dict(t=f['diz'], s=[dict(n=dom(f['url']), u=f['url'])], k='') for f in t['fontes'] if f.get('url', '').startswith('http')]) for i, t in enumerate(ler(R, 'jogos', 'temas.json'), 1)]
grava('temas.json', T)
def troca(s, L):
    for a, b in L: assert a in s, a; s = s.replace(a, b)
    return s
h = open(os.path.join(R, 'tools', 'acervo', 'index.html'), encoding='utf-8').read()
aviso = '' if DEF else ' O nome do canal ainda está em aberto.'
h = troca(h, [('<title>Acervo realidadepixel</title>', f'<title>Acervo {NOME[0].lower() + NOME[1:] if not DEF else NOME}</title>'),
 ('<h1>Acervo realidadepixel</h1>', f'<h1>{NOME}</h1>'),
 ('--sky:light-dark(#8fd0f2,#14284a);--cloud:light-dark(#fff,#2b4a78);--hill:light-dark(#7cc870,#23563a);--grass:light-dark(#4f9f4f,#173f2a)', '--sky:light-dark(#8fd0f2,#1b2444);--cloud:light-dark(#fff,#33406e);--hill:light-dark(#dcb985,#5a4632);--grass:light-dark(#8a5a2c,#3b2718)'),
 ('--soft:light-dark(#e6f4e2,#1b2a2a)', '--soft:light-dark(#f7ecd6,#2a2320)'), ('--line:light-dark(#c9d6cc,#33434a)', '--line:light-dark(#ddcdb0,#463a34)'),
 ("e(d.capa)}\" alt=\"\"><i>", "e(d.capa||VAZIA)}\" alt=\"\"><i>"), ('let D=[],g=', "const VAZIA='data:image/svg+xml,'+encodeURIComponent('<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 27 48\" shape-rendering=\"crispEdges\"><path fill=\"#8fd0f2\" d=\"M0 0h27v48H0z\"/><path fill=\"#dcb985\" d=\"M0 26h27v22H0z\"/><path fill=\"#c49a62\" d=\"M0 26h27v2H0z\"/><path fill=\"#14202e\" d=\"M13 18h1v4h-1zM13 26h1v4h-1zM8 23h4v1H8zM15 23h4v1h-4z\"/></svg>');let D=[],g="),
 ('Buscar por filme, tema ou fonte', 'Buscar por jogo, dica ou fonte'),
 ("d.pub?`<img src=\"${e(d.capa)}\" alt=\"Capa do Short\"", "d.pub||!d.video?`<img src=\"${e(d.capa||VAZIA)}\" alt=\"Capa\""), ("${dl&&!d.pub?'':'hidden'}", "${dl&&d.video&&!d.pub?'':'hidden'}"), ("!(c&&c.pub))", "!(c&&(c.pub||!c.video)))"),
 ("filename:d.id+'.mp4'", "filename:d.id+'-previa.mp4'"), ("D.length+' vídeos para assistir e baixar, cada um com título, hashtags, narração e fontes.'", "D.filter(d=>d.video).length+' prévias para assistir, '+D.filter(d=>!d.video).length+' roteiros prontos e " + str(len(T)) + " temas na fila, com as fontes de cada um." + aviso + "'")])
h = re.sub(r"const G=\[\[.*?\]\];", "const G=[['previa','Prévias','Prontas, mas sem o nome do canal. Serão geradas de novo quando ele for escolhido, então não poste estas.'],['roteiro','Só roteiro','Texto e voz prontos, vídeo ainda não. A produção está parada até o nome sair.']];", h, count=1, flags=re.S)
h = re.sub(r'(<meta name="claude:search" content=")[^"]*', r'\1Acervo de um canal de vídeos curtos em pixel art que ensina sobre jogos. Mostra as prévias dos vídeos, os roteiros e a fila de temas de soulslike, RPG e jogos populares, com busca, filtros e botões para aprovar, recusar ou mudar cada tema. Também chamado de biblioteca ou central de vídeos. Visual de jogo antigo: céu azul, areia e letras pixeladas.', h, count=1)
h = re.sub(r'<g transform="translate\(236 23\)">.*?</g>', '<g transform="translate(222 12)"><path fill="#b98a5c" d="M0 6h54v34H0z"/><path fill="#e8cf9c" d="M2 6h50v4H2z"/><path fill="#7a5230" d="M18 18h18v22H18z"/><path fill="#3a2418" d="M20 20h14v20H20z"/><path fill="#ff5a4e" d="M24 24h6v5h-6zM23 29h8v7h-8z"/><path fill="#3a2418" d="M25 25h4v2h-4z"/></g><path fill="#14202e" d="M248 34h2v3h-2zM248 42h2v3h-2zM241 38h4v2h-4zM253 38h4v2h-4z"/>', h, count=1, flags=re.S)
h = h.replace('h1{font-size', '.cont+h2,#tm h2{font-family:"Atkinson Hyperlegible",sans-serif}h1{font-size')
h = h.replace('Os MP4 são cópias leves em 1080 x 1920, com a mesma narração. ', 'Cada fato foi pesquisado duas vezes, com sites diferentes na segunda. ')
open(os.path.join(S, 'index.html'), 'w', encoding='utf-8').write(h)
j = open(os.path.join(R, 'tools', 'acervo', 'temas.js'), encoding='utf-8').read()
j = troca(j, [('acervo realidadepixel', f'acervo de jogos ({NOME})'), ("Buscar tema, obra ou fato", "Buscar tema, jogo ou dica"),
 ('<option value="livre">Sem vídeo ainda</option><option value="novo">Pesquisa mais recente</option><option value="feito">Já têm vídeo</option><option value="refazer">Formato antigo, a refazer</option>', ''),
 ('aria-label="Tipo de obra"><option value="">Todo tipo de obra', 'aria-label="Tipo de jogo"><option value="">Todo tipo de jogo'),
 ('<option value="m">Agrupar por tipo de obra</option><option value="x">Agrupar por contexto</option><option value="">Sem agrupar</option>', '<option value="">Na ordem de postagem</option><option value="m">Agrupar por tipo de jogo</option><option value="o">Agrupar por jogo</option><option value="x">Agrupar por câmera</option>'),
 ('${S[x.s]}<br>nota ${x.n}', "${x.n>90?'reserva':'dia '+x.n}"), ('<b>Veredito provável:</b>', '<b>O que ensina:</b>'), ("${x.p?`<p><b>Falta ver:</b>", "${x.cena?`<p><b>Como mostrar:</b> ${e(x.cena)}</p>`:''}${x.conf==='baixa'?'<p><b>Confiança baixa:</b> as fontes são fracas. Só vira roteiro se a segunda pesquisa confirmar.</p>':''}${x.p?`<p><b>Conferir no roteiro:</b>"),
 ('y.n-x.n||', 'x.n-y.n||'), ('Os de nota maior vêm primeiro. Os fatos foram lidos em resumos de busca: abra a fonte antes de usar o número num roteiro.', 'Um por dia, na ordem sugerida, sem repetir o jogo em dias seguidos, e 10 de reserva no fim. As fontes foram lidas pelos resumos da busca. Cada fato ainda passa pela segunda pesquisa quando o roteiro for escrito.'),
 (', ${l} sem vídeo', ''), ('do mesmo tipo de obra e contexto', 'do mesmo tipo de jogo')])
j = re.sub(r"const O=\{m:\[.*?\],x:\[.*?\]\};", "const O={m:['Soulslike','RPG','Jogos populares'],x:[],o:[]};", j, count=1, flags=re.S)
open(os.path.join(S, 'temas.js'), 'w', encoding='utf-8').write(j); print(len(V), 'vídeos', len(T), 'temas')
