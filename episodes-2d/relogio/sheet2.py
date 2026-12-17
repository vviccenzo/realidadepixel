import math, numpy as np
from PIL import Image
import rig, aliens, aliens2, aliens3, poses
from px import text, text_w, hx
SW, SH = 560, 660
sh = np.zeros((SH, SW, 3), np.uint8); sh[:] = hx('#d8ccb4')
INK = hx('#2a1e34'); ACC = hx('#d8402e'); GUIDE = hx('#bcae94')
def paste(im, x, y):
    a = im[..., 3] > 0; h, w = im.shape[:2]; reg = sh[y:y+h, x:x+w]; a = a[:reg.shape[0], :reg.shape[1]]
    reg[a] = im[:reg.shape[0], :reg.shape[1], :3][a]
lab = lambda s, x, y, c=INK, sc=1: text(sh, s, x, y, c, sc)
R = lambda b, P, yaw, size, origin, scale=1.0: rig.render(P, yaw, size=size, origin=origin, scale=scale, build=b)[0]
lab('ALIENÍGENAS + TENTATIVA DE TRANSFORMAÇÃO', 6, 5, sc=2)
lab('DESIGN PRÓPRIO. CADA LINHA: HUMANO -> MEIO CAMINHO -> ALIENÍGENA -> O QUE ACONTECE DE VERDADE.', 6, 22)
P34 = math.pi / 2 * 0.62
ROWS = [('ember', 'ÍGNEO', 'FOGO. 3 OLHOS, CARAPAÇA', 'SÓ SAI FUMAÇA', 1.0, poses.KEY['AÇÃO']),
        ('swift', 'CORISCO', 'VELOZ. JOELHO INVERTIDO', 'FICA NA METADE', 1.0, poses.KEY['PASSO']),
        ('quad', 'QUADRIMANO', '4 BRAÇOS. 4 OLHOS', 'POLEGAR DE ROBÔ', 1.0, rig.POSE0),
        ('stone', 'COLOSSO', 'GIGANTE. FENDA ACESA', '13 T: SEM MASSA', 1.35, poses.KEY['PARADO'])]
Y = 36
for kind, nm, note, real, sc, P in ROWS:
    H = 150 if sc > 1 else 124
    ground = Y + H
    sh[ground - 3, 4:SW - 4:2] = GUIDE
    yaw = P34 if kind != 'quad' else 0.55
    paste(R(aliens.recruit_w, rig.POSE0, yaw, (80, H), (40, 4)), 4, Y)
    if kind == 'swift': paste(R(aliens3.corisco_mid, aliens3.CORISCO_RUN, P34, (100, H), (50, 4)), 84, Y)
    elif kind == 'quad': paste(R(aliens3.quad_mid, aliens3.QUAD_POSE, 0.35, (100, H), (50, 4)), 84, Y)
    else: paste(R(aliens2.mid(kind), P if kind != 'stone' else rig.POSE0, yaw, (100, H), (50, 4), 1.0 + (sc - 1) * 0.5), 84, Y)
    if kind == 'swift': paste(R(aliens3.corisco, dict(ph=0.0), P34, (140, H), (70, 4), 1.1), 178, Y)
    elif kind == 'quad': paste(R(aliens3.quadrimano, aliens3.QUAD_POSE, 0.3, (140, H), (70, 4), 1.05), 178, Y)
    else: paste(R(aliens2.FULL[kind], P, 0.4, (130, H), (65, 4), sc), 182, Y)
    for x in (82, 180):
        for k in range(3): sh[Y + H // 2 - 1 + k, x - 4 + k:x + 2 - k] = ACC
    lab(nm, 330, Y + 20, INK, 2)
    lab(note, 330, Y + 40)
    lab('NA REAL: ' + real, 330, Y + 52, ACC)
    Y += H + 8
Image.fromarray(sh[:Y + 4]).resize((SW * 4, (Y + 4) * 4), Image.NEAREST).save('/home/claude/folha-alienigenas-transformacao.png')
print(Y)
