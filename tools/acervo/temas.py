"""Monta temas.json, a base da aba Temas do acervo. Uso: python3 temas.py PASTA_DO_ACERVO"""
import json,re,sys,os
from temas_novos import N
A=os.path.abspath(sys.argv[1]); R=os.path.join(os.path.dirname(__file__),'../../')
OBRA=dict(zip(range(1,125),"""Dragon Ball|Dragon Ball|Naruto|Naruto|Naruto|Attack on Titan|Attack on Titan|One Punch Man|One Punch Man|Demon Slayer|My Hero Academia|Naruto|Cavaleiros do Zodíaco|Evangelion / Círculo de Fogo|One Piece|One Piece|Homem-Aranha|Homem-Aranha|Thor|Homem de Ferro|Hulk|Homem-Formiga|Flash|Superman|Superman|Wolverine|Magneto (X-Men)|Tempestade (X-Men)|Mulher Invisível (Quarteto Fantástico)|Thanos (Vingadores)|Batman|Mística (X-Men)|Mulher Invisível (Quarteto Fantástico)|Canário Negro|Lince Negra (X-Men)|Venom|Groot (Guardiões da Galáxia)|Ciclope (X-Men)|Jean Grey (X-Men)|Luke Cage|Jurassic Park|Matrix|Matrix|Star Wars|Godzilla|King Kong|Megatubarão|O Exterminador do Futuro|Planeta dos Macacos|Up|Monstros S.A.|Transformers|Capitão América|O Senhor dos Anéis|Armageddon|Perdido em Marte|Star Wars (Tatooine)|Star Wars (Estrela da Morte)|Super Mario|Super Mario|Sonic|Fortnite / Free Fire|Minecraft|The Last of Us|Plants vs. Zombies|Assassin's Creed|Assassin's Creed|Portal|Doraemon (hélice de bambu)|Popeye|Bob Esponja|Pica-Pau|desenhos clássicos|Os Jetsons|Cascão (Turma da Mônica)|Doraemon (porta mágica)|Mula sem cabeça|Curupira|Saci|Demolidor|Lobisomem|Drácula|Medusa|Hércules|Ícaro|Fênix|Pedra Filosofal (Harry Potter)|Kraken (Piratas do Caribe)|Moisés|Pégaso|Hidra (Hércules)|Golem|Frankenstein|Atlântida / Aquaman|Rei Midas|De Volta para o Futuro 2||Viagem Fantástica|Black Mirror|Star Trek|Dr. Dolittle|Interestelar|Homem-Formiga||||||||||||Star Wars|2001: Uma Odisseia no Espaço|Interestelar|De Volta para o Futuro|X-Men (Mercúrio)|||||""".split('|')))
# correções pontuais (temas sem obra evidente ficam vazios)
for k in range(97,125): OBRA[k]=''
OBRA.update({98:'Viagem Fantástica',99:'Black Mirror',100:'Star Trek',101:'Dr. Dolittle',102:'Interestelar',103:'Homem-Formiga',107:'Avatar',109:'',110:'Jurassic Park',113:'Guardiões da Galáxia',114:'Interestelar',115:'Space Jam',117:'2001: Uma Odisseia no Espaço',118:'Interestelar',119:'De Volta para o Futuro',120:'Doutor Estranho',122:'Deadpool'})
FEITO={2:['gravidade'],3:['corrida-ninja'],6:['gigante'],8:['soco'],17:['homem-aranha','teia'],20:['homem-de-ferro','armadura'],21:['raiva'],22:['encolher'],23:['supervelocidade'],26:['regenerar'],29:['invisivel'],30:['estalo'],31:['batman'],41:['jurassic-park','dinossauro'],42:['matrix','desviar-bala'],44:['sabre-de-luz','espada-luz'],45:['godzilla'],48:['exterminador'],50:['up','casa-baloes'],52:['transformers'],55:['armageddon'],56:['perdido-em-marte'],58:['estrela-da-morte'],59:['pulo-game'],64:['the-last-of-us','fungo'],70:['popeye'],77:['sem-cabeca'],96:['skate-voador'],118:['interestelar','planeta-tempo'],119:['delorean']}
CAT={'A':'Anime','B':'Heróis','C':'Filmes','D':'Games','E':'Animações','F':'Lendas','G':'Tecnologia','H':'Bichos','I':'Espaço','J':'Tempo','K':'Corpo'}
T=[];cat='';cur=None
for l in open(R+'docs/roteiros/estoque-temas.md',encoding='utf8'):
    if m:=re.match(r'## ([A-K])\. ',l): cat=CAT[m[1]]
    elif l.startswith('## '): cat='';cur=None
    elif cat and (m:=re.match(r'### (\d+)\. (.+?) \(nota (\d)\)',l)):
        i=int(m[1]); cur=dict(id=i,t=m[2],o=OBRA.get(i,''),c=cat,n=int(m[3]),v='',g='',f=[],p='',s='feito' if i in FEITO else 'livre',vd=FEITO.get(i,[]),l='estoque'); T.append(cur)
    elif cur and l.startswith('- **Gancho'): cur['g']=l.split('**',2)[2].lstrip(': ').strip()
    elif cur and l.startswith('- **Veredito'): cur['v']=l.split('**',2)[2].lstrip(': ').strip()
    elif cur and (m:=re.match(r'\s+\d+\. (.+)',l)):
        x=m[1]; links=re.findall(r'\[([^\]]+)\]\((https?://\S+?)\)(?=[\s,;.)]|$)',x)
        conf='[confirmado' in x; conta='(conta' in x
        x=re.sub(r'\[([^\]]+)\]\(https?://\S+?\)(?=[\s,;.)]|$)','',x); x=re.sub(r'\*\*\[?[^*]*\]?\*\*','',x).replace('*','')
        x=re.sub(r'\s*\((a confirmar|conta)[^)]*\)','',x); x=re.sub(r'\s+([.,;])',r'\1',re.sub(r'\s+',' ',x)).strip(' ;,')
        x=re.sub(r'\.{2,}$','.',x)
        cur['f'].append(dict(t=x,s=[dict(n=a,u=u) for a,u in links],k='' if conf and links else 'conta' if conta else 'pesquisar'))
