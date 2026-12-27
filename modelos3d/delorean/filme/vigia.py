"""Cuida da placa NVIDIA entre um quadro e outro: espera esfriar, anota temperatura e memória, respeita o PAUSAR.txt"""
import subprocess, time, os
PAUSA, VOLTA, PARA = int(os.environ.get('TEMP_PAUSA', 76)), int(os.environ.get('TEMP_VOLTA', 66)), int(os.environ.get('TEMP_PARA', 84))
def le():
    """(temperatura °C, memória usada MB, uso %) ou None se não der para ler"""
    try: return tuple(int(float(x)) for x in subprocess.run(['nvidia-smi', '--query-gpu=temperature.gpu,memory.used,utilization.gpu', '--format=csv,noheader,nounits'], capture_output=True, text=True, timeout=15).stdout.splitlines()[0].split(','))
    except Exception: return None
def durante(pasta, corta, fim):
    """roda em paralelo ao render: lê a placa a cada 5 s e chama corta() se passar do limite de segurança"""
    while not fim.wait(5):
        m = le()
        if not m: continue
        with open(os.path.join(pasta, 'placa.csv'), 'a') as f: f.write(time.strftime('%H:%M:%S') + ',%d,%d,%d\n' % m)
        if m[0] >= PARA: print(f'\nPlaca a {m[0]} graus no meio do quadro. Parei por seguranca; deixe esfriar e abra de novo, que continua daqui.', flush=True); corta(); return
def cuida(pasta, descanso=.4):
    p = os.path.join(pasta, 'PAUSAR.txt')
    if os.path.exists(p): print('PAUSADO: apague o PAUSAR.txt para continuar', flush=True)
    while os.path.exists(p): time.sleep(3)
    m = le()
    if m is None: raise SystemExit('Nao consegui ler a temperatura da placa (nvidia-smi). Parei por seguranca.')
    if m[0] >= PARA: raise SystemExit(f'Placa a {m[0]} graus. Parei por seguranca; deixe esfriar e abra de novo, que continua daqui.')
    if m[0] >= PAUSA:
        print(f'Placa a {m[0]} graus: esperando baixar para {VOLTA}...', flush=True); t0 = time.time()
        while m and m[0] > VOLTA and time.time() - t0 < 600: time.sleep(5); m = le()
    time.sleep(descanso); return m
