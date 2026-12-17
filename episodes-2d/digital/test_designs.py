import numpy as np, math
from PIL import Image
import epsm as E, rig, digi, remo
WATCHUP = E.P(armL=(1.3, 0.25, 1.9), head=(0.25, -0.25, 0), chest=(0.05, -0.1, 0), armR=(0.9, 0.2, 1.6))
items = [(digi.remo_b, E.IDLE, 0.8, (100, 110)), (digi.remo_b, WATCHUP, 0.8, (100, 110)), (digi.bitto, {}, 1.6, (90, 80)),
         (digi.remo_st1, E.IDLE, 0.8, (130, 120)), (digi.remo_st2, {}, 0.72, (170, 150))]
W = sum(s[0] for *_, s in items) + 10 * len(items); H = 160
can = np.zeros((H, W, 3), np.uint8); can[:] = (60, 50, 80); x = 5
for b, p, sc, (w, h) in items:
    im, info = rig.render(p, E.YAW, size=(w, h), origin=(w // 2, 4), scale=sc, build=b)
    a = im[..., 3:] / 255
    can[H - h:, x:x + w] = (im[..., :3] * a + can[H - h:, x:x + w] * (1 - a)).astype(np.uint8); x += w + 10
Image.fromarray(np.repeat(np.repeat(can, 3, 0), 3, 1)).save('design_test.png')
