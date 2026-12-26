from pecas import *
_CI={}
def cidade(u,d=0.,W=540,chao_=346,rua_=True):
    """fim de tarde na praia: predios, palmeiras e asfalto que correm com o carro"""
    if 'c' not in _CI:
        s=grad(['#2a1a4a','#7a2a6a','#e0506a','#ff9a5a','#ffd08a'],60,346); light(s,140,268,120,'#ffe28a',.6); disc(s,140,262,38,hx('#fff0a0')); [rect(s,96,250+i*9,90,2+i,hx('#ff9a6a')) for i in range(6)]; L=[]
        for k,(b,e,w) in enumerate((('#8a3a6e','#b85a80','#ffd08a'),('#4a2456','#7a3a70','#ffb040'))):
            a=np.zeros((AH,W,3),np.uint8); r=noise(60+k); x=0
            while x<W:
                ww=int(r.uniform(28,50)); h=int(r.uniform(40,120) if k==0 else r.uniform(30,84)); y=346-h; X=min(W,x+ww); a[y:346,x:X]=hx(b); a[y:346,x:x+2]=hx(e); a[y:y+2,x:X]=hx(e); (k==0 and h>80) and a.__setitem__((slice(y-16,y),x+ww//2),hx(e))
                for i in range(x+5,X-5,8):
                    for j in range(y+7,340,11):
                        if r.random()<.5: a[j:j+5,i:i+4]=hx(w if r.random()<.6 else e)
                x+=ww+int(r.uniform(0,10))
            L.append(a)
        a=np.zeros((AH,W,3),np.uint8); r=noise(9)
        for i in range(7):                                     # palmeiras
            x=int(20+i*77); h=int(r.uniform(74,112)); c=0
            for t in range(h): c=int(9*sin(t/h*1.4)); a[346-t,max(0,x+c-2):x+c+3]=hx('#2a1430' if t%7 else '#5a2a4a')
            for j in range(9):
                q=-3.3+j*.42
                for t in range(26): X=int(x+c+cos(q)*t*1.15); Y=int(346-h+sin(q)*t*.8+t*t*.028); a[Y:Y+3+(t%3==0)*3,X%W]=hx('#1c1030' if t%4 else '#3f7a5a')
        L.append(a); _CI['c']=(s,L)
    s,L=_CI['c']; img=s.copy()
    for a,v in zip(L,(.12,.3,.6)): q=np.roll(a,-int(d*v)%W,1)[:,:AW]; m=q.any(-1); img[m]=q[m]
    if rua_:
        rect(img,0,346,AW,134,hx('#2c2a3a')); textura(img,0,356,AW,124,('#2c2a3a','#32303f','#282634'),3,4); rect(img,0,346,AW,3,hx('#c8a0a0')); rect(img,0,349,AW,7,hx('#5a5468')); [rect(img,(i*70-int(d))%(AW+70)-60,404,40,6,hx('#ffe28a')) for i in range(5)]; [rect(img,(i*14-int(d))%(AW+14)-14,349,1,7,hx('#3a3448')) for i in range(21)]
        g=yy>356; q=img[np.clip(700-yy,0,345),xx]; k=g&(BAY+(yy-356)/130.<.62); img[k]=(img[k]*.72+q[k]*.28).astype(np.uint8)
    return img
def roda_(q,x,y,R,a,aro='#c2cad2'):
    disc(q,x,y,R+2,I_); disc(q,x,y,R,hx('#2c303a')); [rect(q,x+cos(a+i*.52)*(R-1)-1,y+sin(a+i*.52)*(R-1)-1,3,3,hx('#4a515e')) for i in range(12)]; disc(q,x,y,int(R*.62),I_); disc(q,x,y,int(R*.55),hx(aro)); [line(q,x,y,x+cos(a+i*1.2566)*R*.5,y+sin(a+i*1.2566)*R*.5,hx('#5a616e'),2) for i in range(5)]; disc(q,x,y,2,hx('#ffe28a'))
def auto_(img,x,y,ang=0.,tipo='cupe',cor=0,u=0.,z=1.,v=1.,sus=0,amassa=0.):
    """carro de lado, frente para a direita; (x,y) = chao no meio do carro; ang<0 levanta o bico"""
    C_=(('#d83a4a','#ff7a7a','#8a1a34'),('#3a8ad8','#8ac8ff','#1a4a8a'),('#ffb040','#ffe28a','#a8601a'),('#6a4ab8','#a88af0','#3a2470'))[cor]; a=u*22*v
    def cup(q):
        A=amassa*16; poli(q,[(76,222),(78,210),(92,204),(108,190),(142,189),(160,204),(190-A,209+A*.3),(196-A,216+A*.5),(195-A,228),(76,229)],C_[0]); poli(q,[(98,204),(111,193),(124,193),(124,204)],'#26304a'); poli(q,[(128,193),(141,193),(154,204),(128,204)],'#26304a'); line(q,101,203,112,194,hx('#8ac0ff'),1); line(q,132,203,140,194,hx('#8ac0ff'),1); disc(q,136,198,4,hx('#e2a382')); rect(q,132,192,9,4,hx('#3a2a20'))
        rect(q,80,210,112-A,2,hx(C_[1])); rect(q,78,222,116-A,5,hx(C_[2])); rect(q,126,205,1,20,hx(C_[2])); rect(q,130,212,6,2,hx(C_[2])); rect(q,186-A,211+A*.3,8,5,hx('#fff8e7')); rect(q,76,211,5,5,hx('#ff5a4a')); rect(q,68,199,16,4,I_); rect(q,69,200,14,2,hx(C_[1])); rect(q,74,202,3,8,I_); rect(q,140,215,24,2,hx('#fff8e7')); rect(q,72,224,6,3,hx('#98a2ae'))
        for X in(98,172-int(A)): disc(q,X,227,14,I_); roda_(q,X,229+sus,11,a)
    def pic(q):
        for X in(94,178): roda_(q,X,224+sus,16,a,'#ffb040'); line(q,X,222+sus,X+(10 if X<130 else -10),204,I_,5); line(q,X,222+sus,X+(10 if X<130 else -10),204,hx('#ffe28a'),3); [line(q,X+i*2,206+i*3+0,X+6+i*2 if X<130 else X-6+i*2,208+i*3,hx('#c8303a'),1) for i in range(4)]
        poli(q,[(70,206),(70,192),(116,190),(124,172),(148,172),(162,190),(198,194),(204,204),(200,210),(74,210)],C_[0]); poli(q,[(129,176),(146,176),(157,190),(124,190)],'#26304a'); disc(q,139,185,6,I_); disc(q,139,185,5,hx('#e8e4f0')); rect(q,139,183,6,4,hx('#3a4868'))
        for p,r_ in(((120,172),(96,190)),((124,166),(150,166)),((124,166),(124,190)),((150,166),(160,188)),((104,172),(124,166))): line(q,*p,*r_,I_,4); line(q,*p,*r_,hx('#c2cad2'),2)
        disc(q,92,186,11,I_); disc(q,92,186,9,hx('#2c303a')); disc(q,92,186,4,hx('#98a2ae')); rect(q,72,194,48,3,hx(C_[1])); rect(q,160,193,38,2,hx(C_[1])); rect(q,74,205,126,5,hx(C_[2])); disc(q,112,201,7,hx('#fff8e7')); txt(q,'7',112,197,'#d83a4a',1); rect(q,196,196,8,5,hx('#fff8e7')); rect(q,126,163,24,4,I_); [rect(q,128+i*6,161,4,5,hx('#ffe28a')) for i in range(4)]; rect(q,204,202,6,6,I_)
        [rect(q,164+i*5,199,3,4,hx('#ffe28a')) for i in range(5)]
    gira(img,cup if tipo=='cupe' else pic,ang,(x,y-14*z),(135,226),z)
def rampa_(img,x0,x1,y0,y1,terra=False):
    """rampa de madeira (ou de terra) de (x0,y0) ate (x1,y1)"""
    P=[(x0,y0),(x1,y1),(x1,y0)] if x1>x0 else [(x1,y0),(x1,y1),(x0,y0)]; poli(img,P,'#7a4a34' if terra else '#8a5a34'); a,b=min(x0,x1),max(x0,x1); r=noise(int(a)+3)
    for x in range(a,b,1 if terra else 9):
        t=(x-x0)/(x1-x0); y=y0+(y1-y0)*t; 
        if terra: r.random()<.5 and rect(img,x,int(r.uniform(y+4,max(y+5,y0-3))),4,2,hx('#5c3626' if x%2 else '#a0643e'))
        else: rect(img,x,y+4,2,max(0,y0-y-4),hx('#5a3620')); x%2 and line(img,x,y0,min(b,x+18),y+6,hx('#6a4228'),2)
    line(img,x0,y0,x1,y1,I_,7); line(img,x0,y0-1,x1,y1-1,hx('#d89a5a' if not terra else '#c08050'),4); line(img,x0,y0-3,x1,y1-3,hx('#ffd08a' if not terra else '#e0a870'),1)
def poeira_(img,x,y,u,n=12,v=40,c=('#c8a090','#a88078','#e0c0a0')):
    for i in range(n): t=(u*1.3+i/n)%1; disc(img,int(x-t*v-i%3*5),int(y-3-t*12*(1+i%2)),int(2+t*6),hx(c[i%3])) if t<.85 else 0
@cena('#ff6a8a',(135,262,112),'gta rampa voa predio cima jogo abre comenta')
def voo(u,m):
    """o carro voa por cima do terraco, com o placar do jogo"""
    d=u*64; img=cidade(u,d,rua_=False); y0=330; o=int(d*.95)
    for i in range(-1,4):
        x=i*150-o%150; w=112; k=(i+o//150)%3; h=(0,14,26)[k]; rect(img,x-2,y0-h-2,w+4,AH,I_); rect(img,x,y0-h,w,AH,hx(('#5a3a6a','#6a3a5a','#4a3a6e')[k])); rect(img,x-4,y0-h-6,w+8,8,I_); rect(img,x-3,y0-h-5,w+6,5,hx('#c890a0')); [rect(img,x+9+j*20,y0-h+14+l*24,12,14,hx('#ffd08a' if (j*3+l*5+k+i)%4 else '#2a1a4a')) for j in range(5) for l in range(6)]; rect(img,x+14,y0-h-24,24,19,I_); rect(img,x+16,y0-h-22,20,17,hx('#8a7a98')); [rect(img,x+18,y0-h-19+j*4,16,1,hx('#4a3a5a')) for j in range(4)]; rect(img,x+80,y0-h-44,2,39,I_); rect(img,x+72,y0-h-38,18,2,I_)
    y=246+int(12*sin(u*2.1)); auto_(img,130,y,-.16+.1*sin(u*1.7),'cupe',0,u); [rect(img,int(x_),int(y-46+j*13),int(24+j*7%20),1,hx('#fff0d0')) for j,x_ in enumerate(((u*-300+k*61)%300-30 for k in range(6)))]
    [rect(img,64-j*7-int(u*40+j)%4,y-14+int(2*sin(u*20+j)),6,3,hx(('#ffe28a','#ff8a5a','#c85a7a')[j%3])) for j in range(5)]
    rect(img,24,404,96,40,I_); rect(img,26,406,92,36,hx('#1c1430')); txt(img,'SALTO',72,411,'#ff8ab0',1); txt(img,f'{int(40+u*31)%200} M',72,422,'#fff8e7',2); disc(img,214,420,27,I_); disc(img,214,420,25,hx('#3a2a56')); line(img,192,432,236,406,hx('#8a7ab0'),5); line(img,204,398,222,442,hx('#8a7ab0'),4); poli(img,[(214,412),(220,426),(214,422),(208,426)],'#ffe28a'); return img
def deserto_(u,d=0.):
    img=grad(['#3a7ac8','#8ac0e8','#ffe0b0','#ffc890'],60,346).copy(); disc(img,216,176,17,hx('#fff8e7')); light(img,216,176,60,'#ffe28a',.5)
    for l,(b,a,c,e,v) in enumerate(((320,60,'#c08070','#e0a888',.1),(338,34,'#a06050','#c88068',.3))):
        x=np.arange(AW)+d*v; h=(b-a*np.clip(np.sin(x*.021+l*2)*1.6+.4*np.sin(x*.07),0,1)).astype(int); 
        for i in range(AW): img[h[i]:347,i]=hx(c); img[h[i]:h[i]+2,i]=hx(e); img[h[i]+16:min(347,h[i]+19),i]=hx(e)
    textura(img,0,346,AW,134,('#c88a5a','#d09464','#be8052'),5,5); rect(img,0,346,AW,2,hx('#f0c090')); r=noise(6)
    for i in range(12): X=int((r.uniform(0,AW+40)-d)%(AW+40)-20); Y=int(356+r.uniform(0,110)); rect(img,X-1,Y-1,10,6,I_); rect(img,X,Y,8,4,hx('#8a5a44')); rect(img,X,Y,8,1,hx('#e0b088'))
    return img
def casinha(img,x,g,s=0):
    rect(img,x-1,g-31,42,32,I_); rect(img,x+1,g-29,38,29,hx(('#8a5a3a','#7a4a34')[s%2])); [rect(img,x+1,g-29+j*5,38,1,hx('#5a3620')) for j in range(6)]; poli(img,[(x-6,g-28),(x+20,g-46),(x+46,g-28)],'#6a3a34'); rect(img,x+8,g-20,8,10,hx('#2a1a20')); rect(img,x+25,g-18,9,18,hx('#2a1a20')); rect(img,x+7,g-21,10,1,hx('#d89a5a'))
def traj(k,xa,ya,xb,yb,h): return lerp(xa,xb,k),lerp(ya,yb,k)-4*h*k*(1-k)
@cena('#ffb040',(135,262,112),'picape piloto metros saltou recorde')
def picape(u,m):
    """picape de corrida salta por cima de uma cidade fantasma"""
    k=cl((u-.1)/1.9); img=deserto_(u); rampa_(img,-20,46,346,306,True); rampa_(img,290,228,346,306,True); [casinha(img,66+i*50,346,i) for i in range(3)]; x,y=traj(k,46,304,228,304,74); a=lerp(-.5,.42,k); 
    for i in range(int(k*18)): q=i/18; X,Y=traj(q,46,300,228,300,74); rect(img,X,Y,3,3,hx('#fff8e7'))
    auto_(img,x,y,a,'pic',2,u,.72,sus=5 if .05<k<.95 else 0); k<.3 and poeira_(img,40,304,u); k>=1 and poeira_(img,222,308,u,14,60); 
    if m('cento')>-.1: line(img,46,194,228,194,I_,5); line(img,46,194,228,194,hx('#fff8e7'),2); [rect(img,X,186,2,16,hx('#fff8e7')) for X in(46,227)]; txt(img,'115 M',137,166,'#ffe28a',3)
    return img
@cena('#ffb040',(135,262,112),'carro comum rampa fazer isso')
def pronto(u):
    """carro comum parado na frente da rampa, motor ligado"""
    img=cidade(u); rampa_(img,150,262,346,276); auto_(img,84,346-(int(u*14)%2),0,'cupe',1,0,1.); [disc(img,int(22-((u*1.2+i/6)%1)*30),int(336-((u*1.2+i/6)%1)*16),int(2+((u*1.2+i/6)%1)*6),hx('#a898b0')) for i in range(6)]; light(img,158,330,46,'#fff0a0',.5,.5); txt(img,'?',212,214,'#ffe28a',6); return img
@cena('#58e070',(135,262,112),'campo futebol inteiro metros',)
def campo(u,m):
    """campo de 105 m visto de cima e o salto de 115 passando dele"""
    img=np.zeros((AH,AW,3),np.uint8); img[:]=hx('#2f6a3a'); q_=noise(7); [rect(img,int(q_.uniform(0,AW)),int(q_.uniform(0,AH)),5,2,hx('#3f8a4e' if i%2 else '#24542e')) for i in range(260)]; x0,x1=30,222; y0,y1=202,318; w=x1-x0
    for i in range(8): rect(img,x0+i*w/8,y0,w/8+1,y1-y0,hx('#4fae5a' if i%2 else '#439a4e'))
    L=hx('#fff8e7'); [rect(img,*a,L) for a in((x0,y0,w,2),(x0,y1-2,w,2),(x0,y0,2,y1-y0),(x1-2,y0,2,y1-y0),((x0+x1)//2-1,y0,2,y1-y0))]; o=np.abs(np.hypot(xx-(x0+x1)/2,yy-258)-18)<1.2; img[o]=L
    for X,s in((x0,1),(x1,-1)): a=X if s>0 else X-30; rect(img,a,228,30,2,L); rect(img,a,286,30,2,L); rect(img,X+s*30-1,228,2,60,L); rect(img,X-(6 if s>0 else 0),246,6,24,hx('#c2cad2'))
    r=noise(4); [rect(img,int(r.uniform(x0+8,x1-8)+4*sin(u*2+i)),int(r.uniform(y0+8,y1-8)+3*sin(u*1.6+i*2)),4,4,hx('#ff5a4a' if i%2 else '#58b8ff')) for i in range(16)]
    k=ease(cl((u-.15)/1.3)); X=x0+w*115/105*k; line(img,x0,190,X,190,I_,7); line(img,x0,190,X,190,hx('#ffb040'),3); rect(img,x0,184,3,13,hx('#ffb040')); rect(img,X-2,184,3,13,hx('#ffb040')); sombra(img,X,262,20,8,.35)
    def cima(q): rect(q,115,230,42,20,I_); rect(q,117,232,38,16,hx('#ffb040')); rect(q,132,233,12,14,hx('#26304a')); rect(q,118,234,12,12,hx('#a8601a')); rect(q,117,239,38,2,hx('#fff8e7')); [rect(q,a,b,8,4,I_) for a in(119,146) for b in(227,249)]
    cola(img,cima,1,(X,250-int(26*sin(k*3.14))),(136,240)); txt(img,'CAMPO 105 M',126,326,'#fff8e7',1); k>.95 and txt(img,'115 M',135,164,'#ffe28a',2); return img
@cena('#ffb040',(135,252,114),'hora rampa conta velocidade')
def ponteiro(u,m):
    """velocimetro grande por cima da picape chegando na rampa"""
    d=u*260; img=deserto_(u,d); auto_(img,96,352-int(u*15)%2,0,'pic',2,u,1.,2.); poeira_(img,52,352,u,18,60); [rect(img,(k*61-int(u*420))%300-20,310+k*7,30,1,hx('#fff0d0')) for k in range(5)]
    cx,cy,R=135,222,64; disc(img,cx,cy,R+4,I_); disc(img,cx,cy,R+2,hx('#98a2ae')); disc(img,cx,cy,R-1,hx('#141a2c')); v=140*ease(cl((u-.1)/1.3))+1.5*sin(u*17); A=lambda q:2.35+q/180*4.7
    for q in range(0,181,10): c,s=cos(A(q)),sin(A(q)); f=8 if q%20==0 else 4; line(img,cx+c*(R-5),cy+s*(R-5),cx+c*(R-5-f),cy+s*(R-5-f),hx('#ff5a4a' if q>=140 else '#fff8e7'),2 if f>4 else 1)
    line(img,cx,cy,cx+cos(A(v))*(R-16),cy+sin(A(v))*(R-16),hx('#ff5a4a'),3); disc(img,cx,cy,6,hx('#c2cad2')); txt(img,str(int(v)),cx,cy+18,'#ffe28a',3); txt(img,'KM/H',cx,cy+42,'#c2cad2',1); return img
@cena('#ff5a4a',(135,258,112),'cai carro andares chao dez hora')
def queda(u,m):
    """predio de dez andares; o carro cai ao lado e chega a quase 90"""
    img=cidade(u); x,w=26,110; rect(img,x-2,160,w+4,188,I_); rect(img,x,162,w,186,hx('#6a3a6e'))
    for j in range(10): y=164+j*18.4; rect(img,x,y+16,w,2,hx('#4a2456')); [rect(img,x+22+i*22,y+3,13,11,hx('#ffd08a' if (i*3+j*5)%4 else '#2a1a4a')) for i in range(4)]; txt(img,str(10-j),x+11,int(y+4),'#fff8e7',1)
    rect(img,x-4,156,w+8,6,I_); rect(img,x-3,157,w+6,3,hx('#c890a0')); b=m('chão')+.15; k=cl((b+1.0)/1.0) if b<0 else 1; y=lerp(176,344,k*k); auto_(img,194,y,.12+.5*k if b<0 else .0,'cupe',1,u,.8,amassa=1. if b>=0 else 0)
    if b<0: [rect(img,166+i*11,int(y)-70-(i*17)%30,1,26,hx('#fff0d0')) for i in range(6)] if k>.1 else 0
    else: estilhaco(img,194,340,b,34,6,('#8ac8ff','#3a8ad8','#c2cad2','#ffe28a'),160,300,350); poeira_(img,190,350,u,14,50); light(img,194,336,80,'#ffb040',.7*max(0,1-b/.4))
    v=int(88*k); rect(img,160,388,84,34,I_); rect(img,162,390,80,30,hx('#1c1430')); txt(img,f'{v}',188,396,'#ff8a7a',3); txt(img,'KM/H',224,403,'#c2cad2',1); return img
@cena('#58e070',(135,262,112),'pousa outra rampa pancada aos poucos profissional piloto')
def pouso(u,m):
    """a picape desce encostando na rampa e a mola trabalha"""
    img=deserto_(u); rampa_(img,262,96,346,246,True); v=u; k=v/.5
    if v<.5: x,y=lerp(50,120,k),lerp(166,262,k*k); a=.2+.35*k; s=6
    else: q=1-(1-cl((v-.5)/2.6))**2; x,y=lerp(120,236,q),lerp(262,332,q); a=.55; s=int(-4*cos((v-.5)*14)*max(0,1-(v-.5)/.6))
    auto_(img,x,y,a,'pic',2,u,.82,sus=s); v>.5 and poeira_(img,x-30,y-14,u,14,54)
    if v>.5: [line(img,x-54-j*5,y-58+j*5,x-40-j*5,y-50+j*5,hx('#58e070'),2) for j in range(3)]
    return img
@cena('#ff5a4a',(135,256,114),'coluna motorista sem para uma vez',ossos=(135,250,150))
def coluna_(u,m):
    """raio X do motorista no banco: a pancada sobe pela coluna"""
    img=fundo(['#0c1424','#16304a','#0c1424']); [rect(img,0,y,AW,1,hx('#1c3a56')) for y in range(130,480,12)]; k=m('coluna'); h=max(0,k); c=int(9*ease(cl(k/.2))) if k>0 else 0
    poli(img,[(168,360),(176,176),(194,170),(206,184),(200,366)],'#26405e'); poli(img,[(84,352),(200,352),(204,378),(80,378)],'#26405e'); B='#c8ecff' if k<0 else '#ffb0a0'
    disc(img,128,176+c,25,I_); disc(img,128,176+c,23,hx('#3a6a8a')); disc(img,128,174+c,18,hx('#c8ecff')); rect(img,113,186+c,24,12,hx('#c8ecff')); disc(img,119,174+c,5,I_); rect(img,112,182+c,4,4,I_); [rect(img,114+i*5,192+c,1,6,I_) for i in range(5)]
    for i in range(13):                                      # vertebras
        t=i/12; y=206+c*(1-t)+i*11.2*(1-.004*c*i/12); x=138+9*sin(t*3.14)+4*t; q=k>0 and i in(7,8); rect(img,x-9,y-1,18,9,I_); rect(img,x-8,y,16,7,hx('#ff5a4a' if q else B)); rect(img,x+8,y+2,6,3,hx('#8ab8d0')); q and light(img,x,y+3,26,'#ff5a4a',.7+.3*sin(u*12))
        if 1<i<8: L=30-abs(i-4)*3; [rect(img,x-9-j,y+3+(j/L)**2*9,1,2,hx('#6a9ab8')) for j in range(L)]
    poli(img,[(116,346),(160,340),(166,356),(140,366),(112,360)],'#c8ecff'); line(img,122,356,60,346,I_,13); line(img,122,356,60,346,hx('#c8ecff'),8); line(img,60,346,52,410,I_,11); line(img,60,346,52,410,hx('#c8ecff'),7); line(img,130,218+c,84,262,I_,8); line(img,130,218+c,84,262,hx('#8ab8d0'),5); line(img,84,262,56,250,I_,8); line(img,84,262,56,250,hx('#8ab8d0'),5); o=np.abs(np.hypot((xx-46)*1.6,yy-246)-26)<2.6; img[o]=hx('#58b8ff')
    if k>-.15: [line(img,140+d*6,440-((u*90+j*22)%66),140,430-((u*90+j*22)%66),hx('#ff5a4a'),3) for j in range(3) for d in(-1,1)]
    return img
@cena('#ffb040',(135,262,112),'rodas frente rampa saem cair bico mergulha carro',frente=(196,262,150))
def bico(u,m):
    """camera lenta: a frente sai da rampa e ja cai; a traseira ainda sobe; o carro gira de bico"""
    img=cidade(u,u*20); rampa_(img,-30,120,346,262); b=m('mergulha')+.1; k=cl(u/3.6); 
    if b<0: x=lerp(70,120,k); y=lerp(290,258,cl(k*1.4)); a=lerp(-.5,-.14,ease(cl((k-.25)/.75)))
    else: q=cl(b/.9); x=lerp(120,196,q); y=lerp(258,330,q*q); a=lerp(-.14,.95,ease(q))
    auto_(img,x,y,a,'cupe',1,u,.95,.4)
    if b<0 and k>.2: X,Y=x+52,y-30; [line(img,X+16,Y+20+j*10,X+22,Y+28+j*10,hx('#ff5a4a'),3) or line(img,X+28,Y+20+j*10,X+22,Y+28+j*10,hx('#ff5a4a'),3) for j in(0,1)]; X=x-52; [line(img,X-6,y-42-j*10,X,y-50-j*10,hx('#58e070'),3) or line(img,X+6,y-42-j*10,X,y-50-j*10,hx('#58e070'),3) for j in(0,1)]
    return img
@cena('#58e070',(135,256,114),'filme duble peso mala')
def mala(u,m):
    """raio X do carro de dubles: gaiola e pesos no porta-malas seguram o bico"""
    img=painel(u); k=m('peso'); a=.16*(1-ease(cl((k+.1)/.5))); rect(img,20,350,230,8,I_); rect(img,22,351,226,5,hx('#98a2ae')); poli(img,[(135,322),(148,350),(122,350)],'#ffb040'); 
    def f(q):
        auto_(q,135,240,0,'cupe',3,0,1.); [line(q,*p,*r,hx('#ffe28a'),2) for p,r in(((104,222),(110,194)),((110,194),(142,194)),((142,194),(156,222)),((110,194),(156,222)),((104,222),(142,194)))]
        rect(q,164,209,26,14,I_); rect(q,166,210,22,11,hx('#98a2ae')); [rect(q,168+i*5,208,3,5,hx('#c8303a')) for i in range(4)]
        n=int(3*cl((k+.1)/.5)); [ (rect(q,80+i*8,206-(i%2)*2,9,14,I_),rect(q,81+i*8,207-(i%2)*2,7,12,hx('#c2cad2')),rect(q,81+i*8,207-(i%2)*2,7,2,hx('#ffffff'))) for i in range(n)]
    gira(img,f,a,(135,322),(135,243),1.42); txt(img,'MOTOR',208,228,'#ff8a7a',2) ; k>-.1 and txt(img,'PESO',62,228,'#a0e080',2); return img
def painel(u):
    img=grad(['#1a2236','#2a3450','#1a2236'],0,480).copy(); [rect(img,x,0,1,AH,hx('#303c58')) for x in range(0,AW,18)]; [rect(img,0,y,AW,1,hx('#303c58')) for y in range(0,AH,18)]; light(img,135,270,150,'#8ac0ff',.25); return img
@cena('#ff5a4a',(135,262,112),'rua nunca')
def rua_(u):
    """carro comum depois do salto na rua: bico amassado, fumaca e placa"""
    img=cidade(u); rampa_(img,-60,34,346,300); auto_(img,150,352,.05,'cupe',1,0,1.1,0,amassa=1.); [disc(img,int(196+12*sin(i*2)+((u*.5+i/9)%1)*22),int(318-((u*.5+i/9)%1)*120),int(6+((u*.5+i/9)%1)*16),hx('#6a5a78' if i%2 else '#8a7a98')) for i in range(9)]; r=noise(5); [rect(img,int(r.uniform(180,262)),int(r.uniform(350,366)),5,3,hx(('#8ac8ff','#c2cad2','#3a8ad8')[i%3])) for i in range(16)]; roda_(img,238,346,11,.5+u*0); int(u*4)%2 and (light(img,76,330,26,'#ffb040',.9),rect(img,72,326,6,5,hx('#ffe28a'))); return img
@cena('#58e070',(135,262,112),'remo lombada comemorou hora')
def lombada(u,m):
    """o Remo passa uma lombada devagar e comemora"""
    c=m('comemorou'); x=lerp(-10,136,ease(cl(u/2.6))); img=cidade(u); oval(img,136,352,46,14,'#160c1c'); oval(img,136,352,44,12,'#ffb040'); [rect(img,100+i*20,341+abs(i-2)*2,10,12,hx('#2c2a3a')) for i in range(4)]; rect(img,0,356,AW,3,hx('#2c2a3a')); y=350-14*max(0,1-abs(x-136)/50); a=-.12*np.clip((136-x)/30,-1,1)*(abs(x-136)<60); auto_(img,x,y,a,'cupe',0,0,1.,0)
    if c>-.1: remo(img,dict(IDLE,armL=(2.7+.2*sin(q12(u)*14),.5,.2),armR=(2.7-.2*sin(q12(u)*14),.5,.2)),x-2,y-44-int(4*abs(sin(u*8))),.8); r=noise(2); [rect(img,int((r.uniform(0,AW)+8*sin(u*4+i))),int(130+(r.random()*220+u*70)%220),4,3,hx(('#ff5a4a','#58e070','#ffe28a','#58b8ff')[i%4])) for i in range(40)]
    rect(img,226,276,3,72,I_); disc(img,227,270,17,I_); disc(img,227,270,15,hx('#ff5a4a')); disc(img,227,270,11,hx('#fff8e7')); txt(img,'20',228,263,'#1a1020',2) if 0 else ep.draw_text(img,'20',217,263,I_,2); return img
