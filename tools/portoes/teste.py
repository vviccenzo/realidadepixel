"""Tenta burlar cada portão com um erro de cada vez. python3 tools/portoes/teste.py"""
import json,os,shutil,subprocess,sys,tempfile
A=os.path.dirname(os.path.abspath(__file__)); J=os.path.join(A,'../../jogos'); X='02-recarga'
def caso(nome,portao,espera,mexe,arq='verificacao.json'):
    with tempfile.TemporaryDirectory() as T:
        for d in sorted(os.listdir(J)):
            if d[:2].isdigit(): os.makedirs(f'{T}/{d}'); [shutil.copy(f'{J}/{d}/{f}',f'{T}/{d}/{f}') for f in('fala.json','verificacao.json','tempos.json')+(('voz.wav',) if d==X else ()) if os.path.exists(f'{J}/{d}/{f}')]
        f=f'{T}/{X}/{arq}'; D=json.load(open(f)); D=mexe(D) or D; json.dump(D,open(f,'w'),ensure_ascii=False)
        r=subprocess.run([sys.executable,A+'/portao.py',f'{T}/{X}',portao],capture_output=True,text=True); ok=(r.returncode==0 and espera is None) or (r.returncode==1 and espera is not None and espera in r.stdout)
        print('ok  ' if ok else 'FALHOU',nome); 
        if not ok: print(r.stdout[-600:],r.stderr[-600:])
        return ok
def p(*k):
    *a,u,v=k
    def g(D):
        q=D
        for i in a: q=q[i]
        q[u]=v
    return g
R=[
caso('texto bom passa','fatos,roteiro',None,lambda D:None),
caso('mesmo site nas duas passadas','fatos','site repetido',lambda D:p('fatos',0,'v2','fontes',0,'url','https://uk.pcgamer.com/outra/pagina')(D)),
caso('sem segunda passada','fatos','passada 2 sem fonte',p('fatos',1,'v2',{})),
caso('pesquisa velha','fatos','pesquisar de novo',p('fatos',0,'v1','data','2026-01-10')),
caso('mesma busca repetida','fatos','repetiu a mesma busca',lambda D:p('fatos',0,'v2','busca',D['fatos'][0]['v1']['busca'])(D)),
caso('endereço inventado','fatos','endereço inválido',p('fatos',0,'v1','fontes',0,'url','algum site')),
caso('fato não confirmado','fatos','não pode ficar',p('fatos',2,'veredito','duvidoso')),
caso('fonte contra sem explicação','fatos','falta dizer por que',p('fatos',0,'contra','x')),
caso('frase nova sem classificar','fatos','não foi classificada',lambda D:D['falas'].append(dict(t='A pistola nunca erra de longe.')),'fala.json'),
caso('número sem fonte','fatos','tem número sem fonte',lambda D:(D['falas'].append(dict(t='São 90 balas ao todo.')) or D),'fala.json') if 0 else caso('número marcado como opinião','fatos','tem número sem fonte',lambda D:(D['livres'].append(dict(tipo='opiniao',trechos=[D['fatos'][2]['trechos'].pop(0)])))),
caso('texto mudou depois da leitura','roteiro','texto mudou',lambda D:p('falas',3,'t',D['falas'][3]['t']+' Viu?')(D),'fala.json'),
caso('frase copiada de outro roteiro','roteiro','frase igual',lambda D:p('falas',5,'t','Congela de novo e pensa. Ele já vê o seu ombro, e você só vê parede.')(D),'fala.json'),
caso('abertura longa','roteiro','abertura com',p('falas',0,'t','Você sabia que '+'muita coisa '*9+'mudou?'),'fala.json'),
caso('mês trocado','roteiro','mês da recarga nova',lambda D:p('falas',1,'t',D['falas'][1]['t'].replace('março','abril'))(D),'fala.json'),
caso('leitura sem resposta','roteiro','leitura sem resposta: conta',p('leitura','conta','ok')),
caso('voz de outro texto','voz','outro texto',lambda D:p('falas',0,'t','Outra coisa aqui.')(D),'fala.json'),
caso('vídeo curto demais','voz','fora de 62',p('d',41.0),'tempos.json')]
V=J+'/01-quina'
if os.path.exists(V+'/final.mp4'): # vídeo estragado de propósito: congelado, preto e baixo
    with tempfile.TemporaryDirectory() as T:
        [shutil.copy(f'{V}/{f}',f'{T}/{f}') for f in('fala.json','tempos.json')]
        subprocess.run(['ffmpeg','-y','-v','error','-i',V+'/final.mp4','-vf',"scale=270:480,select='not(between(n,300,420))',fps=30,drawbox=enable='between(t,30,31)':color=black:t=fill",'-af','volume=-9dB','-preset','ultrafast',T+'/final.mp4'],check=True)
        o=subprocess.run([sys.executable,A+'/portao.py',T,'final'],capture_output=True,text=True).stdout
        for q in('formato','imagem parada','tela preta','volume'): R.append(q in o); print('ok  ' if q in o else 'FALHOU','vídeo estragado:',q)
else: print('sem final.mp4: teste de vídeo estragado não rodou')
print(sum(R),'de',len(R)); sys.exit(not all(R))
