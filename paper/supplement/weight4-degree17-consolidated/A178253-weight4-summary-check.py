#!/usr/bin/env python3
"""Exact arithmetic checks of the consolidated certified weight-four tables.

This checks the stored modes and mean arithmetic, not the original plane/ray
enumerations; the cited source certificates reproduce those enumerations.
"""
from fractions import Fraction as Q
from pathlib import Path
import csv, math
P=Path(__file__).resolve().parent
with (P/"A178253-weight4-distribution-summary.csv").open() as f:
    summary={int(r["j"]):r for r in csv.DictReader(f)}
with (P/"A178253-weight4-D-modes.csv").open() as f:
    modes={}
    for r in csv.DictReader(f):
        j,d=int(r["j"]),int(r["order"]);den=int(r["denominator"])
        a=[Q(int(x),den) for x in r["first_half_numerators_N_mod_order"].split()]
        assert len(a)==d//2 and (j,d) not in modes and den>0
        v=a+([Q(0)] if d%2 else [])+[-x for x in reversed(a)]
        assert len(v)==d and any(v)
        # Orthogonality to every smaller order dividing d forces exact
        # primitive Fourier support (no period-cycle traversal).
        for e in range(1,d):
            if d%e==0:
                assert all(sum(v[r::e])==0 for r in range(e)),(j,d,e)
        modes[j,d]=v
assert set(summary)==set(range(2,37))
for j,r in summary.items():
    orders=sorted(d for k,d in modes if k==j)
    assert orders==list(map(int,r["exact_D_orders"].split()))
    assert math.lcm(*orders)==int(r["least_period_D_j"])
    if r["mean_B_j"]:
        assert Q(r["plane_mean_B_j"])+Q(r["line_mean_correction"])==Q(r["mean_B_j"])
        cp=2 if j==2 else 2520 if j==3 else 360360 if j==4 else math.lcm(*range(1,j*j+1))
        assert int(r["least_period_C_j"])==cp
        assert r["mean_and_C_source_PR"]
    else:
        assert not r["line_mean_correction"] and not r["least_period_C_j"]
        assert not r["mean_and_C_source_PR"]
assert [j for j,r in summary.items() if r["mean_B_j"]]==list(range(2,18))
assert sum(Q(r["A_j"]) for r in summary.values())==0
assert sum(Q(r["plane_mean_B_j"]) for r in summary.values())==0
for d in set(d for _,d in modes):
    assert all(sum(modes.get((j,d),[Q(0)]*d)[n] for j in summary)==0 for n in range(d))
assert math.lcm(*(int(r["least_period_D_j"]) for r in summary.values()))==5354228880
assert [j for j in summary if all(k!=j for k,_ in modes)]==[35]
def D(j,n):
    return sum(v[n%d] for (k,d),v in modes.items() if k==j)
for j,a,den in [(2,[-1,1],4),(3,[-1,-3,7,-7,3,1],12),
                (4,[5,-9,-23,59,-27,-41,41,27,-59,23,9,-5],36),(36,[1,-1],22)]:
    assert [D(j,n) for n in range(len(a))]==[Q(x,den) for x in a]
print("Verified",len(summary),"rows,",len(modes),"exact primitive modes, full means and C periods through 17.")
