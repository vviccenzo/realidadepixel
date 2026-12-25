"""Portões de verificação: roteiro -> voz -> cena -> final -> olhar.
  python3 tools/portoes/portao.py PASTA [fatos|roteiro|voz|cena|final|olhar|tudo]
  python3 tools/portoes/portao.py PASTA carimbo     (depois de reler o texto inteiro em voz alta)
Sai com erro 1 se algum portão fechar. Regras e formato: tools/portoes/README.md"""
import sys,json,re,os,glob,hashlib,subprocess,datetime,collections
from urllib.parse import urlparse
AQ=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(AQ+'/regras.json')); HOJE=datetime.date.today()
le=lambda f:json.load(open(f)) if os.path.exists(f) else None
pal=lambda s:re.findall(r"[\wÀ-ÿ'-]+",s)
num=r'\d+|\b(?:dois|duas|tr[êe]s|quatro|cinco|seis|sete|oito|nove|dez|onze|doze|vinte|trinta|quarenta|cinquenta|cem|mil|metade|dobro)\b'
def dominio(u):
    h=(urlparse(u).hostname or '').lower(); p=h.split('.'); n=3 if len(p)>2 and p[-2] in('com','co','org','gov','edu','ac','net') and len(p[-1])==2 else 2
    return '.'.join(p[-n:])