EX=[('Dá pra caber na porta?','Titanic','Filmes','titanic'),('Dois carros arrastam um cofre','Velozes e Furiosos 5','Filmes','velozes-5'),('A ponte de vidro','Round 6','Séries','round-6'),('Virar uma tartaruga','Tartarugas Ninja','Animações','tartaruga'),('Girar até virar tornado','Ninjago','Animações','tornado'),('Monstro que sai da tela','Digimon','Anime','digital'),('Monstro dentro de uma bola','Pokémon','Anime','bolso'),('Corpo de borracha','One Piece','Anime','borracha'),('Chute que pega fogo','Inazuma Eleven','Anime','chute'),('Virar um bruxo mutante','The Witcher','Games','bruxo'),('O escolhido do deserto','Duna','Filmes','escolhido')]
n=200
for t,o,c,v in EX: T.append(dict(id=n,t=t,o=o,c=c,n=5,v='',g='',f=[],p='',s='feito',vd=[v],l='video'));n+=1
OLD=[('Virar um supersoldado','Warhammer 40.000','Games'),('Relógio que vira alienígena','Ben 10','Animações'),('O pião que vira arma','Beyblade','Anime'),('Bolinha que vira monstro','Bakugan','Anime'),('Virar um dragão gigante','One Piece (Kaido)','Anime'),('Ler mentes','Professor Xavier (X-Men)','Heróis'),('Raio saindo da mão','','Anime'),('Onda de energia pelas mãos','Dragon Ball','Anime'),('Raio de energia pelas mãos','','Anime'),('Fogo pelas mãos','Avatar: A Lenda de Aang','Animações')]
n=220
for t,o,c in OLD: T.append(dict(id=n,t=t,o=o,c=c,n=4,v='',g='',f=[],p='Existe vídeo ou roteiro no formato antigo, sem narração atual',s='refazer',vd=[],l='antigo'));n+=1
n=301
for t,o,c,no,v,g,f,p in N: T.append(dict(id=n,t=t,o=o,c=c,n=no,v=v,g=g,f=[dict(t=a,s=[dict(n=b,u=u)],k='') for a,b,u in f],p=p,s='livre',vd=[],l='novo'));n+=1
json.dump(T,open(A+'/temas.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(len(T),Counter(t['s'] for t in T),Counter(t['l'] for t in T),Counter(t['c'] for t in T))
fs=[f for t in T for f in t['f']];print(len(fs),Counter(f['k'] for f in fs),'com link',sum(bool(f['s']) for f in fs))
