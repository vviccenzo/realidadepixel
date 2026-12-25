#!/usr/bin/env python3
"""mede_render.py PROJETO.ecproj [t0..]: quadros por segundo do render final em cada configuracao (mesmos trechos, um depois do outro)"""
import sys,os,glob,subprocess,time,tempfile,resource,shutil
from concurrent.futures import ThreadPoolExecutor
K=os.path.dirname(os.path.abspath(__file__)); P=sys.argv[1]; T=[float(x) for x in sys.argv[2:]] or [10,33,50,60]; F=20
of=sorted(glob.glob(K+'/bin/effectcraft-*/bin/effectcraft-cli'))[0]; ra=K+'/bin/rapido/effectcraft-cli'; MEM=dict(MALLOC_MMAP_THRESHOLD_='4294967296',MALLOC_TRIM_THRESHOLD_='17179869184',MALLOC_TOP_PAD_='268435456'); HG=dict(MEM,GLIBC_TUNABLES='glibc.malloc.hugetlb=1')
FG=dict(HG,EFFECTCRAFT_FAST_GLOW='1')
C=[('oficial, como estava',of,{},4,'h264'),('oficial + memoria',of,HG,4,'h264'),('oficial + memoria, sai em PNG',of,HG,4,'png'),('oficial + memoria, sai em TIFF',of,HG,4,'tiff')]
if os.path.exists(ra): C+=[('modificado + memoria',ra,FG,4,'h264'),('modificado + memoria, sai em PNG',ra,FG,4,'png'),('modificado + memoria, sai em TIFF',ra,FG,4,'tiff'),('modificado, TIFF, 2 trechos por vez',ra,FG,2,'tiff')]
base=None
for n,ec,env,par,fmt in C:
    d=tempfile.mkdtemp(dir=K+'/ep'); t=time.time(); c0=resource.getrusage(resource.RUSAGE_CHILDREN)
    def um(x):
        i,a=x; o=f'{d}/{i}'; os.makedirs(o); r=subprocess.run([ec,'render','--comp','Edit','--resolution','full','--format',fmt,'--start',str(a),'--end',str(a+F/30),'--out',o+('/v.mp4' if fmt=='h264' else '/q_%05d.'+fmt),'--bitrate','16000',P],env={**os.environ,'EFFECTCRAFT_FAST_GLOW':'0',**env},capture_output=True,text=True)
        assert not r.returncode,r.stderr[-200:]
    with ThreadPoolExecutor(par) as x: list(x.map(um,enumerate(T)))
    w=time.time()-t; c1=resource.getrusage(resource.RUSAGE_CHILDREN); f=F*len(T)/w; base=base or f; mb=sum(os.path.getsize(q) for q in glob.glob(d+'/*/*'))/1e6/F/len(T); shutil.rmtree(d)
    print(f'{n:38} {f:5.2f} quadros/s {f/base:5.2f}x  cpu {c1.ru_utime-c0.ru_utime:5.1f}+{c1.ru_stime-c0.ru_stime:4.1f} s  {mb:.1f} MB/quadro',flush=True)
