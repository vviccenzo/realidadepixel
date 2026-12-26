"""render direto: a mesma receita que o kit monta no EffectCraft (camera, brilho, zoom, cromatica, impacto, texto), quadro a quadro em memoria.
Sem arquivo intermediario: desenha a cena, aplica os efeitos e entrega ao ffmpeg. As contas seguem o codigo do EffectCraft 0.27 (Glow, Variable Radial Blur, VR Chromatic Aberrations, Threshold)."""
import os,subprocess,functools,json,numpy as np,cv2
cv2.setNumThreads(1); W,H=1080,1920; SX,SY=540,950; FPS=30
def interp(t,k): return float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def cobre(p,an,tam,sc,m=40): q=min(v for _,v in sc)/100; assert q>=1.1,'zoom minimo e 110'; return min(max(p,tam+m-(tam-an)*q),an*q-m)      # nunca mostra a borda
class Cena:
    """tudo que nao muda por quadro"""
    def __init__(s,ep):
        s.ep=ep; s.H=[(p[0],{'i':22}.get(p[6],0)) for p in ep.P if p[0]]+[(ep.t(r),16) for k,r in ep.R.EFEITOS if k=='carimbo']
        s.escuro=getattr(ep.R,'SEM_BRILHO',()); s.m=marca(canal(getattr(ep.R,'CANAL','realidadepixel')))
        g=np.zeros((60,1),np.float32); s.cam={}
    def camera(s,f):
        t=f/FPS; a=max([v*np.exp(-(t-h)*10) for h,v in s.H if -.001<=t-h<.6] or [0]); r=np.random.default_rng(f).uniform(-1,1,2); return SX+round(r[0]*a/4)*4,SY+round(r[1]*a/4)*4
def canal(n):
    c=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/canais.json',encoding='utf-8'))
    if n not in c: raise SystemExit(f'canal {n} nao esta em canais.json')
    return c[n]
def marca(n):
    """o @ do canal na letra do kit; vazio = video limpo, para carimbar depois com 'edit.py marca'"""
    if not n: return None
    import texto; o=texto.T(); from ep import tw; o.tx(n,(270-tw(n,2))//2,51,'#c2cad2',2,1); y,x=np.nonzero(o.a); a0,a1,b0,b1=y.min(),y.max()+1,x.min(),x.max()+1
    if b1-b0>256: raise SystemExit(f'o nome {n} nao cabe na largura')
    up=lambda v:v[a0:a1,b0:b1].repeat(4,0).repeat(4,1); a=up(o.a)[...,None].astype(np.float32)/255; return up(o.c).astype(np.float32)*a,1-a,b0*4,a0*4
def poe(im,m):
    if m: c,a,x,y=m; r=im[y:y+c.shape[0],x:x+c.shape[1]]; r[:]=cv2.add(r*a,c,dtype=cv2.CV_8U)
    return im
def zoom(im,am):
    """borrao em direcao ao centro: media de copias escaladas, dobrando a cada passada"""
    z=am/100*.5; n=6
    for j in range(n):
        k=1-z/2**(j+1); M=np.float32([[k,0,W/2*(1-k)-.5*(1-k)],[0,k,H/2*(1-k)-.5*(1-k)]]); im=cv2.addWeighted(im,.5,cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP),.5,0)
    return im
