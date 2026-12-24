"""Fábrica dos episódios: um motor só (_motor/), uma pasta por episódio (voz/roteiro.txt, cena.py, som.txt, ficha.json, grafia.json).

  python3 _motor/fabrica.py voz PASTA...            narração + tempos das palavras (words.json, scenes.json)
  python3 _motor/fabrica.py folha PASTA SAIDA.png t1 t2 ...   folha de contato de quadros soltos (ou N quadros iguais: n=21)
  python3 _motor/fabrica.py render PASTA            vídeo em 4 partes, checagens, mix, medição, cópia leve e capa; limpa os pesados
"""
import glob, json, os, pickle, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
M = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(M); VOZ = os.path.join(BASE, '..', 'tools', 'voz')
ENV = dict(os.environ, PYTHONPATH=M, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1')
def py(d, *a, **k):
    r = subprocess.run([sys.executable, *map(str, a)], cwd=d, env=ENV, capture_output=True, text=True)
    if r.returncode: sys.exit(f'{d}: {a}\n' + (r.stdout + r.stderr)[-1800:])
    return r.stdout.strip()
def prepara(d):
    """episódio montado pelo diretor: roteiro.txt -> voz/roteiro.txt, grafia.json, ficha.json e cena.py"""
    p = os.path.join(d, 'roteiro.txt')
    if not os.path.exists(p): return
    sys.path.insert(0, M); from diretor import le_roteiro, fala
    tx = open(p, encoding='utf-8').read(); cab, _ = le_roteiro(tx); os.makedirs(os.path.join(d, 'voz'), exist_ok=True); w = lambda f, c: open(os.path.join(d, f), 'w', encoding='utf-8').write(c)
    f = os.path.join(d, 'ficha.json'); fi = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}; fi['arquivo'] = cab['arquivo']; w('ficha.json', json.dumps(fi, ensure_ascii=False, indent=1)); w('voz/roteiro.txt', fala(tx)); w('grafia.json', json.dumps({a.strip().upper(): b.strip().upper() for a, b in (q.split('=') for q in cab.get('grafia', '').split(';') if q.strip())}, ensure_ascii=False))
    ex = os.path.join(d, 'extras.py'); w('cena.py', '"""montado pelo diretor a partir de roteiro.txt"""\nfrom diretor import *\n' + ('from extras import *\n' if os.path.exists(ex) else '') + 'dirige(); roda()\n')
def voz(d):
    prepara(d)
    v = os.path.join(d, 'voz'); a = [os.path.abspath(os.path.join(VOZ, 'voz_edge.py')), 'tts', 'roteiro.txt', '--rate=+15%', '--respiro', '0.35', '--cauda', '1.2', '--saida', 'voz.wav']
    if os.environ.get('HTTPS_PROXY'): a += ['--proxy', os.environ['HTTPS_PROXY']]
    for tenta in range(3):
        r = subprocess.run([sys.executable, *a], cwd=v, capture_output=True, text=True)
        if r.returncode == 0: break
    else: return f'{d}: FALHOU {(r.stdout + r.stderr)[-400:]}'
    for f in ('words.json', 'scenes.json'): shutil.copy(os.path.join(v, f), d)
    s = json.load(open(os.path.join(d, 'scenes.json'))); return f'{d}: {s["_end"]:.1f}s ' + ' '.join(f'{k}={x:.1f}' for k, x in s.items() if k != '_end')
def quadros(d, ts):
    shutil.rmtree(os.path.join(d, 'stills'), ignore_errors=True); g = [ts[i::4] for i in range(4) if ts[i::4]]
    with ThreadPoolExecutor(4) as p: list(p.map(lambda q: py(d, 'cena.py', '--frames', ','.join(map(str, q))), g))
