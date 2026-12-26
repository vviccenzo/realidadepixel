"""jogo visto de lado (caverna): cenario em camadas, escudeiro besouro, espinhos e placar. Desenho nosso."""
from pecas import *
_C2={}
def gruta(u,d=0.,cor='#58c8d8',W=540):
    if 'g' not in _C2:
        s=grad(['#0a1a2a','#16405a','#2a7a8a','#1a4a60','#0c1c2c'],60,440); light(s,150,210,150,cor,.55); L=[]
        for k,(b,e,n) in enumerate((('#1c5468','#3a8a9a',11),('#103848','#246478',9),('#0a2230','#184a5c',7))):
            a=np.zeros((AH,W,3),np.uint8); r=noise(40+k)
            for i in range(n):                              # estalactites, pilares e fungos
                x=int(i*W/n+r.uniform(0,20)); w=int(r.uniform(14,30)*(1+k*.3)); h=int(r.uniform(50,130)); 
                for t in range(h): z=max(1,int(w/2*(1-t/h)**.7)); a[70-k*16+t-20,max(0,x-z):min(W,x+z)]=hx(b); a[70-k*16+t-20,max(0,x-z)]=hx(e)
                a[:52-k*16,:]=hx(b); h2=int(r.uniform(30,110)); x2=(x+int(r.uniform(18,40)))%W; y=390+k*8
                if (i+k)%2: 
                    for t in range(h2): z=int(w*.32+3*sin(t*.2)); a[y-t,max(0,x2-z):min(W,x2+z)]=hx(b); a[y-t,max(0,x2-z)]=hx(e)
                    for t in range(16): z=int(w*(1-(t/16)**2)**.5)+4; a[y-h2-t,max(0,x2-z):min(W,x2+z)]=hx(b); a[y-h2-t,max(0,x2-z):max(0,x2-z)+3]=hx(e)
                else:
                    for t in range(h2//2): z=int(w*.9*(1-t/(h2/2))**.5); a[y-t,max(0,x2-z):min(W,x2+z)]=hx(b); a[y-t,max(0,x2-z)]=hx(e)
                a[388+k*8:,:]=hx(b)
            L.append(a)
        _C2['g']=(s,L)
    s,L=_C2['g']; img=s.copy()
    for k,(a,v) in enumerate(zip(L,(.2,.45,.7))):
        q=np.roll(a,-int(d*v)%W,1)[:,:AW]; m=q.any(-1); img[m]=q[m]
        n=(np.sin((xx+u*(8+k*5)+d*v)*.028+k*2)+np.sin((xx-u*7)*.06+k))*.25+.5; g=(yy>300+k*20)&(yy<372+k*14)&(BAY<n*.34); img[g]=(img[g]*.6+np.array(hx('#8ae0e8'))*.4).astype(np.uint8)
    r=noise(3)
    for i in range(26): a=(u*.07+r.random())%1; X=int((r.uniform(0,AW)+9*sin(u*1.3+i)-d*.8)%AW); Y=int(400-a*330); rect(img,X,Y,2,2,hx('#c8fbff' if int(u*2+i)%4 else '#58c8d8'))
    return img
def pedra2(img,x0,x1,y,s=1):
    x0,x1=int(max(-4,x0)),int(min(AW+4,x1)); 
    if x1<=x0: return
    rect(img,x0-2,y-2,x1-x0+4,AH-y+4,I_); textura(img,x0,y,x1-x0,AH-y,('#1a2c3c','#203648','#162634'),s,5); rect(img,x0,y,x1-x0,5,hx('#3f8a7a')); rect(img,x0,y,x1-x0,2,hx('#8ae0b0'))
    for i in range(x0,x1-2,5): h=int(3+3*abs(sin(i*1.7))); rect(img,i,y+5,2,h,hx('#2f6a60')); (i//5)%3==0 and rect(img,i,y-4,1,4,hx('#8ae0b0'))
def espinhos(img,x0,x1,y,u=0,brilho=None):
    """fileira de espinhos de osso; brilho = x da batida"""
    for i,x in enumerate(range(int(x0),int(x1),13)):
        if not -14<x<AW+14: continue
        h=30+(i*7)%13; t=int(3*sin(i*2.3)); poli(img,[(x-6,y+4),(x+t,y-h),(x+7,y+4)],'#c8d0d8'); poli(img,[(x+1,y+3),(x+t,y-h+2),(x+6,y+3)],'#7a8aa0',None); rect(img,x+t-1,y-h,2,4,hx('#ffffff')); rect(img,x-4,y-6,8,2,hx('#5a6a80'))
        if brilho is not None and abs(x-brilho)<16: light(img,x,y-h,24,'#fff8e7',.8)
def heroi2(img,x,y,u,pose='para',vira=1,s=1.,asa=0.,k=0.):
    """escudeiro besouro: y = pes. pose para|sobe|bate|cai|dor"""
    def f(q):
        b=int(1.3*sin(u*4)) if pose=='para' else 0; X,Y=135,240; c={'sobe':-5,'cai':6,'bate':-3}.get(pose,0)
        if asa>0:
            for d in(-1,1):
                for i in range(3): a=(-.5+.55*i-.5*sin(asa*6.28)); L=36-i*7; poli(q,[(X+d*4,Y-34),(X+d*(4+cos(a)*L),Y-40-sin(a)*L*-1),(X+d*(8+cos(a+.4)*L*.8),Y-34+sin(a+.4)*L*.8)],('#e8fbff','#a8e8f0','#68c0d8')[i],hx('#2a7a9a'))
        for i,d in enumerate((-6,3)): h=11 if pose=='para' else 9; o=(2 if (pose!='para' and i) else 0); rect(q,X+d-1,Y-h-o,6,h+1,I_); rect(q,X+d,Y-h-o,4,h,hx('#2a2a3a')); rect(q,X+d,Y-2-o,6,3,I_)
        poli(q,[(X-9,Y-36+b),(X+9,Y-36+b),(X+14,Y-12+c*.3),(X+7,Y-8),(X+2,Y-12),(X-5,Y-7),(X-10,Y-12),(X-16-c,Y-9+c)],'#3f8a5a'); [line(q,X+i*5,Y-32+b,X+i*8-2,Y-12,hx('#1f5a40' if i%2 else '#68c080'),2 if i%2 else 1) for i in(-1,0,1)]; rect(q,X-9,Y-38+b,18,5,I_); rect(q,X-8,Y-37+b,16,3,hx('#e0b050')); 
        cy=Y-50+b; disc(q,X,cy,17,I_); disc(q,X,cy,15,hx('#d85a3a')); disc(q,X-3,cy-4,9,hx('#f08a5a')); disc(q,X-6,cy-8,3,hx('#ffd0a0')); rect(q,X-15,cy+2,30,3,hx('#8a2a28'))      # elmo de besouro
        for dx,dy in((-9,-8),(6,-9),(-2,-12),(10,-2)): disc(q,X+dx,cy+dy,2,I_)
        disc(q,X+3,cy+6,10,I_); disc(q,X+3,cy+6,8,hx('#fff0d8')); e=pose=='dor'
        for dx in(0,7): (rect(q,X+dx-1,cy+4,4,2,I_) if e else (rect(q,X+dx-1,cy+2,4,7,I_),rect(q,X+dx,cy+3,1,2,hx('#ffffff'))))
        for d in(-1,1): p=(X+d*7,cy-14); e_=(X+d*15+2*sin(u*3+d),cy-27); line(q,*p,*e_,I_,4); line(q,*p,*e_,hx('#8a2a28'),2); disc(q,int(e_[0]),int(e_[1]),4,I_); disc(q,int(e_[0]),int(e_[1]),2,hx('#ffe28a'))
        if pose=='bate': rect(q,X-2,Y-30,7,24,I_); rect(q,X-1,Y-29,5,22,hx('#2a2a3a')); rect(q,X-6,Y-8,15,5,I_); rect(q,X-5,Y-7,13,3,hx('#e0b050')); poli(q,[(X-3,Y-4),(X+6,Y-4),(X+4,Y+24),(X+1.5,Y+32),(X-1,Y+24)],'#dfe6ee'); rect(q,X+1,Y-2,1,28,hx('#ffffff'))
        else:
            a=(18,-20) if pose!='sobe' else (20,-44); line(q,X+8,Y-28,X+a[0],Y+a[1],I_,7); line(q,X+8,Y-28,X+a[0],Y+a[1],hx('#2a2a3a'),4); m=(X+a[0],Y+a[1]); g=-1 if pose!='para' else 1
            line(q,m[0]-3,m[1]+4*g,m[0]+16,m[1]-26*g if pose=='para' else m[1]-24,I_,7); line(q,m[0]-3,m[1]+4*g,m[0]+15,m[1]-24*g if pose=='para' else m[1]-22,hx('#dfe6ee'),4); disc(q,*m,4,I_); disc(q,*m,3,hx('#e0b050'))
    if vira<0:
        t=np.zeros_like(img); t[:]=(255,0,255); f(t); t=t[:,::-1]; m=(t!=(255,0,255)).any(-1); ys,xs=np.nonzero(m); X=xs-134+int(x); Y=ys-240+int(y); o=(X>=0)&(X<AW)&(Y>=0)&(Y<AH); img[Y[o],X[o]]=t[ys[o],xs[o]]
    else: gira(img,f,(.5 if pose=='dor' else 0),(int(x),int(y)),(135,240),s)
def corte2(img,x,y,k,c='#e8fbff'):
    """rastro em meia-lua do golpe para baixo, k 0..1"""
    if not 0<=k<1: return
    X,Y=xx-x,yy-y; d=np.hypot(X,Y*1.15); d2=np.hypot(X,(Y+13)*1.05); g=(d<44)&(d2>40)&(Y>0)&(BAY<1.3-k*1.2); img[g]=hx(c)
def placar2(img,vidas=4,pulos=2,u=0):
    for i in range(5):
        x,y=36+i*22,424; c=i<vidas; disc(img,x,y,9,I_); disc(img,x,y,7,hx('#ff5a4a' if c else '#2a3a4a')); disc(img,x-2,y-3,2,hx('#ffd0c0' if c else '#3a4a5a')); rect(img,x-7,y+1,14,2,hx('#a02a30' if c else '#1a2a3a'))
    if pulos is not None:
        rect(img,160,410,92,28,I_); rect(img,162,412,88,24,hx('#16303c')); txt(img,'PULO',184,418,'#8ae0e8',1)
        for i in range(2): x=214+i*20; on=i<pulos; poli(img,[(x-7,427),(x,416),(x+7,427),(x+3,427),(x+3,433),(x-3,433),(x-3,427)],'#58e070' if on else '#2a3a4a'); on and i==1 and light(img,x,424,16,'#58e070',.5)
