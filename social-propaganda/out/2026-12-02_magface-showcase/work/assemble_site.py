import json
d=json.load(open('frames.json')); ts=d['ts']; t0=d['t0']; rel=[t-t0 for t in ts]
SC=[(0,0.0),(4.0,1.8),(9.8,1.8),(15.6,1.8)]   # (inizio in pagina, secondi scartati)
lines=[]
for k,(P,skip) in enumerate(SC):
    a=P+skip; b=a+4.0
    prev=[i for i,r in enumerate(rel) if r<=a]
    first=prev[-1]
    seg=[(first,0.0)]+[(i,rel[i]-a) for i,r in enumerate(rel) if a<r<b]
    for j,(i,t) in enumerate(seg):
        nxt=seg[j+1][1] if j+1<len(seg) else 4.0
        lines.append(f"file 'frames/f{i:05d}.jpg'\nduration {max(nxt-t,0.001):.4f}")
    print('scena',k,'frame',len(seg))
lines.append(lines[-2].split('\n')[0])
open('concat.txt','w').write('\n'.join(lines))
