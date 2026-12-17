import pickle
import sys; chk=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else 'video.pkl','rb'))
bad={'safe':[], 'right':[], 'coll':[]}
def ov(a,b): return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
for c in chk:
    t=c['t']
    for b in c['boxes']:
        x0,y0,x1,y1,s=b
        if x0<29 or y0<66 or x1>241 or y1>313: bad['safe'].append((round(t,2),s))
        if x1>225 and y1>210: bad['right'].append((round(t,2),s))
        for o in c['occ']:
            if ov(b,o): bad['coll'].append((round(t,2),s,tuple(int(v) for v in o)))
        for b2 in c['boxes']:
            if b2 is not b and ov(b,b2): bad['coll'].append((round(t,2),s,b2[4]))
for k,v in bad.items():
    print(k,len(v)); seen=set()
    for e in v:
        key=(e[1],)
        if key in seen: continue
        seen.add(key); print('  ',e)