def folha(d, saida, ts):
    from PIL import Image
    if ts and str(ts[0]).startswith('n='): n = int(ts[0][2:]); D = json.load(open(os.path.join(d, 'scenes.json')))['_end']; ts = [round((i + .5) * D / n, 2) for i in range(n)]
    quadros(d, ts); f = sorted(glob.glob(os.path.join(d, 'stills', 'f*.png'))); n = 7; c = Image.new('RGB', (n * 216, ((len(f) + n - 1) // n) * 300))
    for i, p in enumerate(f): c.paste(Image.open(p).resize((216, 384), 0).crop((0, 30, 216, 330)), (i % n * 216, i // n * 300))
    c.save(saida)
def testa(d):
    """checagens sem gerar vídeo"""
    with ThreadPoolExecutor(4) as p: list(p.map(lambda i: py(d, 'cena.py', '--testa', i, 4), range(4)))
    pickle.dump(sorted(sum((pickle.load(open(os.path.join(d, f't{i}.pkl'), 'rb')) for i in range(4)), []), key=lambda c: c['t']), open(os.path.join(d, 'video.pkl'), 'wb')); o = py(d, os.path.join(M, 'checks.py')); som(d)
    for f in [f't{i}.pkl' for i in range(4)] + ['video.pkl', 'musica.wav', 'sfx.wav']: os.path.exists(os.path.join(d, f)) and os.remove(os.path.join(d, f))
    return f'-- {d}: ' + ('TUDO 0' if re.sub(r'\s+', ' ', o) == 'safe 0 right 0 coll 0 watt 0' else o)
def som(d):
    r = ("import sys, re; from cena import *; from audio_base import montar; from eventos import eventos\n"
         "t = open('som.txt', encoding='utf-8').read(); S_ = re.search(r'^silencio (.*)$', t, re.M); t = re.sub(r'^silencio .*$', '', t, flags=re.M); EV = eventos(t)\n"
         "p = W(S_[1].strip(), 'placar') if S_ else None; montar(EV, [(p - .35, p - .05)] if p else [])")
    return py(d, '-c', r)
def render(d):
    nome = json.load(open(os.path.join(d, 'ficha.json')))['arquivo']; cortes = ['0', '26', '52', '78', 'END']; D = json.load(open(os.path.join(d, 'scenes.json')))['_end']
    q = D / 4; cortes = [round(q * i) for i in range(4)] + ['END']; v = os.path.abspath(os.path.join(VOZ, 'voz.py'))
    with ThreadPoolExecutor(5) as p:
        r = [p.submit(som, d)] + [p.submit(py, d, 'cena.py', cortes[i], cortes[i + 1], f'p{i}') for i in range(4)]; [x.result() for x in r]
    open(os.path.join(d, 'lista.txt'), 'w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(4)))
    subprocess.run('ffmpeg -y -v error -f concat -safe 0 -i lista.txt -c copy video.mp4', shell=True, cwd=d, check=True)
    pickle.dump(sum((pickle.load(open(os.path.join(d, f'p{i}.pkl'), 'rb')) for i in range(4)), []), open(os.path.join(d, 'video.pkl'), 'wb'))
    o = py(d, os.path.join(M, 'checks.py')); py(d, v, 'mix', '--voz', 'voz/voz.wav', '--musica', 'musica.wav', '--sfx', 'sfx.wav', '--musica-db', '-19', '--saida', 'mix.wav')
    py(d, v, 'mux', 'video.mp4', 'mix.wav', '--saida', nome + '.mp4'); o += '\n' + py(d, v, 'medir', nome + '.mp4').splitlines()[-1]
    subprocess.run(f'ffmpeg -v error -y -i {nome}.mp4 -c:v libx264 -preset fast -crf 15 -tune animation -pix_fmt yuv420p -af alimiter=limit=0.708:level=0 -c:a aac -b:a 160k -movflags +faststart leve.mp4 && ffmpeg -v error -y -ss 1.2 -i {nome}.mp4 -frames:v 1 -vf scale=270:480:flags=neighbor capa.png', shell=True, cwd=d, check=True)
    for f in glob.glob(os.path.join(d, 'p?.*')) + [os.path.join(d, x) for x in ('lista.txt', 'video.mp4', 'video.pkl', 'mix.wav', 'musica.wav', 'sfx.wav')]: os.path.exists(f) and os.remove(f)
    return f'== {d} {D:.0f}s leve {os.path.getsize(os.path.join(d, "leve.mp4")) / 1e6:.1f} MB\n{o}'
if __name__ == '__main__':
    c, a = sys.argv[1], [x.rstrip('/') for x in sys.argv[2:]]
    c != 'voz' and [prepara(d) for d in (a[:1] if c == 'folha' else a)]
    if c == 'voz':
        with ThreadPoolExecutor(3) as p: print('\n'.join(p.map(voz, a)))
    elif c == 'plano': [print(f'== {d}\n' + py(d, 'cena.py', 'plano')) for d in a]
    elif c == 'folha': folha(a[0], a[1], a[2:])
    elif c == 'testa': [print(testa(d), flush=True) for d in a]
    elif c == 'render': [print(render(d), flush=True) for d in a]
