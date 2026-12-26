"""Planos de EDIT (sem texto) feitos no motor 2D da serie: rua molhada, lua, neon, closes do Remo oficial.
python3 cenas.py folha saida.png | python3 cenas.py seq NOME pasta"""
import sys,os,math,functools,hashlib,numpy as np
from PIL import Image
import limpo, remo2, rig, remo3
import ep_delorean as D
from ep_delorean import E,ep,rect,line,disc,hx,K,CR,ease,cl,lerp,P,IDLE,breathe
AW,AH,G=270,480,340; yy,xx=np.mgrid[0:AH,0:AW]; REMO=remo3.corpo(); YR=float(os.environ.get('YR','.3'))
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.; BAY=np.tile(B4,(AH//4+1,AW//4+1))[:AH,:AW]
H=lambda s:hx(s).astype(float)
@functools.lru_cache(256)
def _grad(cols,y0,y1):
    q=np.clip((yy-y0)/(y1-y0),0,.9999)*(len(cols)-1); i=q.astype(int); f=q-i
    band=(f>.72+.28*BAY).astype(int)          # faixas chapadas, pontilhado so na emenda
    return np.array([hx(c) for c in cols])[np.minimum(i+band,len(cols)-1)]
def grad(cols,y0,y1): return _grad(tuple(cols),y0,y1).copy()
def caixa(cx,cy,rx,ry):
    """recorte da tela que contem a elipse: desenha so onde ha o que pintar"""
    x0,x1,y0,y1=max(0,int(cx-rx)-1),min(AW,int(cx+rx)+3),max(0,int(cy-ry)-1),min(AH,int(cy+ry)+3); return (slice(y0,max(y0,y1)),slice(x0,max(x0,x1)))
def light(img,cx,cy,r,col,k=1.,sy=1.):
    q=caixa(cx,cy,r,r*sy); d=np.hypot(xx[q]-cx,(yy[q]-cy)/sy)/r; v=np.floor(np.clip(1-d,0,1)*5+BAY[q]*.8)/5*k
    img[q]=np.clip(img[q]+v[...,None]*H(col),0,255).astype(np.uint8)
def noise(seed): return np.random.default_rng(seed)
def skyline(seed,base,hmin,hmax,wmin,wmax,body,edge,win,p,W=540):
    r=noise(seed); a=np.zeros((AH,W,4),np.uint8); x=0
    def R(x0,y0,w,h,c): a[max(0,y0):y0+h,max(0,x0):x0+w]=(*hx(c),255)
    while x<W:
        w=min(int(r.integers(wmin,wmax)),W-x); h=int(r.integers(hmin,hmax)); y=base-h; R(x,y,w,AH-y,body); R(x,y,1,AH-y,edge); R(x,y,w,1,edge)
        k=r.random()
        if k<.3: R(x+w//2,y-14,1,14,body); R(x+w//2,y-15,1,1,'#ff6a5a')
        elif k<.55: R(x+4,y-5,w//2,5,body); R(x+4,y-5,w//2,1,edge)
        elif k<.7: R(x+w//3,y-9,8,9,body); R(x+w//3-1,y-10,10,2,edge)
        for wy in range(y+6,base+40,7):
            for wx in range(x+4,x+w-4,5):
                if r.random()<p: R(wx,wy,2,3,win[int(r.integers(len(win)))])
        x+=w
    return a
L1=skyline(3,300,90,170,18,34,'#26385a','#3e62b0',['#5f86b8'],.18)
L2=skyline(8,320,60,130,22,40,'#1a2050','#26385a',['#ffb040','#ffe28a','#5f86b8'],.3)
def over(img,a,d,y=0):
    d=int(round(d))%a.shape[1]; b=np.roll(a,-d,1)[:,:AW]; m=b[...,3]>0; img[m]=b[m][:,:3]
SHOP=np.concatenate([D.BG['city'][258:G]]*2,1).copy()
def neon(img,x,y,w,h,col,t,seed):
    on=not(int(t*12+seed)%23 in(3,5)); c=hx(col) if on else hx('#4e3046'); rect(img,x-1,y-1,w+2,h+2,hx('#160c1c')); rect(img,x,y,w,1,c);rect(img,x,y+h-1,w,1,c);rect(img,x,y,1,h,c);rect(img,x+w-1,y,1,h,c)
    r=noise(seed)
    for j in range(y+4,y+h-3,6): rect(img,x+3,j,int(r.integers(3,max(4,w-5))),2,c)
    if on: light(img,x+w/2,y+h/2,34,col,.35)
def rua(t,d=0.,moon=(196,120),glow=0):
    img=grad(['#0c1024','#141a34','#1a2050','#1e2e5e','#3e4a90','#6a4a8c','#a85a8c'],30,300).copy()
    r=noise(5)
    for i in range(80):
        x,y=int(r.uniform(0,AW)),int(r.uniform(0,220))
        if (i+int(t*6))%11: img[y,x]=hx('#fff8e7' if i%3 else '#5f86b8')
    mx,my=moon; light(img,mx,my,74,'#58b8ff',.35); disc(img,mx,my,27,hx('#ffe28a')); disc(img,mx-3,my-2,24,hx('#fff8e7'))
    for a,b,q in((-9,-6,5),(6,4,4),(-4,10,3),(9,-9,3)): disc(img,mx+a,my+b,q,hx('#ffe28a'))
    for i,(a,b,w) in enumerate(((20,150,70),(150,182,90),(240,140,60))): 
        X=int((a-d*.05-t*2)%380)-90; rect(img,X,b,w,3,hx('#3e4a90')); rect(img,X+12,b-3,w-34,3,hx('#3e4a90'))
    over(img,L1,d*.12); over(img,L2,d*.28)
    s=np.roll(SHOP,-int(d*.6)%AW,1)[:,:AW]; img[258:G]=s
    for k,(x,c,h) in enumerate(((22,'#ff5aa8',40),(112,'#58b8ff',30),(214,'#ff7a2a',46))): neon(img,int((x-d*.6)%AW)-10,212+k*4,14,h,c,t,k+7)
    for k in range(2):                       # postes em primeiro plano do fundo
        X=int((60+k*170-d*.8)%340)-30; rect(img,X,196,3,G-196,hx('#160c1c')); rect(img,X,196,16,3,hx('#160c1c')); rect(img,X+12,199,6,2,hx('#fff8e7')); light(img,X+14,206,30,'#ffb040',.5)
    img[G-8:G]=hx('#3a3f4a'); img[G-8]=hx('#6f7885')
    return img
def chao(img,t,d=0.):
    """asfalto molhado: reflexo do que esta acima, com ondinha e poca"""
    n=AH-G; src=img[G-1:G-1-n:-1].astype(float)
    for j in range(n):
        o=int(round(math.sin(j*.9+t*5)*(1+j/40)))*(1 if j%3 else 2); src[j]=np.roll(src[j],o,0)
    road=np.zeros((n,AW,3)); road[:]=H('#23232e'); u=(xx[:n]+int(d))%AW; j=yy[:n]
    wet=np.sin(u/AW*2*np.pi*2+j*.12)+np.sin(u/AW*2*np.pi*5-j*.2)*.5>-.35
    k=np.where(wet,.62,.2)*(1-j/n*.45); o=road*(1-k[...,None])+src*k[...,None]
    g=((u*7+j*13)%61==0); o[g]=H('#4a4a56'); m=(j>52)&(j<58)&(u%54<30); o[m]=H('#ffe28a')*.85
    img[G:]=np.clip(o,0,255).astype(np.uint8); img[G:G+1]=hx('#98a2ae')
_C={}
BONECOS=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'_cache','bonecos')
_FONTE=hashlib.sha1(b''.join(open(m.__file__,'rb').read() for m in(rig,remo2,remo3))).hexdigest()
def remo(img,pose,x,ground,scale=.7,yaw=None,size=None,hair='#5a7ad0',rim=True):
    yaw=E.YAW if yaw is None else yaw; W=size or (int(110*scale)+30,int(130*scale)+30); key=(repr(sorted(pose.items(),key=str)),scale,yaw,W,hair)
    if key not in _C:                      # boneco pronto fica guardado em disco e serve a todos os videos
        f=f'{BONECOS}/{hashlib.sha1((repr(key)+str(rim)+_FONTE).encode()).hexdigest()[:20]}.npy'
        try: _C[key]=np.load(f)
        except (OSError,ValueError,EOFError):
            im,info=rig.render(pose,yaw,size=W,origin=(W[0]//2,4),scale=scale,build=REMO); _C[key]=remo2.rim(im,hair=hair) if rim else im
            os.makedirs(BONECOS,exist_ok=True); g=f'{f}.{os.getpid()}.npy'; np.save(g,_C[key]); os.replace(g,f)
    im=_C[key]; a=im[...,3]>0; bot=np.nonzero(a.any(1))[0].max(); X=int(round(x-im.shape[1]/2)); Y=int(round(ground-bot))
    ys,xs=np.nonzero(a); ok=(ys+Y>=0)&(ys+Y<AH)&(xs+X>=0)&(xs+X<AW); img[ys[ok]+Y,xs[ok]+X]=im[ys[ok],xs[ok],:3]
def raio(img,a,b,seed,w=1,col='#c8f0ff'):
    r=noise(seed); n=9; pts=[(lerp(a[0],b[0],i/n)+(r.uniform(-7,7) if 0<i<n else 0),lerp(a[1],b[1],i/n)+(r.uniform(-7,7) if 0<i<n else 0)) for i in range(n+1)]
    for p,q in zip(pts,pts[1:]): line(img,*p,*q,hx('#58b8ff'),w+2)
    for p,q in zip(pts,pts[1:]): line(img,*p,*q,hx(col),w)
def riscos(img,t,v,y0,y1,n=26,seed=2,cols=('#c8f0ff','#58b8ff','#5f86b8')):
    r=noise(seed)
    for i in range(n):
        y,x,s=int(r.uniform(y0,y1)),r.uniform(0,400),r.uniform(.6,1.5); L=int((12+46*s)*min(1,v)); rect(img,int((x-t*700*s)%400)-80,y,L,1 if s<1.1 else 2,hx(cols[i%3]))
def zoom(img,cx,cy,z):
    w,h=AW//z,AH//z; x0=int(np.clip(cx-w/2,0,AW-w)); y0=int(np.clip(cy-h/2,0,AH-h)); c=img[y0:y0+h,x0:x0+w].repeat(z,0).repeat(z,1)
    o=np.zeros((AH,AW,3),np.uint8); o[:c.shape[0],:c.shape[1]]=c[:AH,:AW]; return np.maximum(o,0) if c.shape[:2]==(AH,AW) else np.pad(c,((0,AH-c.shape[0]),(0,AW-c.shape[1]),(0,0)),mode='edge')
q12=lambda t:math.floor(t*12+1e-6)/12
def faisca(img,x,y,t,n,seed,vx=-1.):
    for i in range(n):
        r=noise(seed*100+i); a=(t*1.6+r.random())%1; v=r.uniform(60,190); X=x+vx*v*a+r.uniform(-4,4); Y=y-r.uniform(20,90)*a+110*a*a
        if Y<G+20: rect(img,int(X),int(Y),2 if a<.5 else 1,2 if a<.5 else 1,hx('#fff8e7' if a<.25 else '#ffe28a' if a<.5 else '#ff7a2a'))
# ------------------ planos: funcao(u) com u em segundos ------------------
def carro_parado(u,porta=1.,gl=.3,pose=None):
    img=rua(u,0); light(img,222,322,60,'#ffe28a',.55,.45)
    CR.lado(img,70,G,u,0,glow=gl,porta=porta); remo(img,pose or breathe(IDLE,q12(u)),44,G,.98)
    chao(img,u); light(img,150,G+6,90,'#58b8ff',.25*gl,.3); return zoom_f(img)
def zoom_f(i): return i
def aberto(u): return carro_parado(u,1.,.35+.3*(int(u*12)%5==0))
def chega(u):
    k=ease(cl((u-.35)/.45)); img=carro_parado(u,k,cl(1.2-u*.6))
    if u<.9:
        for i in range(4): raio(img,(90+i*38,300),(70+i*48,250 if i%2 else 338),int(u*15)*7+i)
    r=noise(3)                               # vapor
    for i in range(40):
        a=(u*.5+r.random())%1; rect(img,int(80+r.uniform(0,150)),int(318-a*60),2 if a<.5 else 1,2 if a<.5 else 1,hx('#c8f0ff' if i%2 else '#5f86b8'))
    return img
def close(img,p):                      # so a janela visivel (x 10-260, y 140-480): bem mais rapido que o corpo todo
    k=('close',repr(sorted(p.items(),key=str)),YR)
    if k not in _C: _C[k]=remo2.rim(rig.render(p,YR,size=(250,340),origin=(122,-470),scale=7.4,build=REMO)[0],hair='#58b8ff')
    im=_C[k]; m=im[...,3]>0; img[140:480,10:260][m]=im[m][:,:3]
ROSTO=dict(duvida=(2.4,3,0.),surpresa=(0,6,.15),riso=(1.,2,1.),serio=(0,-1,0.))     # olhar para o lado, sobrancelha, sorriso
def rosto(u,az=1.,modo=None):
    img=rua(u,30,moon=(214,110)); b=img.astype(float)*.42; img[:]=b.astype(np.uint8)
    f=.6+.4*(int(u*15)%4!=0); light(img,40,250,190,'#2a6ad8',.75*f*az)
    q=q12(u); p=P(head=(.10-.22*ease(cl(u/.9)),.05,.04),chest=(.05,0,0),blink=1. if .55<q<.68 else 0.,hips_y=.4*math.sin(q*3))
    light(img,96,300,120,'#58b8ff',.3*f*az); img[:]=ep.quantize(img,'#58b8ff'); a=ease(cl((u-.15)/.5)); remo3.retrato(img,q,luz=f*az,pisca=[.6,1.,.5][min(2,int((q-.75)*12+.01))] if .749<=q<.99 else 0.,olhar=int(round(ROSTO[modo][0]*a if modo else 2.4*a)),cej=int(round((ROSTO[modo][1] if modo else 2)*a)),dx=int(round(math.sin(q*3))),dy=9+int(round(1.4*math.sin(q*4.4))),expr=(ROSTO[modo][2] if modo else .7)*ease(cl((u-(.2 if modo else .95))/.3)))
    for i in range(3):
        if int(u*15+i*3)%5==0: raio(img,(0,150+i*70),(60+i*16,190+i*60),int(u*15)*5+i)
    return img
def capac(u):
    a=np.zeros((AH,AW,3),np.uint8); a[:]=grad(['#121a2c','#23262e','#23262e','#121a2c'],0,480); a[((xx+yy)%6==0)&(yy>130)&(yy<350)]=hx('#3a3f4a')
    for y in(140,330): rect(a,0,y,AW,3,hx('#5a616e')); [disc(a,x,y+1,3,hx('#98a2ae'),hx('#160c1c')) for x in range(12,AW,30)]
    CR.fluxo(a,104,198,u*1.4,1); p=.5+.5*math.sin(u*18); light(a,135,238,60+20*p,'#ffb040',.5); light(a,135,238,26,'#fff8e7',.7*p)
    im=zoom(a,135,236,3 if u>.5 else 2)
    for i in range(3):
        if int(u*15)%3!=i: raio(im,(135,236),(135+130*math.cos(i*2.1+int(u*15)),236+150*math.sin(i*2.1+int(u*15))),int(u*15)*11+i,2)
    return im
def painel(u):
    a=D.BG['dash'].copy(); v=lerp(60,142,ease(cl(u/.7))); D.dial(a,135,262,76,min(v,150),u)
    b=(int(u*12)%2) if v>138 else 0; light(a,185,300,90,'#c8303a',(.25+.35*b)*cl(u/.5)); light(a,135,262,80,'#58b8ff',.14); return zoom(a,146,250,2) if u>.35 else a
def borra(img,y0,y1,n,k):
    """borrao de movimento horizontal do fundo: sensacao de velocidade e sem piscar"""
    a=img[y0:y1].astype(float); c=np.cumsum(np.concatenate([a[:,-n:],a],1),1); b=(c[:,n:]-c[:,:-n])/n; img[y0:y1]=(a*(1-k)+b*k).astype(np.uint8)
def lateral(u,v0=620):
    d=u*v0; img=rua(u,d); borra(img,196,258,24,.8); borra(img,258,G-8,54,.88); riscos(img,u,1,150,330,16); x=52+10*math.sin(u*7); b=int(u*20)%2
    light(img,x+170,G-24,80,'#ffe28a',.8,.4); CR.lado(img,int(x),G-b,u,u*26,glow=1,fogo=60,piloto=True); chao(img,u,d*1.5); light(img,x+90,G-10,120,'#58b8ff',.42,.5)
    for i in range(3): raio(img,(x+150,G-30),(x+190+i*9,G-60+i*26),int(u*15)*3+i)
    riscos(img,u,1.4,G+10,470,14,9); faisca(img,x+30,G-3,u,26,5); return img
def roda(u):
    d=u*620; img=rua(u,d); borra(img,196,258,24,.9); borra(img,258,G-8,54,1.); img[258:G-8]=(img[258:G-8]*.62).astype(np.uint8); riscos(img,u,1.2,200,300,5); CR.lado(img,20,G-int(u*20)%2,u,u*30,glow=1,fogo=30,piloto=True); chao(img,u,d*1.6); borra(img,G+3,AH,40,.85); light(img,60,G-8,60,'#ff7a2a',.5,.6); faisca(img,50,G-2,u,46,8); riscos(img,u,1.5,G+14,420,4,4); return zoom(img,62,318,3)
def frente_v(u,seed=6,cx=135,cy=250,cols=('#c8f0ff','#58b8ff','#5f86b8'),n=70,sp=1.6):
    pts=[]
    for i in range(n):
        r=noise(seed*1000+i); a=r.uniform(0,6.283); q=((u*sp+r.random())%1)**2; R0=12+q*300; R1=R0+4+q*60; pts.append((a,R0,R1,cols[i%3],2 if q>.4 else 1))
    return pts
def traseira(u):
    img=rua(u,0,moon=(135,120)); img[G-90:G]=(img[G-90:G]*.7).astype(np.uint8); chao(img,u,0)
    for i in range(9):                       # faixas da pista vindo na nossa direcao
        q=((u*2.2+i/9)%1)**2; y=G+q*140; rect(img,135-int(2+q*7),y,int(4+q*14),int(2+q*16),hx('#ffe28a'))
    for a,R0,R1,c,w in frente_v(u,4,135,285): 
        if math.sin(a)<.5: line(img,135+math.cos(a)*R0,285+math.sin(a)*R0,135+math.cos(a)*R1,285+math.sin(a)*R1,hx(c),w)
    s=np.zeros_like(img); s[:]=(255,0,255); CR.tras(s,135,300+int(u*20)%2,u,1.,1); c=s[232:304,88:182]; m=(c!=(255,0,255)).any(-1); c=c.repeat(2,0).repeat(2,1); m=m.repeat(2,0).repeat(2,1)
    for sg in(-1,1): light(img,135+sg*62,G+50,72,'#ff7a2a',.8,.6); light(img,135+sg*50,G-34,60,'#58b8ff',.5)
    for i in range(16):
        q=((u*1.5+i/16)%1); y=G+44+q*98; w=4+q*11
        for sg in(-1,1):
            X=135+sg*(62+q*36)
            for j in(-1,0,1):
                h=(8+q*20)*(.55+.45*abs(math.sin(i*2.3+j*1.9+u*23)))
                for k,co in((1,'#c8303a'),(.7,'#ff7a2a'),(.4,'#ffe28a')):
                    for v in range(int(h*k)): ww=w*.7*k*(1-v/(h*k)); rect(img,X+j*w*.7-ww/2+1.5*math.sin(v*.5+u*20+i),y-v,max(1,ww),1,hx(co))
    y0,x0=G+58-c.shape[0],135-c.shape[1]//2; img[y0:y0+c.shape[0],x0:x0+c.shape[1]][m]=c[m]
    return img
def espaco(u):
    img=grad(['#0c1024','#121a2c','#1e1030','#3a1840','#1e1030','#0c1024'],0,480).copy()
    for a,R0,R1,c,w in frente_v(u,7,135,240,('#fff8e7','#58b8ff','#c77dff'),110,1.9): line(img,135+math.cos(a)*R0,240+math.sin(a)*R0*1.4,135+math.cos(a)*R1,240+math.sin(a)*R1*1.4,hx(c),w)
    light(img,135,240,100,'#c77dff',.4); y=300+int(5*math.sin(u*6)); s=np.zeros_like(img); CR.lado(s,51,y,u,u*20,glow=1,fogo=50,piloto=True); m=s.any(-1); img[m]=s[m]; light(img,140,y-24,110,'#58b8ff',.4,.6)
    for i in range(3): raio(img,(190,y-30),(225+i*14,y-70+i*34),int(u*15)*3+i)
    return img
def buraco(u):
    img=grad(['#0c1024','#1e1030','#3a1840','#1e1030','#0c1024'],0,480).copy(); q=cl(u/1.5); R=70+150*q*q
    for a,R0,R1,c,w in frente_v(-u,7,135,220,('#fff8e7','#c77dff','#58b8ff'),90,1.2): line(img,135+math.cos(a)*R0,220+math.sin(a)*R0*1.3,135+math.cos(a)*R1,220+math.sin(a)*R1*1.3,hx(c),w)
    dx,dy=(xx-135)/.86,yy-220; r=np.hypot(dx,dy); an=np.arctan2(dy,dx); m=r<R; s=np.floor((an*4/6.283+np.log(np.maximum(r,3))*2.2-u*.9)%1*4).astype(int)
    img[m]=np.array([hx(c) for c in('#5a2d86','#5a2d86','#44285e','#3a1840')])[s][m]; img[r<R*.3]=hx('#0c0614'); e=(r<R*.36)&(r>=R*.3); img[e]=hx('#fff8e7'); light(img,135,220,R*1.4,'#6a3ab0',.5)
    k=1-q; y=int(lerp(238,412,k)); s=np.zeros_like(img); CR.lado(s,int(lerp(51,40,k)),y,u,u*20,glow=1,fogo=60,piloto=True); mm=s.any(-1)
    if q>.55: f=max(.2,1-(q-.55)*1.7); ys,xs=np.nonzero(mm); cx,cy=135,y-24; X=(cx+(xs-cx)*f).astype(int); Y=(cy+(ys-cy)*f).astype(int); img[Y,X]=s[ys,xs]
    else: img[mm]=s[mm]
    return img
def rastro(u):
    img=rua(u*.5,0); f=cl(1.25-u*.35)
    for y,g in((G+1,1.),(G-1,.8)): T=CR._T(img,0,y); CR._fogo(T,-4,60+214*f,u*.8+g); T.fim()
    hop=max(0,46*math.exp(-u*1.2)*abs(math.sin(u*3.6))); D.plate(img,168,int(G-14-hop),math.cos(u*9) if u<2. else 1)
    k=cl(u/1.3); q=q12(u); pose=E.pose_for('walk',q,q) if k<1 else breathe(P(head=(-.1,.2,0)),q); remo(img,pose,lerp(14,78,k),G,.98,hair='#ff7a2a'); chao(img,u)
    T=CR._T(img,0,G+12); CR._fogo(T,-4,40+214*f,u*.8+2); T.fim(); light(img,135,G,170,'#ff7a2a',.5*f,.4)
    r=noise(12)
    for i in range(34): a=(u*.35+r.random())%1; rect(img,int(r.uniform(0,270)+6*math.sin(u*3+i)),int(G-a*180),1+i%2,1+i%2,hx('#ffe28a' if a<.4 else '#ff7a2a'))
    return img
CENAS=dict(aberto=(aberto,2.2),rosto=(rosto,1.6),capac=(capac,1.),painel=(painel,1.1),lateral=(lateral,2.),roda=(roda,1.),traseira=(traseira,1.2),espaco=(espaco,1.4),buraco=(buraco,1.6),rastro=(rastro,2.),chega=(chega,2.2))
def fr(n,u):
    if n=='rosto': return CENAS[n][0](u)     # o retrato tem paleta propria
    return ep.quantize(CENAS[n][0](u),'#58b8ff')
if __name__=='__main__':
    if sys.argv[1]=='folha':
        N=sys.argv[3].split(',') if len(sys.argv)>3 else list(CENAS); c=Image.new('RGB',(len(N)*180,2*320))
        for i,n in enumerate(N):
            for j,f in enumerate((.25,.85)): c.paste(Image.fromarray(fr(n,f*CENAS[n][1])).resize((180,320),0),(i*180,j*320))
        c.save(sys.argv[2])
    else:
        n,o=sys.argv[2:4]; os.makedirs(o,exist_ok=True); fps=60
        fr_=range(int(CENAS[n][1]*fps)+1); p,q=map(int,(sys.argv[4] if len(sys.argv)>4 else '0/1').split('/'))
        for f in [f for f in fr_ if (f//5)%q==p]: Image.fromarray(fr(n,f/fps)).resize((1080,1920),0).save(f'{o}/{n}_{f:03d}.png',compress_level=1)
