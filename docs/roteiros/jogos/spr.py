import sys; sys.argv=['v']
import re,math,numpy as np
from diretor import *; from diretor import _LER; import catalogo as CT
from PIL import Image
OUT=sys.path and '/tmp/claude-0/s/793396150701/scratchpad/jogos/s/'
allp=re.findall(r"'([\w-]+)': lambda", _LER(CT.__file__)); print(allp)
KEY=np.array([255,0,254],np.uint8)
def one(p,t,u,n,sc=1.,X=135,flip=False):
    im=np.zeros((480,270,3),np.uint8); im[:]=KEY
    s=Q(t,(255,210,60)); s.img=im; s.base=im.copy(); s.k='x'
    x=Item('ator','remo',0,(),dict(pose=p)); x.c=CT.dims(x); x.x=[X-20,X+20]
    po=CT.pose_(p,t,u); C.putc(im,po,X,GROUND,sc,build=CT.TRAJES['remo'],shadow=False)
    m=(im!=KEY).any(2); ys,xs=np.where(m)
    if not len(ys): print('vazio',p); return
    a=np.dstack([im,(m*255).astype(np.uint8)]); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    Image.fromarray(a[y0:y1,x0:x1]).save(OUT+n+'.png'); return (x0-X,y0-GROUND,x1-x0,y1-y0)
if __name__=='__main__':
    sh=Image.new('RGBA',(1500,900),(60,90,130,255)); i=0
    from PIL import ImageDraw; d=ImageDraw.Draw(sh)
    for p in allp:
        try: r=one(p,3.3,1.5,'_t')
        except BaseException as e: continue
        if not r: continue
        a=Image.open(OUT+'_t.png'); sh.paste(a,(i%12*125+5,i//12*125+14),a); d.text((i%12*125+5,i//12*125),p); i+=1
    sh.save(OUT+'../poses.png'); print(i)
    M={}
    J=[('corre%d'%i,'corre',i*.075) for i in range(8)]+[(p,p,1.5) for p in 'parado aponta cai festa pensa surpresa ombros pula agacha segura'.split()]
    for n,p,u in J:
        r=one(p,3.3+(u if p=='corre' else 0),u,n); M[n]=r
    import ep
    im=np.zeros((60,60,3),np.uint8); im[:]=KEY; ep.watt(im,10,12,0,'ok',1,.5); m=(im!=KEY).any(2); ys,xs=np.where(m); a=np.dstack([im,(m*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1]; Image.fromarray(a).save(OUT+'watt.png'); M['watt']=(0,0,a.shape[1],a.shape[0])
    W=sum(v[2]+2 for v in M.values()); H=max(v[3] for v in M.values()); at=Image.new('RGBA',(W,H)); x=0; Z={}
    for n,v in M.items(): at.paste(Image.open(OUT+n+'.png'),(x,0)); Z[n]=[int(x),*map(int,v)]; x+=v[2]+2
    at.save(OUT+'../site/remo.png'); import json; json.dump(Z,open(OUT+'../remo.json','w')); print(W,H,Z)
