from jogo import *
HX,HG=92,352; CX,CG=176,300
@cena('#ff8a2a',(135,262,112),'bebe cura elden ring chefe acerta coincidencia atacar pune gole comenta')
def luta(u,m):
    """bebe; a bola de fogo sai no mesmo instante e acerta"""
    b=m('bebe'); b=u-.15 if not -4<b<6 else b+.15; T=1.15; v=b-.35-T*.5; img=arena(u); hit=v-T*.45; hp=.42 if hit<0 else .16
    chefe(img,CX,CG,u,'espera','fogo',cl((b-.1)/.3) if v<.5 else 1-cl((v-.5)/.4),bola=cl((b-.2)/.4) if v<0 else 0); heroi(img,HX,HG,u,bebe=cl(b/.3)*(1 if hit<0 else 1-cl(hit/.2)),dor=-.9*max(0,1-abs(hit-.25)/.35) if hit>0 else 0)
    if 0<=v<T*.45: k=v/(T*.45); fogo(img,lerp(CX-34,HX+4,k),lerp(CG-108,HG-62,k),lerp(14,24,k),u,(CX-34,CG-108))
    explode(img,HX,HG-60,hit); dano(img,cl(1-hit/.8) if hit>=0 else 0); hud(img,hp,.42 if 0<=hit<.7 else None,frascos=3 if b>.1 else 4,usa=0<b<.8); return img
