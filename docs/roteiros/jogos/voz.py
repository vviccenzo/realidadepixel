import asyncio,edge_tts,json,os,re,subprocess
import sys
from fala import *
Q=sys.argv[1:] or list(FALA); FALA={k:FALA[k] for k in Q}
px=os.environ.get('HTTPS_PROXY')
async def um(k,i,tx,sem):
    async with sem:
        ds=tx.split(); tt=' '.join(SOM.get(w,w) for w in ds)
        for n in range(4):
            try:
                c=edge_tts.Communicate(tt,'pt-BR-AntonioNeural',rate='+15%',proxy=px,boundary='WordBoundary'); a=b'';W=[]
                async for x in c.stream():
                    if x['type']=='audio': a+=x['data']
                    elif x['type']=='WordBoundary': W.append((x['offset']/1e7,(x['offset']+x['duration'])/1e7,x['text']))
                if a: break
            except Exception as e: err=e; await asyncio.sleep(2)
        open(f't_{k}{i}.mp3','wb').write(a)
        # tempos por palavra exibida: proporcional às letras quando a contagem não bate
        if len(W)==len(ds): t=[w[0] for w in W]
        else:
            t0,t1=W[0][0],W[-1][1]; L=[len(d)+(4 if d[-1] in '.,:?' else 1) for d in ds]; s=sum(L); t=[t0+(t1-t0)*sum(L[:j])/s for j in range(len(ds))]; print(k,i,len(W),len(ds))
        return k,i,ds,t,W[-1][1]
async def main():
    sem=asyncio.Semaphore(4); R=await asyncio.gather(*[um(k,i,t,sem) for k,v in FALA.items() for i,t in enumerate(v)])
    D={}
    for k,v in FALA.items():
        T=0;beats=[];pal=[];args=[];f=[]
        for i in range(len(v)):
            r=[x for x in R if x[0]==k and x[1]==i][0]; s=max(0,r[3][0]-.05); dur=r[4]-s+.22
            if k=='barra' and i==1: dur+=.3
            beats.append(round(T,2)); pal+=[[round(T+x-s,2),w] for x,w in zip(r[3],r[2])]
            args+=['-i',f't_{k}{i}.mp3']; f.append(f'[{i}]atrim={s}:{r[4]+.1},asetpts=PTS-STARTPTS,apad=whole_dur={dur},atrim=0:{dur}[a{i}]'); T+=dur
        T+=.25
        subprocess.run(['ffmpeg','-y','-v','error',*args,'-filter_complex',';'.join(f)+';'+''.join(f'[a{i}]' for i in range(len(v)))+f'concat=n={len(v)}:v=0:a=1,loudnorm=I=-15:TP=-1.5,apad=whole_dur={T}','-ar','44100','-ac','1','-b:a','64k',f'site/a/{k}.mp3'],check=True)
        D[k]=dict(d=round(T,2),b=beats,w=pal); print(k,round(T,1),beats,len(pal))
    A=json.load(open('tempos.json')) if os.path.exists('tempos.json') else {}; A.update(D); json.dump(A,open('tempos.json','w'),ensure_ascii=False)
asyncio.run(main())
