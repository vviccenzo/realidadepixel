"""planos novos da explicacao (270x480). u = tempo do plano em s"""
import sys,os
import math,numpy as np
_rg=np.random.default_rng; np.random.default_rng=lambda s=None:_rg(abs(s) if isinstance(s,(int,np.integer)) else s)   # tempo negativo no plano do loop
import cenas_base as C, remo3
from cenas_base import *
I_=hx('#160c1c'); sin,cos=math.sin,math.cos
def txt(img,s,cx,y,c='#fff8e7',k=2):
    x=int(cx-ep.tw(s,k)/2)
    for dx in(-1,0,1):
        for dy in(-1,0,1): ep.draw_text(img,s,x+dx*1,y+dy,I_,k)
    ep.draw_text(img,s,x,y,hx(c),k)
def cola(img,fn,z=1,at=(0,0),org=(0,0),box=None,flip=False):
    """desenha fn num quadro vazio e cola ampliado z vezes: org (ponto da arte) cai em at"""
    s=np.zeros_like(img); s[:]=(255,0,255); fn(s); m=(s!=(255,0,255)).any(-1); ys,xs=np.nonzero(m)
    if not len(ys): return
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=s[y0:y1,x0:x1]; mm=m[y0:y1,x0:x1]
    if z>=1: z=int(z); c=c.repeat(z,0).repeat(z,1); mm=mm.repeat(z,0).repeat(z,1)
    else:
        h,w=max(1,int(c.shape[0]*z)),max(1,int(c.shape[1]*z)); iy=(np.arange(h)/z).astype(int); ix=(np.arange(w)/z).astype(int); c=c[iy][:,ix]; mm=mm[iy][:,ix]
    Y=int(at[1]+(y0-org[1])*z); X=int(at[0]+(x0-org[0])*z); ys,xs=np.nonzero(mm); ok=(ys+Y>=0)&(ys+Y<AH)&(xs+X>=0)&(xs+X<AW); img[ys[ok]+Y,xs[ok]+X]=c[ys[ok],xs[ok]]
# ---------------- oficina ----------------
def _oficina():
    r=noise(31); a=np.zeros((AH,AW,3),np.uint8); a[:]=hx('#1c2230')
    for j,y in enumerate(range(96,G,9)):                         # tijolo
        rect(a,0,y,AW,1,hx('#141a34'))
        for x in range(-(j%2)*9,AW,18): rect(a,x,y,1,9,hx('#141a34'))
        for _ in range(3): rect(a,int(r.integers(0,15))*18-(j%2)*9+1,y+1,17,8,hx('#26304a'))
    rect(a,0,0,AW,96,hx('#0c1024'))
    for x in range(-20,AW,54): line(a,x,96,x+27,60,hx('#26385a'),2); line(a,x+27,60,x+54,96,hx('#26385a'),2)   # trelica
    rect(a,0,58,AW,4,hx('#26385a')); rect(a,0,94,AW,4,hx('#3a3f4a'))
    rect(a,196,120,62,74,I_); rect(a,199,123,56,68,hx('#1a2050')); disc(a,234,145,11,hx('#fff8e7')); disc(a,239,142,10,hx('#1a2050'))    # janela
    for x,h in((201,20),(212,32),(224,16),(238,26),(248,18)): rect(a,x,191-h,9,h,hx('#0c1024')); rect(a,x+3,191-h+5,2,2,hx('#ffb040'))
    rect(a,226,123,2,68,I_); rect(a,199,156,56,2,I_)
    rect(a,12,130,96,62,I_); rect(a,14,132,92,58,hx('#4e3046'))                                                # painel de ferramentas
    for x in range(18,104,6):
        for y in range(136,188,6): a[y,x]=I_
    for i,x in enumerate((22,34,46,58)): h=18+i*5; rect(a,x,140,3,h,hx('#98a2ae')); disc(a,x+1,140,4,hx('#98a2ae')); disc(a,x+1,138,1,hx('#4e3046')); disc(a,x+1,140+h,3,hx('#98a2ae'))
    rect(a,72,142,4,30,hx('#96622e')); rect(a,66,138,16,8,hx('#98a2ae')); rect(a,90,140,3,14,hx('#c2cad2')); rect(a,88,154,7,16,hx('#c8303a'))
    rect(a,8,222,60,5,hx('#6a4030')); rect(a,10,227,4,G-227,I_); rect(a,62,227,4,G-227,I_)                      # bancada
    for x,w,h,c in((12,12,9,'#c8303a'),(28,8,14,'#3f9a5a'),(40,16,7,'#ffb040'),(58,7,11,'#58b8ff')): rect(a,x,222-h,w,h,hx(c)); rect(a,x,222-h,w,1,hx('#fff8e7'))
    for i in range(4):                                             # pilha de pneus
        y=G-10-i*11; rect(a,226,y,36,10,I_); rect(a,228,y+1,32,7,hx('#2c303a')); [rect(a,x,y+2,1,5,I_) for x in range(230,260,4)]
    rect(a,0,G-26,AW,2,hx('#ffb040')); 
    for x in range(-6,AW,12): line(a,x,G-24,x+6,G-19,hx('#ffb040'),2)
    return a