class P:
    def __init__(s,d): s.d=d.rstrip('/'); s.e=[]; s.a=[]; s.F=le(s.d+'/fala.json') or {'falas':[]}; s.V=le(s.d+'/verificacao.json'); s.T=[f['t'] for f in s.F['falas']]; s.h=hashlib.sha1('\n'.join(s.T).encode()).hexdigest()[:12]
    def x(s,c,m):
        if not c: s.e.append(m)
        return c
    def lote(s,nome): return [q for q in sorted(glob.glob(os.path.dirname(os.path.abspath(s.d))+'/*/'+nome)) if os.path.dirname(q)!=os.path.abspath(s.d)]
    # 1. cada afirmação pesquisada duas vezes, em sites diferentes
    def fatos(s):
        if not s.x(s.V,'falta verificacao.json: nenhuma afirmação foi conferida'): return
        V=s.V; tx='\n'.join(s.T); fx=V.get('fatos',[]); s.x(fx,'nenhum fato listado')
        for f in fx:
            n=f['afirmacao'][:60]; D={}
            for t in f['trechos']: s.x(t in tx,f'"{n}": o trecho "{t}" não está mais no roteiro')
            for k in('v1','v2'):
                v=f.get(k) or {}; D[k]={dominio(q['url']) for q in v.get('fontes',[])}
                s.x(D[k],f'"{n}": passada {k[1]} sem fonte'); s.x(v.get('busca'),f'"{n}": passada {k[1]} sem a busca usada')
                for q in v.get('fontes',[]): s.x(re.match(r'https?://[\w.-]+\.\w{2,}/\S+$',q['url']),f'"{n}": endereço inválido ou sem página: {q["url"]}'); s.x(len(q.get('diz',''))>=15,f'"{n}": falta escrever o que {q["url"]} diz')
                try: ida=(HOJE-datetime.date.fromisoformat(v['data'])).days; s.x(ida<=C['validade_dias'],f'"{n}": passada {k[1]} tem {ida} dias; pesquisar de novo'); s.x(ida>=0,f'"{n}": data no futuro')
                except(KeyError,ValueError): s.x(0,f'"{n}": passada {k[1]} sem data')
            r=D['v1']&D['v2']; s.x(not r,f'"{n}": site repetido nas duas passadas: {", ".join(r)}')
            s.x((f.get('v1')or{}).get('busca')!=(f.get('v2')or{}).get('busca'),f'"{n}": a segunda passada repetiu a mesma busca')
            s.x(f.get('veredito') in('confirmado','ajustado'),f'"{n}": veredito "{f.get("veredito")}" não pode ficar no roteiro')
            if f.get('contra'): s.x(f.get('por_que_vale'),f'"{n}": há fonte contra e falta dizer por que o trecho ainda vale')
        c=collections.Counter()
        for q in [s.d+'/verificacao.json']+s.lote('verificacao.json'):
            for f in le(q).get('fatos',[]): c.update({dominio(u['url']) for u in (f.get('v2')or{}).get('fontes',[])})
        t=sum(c.values())
        if t>=12:
            for d,k in c.items(): s.x(k/t<=C['max_site_na_2a_passada'],f'{d} aparece em {k} de {t} fontes da segunda passada do lote: variar os sites')
        cob=[t for f in fx for t in f['trechos']]+[t for q in V.get('calculos',[]) for t in q['trechos']]
        for q in V.get('calculos',[]): s.x(len(q.get('prova',''))>=20,f'cálculo sem prova: {q["trechos"]}'); [s.x(t in tx,f'cálculo: trecho "{t}" não está no roteiro') for t in q['trechos']]
        for q in V.get('livres',[]): s.x(q.get('tipo') in('cena','conselho','opiniao','chamada'),f'livre sem tipo: {q["trechos"]}'); [s.x(t in tx,f'livre: trecho "{t}" não está no roteiro') for t in q['trechos']]
        liv=[t for q in V.get('livres',[]) for t in q['trechos']]
        for i,l in enumerate(s.T): # frase por frase: nada passa sem classificação
            for fr in re.findall(r'[^.?!]+[.?!]*',l):
                fr=fr.strip()
                if len(pal(fr))<2: continue
                toca=lambda L:any(t in fr or fr in t for t in L)
                if not s.x(toca(cob) or toca(liv),f'fala {i+1}: "{fr}" não foi classificada (fato, cálculo ou livre)'): continue
                if re.search(C['absolutos'],fr,re.I) and not toca(cob): s.x(any(q.get('absoluto_ok') and any(t in fr or fr in t for t in q['trechos']) for q in V['livres']),f'fala {i+1}: "{fr}" usa palavra absoluta sem fonte')
                if re.search(num,fr,re.I) and not toca(cob): s.x(any(q.get('numero_ok') and any(t in fr or fr in t for t in q['trechos']) for q in V['livres']),f'fala {i+1}: "{fr}" tem número sem fonte nem conta')
    # 2. texto e lógica
    def roteiro(s):
        s.x(s.T,'fala.json sem falas')
        if not s.T: return
        s.x(len(pal(s.T[0]))<=C['max_palavras_abertura'],f'abertura com {len(pal(s.T[0]))} palavras (máximo {C["max_palavras_abertura"]})')
        s.x(re.search(r'[?!]$',s.T[-1]) or (s.V or {}).get('final_emenda'),'o final não pergunta nem emenda no começo (use "final_emenda" para explicar a emenda)')
        for i,l in enumerate(s.T):
            s.x(len(pal(l))<=C['max_palavras_fala'],f'fala {i+1} com {len(pal(l))} palavras (máximo {C["max_palavras_fala"]})')
            s.x(max(len(pal(q)) for q in re.split('[.?!:]',l))<=C['max_palavras_frase'],f'fala {i+1}: frase longa demais para ouvir')
            r=re.search(C['sem_glifo'],l); s.x(not r,f'fala {i+1}: a fonte não tem o caractere "{r and r.group()}"')
            for c in C['canone']:
                m=re.search(c['frase'],l,re.I)
                if m: s.x(m.group(1) in c['valores'],f'fala {i+1}: {c["nome"]} é {" ou ".join(c["valores"])}, o texto diz {m.group(1)}')
        s.x(len(set(s.T))==len(s.T),'fala repetida')
        G=lambda T:{' '.join(w[i:i+7]) for l in T for w in [[q.lower() for q in pal(l)]] for i in range(len(w)-6)}; g=G(s.T)
        for q in s.lote('fala.json'):
            o=[f['t'] for f in le(q)['falas']]; n=os.path.basename(os.path.dirname(q))
            for r in sorted(g&G(o))[:2]: s.x(0,f'frase igual à de {n}: "{r}"')
            s.x([q.lower() for q in pal(s.T[0])[:2]]!=[q.lower() for q in pal(o[0])[:2]],f'abre com as mesmas palavras de {n}')
        L=(s.V or {}).get('leitura') or {}
        for k,p in C['leitura'].items(): s.x(len(L.get(k,''))>=25,f'leitura sem resposta: {k} ({p})')
        s.x(L.get('texto')==s.h,f'o texto mudou depois da última leitura: reler tudo e rodar "carimbo" ({s.h})')
    # 3. voz
    def voz(s):
        D=le(s.d+'/tempos.json')
        if not s.x(D and os.path.exists(s.d+'/voz.wav'),'falta gerar a voz'): return
        s.x([w[1] for w in D['w']]==' '.join(s.T).split(),'a voz foi gerada com outro texto: rodar voz.py de novo')
        lo,hi=C['duracao']; s.x(lo<=D['d']<=hi,f'{D["d"]:.1f} s, fora de {lo} a {hi} s')
        t=[w[0] for w in D['w']]; s.x(all(b>=a for a,b in zip(t,t[1:])),'palavras fora de ordem no tempo')
        s.x(max(b-a for a,b in zip(t,t[1:]))<=C['max_pausa'],f'pausa maior que {C["max_pausa"]} s entre palavras'); v=len(t)/D['d']; s.x(C['ritmo'][0]<=v<=C['ritmo'][1],f'{v:.1f} palavras por segundo, fora de {C["ritmo"]}')
        dw=dur(s.d+'/voz.wav'); s.x(abs(dw-D['d'])<.15,f'voz.wav tem {dw:.1f} s e tempos.json diz {D["d"]:.1f}')
    # 4. a cena roda do começo ao fim
    def cena(s):
        if not s.x(os.path.exists(s.d+'/cena.js'),'falta cena.js'): return
        W={re.sub(r'\W','',w[1].lower()) for w in (le(s.d+'/tempos.json') or {'w':[]})['w']}
        for q in set(re.findall(r"(?:quando|depois)\('([^']+)'",open(s.d+'/cena.js').read())): s.x(re.sub(r'\W','',q.lower()) in W,f'a cena espera a palavra "{q}", que ninguém fala')
        r=subprocess.run(['node',os.path.join(AQ,'../../jogos/motor/render.cjs'),s.d,'ensaio'],capture_output=True,text=True); s.x(r.returncode==0 and 'ERRO' not in r.stderr,'a cena quebrou no ensaio: '+(r.stderr.strip()[-300:] or 'sem mensagem'))
    # 5. arquivo pronto, medido
    def final(s):
        f=s.d+'/final.mp4'; D=le(s.d+'/tempos.json')
        if not s.x(os.path.exists(f) and D,'falta final.mp4'): return
        for q in('fala.json','cena.js','voz.wav'):
            if os.path.exists(f'{s.d}/{q}'): s.x(os.path.getmtime(f)>=os.path.getmtime(f'{s.d}/{q}'),f'{q} mudou depois do vídeo: renderizar de novo')
        j=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-of','json',f],capture_output=True,text=True).stdout)['streams']; v=next(q for q in j if q['codec_type']=='video')
        s.x((v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'30/1'),f'formato {v["width"]}x{v["height"]} {v["r_frame_rate"]}'); s.x(any(q['codec_type']=='audio' for q in j),'sem áudio')
        s.x(abs(dur(f)-D['d'])<.2,f'vídeo com {dur(f):.1f} s e voz com {D["d"]:.1f} s'); s.x(C['duracao'][0]<=dur(f)<=C['duracao'][1],f'duração {dur(f):.1f} s')
        A=subprocess.Popen(['ffmpeg','-hide_banner','-nostats','-i',f,'-vn','-af','silencedetect=n=-50dB:d=0.6,loudnorm=I=-14:TP=-1.5:print_format=json','-f','null','-'],stderr=subprocess.PIPE,text=True)
        B=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-an','-vf',f'scale=108:192:flags=area,freezedetect=n=0.0004:d={C["max_parado"]},blackdetect=d=0.1:pix_th=0.06,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-','-f','null','-'],capture_output=True,text=True); a=A.communicate()[1]
        m=json.loads(a[a.rindex('{'):a.rindex('}')+1]); I,T=float(m['input_i']),float(m['input_tp']); s.x(abs(I+14)<=1,f'volume {I} LUFS (alvo -14)'); s.x(T<=-1,f'pico {T} dB'); s.x('silence_start' not in a,'silêncio seco de mais de 0,6 s')
        for q in re.findall(r'freeze_start: ([\d.]+)',B.stderr): s.x(0,f'imagem parada por mais de {C["max_parado"]} s a partir de {float(q):.1f} s')
        for q in re.findall(r'black_start:([\d.]+)',B.stderr): s.x(0,f'tela preta em {float(q):.1f} s')
        Y=[float(q) for q in re.findall(r'YAVG=([\d.]+)',B.stdout)]; s.x(len(Y)>100,'não consegui medir o brilho'); sub=[i/30 for i in range(2,len(Y)) if Y[i]-Y[i-2]>25 and Y[i-1]-Y[i-3 if i>2 else 0]<=25]
        for t in sub:
            if sum(t<=u<t+1 for u in sub)>3: s.x(0,f'mais de 3 clarões em 1 s perto de {t:.1f} s'); break
        s.a.append(f'{dur(f):.1f} s, {I} LUFS, pico {T} dB, {len(sub)} clarões')
    # 6. alguém olhou o vídeo final
    def olhar(s):
        O=le(s.d+'/olhar.json'); f=s.d+'/final.mp4'
        if not s.x(O and os.path.exists(f),'falta olhar.json: ver a folha de quadros do vídeo final e anotar'): return
        s.x(O.get('video')==sha(f),f'o vídeo mudou depois da revisão visual: olhar de novo ({sha(f)})'); s.x(len(O.get('vi',[]))>=C['min_notas_olhar'],f'menos de {C["min_notas_olhar"]} momentos anotados')
        for k,p in C['olhar'].items(): s.x(len(O.get('respostas',{}).get(k,''))>=15,f'revisão visual sem resposta: {k} ({p})')
        for q in O.get('corrigir',[]): s.x(0,'ainda por corrigir: '+q)
