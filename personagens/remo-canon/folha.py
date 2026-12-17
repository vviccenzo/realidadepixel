import sys, math, numpy as np
sys.path.insert(0, '/home/claude/remo')
from PIL import Image
import rig, remo, remo2, poses
from px import text, text_w, hx

NAMES = {'A': 'A  REFINADO FIEL', 'B': 'B  SILHUETA FORTE', 'C': 'C  MOLETOM + FONE', 'D': 'D  CRACHÁ DE COBAIA'}
NOTES = {'A': 'FRANJA EM 3 MECHAS, CINTURA JUSTA, BARBA VISÍVEL',
         'B': 'CABEÇA +22%, PONTAS AFIADAS, LÊ SÓ PELA SOMBRA',
         'C': 'CAPUZ ABAIXADO, CORDÕES BRANCOS, FONE LARANJA',
         'D': 'CABEÇA +14%, MECHA AZUL, CRACHÁ LARANJA NO PEITO'}
PAPER = hx('#d8ccb4'); INK = hx('#2a1e34'); GUIDE = hx('#bcae94'); ACC = hx('#a8403e')
W = 820; ROWH = 150; H = 40 + 4 * ROWH + 4
sh = np.zeros((H, W, 3), np.uint8); sh[:] = PAPER
lab = lambda s, x, y, c=INK, sc=1: text(sh, s, int(x), int(y), c, sc)

def paste(im, x, y, dst=None):
    dst = sh if dst is None else dst
    h, w = im.shape[:2]; reg = dst[y:y + h, x:x + w]; a = im[:reg.shape[0], :reg.shape[1], 3] > 0
    reg[a] = im[:reg.shape[0], :reg.shape[1], :3][a]

def night(w, h):
    t = np.zeros((h, w, 3), np.uint8)
    for y in range(h):
        t[y] = hx('#10142e') if y < h * 0.45 else hx('#1e2e5e') if y < h * 0.8 else hx('#2e1e36')
    t[int(h * 0.8):] = hx('#160c1c'); t[int(h * 0.8)] = hx('#2e1e36')
    for (x, y) in ((8, 6), (40, 12), (62, 4), (20, 30)):
        if x < w and y < h: t[y, x] = hx('#a8dcff')
    return t

def day(w, h):
    t = np.zeros((h, w, 3), np.uint8); t[:] = hx('#a8dcff'); t[int(h * 0.45):] = hx('#e0a47c')
    t[int(h * 0.8):] = hx('#bf8c5c'); return t

lab('REMO, O COBAIA: 4 CAMINHOS DE DESIGN', 6, 5, sc=2)
lab('PIXEL REAL, TELA = X4.', 6, 22); lab('TESTES NA ESCALA DO VÍDEO', 244, 20)
X_T = 214; X_E = 452
heads = [('FRENTE', 0.0), ('3/4', math.pi / 4), ('PERFIL', math.pi / 2)]

lab('NOITE', X_T + 22, 30); lab('DIA', X_T + 104, 30); lab('SÓ SOMBRA', X_T + 160, 30)
lab('NEUTRO', X_E + 6, 30); lab('SUSTO', X_E + 68, 30); lab('DERROTA', X_E + 124, 30); lab('SUSTO E DERROTA NO VÍDEO', X_E + 196, 30)
mini = []
lab('MINIATURA SEM ZOOM (COMO NO FEED):', X_E, 40 + 3 * ROWH + 82)
for r, v in enumerate('ABCD'):
    y0 = 40 + r * ROWH; b = remo2.make(v)
    if r: sh[y0 - 3, 4:W - 4:2] = GUIDE
    lab(NAMES[v], 6, y0 + 2, ACC, 1); lab(NOTES[v], 6, y0 + 140)
    for i, (nm, yaw) in enumerate(heads):
        im, _ = rig.render(dict(rig.POSE0), yaw, size=(70, 128), origin=(35, 4), build=b)
        paste(remo2.rim(im), 4 + i * 68, y0 + 10)
    # testes de legibilidade: pose do vídeo, escala 0,8
    pose = poses.KEY['PARADO']
    im, _ = rig.render(pose, math.pi / 2 * 0.62, size=(70, 112), origin=(35, 4), scale=0.8, build=b)
    imr = remo2.rim(im)
    for k, bg in enumerate((night(76, 118), day(76, 118))):
        t = bg.copy(); paste(imr if k == 0 else im, 3, 2, t)
        sh[y0 + 12:y0 + 130, X_T + k * 80:X_T + k * 80 + 76] = t
        if k == 0: mini.append(t)
    sil = np.zeros((118, 60, 3), np.uint8); sil[:] = hx('#e8dcc4')
    a = im[..., 3] > 0; s2 = sil[2:2 + 112, :70][:, :60]; s2[a[:, 5:65]] = INK
    sh[y0 + 12:y0 + 130, X_T + 160:X_T + 220] = sil
    # expressões
    for j, ex in enumerate(('neutro', 'susto', 'derrota')):
        hp = dict(rig.POSE0, expr=ex, head=({'neutro': (0, 0.1, 0), 'susto': (-0.2, 0, 0.05), 'derrota': (0.35, 0.15, -0.1)}[ex]))
        f, _ = rig.render(hp, 0.35, size=(58, 64), origin=(29, 32), scale=2.1, center=(0, 95), build=b)
        sh[y0 + 12:y0 + 78, X_E + j * 62 - 1:X_E + j * 62 + 59] = INK
        sh[y0 + 13:y0 + 77, X_E + j * 62:X_E + j * 62 + 58] = hx('#e8dcc4')
        paste(remo2.rim(f), X_E + j * 62, y0 + 13)
    # corpo inteiro no susto e na derrota, escala de vídeo
    for j, (ex, pn) in enumerate((('susto', 'ESQUIVA'), ('derrota', 'ACOMODAÇÃO'))):
        p = dict(poses.KEY[pn], expr=ex)
        im2, _ = rig.render(p, math.pi / 2 * 0.62, size=(80, 112), origin=(40, 4), scale=0.8, build=b)
        paste(remo2.rim(im2), X_E + 192 + j * 86, y0 + 18)
big = Image.fromarray(sh).resize((W * 4, H * 4), Image.NEAREST)
# miniatura 1:1 do feed (noite) no canto: como aparece num celular sem zoom
canvas = Image.new('RGB', (W * 4, H * 4 + 0)); canvas.paste(big, (0, 0))
cx = 4 * X_E; cy = 4 * (40 + 3 * ROWH + 84)
from PIL import ImageDraw
d = ImageDraw.Draw(canvas)
for k, t in enumerate(mini):
    im = Image.fromarray(t); canvas.paste(im, (cx + k * 82, cy + 40))
d.text((0,0),'');ImageDraw.Draw(canvas)
canvas.save('/home/claude/remo/folha-remo-variantes.png')
print(canvas.size)