OFI=_oficina()
def piso(img,u,k=.42):
    n=AH-G; src=img[G-1:G-1-n:-1].astype(float); j=yy[:n]; v=(j/n); q=np.zeros((n,AW,3)); d=3.+j*.09; tx=np.floor((xx[:n]-135)/(14*d/3)+100).astype(int); tz=np.floor(60/(j+9)*3).astype(int)
    q[:]=H('#1c1c26'); q[(tx+tz)%2==0]=H('#2c2f3c'); kk=(k*(1-v*.8))[...,None]; img[G:]=np.clip(q*(1-kk)+src*kk,0,255).astype(np.uint8); img[G]=hx('#6f7885')
def foco(img,u,cx=135,k=1.):
    d=np.abs(xx-cx)/(26+(yy-96)*.42); m=(yy>98)&(yy<G+40)&(d<1); v=np.floor((1-d)*3+BAY*.9)/3*k*.26; img[m]=np.clip(img[m]+v[m][:,None]*H('#ffe28a'),0,255).astype(np.uint8)
    rect(img,cx-14,92,28,7,I_); rect(img,cx-12,98,24,2,hx('#fff8e7'))
    for i in range(18): r=noise(60+i); a=(u*.06+r.random())%1; img[int(110+a*220),int(cx+(r.uniform(-1,1))*(30+a*70)+4*sin(u+i))%AW]=hx('#ffe28a')
def oficina(u,porta=0.,entra=True,gente=True,glow=.5,brilho=None,spin=0.,bob=0):
    img=OFI.copy(); foco(img,u); k=ease(cl(u/.5)) if entra else 1; x=int(lerp(-190,66,k)); light(img,x+168,G-22,62,'#ffe28a',.7,.4)
    if brilho is not None:
        b=img.copy(); CR.lado(img,x,G-bob,u,spin,glow=glow,porta=porta); m=(img!=b).any(-1)&(np.abs(xx-(x-10+brilho*210)+(G-yy)*.6)<6); img[m]=np.clip(img[m].astype(int)+90,0,255)
    else: CR.lado(img,x,G-bob,u,u*8*(1-k)*3+spin,glow=glow,porta=porta)
    if gente: remo(img,breathe(IDLE,q12(u)),38,G,.98)
    piso(img,u); return img
