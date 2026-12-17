"""folha de modelo: Remo ninja, patinadora e os estágios do giro."""
import math, numpy as np
from PIL import Image
import epT, rig
from px import text, hx
from epT import ninja, skater, ARMS_OUT, SKATE, IDLE, P, funnel, speedlines, dizzy
SW, SH = 560, 330
sh = np.zeros((SH, SW, 3), np.uint8); sh[:] = hx('#d8ccb4')
INK = hx('#2a1e34'); ACC = hx('#d8402e'); GUIDE = hx('#bcae94'); K = epT.K
def paste(im, x, y):
    a = im[..., 3] > 0; h, w = im.shape[:2]; reg = sh[y:y+h, x:x+w]; a = a[:reg.shape[0], :reg.shape[1]]
    reg[a] = im[:reg.shape[0], :reg.shape[1], :3][a]
lab = lambda s, x, y, c=INK, sc=1: text(sh, s, x, y, c, sc)
R = lambda b, p, yaw, scale=1.0: rig.render(p, yaw, size=(90, 120), origin=(45, 4), scale=scale, build=b)[0]
lab('O GIRO NINJA: PERSONAGENS E ESTÁGIOS', 6, 5, sc=2)
lab('DESIGN PRÓPRIO. REMO DE NINJA = ROUPA PRETA DE SEMPRE + FAIXA VERMELHA.', 6, 22)
Y = 36; P34 = math.pi / 2 * 0.62
for i, (b, p, yaw, nm) in enumerate([(ninja, IDLE, P34, 'REMO NINJA 3/4'), (ninja, IDLE, 0.0, 'FRENTE'), (ninja, IDLE, math.pi, 'COSTAS'),
                                     (skater, IDLE, P34, 'PATINADORA'), (skater, SKATE, 0.3, 'PIRUETA')]):
    paste(R(b, p, yaw), 6 + i * 110, Y); lab(nm, 10 + i * 110, Y + 122)
sh[Y + 116, 4:SW - 4:2] = GUIDE
Y2 = 180
lab('ESTÁGIOS DO GIRO', 6, Y2 - 12, ACC, 1)
stages = ['1 HUMANO', '2 GIRANDO', '3 TORNADO', '4 TONTURA']
sway = 0.25
DZ = P(chest=(0.1, sway, 0.25 * sway), head=(0.2, -sway, 0.3), armL=(0.4, 1.0, 0.5), armR=(0.3, 0.9, 0.6), legL=(0.2, 0.25, 0.3), legR=(-0.2, 0.25, 0.3))
for i, nm in enumerate(stages):
    x0 = 6 + i * 138; cell = np.zeros((130, 130, 3), np.uint8); cell[:] = hx('#2e1e36')
    pose = [IDLE, ARMS_OUT, ARMS_OUT, DZ][i]
    if i == 2: funnel(cell, 65, 124, 110, 46, 0.3, K['b2'], K['b4'], wbot=18)
    im = R(ninja, pose, [P34, 1.2, 2.4, P34][i])
    a = im[..., 3] > 0; ys = np.nonzero(a.any(1))[0]; bot = ys.max()
    oy = 124 - bot; reg = cell[max(0, oy):oy + 120, 20:110]; aa = a[max(0, -oy):max(0, -oy) + reg.shape[0], :reg.shape[1]]
    reg[aa] = im[max(0, -oy):max(0, -oy) + reg.shape[0], :reg.shape[1], :3][aa]
    if i == 1: speedlines(cell, 65, 118, 80, 0.2, K['white'])
    if i == 3: dizzy(cell, 65, oy + ys.min() - 4, 0.4, hx('#ffb040'))
    sh[Y2:Y2 + 130, x0:x0 + 130] = cell; lab(nm, x0 + 4, Y2 + 134, INK, 2)
Image.fromarray(sh).resize((SW * 4, SH * 4), Image.NEAREST).save('/home/claude/entregas/tornado-folha.png'); print('ok')
