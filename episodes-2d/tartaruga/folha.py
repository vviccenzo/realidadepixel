"""folha de modelo dos personagens novos do episódio"""
import math, numpy as np
from PIL import Image
import epT as T
import rig, turtles, ep
from remo import remo
from ep import rect, draw_text, tw
K = T.K; YAW = T.E.YAW
W, H = 600, 300
img = np.zeros((H, W, 3), np.uint8); img[:] = K['b0']
img[230:] = K['deep']
draw_text(img, 'TARTARUGA NINJA - FOLHA DE MODELO', 12, 8, K['white'], 2)
rows = [('NINJA DO CASCO', turtles.casco_ninja, T.IDLE, [0.25, YAW, math.pi - YAW], 0.8, (120, 120)),
        ('REMO MEIO CAMINHO', turtles.remo_meio, T.IDLE, [YAW, math.pi - YAW], 0.8, (100, 112)),
        ('REMO TARTARUGA', turtles.remo_tarta, T.NINJA, [YAW], 0.8, (120, 120))]
x = 50
for name, b, p, yaws, s, (cw, ch) in rows:
    x0 = x
    for yw in yaws:
        im, _ = rig.render(p, yw, size=(cw, ch), origin=(cw // 2, 4), scale=s, build=b)
        a = im[..., 3] > 0; bot = np.nonzero(a.any(1))[0].max()
        ep.blit(img, im, x - cw // 2, 228 - bot); x += 62
    draw_text(img, name, x0 - 30, 240, K['f2'], 1)
    x += 30
for (name, b, p, s, yw, xx_, gy) in (('TARTARUGA-DE-COURO', turtles.couro, {'flap': 0.6}, 1.3, T.PROF, 420, 110), ('JABUTI', turtles.jabuti, {}, 1.3, T.PROF, 545, 110)):
    im, _ = rig.render(p, yw, size=(120, 80), origin=(60, 4), scale=s, build=b)
    a = im[..., 3] > 0; bot = np.nonzero(a.any(1))[0].max()
    ep.blit(img, im, xx_ - 60, gy - bot); draw_text(img, name, xx_ - tw(name, 1) // 2, gy + 8, K['f2'], 1)
img = ep.quantize(img, '#7fe05a')
Image.fromarray(img).resize((W * 3, H * 3), 0).save('tartaruga-folha.png')
