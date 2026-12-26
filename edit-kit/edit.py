#!/usr/bin/env python3
"""edit.py: do roteiro ao video em estilo edit. Uso:
  python3 edit.py novo NOME              cria ep/NOME com um roteiro de exemplo
  python3 edit.py NOME voz               narracao, com cada frase numa batida; mostra os tempos
  python3 edit.py NOME rascunho s.png [cena..]   1 quadro por plano em segundos (use este para acertar as cenas)
  python3 edit.py NOME folha s.png t..   confere quadros prontos (tempo em s ou referencia: e2+1.5)
  python3 edit.py NOME previa            video pequeno + conferencia (rapido)
  python3 edit.py NOME final             video 1080x1920 + conferencia
  python3 edit.py lote A B C [--previa]  varios videos seguidos, com resumo
  python3 edit.py marca @nome v.mp4..    poe o @ em videos prontos, sem refazer (ou: marca CANAL)
  python3 edit.py cenas f.png            catalogo das cenas prontas
So refaz o que mudou: fala (texto), plano (codigo da cena), trecho de render (hash)."""
import sys,os,re,shutil,json,glob,hashlib,subprocess,types,wave,asyncio,importlib,inspect
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('PYTHONWARNINGS','ignore'); os.environ.setdefault('EFFECTCRAFT_FAST_GLOW','1')
import numpy as np, auto, time
from concurrent.futures import ThreadPoolExecutor
K=os.path.dirname(os.path.abspath(__file__)); BASE=K+'/base'; SR=48000; FPS=30; AW,AH=270,480; SX,SY=540,950     # ponto da tela onde fica o assunto
EC=os.environ.get('EFFECTCRAFT') or next(iter(sorted(glob.glob(K+'/bin/rapido/effectcraft-cli')+glob.glob(K+'/bin/*/bin/effectcraft-cli'),key=lambda x:'rapido' not in x)),'effectcraft-cli')
# o EffectCraft pede e devolve blocos de 33 MB a cada quadro: guardar a memoria no processo rende ~20%
MEM=dict(MALLOC_MMAP_THRESHOLD_='4294967296',MALLOC_TRIM_THRESHOLD_='17179869184',MALLOC_TOP_PAD_='268435456',GLIBC_TUNABLES='glibc.malloc.hugetlb=1')
PROC=int(os.environ.get('PROCESSOS',0)) or min(12,os.cpu_count() or 2)
h_=lambda *a:hashlib.sha1(repr(a).encode()).hexdigest()[:16]
sh=lambda c,**k:subprocess.run(c,check=True,**k)
def grava_wav(f,x): 
    x=np.atleast_2d(x.T).T; w=wave.open(f,'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()

def de_ep(n):
    """carrega ep/n/cenas.py: as cenas entram no mesmo catalogo"""
    from importlib.util import spec_from_file_location as sp,module_from_spec as mo
    if BASE not in sys.path: sys.path.insert(0,BASE)
    q=sp('cenas_'+n,f'{K}/ep/{n}/cenas.py'); m=mo(q); sys.modules['cenas_'+n]=m; q.loader.exec_module(m); return m
class Ep:
    def __init__(s,nome):
        s.nome=nome; s.dir=f'{K}/ep/{nome}'; s.c=s.dir+'/_cache'; os.makedirs(s.c,exist_ok=True); sys.path[:0]=[s.dir,BASE]; s.R=auto.le(s.dir+'/roteiro.txt') if os.path.exists(s.dir+'/roteiro.txt') else importlib.import_module('roteiro'); s.bpm=getattr(s.R,'BPM',120); s.bat=60/s.bpm; s.F={}; s.D=0
        if os.path.exists(s.c+'/falas.json'):
            try: s._le()
            except (Exception,SystemExit): s.F={}               # roteiro mudou: a etapa da voz refaz as falas e le de novo
    def _le(s): j=json.load(open(s.c+'/falas.json')); s.D=j['D']; s.F={f['id']:f for f in j['falas']}; s._planos()
    # ---------- tempo: 'c2' = comeco da fala | 'c2+1.5' | 'c2.inox' = quando diz a palavra | numero = segundos
    def t(s,r):
        if isinstance(r,(int,float)): return float(r)
        if isinstance(r,tuple): a,b=s.t(r[1]),s.t(r[2]); return a+min(1.3,(b-a)*.55)                       # contador: chega ao numero em ate 1,3 s
        if r[-1]=='>': ids=list(s.F); i=ids.index(r[:-1])+1; return s.F[ids[i]]['t0'] if i<len(ids) else s.D      # 'f3>' = fim da fala (comeco da proxima)
        if '?' in r:                                            # divide a frase no comeco de palavra mais perto; de preferencia depois de pausa
            a,x=r.split('?'); n,d=map(int,x.split('/')); f=s.F[a]; W=f['w']; al=f['t0']+(f['t1']-f['t0'])*n/d; k=min(range(1,len(W)),key=lambda k:abs(W[k]['t0']-al)-(.6 if re.search(r'[,.:;!?]$',W[k-1]['w']) else 0)); return W[k]['t0']-.07
        if '%' in r: a,x=r.split('%'); n,d=map(int,x.split('/')); b0,b1=s.t(a),s.t(a+'>'); return b0+round((b1-b0)*n/d/(s.bat/2))*s.bat/2           # 'f3%1/2' = metade da fala, na batida
        m=re.fullmatch(r'(\w+?)(?:\.([^+\-]+))?([+\-][\d.]+)?',r); f=s.F[m[1]]; t=f['t0']
        if m[2]:
            t=next((w['t0'] for w in f['w'] if re.sub(r'\W','',w['w'].lower())==m[2].lower()),None)
            if t is None: raise SystemExit(f'"@{m[2]}" nao esta nessa fala. Palavras que a voz diz: '+' '.join(w['w'] for w in f['w']))
        return round(t+float(m[3] or 0),4)
    def _planos(s):
        P=s.R.PLANOS; ini=[int(s.t(p[0])*FPS+.501)/FPS for p in P];      # corte sempre em quadro inteiro
        assert ini==sorted(ini) and ini[0]==0,'planos fora de ordem'; s.P=[]
        for i,p in enumerate(P):
            a=ini[i]; b=ini[i+1] if i+1<len(P) else s.D; d=b-a; tm,z=p[2],p[3]
            tm=[(a,0),(b,d)] if tm is None else [(a,-d),(b,0)] if tm=='loop' else [(a,tm),(b,tm+d)] if isinstance(tm,(int,float)) else [(a+x,y) for x,y in tm]
            if isinstance(z,str):                                  # camera parada, a nao ser que o roteiro peca movimento
                c3=s.cenas().CENTRO.get(p[1],(135,250,118)); A=s.Z.ALVOS.get(p[1],{}); q=z[1:] if z[0:1] in('<','>') else z; al=re.search(r'#(\w+)(?:>(\w+))?',q); pt=lambda n:A[n] if n in A else (_ for _ in ()).throw(SystemExit(f'cena {p[1]} nao tem o ponto "{n}"; tem: {" ".join(A) or "nenhum"}'))
                c0=pt(al[1]) if al else c3; c1=pt(al[2]) if al and al[2] else c0; e=lambda x:x*x*(3-2*x); dz=min(d,4.); N=8; k0,k1=c0[2],c1[2]
                if z[0:1]=='>': k1=k1*1.16
                if z[0:1]=='<': k0=k0*1.22
                mv=k0!=k1 or c0!=c1; ts=[(a+d*.12+(d*.76)*j/N,e(j/N)) for j in range(N+1)] if mv else []
                zz=[(a,k0)]+[(t,k0+(k1-k0)*v) for t,v in ts]+[(b,k1)]
                if z.endswith('!'): zz=[(a,k0*1.12),(a+.14,k0)]+[x for x in zz if x[0]>a+.14]
                cc=[(a,c0[:2])]+[(t,tuple(c0[i_]+(c1[i_]-c0[i_])*v for i_ in(0,1))) for t,v in ts]+[(b,c1[:2])] if c0[:2]!=c1[:2] else c0[:2]
                s.P.append((a,b,p[1],tm,[(t,max(110.,v)) for t,v in zz],cc,p[5])); continue
            if isinstance(z,(int,float)):                          # zoom automatico: soco na entrada, aproximacao lenta e outro soco a cada ~2 s
                k=max(1,round(d/2.2)); L=[(a,z*1.16)]
                for q in range(k): x=a+round(d*q/k/s.bat)*s.bat if q else a; L+=[(x,z*(1.03+.06*((q-1)%2))),(x+.1,z*(1+.09*(q%2)))] if q else [(a+.14,z)]
                z=L+[(b,L[-1][1]*1.045)]
            z=[(a,z[0]),(a+.14,z[1]),(b,z[2])] if isinstance(z,tuple) else [(a+x,y) for x,y in z]; ce=p[4]
            if ce is None: c3=s.cenas().CENTRO.get(p[1],(135,250,118)); ce=c3[:2]; z=[(x,max(110.,y*c3[2]/100)) for x,y in z]
            s.P.append((a,b,p[1],tm,z,ce,p[5]))
    # ---------- voz
    def voz(s):
        import voz_edge as V; v=getattr(s.R,'VOZ',('pt-BR-AntonioNeural','+15%','+0Hz'))
        def um(x):
            f=f"{s.c}/fala_{h_(x[1],v)}.npz"
            if not os.path.exists(f):
                for k in range(4):
                    try: mp3,b=asyncio.run(V._sintetizar(x[1],*v,os.environ.get('HTTPS_PROXY'))); break
                    except Exception:
                        if k==3: raise
                np.savez(f,a=V.decodificar(mp3),w=json.dumps(V.casar_palavras(V.tokens_do_texto(x[1]),b,x[0])))
            z=np.load(f); return z['a'],json.loads(str(z['w']))
        with ThreadPoolExecutor(4) as ex: R=list(ex.map(um,s.R.FALAS))
        t=0.; out=np.zeros(SR*300,np.float32); fs=[]; B=s.bat
        for x,(a,w) in zip(s.R.FALAS,R):
            on=np.nonzero(np.abs(a)>.012)[0]; i0,i1=max(0,on[0]-480),min(len(a),on[-1]+1500); a=a[i0:i1]; of=i0/SR; ini=round(float(np.ceil((t+x[2]-1e-6)/B)*B),4) if t else 0.; k=int(ini*SR); out[k:k+len(a)]+=a; t=ini+len(a)/SR
            fs.append(dict(id=x[0],t0=ini,t1=t,w=[dict(w=q['w'],t0=round(max(0,q['t0']-of)+ini,3),t1=round(q['t1']-of+ini,3)) for q in w]))
        D=float(np.ceil((t+.9)/B)*B); grava_wav(s.c+'/voz.wav',out[:int(D*SR)]); json.dump(dict(D=D,falas=fs),open(s.c+'/falas.json','w'),ensure_ascii=False); s._le()
    # ---------- som
    def som(s):
        k=h_(open(BASE+'/instrumentos.py').read(),s.D,s.R.MUSICA,s.R.EFEITOS,s.P,[c[:2] for c in s.R.CARTOES],inspect.getsource(Ep.som),hashlib.sha1(open(s.c+'/voz.wav','rb').read()).hexdigest()); f=s.c+'/som.hash'
        if os.path.exists(f) and open(f).read()==k: return
        g={}; exec(open(BASE+'/instrumentos.py').read().replace('D=14.',f'D={s.D!r}'),g); G=types.SimpleNamespace(**{a:b for a,b in g.items() if a!='__builtins__'}); add,T,N,lp=G.add,G.T,G.N,G.lp; B=s.bat; pi=np.pi
        def salva(n):
            x=np.stack([g['L'],g['Rr']],1); x=np.tanh(x*1.1); x/=np.abs(x).max()*1.12; e=int(.02*SR); x[-e:]*=np.linspace(1,0,e)[:,None]; grava_wav(f'{s.c}/{n}.wav',x); g['L'][:]=0; g['Rr'][:]=0
        SEC=[(s.t(a),e) for a,e in s.R.MUSICA]; en=lambda t:([e for a,e in SEC if a<=t+1e-6] or [0])[-1]
        for b4 in range(int(s.D/(4*B))): at=b4*4*B; e=en(at+B); G.pad(b4%4,at,min(4*B+.05,s.D-at),(600,900,1500,2300)[e],.13 if e<2 else .09)
        for b in range(int(s.D/B)):
            at=b*B; e=en(at)
            if e>1 or (e==1 and b%2==0): add(G.kick(),at,(0,.42,.72,.9)[e])
            if e>=2 and b%2: add(G.clap(),at,.34 if e==2 else .46)
            if e: [add(G.hat(q==2),at+q*B/4,(0,.07,.11,.15)[e],.3*(-1)**q) for q in range(0,4,1 if e==3 else 2)]
            if e>=2: r=G.CH[(b//4)%4][0]-12; add(G.bass(r+(12 if b%4==3 else 0),.72*B),at,.32 if e==2 else .4)
        for q in range(int(s.D/B*2)):
            at=q*B/2; e=en(at); m=(G.mel if (q//16)%2==0 else G.mel2)[q%16]
            if m and e and (e>1 or q%2==0): add(G.bell(m-(12 if e<3 else 0)),at,(0,.09,.13,.19)[e],.3*(-1)**q)
        salva('musica'); ding=lambda f0,d=.35:(np.sin(2*pi*f0*T(d))+.6*np.sin(3*pi*f0*T(d)))*np.exp(-T(d)*12)
        for p in s.P[1:]:
            a,tr=p[0],p[6]
            if tr=='w': add(G.whoosh(.34),a-.17,.5,.5*(-1)**int(a*2))
            elif tr=='c': add(G.whoosh(.2),a-.1,.2); add(G.hat(1),a,.2)
            elif tr=='i': add(G.rise(.9),a-.9,.3); add(G.boom(1.5),a,.8); add(G.zap(),a,.3)
        for c in s.R.CARTOES:
            add(ding(900),s.t(c[0]),.1,.2)
            for l in (c[2] if isinstance(c[2],list) else []):
                if len(l)>3 and 'ate' in l[3]: 
                    a,b=s.t(l[3]['de']),s.t(l[3]['ate']); q=0
                    while a+q<b: add(ding(400*(1+q/(b-a)),.05),a+q,.12); q+=.07
        for tipo,r in s.R.EFEITOS:
            a=s.t(r)
            if tipo=='carimbo': add(np.tanh(3*np.sin(140*pi*T(.25))*np.exp(-T(.25)*18))+.6*lp(N(.25),3000)*np.exp(-T(.25)*30),a,.6)
            elif tipo=='certo': add(ding(1300,.5),a,.35); add(ding(1950,.5),a+.09,.3)
            elif tipo=='motor': q=T(1.8); add(lp(2*(np.cumsum(60+90*np.minimum(1,q/1.3))/SR%1)-1,700)*np.minimum(1,q*6)*np.minimum(1,(1.8-q)*4),a,.16)
            elif tipo=='fogo': add(lp(N(2.6)*(G.rg.random(int(2.6*SR))<.03),5000)*np.exp(-T(2.6)*.6)*3,a,.3)
            elif tipo=='raio': add(G.zap(.4),a,.25)
            else: raise SystemExit('efeito desconhecido: '+tipo)
        salva('sfx'); sh([sys.executable,BASE+'/voz.py','mix','--voz',s.c+'/voz.wav','--musica',s.c+'/musica.wav','--sfx',s.c+'/sfx.wav','--musica-db','-17','--sfx-db','-10','--saida',s.c+'/mix.wav'],stdout=subprocess.DEVNULL)
        o=subprocess.run(['ffmpeg','-hide_banner','-i',s.c+'/mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr[-900:]; dif=-14-float(re.search(r'I:\s+(-?[\d.]+)',o)[1])
        if abs(dif)>.2: sh(['ffmpeg','-v','error','-y','-i',s.c+'/mix.wav','-af',f'volume={dif:.2f}dB,alimiter=limit=0.8:level=disabled','-ar',str(SR),s.c+'/mix2.wav']); os.replace(s.c+'/mix2.wav',s.c+'/mix.wav')     # acerto fino do volume
        open(f,'w').write(k)
    # ---------- quadros
    def cenas(s):
        if not hasattr(s,'Z'): [de_ep(n) for n in getattr(s.R,'USA',())]; s.Z=importlib.import_module('cenas' if os.path.exists(s.dir+'/cenas.py') else 'cenas_doc')
        return s.Z
    def fonte(s,f,visto=None):
        """codigo da cena + de tudo que ela chama: so refaz o plano se isso mudar"""
        visto=set() if visto is None else visto; o=[]
        if not inspect.isfunction(f) or f in visto or K not in f.__code__.co_filename: return ''
        visto.add(f); o.append(inspect.getsource(f)); st=[f.__code__]
        while st:
            c=st.pop(); st+=[k for k in c.co_consts if inspect.iscode(k)]
            for n in c.co_names:
                g=f.__globals__.get(n)
                if inspect.isfunction(g): o.append(s.fonte(g,visto))
                elif isinstance(g,types.ModuleType) and g.__name__ not in('numpy','math'): o+= [s.fonte(getattr(g,q,None),visto) for q in c.co_names]
                elif isinstance(g,np.ndarray): o.append(hashlib.sha1(g.tobytes()).hexdigest())
                elif isinstance(g,(int,float,str,tuple)): o.append(repr(g))
        return '|'.join(o)
    def hplano(s,i): p=s.P[i]; z=s.cenas(); f=z.CENAS.get(p[2]) or z.C.CENAS[p[2]][0]; prox=s.P[i+1][6] if i+1<len(s.P) else ''; I=getattr(s.R,'DIRECAO',None); return h_(s.fonte(f),json.dumps(s.F) if f.__code__.co_varnames[1:2]==('m',) else '',I[i]['motivo'] if I else '',z.ACC.get(p[2]),p[0],p[1],p[3],p[6],prox,i%2,inspect.getsource(Ep.base))
    def palavra(s,fala,w):
        """instante em que a voz diz w (comeco da palavra serve: 'vitamin'), a partir dessa fala; antes da hora = negativo"""
        import direcao; ids=list(s.F); w=direcao.limpa(w).strip()
        for i in ids[ids.index(fala):]+ids[:ids.index(fala)]:
            for q in s.F[i]['w']:
                if direcao.limpa(q['w']).strip().startswith(w): return q['t0']
        raise SystemExit(f'cena usa m("{w}"), mas a voz nao diz isso')
    def base(s,i,f):
        p=s.P[i]; t=f/FPS; I=getattr(s.R,'DIRECAO',None); img=s.cenas().fr2(p[2],float(np.interp(t,[a for a,_ in p[3]],[b for _,b in p[3]])),(lambda w:t-s.palavra(I[i]['fala'],w)) if I else None,I[i]['motivo'] if I else None); d=0; lado=lambda j:1 if j%2 else -1
        if p[6]=='w' and t-p[0]<5/FPS-1e-6: d=lado(i)*150*(1-(t-p[0]+1/FPS)*6)**2
        if i+1<len(s.P) and s.P[i+1][6]=='w' and p[1]-t<=5/FPS+1e-6: d=-lado(i+1)*150*max(0,1-(p[1]-t-1/FPS)*6)**2
        if abs(d)>=1:                                          # chicote: rola em passos de pixel; borrao forte para nao piscar
            img=np.roll(img,int(d),1); n=int(np.clip(abs(d)*1.6,3,200)); a=img.astype(float); c=np.cumsum(np.concatenate([a[:,-n:],a],1),1); img=((c[:,n:]-c[:,:-n])/n).astype(np.uint8)
        return img
    def fr(s,p): return range(int(np.ceil(p[0]*FPS-1e-6)),int(np.ceil(p[1]*FPS-1e-6)))
    def quadros(s):
        os.makedirs(s.c+'/base',exist_ok=True); os.makedirs(s.c+'/texto',exist_ok=True); J=s.c+'/quadros.json'; old=json.load(open(J)) if os.path.exists(J) else {}; new={}; fila=[]
        for i,p in enumerate(s.P): k=s.hplano(i); new[f'{p[0]}']=k; fila+=[] if old.get(f'{p[0]}')==k and all(os.path.exists(f'{s.c}/base/b_{f:04d}.png') for f in (s.fr(p)[0],s.fr(p)[-1])) else [f'b{i}:{f}' for f in s.fr(p)]
        kt=h_(open(K+'/texto.py').read(),s.R.CARTOES,s.R.FALAS,json.dumps(s.F)); new['texto']=kt; NQ=int(round(s.D*FPS)); fila+=[] if old.get('texto')==kt else [f't:{f}' for f in range(NQ)]
        if fila:
            ps=[]
            for k in range(PROC): q=f'{s.c}/fila{k}.txt'; open(q,'w').write('\n'.join(x for j,x in enumerate(fila) if (j//6)%PROC==k)); ps.append(subprocess.Popen([sys.executable,K+'/edit.py',s.nome,'_faz',q]))
            if any(x.wait() for x in ps): raise SystemExit('falhou ao desenhar quadros')
        json.dump(new,open(J,'w')); s.hq=new
    def _faz(s,q):
        from PIL import Image; sys.path.insert(0,K); import texto
        ja={}
        for l in open(q).read().split('\n'):
            if not l: continue
            a,f=l.split(':'); f=int(f); n=f'{s.c}/base/b_{f:04d}.png' if a[0]=='b' else f'{s.c}/texto/t_{f:04d}.png'
            if a[0]=='t':
                k=texto.chave(s,f/FPS)
                if os.path.exists(n): os.remove(n)                 # solta a copia antiga antes de ligar a nova
                if k in ja: liga(ja[k],n); continue
                ja[k]=n; im=Image.fromarray(texto.quadro(s,f/FPS),'RGBA')
            else: im=Image.fromarray(s.base(int(a[1:]),f))
            im.resize((1080,1920),0).save(n,compress_level=1)
    def rascunho(s,out,so=()):
        """1 quadro do meio de cada plano, com texto e enquadramento, sem EffectCraft: segundos em vez de minutos"""
        fs=[i for i,p in enumerate(s.P) if not so or p[2] in so or str(i+1) in so]; ps=[subprocess.Popen([sys.executable,K+'/edit.py',s.nome,'_ras',','.join(map(str,fs[k::PROC]))],stderr=subprocess.PIPE,text=True) for k in range(PROC) if fs[k::PROC]]; er={l for p in ps for l in p.communicate()[1].split('\n') if l.startswith('CENA')}
        if er: raise SystemExit('\n'.join(sorted(er)))
        from PIL import Image,ImageDraw; c=8; im=Image.new('RGB',(c*203,(len(fs)+c-1)//c*376))
        for j,i in enumerate(fs): im.paste(Image.open(f'{s.c}/ras{i}.png').resize((202,360)),(j%c*203,j//c*376+14)); ImageDraw.Draw(im).text((j%c*203+4,j//c*376+1),f'{i+1} {s.P[i][2]} {s.P[i][0]:.1f}s',fill='white')
        im.save(out)
    def _ras(s,l):
        from PIL import Image; sys.path.insert(0,K); import texto,traceback
        for i in map(int,l.split(',')):
            p=s.P[i]; t=int((p[0]*.35+p[1]*.65)*FPS)/FPS
            if isinstance(p[5],list): p=list(p); p[5]=tuple(float(np.interp(t,[k for k,_ in p[5]],[v[j] for _,v in p[5]])) for j in(0,1))
            try: a=s.base(i,int(t*FPS))
            except (Exception,SystemExit) as x: q=traceback.extract_tb(x.__traceback__)[-1]; print(f'CENA {p[2]} (plano {i+1}): {type(x).__name__}: {x} em {os.path.basename(q.filename)}:{q.lineno}',file=sys.stderr); continue
            z=float(np.interp(t,[k for k,_ in p[4]],[v for _,v in p[4]]))/100; ox=min(max(p[5][0]*z-SX/4,0),AW*z-AW); oy=min(max(p[5][1]*z-SY/4,0),AH*z-AH); im=Image.fromarray(a).resize((int(AW*z),int(AH*z)),0).crop((int(ox),int(oy),int(ox)+AW,int(oy)+AH)); x=Image.fromarray(texto.quadro(s,t),'RGBA'); im.paste(x,(0,0),x); im.save(f'{s.c}/ras{i}.png')
    # ---------- EffectCraft
    def monta(s):
        S=[]; D=s.D; N=int(round(D*FPS))-1; F=1/FPS; P=s.P
        def c(cmd,**p): S.append({"command":cmd,"params":p})
        def st(l,p,v): c("prop.set",layer=l,path=p,value=v)
        def ex(l,p,e): c("prop.setExpression",layer=l,path=p,expression=e)
        def key(l,p,ks): [c("prop.addKey",layer=l,path=p,time=round(t,4),timeBase="comp",value=v) for t,v in ks]
        c("comp.new",name="Edit",width=1080,height=1920,frameRate=FPS,duration=D,open=True,background="#000000")
        for n in("base/b","texto/t"): c("file.import",paths=[f"{s.c}/{n}_0000.png"],sequence=True,frameRate=FPS)
        c("file.import",paths=[BASE+"/marca.png",s.c+"/mix.wav"]); c("layer.newNull",name="CAMERA"); st("CAMERA","transform/anchor",[0,0])
        H=[[p[0],{'i':22}.get(p[6],0)] for p in P if p[0]]+[[s.t(r),16] for k,r in s.R.EFEITOS if k=='carimbo']
        ex("CAMERA","transform/position",f"var h={json.dumps(H)},a=0; for(var i=0;i<h.length;i++){{var d=time-h[i][0]; if(d>=-0.001&&d<0.6) a=Math.max(a,h[i][1]*Math.exp(-d*10));}} var f=Math.round(time*30); seedRandom(f,true); var x=random(-1,1),y=random(-1,1); [{SX}+Math.round(x*a/4)*4,{SY}+Math.round(y*a/4)*4]")
        M=[(s.t(a),e) for a,e in s.R.MUSICA]+[(D,0)]
        def cobre(p,an,tam,sc,m=40): q=min(v for _,v in sc)/100; assert q>=1.1,'zoom minimo e 110'; return min(max(p,tam+m-(tam-an)*q),an*q-m)      # nunca mostra a borda
        for i,(a,b,n,_,sc,ce,tr) in enumerate(P):
            ce=ce[0][1] if isinstance(ce,list) else ce; nome=f"{i+1:02d} {n}"; ps=(cobre(SX,ce[0]*4,1080,sc),cobre(SY,ce[1]*4,1920,sc)); c("layer.addItem",item=f"b_[0000-{N:04d}].png",time=0,index=1,**{"in":a,"out":b}); c("layer.rename",layer="#1",name=nome); st(nome,"transform/anchor",[ce[0]*4,ce[1]*4]); key(nome,"transform/scale",[(t,[v,v]) for t,v in sc])
            c("layer.setParent",layers=[nome],parent="CAMERA",compensate=False); st(nome,"transform/position",[ps[0]-SX,ps[1]-SY])
        def adj(n,a=0,b=D): c("layer.newAdjustment",name=n); c("layer.arrange",layers=[n],to="front"); c("layer.timing",layers=[n],**{"in":a,"out":b})
        def fx(l,e,**v): c("effect.apply",effect=e,layers=[l]); [st(l,"effects/#1/"+p,x) for p,x in v.items()]; return "effects/#1/"
        adj("BRILHO"); q=fx("BRILHO","Glow",threshold=80,radius=22,intensity=.24); R="||".join(f"(time>={p[0]-.01}&&time<{p[1]-.01})" for p in P if p[2] in getattr(s.R,'SEM_BRILHO',())) or "false"; ex("BRILHO",q+"intensity",f"({R})?0:0.24")
        for p in P:
            a=p[0]
            if p[6]=='i': n=f"ZOOM {a}"; adj(n,a-.14,a); q=fx(n,"Variable Radial Blur",amount=0,quality=30); st(n,q+"type",0); key(n,q+"amount",[(a-.14,0),(a,32)])
            if p[6] in('i','w') and a: n=f"CROMATICA {a}"; adj(n,a,a+.34); q=fx(n,"VR Chromatic Aberrations",falloff=20); key(n,q+"aberrationRed",[(a,9),(a+.34,0)]); key(n,q+"aberrationBlue",[(a,-9),(a+.34,0)])
            if p[6]=='i': adj(f"IMPACTO {a}",a,a+F); fx(f"IMPACTO {a}","Threshold",level=135)
        c("layer.addItem",item=f"t_[0000-{N:04d}].png",time=0,index=1); c("layer.rename",layer="#1",name="TEXTO"); c("layer.addItem",item="marca.png",time=0,index=1,position=[540,232]); c("layer.addItem",item="mix.wav",time=0)
        j=s.c+'/projeto.json'; json.dump(S,open(j,'w')); s.hm=h_(S); s.proj=f'{s.dir}/{s.nome}.ecproj'; r=subprocess.run([EC,'run','--commands',j,'--empty','--save-as',s.proj,'--json'],capture_output=True,text=True)
        if r.returncode: raise SystemExit('EffectCraft: '+(r.stderr or r.stdout)[-600:])
    def render(s,final):
        N=int(round(s.D*FPS)); passo=int(8*FPS); tr=[(a,min(N,a+passo)) for a in range(0,N,passo)]; res='full' if final else 'quarter'; d=f'{s.c}/{res}'; os.makedirs(d,exist_ok=True); hb=json.dumps(s.hq,sort_keys=True); fs=[]
        def um(x):                                                 # EffectCraft -> PNG -> x264: comprime uma vez so
            a,b=x; pl=[s.hq[f'{p[0]}'] for p in s.P if p[0]*FPS<b and p[1]*FPS>a]; f=f"{d}/{a:05d}_{h_(s.hm,pl,s.hq['texto'],b,os.path.dirname(EC))}"
            if not os.path.exists(f+'.mp4'):
                shutil.rmtree(f,ignore_errors=True); os.makedirs(f); sh([EC,'render','--comp','Edit','--format','png','--audio','off','--resolution',res,'--start',str(a/FPS),'--end',str(b/FPS),'--out',f+'/q.png',s.proj],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,env={**os.environ,**MEM})
                q=sorted(glob.glob(f+'/*.png'))[:b-a]; assert len(q)==b-a,f'trecho {a}: {len(q)} quadros'
                sh(['ffmpeg','-v','error','-y','-framerate',str(FPS),'-start_number',re.search(r'(\d+)\.png',q[0])[1],'-i',f+'/q_%05d.png','-frames:v',str(b-a),'-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','fast' if final else 'veryfast','-crf','17' if final else '24','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',f+'.tmp.mp4']); shutil.rmtree(f); os.replace(f+'.tmp.mp4',f+'.mp4')
            return f+'.mp4'
        with ThreadPoolExecutor(max(1,PROC-1)) as ex: fs=list(ex.map(um,tr))
        open(d+'/lista.txt','w').write(''.join(f"file '{f}'\n" for f in fs)); s.out=f"{s.dir}/{s.nome}{'' if final else '-previa'}.mp4"
        sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/lista.txt','-i',s.c+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar',str(SR),'-t',str(s.D),'-movflags','+faststart',s.out])
    # ---------- render direto: cena -> efeitos -> ffmpeg, sem arquivo no meio (direto.py)
    def pedacos(s):
        """[(plano, quadro inicial, quadro final, chave)]: cada um so e refeito se algo dele mudar"""
        import direto,texto; Q=[]; src=h_(*[open(f'{K}/{x}').read() for x in('direto.py','texto.py')],inspect.getsource(Ep.base),direto.canal(getattr(s.R,'CANAL','realidadepixel'))); LG=texto.legendas(s); CT=[(s.t(c[0]),s.t(c[1]),repr(c[2]),[s.t(l[3][k]) for l in c[2] if isinstance(l,tuple) and len(l)>3 and isinstance(l[3],dict) for k in('de','ate','apos') if k in l[3]] if isinstance(c[2],list) else 0) for c in s.R.CARTOES]; H=direto.Cena(s).H
        for i,p in enumerate(s.P):
            fs=s.fr(p); n=max(1,round(len(fs)/120)); hp=s.hplano(i)
            for j in range(n):
                a,b=fs[0]+len(fs)*j//n,fs[0]+len(fs)*(j+1)//n; t0,t1=a/FPS-.7,b/FPS+.2; viz=[(q[0],q[6]) for q in s.P if t0<q[0]<t1 and q[6] in('i','w')]
                Q.append((i,a,b,h_(src,hp,p[4],p[5],p[2] in getattr(s.R,'SEM_BRILHO',()),viz,[h for h in H if t0<h[0]<t1],[c for c in CT if c[1]>t0 and c[0]<t1],[l for l in LG if l[1]>t0 and l[0]<t1],a)))
        return Q
    def direto(s,final):
        import multiprocessing as mp; enc=codificador() if final else 'libx264'; d=f"{s.c}/direto-{enc if final else 'previa'}"; os.makedirs(d,exist_ok=True); Q=s.pedacos(); fs=[f'{d}/{a:05d}_{k}.mp4' for _,a,_,k in Q]; falta=[(i,a,b,f,enc,final) for (i,a,b,_),f in zip(Q,fs) if not os.path.exists(f)]; s.refeitos=(sum(x[2]-x[1] for x in falta),int(round(s.D*FPS)))
        if falta:
            falta.sort(key=lambda x:x[1]-x[2])
            with mp.get_context('spawn').Pool(min(PROC,len(falta),6 if 'nvenc' in enc else 99),_abre,(s.nome,)) as P: list(P.imap_unordered(_pedaco,falta))
        for x in {os.path.normpath(x) for x in glob.glob(d+'/*.mp4')}-{os.path.normpath(f) for f in fs}:
            if time.time()-os.path.getmtime(x)>7*86400: os.remove(x)
        s.junta(d,fs,final)
    def junta(s,d,fs,final):
        open(d+'/lista.txt','w',encoding='utf-8').write(''.join(f"file '{f}'\n" for f in fs)); s.out=f"{s.dir}/{s.nome}{'' if final else '-previa'}.mp4"
        sh(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',d+'/lista.txt','-i',s.c+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-ar',str(SR),'-t',str(s.D),'-movflags','+faststart',s.out])
    # ---------- conferencia automatica
    def confere_texto(s):
        sys.path.insert(0,K); import texto as X; av=[]
        for a,b,L in X.legendas(s):
            n=sum(len(w[0])+1 for l in L for w in l); q=' / '.join(' '.join(w[0] for w in l) for l in L)
            if n/(b-a)>26: av.append(f'legenda rapida ({n/(b-a):.0f} letras/s): {q}')
            for l in L:
                if X.tw(' '.join(w[0] for w in l),2)>226: av.append('ERRO legenda larga: '+q)
        for c in s.R.CARTOES:
            a,b=s.t(c[0]),s.t(c[1])
            if b-a<.85: av.append(f'cartao curto ({b-a:.2f}s) em {c[0]}')
            if isinstance(c[2],list): av+=[f'ERRO cartao largo: {l[0]}' for l in c[2] if X.tw(X.valor(s,l,b-.05) or '',l[1])>232]
        return av
    def confere(s,final):
        W=(54,96); b=subprocess.run(['ffmpeg','-v','error','-i',s.out,'-vf','scale=54:96:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout; g=np.frombuffer(b,np.uint8).reshape(-1,96*54)/255.; L=g**2.2; n,p=L.shape
        U=np.zeros((n,p),bool); V=U.copy(); d=np.zeros(p,int); lo=L[0].copy(); hi=L[0].copy()
        for i in range(1,n):
            x=L[i]; u=(d<=0)&(x-lo>=.1)&(lo<.8); v=(d>=0)&(hi-x>=.1)&(x<.8)&~u; U[i]=u; V[i]=v; hi=np.where(u,x,np.where(v,x,np.maximum(hi,x))); lo=np.where(v,x,np.where(u,x,np.minimum(lo,x))); d=np.where(u,1,np.where(v,-1,d))
        c=np.cumsum(np.vstack([np.zeros((1,p),int),U|V]),0); A=np.array([((c[min(n,i+30)]-c[i])//2>3).mean() for i in range(n)]); ev=[]
        for i in range(1,n):
            for q,M in((1,U),(-1,V)):
                if M[max(0,i-1):i+1].any(0).mean()>=.25 and not(ev and ev[-1][1]==q): ev.append((i,q))
        fl=max([(len([1 for j,_ in ev if i<=j<i+30])//2,round(i/30,2)) for i,_ in ev] or [(0,0)]); m=np.abs(np.diff(g,axis=0)).mean(1)*255; r=k=0
        for x in m: k=k+1 if x<.12 else 0; r=max(r,k)
        o=subprocess.run(['ffmpeg','-hide_banner','-i',s.out,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr[-900:]; I=float(re.search(r'I:\s+(-?[\d.]+)',o)[1]); pk=float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]); esc=int((g.mean(1)*255<6).sum())
        ts=np.array([float(x.strip(',')) for x in subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time','-of','csv=p=0',s.out],capture_output=True,text=True).stdout.split()]); ts.sort(); j=float(np.abs(np.diff(ts)-1/FPS).max())
        h=g.shape[1]; q=np.arange(h)*480/h; q=~(((q>80)&(q<136))|((q>330)&(q<392))); LP=np.abs(g[-1]-g[0])[q].mean()*255   # so a imagem: cartao e legenda mudam mesmo
        R=[('ritmo dos quadros',j<.002,f'{j*1000:.1f} ms'),('quadros',n==int(round(s.D*FPS)),f'{n} ({n/FPS:.1f} s)'),('flashes em 1 s (ate 3)',fl[0]<=3,f'{fl[0]} em {fl[1]} s'),('area piscando (<25%)',A.max()<=.25,f'{A.max()*100:.0f}% em {A.argmax()/30:.1f} s'),('volume -14 LUFS (+-0,5)',abs(I+14)<=.5,f'{I}'),('pico abaixo de -1 dB',pk<-1,f'{pk}'),('tela preta',esc==0,f'{esc} quadros'),('trecho parado (<1,5 s)',r<45,f'{r/30:.1f} s'),('loop: fim parecido com o comeco',LP<16,f'{LP:.1f}')]
        for a,ok,v in R: print(('OK   ' if ok else 'ERRO ')+a+': '+v)
        X=s.confere_texto(); [print(('' if a.startswith('ERRO') else 'aviso ')+a) for a in X]
        return all(x[1] for x in R) and not any(a.startswith('ERRO') for a in X)
    def etapa(s,n,f,*a): t=time.time(); r=f(*a); s.T[n]=round(time.time()-t,1); return r
    def prepara(s): s.T={}; [s.etapa(n,getattr(s,n)) for n in('voz','som','quadros','monta')]
    def dirige(s): import direcao; return direcao.confere(s)
def liga(a,b):
    try: os.link(a,b)
    except OSError: import shutil; shutil.copyfile(a,b)          # disco sem ligacao (pendrive, rede)
def carimba(v,n,out):
    """poe o @ num video pronto, sem refazer nada; o som e copiado como esta"""
    import direto,cv2; t=time.time(); sys.path.insert(0,BASE); c,al,x,y=direto.marca(n); a=(1-al)*255; f=out+'.marca.png'; cv2.imwrite(f,np.dstack([(c/np.maximum(1-al,1e-3)).clip(0,255)[...,::-1],a]).round().astype(np.uint8)); e=codificador()
    if os.path.abspath(v)==os.path.abspath(out): raise SystemExit('saida igual a entrada')
    q=['-c:v',e]+(['-preset','p5','-rc','vbr','-cq','19','-b:v','0'] if 'nvenc' in e else ['-preset','fast','-crf','17'])
    sh(['ffmpeg','-v','error','-y','-i',v,'-i',f,'-filter_complex',f'[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[m];[0:v][m]overlay={x}:{y}:format=yuv420',*q,'-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','copy','-movflags','+faststart',out]); os.remove(f); return round(time.time()-t,1)
def codificador():
    """placa NVIDIA se o ffmpeg conseguir usar; senao o processador"""
    if os.environ.get('CODIFICADOR'): return os.environ['CODIFICADOR']
    r=subprocess.run(['ffmpeg','-v','error','-f','lavfi','-i','color=s=1080x1920:d=0.2:r=30','-c:v','h264_nvenc','-f','null','-'],capture_output=True); return 'h264_nvenc' if not r.returncode else 'libx264'
_E=None
def _abre(nome):
    global _E,_C; sys.path.insert(0,K); import direto; _E=Ep(nome); _C=direto.Cena(_E); _E.cenas()
def _pedaco(x):
    import direto,texto; i,a,b,f,enc,final=x; q=['-c:v',enc]+(['-preset','p5','-rc','vbr','-cq','19','-b:v','0'] if enc=='h264_nvenc' else ['-preset','fast' if final else 'veryfast','-crf','17' if final else '24','-threads','2'])
    P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-vf',('' if final else 'scale=540:960,')+'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',*q,'-g','60','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-video_track_timescale','15360',f+'.parte.mp4'],stdin=subprocess.PIPE); tx={}
    try:
        for n in range(a,b):
            k=texto.chave(_E,n/FPS)
            if k not in tx: tx={k:texto.quadro(_E,n/FPS)}
            P.stdin.write(direto.quadro(_C,i,n,_E.base(i,n),tx[k]).tobytes())
    finally: P.stdin.close(); r=P.wait()
    if r: raise RuntimeError(f'ffmpeg falhou no trecho {a}'+(' - tente de novo com CODIFICADOR=libx264' if 'nvenc' in enc else ''))
    os.replace(f+'.parte.mp4',f)
EXEMPLO='''# exemplo: apague e escreva o seu (formato no LEIA.md)
~E se isso fosse real? :: aberto :: E SE ISSO / *FOSSE REAL?
Olha o que acontece a [142|cento e quarenta e dois] por hora! :: lateral! :: {142} KM/H
= FIM
Comenta aí o que você faria. :: aberto~ :: COMENTA AÍ
'''
def video(nome,final,ec=False):
    e=Ep(nome)
    if ec: e.prepara(); e.etapa('render',e.render,final)         # caminho antigo, pelo EffectCraft
    else: e.T={}; e.etapa('voz',e.voz); D=e.dirige(); [print('  '+x) for x in D if x.startswith('ERRO')]; e.etapa('som',e.som); e.etapa('render',e.direto,final); print('  refeitos %d de %d quadros'%e.refeitos)
    if ec: D=[]
    b=__import__('io').StringIO(); t=time.time()
    with __import__('contextlib').redirect_stdout(b): ok=e.confere(final)
    e.T['confere']=round(time.time()-t,1); e.T['total']=round(sum(e.T.values()),1); json.dump(e.T,open(f"{e.c}/tempos-{'final' if final else 'previa'}.json",'w')); L=b.getvalue().split('\n')
    L+=[x for x in D if x.startswith('aviso')]; ok=ok and not any(x.startswith('ERRO') for x in D)
    print(f"{nome}: {'APROVADO' if ok else 'REPROVADO'} {e.D:.1f} s em {e.T['total']} s "+' '.join(f'{k}={v}' for k,v in e.T.items() if k!='total')+f"\n  {e.out}"); [print('  '+x) for x in L if x.startswith(('ERRO','aviso'))]; return ok
if __name__=='__main__':
    a=sys.argv[1:]
    if len(a)<2: raise SystemExit(__doc__)
    if a[0]=='cenas':
        sys.path.insert(0,BASE); import cenas_doc as D; O={n:'' for n in D.CENTRO}
        for n in sorted(os.path.basename(os.path.dirname(x)) for x in glob.glob(K+'/ep/*/cenas.py')): de_ep(n); [O.setdefault(c,n) for c in D.CENTRO]
        from PIL import Image,ImageDraw; N=sorted(D.CENTRO); im=Image.new('RGB',(9*136,(len(N)+8)//9*256))
        for i,n in enumerate(N): x=Image.fromarray(D.fr2(n,1.)).resize((135,240)); im.paste(x,(i%9*136,i//9*256+14)); ImageDraw.Draw(im).text((i%9*136+4,i//9*256+1),f'{n} ({O[n]})' if O[n] else n,fill='white')
        im.save(a[1]); [print((f'usa: {e} -> ' if e else 'sempre -> ')+' '.join(n for n in N if O[n]==e)) for e in sorted(set(O.values()))]; sys.exit()
    if a[0]=='novo':
        d=f'{K}/ep/{a[1]}'; os.makedirs(d); open(d+'/roteiro.txt','w').write(EXEMPLO); open(d+'/cenas.py','w').write(open(K+'/base/cenas_modelo.py').read()); print('criado',d); sys.exit()
    def _erro(t,x,b): import_=__import__('traceback').extract_tb(b)[-1]; print(f'ERRO {t.__name__}: {x} ({os.path.basename(import_.filename)}:{import_.lineno})',file=sys.stderr)      # erro em 1 linha
    if not os.environ.get('DETALHE'): sys.excepthook=_erro
    if a[0]=='marca':                                             # marca @nome videos.. | marca CANAL (todos os prontos dele)
        import direto; n=a[1] if a[1][0]=='@' else direto.canal(a[1]); V=[(v,os.path.basename(v)) for v in a[2:]]
        if not n: raise SystemExit('escreva o @ desse canal em canais.json')
        if not V: V=[(x,os.path.basename(x)) for x in sorted(glob.glob(K+'/ep/*/*.mp4')) if not x.endswith('-previa.mp4') and re.search(r'(?m)^canal:\s*'+a[1]+r'\s*$',open(os.path.dirname(x)+'/roteiro.txt',encoding='utf-8').read())]
        d=K+'/prontos'; os.makedirs(d,exist_ok=True); [print(f'{o}: {carimba(v,n,d+"/"+o)} s') for v,o in V]; sys.exit()
    if a[0]=='lote':                                              # um processo por video: cenas nao se misturam e um erro nao para os outros
        r=[subprocess.run([sys.executable,K+'/edit.py',n,'previa' if '--previa' in a else 'final']).returncode==0 for n in a[1:] if n[0]!='-']; print(f'{sum(r)} de {len(r)} aprovados'); sys.exit(0 if all(r) else 2)
    sys.path.insert(0,BASE); import texto; e=Ep(a[0]); m=a[1]
    if m=='_faz': e._faz(a[2])
    elif m=='_ras': e._ras(a[2])
    elif m=='rascunho': e.voz(); e.rascunho(a[2],a[3:]); [print(x) for x in e.dirige()+e.confere_texto()]
    elif m=='editor': e.prepara(); print('abra no EffectCraft:',e.proj)
    elif m=='voz': e.voz(); print('duracao',e.D); [print(f"{f['id']:4} {f['t0']:6.2f}  "+' '.join(f"{w['w']}@{w['t0']-f['t0']:.2f}" for w in f['w'])) for f in e.F.values()]; [print(x) for x in e.confere_texto()]
    elif m=='folha':
        e.voz(); import direto; from PIL import Image,ImageDraw; e.cenas(); C=direto.Cena(e); T=[e.t(float(x) if re.fullmatch(r'[\d.]+',x) else x) for x in a[3:]]; im=Image.new('RGB',(8*228,(len(T)+7)//8*416))      # quadros prontos, com texto e efeitos, sem renderizar o video
        for j,x in enumerate(T):
            f=min(int(x*FPS+.5),int(e.D*FPS)-1); i=max(k for k,p in enumerate(e.P) if p[0]<=f/FPS+1e-6); q=Image.fromarray(direto.quadro(C,i,f,e.base(i,f),texto.quadro(e,f/FPS))).resize((225,400)); im.paste(q,(j%8*228,j//8*416+14)); ImageDraw.Draw(im).text((j%8*228+4,j//8*416+1),f'{x:.1f}s {e.P[i][2]}',fill='white')
        im.save(a[2])
    elif m in('previa','final'): sys.exit(0 if video(a[0],m=='final','--effectcraft' in a) else 2)
    else: raise SystemExit(__doc__)
