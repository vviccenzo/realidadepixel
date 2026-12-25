"""camada de texto (RGBA 270x480): cartoes e legenda. Entra com efeito em 0,1 s e depois FICA PARADO; nunca treme com a camera"""
import re,numpy as np,ep; from ep import hx,tw,draw_text
AW,AH=270,480; INK=(12,6,20); B,CINZA,DIZ='#fff8e7','#a8a4b8','#ffe28a'; _L={}
SOLTA=set('a o as os e de do da dos das em no na nos nas um uma pra pro por com que ao à se seu sua seus suas uns umas só mais muito não nem é'.split())
def auto(txt):
    """sem legenda no roteiro: quebra sozinha, ate 2 linhas de 17 letras, sem deixar preposicao solta no fim"""
    P=txt.upper().split(); bl=[]; li=[[]]
    def largo(l): return tw(re.sub(r'\{\d+\}','',' '.join(l)),2)>205
    for i,p in enumerate(P):
        if largo(li[-1]+[p]):
            sobra=[]
            while len(li[-1])>1 and (re.sub(r'\W','',li[-1][-1]).lower() in SOLTA or re.fullmatch(r'[\d.,]+(\{\d+\})?',li[-1][-1])): sobra.insert(0,li[-1].pop())      # nem preposicao nem numero solto no fim
            if len(li)==2: bl.append(li); li=[sobra+[p]]
            else: li.append(sobra+[p])
        else: li[-1].append(p)
        pr=P[i+1] if i+1<len(P) else ''; fim=lambda x:re.search(r'[.!?](\{\d+\})?$',x)       # virgula nao separa a ultima palavra da frase
        if fim(p) or re.search(r'[,:](\{\d+\})?$',p) and sum(map(len,li))>=3 and not fim(pr): bl.append(li); li=[[]]
    if li[0]: bl.append(li)
    return ' | '.join('/'.join(' '.join(l) for l in b if l) for b in bl)
def legendas(s):
    k=id(s.F)
    if k in _L: return _L[k]
    O=[]
    for i,tx,_,leg in s.R.FALAS:
        if leg is None: continue                                   # None = o cartao ja mostra essa frase
        W=s.F[i]['w']; k0=0; bl=[]
        for b in (leg if leg and re.search(r'[|/]',leg) else auto(leg or tx)).split('|'):
            L=[]
            for li in b.strip().split('/'):
                l=[]
                for tk in li.split(): m=re.match(r'(.+?)\{(\d+)\}(.*)',tk); n=int(m[2]) if m else 1; assert k0+n<=len(W),f'legenda de {i} tem palavras a mais'; l.append(((m[1]+m[3] if m else tk).replace('_',' '),W[k0]['t0'],W[k0+n-1]['t1'])); k0+=n
                L.append(l)
            bl.append(L)
        assert k0==len(W),f'legenda de {i}: {k0} palavras, a voz fala {len(W)}. Use 142{{5}} quando um numero vale 5 palavras'
        for j,L in enumerate(bl): O.append([L[0][0][1]-.04,bl[j+1][0][0][1]-.04 if j+1<len(bl) else s.F[i]['t1']+.28,L])
    for a,b in zip(O,O[1:]): a[1]=min(a[1],b[0])
    _L[k]=O; return O
def conta(t,a,b): k=min(1,max(0,(t-a)/(b-a))); return 1-(1-k)**3
def valor(s,l,t):
    """linha do cartao: (texto,tamanho,cor[,opcoes]). opcoes: de,ate,v,fmt = contador no lugar de {} | apos = so aparece depois"""
    o=l[3] if len(l)>3 else {}
    if 'apos' in o and t<s.t(o['apos']): return None
    if 'ate' in o: v=o['v']*conta(t,s.t(o['de']),s.t(o['ate'])); f=o.get('fmt','int'); q=str(int(v+1e-6)) if f=='int' else f"{int(v+1e-6)//100*100:,}".replace(',','.') if f=='mil' else f'{v:.2f}'.replace('.',','); return l[0].replace('{}',q)
    return l[0]
class T:
    def __init__(s): s.c=np.zeros((AH,AW,3),np.uint8); s.a=np.zeros((AH,AW),np.uint8)
    def box(s,x,y,w,h,c,a): x,y,w,h=map(int,(x,y,w,h)); x0=max(0,x); s.c[y:y+h,x0:x+w]=c; s.a[y:y+h,x0:x+w]=np.maximum(s.a[y:y+h,x0:x+w],int(a*255))
    def tx(s,t,x,y,c,k,borda=2):
        t0=np.zeros((AH,AW,3),np.uint8); draw_text(t0,t,int(x),int(y),np.array([255,255,255]),k); m=t0.any(-1)
        if borda>=0:
            o=m.copy()
            for dx in range(-borda,borda+1):
                for dy in range(-borda,borda+2): o|=np.roll(np.roll(m,dx,1),dy,0)
            s.c[o]=INK; s.a[o]=255
        s.c[m]=hx(c)
        if k>2: b=m.copy(); b[:int(y)+int(7*k*.62)]=False; s.c[b]=(s.c[b]*.84).astype(np.uint8)
