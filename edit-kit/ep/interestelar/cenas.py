from cenas_doc import *
import rig
from poses import KEY
def estrelas(img,u,y1=480,s=3,v=2):
    r=noise(s)
    for i in range(140):
        x,y=int((r.uniform(0,AW)-u*v*(1+i%3))%AW),int(r.uniform(0,y1)); 
        if (i+int(u*5))%11: img[y,x]=hx(('#fff8e7','#5f86b8','#ffb040')[i%3])
def disco(img,cx,cy,R,u):
    """buraco negro com disco de luz: anel por cima e por baixo, faixa na frente"""
    light(img,cx,cy,int(R*3),'#ff8a30',.5); dx,dy=xx-cx,yy-cy; r=np.hypot(dx,dy); an=np.arctan2(dy,dx); C_=[H(c) for c in('#6a2a1a','#c8502a','#ffb040','#fff0c0')]
    k=(r>R)&(r<R*1.45); v=1-(r-R)/(R*.45)+.22*np.sin(an*5-u*5+r*.4)+BAY*.25; q=np.clip((v*3.4).astype(int),0,3); m=k&(v>.12); img[m]=np.array(C_)[q][m]
    img[r<=R]=hx('#05040a'); e=np.hypot(dx,dy/.17); f=(e>R*1.05)&(e<R*2.7); w=1-(e-R*1.05)/(R*1.65)+.2*np.sin(np.arctan2(dy/.17,dx)*7-u*6+e*.22)-.18*(dx/R/2.7)+BAY*.2; q=np.clip((w*3.8).astype(int),0,3); m=f&(w>.1)&((dy>-R*.05)|(r>R)); img[m]=np.array(C_)[q][m]
    a=(r>R*1.02)&(r<R*1.02+2); img[a&(dy<0)]=hx('#fff8e7')
def mar(img,u,y0,v=30):
    r=noise(7); g=yy>=y0; img[g]=np.array([hx(c) for c in('#1c3a52','#26506a','#1c3a52','#142a40')])[np.clip(((yy-y0)/26+BAY*.8).astype(int),0,3)][g]
    for i in range(150):
        y=int(y0+r.random()**1.4*(478-y0)); w=int(3+(y-y0)*.12+r.uniform(0,8)); x=int((r.uniform(0,AW+40)-u*v*(.4+(y-y0)/90))%(AW+40))-20; rect(img,x,y,w,1+(y-y0>70),hx(('#5a9ab8','#8ac8d8','#38708a')[i%3]))
def ceu(u): img=grad(['#2a3a52','#4a6278','#7a98a4','#b8c8c0'],0,300).copy(); return img
def astro(img,x,g,u,pose,s=1.25):
    remo(img,pose,x,g,s)
    for i in range(7): a=(u*2+i/7)%1; rect(img,int(x-14-a*26+i*2),int(g-2-math.sin(a*3.1)*(9+i*2)),2,2,hx('#c8f0ff'))
@cena('#ffb040',(135,250,116))
def planeta(u):
    img=grad(['#07060f','#0c1024','#1a1a3a'],0,480).copy(); estrelas(img,u); disco(img,196,186,22,u); cx,cy,R=112,300,78; d=np.hypot(xx-cx,yy-cy); light(img,cx,cy,120,'#58b8ff',.4); la=np.clip(((yy-cy+R)*.95).astype(int),0,159); lo=((np.arcsin(np.clip((xx-cx)/np.sqrt(np.maximum(1,R*R-(yy-cy)**2)),-1,1))*110+u*16).astype(int))%540
    n=TER[la,lo]; col=np.where((n>.62)[...,None],H('#c8e8e8'),np.where((n>.5)[...,None],H('#4a9ab8'),np.where((n>.38)[...,None],H('#2a6a90'),H('#1c4a70')))); sh=np.floor(np.clip(.35+(xx-cx)/150-(yy-cy)/210+.35+BAY*.2,.22,1.1)*5)/5; m=d<R; img[m]=np.clip(col*sh[...,None],0,255)[m].astype(np.uint8); img[(d>=R-1)&(d<R+1)]=hx('#8ac8ff')
    a=u*.8; x,y=cx+cos(a)*104,cy+sin(a)*30
    if sin(a)>-.1 or abs(x-cx)>R:
        x,y=int(x),int(y); rect(img,x-9,y-3,18,7,hx('#160c1c')); rect(img,x-8,y-2,16,5,hx('#e8e4f0')); rect(img,x-3,y-5,6,11,hx('#98a2ae')); rect(img,x-11,y-1,3,3,hx('#ffb040') if int(u*12)%2 else hx('#ff6a5a')); rect(img,x+3,y-1,3,2,hx('#58b8ff'))
    return img