def inox(u): return oficina(u,entra=False,brilho=(u*.9)%1.4)
def portas(u): return oficina(u,porta=ease(cl(u/.4)),entra=False)
def motor(u):
    """V6 em close: 6 cilindros, pistoes trabalhando, correia"""
    a=np.zeros((AH,AW,3),np.uint8); a[:]=grad(['#121a2c','#1c2230','#23262e','#1c2230'],0,480); a[((xx-yy)%8==0)]=hx('#26304a')
    light(a,135,215,120,'#ffb040',.35)
    for s in(-1,1):
        for i in range(3):
            x=135+s*(30+i*0)+0; 
        ax=s*.62
        for i in range(3):
            bx,by=135+s*34+(i-1)*42,262-abs(0); ph=sin(u*22+i*2.1+(s>0)*1.05); px_,py_=bx+s*22,by-66
            for w,c in((32,'#160c1c'),(28,'#5a616e'),(20,'#3a3f4a')): line(a,bx,by,px_,py_,hx(c),w)
            q=.45+.32*ph; X,Y=lerp(bx,px_,q),lerp(by,py_,q); line(a,bx,by,X,Y,hx('#98a2ae'),4); 
            for w,o,c in((20,0,'#c2cad2'),(20,-4,'#98a2ae')): line(a,X-8*1,Y+o,X+8,Y+o+s*5,hx(c),4)
            if ph>.75: light(a,px_,py_+8,20,'#ff7a2a',1.); disc(a,px_,py_+8,5,hx('#ffe28a'))
            rect(a,px_-15,py_-8,30,8,hx('#160c1c')); rect(a,px_-13,py_-6,26,5,hx('#c8303a')); rect(a,px_-13,py_-6,26,1,hx('#ff6a5a')); rect(a,px_-1,py_-15,3,8,hx('#fff8e7'))
    rect(a,40,256,190,46,I_); rect(a,43,259,184,40,hx('#5a616e')); rect(a,43,259,184,3,hx('#98a2ae'))
    for x in range(52,224,14): disc(a,x,293,2,hx('#160c1c'))
    for cx,rr,w in((92,17,1),(178,17,-1),(135,22,1.4)):
        disc(a,cx,282,rr+2,I_); disc(a,cx,282,rr,hx('#98a2ae')); disc(a,cx,282,rr-5,hx('#3a3f4a'))
        for k in range(5): b=u*9*w+k*1.2566; line(a,cx,282,cx+cos(b)*(rr-4),282+sin(b)*(rr-4),hx('#c2cad2'),2)
        disc(a,cx,282,4,hx('#ffb040'))
    return a
def dino(u):                                    # no rolo de teste: acelera ate 142
    q=cl(u/1.25); v=ease(q); img=oficina(u,entra=False,gente=False,glow=.4+.6*v,spin=u*26*v,bob=int(u*24)%2 if v>.3 else 0); 
    for wx in(40,136): 
        for s in(-11,11): disc(img,66+wx+s,G+3,7,I_); disc(img,66+wx+s,G+3,6,hx('#6f7885')); b=u*20*v; line(img,66+wx+s,G+3,66+wx+s+cos(b)*5,G+3+sin(b)*5,hx('#c2cad2'),1)
    riscos(img,u,v,150,320,int(8*v)+1); faisca(img,100,G-1,u,int(18*v),3); remo(img,E.pose_for('lookup',q12(u),q12(u)),34,G,.98); light(img,150,G-10,100,'#58b8ff',.3*v,.5); return img
FUN=np.zeros((AH,AW,3),np.uint8); FUN[:]=grad(['#0c1024','#1c1c26','#23262e','#1c1c26','#0c1024'],0,480); FUN[((xx+yy)%6==0)]=hx('#2c2f3c')
for _y in(124,352): FUN[_y:_y+3]=hx('#5a616e'); [disc(FUN,_x,_y+1,3,hx('#98a2ae'),hx('#160c1c')) for _x in range(12,AW,30)]
def painel137(u,t1=2.4):
    a=FUN.copy(); k=ease(cl(u/t1)); v=137*k; tr=u>t1
    D.dial(a,135,240,84,v+(0 if not tr else .1),u); light(a,135,240,96,'#58b8ff',.18); txt(a,'KM/H',135,268)
    if tr: b=.5+.5*sin(u*9); light(a,205,292,60,'#c8303a',.5+.3*b); rect(a,196,284,16,3,hx('#ff6a5a'))
    return a
