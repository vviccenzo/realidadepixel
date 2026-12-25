"""voz.py PASTA: lê PASTA/fala.json, grava PASTA/voz.wav e PASTA/tempos.json (início de cada fala e de cada palavra)."""
import asyncio,edge_tts,json,os,re,subprocess,sys
P=sys.argv[1]
if subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools/portoes/portao.py'),P,'fatos,roteiro']).returncode: sys.exit('voz não gerada: portão fechado')
F=json.load(open(f'{P}/fala.json')); px=os.environ.get('HTTPS_PROXY')
SOM={'Counter-Strike':'Cáunter-istráique','CS':'cê-ésse','Valorant':'Válorant','Free Fire':'Fri Fáier','AK':'á-cá'}; SOM.update(F.get('som',{}))
so=lambda s:re.sub(r'\W','',s.lower())
async def um(i,tx):
    tt=tx
    for a,b in SOM.items(): tt=re.sub(r'\b'+re.escape(a)+r'\b',b,tt)
    for n in range(4):
        try:
            a=b'';W=[]
            async for x in edge_tts.Communicate(tt,F.get('voz','pt-BR-AntonioNeural'),rate=F.get('ritmo','+14%'),proxy=px,boundary='WordBoundary').stream():
                if x['type']=='audio': a+=x['data']
                elif x['type']=='WordBoundary': W.append((x['offset']/1e7,(x['offset']+x['duration'])/1e7,x['text']))
            if a: break
        except Exception: await asyncio.sleep(2)
    open(f'{P}/v{i}.mp3','wb').write(a); ds=tx.split()
    if len(W)==len(ds): t=[w[0] for w in W]
    else: # casa as palavras iguais e reparte o resto pelo tamanho
        t=[None]*len(ds); k=0
        for j,d in enumerate(ds):
            for m in range(k,min(k+3,len(W))):
                if so(W[m][2])==so(d): t[j]=W[m][0]; k=m+1; break
        for j in range(len(ds)):
            if t[j] is None: 
                n=next((q for q in range(j,len(ds)) if t[q] is not None),len(ds)); A=t[j-1] if j else W[0][0]; B=t[n] if n<len(ds) else W[-1][1]; t[j]=A+(B-A)/(n-j+1)
        print('casado',i,len(W),len(ds),[(d,round(x,2)) for d,x in zip(ds,t)])
    return ds,t,W[-1][1]
async def main():
    fs=F['falas']; R=await asyncio.gather(*[um(i,f['t']) for i,f in enumerate(fs)]); T=F.get('entrada',.0);b=[];w=[];args=[];fl=[]
    for i,(ds,t,fim) in enumerate(R):
        s=max(0,t[0]-.04); pausa=fs[i].get('pausa',.25); ini=fs[i].get('antes',0); T+=ini; b.append(round(T-ini,3)); w+=[[round(T+x-s,3),d] for x,d in zip(t,ds)]
        args+=['-i',f'{P}/v{i}.mp3']; fl.append(f'[{i}]atrim={s}:{fim+.12},asetpts=PTS-STARTPTS,adelay={int(T*1000)}:all=1[a{i}]'); T+=fim-s+pausa
    T+=F.get('saida',.3)
    subprocess.run(['ffmpeg','-y','-v','error',*args,'-filter_complex',';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(R)))+f'amix=inputs={len(R)}:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T}','-ar','48000','-ac','1',f'{P}/voz.wav'],check=True)
    json.dump(dict(d=round(T,3),b=b,w=w),open(f'{P}/tempos.json','w'),ensure_ascii=False); print(round(T,2),b)
asyncio.run(main())