dur=lambda f:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout or 0)
sha=lambda f:hashlib.sha1(open(f,'rb').read()).hexdigest()[:12]
ORD=['fatos','roteiro','voz','cena','final','olhar']
def passa(d,gs,mudo=False):
    tudo=True
    for g in gs:
        p=P(d); getattr(p,g)(); ok=not p.e; tudo&=ok
        if not mudo or not ok: print(f'[{"PASSOU" if ok else "FECHADO"}] {g:8}{os.path.basename(p.d)}'+(''.join('  '+q for q in p.a)))
        for m in dict.fromkeys(p.e): print('    -',m)
    return tudo
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    d=sys.argv[1]; g=sys.argv[2] if len(sys.argv)>2 else 'tudo'
    if g=='carimbo':
        p=P(d); 
        if not p.V: sys.exit('falta verificacao.json')
        [print(i+1,l) for i,l in enumerate(p.T)]; p.V.setdefault('leitura',{})['texto']=p.h; json.dump(p.V,open(d.rstrip('/')+'/verificacao.json','w'),ensure_ascii=False,indent=1); sys.exit()
    gs=ORD if g=='tudo' else g.split(',')
    if set(gs)-set(ORD): sys.exit('portão desconhecido: '+g)
    ok=passa(d,gs)
    if ok and g in('tudo','olhar'):
        ok=ok if g=='tudo' else passa(d,ORD[:5],True)
        if ok: import shutil; shutil.copy(d.rstrip('/')+'/final.mp4',d.rstrip('/')+'/pronto.mp4'); print('liberado:',d.rstrip('/')+'/pronto.mp4')
    sys.exit(0 if ok else 1)
