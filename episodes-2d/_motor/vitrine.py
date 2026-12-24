"""folha com tudo o que o diretor sabe desenhar:  cd PASTA && PYTHONPATH=../_motor python3 ../_motor/vitrine.py objetos|cenarios|poses saida.png"""
import sys, traceback; from PIL import Image
sys.argv, (q, out, *SO) = ['v'], sys.argv[1:]
from diretor import *; from diretor import _LER; import catalogo as CT
T = []
if q == 'cenarios':
    for n, f in CT.CENARIOS.items():
        try: T.append((n, f()[140:400]))
        except Exception as e: print('CENARIO', n, repr(e)[:150])
else:
    L = [(k, v) for k, v in CT.CAT.items() if not SO or k in SO] if q == 'objetos' else [(p, None) for p in re.findall(r"'([\w-]+)': lambda", _LER(CT.__file__))]; F = CT.f_liso('#1c2c4c', (112, 140, 176), (92, 104, 132), (110, 124, 150))
    for n, c in L:
        im = F.copy()
        try:
            if c: k = 1.3 if c.fixo else min(1.5, 230 / c.w, 190 / c.h); c.f(im, 118 if not c.fixo else 135, GROUND if c.chao or c.fixo else 244, 3.3, 2.2, 1. if c.fixo else k, *c.arg)
            else: s = Q(3.3, (255, 210, 60)); s.img = im; s.base = F; s.k = 'x'; x = Item('ator', 'remo', 0, (), dict(pose=n)); x.c = CT.dims(x); x.x = [118, 118]; CT.ator(s, x, 118, GROUND if x.c.chao else 246, 3.3, 2.2, 1., 1.5)
        except Exception as e: print('ERRO', n, traceback.format_exc()[-260:])
        texto(im, n.upper(), 135, 376, 'white', 2); T.append((n, im[140:400]))
c = 10; o = Image.new('RGB', (c * 190, (len(T) + c - 1) // c * 183))
for i, (n, a) in enumerate(T): o.paste(Image.fromarray(a).resize((189, 182), 0), (i % c * 190, i // c * 183))
o.save(out); print(len(T))
