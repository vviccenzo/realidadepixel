"""pecas soltas que servem a varios videos (270x480): girar, sombra, estilhaco, texto de placa, pedra, metal, gema, fagulha"""
from cenas_doc import *
def gira(img,fn,ang,at,org,z=1.):
    """desenha fn num quadro vazio e cola girado (radianos, horario) e ampliado: org da arte cai em at"""
    s=np.zeros_like(img); s[:]=(255,0,255); fn(s); c,n=cos(ang)/z,sin(ang)/z; X=np.round(org[0]+c*(xx-at[0])+n*(yy-at[1])).astype(int); Y=np.round(org[1]-n*(xx-at[0])+c*(yy-at[1])).astype(int)
    g=(X>=0)&(X<AW)&(Y>=0)&(Y<AH); q=s[Y.clip(0,AH-1),X.clip(0,AW-1)]; g&=(q!=(255,0,255)).any(-1); img[g]=q[g]
def fundo(cols,y0=0,y1=480,luz=None):
    img=grad(cols,y0,y1); luz and light(img,*luz); return img
def oval(img,cx,cy,rx,ry,c): b=caixa(cx,cy,rx+1,ry+1); I=img[b]; I[((xx[b]-cx)/rx)**2+((yy[b]-cy)/ry)**2<1]=hx(c)
def sombra(img,cx,cy,rx,ry=5,k=.45): b=caixa(cx,cy,rx+1,ry+1); I=img[b]; g=((xx[b]-cx)/rx)**2+((yy[b]-cy)/ry)**2<1; I[g]=(I[g]*(1-k)).astype(np.uint8)
def poli(img,P,c,b=I_):
    """poligono convexo ou nao, com contorno"""
    from PIL import Image,ImageDraw; q=Image.new('L',(AW,AH)); d=ImageDraw.Draw(q); d.polygon([(int(x),int(y)) for x,y in P],fill=1,outline=2 if b is not None else 1); q=np.asarray(q); img[q==1]=hx(c) if isinstance(c,str) else c
    if b is not None: img[q==2]=b
def estilhaco(img,x,y,t,n,s,cols,v=90,g=260,chao=None,tam=5):
    """pedacos voando a partir de (x,y), t segundos depois da batida"""
    if t<0: return
    r=noise(s)
    for i in range(n):
        a=r.uniform(-3.1,-.05); k=r.uniform(.3,1)*v; X=x+cos(a)*k*t; Y=y+sin(a)*k*t+g*t*t/2; w=int(r.uniform(2,tam)); 
        if chao and Y>chao: tq=(-sin(a)*k+((sin(a)*k)**2+2*g*(chao-y))**.5)/g if (sin(a)*k)**2+2*g*(chao-y)>0 else 0; X=x+cos(a)*k*tq; Y=chao-int(r.uniform(0,3))
        rect(img,X-1,Y-1,w+2,w+2,I_); rect(img,X,Y,w,w,hx(cols[i%len(cols)])); rect(img,X,Y,w,1,hx('#ffffff')) if i%3==0 else 0
def fagulhas(img,x,y,u,n=16,s=3,dir=-2.4,ab=.7,v=80,cols=('#fff8e7','#ffe28a','#ffb040','#ff7a3a')):
    for i in range(n):
        r=noise(s*50+i); a=(u*r.uniform(1.6,3)+r.random())%1; q=dir+r.uniform(-ab,ab); k=r.uniform(.4,1)*v; rect(img,x+cos(q)*k*a,y+sin(q)*k*a+50*a*a,2 if a<.6 else 1,2 if a<.4 else 1,hx(cols[min(3,int(a*4))]))
