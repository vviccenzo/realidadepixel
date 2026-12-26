"""conferencia de direcao: toda imagem precisa de motivo. Regras e fontes em conhecimento/producao/direcao-de-cena.md
ERRO reprova o video. Um plano pode ter o motivo escrito no roteiro: planeta(metafora)"""
import re,unicodedata
# o que cada cena da biblioteca mostra: a fala do plano (ou a anterior, se for continuacao) precisa citar algo disso
MOSTRA=dict(aberto='futuro viagem delorean carro remo viajar tempo',chega='delorean carro remo chegou voltou futuro',oficina='carro oficina delorean',inox='lataria aco inox carro delorean existe',portas='portas abrem',motor='motor cavalos potencia',dino='chega acelera velocidade 142',
 painel='acelerar velocidade velocimetro hora 142',painel137='velocimetro painel fabrica 137',lateral='acelerar dirigiu rodar correr carro velocidade ano',roda='acelerar roda pneu carro',rastro='sumir fogo rastro asfalto',capac='energia maquina filme capacitor maquina gigawatts',
 usina='reator nuclear usina energia',fila='carros motor mil acelerando',espaco='futuro viajar velocidade pular',luz='luz velocidade rodar',relogios='futuro tempo rapido devagar relogio anda',orbita='futuro existe orbita cosmonauta astronauta estacao espaco segundo voltou',re_='passado voltar re complica',
 atalho='atalho buraco minhoca matematica',negativa='energia negativa aberto',fechando='passado produzir ninguem fecha',barreira='hawking natureza proibe',multa='multa',rosto='')
EMOCAO=('duvida','surpresa','riso','serio')
def limpa(s): return re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def raizes(s): return {w[:5] if len(w)>5 else w for w in limpa(s).split() if len(w)>2 or w.isdigit()}
def liga(a,b): return any(x==y or len(x)>3 and len(y)>3 and (x.startswith(y[:4]) and y.startswith(x[:4])) for x in a for y in b)
def confere(s):
    """s = Ep com roteiro.txt ja em tempos. Devolve a lista de avisos e erros"""
    R=s.R; I=getattr(R,'DIRECAO',None); av=[]
    if I is None: return av
    s.cenas(); Z=getattr(s.Z,'MOSTRA_EP',{}); fala={f[0]:f[1]+' '+(f[3] or '') for f in R.FALAS}; ids=[f[0] for f in R.FALAS]; imp=mov=ros=0; ant=None
    for n,(p,d) in enumerate(zip(s.P,I),1):
        nome,t,fl=p[2],p[1]-p[0],d['fala']; q=f'plano {n} ({nome}, {p[0]:.1f}s, linha {d["linha"]})'; mo=d['motivo']; imp+=p[6]=='i'; mov+=d['mov'] in('>','<') or '>' in d['alvo']
        if nome=='rosto':
            ros+=1
            if mo not in EMOCAO: av.append(f'ERRO {q}: rosto sem motivo. Mostre o assunto da fala, ou diga a reacao: rosto({"|".join(EMOCAO)})')
            if n==1: av.append(f'ERRO {q}: rosto abre o video; a reacao vem depois do que ele viu')
        elif not mo and not (ant==nome) and p[3][-1][1]!=0:      # nome~ (volta ao comeco) sempre pode
            tg=raizes(Z.get(nome) or MOSTRA.get(nome,'')); k=ids.index(fl); txt=fala[fl] if d['seg'] is None else d['seg']
            if not tg: av.append(f'ERRO {q}: cena sem "mostra"; diga o que ela mostra em @cena(...,mostra="...")')
            elif not liga(tg,raizes(txt)|raizes(fala[fl])): av.append(f'ERRO {q}: a fala nao cita nada do que a cena mostra. Fala: "{fala[fl].split("  ")[0][:60]}"')
        if t<.7: av.append(f'ERRO {q}: {t:.1f}s e pouco para entender a imagem')
        elif t>6.5: av.append(f'aviso {q}: {t:.1f}s sem trocar de imagem')
        ant=nome
    if ros>2: av.append(f'ERRO rosto aparece {ros} vezes (ate 2)')
    if imp>5: av.append(f'ERRO {imp} impactos (ate 5): so nos momentos-chave')
    if mov>len(s.P)*.34: av.append(f'ERRO camera se move em {mov} de {len(s.P)} planos (ate 1 em cada 3)')
    return av