@functools.lru_cache(4)
def _esfera(p=8):
    x=np.minimum(np.arange(W//p+2)*p+.5,W-.5); y=np.minimum(np.arange(H//p+2)*p+.5,H-.5); X,Y=np.meshgrid(x,y); lo=(X/W-.5)*2*np.pi; la=(.5-Y/H)*np.pi
    d=np.stack([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],-1); th=np.arccos(np.clip(d[...,2],-1,1)); q=d.copy(); q[...,2]-=np.cos(th); q/=np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9); return X,Y,th,q
_B=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def cromatica(im,v,p=8):
    """vermelho e azul deslocados pela esfera (falloff 20), calculado de 8 em 8 pixels"""
    X,Y,th,q=_esfera(p); o=im.copy()
    for c,k in((0,v/1000),(2,-v/1000)):
        n=th*(1-k*(th/np.pi)**1.6); s=np.sin(n); d=[q[...,0]*s,q[...,1]*s,np.cos(n)+q[...,2]*s]; x=(np.arctan2(d[0],d[2])/(2*np.pi)+.5)*W-X; x-=np.round(x/W)*W; y=(.5-np.arcsin(np.clip(d[1],-1,1))/np.pi)*H-Y
        g=cv2.warpAffine(np.dstack([x,y]).astype(np.float32),np.float32([[1/p,0,0],[0,1/p,0]]),(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); o[...,c]=cv2.remap(im[...,c],_B[0]+g[...,0],_B[1]+g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o
SIG=float(np.sqrt((22*.384)**2-15/12-16/6)/4)
def brilho(im,i=.24):
    p=cv2.resize(cv2.max(im,185),(W//4,H//4),interpolation=cv2.INTER_AREA) if im.max()>188 else None       # 188 = limiar 80% menos o joelho
    if p is None: return im
    b=np.maximum(0,8*(im.astype(np.float32)/255-.8+.0611)) if 0 else cv2.LUT(im,_LG); b=cv2.GaussianBlur(cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),SIG,borderType=cv2.BORDER_CONSTANT)
    return cv2.add(im,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),dtype=cv2.CV_8U) if b.max()>.3 else im
_LG=(np.maximum(0,8*(np.arange(256)/255-.8+.0611))*.24*255).astype(np.float32)
def quadro(C,i,f,art,txt=None):
    """i = plano, f = quadro, art = cena 270x480, txt = texto RGBA 270x480 -> RGB 1080x1920"""
    s=C.ep; p=s.P[i]; t=f/FPS; cx,cy=C.camera(f); sc,ce=p[4],p[5]; z=interp(t,sc)/100; ce=ce if not isinstance(ce,list) else (interp(t,[(a,v[0]) for a,v in ce]),interp(t,[(a,v[1]) for a,v in ce])); sc=sc if ce is p[5] else [(t,z*100)]; px=cobre(SX,ce[0]*4,W,sc)-SX+cx; py=cobre(SY,ce[1]*4,H,sc)-SY+cy; k=1/z
    M=np.float32([[k,0,ce[0]*4-(px-.5)*k-.5],[0,k,ce[1]*4-(py-.5)*k-.5]]); im=cv2.warpAffine(cv2.resize(art,(W,H),interpolation=cv2.INTER_NEAREST),M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    if p[2] not in C.escuro: im=brilho(im)
    for q in s.P:
        a=q[0]
        if q[6]=='i' and a-.14-1e-6<=t<a-1e-6: im=zoom(im,32*(t-a+.14)/.14)
        if q[6] in('i','w') and a and a-1e-6<=t<a+.34-1e-6: im=cromatica(im,9*(1-(t-a)/.34))
        if q[6]=='i' and a-1e-6<=t<a+1/FPS-1e-6: im=np.where((im@np.float32([.2126,.7152,.0722]))[...,None]>=135,np.uint8(255),np.uint8(0)).repeat(3,2)
    if txt is not None:
        ys=np.nonzero(txt[...,3].any(1))[0]
        if len(ys):
            a0,a1=ys[0],ys[-1]+1; xs=np.nonzero(txt[a0:a1,:,3].any(0))[0]; b0,b1=xs[0],xs[-1]+1; q=txt[a0:a1,b0:b1]; al=q[...,3:].astype(np.float32)/255; up=lambda v:cv2.resize(v,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)
            r=im[a0*4:a1*4,b0*4:b1*4]; r[:]=cv2.add(cv2.multiply(r,up((1-al).repeat(3,2)),dtype=cv2.CV_32F),up(q[...,:3]*al),dtype=cv2.CV_8U)
    return poe(im,C.m)
