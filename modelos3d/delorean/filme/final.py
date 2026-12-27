"""Versão final da curta "88" na placa do usuário. Chamado pelo RENDERIZAR.bat. Um quadro por vez, com temperatura vigiada; retoma de onde parou."""
import os, sys, subprocess, threading, time, re, hashlib, zipfile, urllib.request
AQ = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(AQ); Q = os.path.join(BASE, 'quadros'); os.makedirs(Q, exist_ok=True); sys.path.insert(0, AQ)
LARG, AM = os.environ.get('LARGURA', '1080'), os.environ.get('AMOSTRAS', '64'); SEM = os.environ.get('SEM_PLACA')       # SEM_PLACA=1 só para testar o script
DUR = [60, 36, 36, 36, 48, 24, 72, 60, 60, 11, 8, 8, 7, 7, 7, 12, 24, 84]; INI = [sum(DUR[:i]) for i in range(len(DUR))]
TESTE = {0: 40, 2: 20, 4: 40, 7: 45, 8: 50, 17: 40}      # corte: quadro; os outros cortes usam o tempo do parecido
IGUAL = {1: 0, 3: 8, 5: 4, 6: 4, 9: 8, 10: 4, 11: 4, 12: 7, 13: 8, 14: 4, 15: 4, 16: 8}
EC = 'effectcraft-0.26.0-windows-x64-portable'; SHA = 'f644a1b66f91051e338f01370fb05932f6115dbfefb197f82d8fa6afa5bea20d'
feito = lambda c=None: len([1 for n in (range(600) if c is None else range(INI[c], INI[c] + DUR[c])) if os.path.exists(os.path.join(Q, f'q{n:05d}.png'))])
hm = lambda s: f'{int(s // 3600)} h {int(s % 3600 // 60):02d} min' if s >= 3600 else f'{int(s // 60)} min {int(s % 60):02d} s'
def roda(corte, faixa=None, conta=None):
    """um corte por processo: a memória da placa é liberada no fim de cada um"""
    a = [sys.executable, os.path.join(AQ, 'animar.py'), Q, str(corte), LARG, AM, '1'] + ([faixa] if faixa else []); env = {**os.environ, 'PYTHONUTF8': '1'}
    if not SEM: env.setdefault('GPU', 'OPTIX')
    T = []; fim = []; p = subprocess.Popen(a, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', env=env)
    acabou, quente = threading.Event(), []
    if not SEM: import vigia; threading.Thread(target=vigia.durante, args=(BASE, lambda: (quente.append(1), p.terminate()), acabou), daemon=True).start()
    try:
        for l in p.stdout:
            fim = (fim + [l])[-25:]; m = re.match(r'PRONTO .* ([\d.]+)s', l)
            if m: T.append(float(m[1])); conta and conta(T[-1])
            elif 'laca' in l or 'PAUSADO' in l: print('\n' + l.strip(), flush=True)
    except KeyboardInterrupt: p.terminate(); p.wait(); print('\nParado. Abra de novo para continuar.'); sys.exit(1)
    acabou.set(); ruim = p.wait()
    if quente: sys.exit(1)
    if ruim: print('\nDeu erro. Me mande este texto:\n' + ''.join(fim)); sys.exit(1)
    return T
def baixa_editor():
    if os.name != 'nt' or os.path.exists(os.path.join(AQ, EC, 'effectcraft-cli.exe')): return
    print('Baixando o EffectCraft...'); z = os.path.join(AQ, 'ec.zip'); urllib.request.urlretrieve(f'https://github.com/storytold/effectcraft/releases/download/v0.26.0/{EC}.zip', z)
    if hashlib.sha256(open(z, 'rb').read()).hexdigest() != SHA: os.remove(z); raise SystemExit('O download do EffectCraft veio diferente do oficial. Parei.')
    zipfile.ZipFile(z).extractall(AQ); os.remove(z)
def main():
    if os.name == 'nt':       # prioridade abaixo do normal, para o computador continuar usavel; os processos filhos herdam
        import ctypes; k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p; k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()), 0x4000)
    if not SEM:
        import vigia; m = vigia.le()
        if not m: raise SystemExit('Nao achei a placa NVIDIA (nvidia-smi). Atualize o driver e tente de novo.')
        print(f'Placa: {m[0]} graus, {m[1]} MB em uso. Limites: pausa a {vigia.PAUSA}, volta a {vigia.VOLTA}, para tudo a {vigia.PARA}.')
        if m[1] > 4000: print('AVISO: a placa ja esta com bastante memoria ocupada. Feche jogos, Blender e navegador antes.')
    baixa_editor(); tt = os.path.join(BASE, 'tempos.txt'); t = {}
    if os.path.exists(tt): t = {int(a): float(b) for a, b in (l.split() for l in open(tt))}
    if feito() < 600:
        falta = [c for c in TESTE if c not in t]
        if falta:
            print('\nTESTE: alguns quadros para medir o tempo. O primeiro demora mais (a placa prepara o programa).')
            for i, c in enumerate(falta):
                f = TESTE[c]
                for n in (f, f + 1):
                    x = os.path.join(Q, f'q{INI[c] + n:05d}.png')
                    if os.path.exists(x): os.remove(x)
                T = roda(c, f'{f}-{f + 1}'); t[c] = T[-1] + .4; print(f'  {i + 1}/{len(falta)}: {T[-1]:.1f} s por quadro', flush=True)
            open(tt, 'w').write(''.join(f'{a} {b}\n' for a, b in t.items()))
        est = sum((DUR[c] - feito(c)) * t[c if c in t else IGUAL[c]] for c in range(18)); print(f'\nFaltam {600 - feito()} quadros. Tempo estimado: {hm(est)} (mais pausas para esfriar).\nDa para parar quando quiser (Ctrl+C ou fechar a janela) e continuar depois.')
        if not os.environ.get('SIM') and input('Comecar agora? (S/N) ').strip().lower()[:1] != 's': return
        t0 = time.time(); n0 = feito(); marca = [0]
        def conta(_):
            marca[0] += 1; k = n0 + marca[0]; g = '' if SEM else ' | {} graus, {} MB'.format(*(vigia.le() or ('?', '?'))[:2]); print(f'\r{k}/600 | falta {hm((600 - k) * (time.time() - t0) / marca[0])}{g}      ', end='', flush=True)
        for c in range(18):
            if feito(c) < DUR[c]: roda(c, None, conta)
        if feito() < 600: raise SystemExit('\nFaltaram quadros. Abra de novo.')
    print('\nQuadros prontos. Montando no EffectCraft (alguns minutos)...'); out = os.path.join(BASE, 'delorean-88.mp4')
    subprocess.run([sys.executable, os.path.join(AQ, 'editar.py'), Q, os.path.join(AQ, 'som.wav'), out, LARG], check=True); print('\nPRONTO: ' + out)
main()
