from jogo2d import *
T,H_=.7,60
def salto(v,y0,h=H_,t=T):
    """altura do pe e fase do quique: comeca na batida (v=0)"""
    f=(v%t)/t; return y0-h*4*f*(1-f),f
def pog(img,x,v,y0,u,h=H_,t=T,n0=0,asa=0,vira=1,s=1.):
    y,f=salto(v,y0,h,t); heroi2(img,x,y,u,'bate' if f>.74 or f<.1 else 'sobe' if f<.5 else 'cai',vira,s,asa)
    if f<.3 and v>=0: k=f*t; estilhaco(img,x+2,y0+30,k,12,int(v/t)+n0,('#ffffff','#e8fbff','#c2cad2'),110,260); light(img,x+2,y0+28,38,'#e8fbff',.8*(1-f/.3))
    corte2(img,x+1,y-2,(f-.74)/.26 if f>.74 else 1.); return y,f
YE=346                        # base dos espinhos; o pe quica 62 acima
@cena('#c2cad2',(135,262,112),'hollow knight espinho machuca bate cima quicar caiu comenta')
def espinho(u,m):
    """cai no espinho e perde vida; depois bate nele de cima e quica"""
    b=m('menos'); b=b if -6<b<6 else 1.; img=gruta(u); pedra2(img,-4,64,318,2); pedra2(img,214,274,318,5); espinhos(img,72,212,YE,u); rect(img,66,YE+3,148,AH,I_); textura(img,66,YE+5,148,AH-YE,('#141824','#1a1f2c','#10131c'),3,5)
    if b<.0:
        t=cl(u/.75); x=lerp(40,140,t); y=lerp(318,322,t)-120*4*t*(1-t)*.8; h=u-.75; heroi2(img,x,y if h<0 else 322-24*sin(min(1,h/.4)*3.14),u,'sobe' if t<.5 else 'cai' if h<0 else 'dor')
        if 0<=h<.6: estilhaco(img,x,316,h,20,4,('#ff5a4a','#ffd0c0','#fff8e7'),140,280); light(img,x,310,60,'#ff5a4a',.8*(1-h/.6))
        placar2(img,4 if h<0 else 3,None)
    else: pog(img,140,b+T*.35,YE-62,u); placar2(img,3,None)
    frente2(img,u); return img
@cena('#58e070',(135,262,112),'golpe baixo ar quicar quica segure',ponta=(135,300,150))
def quique(u,m):
    img=gruta(u); espinhos(img,40,232,YE,u); rect(img,0,YE+3,AW,AH,I_); textura(img,0,YE+5,AW,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); y,f=pog(img,135,u,YE-62,u); 
    for i in range(3): yy_=YE-60-i*22; f<.5 and [line(img,86-j*4,yy_+j*4,86,yy_,hx('#58e070'),2) or line(img,86+j*4,yy_+j*4,86,yy_,hx('#58e070'),2) for j in(1,2)]
    placar2(img,4,None); frente2(img,u); return img
def bicho(img,x,y,u):
    b=int(2*sin(u*5)); oval(img,x,y-14+b,22,15,'#160c1c'); oval(img,x,y-14+b,20,13,'#4a4060'); oval(img,x-5,y-19+b,10,5,'#8a7a98'); [rect(img,x-14+i*9,y-4,4,6,I_) for i in range(4)]; disc(img,x+13,y-15+b,5,I_); disc(img,x+13,y-15+b,3,hx('#ffe28a')); [line(img,x-10+i*8,y-26+b,x-12+i*9,y-34+b,I_,3) for i in range(3)]; [line(img,x-10+i*8,y-26+b,x-12+i*9,y-34+b,hx('#8a7a98'),1) for i in range(3)]
