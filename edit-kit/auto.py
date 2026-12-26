"""roteiro.txt -> listas do edit.py. Uma linha por frase:   fala :: cenas :: cartao
fala    [7|sete] mostra 7 na legenda e fala "sete" | ~ no comeco esconde a legenda (o cartao ja diz)
cenas   varias = divide a frase (corte cai no comeco de uma palavra) | nome@palavra entra nessa palavra | nome+1.5 comeca no segundo 1,5 da cena | nome~ termina no comeco da cena (loop)
        CAMERA PARADA por padrao. Com motivo: nome! impacto (virada, ate 5 por video) | nome> aproxima (tensao, detalhe) | nome< abre (revela tamanho) | nome#ponto enquadra um ponto da cena | nome#a>b passeia de a ate b
        nome(motivo) quando a imagem nao e literal: rosto(duvida|surpresa|riso|serio), planeta(metafora)
        sem cena = continua a anterior | &carimbo@palavra efeito sonoro | %0..3 energia da musica
cartao  linhas com / ; a grande e a primeira ou a que tem * | {142} conta ate o numero | @palavra entra nela | ; separa cartoes
        barras: NOME=1.21=1,21 GW, ...   |   tabela: NOME=7={} ANOS, ... | rodape
usa: marte interestelar   libera as cenas desses episodios aqui
= TITULO [cor]   abre capitulo (transicao, cor, respiro na musica e cartao PARTE N)"""
import re,types
CORES=dict(azul='#58b8ff',verde='#58e070',roxo='#c77dff',laranja='#ffb040',amarelo='#ffe28a',vermelho='#ff6a5a',ciano='#58e0d0'); B='#fff8e7'; RODA=['laranja','amarelo','verde','roxo','azul','ciano','vermelho']
def tam(s,mx):
    import ep; s=re.sub(r'[{}]','',s); return next((k for k in range(mx,1,-1) if ep.tw(s,k)<=212),2)
def le(f):
    R=types.SimpleNamespace(FALAS=[],PLANOS=[],CARTOES=[],MUSICA=[],EFEITOS=[],DIRECAO=[],SEM_BRILHO=('rosto','multa','relogios','painel137')); cap=0; cor=CORES['azul']; novo=False; n=0; corte=0; tit=None; ult=None
    def ref(i,p): return f'{i}.{re.sub(chr(92)+"W","",p.lower())}'
    for num,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l.startswith('voz:'): v=l[4:].split(); R.VOZ=(v[0],v[1] if len(v)>1 else '+15%','+0Hz'); continue
        if l.startswith('canal:'): R.CANAL=l[6:].strip(); continue
        if l.startswith('usa:'): R.USA=tuple(l[4:].split()); continue
        if l.startswith('sem brilho:'): R.SEM_BRILHO+=tuple(l[11:].split()); continue
        if l[0]=='=':
            p=l[1:].split(); cor=CORES[p.pop()] if p[-1] in CORES else CORES[RODA[cap%7]]; tit=' '.join(p); cap+=1; novo=True; continue
        q=[x.strip() for x in l.split('::')]+['','']; fala,cenas,cart=q[:3]; n+=1; i=f'f{n}'; esc=fala[0]=='~'; fala=fala.lstrip('~ ')
        dita=re.sub(r'\[([^|\]]+)\|([^\]]+)\]',r'\2',fala); leg=re.sub(r'\[([^|\]]+)\|([^\]]+)\]([^\s\w]*)',lambda m:f"{m[1].replace(' ','_')}{m[3]}{{{len(m[2].split())}}}",fala)
        R.FALAS.append((i,dita,(.6 if novo else .1) if n>1 else 0,None if esc else leg)); C=[c for c in cenas.split() if c[0] not in'&%']; en=None
        for c in cenas.split():
            if c[0]=='&': k,_,p=c[1:].partition('@'); R.EFEITOS.append((k,ref(i,p) if p else i))
            if c[0]=='%': en=int(c[1])
        for j,c in enumerate(C):
            m=re.fullmatch(r'(\w+?)(\+[\d.]+)?(?:\((\w+)\))?(!)?(~)?([<>])?(?:#(\w+(?:>\w+)?))?(?:@(.+))?',c); assert m,f'linha {num}: cena "{c}"'
            tr='' if not R.PLANOS else 'i' if m[4] else 'w' if novo and j==0 else 'c'            # chicote so na troca de capitulo
            R.DIRECAO.append(dict(linha=num,fala=i,motivo=m[3],mov=m[6] or '',alvo=m[7] or '',seg=None))
            R.PLANOS.append((ref(i,m[8])+'-0.07' if m[8] else f'{i}?{j}/{len(C)}' if j else i,m[1],'loop' if m[5] else float(m[2] or 0),(m[6] or '')+('#'+m[7] if m[7] else '')+('!' if m[4] else ''),None,tr))
            if m[4] and en is None: en=3
        if en is None: en=1 if novo or n==1 else 2
        if en!=ult: R.MUSICA.append((i,en)); ult=en
        if novo and not cart and tit: cart=f'PARTE {cap} / *{tit}'
        K=[c.strip() for c in cart.split(';') if c.strip()]; ini=[]
        for j,c in enumerate(K):
            m=re.search(r'\s@(\S+)$',c); ini.append(ref(i,m[1]) if m else f'{i}%{j}/{len(K)}' if j else i+'+0.05'); K[j]=c[:m.start()] if m else c
        for j,c in enumerate(K):
            a=ini[j]; z=ini[j+1] if j+1<len(K) else i+'>'
            if c.startswith('barras:'): d=('barras',[(x[0].strip(),float(x[1]),CORES[RODA[w+1]],x[2].strip()) for w,x in enumerate(y.split('=') for y in re.split(r',\s+',c[7:]))])
            elif c.startswith('tabela:'): t,_,pe=c[7:].partition('|'); d=('tabela',[(x[0].strip(),float(x[1]) if '.' in x[1] else int(x[1]),x[2].strip(),CORES[RODA[w+4 if w==0 else 2]]) for w,x in enumerate(y.split('=') for y in re.split(r',\s+',t))],pe.strip())
            else:
                L=[x.strip() for x in c.split(' / ')]; g=next((w for w,x in enumerate(L) if x[0]=='*'),0); d=[]
                for w,x in enumerate(L):
                    x=x.lstrip('* '); k=tam(x,(5 if re.search(r'\d',x) else 4) if w==g else 2); o=re.search(r'\{([\d.,]+)\}',x)
                    if o: s=o[1]; v=float(s.replace('.','').replace(',','.')); R.CONTA=True; d.append((x.replace(o[0],'{}'),k,cor if w==g else B,dict(v=v,de=a,ate=('+',a,z),fmt='dec' if ',' in s else 'mil' if v>=1000 else 'int')))
                    else: d.append((x,k,cor if w==g else B))
            R.CARTOES.append((a,z,d))
        novo=False
    if not any(p[1:]==() for p in R.PLANOS): assert R.PLANOS and R.PLANOS[0][0]=='f1','a primeira frase precisa de cena'
    return R
