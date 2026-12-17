import numpy as np, math
from PIL import Image
import epsm as E, epb, bichos, remo, rig
from ep import draw_text, tw, rect
K = E.K
W, H = 270, 480
img = np.zeros((H, W, 3), np.uint8); img[:] = K['deep']
draw_text(img, 'FOLHA DE MODELO', (W - tw('FOLHA DE MODELO', 2)) // 2, 10, K['f2'], 2)
draw_text(img, 'MONSTRO NA BOLA DE BOLSO', (W - tw('MONSTRO NA BOLA DE BOLSO', 1)) // 2, 30, K['white'], 1)
def cell(build, pose, scale, yaw, cx, by, name, flip=False):
    im, _, bot = epb.sprite(build, pose, scale, yaw, flip)
    from ep import blit
    blit(img, im, cx - im.shape[1] // 2, by - bot)
    rect(img, cx - 40, by + 2, 80, 1, K['purp'])
    draw_text(img, name, cx - tw(name, 1) // 2, by + 6, K['f2'], 1)
cell(bichos.esfera, {'open': 0.0}, 2.0, 0.5, 70, 110, 'ESFERA FECHADA')
cell(bichos.esfera, {'open': 1.0}, 2.0, 0.9, 200, 110, 'ESFERA ABERTA')
cell(bichos.faisca, {'t': 0.0, 'lit': 0.0}, 1.8, 0.0, 70, 220, 'FAISCA (FRENTE)')
cell(bichos.faisca, {'t': 0.3, 'lit': 1.0}, 1.8, 1.0, 200, 220, 'FAISCA ACESO')
cell(bichos.tardigrado, {'t': 0.0}, 1.6, 1.2, 135, 300, 'TARDIGRADO (REAL)')
cell(remo.remo, E.IDLE, 0.8, epb.E.YAW, 50, 440, 'REMO')
cell(remo.remo, E.IDLE, 0.4, epb.E.YAW, 135, 440, 'ENCOLHENDO')
# entalado
from ep import blit
fr = np.zeros_like(img); fr[:] = K['deep']
inf, bb = epb.put(img, remo.remo, epb.KICK(0.2), 220, ground=440, shadow=False)
epb.ball_on_head(img, inf, bb, 0.1, K['f1'])
draw_text(img, 'ENTALADO', 220 - tw('ENTALADO', 1) // 2, 446, K['f2'], 1)
Image.fromarray(np.repeat(np.repeat(img, 4, 0), 4, 1)).save('bolso-folha.png'); print('ok')
