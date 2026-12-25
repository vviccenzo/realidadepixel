"""Cenas do episodio SEM titulo, legenda, selo, medidor nem @: materia-prima para edit.
python3 limpo.py folha saida.png t1 t2 ... | python3 limpo.py clip pasta t0 t1 fps"""
import sys,numpy as np
from PIL import Image,ImageDraw
import novo as N, ep
def finish(img,t,ch,accs,*a,**k): return ep.quantize(img,accs[ch])
N.finish=finish
import ep_delorean as D
if hasattr(D,'finish'): D.finish=finish
if __name__=='__main__':
    m=sys.argv[1]
    if m=='folha':
        ts=[float(x) for x in sys.argv[3:]];n=12
        c=Image.new('RGB',(n*150,-(-len(ts)//n)*267))
        for i,t in enumerate(ts):
            im=Image.fromarray(D.frame(t)).resize((150,267),0);ImageDraw.Draw(im).text((3,3),f'{t:g}',fill='yellow',stroke_width=2,stroke_fill='black');c.paste(im,(i%n*150,i//n*267))
        c.save(sys.argv[2])
