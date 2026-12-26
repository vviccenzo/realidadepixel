"""pecas dos videos do canal de jogos, visao de tras do personagem (jogo de acao dificil). Tudo desenho nosso.
arena(u,d) cenario; heroi(img,x,g,...) de costas; chefe(img,x,g,...) de frente; hud(img,vida,...)"""
from pecas import *
_AR={}
def arena(u,d=0.,cor='#8aa8ff',W=420):
    """patio de castelo em ruina: lua, torres, arcos, piso em perspectiva; d = passo da camera para o lado"""
    if 'c' not in _AR:
        s=grad(['#0c1024','#1a2246','#3a3a6a','#7a5a7a','#b8806a'],60,262); r=noise(5)
        for i in range(70): y=int(r.uniform(0,170)); s[y,int(r.uniform(0,AW))]=hx('#e8e4f0' if i%3 else '#8aa8ff')
        light(s,196,176,84,cor,.6); disc(s,196,176,27,hx('#fff8e7')); disc(s,188,170,5,hx('#e0d8c8')); disc(s,204,184,7,hx('#e0d8c8')); disc(s,206,166,3,hx('#e0d8c8'))
        L=[]
        for k,(b,e,j) in enumerate((('#2a2a50','#4a4a7a','#ffb040'),('#1a1830','#3a3658','#ff8a2a'))):
            a=np.zeros((AH,W,3),np.uint8); q=noise(20+k); x=0
            while x<W:
                w=int(q.uniform(26,46)); h=int(q.uniform(60,130) if k==0 else q.uniform(20,96)); y=262-h; X2=min(W,x+w); a[y:262,x:X2]=hx(b); a[y:262,x]=hx(e); a[y,x:X2]=hx(e)
                for c in range(x,X2-4,8): a[max(0,y-6):y,c:min(X2,c+4)]=hx(b)
                if h>88:                                    # torre com telhado em ponta
                    for t in range(30): z=int((w/2)*(1-t/30)); a[y-6-t,x+w//2-z:min(W,x+w//2+z)]=hx(b); 
                    a[y-36:y-6,min(W-1,x+w//2)]=hx(e)
                for t in range(int(h//26)):
                    if q.random()<.55: X=x+int(q.uniform(5,w-8)); Y=y+10+t*24; a[Y:Y+9,X:min(W,X+4)]=hx(j); a[Y-1,X:min(W,X+4)]=hx('#ffe28a')
                for _ in range(int(w*h/60)): X=x+int(q.uniform(1,w-4)); Y=y+int(q.uniform(2,h-2)); a[Y,X:min(W,X+4)]=hx(e)
                x+=w+int(q.uniform(-2,18))
            L.append(a)
        _AR['c']=(s,L)
    s,L=_AR['c']; img=s.copy()
    for a,v in zip(L,(.25,.55)): q=np.roll(a,-int(d*v)%W,1)[:,:AW]; m=q.any(-1); img[m]=q[m]
    for i in range(3):                                      # neblina entre as torres e o patio
        y=236+i*9; n=(np.sin((xx+u*9*(i+1)+i*60)*.03)+np.sin((xx-u*6)*.071+i))*.25+.5; g=(yy>=y-16)&(yy<264)&(BAY<n*.55); img[g]=(img[g]*.6+np.array(hx('#8a7a98'))*.4).astype(np.uint8)
    h=262; z=60/np.maximum(yy-h+7.,7.); tx=np.floor(((xx-135)*z/12+d/26.)).astype(int); tz=np.floor(z*2.6).astype(int); g=yy>=h; k=((tx*7+tz*13)%5); C_=np.array([hx(c) for c in('#4a4558','#524c60','#443f52','#5a5468','#4e485c')]); img[g]=C_[k][g]; fr=(np.abs(((xx-135)*z/12+d/26.)%1-.5)>.46)|((z*2.6)%1<.07); img[g&fr]=hx('#26222e'); f=np.clip((yy-h)/218.,0,1); n=g&(BAY*.6+f*.7>.78); img[n]=(img[n]*.72).astype(np.uint8); light(img,196,268,110,'#c8a0b0',.5,.22)
    r=noise(8)
    for i in range(16): q=r.uniform(0,1); y=int(268+q*q*200); x=int((r.uniform(0,AW+60)-d*(.6+q*1.6))%(AW+60)-30); w=int(3+q*9); rect(img,x-1,y-1,w+2,int(w*.6)+2,I_); rect(img,x,y,w,int(w*.6),hx('#6f6880')); rect(img,x,y,w,1,hx('#a89ab0'))
    for i in range(22): a=(u*(.08+.1*r.random())+r.random())%1; rect(img,int((r.uniform(0,AW)+12*sin(u*1.6+i)-d)%AW),int(430-a*300),2 if i%4 else 1,2 if i%4 else 1,hx(('#ff8a2a','#ffb040','#ffe28a')[i%3]))
    return img
def coluna(img,x,w,u=0):
    """coluna rachada de primeiro plano"""
    rect(img,x-2,0,w+4,AH,I_); textura(img,x,0,w,AH,('#6a6478','#746e84','#625c70','#7e788e'),4,4); rect(img,x,0,3,AH,hx('#b0a8c0')); rect(img,x+w-7,0,7,AH,hx('#403a4c'))
    for i in range(1,4): X=x+i*w//4; rect(img,X,0,2,AH,hx('#4a4458')); rect(img,X+2,0,1,AH,hx('#8a849a'))
    for y in range(40,AH,92): rect(img,x-2,y,w+4,3,I_); rect(img,x,y+3,w,1,hx('#a89ab0'))
ACO=('#2c303a','#4a515e','#6f7885','#98a2ae','#dfe6ee')
def heroi(img,x,g,u,s=1.15,bebe=0.,espada=True,dor=0.,cape='#8a2438',anda=0.):
    """cavaleiro de costas. bebe 0..1 levanta o frasco; dor inclina pro lado"""
    b=int(1.4*sin(u*3.2)); L=lambda a,h:(x+a*s+dor*h*.18*s,g-h*s-(b if h>30 else 0)); R=lambda a,h,w,q,c:rect(img,*L(a,h),w*s,q*s,hx(c) if isinstance(c,str) else c); sombra(img,x,g+1,30*s,6*s,.5)
    for i,a in enumerate((-13,3)): o=4*sin(u*9+i*3.14)*anda; R(a-1,31+o,12,32,I_); R(a,30+o,10,28,ACO[1]); R(a,30+o,3,28,ACO[2]); R(a,14+o,10,3,ACO[3]); R(a-1,5+o,12,6,ACO[0]); R(a-1,5+o,12,1,ACO[2])
    v=[(-18,72),(18,72)]+[(22-i*5.5,13+(3 if i%2 else -2)+2.4*sin(u*4+i*1.3)) for i in range(9)]; poli(img,[L(a+(1-h/72)*2.5*sin(u*2.6),h) for a,h in v],cape)
    for i in range(-3,4): p=L(i*3.6,68); q=L(i*5.6+(2.5*sin(u*2.6)),18); line(img,*p,*q,hx('#5a1428' if i%2 else '#b8404a'),2 if i%2 else 1)
    R(-13,60,26,2,'#e0b050'); R(-3,63,6,7,'#e0b050'); R(-2,62,2,2,'#fff0a0')
    # braco direito e espada
    if espada: p,q=L(24,40),L(36,4); line(img,*L(23,45),*L(37,0),I_,int(7*s)); line(img,*p,*L(36.5,2),hx(ACO[3]),int(4*s)); line(img,*p,*L(36.5,2),hx(ACO[4]),1); line(img,*L(18,38),*L(30,43),I_,6); line(img,*L(18,38),*L(30,43),hx('#e0b050'),3)
    line(img,*L(19,66),*L(23,45),I_,int(11*s)); line(img,*L(19,66),*L(23,45),hx(ACO[1]),int(8*s)); line(img,*L(18,66),*L(22,46),hx(ACO[2]),2); disc(img,*map(int,L(23,43)),int(5*s),I_); disc(img,*map(int,L(23,43)),int(4*s),hx('#7a4e30'))
    k=ease(cl(bebe)); el=(lerp(-24,-32,k),lerp(52,64,k)); ma=(lerp(-24,-17,k),lerp(40,87,k))
    line(img,*L(-19,67),*L(*el),I_,int(11*s)); line(img,*L(-19,67),*L(*el),hx(ACO[1]),int(8*s)); line(img,*L(*el),*L(*ma),I_,int(10*s)); line(img,*L(*el),*L(*ma),hx(ACO[2]),int(7*s))
    if k<.05: p=L(-27,46); oval(img,*p,14*s,18*s,'#160c1c'); oval(img,*p,12*s,16*s,'#6f7885'); oval(img,*p,9*s,13*s,'#2f4a6a'); oval(img,*p,4*s,5*s,'#e0b050'); R(-31,57,2,8,ACO[4])
    for a in(-19,19): p=L(a,70); oval(img,*p,11*s,8*s,'#160c1c'); oval(img,*p,9.5*s,6.6*s,ACO[2]); oval(img,p[0]-1,p[1]-1.5*s,7*s,3.6*s,ACO[3]); R(a-7,66,14,1,'#e0b050')
    R(-10,95,20,24,I_); R(-9,94,18,22,ACO[2]); R(-9,94,5,22,ACO[3]); R(5,94,4,22,ACO[1]); R(-7,97,14,4,I_); R(-6,96,12,3,ACO[3]); R(-1,96,2,24,ACO[4]); R(-9,80,18,2,'#e0b050'); R(-10,74,20,3,ACO[0])
    for i in range(7): t=i/6; a=2.6*sin(u*3+i*.6)*t; R(-2+a-t*9,101-i*4.2,5,5,('#b8404a','#e0606a','#8a2438')[i%3])   # penacho
    if k>.05:
        p=L(-14,91); light(img,p[0],p[1],int(30*k),'#ff5a4a',.55*k); disc(img,*map(int,p),int(7*s),I_); disc(img,*map(int,p),int(5.4*s),hx('#ff5a4a')); disc(img,int(p[0]-2),int(p[1]-2),2,hx('#ffd0c0')); R(-16,102,4,6,I_); R(-15,102,2,5,'#e0b050'); disc(img,*map(int,L(-18,86)),int(4.5*s),hx('#7a4e30'))
def cura(img,x,g,u,k=1.):
    if k<=0: return
    light(img,x,g-54,62,'#ffe28a',.5*k)
    for i in range(18): a=(u*1.3+i/18)%1; rect(img,x+30*sin(i*2.4+a*3),g-6-a*108,2,5 if i%3 else 3,hx(('#ffe28a','#fff8e7','#ffb040')[i%3]))
def rola(img,x,g,a,cape='#8a2438'):
    """cambalhota: bola de capa e aco girando"""
    sombra(img,x,g+1,30,6,.5)
    def f(s): disc(s,135,240,25,I_); disc(s,135,240,23,hx(cape)); [line(s,135,240,135+cos(q)*22,240+sin(q)*22,hx('#5a1428'),2) for q in(.4,1.5,2.7,3.9,5.2)]; disc(s,146,228,10,I_); disc(s,146,228,8,hx(ACO[3])); rect(s,142,222,3,12,hx(ACO[4])); rect(s,117,246,16,9,I_); rect(s,118,247,14,7,hx(ACO[2])); rect(s,134,254,18,7,I_); rect(s,135,255,16,5,hx(ACO[1])); rect(s,122,226,10,2,hx('#e0b050'))
    gira(img,f,a,(x,g-24),(135,240),1.1)
    for i in range(7): t=(a*.6+i/7)%1; disc(img,int(x-26-t*34+i*3),int(g-2-t*12),int(2+t*4),hx('#8a8098'))
PO={'espera':((-24,58),(26,60),-.5),'ergue':((-10,104),(8,128),.35),'golpe':((6,56),(-16,48),-2.35),'preso':((0,40),(-14,34),-2.75),'fogo':((-34,92),(24,54),-.4)}   # maos esq/dir, angulo da espada
def chefe(img,x,g,u,de='espera',para=None,k=0.,s=1.,bola=0.):
    """guardiao de manto, mascara e coroa de galhos; mistura a pose de->para por k; bola = fogo na mao"""
    A=PO[de]; B=PO[para or de]; k=ease(cl(k)); mix=lambda a,b:tuple(lerp(i,j,k) for i,j in zip(a,b)); me,md=mix(A[0],B[0]),mix(A[1],B[1]); an=lerp(A[2],B[2],k); inc=(max(0,60-md[1])*.22); b=1.6*sin(u*2.1); L=lambda a,h:(x+(a-inc*h/110)*s,g-h*s-b*(h>40)); R=lambda a,h,w,q,c:rect(img,*L(a,h),max(1,w*s),max(1,q*s),hx(c) if isinstance(c,str) else c); sombra(img,x,g,46*s,8*s,.55)
    def esp():
        q=L(*md); dx,dy=sin(an),-cos(an)
        P=lambda t,w=0:(q[0]+dx*t*s-dy*w*s,q[1]+dy*t*s+dx*w*s); light(img,*P(50),int(46*s),'#ff7a2a',.55); poli(img,[P(-14,-3),P(8,-3),P(8,3),P(-14,3)],'#7a4e30'); poli(img,[P(6,-13),P(12,-13),P(12,13),P(6,13)],'#e0b050'); poli(img,[P(12,-7),P(80,-5),P(94,0),P(80,5),P(12,7)],'#3a2a38'); poli(img,[P(16,-2),P(82,-1),P(82,1),P(16,2)],'#ff8a2a',None)
        for i in range(12): t=(u*1.8+i/12)%1; e=P(18+i*6,(-1)**i*3); rect(img,e[0]-1+2*sin(u*9+i),e[1]-t*15*s,3 if t<.5 else 2,3,hx(('#ffe28a','#ffb040','#ff7a2a','#c8303a')[int(t*4)]))
    atras=an>-1; atras and esp()
    h=[(-18,92),(18,92),(25,56)]+[(38-i*8.4,(5 if i%2 else -1)+1.8*sin(u*3+i)) for i in range(10)]+[(-25,56)]; poli(img,[L(*p) for p in h],'#3a2a4e')
    for i in range(-4,5): line(img,*L(i*3.6,86),*L(i*8+2*sin(u*2+i),6),hx('#221634' if i%2 else '#5a4478'),max(1,int((3 if i%2 else 1)*s)))
    poli(img,[L(*p) for p in((-9,60),(9,60),(12,4),(0,-1),(-12,4))],'#6a2438'); [R(-6,52-i*11,12,2,'#e0b050') for i in range(5)]; [R(-1.5,50-i*11,3,5,'#e0b050') for i in range(4)]
    poli(img,[L(*p) for p in((-17,93),(17,93),(12,62),(-12,62))],'#8a7450'); poli(img,[L(*p) for p in((-13,90),(0,86),(13,90),(8,66),(-8,66))],'#c8a860'); R(-1,86,2,20,'#6a5434'); R(-13,64,26,5,I_); R(-12,63,24,3,'#e0b050'); disc(img,*map(int,L(0,61)),max(2,int(4*s)),hx('#ff7a2a'))
    for a,m in((-19,me),(19,md)):
        e=((a+m[0])/2+(8 if a>0 else -8),(86+m[1])/2-4); 
        for c,w in((I_,13),(hx('#4a3664'),10)): line(img,*L(a,86),*L(*e),c,int(w*s)); line(img,*L(*e),*L(*m),c,int(w*s))
        line(img,*L(a-2,88),*L(e[0]-2,e[1]+2),hx('#7a5c9a'),max(1,int(2*s))); disc(img,*map(int,L(*m)),int(6*s),I_); disc(img,*map(int,L(*m)),int(4.6*s),hx('#d8c8b0'))
        p=L(a,89); oval(img,*p,13*s,9*s,'#160c1c'); oval(img,*p,11*s,7*s,'#8a7450'); oval(img,p[0],p[1]-2*s,8*s,3*s,'#e0c880'); [R(a+j*6-1,100,2.4,7,'#c8a860') for j in(-1,0,1)]
    c=L(0,106); oval(img,*c,14*s,17*s,'#160c1c'); oval(img,*c,12*s,15*s,'#2a1c3e'); oval(img,c[0],c[1]+1*s,8.6*s,11.6*s,'#160c1c'); oval(img,c[0],c[1]+1*s,7.4*s,10.4*s,'#e8dcc8'); R(-7,102,3,8,'#c0b098'); R(3.6,99,1.6,6,'#c0b098')
    for a in(-3.4,3.4): R(a-2,108,4.4,3.4,I_); R(a-1,107.4,2.4,2,'#ff8a2a')
    R(-.6,105,1.4,6,'#a89478'); [R(-3+i*2,98,1,3,I_) for i in range(4)]; light(img,c[0],c[1],int(20*s),'#ff7a2a',.3)
    for d in(-1,1):
        for (a,b1),(a2,b2) in(((6,120),(13,134)),((13,134),(11,148)),((13,134),(23,142)),((9,126),(20,128))): line(img,*L(d*a,b1),*L(d*a2,b2),I_,max(3,int(5*s))); line(img,*L(d*a,b1),*L(d*a2,b2),hx('#c8a860'),max(1,int(2*s)))
    atras or esp()
    if bola>0: fogo(img,*L(me[0],me[1]+16),(4+12*bola)*s,u)
def fogo(img,x,y,r,u,cauda=None):
    light(img,x,y,int(r*4.2),'#ff8a2a',.75)
    if cauda:
        for i in range(16): t=i/16; q=r*(1-t); X=lerp(x,cauda[0],t*.55)+2*sin(u*20+i); Y=lerp(y,cauda[1],t*.55)-2*sin(u*15+i*2); disc(img,int(X),int(Y),max(1,int(q)),hx(('#ffb040','#ff7a2a','#c8303a')[min(2,int(t*3))]))
    disc(img,int(x),int(y),int(r+2),hx('#c8303a')); disc(img,int(x),int(y),int(r),hx('#ff7a2a')); disc(img,int(x),int(y),int(r*.72),hx('#ffb040')); disc(img,int(x),int(y),max(1,int(r*.42)),hx('#fff8e7'))
    for i in range(9): a=i*.7+u*7; q=r*(1.15+.35*sin(u*17+i*2)); rect(img,x+cos(a)*q-1,y+sin(a)*q-1,3,3,hx('#ffe28a' if i%2 else '#ff7a2a'))
def explode(img,x,y,t,R=60):
    if not 0<=t<.7: return
    k=eout_(t/.45); f=1-t/.7; light(img,x,y,int(R*2),'#ff8a2a',.9*f)
    for i in range(26): a=i*2.4; q=R*k*(.35+.65*((i*7)%10)/10); r=int((3+(i*5)%9)*f*1.4); disc(img,int(x+cos(a)*q),int(y+sin(a)*q*.8-t*20),r,hx(('#fff8e7','#ffe28a','#ffb040','#ff7a2a','#c8303a')[min(4,int(t/.7*5+(i%2)))])) if r>0 else 0
def eout_(u): u=cl(u); return 1-(1-u)**3
def hud(img,vida,antes=None,chefe_=.8,frascos=4,folego=1.,usa=0.,nome='VIGIA DO PÁTIO'):
    for i,(w,k,c,c2) in enumerate(((150,vida,'#c8303a','#ff8a7a'),(96,.8,'#2f6fb0','#8ac0ff'),(120,folego,'#3f9a5a','#a0e080'))):
        y=438+i*11; rect(img,63,y,w+4,8,I_); rect(img,64,y,w+2,7,hx('#8a7450')); rect(img,65,y+1,w,5,hx('#1c1624'))
        if i==0 and antes and antes>vida: rect(img,65,y+1,w*antes,5,hx('#ffe28a'))
        rect(img,65,y+1,w*cl(k),5,hx(c)); rect(img,65,y+1,w*cl(k),1,hx(c2))
    txt(img,nome,135,410,'#e8dcc8',1); rect(img,34,422,202,8,I_); rect(img,35,423,200,6,hx('#8a7450')); rect(img,36,424,198,4,hx('#1c1624')); rect(img,36,424,198*chefe_,4,hx('#c8303a')); rect(img,36,424,198*chefe_,1,hx('#ff8a7a'))
    x,y=22,434; rect(img,x-1,y-1,34,38,hx('#ffe28a') if usa else I_); rect(img,x,y,32,36,hx('#8a7450')); rect(img,x+2,y+2,28,32,hx('#1c1624')); disc(img,x+16,y+21,9,I_); disc(img,x+16,y+21,7,hx('#ff5a4a')); disc(img,x+13,y+18,2,hx('#ffd0c0')); rect(img,x+13,y+6,6,8,I_); rect(img,x+14,y+6,4,7,hx('#e0b050')); txt(img,str(frascos),x+27,y+24,'#fff8e7',1)
def dano(img,k):
    """borda vermelha de golpe tomado"""
    if k>0: e=np.hypot((xx-135)/150,(yy-240)/265); g=e+BAY*.25>1.25-.45*k; img[g]=(img[g]*.45+np.array(hx('#c8303a'))*.55).astype(np.uint8)