@cena('#ffb040',(135,262,112),'inimigo caixa espinho quica')
def tres(u,m):
    """quica em inimigo, em caixa e em espinho, um por palavra"""
    img=gruta(u); pedra2(img,-4,176,346,2); rect(img,176,349,100,AH,I_); textura(img,178,351,96,AH,('#141824','#1a1f2c','#10131c'),3,5); espinhos(img,190,270,YE,u); bicho(img,46,346,u); X=112; rect(img,X-17,312,36,34,I_); rect(img,X-15,314,32,30,hx('#96622e')); [rect(img,X-15,314+j*10,32,2,hx('#6a4030')) for j in range(3)]; line(img,X-14,342,X+15,316,hx('#d89a5a'),3); rect(img,X-15,314,32,2,hx('#d89a5a'))
    a=[m('inimigo'),m('caixa'),m('espinho')]; P=[(46,268),(X,254),(224,YE-62)]; j=2 if a[2]>-.3 else 1 if a[1]>-.3 else 0; v=a[j]; x,y0=P[j]
    if v<0: q=cl((v+.3)/.3) if j else cl((v+.4)/.4); x0,yA=P[j-1] if j else (20,240); xa=lerp(x0,x,q); y=lerp(yA,y0,q)-40*4*q*(1-q); heroi2(img,xa,y,u,'bate' if q>.6 else 'sobe')
    else: pog(img,x,v,y0,u,46,.62,j*9)
    frente2(img,u); return img
@cena('#58e070',(135,262,112),'quique devolve pulo duplo asas',pulo=(200,400,150))
def asas(u,m):
    """gasta os dois pulos, quica, e o segundo pulo acende de novo"""
    img=gruta(u,u*0); espinhos(img,40,232,YE,u); rect(img,0,YE+3,AW,AH,I_); textura(img,0,YE+5,AW,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); t=1.5; v=u%t; y0=YE-62
    if v<.45: q=v/.45; y=y0-32*(1-(1-q)**2); p='sobe'; pu=2; as_=0
    elif v<1.: q=(v-.45)/.55; y=y0-32-32*(1-(1-q)**2); p='sobe'; pu=1; as_=q*1.5+.01
    else: q=(v-1.)/.5; y=y0-64*(1-q*q); p='bate' if q>.45 else 'cai'; pu=1; as_=0
    heroi2(img,135,y,u,p,1,1.,as_); corte2(img,136,y-2,(q-.55)/.45 if v>=1. else 1.)
    if v<.35: estilhaco(img,137,y0+30,v,14,int(u/t),('#ffffff','#e8fbff','#58e070'),110,260); light(img,137,y0+28,46,'#58e070',.9*(1-v/.35)); txt(img,'+1',182,int(y0+10-v*50),'#58e070',3)
    placar2(img,4,pu,u); frente2(img,u); return img
@cena('#c2cad2',(135,262,112),'corredor espinhos caminho lado ande atalho')
def corredor(u,m):
    """atravessa quicando; o cenario anda junto"""
    d=u*66; img=gruta(u,d); rect(img,0,YE+3,AW,AH,I_); o=int(d)%13; textura(img,-(int(d)%5),YE+5,AW+5,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); [espinhos(img,-o-13,AW+14,YE,u)]; y,f=pog(img,112,u,YE-62,u); 
    for i in range(1,5): X=112-i*66*T-(u%T)*66; X>-10 and (disc(img,int(X),YE-34,5,I_),disc(img,int(X),YE-34,3,hx('#58e070')))
    placar2(img,4,None); frente2(img,u,d); return img
