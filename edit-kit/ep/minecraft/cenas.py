from pecas import *
def caverna(u,d=0.):
    img=np.zeros((AH,AW,3),np.uint8); img[:]=hx('#141826')
    for j in range(-1,16):
        for i in range(-1,10): X,Y=i*30-int(d)%30,j*30+6; k=(i+int(d)//30)*37+j*11; bloco(img,X,Y,30,'pedra',k%13)
    e=np.hypot((xx-135)/150,(yy-270)/190); img[:]=(img*np.clip(1.12-np.floor(e*5+BAY)/5*.62,.16,1)[...,None]).astype(np.uint8)
    for x,y in((26,150),(244,150)): rect(img,x-2,y,5,20,I_); rect(img,x-1,y+1,3,18,hx('#96622e')); q=int(u*9+x)%3; rect(img,x-3,y-7-q,7,8+q,hx('#ff8a2a')); rect(img,x-1,y-5-q,3,6,hx('#fff8e7')); light(img,x,y-4,74,'#ffb040',.62)
    return img
@cena('#48c8e0',(140,262,114),'minecraft picareta diamante quebra tudo cavando jogo achar comenta',veio=(120,262,150))
def mina(u):
    """visao do jogador: a picareta bate e os blocos somem um a um"""
    img=caverna(u); P=[(90,232,'pedra'),(120,232,'diamante'),(150,232,'pedra'),(90,262,'terra'),(120,262,'diamante'),(150,262,'diamante')]; T=.62; n=int(u/T); f=(u%T)/T; ordem=[0,2,3,1,5,4]; fora=ordem[:n%7]; alvo=ordem[n%7] if n%7<6 else None
    for i,(x,y,t) in enumerate(P):
        if i in fora: rect(img,x,y,30,30,hx('#0c0e18')); rect(img,x,y,30,5,hx('#07080e')); rect(img,x,y,4,30,hx('#07080e'))
        else: bloco(img,x,y,30,t,i*3)
    if alvo is not None: x,y,t=P[alvo]; rachado(img,x+15,y+15,30,cl(f*1.3),alvo+3)
    if n and n%7<=6 and n%7>0: x,y,t=P[ordem[n%7-1]]; estilhaco(img,x+15,y+14,f*T,12,n,('#48d8e8','#d8fbff','#2a9ab8') if t=='diamante' else ('#6f7885','#98a2ae','#5a616e'),70)
    a=-.95+.75*(ease(cl(f/.72)) if f<.72 else 1-(f-.72)/.28); picareta(img,232,408,a,1.55); g=(222,414); rect(img,g[0]-16,g[1]-20,40,90,I_); rect(img,g[0]-14,g[1]-18,36,88,hx('#e2a382')); rect(img,g[0]-14,g[1]-18,6,88,hx('#ffc8a0')); rect(img,g[0]+12,g[1]-18,10,88,hx('#a86450')); [rect(img,g[0]-14,g[1]-8+j*11,24,1,hx('#a86450')) for j in range(3)]; rect(img,g[0]-18,g[1]+32,44,60,I_); rect(img,g[0]-16,g[1]+34,40,60,hx('#231a2e')); rect(img,g[0]-16,g[1]+34,40,4,hx('#4e3c62')); return img
def bancada(u,c='#ffe28a'):
    img=painel_(u); light(img,135,250,120,c,.32); rect(img,0,346,AW,134,hx('#4e2a20')); rect(img,0,346,AW,4,hx('#b87a44')); r=noise(5)
    for i in range(26): rect(img,int(r.uniform(-10,AW)),int(354+r.uniform(0,120)),int(r.uniform(12,50)),1,hx('#38200f' if i%2 else '#6a4030'))
    return img
def painel_(u):
    img=grad(['#1a2236','#26304a','#1a2236'],0,346).copy()
    for x in range(0,AW,26): rect(img,x,90,1,256,hx('#141a2c')); rect(img,x+1,90,1,256,hx('#303c58'))
    rect(img,0,130,AW,3,hx('#141a2c')); rect(img,0,133,AW,1,hx('#3a4868')); r=noise(8)
    for i,(x,h,c) in enumerate(((16,26,'#c8303a'),(28,34,'#3f9a5a'),(40,22,'#ffb040'),(212,30,'#58b8ff'),(226,24,'#8a5aa8'),(240,34,'#c8303a'))): rect(img,x,130-h,10,h,I_); rect(img,x+1,131-h,8,h-1,hx(c)); rect(img,x+1,131-h,2,h-1,hx('#fff8e7')); rect(img,x+2,140-h,6,4,hx('#e8e4f0'))
    for i in range(16): a=(u*.05+r.random())%1; rect(img,int(r.uniform(0,AW)),int(330-a*200),1,1,hx('#ffe28a'))
    return img
def bigorna(img): poli(img,[(62,292),(208,292),(196,312),(164,316),(160,332),(178,346),(94,346),(112,332),(108,316),(78,310)],'#4a515e'); rect(img,64,293,142,5,hx('#98a2ae')); rect(img,64,298,142,2,hx('#6f7885')); rect(img,98,340,76,2,hx('#6f7885')); sombra(img,136,349,60)
@cena('#ff8a5a',(136,266,114),'martelo esfarela diamante forte',gema=(136,270,170))
def martelo(u,m):
    img=bancada(u,'#ffb070'); bigorna(img); k=m('esfarela'); q=k+.05; a=1.25-1.25*ease(cl((q+.22)/.22))**2 if q<0 else .25*sin(min(1,q*3)*3.14)
    if q<0: gema(img,136,262,30,u)
    else: estilhaco(img,136,276,q,34,5,GEM[1:],150,360,291,7); estilhaco(img,136,282,q,30,9,GEM[2:],80,300,291,3); light(img,136,270,80,'#d8fbff',.7*max(0,1-q/.35))
    martelo_(img,206,300 if q<0 else 306,a-1.35,1.05); return img
@cena('#48c8e0',(135,250,116),'coisa natural dura diamante forte')
def joia(u):
    img=fundo(['#0c1024','#1a2a4a','#26385a','#10162c']); r=noise(12)
    for i in range(14): a=i*.449+u*.12; b=.09; X,Y=135,250; poli(img,[(X,Y),(X+cos(a)*300,Y+sin(a)*300),(X+cos(a+b)*300,Y+sin(a+b)*300)],'#22365a',None)
    oval(img,135,352,74,13,'#141a2c'); oval(img,135,349,70,11,'#3a4868'); oval(img,135,347,62,8,'#26304a'); gema(img,135,262+int(3*sin(u*2)),66,u)
    for i in range(20): a=(u*.25+r.random())%1; rect(img,int(r.uniform(20,250)),int(380-a*260),2,2,hx(GEM[2+i%3]))
    return img
@cena('#48c8e0',(135,252,114),'risca tudo nada duro')
def risca(u):
    """a gema passa por vidro, aco e pedra e deixa risco nos tres"""
    img=bancada(u,'#8aecf8'); M=(('VIDRO',30,('#5a8aa8','#6a9ab8','#7aaac8')),('AÇO',102,('#7c8694','#8a94a2','#98a2ae')),('PEDRA',174,('#6a5a54','#7a6a60','#5c4c46')))
    for n,x,c in M: rect(img,x-2,196,68,122,I_); textura(img,x,198,64,118,c,x,4); rect(img,x,198,64,3,hx('#fff8e7')); rect(img,x,198,2,118,hx('#e8e4f0')); txt(img,n,x+32,300,'#fff8e7',2)
    for i,(n,x,c) in enumerate(M):
        k=cl((u-i*.62-.1)/.5); 
        if k>0:
            pts=[(x+5+j*54/12,264-j*2.6+4*sin(j*1.7)) for j in range(13)]; L=int(k*12)
            for p,q in zip(pts[:L],pts[1:L+1]): line(img,*p,*q,I_,4); line(img,p[0],p[1]-1,q[0],q[1]-1,hx('#fff8e7'),1)
            if k<1: X,Y=pts[L]; gema(img,X+2,Y-16,17,u,False); fagulhas(img,X,Y,u,12,i,-1.6,1.2,40,('#ffffff','#d8fbff','#8aecf8','#48c8e0'))
    if u>2.: gema(img,206+0*u,226,17,u,False)
    return img
@cena('#ffb040',(135,262,114),'forte prato duro caiu')
def prato(u,m):
    img=bancada(u); k=m('caiu')+.05; y=196; X=135
    if k<0: y=196+int(3*sin(u*3)); 
    elif k<.24: y=196+140*(k/.24)**2
    def p(s): oval(s,135,240,58,58,'#160c1c'); oval(s,135,240,56,56,'#e8e4f0'); oval(s,135,240,42,42,'#c2cad2'); oval(s,135,240,39,39,'#fff8e7'); [disc(s,135+cos(a*.785)*49,240+sin(a*.785)*49,3,hx('#2f6fb0')) for a in range(8)]
    if k<.24: gira(img,p,.25*sin(u*1.3)+max(0,k)*3,(X,y+34),(135,240),.92); sombra(img,X,352,26+max(0,k)*90,6)
    else: estilhaco(img,X,338,k-.24,44,4,('#fff8e7','#e8e4f0','#c2cad2','#2f6fb0'),150,420,352,11); light(img,X,330,70,'#fff8e7',.6*max(0,1-(k-.24)/.3))
    return img
def disco_(img,x,y,R,a,det=False):
    disc(img,x,y,R+2,I_); disc(img,x,y,R,hx('#8a94a2')); disc(img,x,y,R-6,hx('#a8b2be')); disc(img,x,y,int(R*.55),hx('#8a94a2')); disc(img,x,y,int(R*.5),hx('#98a2ae'))
    n=16
    for i in range(n):
        t=a+i*6.283/n; X,Y=x+cos(t)*R,y+sin(t)*R; line(img,x+cos(t+.18)*(R-9),y+sin(t+.18)*(R-9),x+cos(t+.18)*(R+1),y+sin(t+.18)*(R+1),I_,2)
        for j in range(4): q=t-.1+j*.066; rect(img,x+cos(q)*(R-2)-1,y+sin(q)*(R-2)-1,3,3,hx(GEM[2+(i+j)%3]))
    for i in range(5): t=a+i*1.2566; disc(img,int(x+cos(t)*R*.34),int(y+sin(t)*R*.34),max(2,R//12),hx('#3a3f4a'))
    disc(img,x,y,max(4,R//7),I_); disc(img,x,y,max(3,R//9),hx('#ffb040'))
@cena('#ffb040',(135,252,114),'pedacinhos presos metal usam diamante disco aguenta ralando',borda=(190,214,190))
def disco(u):
    img=painel_(u); rect(img,0,346,AW,134,hx('#26304a')); rect(img,0,346,AW,3,hx('#58b8ff')); light(img,135,250,130,'#ffe28a',.32); disco_(img,135,250,82,u*.9); k=int(u*1.2)%3; return img
def concreto(img,x0,y0,s=3): rect(img,x0-2,y0-2,AW,AH,I_); textura(img,x0,y0,AW-x0,AH-y0,('#7c8088','#8a8e96','#747880','#92969e'),s,4); rect(img,x0,y0,AW,3,hx('#c2cad2')); r=noise(s); [rect(img,int(r.uniform(x0,AW)),int(r.uniform(y0+6,AH)),4,3,hx('#5a5e68')) for _ in range(50)]
def serra_(img,x,u):
    """serra de concreto: protetor em arco por cima do disco, motor com aletas, tanque e alca"""
    c=(x+8,300); d=np.hypot(xx-c[0],yy-c[1]); a=(yy<c[1]-6+(xx-c[0])*.25); o=(d<60)&(d>33)&a; img[o]=I_; o=(d<58)&(d>35)&a; img[o]=hx('#c8303a'); o=(d<58)&(d>54)&a; img[o]=hx('#ff8a7a'); o=(d<39)&(d>35)&a; img[o]=hx('#7a1a2a')
    j=int(u*30)%2; X=x+42; Y=238+j; rect(img,X,Y,72,50,I_); rect(img,X+2,Y+2,68,46,hx('#ff8a2a')); rect(img,X+2,Y+2,68,5,hx('#ffd08a')); rect(img,X+2,Y+40,68,8,hx('#a8501a')); rect(img,X+8,Y+12,34,24,I_); [rect(img,X+10,Y+14+i*4,30,2,hx('#98a2ae')) for i in range(5)]
    disc(img,X+56,Y+24,10,I_); disc(img,X+56,Y+24,8,hx('#3a3f4a')); [rect(img,X+56+cos(u*14+i*2.1)*5-1,Y+24+sin(u*14+i*2.1)*5-1,3,3,hx('#c2cad2')) for i in range(3)]
    rect(img,X+10,Y-24,7,26,I_); rect(img,X+60,Y-24,7,26,I_); rect(img,X+10,Y-26,57,9,I_); rect(img,X+12,Y-24,53,5,hx('#3a3f4a')); rect(img,X+12,Y-24,53,1,hx('#98a2ae')); rect(img,X+30,Y-8,22,10,I_); rect(img,X+32,Y-6,18,7,hx('#e8e4f0'))
@cena('#ffb040',(135,262,114),'cortam concreto corta disco')
def corte(u):
    """serra com diamante entrando no concreto, com agua e po"""
    img=grad(['#26385a','#4a5a78','#8a7a80','#c8906a'],0,330).copy(); r=noise(2)
    for x,h in((0,120),(40,170),(84,96),(150,150),(206,190),(244,110)): rect(img,x,318-h,38,h,hx('#2a3450')); [rect(img,x+5+i*9,326-h+j*13,4,6,hx('#ffb040' if (i+j+x)%3==0 else '#3a4868')) for i in range(3) for j in range(h//13-1)]
    concreto(img,0,312); d=min(u*16,64)+0; x=64+int(d); rect(img,40,312,x-34,46,hx('#2c303a')); disco_(img,x+8,300,50,u*9); fagulhas(img,x-34,316,u,26,3,-2.5,.6,110); 
    for i in range(16): a=(u*1.4+i/16)%1; disc(img,int(x-30-a*60),int(318-a*34+6*sin(i)),int(3+a*8),hx('#a8acb4' if i%2 else '#c2c6ce')) if a<.8 else 0
    serra_(img,x,u); disc(img,x+8,300,9,I_); disc(img,x+8,300,6,hx('#c2cad2')); return img
@cena('#ffb040',(135,256,114),'furam rocha petroleo poco')
def broca(u):
    """corte do chao: a broca desce girando ate o petroleo"""
    img=grad(['#e0905a','#f0b070'],0,150).copy(); L=(('#8a5a3a',150),('#6a4a3a',200),('#5a5a68',250),('#4a4a5c',310),('#2c2a38',372))
    for i,(c,y) in enumerate(L): h=AH-y; g=hx(c); textura(img,0,y,AW,h,(c,'#%02x%02x%02x'%tuple(int(v*.9) for v in g),'#%02x%02x%02x'%tuple(min(255,int(v*1.1)) for v in g)),i+2,5); rect(img,0,y,AW,2,I_)
    for t in range(0,46,2): line(img,135-t*.5,104+t,135-t*.5,105+t,I_,3); line(img,135+t*.5,104+t,135+t*.5,105+t,I_,3)
    [line(img,135-j*.5,104+j,135+j*.5,104+j,hx('#4e3046'),2) for j in range(12,46,11)]; y=int(min(372,190+u*62)); rect(img,125,150,20,y-150,I_); rect(img,128,150,14,y-150,hx('#0c0e18')); rect(img,131,104,8,y-104,I_); [rect(img,133,j,4,3,hx('#c2cad2' if (j//5+int(u*12))%2 else '#6f7885')) for j in range(106,y,5)]
    for i in range(3): X=121+i*10; disc(img,X+4,y+4,9,I_); disc(img,X+4,y+4,7,hx('#8a94a2')); [rect(img,X+4+cos(u*9+j*1.05+i)*6,y+4+sin(u*9+j*1.05+i)*6,2,2,hx(GEM[3+j%2])) for j in range(6)]
    fagulhas(img,135,y+12,u,14,6,-1.57,1.3,40,('#c8a080','#a08070','#806050','#605040')); oval(img,135,418,128,34,'#160c1c'); oval(img,135,420,120,28,'#0c0a12'); [rect(img,40+i*24+int(6*sin(u+i)),412+i%3*7,18,1,hx('#4e3c62')) for i in range(9)]; return img
@cena('#ff8a5a',(135,256,112),'nasce fundura buraco fundo mundo achar cavando')
def fundura(u,m):
    """corte da Terra em escala: 150 km ate o diamante, 12 km o buraco mais fundo"""
    img=np.zeros((AH,AW,3),np.uint8); C_=[hx(c) for c in('#8a5a3a','#6a4a44','#6a3a44','#7a3038','#9a3a2a','#c8502a')]; j=np.clip(((yy-150)/38+BAY*.8+.12*np.sin(xx*.06+u*.6)*(yy>280)).astype(int),0,5); img[:]=np.array(C_)[j]; s=yy<150; img[s]=grad(['#58b8ff','#c8e8ff'],80,150)[s]; rect(img,0,148,AW,5,hx('#4fae5a')); rect(img,0,148,AW,1,hx('#a0e080')); r=noise(3)
    for i in range(80): rect(img,int(r.uniform(0,AW)),int(r.uniform(158,470)),int(r.uniform(3,9)),2,hx('#54241e'))
    Y=lambda km:152+km*1.1; k=ease(cl(u/1.5)); rect(img,30,152,2,Y(150)-152,hx('#fff8e7')); [rect(img,26,Y(a),10,1,hx('#fff8e7')) for a in range(0,151,25)]; [txt(img,str(a),52,Y(a)-7,'#fff8e7',2) for a in(50,100)]; y=int(lerp(152,Y(150),k)); txt(img,'150 KM',68,Y(150)-6,'#8aecf8',2) if k>.95 else 0
    light(img,170,Y(150),56,'#8aecf8',.6*k); [gema(img,146+i*24,Y(150)-6+(i%2)*10,11,u+i,False) for i in range(3)]
    b=m('buraco'); 
    if b>-.05: h=int(12*1.1*ease(cl((b+.05)/.3)))+1; rect(img,196,150,7,h+2,I_); rect(img,198,150,3,h,hx('#0c0e18')); rect(img,190,128,2,22,I_); rect(img,206,128,2,22,I_); rect(img,190,128,18,2,I_); txt(img,'12 KM',214,176,'#ffe28a',2); light(img,199,160,30,'#ffe28a',.5)
    return img
@cena('#ff8a5a',(135,250,114),'traz cima vulcoes antigos vulcao')
def vulcao(u):
    img=grad(['#26203a','#5a2f4a','#a04c3a','#ff8a5a'],0,320).copy(); r=noise(4)
    for i in range(9): a=(u*.16+i/9)%1; disc(img,int(135+30*sin(i*2)+a*50),int(168-a*150),int(14+a*30),hx('#4a3044' if i%2 else '#5a3a4e'))
    poli(img,[(-10,340),(100,176),(170,176),(280,340)],'#4e3040'); 
    for i in range(90): t=r.random(); y=180+t*156; w=35+t*112; rect(img,int(135+r.uniform(-w,w)),int(y),int(r.uniform(4,12)),2,hx('#38202e' if i%2 else '#6a4454'))
    rect(img,0,338,AW,142,hx('#3a2030')); textura(img,0,340,AW,140,('#3a2030','#442838','#301a28'),4,5); poli(img,[(122,176),(148,176),(142,300),(152,480),(118,480),(128,300)],'#ff6a2a',hx('#c8303a')); rect(img,130,178,10,302,hx('#ffb040')); light(img,135,176,90,'#ff8a2a',.7)
    for i in range(11): a=(u*.5+i/11)%1; y=470-a*300; X=135+4*sin(i*3+u*3); gema(img,X,y,7,u+i,False)
    for i in range(18): a=(u*.7+r.random())%1; b=r.uniform(-.9,.9); X=135+b*110*a; Y=176-150*a*(1-abs(b)*.3)+190*a*a; (gema(img,X,Y,6,u+i,False) if i%3==0 else (rect(img,X-1,Y-1,6,6,I_),rect(img,X,Y,4,4,hx('#ff8a2a' if i%2 else '#ffe28a'))))
    return img
@cena('#48c8e0',(135,262,114),'inteira picareta maior achado mao')
def mao(u,m):
    """a pedra que a picareta pediria (contorno do tamanho do braco) e a maior que ja acharam, na mao"""
    img=painel_(u); rect(img,0,346,AW,134,hx('#26304a')); light(img,135,250,120,'#8aecf8',.3); k=m('maior'); 
    if k<-.05: picareta(img,135,344,.0,1.7); txt(img,'?',220,210,'#8aecf8',4); return img
    P=('#a86450','#e2a382','#ffc8a0'); q=ease(cl((k+.05)/.25)); y=int(30*(1-q)); rect(img,96,330+y,80,150,I_); rect(img,98,332+y,76,150,hx('#231a2e')); rect(img,98,332+y,10,150,hx('#4e3c62')); poli(img,[(84,276+y),(188,276+y),(180,336+y),(96,336+y)],P[1]); rect(img,90,280+y,8,48,hx(P[2])); rect(img,170,280+y,10,48,hx(P[0]))
    poli(img,[(108,264+y),(116,232+y),(136,214+y),(160,224+y),(172,250+y),(162,276+y),(126,280+y)],GEM[2]); poli(img,[(116,232+y),(136,214+y),(140,244+y),(120,254+y)],GEM[4],hx(GEM[1])); poli(img,[(136,214+y),(160,224+y),(150,252+y),(140,244+y)],GEM[3],hx(GEM[1])); poli(img,[(150,252+y),(172,250+y),(162,276+y),(140,270+y)],GEM[1],hx(GEM[0])); light(img,138,244+y,70,'#8aecf8',.4)
    for i in range(4): X=84+i*24; rect(img,X,262+y-(i%2)*4,20,26,I_); rect(img,X+1,263+y-(i%2)*4,18,24,hx(P[1])); rect(img,X+1,263+y-(i%2)*4,18,4,hx(P[2])); rect(img,X+7,267+y-(i%2)*4,6,5,hx('#ffe0c8'))
    line(img,196,216+y,196,282+y,hx('#fff8e7'),2); rect(img,191,216+y,11,2,hx('#fff8e7')); rect(img,191,281+y,11,2,hx('#fff8e7')); txt(img,'10',220,232+y,'#fff8e7',2); txt(img,'CM',220,250+y,'#fff8e7',2); return img
@cena('#ff6a5a',(135,262,114),'picareta quebra primeira')
def primeira(u,m):
    """uma pancada na pedra e a cabeca de diamante vira caco"""
    img=caverna(u); [bloco(img,60+i*30,292+j*30,30,'pedra',i+j*3) for i in range(5) for j in range(3)]; k=m('quebra')+.05; a=.85-1.25*ease(cl((k+.2)/.2)) if k<0 else -.4
    if k<0: picareta(img,212,336,a-.55,1.35)
    else:
        def cabo(s): rect(s,132,226,8,74,I_); rect(s,134,227,4,72,hx('#96622e')); rect(s,134,227,1,72,hx('#d89a5a')); rect(s,130,216,12,14,I_); rect(s,132,218,8,10,hx('#5a616e'))
        gira(img,cabo,a-.55,(212,336),(136,300),1.35); estilhaco(img,146,276,k,46,8,GEM[1:],170,380,290,8); light(img,146,276,90,'#d8fbff',.8*max(0,1-k/.3))
    return img
@cena('#ffb040',(135,262,112),'remo cavou embaixo pe esqueceu regra')
def cavou(u,m):
    """cava o proprio chao e cai no buraco com lava"""
    img=grad(['#58b8ff','#a8dcff'],80,220).copy(); [rect(img,int(20+i*70+u*5)%300-30,106+i%2*20,40,9,hx('#ffffff')) for i in range(4)]; k=m('esqueceu')
    for j in range(9):
        for i in range(9): bloco(img,i*30,212+j*30,30,'grama' if j==0 else 'terra' if j<3 else 'pedra',i*3+j*5)
    f=max(0,int(cl(u/1.4)*3)); n=3 if k<0 else 6; h=(min(f,3) if k<0 else 6)*30; rect(img,120,212,30,h,hx('#0c0e18')); rect(img,120,212,4,h,hx('#1c1624'))
    if k>=-.05: rect(img,90,392,90,88,hx('#ff6a2a')); [rect(img,90+(i*17+int(u*9))%84,394+i*9%80,12,3,hx('#ffe28a')) for i in range(12)]; rect(img,90,390,90,3,hx('#fff0a0')); light(img,135,392,90,'#ff8a2a',.7)
    q=0 if k<0 else 220*k*k; y=212+min(f,3)*30 if k<0 else min(400,302+q); p=dict(breathe(IDLE,q12(u)),armR=(1.2+.6*sin(q12(u)*11),.1,.4)) if k<0 else dict(IDLE,armL=(2.6,.5,.2),armR=(2.6,.5,.2)); remo(img,p,135,y,.86)
    if k<0: picareta(img,148,y-48,.5+.7*sin(q12(u)*11),.62); estilhaco(img,135,y-2,(u*1.75)%.57,8,int(u*1.75),('#8a5a3a','#6a4030'),60)
    return img
@cena('#48c8e0',(135,258,114),'primeiro item diamante voce')
def bau(u):
    img=caverna(u); rect(img,0,346,AW,134,hx('#26222e')); textura(img,0,346,AW,134,('#3a3f4a','#444a56','#323640'),6,6); k=ease(cl((u-.1)/.35)); light(img,135,262,int(20+110*k),'#8aecf8',.75*k)
    rect(img,74,292,122,62,I_); rect(img,76,294,118,58,hx('#96622e')); [rect(img,76,294+j*14,118,1,hx('#6a4030')) for j in range(5)]; rect(img,76,294,118,3,hx('#d89a5a')); h=int(lerp(30,10,k)); y=int(lerp(262,240,k)); rect(img,74,y,122,h+(0 if k>.5 else 2),I_); rect(img,76,y+2,118,h-2,hx('#7a4e26')); rect(img,76,y+2,118,2,hx('#d89a5a')); rect(img,128,290,14,16,I_); rect(img,130,292,10,12,hx('#c2cad2'))
    if k>.5:
        b=int(4*sin(u*3)); q=cl((k-.5)*2)
        def esp(s): rect(s,130,190,12,62,I_); rect(s,132,192,8,60,hx(GEM[2])); rect(s,132,192,3,60,hx(GEM[4])); poli(s,[(130,191),(136,180),(141,191)],GEM[3]); rect(s,120,250,32,7,I_); rect(s,122,252,28,3,hx('#2a9ab8')); rect(s,132,257,8,18,I_); rect(s,134,257,4,16,hx('#96622e'))
        gira(img,esp,-.6,(84,214+b),(136,230),.95); picareta(img,206,262+b,.45,.95); gema(img,136,206-b,24,u)
    return img