# ---------------- energia ----------------
def usina(u):
    img=rua(u,0,moon=(214,96)); img[G-90:G]=img[G-91]; img[196:G]=grad(['#3e4a90','#6a4a8c','#a85a8c'],196,G)[196:G]; over(img,L1,40,34); r=noise(4)
    for cx,h,w in((66,128,84),(158,104,68)):
        for i in range(h):
            q=i/h; ww=int(w*(.62+1.65*(q-.42)**2)); y=G-1-(h-1-i); rect(img,cx-ww//2-1,y,ww+2,1,I_); rect(img,cx-ww//2,y,ww,1,hx('#5a616e')); rect(img,cx-ww//2,y,int(ww*.55),1,hx('#98a2ae')); rect(img,cx-ww//2,y,int(ww*.2),1,hx('#c2cad2'))
            if i in(16,17): rect(img,cx-ww//2,y,ww,1,hx('#c8303a'))
        for k in range(9): q=(u*.16+k/9)%1; disc(img,cx+10*sin(k*2.1+u)+q*30,G-h-q*86,8+q*13,hx('#8a78a4' if k%2 else '#6f7885'))
        for s in(-1,1): 
            if int(u*2)%2: X=cx+s*w*.36; light(img,X,G-h+3,12,'#c8303a',1.); rect(img,X,G-h+2,2,2,hx('#ff6a5a'))
    rect(img,196,G-52,60,52,I_); rect(img,198,G-50,56,50,hx('#6f7885')); disc(img,226,G-52,27,I_); disc(img,226,G-52,25,hx('#98a2ae')); disc(img,220,G-57,16,hx('#c2cad2')); rect(img,198,G-50,56,50,hx('#5a616e'))   # reator
    for x in range(203,250,9): rect(img,x,G-40,4,8,hx('#ffe28a')); rect(img,x,G-24,4,8,hx('#ffb040' if (x+int(u*3))%2 else '#ffe28a'))
    p=.5+.5*sin(u*5); light(img,226,G-46,70,'#58e070',.25+.2*p)
    chao(img,u); return img
_CAR=None
def fila(u,k=None):
    """estacionamento ate o horizonte: a fila cresce"""
    global _CAR
    img=grad(['#0c1024','#141a34','#1a2050','#3e4a90'],0,190).copy(); r=noise(2)
    for i in range(60): img[int(r.uniform(0,170)),int(r.uniform(0,AW))]=hx('#fff8e7' if i%3 else '#5f86b8')
    img[186:]=grad(['#26385a','#1c1c26','#23232e'],186,400)[186:]; rect(img,0,186,AW,1,hx('#5f86b8')); light(img,135,190,150,'#58b8ff',.5,.3)
    if _CAR is None:
        s=np.zeros((AH,AW,3),np.uint8); s[:]=(255,0,255); CR.lado(s,50,G,0,0,glow=.4); m=(s!=(255,0,255)).any(-1); ys,xs=np.nonzero(m); _CAR=(s[ys.min():ys.max()+1,xs.min():xs.max()+1],m[ys.min():ys.max()+1,xs.min():xs.max()+1])
    c,m=_CAR; g=cl(u/2.6)
    for j in range(15):
        z=1+ (14-j)*.62; zz=1/z; y=188+int(150*zz); vis=cl(g*17-(14-j)*0-j*0-(14-(14-j))*0-(14-j)*1.) ; 
        if vis<=0: continue
        h,w=int(c.shape[0]*zz),int(c.shape[1]*zz); iy=(np.arange(h)/zz).astype(int); ix=(np.arange(w)/zz).astype(int); cc=c[iy][:,ix]; mm=m[iy][:,ix]; cc=(cc*(.45+.55*zz)).astype(np.uint8)
        dx=w+max(2,int(16*zz)); n=int(150/dx)+2; tr=(int(u*20)+j)%2 if u>4.2 else 0
        for q in range(-n,n+1):
            X=135+q*dx+(j%2)*dx//2-w//2; Y=y-h-tr; a0,a1=max(0,X),min(AW,X+w)
            if a1<=a0: continue
            sl=(slice(Y,Y+h),slice(a0,a1)); mk=mm[:,a0-X:a1-X]; img[sl][mk]=cc[:,a0-X:a1-X][mk]
            if zz>.3: rect(img,X+w-int(6*zz),Y+int(h*.55),2,2,hx('#ffe28a'))
    return img
# ---------------- futuro ----------------
def relogio(img,cx,cy,r,a,col,lbl):
    disc(img,cx+2,cy+3,r+4,I_); disc(img,cx,cy,r+4,hx('#5a616e')); disc(img,cx,cy,r+2,I_); disc(img,cx,cy,r,hx('#fff8e7')); disc(img,cx-1,cy-1,r-3,hx('#e8e4dc'))
    for k in range(60):
        if k%5==0: b=k*math.pi/30; line(img,cx+sin(b)*(r-3),cy-cos(b)*(r-3),cx+sin(b)*(r-8),cy-cos(b)*(r-8),I_,2)
    line(img,cx,cy,cx+sin(a/12)*(r-20),cy-cos(a/12)*(r-20),I_,4); line(img,cx,cy,cx+sin(a)*(r-9),cy-cos(a)*(r-9),hx(col),3); disc(img,cx,cy,4,hx(col)); disc(img,cx,cy,1,hx('#fff8e7')); txt(img,lbl,cx,cy+r+9,'#fff8e7')
def relogios(u,t1=1.6):
    img=lateral(u*.8+.2); img[:]=(img*.62).astype(np.uint8); s=lateral(u*.8+.2); img[288:G+1]=s[288:G+1]
    a=u*4.4; b=a if u<t1 else t1*4.4+(u-t1)*1.1; relogio(img,70,190,46,a,'#c8303a','PARADO'); relogio(img,200,190,46,b,'#2f8a4a','NO CARRO'); return img
def _terra():
    r=noise(9); n=np.zeros((160,540)); 
    for o,(a,b) in enumerate(((3,9),(7,20),(14,42),(30,90))):
        g=r.random((a,b)); g=np.concatenate([g,g[:, :1]],1); g=np.concatenate([g,g[-1:]],0); Y=np.linspace(0,a-.01,160); X=np.linspace(0,b-.01,540); y0,x0=Y.astype(int),X.astype(int); fy,fx=(Y-y0)[:,None],(X-x0)[None]; fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
        n+=((g[y0][:,x0]*(1-fx)+g[y0][:,x0+1]*fx)*(1-fy)+(g[y0+1][:,x0]*(1-fx)+g[y0+1][:,x0+1]*fx)*fy)/2**o
    return (n-n.min())/(n.max()-n.min())
TER=_terra(); NUV=np.roll(TER[::-1],170,1)
def orbita(u,z=2):
    img=grad(['#05070f','#0c1024','#141a34'],0,480).copy(); r=noise(8)
    for i in range(150):
        x,y=int(r.uniform(0,AW)),int(r.uniform(0,400)); 
        if (i+int(u*4))%13: img[y,x]=hx(('#fff8e7','#5f86b8','#c8f0ff')[i%3])
    cx,cy,R=135,640,330; d=np.hypot(xx-cx,yy-cy); g=(d>=R)&(d<R+22); v=np.floor((1-(d-R)/22)*4+BAY)/4; img[g]=np.clip(img[g]+v[g][:,None]*H('#58b8ff')*.75,0,255).astype(np.uint8)
    e=d<R; la=np.clip(((R-d)*.8).astype(int),0,159); lo=((np.arctan2(xx-cx,cy-yy)*230+u*7).astype(int))%540; t=TER[la,lo]; n=NUV[la,(lo+int(u*3))%540]
    col=np.where((t>.56)[...,None],H('#3f9a5a'),np.where((t>.5)[...,None],H('#ffe28a')*.8,H('#2f6fb0'))); col=np.where((t>.68)[...,None],H('#2a6a48'),col); col=np.where((n+BAY*.05>.7)[...,None],H('#e8e4f0'),col); sh=np.clip(.5+(xx-60)/260+BAY*.2,.35,1.05)[...,None]; col=np.where((t>.56)[...,None]&(sh<.62)&((xx*7+yy*13)%23==0)[...,None],H('#ffb040')*1.6,col)
    img[e]=np.clip(col*np.floor(sh*5)/5,0,255)[e].astype(np.uint8); img[(d<R+1)&(d>=R-1)]=hx('#c8f0ff')
    bx,by=int(3*sin(u*.9)),int(4*sin(u*1.3)); cola(img,lambda s:D.station(s,135,200,u),z,(128+bx,190+by),(135,200)); light(img,128+bx,168+by,40,'#ffe28a',.35)
    cola(img,lambda s:D.naut(s,135,200),z,(222+int(6*sin(u*.8)),232+int(7*sin(u*1.1))),(135,212)); p0=(212,240); 
    for i in range(24): q=i/24; rect(img,lerp(150,206+6*sin(u*.8),q),lerp(214,240+7*sin(u*1.1),q)+8*sin(q*math.pi),2,1,hx('#fff8e7'))
    return img
def luz(u):
    img=grad(['#05070f','#0c1a34','#143a6a','#0c1a34','#05070f'],0,480).copy(); k=cl(u/1.2)
    for a,R0,R1,c,w in C.frente_v(u,7,215,240,('#fff8e7','#58b8ff','#c8f0ff'),120,1.2+.6*k): line(img,215+cos(a)*R0,240+sin(a)*R0*1.4,215+cos(a)*(R1+(R1-R0)*k),240+sin(a)*(R1+(R1-R0)*k)*1.4,hx(c),1)
    light(img,215,240,90,'#58b8ff',.7); light(img,215,240,34,'#fff8e7',.7); y=278+int(4*sin(u*6)); x=int(44+6*sin(u*2))
    for j in range(5): cola(img,lambda s:CR.lado(s,50,G,u,u*20,glow=1),1,(x-6*(5-j)*k,y),(50,G)) if j==4 else [rect(img,x-14-j*24*k+i*3,y-30+i*5,int(26*k)+1,1,hx('#58b8ff')) for i in range(6)]
    light(img,x+90,y-20,100,'#58b8ff',.3,.6); 
    for i in range(3): raio(img,(x+142,y-28),(x+178+i*8,y-64+i*32),int(u*15)*3+i)
    return img
# ---------------- passado ----------------
def noite(img,c='#5a2d86',k=.32): img[:]=np.clip(img*(1-k)+H(c)*k*.8,0,255).astype(np.uint8)
def re_(u,t1=1.7):
    d=-(u if u<t1 else t1)*120-30*0; img=rua(u,d); noite(img); st_=u>=t1; x=66-int(16*ease(cl(u/t1))) ; CR.lado(img,x+20,G,u,-u*7 if not st_ else 0,glow=.4,piloto=True); light(img,x+22,G-20,30,'#fff8e7',.8,.6)
    if st_:
        k=u-t1; X,Y=40,230; z=3 if k<.07 else 2; cola(img,lambda s:D.noback(s,135,200),z,(X+26,Y-20),(135,200)); light(img,X+26,Y-20,70,'#c8303a',.35)
    chao(img,u,d); return img
def vortice(img,cx,cy,R,u,k=1.):
    if R<3: return
    dx,dy=(xx-cx)/.86,yy-cy; r=np.hypot(dx,dy); an=np.arctan2(dy,dx); light(img,cx,cy,R*1.7,'#6a3ab0',.7); m=r<R; s=np.floor((an*4/6.283+np.log(np.maximum(r,3))*2.2-u*.7)%1*4).astype(int)
    img[m]=np.array([hx(c) for c in('#6a3a9a','#5a2d86','#44285e','#3a1840')])[s][m]; e=(r<R)&(r>R-2); img[e]=hx('#c77dff')
    img[r<R*.42]=hx('#0c0614'); q=noise(5)
    for i in range(16): a,b=q.uniform(0,6.28),q.uniform(0,.38)*R; X,Y=int(cx+cos(a)*b*.86),int(cy+sin(a)*b); 0<=Y<AH and 0<=X<AW and img.__setitem__((Y,X),hx('#fff8e7'))
    e=(r<R*.47)&(r>=R*.42); img[e]=hx('#fff8e7')
def _grade(img,poco,u):
    """malha do espaco-tempo, afundando nos buracos"""
    for a in range(-10,300,20):
        P=[(a,y) for y in range(120,420,6)]; Q=[(x,120+(a+10)) for x in range(0,272,6)]
        for L_ in(P,Q):
            o=[]
            for x,y in L_:
                for cx,cy,R in poco: d=math.hypot(x-cx,y-cy)+1; f=min(.75,(R*R)/(d*d)*.35); x+=(cx-x)*f; y+=(cy-y)*f
                o.append((x,y))
            for p,q in zip(o,o[1:]): line(img,*p,*q,hx('#3a2a6a'),1)
def ceu_roxo(u):
    img=grad(['#0c0a1c','#1a1230','#2c1840','#1a1230','#0c0a1c'],0,480).copy(); r=noise(3)
    for i in range(110):
        x,y=int((r.uniform(0,AW)-u*(2+i%3*3))%AW),int(r.uniform(0,AH)); img[y,x]=hx(('#fff8e7','#c77dff','#5f86b8')[i%3])
    return img
def atalho(u,t1=1.25):                         # caminho comprido x atalho
    k=ease(cl((u-t1)/.5)); img=ceu_roxo(u); A,B=(62,178),(208,232); R=8+40*k; _grade(img,[(A[0],A[1],R),(B[0],B[1],R)],u); vortice(img,*A,R*.86,u); vortice(img,*B,R,-u)
    q=cl(u/1.1); n=int(40*q)
    for j in range(n):
        f=j/40; X=A[0]+(B[0]-A[0])*f-34*sin(f*math.pi)*0; Y=A[1]+(B[1]-A[1])*f+118*sin(f*math.pi); 
        if j%2==0: rect(img,X-1,Y-1,4,4,hx('#fff8e7' if k<1 else '#6f7885'))
    if k>0:
        for j in range(int(14*k)): f=(j+.5)/14; X=lerp(*[A[0],B[0]],f); Y=lerp(A[1],B[1],f); rect(img,X-2,Y-2,5,5,hx('#c77dff')); rect(img,X-1,Y-1,3,3,hx('#fff8e7'))
    x=A[0] if k<.5 else 0; f=(u*.6)%1; X=A[0]+(B[0]-A[0])*f; Y=A[1]+(B[1]-A[1])*f+118*sin(f*math.pi)*(k<.5); cola(img,lambda s:CR.lado(s,50,G,u,u*9,glow=1),.34,(X-26,Y+8),(50,G)); return img
def negativa(u,fecha=99.):
    k=ease(cl((u-fecha)/1.5)); img=ceu_roxo(u); R=78*(1-.86*k)+2*sin(u*6); _grade(img,[(135,196,R)],u); vortice(img,135,196,R,u); CR.lado(img,60,316+int(3*sin(u*3)),u,u*3,glow=1,piloto=True)
    n=8                                              # setas da energia negativa segurando a boca aberta
    for i in range(n):
        a=i*6.283/n+.2; o=4*sin(u*7); R2=R+12+o; vis=k<.05 or (int(u*12)+i)%3
        if not vis: continue
        c='#58e0d0' if k<.05 else '#6f7885'; x0,y0=135+cos(a)*R2*.86,196+sin(a)*R2; x1,y1=135+cos(a)*(R2+16)*.86,196+sin(a)*(R2+16); line(img,x0,y0,x1,y1,hx(c),3)
        for s in(-.5,.5): line(img,x1,y1,x1-cos(a+s)*7,y1-sin(a+s)*7,hx(c),3)
    return img
def barreira(u,t1=2.):
    img=rua(u,0,moon=(60,110)); noite(img); vortice(img,204,214,40*(1-ease(cl((u-t1)/.4))),u); CR.lado(img,60,G,u,0,glow=.4); remo(img,breathe(IDLE,q12(u)) if u<t1 else E.pose_for('shrug',u-t1,u),34,G,.98); k=ease(cl((u-t1)/.18)); y=int(lerp(-330,0,k))
    for x in(206,254): rect(img,x-2,G-54+y,5,54,I_); rect(img,x-1,G-53+y,3,53,hx('#98a2ae')); rect(img,x-7,G-3+y,15,4,I_)
    for j,Y in enumerate((G-50,G-28)):
        rect(img,196,Y+y,68,14,I_); rect(img,198,Y+2+y,64,10,hx('#fff8e7'))
        for x in range(198,262,12):
            for q in range(10): rect(img,min(261,x+q//2),Y+2+q+y,min(6,262-x-q//2),1,hx('#ff7a2a'))
    for i,x in enumerate((206,254)):
        on=int(u*3+i)%2; disc(img,x,G-58+y,6,I_); disc(img,x,G-58+y,5,hx('#ff6a5a' if on else '#7a2438')); on and light(img,x,G-58+y,34,'#c8303a',.8)
    chao(img,u); return img
# ---------------- final ----------------
def multa(u):
    img=aberto(u+1.); img[:]=(img*.55).astype(np.uint8); q=ease(cl(u/.28)); y=int(lerp(-140,176,q)); 
    def T(s):
        rect(s,60,150,92,96,I_); rect(s,62,152,88,92,hx('#fff8e7')); rect(s,62,152,88,20,hx('#c8303a')); ep.draw_text(s,'MULTA',77,155,hx('#fff8e7'),2); ep.draw_text(s,'142',72,180,I_,4); ep.draw_text(s,'KM/H',94,211,hx('#5a616e'),1)
        for k in range(3): rect(s,70,223+k*6,70-k*16,2,hx('#98a2ae'))
        for k in range(62,150,6): rect(s,k,244,3,3,hx('#fff8e7'))
    cola(img,T,2,(135,y+20),(106,198)); return img
def fechando(u): return negativa(u+3.5,4.0)      # a boca do buraco fecha sem energia negativa
CENAS=dict(fechando=fechando,oficina=oficina,inox=inox,portas=portas,motor=motor,dino=dino,painel137=painel137,usina=usina,fila=fila,relogios=relogios,orbita=orbita,luz=luz,re_=re_,atalho=atalho,negativa=negativa,barreira=barreira,multa=multa)
# (centro x, centro y, zoom): enquadramento padrao quando o roteiro nao diz
CENTRO=dict(aberto=(126,270,122),rosto=(136,246,148),capac=(135,236,118),painel=(140,240,116),lateral=(136,290,132),roda=(110,280,120),espaco=(135,270,132),rastro=(112,280,132),chega=(116,280,132),oficina=(126,260,122),inox=(150,290,160),portas=(150,282,158),motor=(135,240,118),dino=(132,282,130),painel137=(135,244,114),usina=(140,258,118),fila=(135,250,120),relogios=(135,226,113),orbita=(135,236,115),luz=(140,250,122),re_=(130,262,124),atalho=(135,222,115),negativa=(135,232,117),fechando=(135,236,124),barreira=(134,266,122),multa=(135,230,114))
ALVOS={}; MOSTRA_EP={}
def cena(cor='#58b8ff',centro=None,mostra='',**alvos):
    """@cena(cor de destaque, (cx,cy,zoom)) em cima de def nome(u): registra a cena nova. mostra='palavras da fala que ela ilustra'; nome=(cx,cy,zoom) = pontos para nome#ponto.
    def nome(u,m): m('palavra') = segundos desde que a voz disse a palavra (negativo antes): use para fazer algo aparecer na hora certa"""
    def d(f):
        CENAS[f.__name__]=f; ACC[f.__name__]=cor
        MOSTRA_EP[f.__name__]=mostra; ALVOS[f.__name__]=alvos
        if centro: CENTRO[f.__name__]=centro
        return f
    return d
def fr2(n,u,m=None,modo=None):
    f=CENAS.get(n) or C.CENAS[n][0]
    if n=='rosto': return f(round(u*12)/12,modo=modo)                # rosto anda em passos de 12 por segundo
    return ep.quantize(f(u,m or (lambda w:9.)) if f.__code__.co_varnames[1:2]==('m',) else f(u),ACC.get(n,'#58b8ff'))
ACC=dict(fechando='#58e0d0',motor='#ffb040',usina='#58e070',negativa='#58e0d0',atalho='#c77dff',barreira='#c77dff',re_='#c77dff')
if __name__=='__main__':
    L=[a.split(':') for a in sys.argv[2:]]; n=8; c=Image.new('RGB',(n*225,-(-len(L)//n)*400))
    for i,(k,u) in enumerate(L): c.paste(Image.fromarray(fr2(k,float(u))).resize((225,400),0),(i%n*225,i//n*400))
    c.save(sys.argv[1])
__all__=[k for k in globals() if not k.startswith('__')]          # exporta tambem os ajudantes que comecam com _
