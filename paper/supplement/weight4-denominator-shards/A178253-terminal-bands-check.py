#!/usr/bin/env python3
"""Independent integer/Fraction checks for the degree-eleven denominator shards."""
import argparse,json,math
from collections import defaultdict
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

def norm(q,e):
    return sum(a*b*ramanujan(e,(r-s)%e)
        for r,a in enumerate(q) if a for s,b in enumerate(q) if b)

def histogram(data):
    rows=defaultdict(dict)
    for d,r,a in data:
        assert 0<=r<d and a and r not in rows[d]
        rows[d][r]=a
    return rows

def check_shards(cert):
    J=cert["degree"];M=J*J
    h=histogram(cert["phase"])
    assert all(M//2<d<=M for d in h)
    orders=[]
    for d,hr in sorted(h.items()):
        q=[hr.get(r,0) for r in range(d)]
        z=norm(q,d)
        assert z>=0
        if z:orders.append(d)
    forced=math.lcm(*orders)
    upper=math.lcm(*range(1,M+1))
    print("High-order forced period:",forced,"geometric upper:",upper)
    assert str(forced)==cert["forced_period"]
    if forced==upper: print("Full bounded-coefficient period certified without low-denominator rays.")
    factors=[61,67,71,73,79,83,89,97,101,103,107,109,113,121]
    for d in factors:
        p=11 if d==121 else d
        assert d in orders
        s=sum(h[d].values())
        assert s%p and (M//d)==1
        print("forced denominator factor",d,"signed sum",s,"mod",p,s%p)
    assert math.prod(factors)==1989232101225597776817484897
    return h

def check_full(full,h):
    j=full["J"];row=full["rows"][str(j)]
    complete=histogram(row["phase_histogram"])
    for d,rr in h.items():assert complete[d]==rr,(d,"shard mismatch")
    corr=sum((Fraction(v,d) for d,rr in complete.items() for v in rr.values()),Fraction())
    assert corr==Fraction(row["line_correction"])
    assert corr+Fraction(row["plane"])==Fraction(row["mean_B_j"])
    L=math.lcm(*complete)
    orders=[]
    for e in range(2,j*j+1):
        q=[0]*e
        for d,rr in complete.items():
            if d%e==0:
                for r,a in rr.items():q[r%e]+=a*(L//d)
        z=norm(q,e);assert z>=0
        if z:orders.append(e)
    assert orders==row["line_orders"]
    lo=math.lcm(*(e for e in orders if e>j));hi=math.lcm(*range(1,j+1),*orders)
    assert lo==int(row["forced_period"]) and hi==int(row["upper_period"])
    assert lo==hi==int(row["minimum_C_period"])
    den=Fraction(row["mean_B_j"]).denominator
    for p in [61,67,71,73,79,83,89,97,101,103,107,109,113]:assert den%p==0 and den%(p*p)!=0
    assert den%121==0 and den%1331!=0
    print("Full row independently verified",j,len(orders),"orders; mean",row["mean_B_j"])

def merge_shards(paths):
    data=[json.loads(p.read_text()) for p in paths]
    J=data[0]["J"];used=set();phase=[];meta=[]
    for s in data:
        assert s["J"]==J and s["target_only"]
        allowed=set(s.get("denominators") or range(s["band"][0],s["band"][1]+1))
        assert used.isdisjoint(allowed)
        used.update(allowed)
        rows=s["rows"][str(J)]["phase_histogram"]
        assert all(d in allowed for d,r,a in rows)
        phase.extend(rows)
        meta.append({"band":s["band"],"denominators":s.get("denominators"),
                     "rays":s["rays"],"directions":s["directions"]})
    phase.sort();h=histogram(phase)
    orders=[]
    for d,rr in sorted(h.items()):
        assert d>J*J//2
        if norm([rr.get(r,0) for r in range(d)],d):orders.append(d)
    return {"degree":J,"shards":meta,"phase":phase,"high_orders":orders,
            "forced_period":str(math.lcm(*orders)),"upper_period":str(math.lcm(*range(1,J*J+1)))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("shards",type=Path,nargs="?",default=Path(__file__).with_name("A178253-degree11-shards.json"))
    ap.add_argument("--full",type=Path)
    ap.add_argument("--merge",type=Path,nargs="+",help="merge disjoint partial generator outputs")
    ap.add_argument("--output",type=Path)
    a=ap.parse_args()
    cert=merge_shards(a.merge) if a.merge else json.loads(a.shards.read_text())
    if a.output:a.output.write_text(json.dumps(cert,separators=(",",":"))+"\n")
    h=check_shards(cert)
    if a.full:check_full(json.loads(a.full.read_text()),h)
if __name__=="__main__":main()
