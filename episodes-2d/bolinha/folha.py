import numpy as np
from PIL import Image
import epb, ep, monstro, remo, poses
from ep import rect, draw_text, tw, hx, disc, line
K = epb.K
W, H = 540, 300
img = np.zeros((H, W, 3), np.uint8); img[:] = K['deep']
def panel(x, w, name):
    rect(img, x, 30, w - 4, 236, K['purp']); rect(img, x, 246, w - 4, 20, K['ink'])
    draw_text(img, name, x + (w - 4 - tw(name, 1)) // 2, 252, K['f2'], 1)
draw_text(img, 'BOLINHA VIRA MONSTRO? - DESIGNS', 10, 10, K['white'], 2)
epb.AH_ = None
def stage(fn, x, w, name):
    panel(x, w, name)
    sub = np.zeros((480, 270, 3), np.uint8); sub[:] = K['purp']
    fn(sub)
    cx = 135; crop = sub[30:246, cx - (w - 4) // 2: cx - (w - 4) // 2 + w - 4]
    img[30:246, x:x + w - 4] = crop
G = 236
def s_ball(s):
    epb.ball(s, 135, 110, 14); epb.ball(s, 135, 200, 14, open_=0.8)
def s_card(s):
    x, y = 110, 120; rect(s, x - 1, y - 1, 52, 72, K['ink']); rect(s, x, y, 50, 70, K['f2']); rect(s, x + 3, y + 3, 44, 64, K['b2'])
    disc(s, x + 25, y + 30, 13, K['f1']); rect(s, x + 13, y + 28, 24, 4, K['ink']); disc(s, x + 25, y + 30, 4, K['b4'])
    for i in range(3): rect(s, x + 8 + i * 14, y + 54, 8, 8, K['f0'])
def s_remo(s): epb.put(s, remo.remo, epb.IDLE, 135, ground=G)
def s_mid(s): epb.put(s, monstro.remo_mid, poses.KEY['AÇÃO'], 135, ground=G)
def s_mon(s): epb.put(s, monstro.monstro, monstro.MON_POSE, 135, ground=G, scale=1.0, yaw=0.4)
def s_rball(s): epb.remo_ball(s, 135, G - 20, 20, 0)
def s_robot(s): epb.paper_robot(s, 135, 140, 0, 0, K['f0']); epb.paper_robot(s, 135, 200, 1.0, 0.3, K['f0'])
items = [(s_ball, 'ESFERA', 66), (s_card, 'CARTA', 66), (s_remo, 'REMO', 60), (s_mid, 'REMO MEIO', 66), (s_mon, 'MONSTRO', 92), (s_rball, 'REMO BOLA', 60), (s_robot, 'ROBO PAPEL', 76)]
x = 8
for fn, nm, w in items: stage(fn, x, w, nm); x += w
img = ep.quantize(img, epb.ACCS['ch1'])
Image.fromarray(np.repeat(np.repeat(img, 4, 0), 4, 1)).save('/home/claude/entregas/bolinha-folha.png'); print(x)