meio=lambda s,k:int(135-tw(s,k)/2)
def cartao(o,ls,t,q,r):
    h=sum(7*k+7 for _,k,_ in ls)-7; y=max(78,106-h//2); w=max(tw(s,k) for s,k,_ in ls); des=max(ls,key=lambda l:l[1])[2]; o.box(135-w/2-9,y-7,w+18,h+14,INK,.66); o.box(135-w/2-9,y-7,3,h+14,hx(des),1.)
    for s,k,c in ls: o.tx(s,meio(s,k),y,'#ffffff' if q<1 else c,k); y+=7*k+7
def barras(o,L,k):
    """comparacao: [(nome,valor,cor,rotulo)]"""
    mx=max(l[1] for l in L); h=len(L)*28+10; o.box(28,76,214,h,INK,.72)
    for i,(n,v,c,s) in enumerate(L):
        y=84+i*28; o.tx(n,34,y,B,2); o.box(112,y-3,124,20,(44,48,60),1.); o.box(113,y-2,int(122*v/mx*k),18,hx(c),1.)
        if k>.75: p=122*v/mx; o.tx(s,119,y,'#160c1c',2,-1) if p>tw(s,2)+8 else o.tx(s,118+p,y,B,2,-1)
def tabela(o,L,pe,k):
    """[(nome, valor final, formato, cor)] contando junto"""
    o.box(24,74,222,len(L)*24+(30 if pe else 8),INK,.72)
    for i,(n,v,f,c) in enumerate(L): x=v*k; x=v if k>.995 else int(x*10)/10 if v<10 else int(x); o.tx(n,32,82+i*24,B,2); o.tx(f.format(str(x).replace('.',',')),150,82+i*24,c,2)
    if pe: o.tx(pe,meio(pe,2),82+len(L)*24,DIZ,2)
def chave(s,t):
    """o que esta na tela em t: quadros com a mesma chave sao iguais e nao precisam ser redesenhados"""
    k=[]
    for i,c in enumerate(s.R.CARTOES):
        a,b=s.t(c[0]),s.t(c[1])
        if a-1e-6<=t<b-1e-6: k.append((i,min(3,int(round((t-a)*30))),min(3,int(round((b-t)*30))),tuple(valor(s,l,t) for l in c[2]) if isinstance(c[2],list) else round(min(t-a,2.),3)))
    for i,(a,b,ls) in enumerate(legendas(s)):
        if a<=t<b: k.append((i,tuple(1 if x-.03<=t<y+.05 else 2 if t>=y else 0 for l in ls for _,x,y in l)))
    return repr(k)
def quadro(s,t):
    o=T()
    for c in s.R.CARTOES:
        t0,t1=s.t(c[0]),s.t(c[1])
        if not t0-1e-6<=t<t1-1e-6: continue
        q,r=int(round((t-t0)*30)),int(round((t1-t)*30)); d=c[2]
        if isinstance(d,list): ls=[(v if v is not None else ' ',l[1],l[2]) for l in d for v in [valor(s,l,t)]]; cartao(o,ls,t,q,r)
        elif d[0]=='barras': barras(o,d[1],conta(t,t0+.1,t0+.9))
        else: tabela(o,d[1],d[2],conta(t,t0+.2,t0+1.9))
        if q<3:                                                    # entrada: 3 quadros de cor separada e fatias
            z=(6,4,2)[max(0,q)]; k,a=o.c.copy(),o.a.copy(); m=(k.astype(int).sum(-1)>240)&(a>0)
            for dx,col in((-z,(255,60,80)),(z,(60,200,255))): n=np.roll(m,dx,1)&~m; o.c[n]=col; o.a[n]=255
            for j in range(60,165,9): v=((j*7+q*5)%5-2)*z//2; o.c[j:j+5]=np.roll(o.c[j:j+5],v,1); o.a[j:j+5]=np.roll(o.a[j:j+5],v,1)
        elif r<=2:
            for j in range(60,165,6): v=((j*5)%7-3)*(3-r)*3; o.c[j:j+6]=np.roll(o.c[j:j+6],v,1); o.a[j:j+6]=np.roll(o.a[j:j+6],v,1)
    for t0,t1,ls in legendas(s):
        if t0<=t<t1:
            H=len(ls)*20; y=362-H//2; w=max(tw(' '.join(x[0] for x in l),2) for l in ls); o.box(135-w/2-7,y-5,w+14,H+5,INK,.7)
            for l in ls:
                x=meio(' '.join(x[0] for x in l),2)
                for p,a,b in l: o.tx(p,x,y,DIZ if a-.03<=t<b+.05 else B if t>=b else CINZA,2,1); x+=tw(p+' ',2)
                y+=20
    return np.dstack([o.c,o.a])