@cena('#58b8ff',(150,262,116))
def onda(u):
    img=ceu(u); r=noise(4)
    for i in range(16): x=int((r.uniform(0,340)+u*8)%340)-40; y=int(r.uniform(40,170)); rect(img,x,y,int(r.uniform(20,60)),4,hx('#8aa4ae')); rect(img,x+6,y-3,int(r.uniform(12,34)),3,hx('#b8c8c0'))
    f=u*14; top=np.array([150+16*math.sin((x+f)*.035)+7*math.sin((x-f*2)*.09)+max(0,x-110)*.42-(18-f*.6 if f<30 else 0) for x in range(AW)]); g=(yy>=top[None])&(yy<300); d=yy-top[None]; v=np.clip((d/30+np.sin(xx*.16+d*.05+u*3)*.5+BAY*.9).astype(int),0,4); img[g]=np.array([hx(c) for c in('#e8f4f0','#8ac8d8','#4a8aa8','#2a6484','#1c4a68')])[v][g]
    for i in range(70): x=int((r.uniform(0,AW)+u*40)%AW); a=(u*.9+r.random())%1; rect(img,x,int(top[x]-3+a*r.uniform(10,110)),2+i%3,1+i%2,hx('#e8f4f0'))
    for i in range(34): a=(u*1.3+r.random())%1; x=int(r.uniform(0,AW)); rect(img,x,int(top[x]-a*22),2,2,hx('#ffffff'))
    mar(img,u,298,90); k=(u*2.6)%1; A,B_=KEY['PASSO'],dict(KEY['PASSO']); B_=dict(B_,legL=A['legR'],legR=A['legL'],armL=A['armR'],armR=A['armL'],footL=.35,footR=-.25); astro(img,176,332-int(5*abs(sin(u*8.2))),u,A if k<.5 else B_,1.25); return img
def sat(s,x,y,u):
    rect(s,x-9,y-11,18,22,I_); rect(s,x-8,y-10,16,20,hx('#c8963a')); rect(s,x-8,y-10,5,20,hx('#ffe28a')); rect(s,x-4,y-4,8,8,I_); disc(s,x,y,3,hx('#fff8e7')); rect(s,x-3,y+11,6,5,hx('#98a2ae')); rect(s,x-6,y+15,12,2,hx('#e8e4f0'))
    for d in(-1,1):
        rect(s,x+d*12-3,y-1,6,2,hx('#98a2ae'))
        for j in range(3): X=x+d*(20+j*11)-5; rect(s,X,y-8,10,16,I_); rect(s,X+1,y-7,8,14,hx('#2f6fb0')); rect(s,X+1,y-7,8,2,hx('#8ac8ff')); rect(s,X+4,y-7,1,14,I_)
@cena('#58e070',(135,236,116))
def gps(u):
    img=grad(['#05070f','#0c1024','#141a34'],0,480).copy(); estrelas(img,u,s=8); cx,cy,R=135,640,330; d=np.hypot(xx-cx,yy-cy); la=np.clip(((R-d)*.8).astype(int),0,159); lo=((np.arctan2(xx-cx,cy-yy)*230+u*9).astype(int))%540; t=TER[la,lo]; col=np.where((t>.56)[...,None],H('#3f9a5a'),H('#2f6fb0')); col=np.where((NUV[la,(lo+int(u*4))%540]+BAY*.05>.7)[...,None],H('#e8e4f0'),col); sh=np.floor(np.clip(.6+(xx-60)/300+BAY*.2,.4,1.05)*5)/5; m=d<R; img[m]=np.clip(col*sh[...,None],0,255)[m].astype(np.uint8); img[(d>=R)&(d<R+2)]=hx('#c8f0ff'); light(img,135,320,150,'#58b8ff',.2)
    X,Y=int(135+5*sin(u*1.1)),int(212+5*sin(u*1.6)); q=(u*1.4)%1
    for j in range(4):
        w=(q+j)/4; y=Y+36+w*84; h=8+w*46; n=int(h)
        for a in range(-n,n+1,2): yy_=int(y+10-((a/h)**2)*10); 0<=X+a<AW and rect(img,X+a,yy_,2,2,hx('#58e070' if w<.6 else '#3f9a5a'))
    cola(img,lambda s:sat(s,135,200,u),2,(X,Y),(135,200)); return img
