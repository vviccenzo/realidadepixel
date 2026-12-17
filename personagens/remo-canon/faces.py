import sys, math, numpy as np; sys.path.insert(0, '/home/claude/remo')
from PIL import Image
import rig, remo2
row = []
for v in 'ABCD':
  for ex in ('neutro','susto','derrota'):
    im, _ = rig.render(dict(rig.POSE0, expr=ex), 0.35, size=(60, 60), origin=(30, 30), scale=2.5, center=(0, 93), build=remo2.make(v))
    bg = np.zeros((60, 60, 3), np.uint8); bg[:] = (216, 204, 180)
    a = im[..., 3] > 0; bg[a] = im[..., :3][a]; row.append(bg)
Image.fromarray(np.hstack(row)).resize((60*12*3, 180), Image.NEAREST).save('/tmp/f.png')