@cena('#ffe28a',(135,262,116),'pule segure bata ponta ferrao espinho',ponta=(135,306,165))
def passos(u,m):
    """camera lenta: pulo, seta para baixo e a batida na ponta"""
    a,b,c=m('pule'),m('segure'),m('ponta'); img=gruta(u); espinhos(img,40,232,YE,u); rect(img,0,YE+3,AW,AH,I_); textura(img,0,YE+5,AW,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); y0=YE-62; q=cl((c+.1)/.45); y=lerp(244,y0,ease(q)) if b>0 else lerp(y0,244,ease(cl((a+.1)/.5))); hit=c-.35
    if hit>0: y,f=salto(hit,y0,42,.9)
    heroi2(img,135,y,u*.5,'bate' if c>-.25 and (hit<0 or f>.7 or f<.15) else 'sobe' if b<.0 or hit>0 else 'cai')
    if hit>0 and hit<.5: estilhaco(img,137,y0+30,hit,16,5,('#ffffff','#ffe28a','#e8fbff'),120,260); light(img,137,y0+28,50,'#ffe28a',1-hit/.5)
    if c>0 and hit<.3: X,Y=136,y+30; [rect(img,X+cos(i*.52)*17-1,Y+sin(i*.52)*17-1,3,3,hx('#ff5a4a')) for i in range(12)]
    for i,(n,k,x) in enumerate((('PULE',a,64),('BAIXO',b,135),('BATA',m('bata'),206))): on=k>-.05; rect(img,x-33,400,66,40,I_); rect(img,x-31,402,62,36,hx('#3f9a5a' if on else '#1c2c38')); rect(img,x-31,402,62,3,hx('#a0e080' if on else '#2a4050')); txt(img,n,x,414,'#fff8e7' if on else '#5a7080',2)
    return img
@cena('#ff5a4a',(135,262,112),'cedo alcanca cai bateu derrubou')
def cedo(u,m):
    """bate no alto: a ponta nao chega; e cai no espinho"""
    img=gruta(u); espinhos(img,40,232,YE,u); rect(img,0,YE+3,AW,AH,I_); textura(img,0,YE+5,AW,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); c=m('cai'); t=m('cedo'); 
    if c<-.1: y=246-10*sin(cl(u/1.2)*3.14); heroi2(img,135,y,u,'bate' if -.15<t<.5 else 'cai'); corte2(img,136,y-2,(t+.1)/.5 if t>-.1 else 1.); t>0 and ([rect(img,150,j,3,4,hx('#ff5a4a')) for j in range(int(y)+36,YE-40,9)],txt(img,'LONGE',190,int(y)+46,'#ff8a7a',2))
    else: q=cl((c+.1)/.25); y=lerp(246,322,q*q); h=c-.15; heroi2(img,135,y-(22*sin(cl(h/.4)*3.14) if h>0 else 0),u,'cai' if h<0 else 'dor'); (0<=h<.7) and (estilhaco(img,135,316,h,20,4,('#ff5a4a','#ffd0c0','#fff8e7'),140,280),light(img,135,310,60,'#ff5a4a',.8*(1-h/.7)))
    placar2(img,4 if c<.15 else 3,None); frente2(img,u); return img
@cena('#58e070',(135,262,112),'treine cinco seguidos espinho lugar')
def treino(u,m):
    img=gruta(u); espinhos(img,96,178,YE,u); pedra2(img,-4,88,326,2); pedra2(img,188,274,326,5); rect(img,90,YE+3,96,AH,I_); textura(img,90,YE+5,96,AH-YE,('#141824','#1a1f2c','#10131c'),3,5); c=m('cinco'); t=.62; n=int(np.clip(5+np.floor(c/t),0,5)); v=(c%t); pog(img,137,v+max(0,n)*t,YE-62,u,52,t)
    for i in range(5): x=55+i*40; on=i<n; disc(img,x,420,14,I_); disc(img,x,420,12,hx('#3f9a5a' if on else '#1c2c38')); txt(img,str(i+1),x,414,'#fff8e7' if on else '#5a7080',2)
    return img
_IM=[]
@cena('#8ac0ff',(135,262,110),'hollow knight jogo comenta')
def capa(u):
    """imagem enviada pelo usuario, inteira e sem redesenho; fica fora do repositorio"""
    if not _IM:
        from PIL import Image; f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'imagem.jpg')
        if not os.path.exists(f): return gruta(u)
        a=Image.open(f).convert('RGB'); w=int(a.height*AW/AH); x=(a.width-w)//2; _IM.append(np.asarray(a.crop((x,0,x+w,a.height)).resize((AW,AH),Image.LANCZOS)))
    img=_IM[0].copy(); r=noise(4)
    for i in range(22): t=(u*.06+r.random())%1; rect(img,int((r.uniform(0,AW)+9*sin(u+i))%AW),int(460-t*400),2,2,hx('#c8f0ff'))
    return img