@cena('#ffe28a',(135,250,114))
def mapa(u):
    img=grad(['#1a1230','#24183a'],0,480).copy(); rect(img,48,152,174,236,I_); rect(img,51,155,168,230,hx('#3a4460')); rect(img,57,166,156,206,hx('#26384a')); o=int(u*10); r=noise(12)
    for i in range(-1,6):
        for j in range(-1,8): X,Y=57+i*34-o%34,166+j*32; a=noise(abs(i+o//34)*31+j*7+99); c=hx(('#34506a','#3a5a50','#4a4a6a','#34506a')[int(a.integers(0,4))]); x0,x1=max(57,X+4),min(213,X+32); y0,y1=max(166,Y+4),min(372,Y+30); x1>x0 and y1>y0 and rect(img,x0,y0,x1-x0,y1-y0,c)
    k=ease(cl((u-2)/.35)) if u>=2 else 0; ax,ay=100,296; bx,by=int(lerp(ax,176,k)),int(lerp(ay,212,k))
    for i in range(18): q=i/17; (q<=k and i%2==0) and rect(img,lerp(ax,176,q),lerp(ay,212,q),4,4,hx('#ff6a5a'))
    disc(img,ax,ay,9+int(u*12)%4,hx('#58b8ff')); disc(img,ax,ay,6,hx('#fff8e7')); b=int(3*abs(sin(u*5))); disc(img,bx,by-20-b,13,I_); disc(img,bx,by-20-b,11,hx('#ff6a5a')); disc(img,bx,by-20-b,4,hx('#fff8e7'))
    for j in range(12): rect(img,bx-5+j//2,by-11-b+j,11-j//2*2,1,hx('#ff6a5a'))
    txt(img,'VOCÊ',ax+4,ay+14,'#c8f0ff',2); u>2.3 and txt(img,'MAPA',bx,by-54-b,'#ff9a8a',2); return img
@cena('#c77dff',(135,244,116))
def malha(u):
    img=ceu_roxo(u); p=ease(cl(u/1.2)); _grade(img,[(92,268,30+34*p)],u); light(img,92,268,80,'#58b8ff',.4); d=np.hypot(xx-92,yy-268); m=d<34; la=np.clip(((yy-234)*2.2).astype(int),0,159); t=TER[la,((xx-92)*3+int(u*30))%540]; sh=np.floor(np.clip(.8-(xx-92)/90+BAY*.2,.35,1.1)*5)/5; img[m]=np.clip(np.where((t>.55)[...,None],H('#3f9a5a'),H('#2f6fb0'))*sh[...,None],0,255)[m].astype(np.uint8)
    relogio(img,92,196,24,u*1.1,'#c8303a',''); relogio(img,192,206,24,u*4.2,'#2f8a4a',''); txt(img,'LENTO',142,262,'#ff9a8a',2); txt(img,'RÁPIDO',192,238,'#58e070',2); return img
def painel_lab(u):
    img=grad(['#1c2230','#26304a','#1c2230'],0,480).copy()
    for x in range(0,AW,30): rect(img,x,0,1,400,hx('#141a34'))
    for i in range(24): r=noise(i); x,y=int(r.uniform(4,262)),int(r.uniform(70,390)); rect(img,x,y,3,2,hx(('#58e070','#ffb040','#58b8ff')[i%3]) if (int(u*6)+i*5)%4 else hx('#141a34'))
    rect(img,0,392,AW,88,hx('#141826')); rect(img,0,392,AW,3,hx('#5f86b8')); return img
def atomico(img,x,y,u,v,c):
    rect(img,x-47,y-27,94,54,I_); rect(img,x-45,y-25,90,50,hx('#98a2ae')); rect(img,x-45,y-25,90,5,hx('#e8e4f0')); rect(img,x-38,y-14,50,28,I_); ep.draw_text(img,f'{int(u*v*10)%1000:03d}',x-32,y-7,hx(c),2)
    for j in range(3): disc(img,x+24+j*8,y-6,2,hx(c) if (int(u*v*3)+j)%3==0 else hx('#3a4460'))
    a=u*v*2; rect(img,x+20,y+4,18,8,I_); rect(img,x+21+int(7+7*sin(a)),y+5,3,6,hx('#c8f0ff'))
@cena('#ffe28a',(130,262,116))
def prateleira(u):
    img=painel_lab(u); h=int(92*ease(cl(u/.8))); y1=306; light(img,120,y1-h,80,'#58e070',.3); light(img,120,y1,80,'#ff6a5a',.25)
    for y in(y1+28,y1-h+28): rect(img,58,y,126,6,I_); rect(img,58,y,126,2,hx('#c2cad2'))
    for x in(64,174): rect(img,x,y1-h+30,4,h+66,hx('#5a616e'))
    atomico(img,120,y1,u,2.,'#ff6a5a'); atomico(img,120,y1-h,u,2.6 if u>.8 else 2.,'#58e070'); x=202; rect(img,x,y1-h,3,h,hx('#ffe28a')); [rect(img,x-5,y,13,3,hx('#ffe28a')) for y in(y1-h,y1)]; return img
@cena('#ffe28a',(135,250,114))
def cabeca(u):
    img=painel_lab(u); light(img,108,196,70,'#58e070',.45); light(img,108,326,70,'#ff6a5a',.35); remo(img,breathe(IDLE,q12(u)),108,332,1.36)
    relogio(img,198,208,28,u*4.6,'#2f8a4a',''); relogio(img,198,296,28,u*3.2,'#c8303a',''); 
    for x in range(134,166,6): rect(img,x,208,3,2,hx('#58e070')); rect(img,x,306,3,2,hx('#ff6a5a'))
    return img
@cena('#ffb040',(135,232,114))
def dois_relogios(u):
    img=grad(['#07060f','#0c1024','#1a1a3a'],0,480).copy(); estrelas(img,u); disco(img,192,304,17,u); d=np.hypot(xx-78,yy-304); m=d<28; t=TER[np.clip(((yy-276)*2.6).astype(int),0,159),((xx-70)*3+int(u*30))%540]; sh=np.floor(np.clip(.8-(xx-70)/90+BAY*.2,.35,1.1)*5)/5; light(img,78,304,60,'#58b8ff',.4); img[m]=np.clip(np.where((t>.55)[...,None],H('#3f9a5a'),H('#2f6fb0'))*sh[...,None],0,255)[m].astype(np.uint8)
    relogio(img,78,210,42,u*9,'#2f8a4a','TERRA'); relogio(img,192,210,42,.6+u*.03,'#c8303a','LÁ'); return img
@cena('#ffb040',(135,250,114))
def buraco_negro(u):
    img=grad(['#07060f','#0c0a1c','#1a1230'],0,480).copy(); r=noise(5)
    for i in range(170):
        a,q=r.uniform(0,6.28)+u*.12,(r.random()**.6)*260; d=q+900/(q+18); x,y=int(135+cos(a)*d),int(250+sin(a)*d); 0<=x<AW and 0<=y<AH and img.__setitem__((y,x),hx(('#fff8e7','#ffb040','#5f86b8')[i%3]))
    disco(img,135,250,44,u*1.2); return img
@cena('#ff6a5a',(135,244,114))
def boletos(u):
    img=rua(u,0.); img[:]=(img*.6).astype(np.uint8); chao(img,u); r=noise(6)
    def bol(x,y,s=1,c='#c8303a'):
        rect(img,x,y,62*s,34*s,I_); rect(img,x+1,y+1,62*s-2,34*s-2,hx('#fff8e7')); rect(img,x+1,y+1,62*s-2,7*s,hx(c)); [rect(img,x+4+k*3,y+22*s,1+(k*7)%3,9*s,I_) for k in range(int(17*s))]; rect(img,x+4,y+12*s,30*s,2,hx('#98a2ae')); rect(img,x+4,y+16*s,20*s,2,hx('#98a2ae'))
    n=int(cl(u/1.5)*26)
    for i in range(26):
        X,Y=int(118+(i%2)*62+r.integers(-8,8)),int(352-(i//2)*13); a=cl((u*17-i)/3)
        if a>0: bol(X,int(lerp(-40,Y,a*a)),1,('#c8303a','#c8503a')[i%2])
    remo(img,dict(breathe(IDLE,q12(u)),head=(-.25,.35,0)),62,386,1.7); return img
