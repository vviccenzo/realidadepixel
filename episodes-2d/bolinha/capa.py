import numpy as np, math
from PIL import Image
import epb, ep, monstro, remo
from ep import rect, draw_text, tw, hx
K = epb.K
img = epb.BG['stadium'].copy()
acc = hx(epb.ACCS['ch2']); ep.ACC = acc
epb.put(img, monstro.monstro, monstro.MON_POSE, 150, scale=1.3, yaw=0.4)
epb.put(img, remo.remo, epb.pose_for('recoil', 0.3, 0), 62)
epb.ball(img, 100, epb.GROUND - 7, 7, open_=0.6)
def big(s, y, col, sc):
    w = tw(s, sc); x = (270 - w) // 2
    for dx, dy in ((-1,0),(1,0),(0,-1),(0,1),(1,1)): draw_text(img, s, x + dx * 2, y + dy * 2, K['ink'], sc)
    draw_text(img, s, x, y, col, sc)
big('BOLINHA', 78, K['white'], 4); big('VIRA MONSTRO?', 112, hx('#ffb040'), 3)
draw_text(img, '@realidadepixel', 31, 290, K['f2'], 1)
img = ep.quantize(img, epb.ACCS['ch2'])
Image.fromarray(epb.upscale(img)).save('/home/claude/entregas/bolinha-capa.png')
