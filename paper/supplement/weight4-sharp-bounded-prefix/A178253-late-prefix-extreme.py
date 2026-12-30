#!/usr/bin/env python3
"""Independent exact Python audit of every potential correction ray above d=792."""
import csv,importlib.util,itertools,json,math
from pathlib import Path
from collections import Counter,defaultdict
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ray",P/"A178253-slope-stream.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
m.prepare(36)
catalog=json.loads((P/"catalog.json").read_text())
early=defaultdict(dict)
for row in catalog["orbits"]:
    for v in set(itertools.permutations(row["v"])):
        u=v[1:];sgn=1 if next(x for x in u if x)>0 else -1
        u=tuple(sgn*a for a in u)
        for t,q in row["offsets"]:
            if sgn*t in early[u]:assert early[u][sgn*t]==q
            early[u][sgn*t]=q
hist=defaultdict(lambda:defaultdict(lambda:[0]*4));stats=[]
for row in csv.DictReader((P/"cpp-extreme.csv").open()):
    w=tuple(int(row[k]) for k in ("A","B","d"));d=w[2]
    a=tuple(int(row[f"a{i}"]) for i in range(3));b=tuple(int(row[f"b{i}"]) for i in range(3))
    assert 0<w[0]<w[1]<d
    u,v,D=m.cross(a,b)
    if D<0:
        u,v,D=-u,-v,-D
        # Keep early normal a; only orient the determinant/formulas.
        sign=-1
    else:sign=1
    assert u*d==D*w[0] and v*d==D*w[1]
    points=set()
    for s,q in early[a].items():
        if q<34:continue
        assert q==34
        for t in range(-72,73):
            L=sign*(s*b[1]-t*a[1]);K=sign*(a[0]*t-b[0]*s)
            for r in range(d):
                x,rx=divmod(L+u*r,D);y,ry=divmod(K+v*r,D)
                if not rx and not ry:
                    points.add((x,y,r));break
    counts=Counter()
    for x in points:
        q=m.first_ray(w,x,36);counts[q]+=1
        if q==34:continue
        arr=hist[d][x[2]];arr[0]-=1
        if q in (35,36):arr[q-34]+=1
        elif not q:arr[3]+=1
        else:raise AssertionError(q)
    stats.append(dict(d=d,w=list(w),candidates=len(points),first_counts=dict(counts)))
    m.slope_groups.cache_clear()
    print(w,len(points),dict(counts),flush=True)
rows={str(d):{str(r):v for r,v in sorted(h.items()) if any(v)} for d,h in sorted(hist.items())}
ref=json.loads((P/"a178253-late-prefix-lock-data-2026-12-30.json").read_text())
assert rows==ref["phases"]
assert sum(x["candidates"] for x in stats)==2610
print("all extreme phase entries independently agree")
print("signed totals at d=807", [sum(v[i] for v in rows["807"].values()) for i in range(4)])
(P/"extreme-python.json").write_text(json.dumps(dict(J=36,halo=72,stats=stats,phases=rows),separators=(',',':'))+'\n')