def textura(img,x,y,w,h,cols,s=0,g=4):
    """superficie com manchas de g pontos: pedra, terra, concreto"""
    x,y,w,h=map(int,(x,y,w,h)); r=noise(s); q=r.integers(0,len(cols),((h+g-1)//g,(w+g-1)//g)).repeat(g,0).repeat(g,1)[:h,:w]; C_=np.array([hx(c) for c in cols]); y0,x0=max(0,y),max(0,x); y1,x1=min(AH,y+h),min(AW,x+w)
    if y1>y0 and x1>x0: img[y0:y1,x0:x1]=C_[q[y0-y:y1-y,x0-x:x1-x]]
PED=('#5a616e','#6f7885','#657080','#7c8694'); TER_=('#6a4030','#7a4a34','#5c3626','#8a5a3a')
def bloco(img,x,y,s=30,tipo='pedra',sd=0):
    """bloco quadrado com textura e quina iluminada; tipo diamante tem pedras azuis dentro"""
    x,y=int(x),int(y); textura(img,x,y,s,s,TER_ if tipo in('terra','grama') else PED,int(sd)+7,3); rect(img,x,y,s,1,hx('#a8b2be' if tipo!='terra' else '#a87450')); rect(img,x,y,1,s,hx('#98a2ae' if tipo!='terra' else '#966040')); rect(img,x,y+s-1,s,1,hx('#2c303a')); rect(img,x+s-1,y,1,s,hx('#3a3f4a'))
    if tipo=='grama': rect(img,x,y,s,7,hx('#4fae5a')); rect(img,x,y,s,2,hx('#a0e080')); r=noise(sd+1); [rect(img,x+j,y+7,2,int(r.integers(1,5)),hx('#3f9a5a')) for j in range(0,s-1,3)]
    if tipo=='diamante':
        for a,b in((.2,.2),(.6,.14),(.4,.48),(.14,.66),(.68,.6)): X,Y=x+a*s,y+b*s; k=s//5; rect(img,X-1,Y-1,k+2,k+2,hx('#2f4a6a')); rect(img,X,Y,k,k,hx('#48d8e8')); rect(img,X,Y,k,2,hx('#d8fbff')); rect(img,X,Y+k-2,k,2,hx('#2a9ab8'))
GEM=('#1a7a9a','#2a9ab8','#48c8e0','#8aecf8','#d8fbff')
def gema(img,x,y,R,u=0.,luz=True):
    """diamante lapidado visto de lado: facetas trocam de brilho"""
    if luz: light(img,x,y,int(R*1.9),'#8aecf8',.45)
    t=[(-1,-.28),(-.56,-.72),(0,-.72),(.56,-.72),(1,-.28)]; p=lambda a:(x+a[0]*R,y+a[1]*R); m=[(-1,-.28),(-.42,-.28),(.42,-.28),(1,-.28)]; b=(0,.95); F=[[t[0],t[1],m[1]],[t[1],t[2],m[1]],[t[2],m[1],m[2]],[t[2],t[3],m[2]],[t[3],t[4],m[2]],[m[0],m[1],b],[m[1],m[2],b],[m[2],m[3],b]]
    poli(img,[p(a) for a in(t[0],t[1],t[3],t[4],b)],'#2a9ab8')
    for i,f in enumerate(F): poli(img,[p(a) for a in f],GEM[(int(2.2+2.2*sin(i*2.1+u*2.2)))%5],hx('#1a7a9a'))
    k=(u*.5)%1; 
    if k<.5: X,Y=p((-.6+k*2.2,-.5)); q=int(9*sin(k*6.28)); rect(img,X-q,Y,2*q+1,1,hx('#ffffff')); rect(img,X,Y-q,1,2*q+1,hx('#ffffff')); rect(img,X-1,Y-1,3,3,hx('#ffffff'))
def picareta(img,x,y,ang,z=1.,cols=GEM,cabo=74):
    """x,y = mao (ponta de baixo do cabo); ang 0 = em pe"""
    def f(s):
        rect(s,132,300-cabo,8,cabo,I_); rect(s,134,301-cabo,4,cabo-2,hx('#96622e')); rect(s,134,301-cabo,1,cabo-2,hx('#d89a5a')); [rect(s,134,300-j,4,1,hx('#6a4030')) for j in range(4,30,5)]
        for i in range(-40,41):
            t=i/40; Y=300-cabo-3+17*t*t; h=max(3,15*(1-abs(t)**1.7)); rect(s,136+i,Y-h/2-2,1,h+4,I_)
        for i in range(-39,40):
            t=i/40; Y=300-cabo-3+17*t*t; h=max(2,14*(1-abs(t)**1.7)); rect(s,136+i,Y-h/2,1,h,hx(cols[2])); rect(s,136+i,Y-h/2,1,max(1,h*.3),hx(cols[4 if (i//5)%3 else 3])); rect(s,136+i,Y+h/2-h*.28,1,max(1,h*.28),hx(cols[0 if (i//4)%2 else 1]))
        rect(s,130,300-cabo-10,12,14,I_); rect(s,132,300-cabo-8,8,10,hx('#5a616e')); rect(s,132,300-cabo-8,8,2,hx('#c2cad2'))
    gira(img,f,ang,(x,y),(136,300),z)
def rachado(img,x,y,s,k,sd=1):
    r=noise(sd); n=int(k*7)
    for i in range(n):
        a=i*2.4; X,Y=x,y
        for j in range(4): q=a+r.uniform(-.7,.7); X2,Y2=X+cos(q)*s/6,Y+sin(q)*s/6; line(img,X,Y,X2,Y2,I_,1); X,Y=X2,Y2
def martelo_(img,x,y,ang,z=1.):
    def f(s): rect(s,131,220,9,82,I_); rect(s,133,222,5,78,hx('#96622e')); rect(s,133,222,1,78,hx('#d89a5a')); rect(s,108,200,56,28,I_); rect(s,110,202,52,24,hx('#6f7885')); rect(s,110,202,52,5,hx('#c2cad2')); rect(s,110,220,52,6,hx('#3a3f4a')); rect(s,116,202,3,24,hx('#4a515e')); rect(s,153,202,3,24,hx('#4a515e'))
    gira(img,f,ang,(x,y),(136,300),z)
