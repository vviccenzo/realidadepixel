"""checagens do render (padrão v2): texto na zona segura, coluna dos botões, colisão texto x objeto e canto do Watt livre.
Zona segura v2: título a partir de y 66, legenda em SUBY = 352 (2 linhas terminam em y 388, fora dos 20% finais)."""
import pickle
import novo
chk = pickle.load(open('video.pkl', 'rb'))
bad = {'safe': [], 'right': [], 'coll': [], 'watt': []}
WX, WY = novo.WATT_XY
CANTO = (WX - 6, WY - 4, 270, WY + 26)      # canto do Watt (x >= 232, y 136..166)
def ov(a, b): return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
for c in chk:
    t = c['t']
    for b in c['boxes']:
        x0, y0, x1, y1, s = b
        if x0 < 29 or y0 < 66 or x1 > 241 or y1 > 390: bad['safe'].append((round(t, 2), s))
        if x1 > 225 and y1 > 210: bad['right'].append((round(t, 2), s))
        for o in c['occ']:
            if ov(b, o): bad['coll'].append((round(t, 2), s, tuple(int(v) for v in o)))
        for b2 in c['boxes']:
            if b2 is not b and ov(b, b2): bad['coll'].append((round(t, 2), s, b2[4]))
    for o in c['occ']:
        if int(o[0]) == WX - 1: continue          # o próprio Watt
        if ov(o, CANTO): bad['watt'].append((round(t, 2), 'objeto no canto do Watt', tuple(int(v) for v in o)))
for k, v in bad.items():
    print(k, len(v)); seen = set()
    for e in v:
        key = (e[1], e[2] if len(e) > 2 and k == 'watt' else None)
        if key in seen: continue
        seen.add(key); print('  ', e)
