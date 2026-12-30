#!/usr/bin/env python3
"""Recompute all eligible late rank-one labels from the exact PR11 classifier."""
import importlib.util,json,itertools,math
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("plane",here/"A178253-linear-periods.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
assert [i for i in range(1,37) if m.GENERIC[i]]==[24,32,36]
orbits=[];counts={}
for p,v,_ in m.directions():
    if p*36<577:continue
    row=m.classify(v,p)
    late={t:q for t,q in row.items() if q>24}
    c=counts.setdefault(p,Counter());c.update(late.values())
    cap=max(late.values(),default=0)
    if p*cap>=577:
        orbits.append(dict(p=p,v=list(v),qmax=cap,offsets=sorted(late.items())))
print('eligible orbits',len(orbits),flush=True)
print('late counts',counts,flush=True)
assert len(orbits)==361
# Distinct sign-normalized projected normal representatives with q_max.
expanded={}
for row in orbits:
    for v in set(itertools.permutations(row["v"])):
        u=v[1:];sgn=1 if next(a for a in u if a)>0 else -1
        u=tuple(sgn*a for a in u)
        expanded[u]=max(expanded.get(u,0),row["qmax"])
(here/'catalog.json').write_text(json.dumps(dict(orbits=orbits,counts=counts,expanded=[[list(u),q] for u,q in sorted(expanded.items())]),separators=(',',':'))+'\n')
with (here/'expanded.txt').open('w') as f:
    for u,q in sorted(expanded.items()):f.write(' '.join(map(str,(*u,q)))+'\n')
