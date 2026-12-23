import re,json,os,glob,subprocess
R='/home/user/realidadepixel/'; A='/home/user/realidadepixel-acervo/'
B='#ciencia #curiosidades #pixelart #shorts'
# id, pasta, arquivo, nota(s), título, pergunta, hashtags, grupo
N=[('titanic','titanic','titanic-narrado','titanic','Titanic','o Jack cabia na porta?','#titanic #cinema #ciencia #curiosidades #fisica #pixelart #shorts'),
('homem-aranha','teia-v2','homem-aranha-narrado','homem-aranha teia','Homem-Aranha','a teia para um trem?','#homemaranha #marvel #ciencia #curiosidades #fisica #pixelart #shorts'),
('batman','batman','batman-narrado','batman','Batman','a capa plana mesmo?','#batman #dc #ciencia #fisica #curiosidades #pixelart #shorts'),
('interestelar','interestelar','interestelar-narrado','interestelar planeta-tempo','Interestelar','uma hora vale sete anos?','#interestelar #buraconegro #ciencia #espaco #curiosidades #pixelart #shorts'),
('skate-voador','skate','skate-narrado','skate-voador','De Volta para o Futuro 2','cadê o skate voador?','#devoltaparaofuturo #skatevoador #tecnologia #ciencia #curiosidades #pixelart #shorts'),
('the-last-of-us','thelast','the-last-of-us-narrado','the-last-of-us fungo','The Last of Us','o fungo zumbi existe?','#thelastofus #fungo #ciencia #natureza #curiosidades #pixelart #shorts'),
('velozes-5','velozes','velozes5-narrado','velozes5','Velozes e Furiosos 5','dois carros arrastam um cofre?','#velozesefuriosos #carros #fisica #ciencia #curiosidades #pixelart #shorts'),
('matrix','matrix','matrix-narrado','matrix desviar-bala','Matrix','dá pra desviar de bala?','#matrix #neo #fisica #ciencia #curiosidades #pixelart #shorts'),
('round-6','round6','round6-narrado','round6','Round 6','dá pra passar na ponte de vidro?','#round6 #squidgame #matematica #ciencia #curiosidades #pixelart #shorts'),
('jurassic-park','jurassic','jurassic-narrado','jurassic-park','Jurassic Park','dá pra tirar DNA do mosquito no âmbar?','#jurassicpark #dinossauro #dna #ciencia #curiosidades #pixelart #shorts'),
('exterminador','exterminador','exterminador-narrado','exterminador','O Exterminador do Futuro','robô com pele humana já existe?','#exterminadordofuturo #robo #ciencia #tecnologia #curiosidades #pixelart #shorts'),
('transformers','transformers','transformers-narrado','transformers','Transformers','um carro pode virar robô de verdade?','#transformers #robo #carros #tecnologia #curiosidades #pixelart #shorts'),
('armageddon','armageddon','armageddon-narrado','armageddon','Armageddon','bomba ou batida, o que salva a Terra de um asteroide?','#armageddon #asteroide #nasa #espaco #curiosidades #pixelart #shorts'),
('estrela-da-morte','estrela','estrela-da-morte-narrado','estrela-da-morte','Star Wars','a Estrela da Morte conseguiria explodir a Terra?','#starwars #estreladamorte #espaco #fisica #curiosidades #pixelart #shorts'),
('perdido-em-marte','marte','perdido-em-marte-narrado','perdido-em-marte','Perdido em Marte','dá pra viver só de batata?','#perdidoemmarte #marte #nasa #espaco #curiosidades #pixelart #shorts'),
('godzilla','godzilla','godzilla-narrado','godzilla','Godzilla','um bicho de 100 metros ficaria de pé?','#godzilla #kaiju #fisica #ciencia #curiosidades #pixelart #shorts'),
('popeye','popeye','popeye-narrado','popeye','Popeye','espinafre dá força de verdade?','#popeye #espinafre #academia #ciencia #curiosidades #pixelart #shorts'),
('up','casa','up-casa-baloes-narrado','up-casa-baloes','Up','quantos balões levantam uma casa de verdade?','#up #upaltasaventuras #baloes #ciencia #curiosidades #pixelart #shorts'),
('sabre-de-luz','sabre','sabre-de-luz-narrado','sabre-de-luz','Star Wars','por que ninguém fez um sabre de luz?','#starwars #sabredeluz #plasma #fisica #curiosidades #pixelart #shorts'),
('homem-de-ferro','ferro','homem-de-ferro-narrado','homem-de-ferro','Homem de Ferro','dá pra voar de armadura?','#homemdeferro #ironman #jetsuit #ciencia #curiosidades #pixelart #shorts')]
P=[('delorean','delorean','delorean-narrado','delorean','DeLorean','como seria o carro do tempo na vida real?','#delorean #devoltaparaofuturo #carros '+B),
('raiva','raiva','raiva-narrado','raiva','Raiva','dá pra virar um gigante verde?','#raiva #adrenalina #corpohumano '+B)]
V=[('tartaruga','tartaruga','tartaruga-narrada-v2','tartaruga','Tartaruga','dá pra virar uma?','#tartaruga #evolucao #animais '+B),
('tornado','tornado','tornado-narrado','@tornado','Tornado','dá pra girar tão rápido que você vira um?','#tornado #ninja #fisica '+B),
('digital','digital','digital-narrado','@digital','Monstro digital','dá pra sair da tela e evoluir?','#monstrodigital #anime #evolucao '+B),
('bolso','bolso','bolso-narrado','@bolso','Monstro de bolso','dá pra guardar um monstro numa bola?','#monstrodebolso #anime #fisica '+B),
('borracha','borracha','borracha-narrada','borracha','Borracha','e se você virasse borracha?','#borracha #anime #corpohumano '+B),
('chute','chute','chute-narrado','chute','Chute de fogo','dá pra chutar tão forte que a bola pega fogo?','#futebol #chute #anime #fisica '+B),
('bruxo','bruxo','bruxo-narrado-v2','bruxo','Bruxo mutante','dá pra virar um?','#bruxo #mutante #fantasia '+B),
('escolhido','escolhido','escolhido-narrado','escolhido','O escolhido do deserto','existe na vida real?','#duna #deserto #ficcaocientifica '+B)]
T=[('estalo','Estalo','dá pra sumir com metade de tudo?','#estalo #vilao #fisica'),('gravidade','Gravidade 100x','dá pra treinar nela?','#gravidade #treino #anime'),('soco','Um soco só','dá pra vencer tudo com ele?','#soco #anime #forca'),('gigante','Gigante de 15 metros','ele ficaria de pé?','#gigante #tita #anime'),('corrida-ninja','Corrida ninja','braço pra trás deixa mais rápido?','#ninja #corrida #anime'),('encolher','Encolher','dá pra ficar do tamanho de uma formiga?','#encolher #formiga #fisica'),('regenerar','Regenerar','dá pra se curar na hora?','#regenerar #corpohumano #heroi'),('invisivel','Invisível','dá pra sumir de verdade?','#invisivel #luz #fisica'),('pulo-game','Pulo do herói do videogame','um humano consegue?','#videogame #pulo #fisica'),('supervelocidade','Supervelocidade','dá pra correr mais rápido que o som?','#supervelocidade #corrida #heroi'),('sem-cabeca','Sem cabeça','dá pra viver sem ela?','#mulasemcabeca #folclore #corpohumano'),
('teia','Teia que para um trem','a versão sem citar a obra','#teia #aranha #fisica'),('dinossauro','Dinossauro pelo DNA','a versão sem citar a obra','#dinossauro #dna #fosseis'),('fungo','Fungo zumbi','a versão sem citar a obra','#fungo #zumbi #natureza'),('planeta-tempo','Planeta do tempo','a versão sem citar a obra','#espaco #tempo #buraconegro'),('casa-baloes','Casa de balões','a versão sem citar a obra','#baloes #casa #fisica'),('desviar-bala','Desviar de bala','a versão sem citar a obra','#reflexo #velocidade #fisica'),('espada-luz','Espada de luz','a versão sem citar a obra','#espadadeluz #plasma #fisica'),('armadura','Armadura voadora','a versão sem citar a obra','#armadura #jato #tecnologia')]
al={t[0]:t for t in T}
L=[(*x,'obras') for x in N]+[(*x,'padrao') for x in P]+[(*x,'antigos') for x in V]
for i,t in enumerate(T): L.append((t[0],t[0],t[0]+'-narrado',t[0],t[1],t[2],t[3]+' '+B,'semobra' if i<11 else 'antes'))
def disp(d):
    s=open(d).read() if os.path.exists(d) else ''; m=re.search(r'^DISPLAY = (\{.*?\})',s,re.M|re.S); return eval(m[1]) if m else {}
