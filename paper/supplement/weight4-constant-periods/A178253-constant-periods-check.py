#!/usr/bin/env python3
"""Independent exact Ramanujan-norm check of the signed phase certificate."""
import argparse
import json
import math
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

@lru_cache(None)
def mu(n):
    if n==1:return 1
    return -sum(mu(d) for d in range(1,n) if n%d==0)

@lru_cache(None)
def ramanujan(e,k):
    g=math.gcd(e,k)
    return sum(d*mu(e//d) for d in range(1,g+1) if g%d==0)

def check(row,j):
    h=row["phase_histogram"]
    assert len({(d,r) for d,r,a in h})==len(h)
    assert all(1<=d<=j*j and 0<=r<d and a for d,r,a in h)
    s=Counter()
    for d,r,a in h:s[d]+=a
    assert {str(d):a for d,a in s.items() if a}==row["slope_numerators"]
    correction=sum((Fraction(a,d) for d,r,a in h),Fraction())
    assert correction==Fraction(row["line_correction"])
    assert correction+Fraction(row["plane"])==Fraction(row["mean_B_j"])
    L=math.lcm(*(d for d,r,a in h))
    orders=[]
    for e in range(2,j*j+1):
        q=[0]*e
        for d,r,a in h:
            if d%e==0:q[r%e]+=a*(L//d)
        # Norm = sum over primitive roots of |Q(zeta)|^2, scaled by L^2.
        norm=sum(a*b*ramanujan(e,(r-s)%e)
            for r,a in enumerate(q) if a for s,b in enumerate(q) if b)
        assert norm>=0
        if norm:orders.append(e)
    assert orders==row["line_orders"]
    forced=math.lcm(*(e for e in orders if e>j))
    upper=math.lcm(*range(1,j+1),*orders)
    assert forced==int(row["forced_period"]) and upper==int(row["upper_period"])
    if forced==upper:assert forced==int(row["minimum_C_period"])
    print(j,"verified",len(h),"histogram entries and",len(orders),"nonzero orders")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("certificate",type=Path,nargs="?",
        default=Path(__file__).with_name("A178253-constant-periods.json"))
    a=ap.parse_args()
    data=json.loads(a.certificate.read_text())
    for j,row in data["rows"].items():check(row,int(j))
if __name__=="__main__":main()
