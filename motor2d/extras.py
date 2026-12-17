import numpy as np, math
from PIL import Image
import epd, ep, rig, digi, epsm as E
from ep import rect, draw_text, tw
K = E.K
# capa: estágio 2 no telhado com a pergunta
epd.LAB.insert(0, (54.1, 54.3, 'DÁ PRA SAIR DA TELA E EVOLUIR?', None, 'white'))
epd.E.subtitles = lambda img, t, acc: None
Image.fromarray(epd.upscale(epd.frame(54.2))).save('/home/claude/entregas/digital-capa.png')
# folha de design
W, H = 270, 480
can = np.zeros((H, W, 3), np.uint8); can[:] = K['deep']
draw_text(can, 'DESIGNS ORIGINAIS', (W - tw('DESIGNS ORIGINAIS', 2)) // 2, 6, K['white'], 2)
items = [('REMO', digi.remo_b, E.IDLE, 0.8, (60, 110)), ('BITTO', digi.bitto, {}, 1.3, (60, 110)),
         ('ESTÁGIO 1', digi.remo_st1, E.IDLE, 0.8, (70, 110)), ('ESTÁGIO 2', digi.remo_st2, {}, 0.62, (80, 110))]
x = 0
for nm, b, p, sc, (w, h) in items:
    im, _ = rig.render(p, E.YAW, size=(w, h), origin=(w // 2, 4), scale=sc, build=b)
    a = im[..., 3:] / 255; y0 = 150 - h
    can[y0:150, x:x + w] = (im[..., :3] * a + can[y0:150, x:x + w] * (1 - a)).astype(np.uint8)
    draw_text(can, nm, x + w // 2 - tw(nm, 1) // 2, 156, K['f2'], 1); x += w
epd.bipe2d(can, 120, 168, 0, ep.hx('#ffb040')); epd.bitto2d(can, 136, 188, 1, 0); can = can[:216]
draw_text(can, 'BIPE (APARELHO)', 160, 182, K['f2'], 1)
Image.fromarray(np.repeat(np.repeat(can, 4, 0), 4, 1)).save('/home/claude/entregas/digital-folha.png')
