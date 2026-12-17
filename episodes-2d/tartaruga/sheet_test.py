import math, numpy as np
from PIL import Image
import rig, poses, turtles
from remo import remo
IDLE = poses.KEY['PARADO']
items = [(remo, IDLE, 0.55, (100,110)), (turtles.remo_meio, IDLE, 0.55, (100,110)), (turtles.remo_tarta, IDLE, 0.55,(110,110)),
         (turtles.casco_ninja, IDLE, 0.55,(110,110)), (turtles.couro, {'flap':0.8}, 1.4,(110,80)), (turtles.jabuti, {}, 1.6,(110,80)), (turtles.remo_scuba, IDLE, 0.55,(100,110))]
ims=[]
for b,p,s,(W,H) in items:
    for yaw in (0.0, math.pi/2*0.62):
        im,_ = rig.render(p, yaw if b not in (turtles.couro, turtles.jabuti) else math.pi/2*0.8, size=(W,H), origin=(W//2,4), scale=s, build=b)
        ims.append(im)
Wt=sum(i.shape[1] for i in ims); H=max(i.shape[0] for i in ims)
c=np.zeros((H,Wt,4),np.uint8); c[...,:3]=60; c[...,3]=255; x=0
for i in ims:
    a=i[...,3:]>0; c[H-i.shape[0]:, x:x+i.shape[1], :3]=np.where(a,i[...,:3],c[H-i.shape[0]:, x:x+i.shape[1], :3]); x+=i.shape[1]
Image.fromarray(c).resize((Wt*3,H*3),0).save('test_sheet.png')
