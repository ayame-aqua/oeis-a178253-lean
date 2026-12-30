#!/usr/bin/env python3
"""Exact independent witness enumeration and cyclotomic verification (Python 3.10+).
The 18–31 rows are regenerated; 32–36 use the pinned PR22 audited phase rows.
No whole-period iteration. Run with --workers N, or --certificate-only.
"""
import argparse, csv, importlib.util, itertools, json, math
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
P=Path(__file__).resolve().parent
TARGETS=[(18,317),(19,361),(20,397),(21,439),(22,479),(23,529),(24,571),
         (25,599),(26,619),(27,647),(28,661),(29,691),(30,719),(31,743),
         (32,761),(33,761),(34,761),(35,769),(36,787)]
def module(name,file):
    s=importlib.util.spec_from_file_location(name,P/file)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def mass(v): return sum(max(x,0) for x in (*v,-sum(v)))
def parity(n): return n.bit_count()&1
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def full(v): return (-sum(v),*v)
@lru_cache(None)
def pair_labels(v,j):
    a,b=(math.factorial(j)//math.prod(math.factorial(max(s*x,0)) for x in full(v)) for s in (1,-1))
    old=parity(a)^parity(b)
    return frozenset(t for t in range(-2*j,2*j+1)
                     if old!=parity((a<<t)+b if t>=0 else a+(b<<-t)))
def points_for(w,a,b,S,T,m):
    u,v,D=m.cross(a,b);sgn=1 if D>0 else -1
    u,v,D=sgn*u,sgn*v,sgn*D
    assert (u,v,D)==w
    alpha,beta,_=m.bezout3(w)
    for s in S:
        for t in T:
            L=sgn*(s*b[1]-t*a[1]);K=sgn*(a[0]*t-b[0]*s)
            r=(-alpha*L-beta*K)%D
            x,rx=divmod(L+u*r,D);y,ry=divmod(K+v*r,D)
            assert not rx and not ry
            yield (x,y,r)
def early_row(j,d,m):
    assert d>j*(j-1)
    h=[0]*d
    for w,ns in m.slope_normals(j,[d]):
        assert 0<w[0]<w[1]<d
        assert all(mass(a)==j for a in ns)
        pts=set()
        for a,b in itertools.combinations(ns,2):
            pts.update(points_for(w,a,b,pair_labels(a,j),pair_labels(b,j),m))
        for x in pts:
            k=sum(dot(a,x) in pair_labels(a,j) for a in ns)
            assert k>=2
            h[x[2]]+=(k%2-k)*(1 if j<24 else -1)
    return h
def late_row(j,d,m):
    assert d>max(23*j,24*(j-1))
    # Independent rank-one classification, not the saved anchor labels.
    r=module('rankone','A178253-linear-periods.py')
    early=defaultdict(dict)
    for p,v,_ in r.directions():
        if p!=24:continue
        row={t:q for t,q in r.classify(v,p).items() if q>=j}
        if not row:continue
        for v1 in set(itertools.permutations(v)):
            u=v1[1:];sgn=1 if next(x for x in u if x)>0 else -1
            u=tuple(sgn*x for x in u)
            for t,q in row.items():
                if sgn*t in early[u]:assert early[u][sgn*t]==q
                early[u][sgn*t]=q
    m.prepare(j)
    h=[0]*d
    for w,ns in m.slope_normals(j,[d]):
        a=[u for u in ns if u in early]
        if not a:continue
        assert len(a)==1 and 0<w[0]<w[1]<d
        a=a[0];pts=set()
        for b in ns:
            if b==a:continue
            assert mass(b)==j
            pts.update(points_for(w,a,b,early[a],range(-2*j,2*j+1),m))
        G,pairs,long=m.slope_groups(w,j)
        # Independent exact parity: collision pairs and longer groups.
        @lru_cache(None)
        def flip(c,d,h):
            return parity(c+(d<<h) if h>=0 else (c<<-h)+d)^parity(c)^parity(d)
        for x in pts:
            p=G
            for v,c0,c1,l0,l1,old in pairs:
                t=m.dot(v,x)
                if -l1<t<l0:p^=flip(c0,c1,t)
            for group,old in long:
                terms=[(m.dot(v,x),c) for v,c in group];lo=min(t for t,c in terms)
                p^=parity(sum(c<<(t-lo) for t,c in terms))^old
            h[x[2]]+=p-int(early[a][dot(a,x)]==j)
        m.slope_groups.cache_clear()
    return h
def compute(jd):
    j,d=jd
    m=module('slope','A178253-slope-stream.py')
    h=early_row(j,d,m) if j<=24 else late_row(j,d,m)
    return j,h
def prime_base(e):
    p=next((p for p in range(2,e+1) if e%p==0))
    q=e
    while q%p==0:q//=p
    assert q==1
    return p
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--certificate-only',action='store_true')
    ap.add_argument('--rows',default='18-31',help='inclusive range, e.g. 25-27')
    args=ap.parse_args();data=json.loads((P/'phase-witnesses.json').read_text())
    hist={int(j):h for j,h in data.items()}
    lo,hi=map(int,args.rows.split('-'))
    if not args.certificate_only:
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for j,h in pool.map(compute,[jd for jd in TARGETS if lo<=jd[0]<=hi and jd[0]<=31]):
                assert h==hist[j],j
                print('independent Python full row',j,'matches',flush=True)
    # Independently derive all prefix cutoffs from the exact lower-degree periods
    # and from the audited high-denominator envelope; no prefix value is an input.
    low=json.loads((P/'previous-exact-periods.json').read_text())
    envelope=[(int(r['d']),int(r['minimum_second_mass'])) for r in
              csv.DictReader((P/'previous-high-envelope.csv').open())]
    def prefix(n):
        L=1;k=1
        while L%n:
            k+=1;L=math.lcm(L,k)
            assert k<=816
        return k
    cutoffs={int(j):prefix(int(n)) for j,n in low.items()}
    for j,e in TARGETS:
        ds=list(range(1,j*j+1)) if j<=24 else list(range(1,577))+[d for d,m in envelope if m<=j]
        assert e==prefix(math.lcm(*ds)) and e in ds and 2*e>max(ds)
        cutoffs[j]=e
        h=hist[j];assert len(h)==e;p=prime_base(e);s=e//p
        rem=[h[b]-h[e-s+b%s] for b in range(e-s)]
        i=next(i for i,x in enumerate(rem) if x)
        print(j,e,i,rem[i],'sum',sum(h))
    print('All K_j:', ','.join(str(cutoffs[j]) for j in range(2,37)))
    assert sum(hist[24])==108*571
    assert sum(hist[19])%19==0
if __name__=='__main__':main()

