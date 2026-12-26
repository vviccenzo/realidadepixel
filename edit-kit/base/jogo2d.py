"""jogo visto de lado (caverna): cenario em camadas, escudeiro besouro, espinhos e placar. Desenho nosso."""
from pecas import *
_C2={}
def _arco(a,x,w,y0,h,b,e,W):
    """arcada em ruina: dois pilares e volta, com pedras faltando"""
    r=noise(int(x)+h); px=max(5,w//7)
    for X in(x,x+w-px):
        for q in range(px): a[y0-h:y0,(X+q)%W]=hx(b)
        a[y0-h:y0,X%W]=hx(e); 
        for y in range(y0-h,y0,13): a[y,[(X+q)%W for q in range(px)]]=hx(e) if r.random()<.6 else hx(b)
        for y in(y0-h,y0-6): a[y:y+5,[(X+q)%W for q in range(-3,px+3)]]=hx(b); a[y,[(X+q)%W for q in range(-3,px+3)]]=hx(e)
    for t in range(181):
        if 70<t<70+int(r.uniform(0,34)): continue
        k=math.radians(t)
        for q in range(9): X=int(x+w/2-cos(k)*(w/2-q)); Y=int(y0-h-sin(k)*(w*.46-q)); a[max(0,Y):max(0,Y)+2,X%W]=hx(e if q==0 or t%16==0 else b)
def gruta(u,d=0.,cor='#98a2ae',W=540):
    """reino em ruina debaixo da terra: quase sem cor, nevoa clara no fundo e silhueta preta na frente"""
    if 'g' not in _C2:
        s=grad(['#0c0e18','#1c2230','#3a4460','#6f7885','#3a4460','#141a2c'],70,420); light(s,140,232,120,cor,.5,1.1); L=[]
        for k,(b,e) in enumerate((('#4a5570','#6f7885'),('#26304a','#4a515e'),('#141a2c','#2c303a'))):
            a=np.zeros((AH,W,3),np.uint8); r=noise(70+k); x=int(r.uniform(0,30)); g=(372,384,398)[k]
            while x<W-60: w=int(r.uniform(58,104)*(1+.18*k)); h=int(r.uniform(70,150) if k<2 else r.uniform(36,70)); (k<2 or r.random()<.35) and _arco(a,x,w,g,h,b,e,W); x+=w+int(r.uniform(6,60)*(1+k))
            for i in range(9+k*3):                          # teto quebrado e estalactites
                x=int(i*W/(9+k*3)+r.uniform(0,22)); w=int(r.uniform(16,40)); h=int(r.uniform(24,96)); y=74-k*10; a[:y,:]=hx(b)
                for t in range(h): z=max(1,int(w/2*(1-t/h)**.8)); a[y+t,max(0,x-z):min(W,x+z)]=hx(b); a[y+t,max(0,x-z)]=hx(e)
            for i in range(W):                               # entulho no chao
                h=int(6+7*abs(sin(i*.05+k))+5*abs(sin(i*.17+k*2))); a[g-h:,i]=hx(b); a[g-h,i]=hx(e)
            if k==1:
                for i in range(4):                           # lampioes pendurados
                    x=int(50+i*134); h=int(r.uniform(70,120)); a[60:60+h,x]=hx('#0c0e18'); a[60+h:76+h,x-5:x+6]=hx('#0c0e18'); a[63+h:73+h,x-3:x+4]=hx('#ffe28a'); a[65+h:71+h,x-1:x+2]=hx('#fff8e7'); a[57+h:60+h,x-7:x+8]=hx('#0c0e18')
            L.append(a)
        _C2['g']=(s,L)
    s,L=_C2['g']; img=s.copy()
    for k,(a,v) in enumerate(zip(L,(.18,.42,.7))):
        q=np.roll(a,-int(d*v)%W,1)[:,:AW]; m=q.any(-1); img[m]=q[m]
        if k==1:
            for i in range(4): X=(50+i*134-int(d*v))%W; X<AW+40 and light(img,X,164,44,'#ffe28a',.32+.05*sin(u*7+i*2))
        n=(np.sin((xx+u*(7+k*5)+d*v)*.024+k*2)+np.sin((xx-u*6)*.053+k))*.25+.5; g=(yy>296+k*18)&(yy<376+k*12)&(BAY<n*.42); img[g]=(img[g]*.62+np.array(hx('#98a2ae'))*.38).astype(np.uint8)
    for i in range(3):                                       # fachos de luz que descem do teto
        x=40+i*92+6*sin(u*.5+i)-(d*.1)%30; g=(np.abs(xx-x-(yy-70)*.28)<9+(yy-70)*.05)&(yy>70)&(yy<330)&(BAY<.34-(yy-70)/1100.); img[g]=np.clip(img[g]+np.array([26,30,36]),0,255).astype(np.uint8)
    r=noise(3)
    for i in range(30): a=(u*.05+r.random())%1; X=int((r.uniform(0,AW)+11*sin(u*.9+i)-d*.8)%AW); Y=int(150+a*230); rect(img,X,Y,1+i%2,1+i%2,hx('#e8e4f0' if i%3 else '#98a2ae'))
    return img
def frente2(img,u,d=0.):
    """silhuetas pretas bem perto da camera, nos cantos"""
    for i in range(6):
        x=int((i*97-d*1.6)%582)-40; h=34+(i*17)%30; c=hx('#07080e')
        for t in range(h): z=x+7*sin(t*.07+i)+1.6*sin(u*1.3+i)*t/h; rect(img,z,AH-14-t-18,5-3*t/h,2,c)
        a0=u*.3; X,Y=x+7*sin(h*.07+i)+1.6*sin(u*1.3+i),AH-32-h
        for t in range(26): q=t*.27; R=11*(1-t/30); rect(img,X+9*(1 if i%2 else -1)-cos(q)*R*(1 if i%2 else -1),Y-sin(q)*R,3,3,c)
def pedra2(img,x0,x1,y,s=1):
    x0,x1=int(max(-4,x0)),int(min(AW+4,x1)); 
    if x1<=x0: return
    rect(img,x0-2,y-2,x1-x0+4,AH-y+4,I_); textura(img,x0,y,x1-x0,AH-y,('#1c2230','#222838','#181d2a'),s,5); rect(img,x0,y,x1-x0,6,hx('#4a515e')); rect(img,x0,y,x1-x0,2,hx('#c2cad2')); [rect(img,X,y+2,1,12,I_) for X in range(x0+9,x1-2,19)]
    for i in range(x0,x1-2,5): h=int(3+3*abs(sin(i*1.7))); rect(img,i,y+5,2,h,hx('#3a3f4a')); (i//5)%4==0 and rect(img,i,y-3,1,3,hx('#98a2ae'))
def espinhos(img,x0,x1,y,u=0,brilho=None):
    """ferros tortos e escuros, com um fio de luz na borda; duas fileiras"""
    for lin,(c,e,dy) in enumerate((('#2c303a','#4a515e',-5),('#141a2c','#c2cad2',4))):
        for i,x in enumerate(range(int(x0)+lin*6,int(x1),12)):
            if not -14<x<AW+14: continue
            h=26+(i*7+lin*5)%15; t=5*sin(i*2.3+lin); P=[(x-6,y+dy),(x-2+t*.3,y+dy-h*.55),(x+t,y+dy-h),(x+2+t*.3,y+dy-h*.5),(x+6,y+dy)]; poli(img,P,c); line(img,*P[0],*P[1],hx(e),1); line(img,*P[1],*P[2],hx(e),1); lin and rect(img,x+t,y+dy-h,1,3,hx('#ffffff'))
def heroi2(img,x,y,u,pose='para',vira=1,s=1.,asa=0.,k=0.):
    """escudeiro besouro: y = pes. pose para|sobe|bate|cai|dor"""
    def f(q):
        b=int(1.3*sin(u*4)) if pose=='para' else 0; X,Y=135,240; c={'sobe':-5,'cai':6,'bate':-3}.get(pose,0)
        if asa>0:
            for d in(-1,1):
                for i in range(3): a=(-.5+.55*i-.5*sin(asa*6.28)); L=36-i*7; poli(q,[(X+d*4,Y-34),(X+d*(4+cos(a)*L),Y-40-sin(a)*L*-1),(X+d*(8+cos(a+.4)*L*.8),Y-34+sin(a+.4)*L*.8)],('#e8fbff','#a8e8f0','#68c0d8')[i],hx('#2a7a9a'))
        for i,d in enumerate((-6,3)): h=11 if pose=='para' else 9; o=(2 if (pose!='para' and i) else 0); rect(q,X+d-1,Y-h-o,6,h+1,I_); rect(q,X+d,Y-h-o,4,h,hx('#2a2a3a')); rect(q,X+d,Y-2-o,6,3,I_)
        poli(q,[(X-9,Y-36+b),(X+9,Y-36+b),(X+14,Y-12+c*.3),(X+7,Y-8),(X+2,Y-12),(X-5,Y-7),(X-10,Y-12),(X-16-c,Y-9+c)],'#3a2a4e'); [line(q,X+i*5,Y-32+b,X+i*8-2,Y-12,hx('#221634' if i%2 else '#6a4a8a'),2 if i%2 else 1) for i in(-1,0,1)]; rect(q,X-9,Y-38+b,18,5,I_); rect(q,X-8,Y-37+b,16,3,hx('#e0b050')); 
        cy=Y-50+b; disc(q,X,cy,17,I_); disc(q,X,cy,15,hx('#8a4a3a')); disc(q,X-3,cy-4,9,hx('#b8705a')); disc(q,X-6,cy-8,3,hx('#e0b088')); rect(q,X-15,cy+2,30,3,hx('#4e2a2a'))      # elmo de besouro
        for dx,dy in((-9,-8),(6,-9),(-2,-12),(10,-2)): disc(q,X+dx,cy+dy,2,I_)
        disc(q,X+3,cy+6,10,I_); disc(q,X+3,cy+6,8,hx('#fff0d8')); e=pose=='dor'
        for dx in(0,7): (rect(q,X+dx-1,cy+4,4,2,I_) if e else (rect(q,X+dx-1,cy+2,4,7,I_),rect(q,X+dx,cy+3,1,2,hx('#ffffff'))))
        for d in(-1,1): p=(X+d*7,cy-14); e_=(X+d*15+2*sin(u*3+d),cy-27); line(q,*p,*e_,I_,4); line(q,*p,*e_,hx('#4e2a2a'),2); disc(q,int(e_[0]),int(e_[1]),4,I_); disc(q,int(e_[0]),int(e_[1]),2,hx('#ffe28a'))
        if pose=='bate': rect(q,X-2,Y-30,7,24,I_); rect(q,X-1,Y-29,5,22,hx('#2a2a3a')); rect(q,X-6,Y-8,15,5,I_); rect(q,X-5,Y-7,13,3,hx('#e0b050')); poli(q,[(X-3,Y-4),(X+6,Y-4),(X+4,Y+24),(X+1.5,Y+32),(X-1,Y+24)],'#dfe6ee'); rect(q,X+1,Y-2,1,28,hx('#ffffff'))
        else:
            a=(18,-20) if pose!='sobe' else (20,-44); line(q,X+8,Y-28,X+a[0],Y+a[1],I_,7); line(q,X+8,Y-28,X+a[0],Y+a[1],hx('#2a2a3a'),4); m=(X+a[0],Y+a[1]); g=-1 if pose!='para' else 1
            line(q,m[0]-3,m[1]+4*g,m[0]+16,m[1]-26*g if pose=='para' else m[1]-24,I_,7); line(q,m[0]-3,m[1]+4*g,m[0]+15,m[1]-24*g if pose=='para' else m[1]-22,hx('#dfe6ee'),4); disc(q,*m,4,I_); disc(q,*m,3,hx('#e0b050'))
    if vira<0:
        t=np.zeros_like(img); t[:]=(255,0,255); f(t); t=t[:,::-1]; m=(t!=(255,0,255)).any(-1); ys,xs=np.nonzero(m); X=xs-134+int(x); Y=ys-240+int(y); o=(X>=0)&(X<AW)&(Y>=0)&(Y<AH); img[Y[o],X[o]]=t[ys[o],xs[o]]
    else: gira(img,f,(.5 if pose=='dor' else 0),(int(x),int(y)),(135,240),s)
def corte2(img,x,y,k,c='#ffffff'):
    """golpe para baixo: meia-lua larga que afina e some em poucos quadros"""
    if not 0<=k<1: return
    X,Y=(xx-x)/1.25,yy-y+6; d=np.hypot(X,Y); e=np.hypot(X,Y+16); g=(d<46)&(e>47+k*9)&(Y>2)&(BAY<1.5-k*1.3); img[g]=hx('#98a2ae'); g=(d<44)&(e>50+k*9)&(Y>2)&(BAY<1.6-k*1.3); img[g]=hx(c)
def placar2(img,vidas=4,pulos=2,u=0):
    """placar no alto a esquerda: lampiao (energia) e folhas (vida)"""
    x,y=34,164; disc(img,x,y,15,I_); disc(img,x,y,13,hx('#6f7885')); disc(img,x,y,11,hx('#141a2c')); g=(np.hypot(xx-x,yy-y)<10)&(yy>y-2+1.6*np.sin(xx*.5+u*4)); img[g]=hx('#ffe28a'); rect(img,x-5,y-20,10,5,I_); rect(img,x-4,y-19,8,3,hx('#98a2ae'))
    for i in range(5):
        X=62+i*17; c=i<vidas; poli(img,[(X,y-11),(X+6,y-3),(X+4,y+5),(X,y+9),(X-4,y+5),(X-6,y-3)],'#e8e4f0' if c else '#2c303a'); rect(img,X,y-6,1,13,hx('#98a2ae' if c else '#4a515e'))
    if pulos is not None:
        for i in range(2): X=62+i*20; Y=y+22; on=i<pulos; poli(img,[(X-7,Y+3),(X,Y-7),(X+7,Y+3),(X+3,Y+3),(X+3,Y+8),(X-3,Y+8),(X-3,Y+3)],'#58e070' if on else '#2c303a'); on and i==1 and light(img,X,Y,16,'#58e070',.5)
