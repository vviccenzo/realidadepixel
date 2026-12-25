"""Remo v3: cabelo ondulado com volume e franja de lado, sobrancelha grossa, barba cheia, camiseta preta, e cracha.
retrato(img, u, ...) = close desenhado em 2D (270x480) | corpo() = builder para os planos abertos (motor SDF)"""
import math,numpy as np
from PIL import Image,ImageDraw
import remo2,rig,aliens
from rig import V,sd_ell,sd_capsule
from ep import hx
AW,AH=270,480; yy,xx=np.mgrid[0:AH,0:AW]
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.-.47; BAY=np.tile(B4,(AH//4+1,AW//4+1))[:AH,:AW]
PELE=['#5e3448','#8f5350','#c07a64','#e2a382','#f4c6a2','#ffe2c4']; CAB=['#120c14','#231620','#3a2428','#5a3a30','#84583e']; BARBA=['#1e1216','#38221f','#573628','#7a5036']
ROUPA=['#0c0a14','#16131f','#232030','#363348','#50506c']; AZUL=['#1a3f9a','#2f74e0','#6cb8ff','#c8f0ff']; RIM='#6cc0ff'
def spl(p,n=10,fecha=True):
    p=np.array(p,float); m=len(p); o=[]
    for i in range(m if fecha else m-1):
        g=lambda k:p[k%m] if fecha else p[min(max(k,0),m-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not fecha:o.append(p[-1])
    return np.array(o)
ENC=lambda P:[(136+(a-136)*(1+.05*(b>262)),b if b<=270 else 270+(b-270)*.82) for a,b in P]   # queixo mais curto e largo
def mask(pts): im=Image.new('1',(AW,AH));ImageDraw.Draw(im).polygon([tuple(np.round(q)) for q in pts],fill=1); return np.array(im)
def tons(img,m,v,cols,d=.35):
    i=np.clip(np.floor(v*len(cols)+BAY*d),0,len(cols)-1).astype(int); img[m]=np.array([hx(c) for c in cols])[i[m]]
def mecha(img,pts,w,cols,luz=1.,fio=0,A=None):
    """uma mecha: fita que afina, escura na borda de baixo, clara no topo da curva, com fios"""
    q=spl(pts,12,False); n=len(q); d=np.gradient(q,axis=0); d/=np.maximum(np.hypot(*d.T),1e-6)[:,None]; N=np.stack([-d[:,1],d[:,0]],1); N*=np.where(N[:,1:]>0,-1,1)
    k=np.linspace(0,1,n); W=w*np.sin(np.pi*np.clip(k*.86+.14,0,1))**.7; W=np.maximum(W,.4)
    P=np.concatenate([q+N*W[:,None],(q-N*W[:,None])[::-1]]); m=mask(P); 
    if not m.any(): return
    Y,X=np.nonzero(m); D=(X[:,None]-q[None,:,0])**2+(Y[:,None]-q[None,:,1])**2; j=D.argmin(1); s=((X-q[j,0])*N[j,0]+(Y-q[j,1])*N[j,1])/np.maximum(W[j],.8)
    br=np.exp(-((k[j]-.38)/.2)**2)*luz; v=.30+.24*s+.42*br*(s>-.35)+.09*np.sin(s*5+fio)+BAY[Y,X]*.12
    v[s<-.62]=.05; i=np.clip((v*len(cols)).astype(int),0,len(cols)-1); img[Y,X]=np.array([hx(c) for c in cols])[i]
    if A is not None:A[Y,X]=True
def retrato(img,u,luz=1.,pisca=0.,olhar=0.,cej=0.,dx=0,dy=0,expr=0.):
    """dx,dy: posicao da cabeca; luz: brilho azul da esquerda; pisca 0..1; olhar em px; cej: sobrancelha sobe em px; expr 0 serio .. 1 meio sorriso"""
    L=np.zeros((AH,AW,3),np.uint8); A=np.zeros((AH,AW),bool); sw=1.4*math.sin(u*5.2); q=lambda pts:[(a+dx,b+dy) for a,b in pts]
    r=np.random.default_rng(3)
    # ---- corpo
    c=mask(spl([(28,480),(32,408),(48,378),(84,362),(108,346),(162,346),(188,362),(224,378),(240,408),(244,480)],8)); c[470:]|=c[469]
    v=.42-.0022*(xx-60)-.001*(yy-360)+.10*np.sin(xx*.09+yy*.03)*(yy>395)+.08*np.sin((xx-135)*.05)**2; tons(L,c,v,ROUPA); A|=c
    for a,b in(((62,480),(70,420)),((208,480),(203,424)),((96,440),(112,478)),((176,436),(160,476))): 
        e=spl([a,((a[0]+b[0])/2+3,(a[1]+b[1])/2),b],10,False).astype(int); ok=(e[:,1]<AH); L[e[ok,1],e[ok,0]]=hx(ROUPA[0]); L[e[ok,1],e[ok,0]-1]=hx(ROUPA[3])
    # ---- pescoco e gola
    p=mask(spl([(111,300+dy),(110,338),(100,352),(118,366),(136,370),(154,366),(172,352),(161,338),(160,300+dy)],8)); v=.62-.004*np.abs(xx-128)-.55*np.clip(1-(yy-318-dy)/26,0,1)-.004*(xx-120); tons(L,p,v,PELE); A|=p
    g=spl([(98,349),(112,366),(136,374),(160,366),(174,349)],10,False)
    for o,k in((0,3),(1,2),(2,2),(3,0)):
        e=np.round(g).astype(int); L[e[:,1]+o,e[:,0]]=hx(ROUPA[k]); A[e[:,1]+o,e[:,0]]=True
    for s in(-1,1):                                 # cordao e cracha
        e=np.round(spl([(136+s*30,356),(136+s*22,390),(136+s*7,424)],14,False)).astype(int)
        for o,k in((0,'#ff8a2a'),(1,'#ff8a2a'),(2,'#a84420')): L[np.minimum(e[:,1],479),e[:,0]+o]=hx(k)
    R=lambda x,y,w,h,k:L.__setitem__((slice(y,y+h),slice(x,x+w)),hx(k))
    R(114,424,45,56,'#0c0a14');R(115,425,43,55,'#ff7a2a');R(115,425,43,2,'#ffb868');R(129,428,14,3,'#0c0a14');R(120,435,33,45,'#fff8e7');R(124,440,14,17,'#5f86b8');R(127,442,8,7,'#231620');R(128,446,6,6,'#e2a382');R(126,452,10,5,'#16131f')
    for k,w in enumerate((10,7,10)): R(141,441+k*5,w,2,'#232030')
    R(124,462,25,3,'#ff7a2a'); [R(124+i*3,469,1+i%2,8,'#231620') for i in range(8)]
    # ---- cabelo de tras
    b=mask(spl(q([(95,240),(91,222),(91,204),(96,187),(107,171),(128,161),(152,162),(172,174),(182,195),(184,218),(180,240),(135,236)]),8)); tons(L,b,.14+0*xx,CAB,.1); A|=b
    # ---- orelha e rosto
    for s,X in((-1,93),(1,180)): e=np.hypot((xx-X-dx)/5.5,(yy-246-dy)/10)<1; tons(L,e,.5-.25*(np.hypot((xx-X-dx)/3,(yy-246-dy)/6)<1)-(.1 if s>0 else 0),PELE); A|=e
    f=mask(spl(q(ENC([(96,214),(94,240),(97,266),(105,292),(119,312),(136,319),(153,312),(168,292),(176,266),(179,240),(177,212),(160,190),(135,184),(112,190)])),8))
    gx,gy=xx-dx,yy-dy; E=lambda X,Y,a,b_:np.exp(-((gx-X)/a)**2-((gy-Y)/b_)**2)
    v=.70-.0046*np.maximum(gx-128,0)-.0036*np.maximum(100-gx,0)*4-.0008*(gy-230)
    v+=.13*E(113,257,11,8)+.09*E(159,257,9,7)+.10*E(126,208,20,9)                     # macas e testa
    v-=.24*E(115,232,13,5)+.26*E(155,232,13,5)                                         # orbitas
    v-=.17*E(147,248,4,13)+.26*(E(142,267,10,3.2))                                      # lado e base do nariz
    v+=.17*E(134,246,3.2,14)+.17*E(134,261,5.5,4.5)-.2*E(165,284,16,20)-.30*np.clip((206-gy)/16,0,1)*(gx>124)
    tons(L,f,v,PELE,.5); A|=f
    for X in(127,144): L[269+dy:271+dy,X-2+dx:X+2+dx]=hx(PELE[0])                      # narinas
    for (a,b_) in((121,264),(122,267),(150,263),(150,266)): L[b_+dy,a+dx]=hx(PELE[1])
    # ---- olhos
    for s,X in((0,115),(1,155)):
        X+=dx;Y=236+dy; ab=np.maximum(0,(1-((xx-X)/9.5)**2))
        top=Y-5.2*ab*(1-pisca)+.6*(1-ab)+pisca*2.; bot=Y+3.2*ab**.8
        o=(yy>=top)&(yy<=bot)&(np.abs(xx-X)<9); L[o]=hx('#e9dfe0'); L[o&(yy<top+1.6)]=hx('#b09aa8')
        ir=np.hypot(xx-X-olhar,(yy-Y+.6))<4.3; L[o&ir]=hx('#4a2c22'); L[o&ir&(yy>Y)]=hx('#8a5a38'); L[o&(np.hypot(xx-X-olhar,yy-Y+.6)<2.1)]=hx('#0c0a14')
        if pisca<.5: L[int(Y)-3:int(Y)-1,int(X+olhar)-2:int(X+olhar)]=hx('#ffffff')
        for t_,k in((top-1,CAB[0]),(top,CAB[0]),(bot+1,PELE[2])): m=(np.abs(yy-np.round(t_))<.5)&(np.abs(xx-X)<(10 if k==CAB[0] else 7)); L[m]=hx(k)
        m=(np.abs(yy-np.round(top-4))<.5)&(np.abs(xx-X)<8); L[m]=hx(PELE[1 if s else 2])
        L[bot.astype(int)[0,0]+0:0]=0
    # ---- sobrancelhas grossas, com fios
    for s,X in((-1,115),(1,155)):
        for i in range(-12,13):
            k=i*s*-1; h=5.2*(1-max(0,(-k+2)/15)**2*.75) if k<6 else 4.6; y=224-cej+(.018*(i)**2 if k<0 else 0)-(-k*.10 if k<0 else 0)+(.8 if k>6 else 0)
            for j in range(int(h)): L[int(y+j)+dy,X+i+dx]=hx(CAB[1 if (i*3+j*2)%5 else 3] if j else CAB[2])
    # ---- barba cheia
    bm=mask(spl(q(ENC([(94,244),(98,258),(103,268),(112,274),(120,271),(128,270),(136,272),(144,270),(152,271),(161,274),(170,267),(176,256),(180,242),(179,268),(173,294),(160,316),(147,326),(136,329),(124,326),(111,315),(100,293),(94,266)])),6))
    v=.52-.0052*np.maximum(gx-120,0)-.0045*np.maximum(gy-290,0)+.10*np.sin(gx*1.3+gy*.35)*np.sin(gy*.55)-.0*gx; tons(L,bm,v,BARBA,.7); A|=bm
    for i in range(210):                            # fios
        X,Y=r.uniform(94,180),r.uniform(246,317); 
        if not bm[int(np.clip(Y+dy,0,479)),int(np.clip(X+dx,0,269))]: continue
        a=(X-136)/44*.9; n=int(r.integers(3,7)); k=hx(BARBA[3] if r.random()<.38 and X<150 else BARBA[0] if r.random()<.55 else BARBA[2])
        for j in range(n):
            y_,x_=int(Y+j+dy),int(X+a*j+dx)
            if 0<=y_<AH and 0<=x_<AW and (bm[y_,x_] or Y>304): L[y_,x_]=k; A[y_,x_]=True
    for X in range(97,176,4):                        # borda irregular na bochecha
        ys=np.nonzero(bm[:,X+dx])[0]
        if len(ys): L[ys[0]-1-(X*7)%3:ys[0],X+dx]=hx(BARBA[2])
    # ---- boca e bigode
    m=(np.abs(gx-136)<13)&(gy>=276)&(gy<=288-.03*(gx-136)**2); L[m]=hx(PELE[3])
    sm=lambda x:281+.012*(x-136)**2*(1-2*expr)-expr*np.maximum(0,(x-138))*.16
    for X in range(123,150):
        y=int(round(sm(X)))+dy; e=abs(X-136); L[y,X+dx]=hx('#4a1f28')
        if e<11: L[y-2:y,X+dx]=hx('#a85650'); h=3 if e<8 else 2; L[y+1:y+1+h,X+dx]=hx('#cf7a6c'); 
        if e<5: L[y+2,X+dx]=hx('#e89c88')
        if e<7: L[y+1+3,X+dx]=hx(PELE[1])
    for s in(-1,1):
        for i in range(24):
            X=136+s*(1+i*.75); Y=271+.05*i+.012*i*i
            for j in range(int(5.5+(i>14)*2+i*.12)): L[int(Y+j*.95)+dy,int(X+s*j*.35)+dx]=hx(BARBA[1 if (i+j)%4 else 3 if s<0 else 2] if j else BARBA[2])
    for X in range(131,142): L[290+dy:297+dy-abs(X-136)//2,X+dx]=hx(BARBA[1 if X%3 else 0])
    # ---- cabelo da frente: topo e franja jogada para a direita
    raiz=(112,176)
    T=[([(104,194),(96,204),(94,218),(97,232)],5,.5),([(110,186),(99,192),(93,206),(94,222)],5.5,.7),([(116,180),(104,181),(96,192),(93,208)],6,.8),
       ([(112,184),(104,192),(101,202),(98,214)],6,.7),
       ([(170,184),(179,196),(181,214),(179,232)],5.5,.35),([(164,178),(178,186),(183,202),(182,222)],5.5,.45),([(158,190),(173,200),(179,216),(178,234)],5.5,.3),
       ([(112,174),(136,165),(161,170),(179,192)],8.5,.75),([(108,178),(126,168),(150,168),(172,184)],7.,.95),([(116,172),(105,177),(98,188),(94,204)],6.5,.8),
       ([(118,180),(142,176),(166,187),(177,208)],9,.75),([(114,182),(134,184),(160,196),(177,221)],9.5,.95),([(113,184),(124,190),(145,202),(168,223)],8,1.),
       ([(114,185),(121,194),(134,206),(152,218)],6.5,.9)]
    for i,(p,w,lz) in enumerate(T):
        p=[(a+sw*(k/3)**2*(1 if i>6 else .5),b) for k,(a,b) in enumerate(p)]; mecha(L,q(p),w,CAB,lz,i*1.7,A)
    mecha(L,q([(116,183),(127,193),(143,204),(163+sw,221)]),3.6,CAB,1.,0,A)
    mecha(L,q([(115,187),(121,197),(127,208),(136+sw*1.3,222)]),3.,CAB,.9,2,A); mecha(L,q([(119,188),(128,198),(134,209),(146+sw*1.6,226)]),2.,CAB,.6,1,A)
    # ---- luz de recorte azul (esquerda) e quente (direita)
    e1=A&~np.roll(A,1,1)&(xx<140); e2=A&~np.roll(A,2,1)&(xx<140); e3=A&~np.roll(A,-1,1)&(xx>140)
    if luz>.3: L[e2]=(L[e2]*.45+hx('#2f74e0')*.55*min(1,luz)).astype(np.uint8); L[e1]=hx(RIM if luz>.6 else '#2f74e0')
    L[e3]=hx('#b0644a')
    fo=(xx<118)&A&~e1; L[fo]=np.clip(L[fo]+np.outer(np.clip((118-xx[fo])/50,0,1)*(BAY[fo]>.0)*luz*.35,hx('#2f74e0')),0,255).astype(np.uint8)
    img[A]=L[A]; return A

aliens._m('cab3',['#120c14','#231620','#3a2428','#5a3a30']); aliens._m('barba3',['#24161a','#3a2420','#573628','#6e4832'])
_base=remo2.remo_canon()
def corpo():
    """planos abertos: mesmo corpo do Remo, com o cabelo e a barba novos"""
    def build(P):
        L,J=_base(P); R=J['Rhd']; hc=J['head']; o=[('barba3' if 'barba' in m else m,f) for m,f in L if m!='cab' and m!='mecha']; piv=J['neck']+R@V(0,2.5,0)
        def h(m,c,rad): f=lambda p,c=hc+R@V(*c),rad=V(*rad):sd_ell(p,c,rad,R); o.append((m,remo2._scaled(f,piv,1.14)))
        h('cab3',(0,3.6,-.9),(6.9,6.1,6.7)); h('cab3',(0,.2,-2.3),(6.35,6.,4.75)); h('cab3',(0,-1.9,-2.75),(5.4,4.6,4.15))
        for x,y,z,a in((-4.8,6.2,1.6,2.6),(-1.5,7.7,.8,2.9),(2.8,7.4,1.2,2.8),(5.2,5.4,2.,2.4),(-2.8,6.8,-2.8,2.6),(2.2,7.1,-2.8,2.6),(0,6.6,4.8,2.6),(-4.,6.,4.8,2.2),(3.5,5.7,5.,2.4)): h('cab3',(x,y,z),(a,a*.86,a))
        for x in(-2.7,2.7): h('eyeD',(x,.4,6.5),(1.05,1.15,.8)); h('cab3',(x,2.5,6.5),(1.9,.55,.8))
        return o,J
    build.__name__='remo_v3'; return build
