import math, numpy as np
from PIL import Image
import rig, rigsm, poses
from px import text, text_w, hx
SW, SH = 540, 470
sh = np.zeros((SH, SW, 3), np.uint8); sh[:] = hx('#d8ccb4')
INK = hx('#2a1e34'); GUIDE = hx('#bcae94'); ACC = hx('#d8402e')
def paste(im, x, y):
    a = im[..., 3] > 0; h, w = im.shape[:2]
    reg = sh[y:y+h, x:x+w]; a = a[:reg.shape[0], :reg.shape[1]]
    reg[a] = im[:reg.shape[0], :reg.shape[1], :3][a]
lab = lambda s, x, y, c=INK, sc=1: text(sh, s, x, y, c, sc)
lab('SUPERSOLDADO + RECRUTA: FOLHA V2', 6, 5, sc=2)
lab('ARTE EM PIXEL REAL (TELA = X4). RECRUTA 1,75 M = 108 PX. SOLDADO 2,3 M = X1,3.', 6, 22)
Y0 = 34; H = 170; ground = Y0 + H - 6
for k in range(9):
    y = int(round(ground - k * 19.6)); sh[y, 4:SW-4:2] = GUIDE
views = (('FRENTE', 0.0), ('3/4', math.pi/4), ('PERFIL', math.pi/2))
for i, (nm, yaw) in enumerate(views):
    im, _ = rig.render(rig.POSE0, yaw, size=(110, H), origin=(55, 6), scale=1.3, build=rigsm.armored)
    paste(im, 2 + i * 100, Y0); lab(nm, 2 + i*100 + 55 - text_w(nm)/2, Y0 + H + 2)
for i, (nm, yaw) in enumerate(views):
    im, _ = rig.render(rig.POSE0, yaw, size=(80, H), origin=(40, 6), build=rigsm.recruit)
    paste(im, 310 + i * 70, Y0); lab(nm, 310 + i*70 + 40 - text_w(nm)/2, Y0 + H + 2)
lab('SUPERSOLDADO', 110, Y0 - 1, ACC); lab('RECRUTA', 370, Y0 - 1, ACC)
Y1 = Y0 + H + 14
for i, nm in enumerate(poses.KEY):
    im, _ = rig.render(poses.KEY[nm], math.pi/2*0.62, size=(90, 150), origin=(45, 6), scale=1.3, build=rigsm.armored)
    paste(im, i * 88, Y1); lab(nm, i*88 + 45 - text_w(nm)/2, Y1 + 151)
Y2 = Y1 + 164
face, _ = rig.render(rig.POSE0, 0.45, size=(100, 70), origin=(50, 35), scale=3.0, center=(0, 91), build=rigsm.armored)
paste(face, 6, Y2)
face2, _ = rig.render(rig.POSE0, 0.45, size=(100, 70), origin=(50, 35), scale=3.0, center=(0, 91), build=rigsm.recruit)
paste(face2, 280, Y2); lab('ROSTO DO RECRUTA', 386, Y2 + 4)
for j, s in enumerate(['AZUL + AÇO', 'PEITORAL EM V', 'OMBREIRA ANGULAR', 'VISOR LARANJA EM FAIXA', 'CÉLULA FINA + CABO', 'CORPO MAIS PESADO']):
    lab(s, 112, Y2 + 4 + j * 9, INK)
Image.fromarray(sh).resize((SW*4, SH*4), Image.NEAREST).save('/home/claude/folha-modelo-supersoldado-v2.png')
