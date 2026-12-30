#!/usr/bin/env python3
"""Verify the degree-12 high-order certificate without global-period traversal."""
import json,math,importlib.util
from pathlib import Path
p=Path(__file__).parent
spec=importlib.util.spec_from_file_location("core",p/"A178253-slope-stream-check.py")
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
a=json.loads((p/"A178253-degree12-selected.json").read_text())
h={(d,r):v for d,r,v in a["histogram"]}
orders=[]
for e,row in a["witnesses"].items():
    d=int(e)
    assert 72<d<=144
    v=[h.get((d,r),0) for r in range(d)]
    _,rem=c.s.poly_divmod(v,c.s.cyclotomic(d))
    assert any(rem) and row["first_nonzero"]==next([i,x] for i,x in enumerate(rem) if x)
    assert sum(v)==row["sum"]
    cs=[c.ramanujan(d,k) for k in range(d)]
    norm=sum(x*y*cs[(i-j)%d] for i,x in enumerate(v) if x for j,y in enumerate(v) if y)
    assert norm>0 and str(norm)==row["ramanujan_norm"]
    orders.append(d)
L=math.lcm(*orders)
assert L==math.lcm(*range(1,145))==int(a["minimum_C_period"])
print("Exact minimal period C_12:",L)
