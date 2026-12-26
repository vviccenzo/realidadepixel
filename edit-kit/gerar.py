#!/usr/bin/env python3
"""gerar.py: porta de entrada do gerador de videos.
  python gerar.py                    menu
  python gerar.py roteiro.txt        cria o video a partir de um arquivo de roteiro (no Windows: arraste o arquivo para o gerar.bat)
  python gerar.py todos              faz todos os videos cujo roteiro mudou depois do ultimo video pronto
  python gerar.py testar             confere o computador e mede a velocidade
Os videos prontos vao para a pasta prontos/. Um video por vez, com prioridade baixa, para o computador continuar usavel."""
import os,sys,re,glob,shutil,subprocess,time,unicodedata
K=os.path.dirname(os.path.abspath(__file__)); os.environ['PYTHONUTF8']='1'; WIN=os.name=='nt'
def roda(*a):
    k=dict(creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS) if WIN else {}
    return subprocess.run([sys.executable,K+'/edit.py',*a],**k).returncode==0
def abre(f):
    if WIN: os.startfile(f)
    else: print('  veja:',f)
def videos(): return sorted(os.path.basename(os.path.dirname(x)) for x in glob.glob(K+'/ep/*/roteiro.txt'))
def pendente(n):
    v=f'{K}/ep/{n}/{n}.mp4'; return not os.path.exists(v) or max(os.path.getmtime(x) for x in glob.glob(f'{K}/ep/{n}/*.*') if x.endswith(('.txt','.py')))>os.path.getmtime(v)
def escolhe(t='Qual video?'):
    V=videos()
    for i,n in enumerate(V,1): print(f"  {i} - {n}{'   (falta gerar)' if pendente(n) else ''}")
    r=input(t+' numero: ').strip(); return V[int(r)-1] if r.isdigit() and 0<int(r)<=len(V) else None
def rascunho(n):
    f=f'{K}/ep/{n}/rascunho.png'; ok=roda(n,'rascunho',f)
    if ok: abre(f)
    return ok
def final(n):
    if not roda(n,'final'): print(f'\n{n}: nao aprovado. Corrija o que aparece acima (as linhas com ERRO dizem a linha do roteiro) e gere de novo.'); return False
    os.makedirs(K+'/prontos',exist_ok=True); f=f'{K}/prontos/{n}.mp4'; shutil.copyfile(f'{K}/ep/{n}/{n}.mp4',f); print('\npronto:',f); return True
def novo(arq=None,nome=None):
    nome=nome or (os.path.splitext(os.path.basename(arq))[0] if arq else input('Nome do video: ')); n=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',nome.lower()).encode('ascii','ignore').decode()).strip('-').replace('-','_')
    if not n: return None
    if not os.path.exists(f'{K}/ep/{n}'): roda('novo',n)
    if arq and os.path.abspath(arq)!=os.path.abspath(f'{K}/ep/{n}/roteiro.txt'):
        t=open(arq,encoding='utf-8-sig').read(); d=f'{K}/ep/{n}/roteiro.txt'
        if os.path.exists(d) and open(d,encoding='utf-8').read()!=t: shutil.copyfile(d,d[:-4]+time.strftime('-antes-%Y%m%d-%H%M%S.bak'))
        open(d,'w',encoding='utf-8').write(t)
    return n
def todos():
    P=[n for n in videos() if pendente(n)]; print('para gerar:',', '.join(P) or 'nada, tudo em dia'); r={n:final(n) for n in P}
    if r: print('\nresumo: '+', '.join(f"{n} {'ok' if v else 'NAO APROVADO'}" for n,v in r.items()))
    return all(r.values())
def testar():
    ok=True
    for m,p in(('numpy','numpy'),('PIL','pillow'),('scipy','scipy'),('cv2','opencv-python-headless'),('edge_tts','edge-tts')):
        try: __import__(m)
        except ImportError: ok=False; print('FALTA',p)
    if not(shutil.which('ffmpeg') and shutil.which('ffprobe')): print('FALTA ffmpeg (com ffprobe)'); return False
    if not ok: return False
    sys.path.insert(0,K); import edit; c=edit.codificador(); print('bibliotecas e ffmpeg: ok'); print('processos ao mesmo tempo:',edit.PROC); print('video gravado por:','placa NVIDIA' if 'nvenc' in c else 'processador (a placa NVIDIA nao respondeu ao ffmpeg)')
    import numpy as np,cv2; t=time.time(); a=np.zeros((1920,1080,3),np.uint8)
    for _ in range(30): cv2.GaussianBlur(a,(0,0),11)
    print(f'desfoque de tela cheia: {(time.time()-t)/30*1000:.0f} ms'); return True
def menu():
    while True:
        print('\n=== GERADOR DE VIDEOS ===\n 1 - novo video (abre o roteiro de exemplo)\n 2 - rascunho: ver um quadro de cada cena (segundos)\n 3 - previa pequena\n 4 - VIDEO FINAL\n 5 - gerar todos os que faltam\n 6 - ver as cenas prontas\n 7 - testar o computador\n 0 - sair'); o=input('opcao: ').strip()
        if o in('0',''): return
        if o=='1':
            n=novo()
            if n: print('edite e salve o roteiro:',f'{K}/ep/{n}/roteiro.txt'); abre(f'{K}/ep/{n}/roteiro.txt')
        elif o in('2','3','4'):
            n=escolhe()
            if not n: continue
            if o=='2': rascunho(n)
            elif o=='3': roda(n,'previa') and abre(f'{K}/ep/{n}/{n}-previa.mp4')
            elif final(n): abre(f'{K}/prontos/{n}.mp4')
        elif o=='5': todos()
        elif o=='6': f=K+'/cenas-prontas.png'; roda('cenas',f) and abre(f)
        elif o=='7': testar()
if __name__=='__main__':
    a=sys.argv[1:]
    try:
        if not a: menu(); r=True
        elif a[0]=='testar': r=testar()
        elif a[0]=='todos': r=todos()
        elif a[0].endswith('.txt') and os.path.exists(a[0]): n=novo(a[0]); r=bool(n) and final(n)
        else: print(__doc__); r=False
    except (KeyboardInterrupt,EOFError): print('\nate logo'); r=True
    sys.exit(0 if r else 2)
