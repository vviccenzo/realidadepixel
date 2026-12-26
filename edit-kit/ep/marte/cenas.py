from cenas_doc import *
BT=('#8a5a34','#b87a44','#d89a5a','#f0c080'); _BT=np.array([hx(c) for c in BT])
def batata(img,x,y,r,s=0,q=.72):
    c=caixa(x,y,r*1.4+3,r+4); X,Y,I=xx[c],yy[c],img[c]; d=np.hypot(X-x,(Y-y)/q+(X-x)*.18*(1 if s%2 else -1)); m=d<r; o=(d<r+1.6)&~m; I[o]=hx('#2a1810'); v=np.clip((((x-X)*.5+(y-Y)*1.)/r*1.5+1.9+BAY[c]*.8).astype(int),0,3); I[m]=_BT[v[m]]; n=noise(s+3)
    for _ in range(max(2,int(r/3))): a,b=n.uniform(0,6.28),n.uniform(.1,.7)*r; rect(img,x+cos(a)*b,y+sin(a)*b*q,2,1,hx('#6a4024'))
def pe(img,x,g,h,u,s=0,cor=('#2f7a44','#4fae5a','#a0e080'),cai=0.):
    """pe de batata: caule, folhas em pares e flor"""
    n=max(1,int(h/11)); w=sin(u*1.7+s)*2+cai*h*.5
    for j in range(n+1):
        q=j/max(1,n); X=x+w*q*q; Y=g-h*q*(1-cai*.35); j and rect(img,X-1,Y,3,h/n+1,hx(cor[0]))
        if j:
            for d in(-1,1):
                L=7+5*sin(q*3.1)
                for k in range(int(L)): t=k/L; H_=int(2+5*sin(t*3.1)); yy_=Y-k*.35*(1-2*cai)+2; rect(img,X+d*(k+2),yy_-H_//2,1,H_,hx(cor[1])); rect(img,X+d*(k+2),yy_-H_//2,1,1,hx(cor[2]))
    if h>34 and cai<.1: disc(img,int(x+w),int(g-h-3),4,hx('#fff8e7')); disc(img,int(x+w),int(g-h-3),1,hx('#ffb040'))
def chao_m(img,y0,u=0,cols=('#c8683a','#a04c2e','#7a3626','#54241e'),s=5):
    r=noise(s); g=yy>=y0; img[g]=np.array([hx(c) for c in cols])[np.clip(((yy-y0)/44+BAY*.9).astype(int),0,3)][g]
    for i in range(130): y=int(y0+3+r.random()**1.3*(474-y0)); w=int(2+(y-y0)*.07+r.uniform(0,5)); x=int(r.uniform(-6,AW)); rect(img,x,y,w,2+w//5,hx(cols[3])); rect(img,x,y,w,1,hx(cols[0]))
def ceu_m(u,sol=(206,170)):
    img=grad(['#3a2234','#6a3a3a','#a86a4a','#d8a070','#e8c090'],0,300).copy(); light(img,*sol,60,'#c8e8ff',.6); disc(img,*sol,9,hx('#fff8e7')); r=noise(2)
    for lay,(b,a,c,t) in enumerate(((268,34,'#8a5040',.018),(288,24,'#6a3830',.03))):
        for x in range(AW): h=int(b-a*abs(sin(x*t+lay*2)+.4*sin(x*t*2.7))//5*5); img[h:300,x]=hx(c); img[h,x]=hx('#d89068')
    return img
def poeira(img,u,n=40,v=26):
    r=noise(11)
    for i in range(n): x=int((r.uniform(0,AW)+u*v*(1+i%3))%AW); y=int(r.uniform(200,460)+5*sin(u*2+i)); rect(img,x,y,2+i%3,1,hx('#f0c090'))
def domo(img,cx,g,R,u):
    d=np.hypot(xx-cx,(yy-g)*1.05); m=(d<R)&(yy<=g); light(img,cx,g-20,int(R*1.5),'#a0ffb0',.4); img[m]=(img[m]*.45+np.array(hx('#2a5a4a'))*.55).astype(np.uint8)
    for k in range(-3,4): h=26+(k*7)%9; pe(img,cx+k*R*.24,g-3,h*R/80,u,k)
    e=(np.abs(d-R)<2)&(yy<=g); img[e]=hx('#e8e4f0')
    for a in(.55,1.05,1.57,2.09,2.6): line(img,cx+cos(a)*R,g-sin(a)*R/1.05,cx+cos(a)*R*.3,g-sin(a)*R*.98/1.05 if a==1.57 else g,hx('#98a2ae'),1)
    for k in range(12): a=2.1+k*.05; rect(img,cx+cos(a)*R*.86,g-sin(a)*R*.82,3,3,hx('#fff8e7'))
    rect(img,cx-R-3,g-4,2*R+6,8,I_); rect(img,cx-R-2,g-3,2*R+4,5,hx('#98a2ae')); rect(img,cx+R-6,g-26,26,28,I_); rect(img,cx+R-4,g-24,22,25,hx('#c2cad2')); rect(img,cx+R+2,g-18,10,19,hx('#3a4460')); rect(img,cx+R+2,g-21,3,2,hx('#ff6a5a') if int(u*4)%2 else hx('#58e070'))
@cena('#ffb040',(130,262,114),'marte sozinho graus negativos viver estufa',domo=(112,290,165))
def marte(u):
    img=ceu_m(u); chao_m(img,300); domo(img,112,322,66,u); poeira(img,u); x=214; rect(img,x,250,2,74,hx('#e8e4f0')); k=int(u*8)%2; rect(img,x-9,246+k,20,5,hx('#98a2ae')); rect(img,x-9,246+k,20,1,hx('#fff8e7')); light(img,x,244,12,'#ff6a5a',.8 if int(u*2)%2 else .2); return img
def estufa(u):
    img=grad(['#142a24','#1c4034','#2a5a44'],0,480).copy(); w=ceu_m(u,(60,150)); g=(yy>96)&(yy<250); img[g]=(w[g]*.6+np.array(hx('#2a5a4a'))*.3).astype(np.uint8)
    for x in range(-10,AW,46): rect(img,x,60,4,240,hx('#98a2ae')); rect(img,x,60,1,240,hx('#e8e4f0'))
    for y in(96,170,250): rect(img,0,y,AW,4,hx('#98a2ae')); rect(img,0,y,AW,1,hx('#e8e4f0'))
    for x in(60,150,240): rect(img,x-26,84,52,8,I_); rect(img,x-24,86,48,5,hx('#ffb0ff')); light(img,x,120,70,'#ff8aff',.28)
    chao_m(img,322,cols=('#8a4a30','#6a3626','#4e281e','#381c18')); r=noise(1)
    for i in range(24): a=(u*.25+r.random())%1; rect(img,int(r.uniform(0,AW)),int(120+a*200),1,2,hx('#c8f0ff'))
    return img
@cena('#58e070',(135,256,114),'planta batata estufa viver',batata=(80,346,185))
def plantacao(u):
    img=estufa(u); k=ease(cl(u/.6))
    for i in range(6): pe(img,18+i*48,318,(44+i*7%13)*k,u,i)
    remo(img,breathe(IDLE,q12(u)),178,346,1.5)
    for i in range(5): X=20+i*30; pe(img,X,352,(40+i*5%11)*k,u,i+7); batata(img,X+4,360,8,i)
    return img
@cena('#58e070',(135,252,116),'plantaram nasceu imitacao salgada batata morreu aguentaram deram')
def brota(u):
    ruim=u>=8.9; img=grad(['#26304a','#3a4460','#26304a'],0,480).copy()
    for i in range(18): r=noise(i+4); disc(img,int(r.uniform(0,AW)),int(90+r.uniform(0,150)),int(3+r.uniform(0,9)),hx(('#34506a','#3a4a6a','#4a4a6a')[i%3]))
    light(img,135,200,110,'#ffe28a',.35); v=min(u,8.9)%8.9; k=1. if ruim else ease(cl(v/1.4)); cai=ease(cl((u-9)/.9)) if ruim else 0.
    x0,x1,y0,y1=62,208,262,352; rect(img,x0-3,y0-3,x1-x0+6,y1-y0+6,I_); g=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1); c=np.array([hx(q) for q in('#a86a44','#8a4a30','#6a3626')]); img[g]=c[np.clip(((yy-y0)/32+BAY*.8).astype(int),0,2)][g]; r=noise(9)
    for i in range(60): rect(img,int(r.uniform(x0,x1-4)),int(r.uniform(y0+3,y1-3)),3,2,hx('#54241e' if i%3 else ('#fff8e7' if ruim else '#c8683a')))
    if ruim:
        for i in range(44): rect(img,int(r.uniform(x0,x1-3)),int(y0+r.uniform(0,26)),3,3,hx('#fff8e7'))
    pe(img,135,y0,18+58*k-cai*22,u,1,('#6a5a34','#8a7a44','#b8a060') if ruim else ('#2f7a44','#4fae5a','#a0e080'),cai)
    for j,(a,b) in enumerate(((-34,34),(30,40),(-4,58))):
        q=0 if ruim else ease(cl((v-1.2-j*.35)/.6)); line(img,135,y0+4,135+a,y0+b,hx('#e0c090'),1); q>.1 and batata(img,135+a,y0+b,int(13*q)+2,j)
    img[y0:y1,x0:x0+3]=hx('#8ac8ff'); img[y0:y1,x1-3:x1]=hx('#8ac8ff'); rect(img,0,356,AW,124,hx('#141a34')); rect(img,0,356,AW,3,hx('#5f86b8')); return img
@cena('#ffb040',(135,256,114),'peru cientistas terra deserto')
def deserto(u):
    img=grad(['#2a6a9a','#58a0c8','#a8d0d8','#f0e0b0'],0,300).copy(); disc(img,60,170,14,hx('#fff8e7')); light(img,60,170,70,'#ffe28a',.5); r=noise(3)
    for i in range(5): x=int((r.uniform(0,340)+u*5)%340)-40; y=int(r.uniform(120,200)); rect(img,x,y,46,5,hx('#e8e4f0')); rect(img,x+9,y-4,24,5,hx('#fff8e7'))
    for x in range(AW): h=int(262-(26*abs(sin(x*.017+1))+12*abs(sin(x*.041)))//4*4); img[h:300,x]=hx('#b87a50'); img[h,x]=hx('#f0c090')
    chao_m(img,298,cols=('#e0b070','#c08a50','#9a683c','#6a4430'),s=8); remo(img,breathe(IDLE,q12(u)),76,338,1.4); a=(u*.8)%1; x,y=176,338
    rect(img,x-30,y-34,60,36,I_); rect(img,x-28,y-32,56,32,hx('#c2cad2')); rect(img,x-28,y-32,56,6,hx('#e8e4f0')); k=int(26*cl(u/3)); rect(img,x-24,y-4-k*.8,48,k*.8,hx('#a04c2e'))
    for i in range(18): t=(u*1.5+i/18)%1; rect(img,x-6+(i*5)%13,y-94+t*66,3,3,hx('#c8683a'))
    sx=int(4*sin(u*3)); rect(img,x-10+sx,y-104,24,9,I_); rect(img,x-8+sx,y-102,20,6,hx('#98a2ae')); rect(img,x+12+sx,y-101,34,3,hx('#96622e')); return img
@cena('#58b8ff',(135,250,114),'ar nosso')
def ar(u):
    img=grad(['#0c1024','#141a34'],0,480).copy(); r=noise(5)
    for cx,n,c,t in((74,90,'#58b8ff','TERRA'),(196,2,'#ff8a5a','MARTE')):
        rect(img,cx-46,178,92,98,I_); rect(img,cx-44,180,88,94,hx('#26304a')); light(img,cx,240,60,c,.35 if n>9 else .12)
        for i in range(n): X=cx-40+(r.uniform(0,80)+u*(18+i%5*7)*(-1)**i)%80; Y=184+(r.uniform(0,86)+u*(13+i%7*6))%86; rect(img,int(X),int(Y),4,4,hx(c)); rect(img,int(X),int(Y),2,1,hx('#fff8e7'))
        for j in(178,272): rect(img,cx-50,j,100,5,hx('#98a2ae')); rect(img,cx-50,j,100,1,hx('#fff8e7'))
        txt(img,t,cx,286,c,2)
    return img
@cena('#58b8ff',(135,256,118),'planta congela rua')
def congela(u):
    img=ceu_m(u); img[:]=(img*.6+np.array(hx('#26385a'))*.4).astype(np.uint8); chao_m(img,300,cols=('#8a6a7a','#6a4a5a','#4a3446','#2c2234')); k=ease(cl(u/.9)); a=('#2f7a44','#4fae5a','#a0e080') if k<.35 else('#5f86b8','#8ac8ff','#fff8e7'); pe(img,135,330,96,u*(1-k),2,a,k*.25)
    for i in range(int(34*k)): r=noise(i); x,y=int(r.uniform(92,178)),int(r.uniform(222,334)); [rect(img,x+dx,y+dy,1,1,hx('#fff8e7')) for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,2),(-2,2),(2,-2),(-2,-2))]
    for i in range(50): r=noise(i+60); x=int((r.uniform(0,AW)-u*50)%AW); y=int((r.uniform(0,480)+u*34)%480); rect(img,x,y,2,2,hx('#c8f0ff'))
    return img
@cena('#c77dff',(135,250,114),'veneno terra sal perclorato')
def veneno(u):
    img=ceu_m(u); chao_m(img,236); r=noise(21); k=ease(cl((u-2.8)/.5)); poeira(img,u,24)
    for i in range(34):
        x,y=int(r.uniform(16,254)),int(r.uniform(262,400)); s=3+i%4; b=.5+.5*sin(u*4+i); light(img,x,y,s*4,'#c77dff',.35*b+.1)
        for j in range(s): rect(img,x-j,y-s+j,2*j+1,1,hx('#f0d0ff')); rect(img,x-j,y+s-j-1,2*j+1,1,hx('#9a50d0'))
    for i in range(16): a=(u*.5+i/16)%1; X=int(30+(i*53)%210+6*sin(u*2+i)); disc(img,X,int(300-a*120),int(5*(1-a))+1,hx('#c77dff' if a<.5 else '#6a3a9a'))
    X,Y=135,int(232-4*abs(sin(u*3)))
    for j in range(52): rect(img,X-j*.62-3,Y-52+j*1.,j*1.24+6,1,I_)
    for j in range(44): rect(img,X-j*.6,Y-46+j,j*1.2,1,hx('#ffe28a'))
    disc(img,X,Y-18,9,I_); disc(img,X-4,Y-18,2,hx('#ffe28a')); disc(img,X+4,Y-18,2,hx('#ffe28a')); rect(img,X-5,Y-10,11,6,I_); [rect(img,X-3+j*3,Y-7,1,3,hx('#ffe28a')) for j in range(3)]; return img
@cena('#58b8ff',(135,250,114),'lavar agua lavando')
def lavar(u):
    img=estufa(u); x0,x1,y0,y1=70,200,214,330; rect(img,x0-4,y0,x1-x0+8,y1-y0+4,I_); g=(xx>=x0)&(xx<x1)&(yy>=y0+2)&(yy<y1); k=cl(u/2.2); w=int(y1-16-70*k)+np.round(2*np.sin(xx*.16+u*6)); img[g]=hx('#26304a'); m=g&(yy>=w); img[m]=np.array([hx(c) for c in('#8ac8ff','#58a0d8','#3a78b8')])[np.clip(((yy-w)/26+BAY*.7).astype(int),0,2)][m]; m=g&(yy>y1-34); img[m]=np.array([hx('#8a4a30'),hx('#6a3626')])[((yy//3+xx//5)%2)][m]; r=noise(2)
    for i in range(24 if u<2.8 else 9): x=int(r.uniform(x0+6,x1-6)); y=int(y1-6-r.uniform(0,30)-(((u*24+i*9)%70) if i%3 and u<3 else 0)); light(img,x,y,9,'#c77dff',.6); rect(img,x-2,y-2,4,4,hx('#c77dff')); rect(img,x-1,y-2,2,1,hx('#fff8e7'))
    img[y0:y1,x0:x0+3]=hx('#c8f0ff'); img[y0:y1,x1-3:x1]=hx('#c8f0ff'); rect(img,122,150,28,14,I_); rect(img,124,152,24,10,hx('#98a2ae')); rect(img,130,162,12,8,hx('#c2cad2'))
    if u<2.6 or u>4.9:
        for i in range(16 if u<4.9 else 2): t=(u*2.2+i/16)%1; rect(img,132+(i*3)%8,170+t*70,3,7,hx('#8ac8ff'))
    return img
def mesa(u):
    img=grad(['#2c1840','#44285e','#4e3046'],0,480).copy()
    for x in range(0,AW,18): rect(img,x,0,1,322,hx('#3a1840'))
    rect(img,34,150,60,70,I_); rect(img,37,153,54,64,hx('#a86a4a')); disc(img,70,176,8,hx('#fff8e7')); rect(img,37,196,54,21,hx('#7a3626')); light(img,150,210,110,'#ffb040',.45)
    rect(img,0,322,AW,158,hx('#6a4030')); rect(img,0,322,AW,4,hx('#96622e')); [rect(img,(i*61)%AW,336+i*11,40,1,hx('#4e2a20')) for i in range(12)]; return img
@cena('#ffb040',(140,262,116),'dias batata comia prato falta viver')
def prato(u):
    img=mesa(u); m=((xx-140)/92)**2+((yy-318)/20)**2; img[m<1.06]=I_; img[m<1]=hx('#e8e4f0'); img[m<.62]=hx('#c2cad2'); n=20; k=int(cl(u/1.6)*n) if u<5.9 else 5; P=[(j,l) for l,c in enumerate((7,6,4,2,1)) for j in range(c)]
    for i,(j,l) in enumerate(P[:k]): c=(7,6,4,2,1)[l]; y=308-l*17; a=cl((u*n/1.6-i)/3) if u<5.9 else 1; batata(img,140+(j-(c-1)/2)*22,int(lerp(150,y,a*a)),12,i)
    for i in range(12): t=(u*.5+i/12)%1; rect(img,int(100+(i*31)%84+4*sin(u*3+i)),int(250-t*70),2,4,hx('#a89ab8'))
    rect(img,30,270,3,52,hx('#c2cad2')); [rect(img,25+q*4,258,2,16,hx('#c2cad2')) for q in range(4)]; return img
@cena('#ffb040',(135,256,114),'ano mil batatas')
def monte(u):
    img=estufa(u); k=ease(cl(u/1.5)); r=noise(4); L=[(r.uniform(-1,1),r.random()) for _ in range(300)]
    for y in range(350-int(136*k),352): w=112-(350-y)*.72; rect(img,150-w,y,2*w,1,hx('#4a2c1c'))
    for i,(a,b) in enumerate(sorted(L,key=lambda p:-p[1])):
        if b<=k: h=b*142; batata(img,int(150+a*(112-h*.72)),int(350-h),10,i)
    remo(img,breathe(IDLE,q12(u)),44,352,1.15); return img
@cena('#ffe28a',(135,256,114),'remo colheu batata')
def colheu(u):
    img=estufa(u); [pe(img,16+i*50,318,44+i*7%13,u,i) for i in range(6)]; k=ease(cl((u-.8)/.4)); y=int(310-66*k); x=196; light(img,x,y,int(50*k)+4,'#ffe28a',.8*k); remo(img,breathe(IDLE,q12(u)),96,346,1.5)
    for i in range(10): a=i*.628+u; k>.5 and rect(img,x+cos(a)*(34+3*sin(u*6)),y+sin(a)*(34+3*sin(u*6)),3,3,hx('#fff8e7'))
    batata(img,x,y,21,3); return img
@cena('#ff6a5a',(135,256,114),'comeu estoque inteiro')
def comeu(u):
    img=mesa(u); m=((xx-186)/58)**2+((yy-322)/12)**2; img[m<1.1]=I_; img[m<1]=hx('#e8e4f0'); img[m<.55]=hx('#c2cad2'); r=noise(8)
    for i in range(26): rect(img,int(r.uniform(140,232)),int(r.uniform(316,334)),3,2,hx('#d89a5a'))
    n=max(0,5-int(u*6)); [batata(img,160+i*13,308-(i%2)*9,10,i) for i in range(n)]; remo(img,breathe(IDLE,q12(u)),82,366,1.66); return img

# ---- cenas de direcao (26/12/2026): cada fala com a sua imagem
@cena('#58b8ff',(135,250,114),'aqui terra',pino=(128,268,165))
def terra_pino(u,m):
    """a Terra com um alfinete no Peru; Marte pequeno, longe"""
    img=grad(['#05070f','#0c1024','#141a34'],0,480).copy(); r=noise(8)
    for i in range(120): x,y=int(r.uniform(0,AW)),int(r.uniform(0,480)); (i+int(u*5))%11 and img.__setitem__((y,x),hx(('#fff8e7','#5f86b8')[i%2]))
    cx,cy,R=128,284,88; d=np.hypot(xx-cx,yy-cy); light(img,cx,cy,130,'#58b8ff',.45); g=d<R; X,Y=(xx-cx)/R,(yy-cy)/R; mar=np.array(hx('#2f6fb0')); img[g]=mar
    def massa(px,py,rx,ry,s): q=((X-px)/rx)**2+((Y-py)/ry)**2+.18*np.sin(xx*.21+s)+.16*np.sin(yy*.26+s*2)+.10*np.sin((xx+yy)*.33); k=g&(q<1); img[k]=hx('#3f9a5a'); img[k&((xx//3+yy//3+s)%7==0)]=hx('#58c070')
    massa(-.38,-.52,.42,.34,1); massa(-.16,-.16,.12,.2,2); massa(.06,.24,.30,.30,3); massa(.0,.58,.16,.32,4); massa(.86,-.05,.24,.55,5)
    nu=(np.sin(xx*.05+u*.8+yy*.11)+np.sin(yy*.17-xx*.03+u*.5)>1.35)&g; img[nu]=hx('#e8e4f0'); sh=np.floor(np.clip(.95-(X*.45+Y*.35)+BAY*.2,.4,1.05)*5)/5; img[g]=(img[g]*sh[g][:,None]).clip(0,255).astype(np.uint8); img[(d>=R)&(d<R+2)]=hx('#c8f0ff')
    k=ease(cl(u/.35)); x,y=cx-12,int(lerp(150,cy+20,k)); b=int(u*10)%6 if k>=1 else 0
    for i in range(0,63,3): k>=1 and rect(img,x+cos(i*.1)*(8+b*2),y+sin(i*.1)*(3+b*.8),2,1,hx('#ffe28a'))
    for j in range(14): rect(img,x-6+j//2,y-14+j,13-j//2*2,1,hx('#ff6a5a'))
    disc(img,x,y-20,13,I_); disc(img,x,y-20,11,hx('#ff6a5a')); disc(img,x,y-20,4,hx('#fff8e7')); txt(img,'PERU',x-34,y-28,'#ffe28a',2)
    disc(img,238,160,8,hx('#c8683a')); disc(img,236,158,3,hx('#e0905a')); return img
def ronco(img,x,y,u,c='#ffb040'):
    for i in range(3):
        a=(u*1.6+i/3)%1; r=14+a*22
        for t in np.arange(-.9,.9,.12): rect(img,x+cos(t)*r,y+sin(t)*r+2*sin(t*14+u*20),2,2,hx(c)); 
@cena('#ffb040',(135,258,114),'agora fome')
def fome(u):
    """mao na barriga, prato vazio na mesa"""
    img=mesa(u); m=((xx-196)/56)**2+((yy-318)/12)**2; img[m<1.1]=I_; img[m<1]=hx('#e8e4f0'); img[m<.55]=hx('#c2cad2'); p=dict(breathe(IDLE,q12(u)),chest=(.18+.04*sin(q12(u)*7),0,-.09),head=(.25,.5,.04),armL=(.1,-.35,1.9),armR=(.15,-.35,2.)); remo(img,p,84,372,1.7); ronco(img,96,286,u); return img
def copo(i,x,y): rect(i,x-11,y-30,22,32,I_); rect(i,x-9,y-28,18,28,hx('#8ac8ff')); rect(i,x-9,y-21,18,21,hx('#fff8e7')); rect(i,x-9,y-21,4,21,hx('#c2cad2'))
def laranja(i,x,y): disc(i,x,y-13,15,I_); disc(i,x,y-13,13,hx('#ff8a2a')); disc(i,x-4,y-17,4,hx('#ffb868')); rect(i,x-1,y-31,3,5,hx('#6a4030')); rect(i,x+2,y-31,8,4,hx('#3f9a5a'))
def azeite(i,x,y): rect(i,x-9,y-24,18,26,I_); rect(i,x-4,y-36,8,13,I_); rect(i,x-7,y-22,14,22,hx('#c8963a')); rect(i,x-7,y-22,4,22,hx('#ffe28a')); rect(i,x-2,y-34,4,11,hx('#c8963a')); rect(i,x-3,y-39,6,5,hx('#6a4030'))
@cena('#ffb040',(135,258,114),'falta prato calcio vitamina gordura viver so')
def falta(u,m):
    """so batata no prato; o que falta aparece em sombra quando a voz cita"""
    img=mesa(u); q=((xx-135)/92)**2+((yy-330)/20)**2; img[q<1.06]=I_; img[q<1]=hx('#e8e4f0'); img[q<.62]=hx('#c2cad2')
    for i in range(3): batata(img,113+i*22,322-(i%2)*4,13,i)
    for w,f,x,n in(('cálcio',copo,58,'CÁLCIO'),('vitamina',laranja,135,'VITAMINA'),('gordura',azeite,212,'GORDURA')):
        k=m(w)
        if k<-.05: txt(img,'?',x,232,'#6f7885',3); continue
        y=int(262-10*max(0,1-(k+.05)/.12)); t=np.zeros_like(img); t[:]=(255,0,255); f(t,x,y); a=(t!=(255,0,255)).any(-1); img[a]=t[a]
        light(img,x,y-14,34,'#fff8e7',.5*max(0,1-k/.3)); j=cl((k-.12)/.14); line(img,x-17,y-32,x-17+34*j,y-32+34*j,I_,6) if j>0 else 0; line(img,x-17,y-32,x-17+34*j,y-32+34*j,hx('#ff6a5a'),3) if j>0 else 0
    return img
@cena('#ffb040',(135,256,114),'meses segura sempre')
def meses(u,m):
    """a energia aguenta meses e depois acaba"""
    img=estufa(u); s=m('sempre'); k=ease(cl((s+.1)/.7)); v=lerp(1-.35*cl(u/2),.06,k); p=breathe(IDLE,q12(u)); p=dict(p,chest=(lerp(.02,.5,k),0,-.09),head=(lerp(.05,.4,k),.15,.04),armL=(lerp(.05,.5,k),.05,.3),armR=(lerp(.12,.5,k),.05,.3)); remo(img,p,82,366,1.62)
    rect(img,150,216,96,40,I_); rect(img,246,228,7,16,I_); rect(img,153,219,90,34,hx('#26304a')); n=max(1,int(round(v*6))); c='#58e070' if v>.5 else '#ffb040' if v>.25 else '#ff6a5a'; [(v>.25 or int(u*6)%2) and rect(img,155+i*15,221,12,30,hx(c)) for i in range(n)]
    light(img,198,236,60,c,.3); g=int(1+min(5,u*3)) if s<0 else '?'; rect(img,166,272,64,52,I_); rect(img,168,274,60,48,hx('#fff8e7')); rect(img,168,274,60,14,hx('#c8303a')); txt(img,'MÊS',198,274,'#fff8e7',2); ep.draw_text(img,str(g),int(198-ep.tw(str(g),3)/2),295,hx('#4e3046'),3); return img
@cena('#ffe28a',(135,256,114),'frita cozida pure batata voce')
def tres(u,m):
    """frita, cozida, pure: cada uma entra na sua palavra"""
    img=mesa(u); rect(img,0,322,AW,4,hx('#96622e'))
    def frita(i,x,y): [rect(i,x-15+j*5,y-46-(j*7)%11,5,30,I_) or rect(i,x-14+j*5,y-45-(j*7)%11,3,30,hx('#ffe28a')) for j in range(6)]; rect(i,x-19,y-30,38,32,I_); rect(i,x-17,y-28,34,28,hx('#c8303a')); rect(i,x-17,y-28,34,4,hx('#ff6a5a')); rect(i,x-4,y-22,8,14,hx('#fff8e7'))
    def cozida(i,x,y): rect(i,x-27,y-28,54,30,I_); rect(i,x-25,y-26,50,26,hx('#98a2ae')); rect(i,x-25,y-26,50,4,hx('#e8e4f0')); rect(i,x-34,y-20,8,5,I_); rect(i,x+26,y-20,8,5,I_); [batata(i,x-14+j*14,y-31-(j%2)*3,9,j) for j in range(3)]
    def pure(i,x,y):
        for j in range(20): w=int(24*(1-(j/20)**2)); rect(i,x-w-1,y-8-j,2*w+2,2,I_); rect(i,x-w,y-8-j,2*w,1,hx('#f0c080' if j%5 else '#d89a5a'))
        rect(i,x-31,y-10,62,12,I_); rect(i,x-29,y-9,58,9,hx('#58b8ff')); rect(i,x-29,y-9,58,2,hx('#c8f0ff')); rect(i,x-5,y-31,10,6,hx('#ffe28a'))
    for w,f,x in(('frita',frita,50),('cozida',cozida,135),('purê',pure,220)):
        k=m(w)
        if k<-.05: q=((xx-x)/30)**2+((yy-324)/6)**2; img[q<1]=hx('#4e2a20'); batata(img,x,310,14,int(x)%5); continue
        y=int(326-26*max(0,1-(k+.05)/.12)**2); light(img,x,y-20,46,'#ffe28a',.35+.4*max(0,1-k/.3)); f(img,x,y)
        for i in range(4): a=(u*.7+i/4)%1; rect(img,int(x-9+i*6+3*sin(u*4+i)),int(y-52-a*30),2,4,hx('#a89ab8'))
    return img