G={'UÓT':'WATT'}
for f in glob.glob(R+'episodes-2d/*/padrao2.py'): G.update(disp(f))
def fala(p):
    f=R+f'episodes-2d/{p}/voz/roteiro.txt'; f=f if os.path.exists(f) else R+f'episodes-2d/{p}/roteiro.txt'
    s='\n'.join(l for l in open(f).read().split('\n') if not l.startswith('#'))
    def r(m):
        w=m[0]; k=G.get(w.upper()); 
        if not k: return w
        low={'BILHÕES','TRILHÕES','MIL'}; return k.lower() if k in low else k.capitalize()
    s=re.sub(r"[^\W\d_]+",r,s); s=s.replace('Delorean','DeLorean').replace('Round 6','Round 6'); return [q.strip() for q in re.split(r'\n\s*\n',s) if q.strip()]
LK=re.compile(r'\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()]*\))+)\)')
def limpa(s): return re.sub(r'\s+',' ',re.sub(r'\*\*|`|(?<!\w)\*|\*(?!\w)','',s)).strip(' ;,.:—-')
def fatos(nota):
    if nota[0]=='@':
        s=open(R+'docs/roteiros/roteiros-pedidos.md').read(); s=s.split(f'### `{nota[1:]}`')[1].split('\n### ')[0].split('\n## ')[0]
    else: s=open(R+f'conhecimento/episodios/{nota}.md').read()
    o=[]; head=None
    for l in s.split('\n'):
        k=[{'n':limpa(a),'u':b} for a,b in LK.findall(l)]
        if l.startswith('|'):
            c=[x.strip() for x in re.split(r'(?<!\\)\|',l.strip()[1:].rstrip('|'))]
            if re.match(r'^[-: ]+$',c[0] or '-'): continue
            if not k and 'Fonte' in ' '.join(c) and ('Status' in l or 'Fato' in l or 'Fala' in l or 'Dado' in l): head=c; continue
            st=next((x for x in c[:0:-1] if re.match(r'^(Conferid|Mem[óo]ria|Conta|Parcial)',x)),''); tx=[limpa(LK.sub('',x)) for x in c if x!=st]; tx=[x for x in tx if len(x)>1]; tx=[re.sub(r'^Contas?( nossa| \(nossa\))?: *','',x) for x in tx]
            if re.search('Removid|Removed|Tirad',l) or not(k or 'Conta' in st): continue
            o.append(dict(t=': '.join(tx[:2]) if len(tx)>1 else (tx or [''])[0],s=k,c='conta' if st.startswith('Conta') else 'confirmar' if st.startswith('Mem') else ''))
        elif re.match(r'^\s*(-|\d+\.) ',l) and (k or 'onta' in l[:22]):
            t=re.sub(r'^\s*(-|\d+\.) ','',l); t=limpa(LK.sub('',t)); t=re.sub(r'( [,;]|: ?,|[,;:] ?(?=[.;,)]))+','',t); t=re.sub(r'\(\s*\)','',t); 
            t=re.sub(r'\.( ?\.)+','.',t); t=re.sub(r'^Contas?( nossa| \(nossa\))?: *','',t); o.append(dict(t=t.strip(' ,;:.'),s=k,c='conta' if 'onta' in l[:22] and not k else ''))
    return o
D=[]
for i,(id,p,f,n,t,q,h,g) in enumerate(L):
    fs=[x for a in n.split() for x in fatos(a)]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',R+f'episodes-2d/{p}/{f}.mp4'],capture_output=True,text=True).stdout or 0)
    D.append(dict(id=id,ordem=i+1 if g=='obras' else None,grupo=g,titulo=t,pergunta=q,tags=h,seg=round(dur),video=f'v/{f}.mp4',capa=f'c/{f}.png',fala=fala(p),fatos=fs))
open(A+'videos.json','w').write('[\n'+',\n'.join(json.dumps(d,ensure_ascii=False) for d in D)+'\n]\n')
for d in D: print(d['id'],d['seg'],len(d['fala']),len(d['fatos']),sum(len(x['s']) for x in d['fatos']))
