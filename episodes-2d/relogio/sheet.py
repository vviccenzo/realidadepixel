import math, numpy as np
from PIL import Image
import rig, rigsm, aliens, poses
from px import text, text_w, hx
SW, SH = 560, 490
sh = np.zeros((SH, SW, 3), np.uint8); sh[:] = hx('#d8ccb4')
INK = hx('#2a1e34'); ACC = hx('#d8402e'); GUIDE = hx('#bcae94')
def paste(im, x, y):
    a = im[..., 3] > 0; h, w = im.shape[:2]
    reg = sh[y:y+h, x:x+w]; a = a[:reg.shape[0], :reg.shape[1]]
    reg[a] = im[:reg.shape[0], :reg.shape[1], :3][a]
def sil(im, x, y):
    a = im[..., 3] > 0; h, w = im.shape[:2]; reg = sh[y:y+h, x:x+w]; reg[a[:reg.shape[0], :reg.shape[1]]] = INK
lab = lambda s, x, y, c=INK, sc=1: text(sh, s, x, y, c, sc)
R = lambda b, P, yaw, size, origin, scale=1.0, center=None: rig.render(P, yaw, size=size, origin=origin, scale=scale, center=center, build=b)[0]
lab('O RELÓGIO: PERSONAGENS E BICHOS', 6, 5, sc=2)
lab('DESIGN PRÓPRIO. ARTE EM PIXEL REAL (TELA = X4). LINHA DO CHÃO = MESMA ESCALA.', 6, 22)
Y0 = 36
# recruta com relógio
for i, (nm, yaw) in enumerate((('FRENTE', 0.0), ('3/4', math.pi / 4), ('PERFIL', math.pi / 2))):
    paste(R(aliens.recruit_w, rig.POSE0, yaw, (80, 130), (40, 4)), 4 + i * 66, Y0)
    lab(nm, 4 + i * 66 + 40 - text_w(nm) / 2, Y0 + 132)
lab('RECRUTA + RELÓGIO', 60, Y0 + 142, ACC)
# close do relógio
w = R(aliens.watch_big, {}, 0.5, (90, 90), (45, 45), scale=4.0)
w = rig.render({'glow': 1.0, 'blink': False}, -0.45, size=(96, 96), origin=(48, 48), scale=4.2, build=aliens.watch_big)[0]
paste(w, 212, Y0 + 4); lab('RELÓGIO', 236, Y0 + 104, ACC)
for j, s in enumerate(['BRACELETE QUADRADO', 'CINZA-CHUMBO', 'TELA ÂMBAR', 'BOTÃO LATERAL']):
    lab(s, 316, Y0 + 20 + j * 10)
# silhuetas do gancho
Y1 = Y0 + 150
lab('SILHUETAS QUE PISCAM NO GANCHO', 316, Y0 + 70, ACC)
# 4 alienígenas
P34 = math.pi / 2 * 0.62
al = [('FOGO', aliens.ember, poses.KEY['AÇÃO'], 1.0, 'CARAPAÇA DE BESOURO'), ('VELOZ', aliens.swift, poses.KEY['PASSO'], 1.0, 'CORPO DE GUEPARDO'),
      ('4 BRAÇOS', aliens.multiarm, rig.POSE0, 1.0, 'RECRUTA + 2 BRAÇOS ROBÔ'), ('GIGANTE', aliens.stoneman, poses.KEY['PARADO'], 1.25, 'PEDRA E MUSGO')]
for i, (nm, b, P, sc, note) in enumerate(al):
    im = R(b, P, [P34, P34, 0.55, 0.7][i], (130, 170), (65, 4), scale=sc)
    x = i * 136 + 2
    paste(im, x, Y1)
    lab(nm, x + 65 - text_w(nm, 2), Y1 + 172, INK, 2)
    lab(note, x + 65 - text_w(note) / 2, Y1 + 190)
    # silhueta pequena ao lado do relógio
    small = R(b, P, [P34, P34, 0.55, 0.7][i], (60, 80), (30, 2), scale=0.45 * sc)
    sil(small, 316 + i * 58, Y0 + 82)
# bichos reais
Y2 = Y1 + 202
lab('BICHOS DE VERDADE', 6, Y2 - 2, ACC)
paste(R(aliens.beetle, {'jet': 1.0}, math.pi / 2 * 0.85, (120, 70), (60, 4), scale=2.6), 0, Y2 + 10); lab('BESOURO (JATO 100 °C)', 14, Y2 + 84)
paste(R(aliens.cheetah, {'t': 0.3}, math.pi / 2 * 0.8, (150, 80), (75, 4), scale=1.6), 130, Y2 + 4); lab('GUEPARDO', 180, Y2 + 84)
paste(R(aliens.chrysalis, {}, 0.3, (60, 80), (30, 4), scale=1.8), 300, Y2 + 4); lab('CRISÁLIDA', 300, Y2 + 84)
Image.fromarray(sh).resize((SW * 4, SH * 4), Image.NEAREST).save('/home/claude/folha-personagens-relogio.png')
