#!/usr/bin/env python3
"""Exact consistency and prime-order checks for the prefix-lock certificates."""
import csv,json,math
from pathlib import Path
from collections import Counter
P=Path(__file__).resolve().parent
def read(n):return json.loads((P/n).read_text())
def rows(n):
    with (P/n).open() as f:return list(csv.DictReader(f))
def lcm_prefix(n):return math.lcm(*range(1,n+1))
a=read("catalog.json");b=read("node-geometry.json")
assert len(a["orbits"])==b["geometricSupport"]["orbits"]==361
for r in b["rankOne"]:assert r["counts"]==a["counts"][str(r["p"])]
support=[[int(r["d"]),int(r["minimum_second_mass"])] for r in rows("cpp-rows.csv")]
assert support==b["geometricSupport"]["rows"] and len(support)==221
cutoffs=[599,619,647,661,691,719,743,761,761,761,769,787]
for J,M in zip(range(25,37),cutoffs):
    ds=list(range(1,577))+[d for d,m in support if m<=J]
    assert math.lcm(*ds)==lcm_prefix(M)
    assert b["periods"][J-25]["lcmCutoff"]==M
assert max(d for d,m in support)==807
assert lcm_prefix(816)//lcm_prefix(787)==797*809*811==522910903
ext=read("extreme-python.json")
ref=read("a178253-late-prefix-lock-data-2026-12-30.json")
assert ref["geometry"]["rows"]==support and ref["phases"]==ext["phases"]
assert sum(s["candidates"] for s in ext["stats"])==2610
assert [sum(v[i] for v in ext["phases"]["807"].values()) for i in range(4)]==[-8,4,4,0]
high=read("high-audit.json")
assert (high["slopes"],high["candidates"],high["nonzero_rays"])==(404,58628,6084)
assert len(high["late"])==3990 and all(q>36 for w,x,q0,q in high["late"])
assert max(q for w,x,q0,q in high["late"])==47
for d,h in ext["phases"].items():
    hs={(j,r):v for j,r,v in high["phases"][d] if j<=36}
    expected={(34+i,int(r)):v[i] for r,v in h.items() for i in range(3) if v[i]}
    assert hs==expected
    # After extending q beyond 36, the former q>36 column is split by q.
    for r,v in h.items():assert sum(a for j,s,a in high["phases"][d] if j>36 and s==int(r))==v[3]
assert all(w[2]<=798 for w,x,q0,q in high["late"])
assert sorted(q for w,x,q0,q in high["late"] if w[2]==798)==[37,37,41,41]
# The order-787 phase polynomial at row 36 is not constant modulo Phi_787.
assert all(787%p for p in range(2,math.isqrt(787)+1))
v=[0]*787
for j,r,a in high["phases"]["787"]:
    if j==36:v[r]+=a
assert sum(x!=0 for x in v)==662 and sum(v)==-1320 and len(set(v))>1
assert sum(v)%787 and 2*787>807
print("221 high-denominator rows, 12 envelopes and all selected extreme phases agree.")
print("Uniform prefix bound lcm(1,...,787) is optimal in cutoff; improvement factor 522910903.")
print("Order 787 present in C_36; its full mean denominator has valuation 1 at prime 787.")