@cena('#58e070',(135,262,114),'arquivos jogo jogador abriu explicacao achou',linha=(150,268,150))
def arquivos(u,m):
    """tela com os arquivos do jogo e a regra encontrada"""
    img=np.zeros((AH,AW,3),np.uint8); img[:]=hx('#10131f'); r=noise(3)
    for y in range(0,340,17): rect(img,0,y,AW,1,hx('#181d2e')); [rect(img,x+(y//17%2)*16,y,1,17,hx('#181d2e')) for x in range(0,AW,32)]
    light(img,135,250,150,'#3f9a5a',.4); rect(img,0,352,AW,128,hx('#2e1c20')); rect(img,0,352,AW,4,hx('#8a5a3a')); rect(img,18,146,234,188,I_); rect(img,20,148,230,184,hx('#3a3f4a')); rect(img,20,148,230,2,hx('#98a2ae')); rect(img,30,158,210,160,I_); rect(img,32,160,206,156,hx('#0c1a18')); rect(img,112,334,46,20,I_); rect(img,114,334,42,18,hx('#2c303a')); rect(img,90,350,90,8,I_); rect(img,92,351,86,5,hx('#4a515e'))
    rect(img,32,160,206,12,hx('#1c4034')); txt(img,'ARQUIVOS DO JOGO',135,162,'#a0e080',1); k=ease(cl((m('achou')+.1)/.3)); s=int(u*26) if k<=0 else int(u*26); 
    for i in range(12):
        y=176+i*12-(0 if k>0 else (u*70)%12); q=noise(i+(0 if k>0 else int(u*70/12))); x=40+int(q.integers(0,3))*8
        if y<174 or y>306: continue
        for w in range(int(q.integers(2,6))): L=int(q.integers(10,34)); (x+L<232) and rect(img,x,y,L,5,hx(('#2a6a4a','#3f9a5a','#2f6fb0','#8a6a2a')[int(q.integers(0,4))])); x+=L+5
    if k>0: h=int(58*k); rect(img,40,240-h//2,190,h,I_); rect(img,42,242-h//2,186,max(1,h-4),hx('#1a4a34')); 
    if k>.9: txt(img,'SE ELE BEBER:',135,218,'#fff8e7',2); txt(img,'ATACAR',135,240,'#ff8a5a',3); rect(img,40,211,190,1,hx('#a0e080')); 
    for i in range(3): X=40+i*70; rect(img,X,374,56,12,I_); rect(img,X+1,375,54,9,hx('#4a515e')); [rect(img,X+4+j*9,377,6,4,hx('#98a2ae' if (int(u*8)+i*5)%15!=j+i*3 else '#a0e080')) for j in range(6)]
    return img
def olho(img,x,y,ab,u):
    """olho do chefe: ab 0 fechado, 1 aberto"""
    h=int(24*ab)+2; light(img,x,y,60,'#ff8a2a',.5*ab+.05); X=xx-x; Y=np.abs(yy-y); e=h*(1-(X/52.)**2); o=(np.abs(X)<56)&(Y<h*(1-(X/56.)**2)+4); img[o]=I_; g=(np.abs(X)<52)&(Y<e); img[g]=hx('#e8dcc8')
    if ab>.3: d=np.hypot(X,yy-y); i=g&(d<20); img[i]=hx('#c8501a'); i=g&(d<17)&(BAY*8+d<19); img[i]=hx('#ffb040'); i=g&(np.hypot(X/.42,yy-y)<17); img[i]=I_; rect(img,x-9,y-10,5,5,hx('#ffffff'))
    [line(img,x+i*13,y-h*(1-(i*13/56.)**2)-4,x+i*17,y-h*(1-(i*13/56.)**2)-13,I_,3) for i in range(-3,4)]; [line(img,x+i*13,y-h*(1-(i*13/56.)**2)-5,x+i*17,y-h*(1-(i*13/56.)**2)-13,hx('#c8a860'),1) for i in range(-3,4)]
@cena('#ffb040',(135,256,114),'botao le aperta apertou controle')
def botao(u,m):
    """controle na mao: voce aperta e o olho do chefe continua fechado"""
    img=fundo(['#141a2c','#26304a','#1a2236','#10131f']); r=noise(6); [rect(img,int(r.uniform(0,AW)),int(r.uniform(130,470)),2,2,hx('#3a4868')) for _ in range(60)]; olho(img,135,186,.0,u); t=(u*1.5)%1; ap=t<.3
    poli(img,[(56,262),(98,252),(172,252),(214,262),(236,336),(222,362),(200,356),(178,326),(92,326),(70,356),(48,362),(34,336)],'#3a4056'); poli(img,[(60,266),(98,256),(172,256),(210,266),(206,276),(64,276)],'#5a627e',None); [rect(img,78+i*9,290+j*9,8,8,I_) for i,j in((1,0),(0,1),(1,1),(2,1),(1,2))]; [rect(img,79+i*9,291+j*9,7,6,hx('#98a2ae')) for i,j in((1,0),(0,1),(1,1),(2,1),(1,2))]
    for a,(X,Y,c) in enumerate(((182,282,'#58b8ff'),(168,296,'#ff5a4a'),(196,296,'#58e070'),(182,310,'#ffb040'))): p=2 if a==1 and ap else 0; disc(img,X,Y+p,8,I_); disc(img,X,Y+p,6,hx(c)); rect(img,X-3,Y-3+p,3,2,hx('#fff8e7'))
    for X,Y in((116,318),(154,318)): disc(img,X,Y,12,I_); disc(img,X,Y,10,hx('#26304a')); disc(img,X+int(2*sin(u*2)),Y-1,7,hx('#6f7885'))
    if ap: light(img,168,296,34,'#ff5a4a',.9)
    disc(img,150+(0 if ap else -2),312+(0 if ap else 6),0,I_); q=cl(t/.7); 
    for j in range(3): R=10+q*46-j*8; (R>10 and q<.95) and [rect(img,168+cos(a)*R,296-abs(sin(a))*R,2,2,hx('#ff8a7a')) for a in np.arange(3.5,5.9,.16)]
    if m('botão')>-.05: line(img,112,218,158,250,I_,6); line(img,158,218,112,250,I_,6); line(img,112,218,158,250,hx('#ff5a4a'),3); line(img,158,218,112,250,hx('#ff5a4a'),3)
    return img
@cena('#ffb040',(135,252,114),'gole comeca reagem inimigos boca frasco vendido',frasco=(116,262,160))
def gole(u,m):
    """de perto: o frasco sobe e o olho abre na mesma hora"""
    img=arena(u); img[:]=(img*.55).astype(np.uint8); k=m('gole'); k=u if not -3<k<6 else k+.1; olho(img,150,176,ease(cl((k-.05)/.2)),u); heroi(img,132,404,u,1.75,bebe=cl(k/.3),espada=False)
    if k>.15: [line(img,150+i*7,206,lerp(150+i*7,112,.8),lerp(206,236,.8),hx('#ff8a2a'),1) for i in(-2,-1,0,1,2) if int(u*8+i)%3]; txt(img,'!',224,150,'#ff5a4a',5)
    return img
@cena('#ff5a4a',(135,262,112),'erro beber susto tomou golpe apertou cura')
def erro(u,m):
    """leva o golpe e, no susto, ja levanta o frasco com o chefe pronto"""
    t=m('tomou'); a=m('apertou'); img=arena(u); k=t+.25; hp=.85 if t<0 else .4
    if k<0: chefe(img,CX-14,CG+8,u,'espera','ergue',cl((k+.6)/.4),1.08)
    elif a<0: chefe(img,CX-14,CG+8,u,'ergue','golpe',cl(k/.22),1.08)
    else: chefe(img,CX-14,CG+8,u,'golpe','ergue',cl(a/.5),1.08)
    heroi(img,HX,HG,u,bebe=cl(a/.25),dor=-1.1*max(0,1-abs(t-.2)/.4) if t>-.05 else 0)
    if 0<=t<.3: estilhaco(img,HX+10,HG-60,t,16,3,('#ffe28a','#ff8a7a','#c8303a'),150,200)
    if a>0: txt(img,'!',HX-46,HG-134,'#ff5a4a',4)
    dano(img,cl(1-t/.8) if t>=0 else 0); hud(img,hp,.85 if 0<=t<.7 else None,frascos=3 if a>.1 else 4,usa=a>0); return img
@cena('#ff5a4a',(135,262,112),'pune chefe outra vez golpe morreu')
def pune(u,m):
    """segundo golpe antes de a vida encher"""
    k=m('pune'); img=arena(u); chefe(img,CX-14,CG+8,u,'ergue','golpe',cl((k+.2)/.2),1.08); heroi(img,HX,HG,u,bebe=1-cl(k/.2),dor=-1.4*ease(cl(k/.3)))
    if k>=0: estilhaco(img,HX+10,HG-60,k,26,4,('#ff5a4a','#ffe28a','#c8303a','#ffd0c0'),170,240)
    dano(img,cl(1-k/1.6) if k>=0 else 0); hud(img,.4 if k<0 else .02,.4 if 0<=k<.8 else None,frascos=3); return img
@cena('#58e070',(135,262,112),'espere golpe acabar recompoe beba quando hora')
def espera(u,m):
    """chefe bate duas vezes, voce rola, a espada fica presa no chao e ai sim o gole"""
    a=m('acabar'); b=m('recomp')+.1; q=ease(cl((u-.35)/.7)); d=60*q; img=arena(u,d); rol=.35<u<1.05
    if u<.35: chefe(img,CX,CG+4,u,'espera','ergue',u/.35,1.05)
    elif a<.1: chefe(img,CX,CG+4,u,'ergue','preso',(u-.45)/.2,1.05)
    else: chefe(img,CX,CG+4,u,'preso','espera',cl((b-1.6)/.6) if b>1.6 else 0,1.05)
    if u>.6: g=min(1,(u-.6)*2); [line(img,CX-52,CG+6,CX-52+cos(i*1.05)*26*g,CG+6+sin(i*1.05)*9*g,I_,2) for i in range(6)]; estilhaco(img,CX-52,CG+6,u-.6,18,6,('#6f6880','#a89ab0','#4a4558'),110,300,CG+18)
    if rol: rola(img,HX-8*sin(q*3.14),HG,q*9)
    else: heroi(img,HX,HG,u,bebe=cl(b/.3) if b<1.7 else 1-cl((b-1.7)/.25))
    c=cl((b-.35)/.9) if b>0 else 0; cura(img,HX,HG,u,1 if .3<b<1.6 else 0); hud(img,.3+.6*ease(c),frascos=4 if b<.3 else 3,folego=.4+.6*cl((u-1)/1.5),usa=0<b<1); return img
@cena('#58e070',(150,262,112),'pilar sala entre voces bate pedra beba ali')
def pilar(u,m):
    """a espada do chefe bate na coluna enquanto voce bebe do outro lado"""
    img=arena(u,30); t=(u+.35)%1.7; X=112; k=cl((t-.55)/.16) if t<1.2 else 1-cl((t-1.2)/.4); chefe(img,206,304,u,'ergue','golpe',k,1.04); h=t-.7; coluna(img,X,40,u)
    if h>=0: estilhaco(img,X+42,236,h,20,int(u/1.7)+3,('#6a6478','#b0a8c0','#ffe28a','#ffb040'),120,260); light(img,X+42,236,46,'#ffb040',.8*max(0,1-h/.3)); [line(img,X+38,236,X+38-8-i*4,236+(i-2)*9,I_,1) for i in range(5)]
    b=m('beba')+.45; q=cl(b/.3); heroi(img,66,HG,u,bebe=q); cura(img,66,HG,u,1 if b>.3 else 0); hud(img,.35+.55*ease(cl((b-.3)/.8)),frascos=4 if b<.3 else 3,usa=0<b<.8); return img
@cena('#58e070',(135,256,112),'ordem esquiva espera bebe regra')
def ordem(u,m):
    """tres quadros que acendem na palavra: esquiva, espera, bebe"""
    img=np.zeros((AH,AW,3),np.uint8); img[:]=hx('#1c1624'); textura(img,0,0,AW,AH,('#1c1624','#201a2a','#181220'),3,6)
    for i,(n,p) in enumerate((('ESQUIVA','esquiva'),('ESPERA','espera'),('BEBE','bebe'))):
        y=138+i*70; k=m(p)+.05; on=k>0; q=arena(u,u*40 if i==0 else 0); X=60
        if i==0: rola(q,70,HG,u*9)
        elif i==1: chefe(q,120,HG+2,u,'preso',s=.9); 
        else: heroi(q,70,HG+22,u,1.0,bebe=1); cura(q,70,HG+22,u)
        c=q[HG-60:HG+2,8:262] if i!=2 else q[HG-84:HG-22,8:262]; c=c if on else (c*.28).astype(np.uint8); rect(img,6,y-2,258,66,hx('#58e070') if on else I_); img[y:y+62,8:262]=c; txt(img,str(i+1),236,y+8,'#ffe28a' if on else '#5a5468',3); txt(img,n,182 if i!=1 else 190,y+40,'#fff8e7' if on else '#5a5468',2)
    return img
