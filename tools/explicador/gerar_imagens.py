"""gera as imagens da página explicativa a partir do episódio titanic (rodar dentro de episodes-2d/titanic)"""
import sys, os, json, math; sys.path.insert(0, os.getcwd()); sys.argv = ['x']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')
import numpy as np
from PIL import Image
import ep_titanic as T, comum as C, epsm as E, ep, novo as N, rig, remo
def salvar(a, n, z=2): Image.fromarray(np.repeat(np.repeat(a, z, 0), z, 1)).convert('P', palette=Image.ADAPTIVE, colors=128).save(f'{OUT}/{n}.png', optimize=True)
# 1) um quadro desmontado: fotografa a imagem depois de cada passo do desenho
def desmonta(t):
    fotos = []
    def espia(mod, nome, rot):
        f = getattr(mod, nome)
        def g(img, *a, **k):
            r = f(img, *a, **k); alvo = r if isinstance(r, np.ndarray) and r.shape == img.shape else img
            fotos.append((rot, alvo.copy())); return r
        setattr(mod, nome, g); return lambda: setattr(mod, nome, f)
    volta = [espia(T, 'deitado', 'boneco'), espia(T, 'painel', 'painel'), espia(T, 'na_borda', 'remo'), espia(T, 'agua', 'agua'), espia(T, 'gelos', 'gelo'), espia(C, 'putc', 'personagem'),
             espia(N, 'punch', 'zoom'), espia(ep, 'watt', 'watt'), espia(E, 'title', 'titulo'), espia(E, 'subtitles', 'legenda'), espia(ep, 'quantize', 'paleta')]
    T.frame(t)
    for v in volta: v()
    return fotos
t = 1.0
print([r for r, _ in desmonta(t)])
salvar(T.BG['noite'], 'c0')
for i, (r, im) in enumerate([f for f in desmonta(t) if f[0] != 'personagem']): salvar(im, f'c{i+1}'); print(i + 1, r)
# 2) o Remo por etapas: esqueleto, peças, tons
pose = C.POINT; yaw = E.YAW; sc = 1.9; WH = (190, 250); og = (95, 8)
im, info = rig.render(pose, yaw, size=WH, origin=og, scale=sc, build=remo.remo)
def fundo(i, cor='#d8f0f8'):
    b = np.zeros(i.shape[:2] + (3,), np.uint8); b[:] = ep.hx(cor); m = i[..., 3] > 0; b[m] = i[..., :3][m]; return b
salvar(fundo(im), 'r3')
L, J = remo.remo(pose); rot = rig.roty(yaw); vazio = np.zeros((WH[1], WH[0], 3), np.uint8); vazio[:] = ep.hx('#d8f0f8')
import inspect
pr = lambda p: ((rig.roty(-yaw) @ p) if False else (R_ @ p))
for cand in (rig.roty(yaw), rig.roty(-yaw)):          # descobre o sentido da projeção usado no render
    R_ = cand; q = R_ @ J['wrL']
    if abs(q[0] - (info['wrL'][0] - og[0])) < .6: break
def P2(p): q = R_ @ p; return og[0] + q[0] * sc, WH[1] - og[1] - q[1] * sc
esq = vazio.copy()
for a, b in [('pelvis', 'chest'), ('chest', 'neck'), ('neck', 'head')] + [(x + s, y + s) for s in 'LR' for x, y in (('sh', 'el'), ('el', 'wr'), ('hp', 'kn'), ('kn', 'an'))] + [('shL', 'shR'), ('hpL', 'hpR')]:
    ep.line(esq, *P2(J[a]), *P2(J[b]), ep.hx('#1f5f94'), 3)
for k in ('pelvis', 'chest', 'neck', 'head', 'shL', 'shR', 'elL', 'elR', 'wrL', 'wrR', 'hpL', 'hpR', 'knL', 'knR', 'anL', 'anR'): x, y = P2(J[k]); ep.disc(esq, x, y, 4, ep.hx('#d83a3a'), ep.hx('#143c6a'))
salvar(esq, 'r1')
velho = dict(rig.MAT); pal = ['#e07a44', '#3e62b0', '#58a070', '#d0a040', '#a05a90', '#6fb0d8', '#c04848', '#7a6ab0']; nomes = [m for m, _ in L]
def peca(P):                                       # cada peça com a própria cor, sem luz
    LL, JJ = remo.remo(P); out = []
    for i, (m, f) in enumerate(LL): n = f'q{i}'; rig.MAT[n] = np.stack([ep.hx(pal[i % 8])] * 4); out.append((n, f))
    return out, JJ
im2, _ = rig.render(pose, yaw, size=WH, origin=og, scale=sc, build=peca); salvar(fundo(im2), 'r2'); print('peças do Remo:', len(L))
Image.fromarray(np.stack([ep.hx(c) for c in ep.BASE])[None]).resize((len(ep.BASE) * 8, 8), 0).save(f'{OUT}/pal.png'); print('cores', len(ep.BASE), list(ep.BASE))
print(json.dumps(dict(chunks=[[round(a, 2), round(b, 2), [w['txt'] for w in c]] for a, b, c in E.CHUNKS if a < 12.5]), ensure_ascii=False))
print('eventos'); 
