import sys, math, numpy as np; sys.path.insert(0, '/home/claude/remo')
from PIL import Image
import rig, remo2
row = []
for v in 'ABCD':
    for yaw in (0, math.pi/4, math.pi/2):
        im, _ = rig.render(dict(rig.POSE0), yaw, size=(80, 128), origin=(40, 4), build=remo2.make(v))
        bg = np.zeros((128, 80, 3), np.uint8); bg[:] = (216, 204, 180)
        a = im[..., 3] > 0; bg[a] = im[..., :3][a]; row.append(bg)
Image.fromarray(np.hstack(row)).resize((80*12*2, 128*2), Image.NEAREST).save('/tmp/q.png')
