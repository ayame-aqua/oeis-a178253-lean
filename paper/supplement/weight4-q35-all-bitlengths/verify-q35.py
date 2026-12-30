#!/usr/bin/env python3
"""Exact q=35 support at every sufficiently large bit length. Python 3.10+."""
import argparse, csv, importlib.util, itertools, json, math
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE=Path(__file__).resolve().parent
D,J=701,35
def load(name,filename):
    s=importlib.util.spec_from_file_location(name,HERE/filename)
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def mass(v):return sum(max(0,x) for x in (*v,-sum(v)))
def sign(u):return 1 if next(x for x in u if x)>0 else -1
def anchor_catalog():
    rank=load('rank','A178253-linear-periods.py')
    raw=[];tab=defaultdict(dict)
    for p,v,_ in rank.directions():
        if p*J<D:continue
        offsets=[(t,q) for t,q in sorted(rank.classify(v,p).items()) if p*min(q,J)>=D]
        if not offsets:continue
        # p<=24, so each qualifying q is >24.
        assert all(q!=35 for t,q in offsets)
        raw.append(dict(p=p,v=list(v),qmax=max(q for t,q in offsets),offsets=offsets))
        for perm in set(itertools.permutations(v)):
            u=perm[1:];s=sign(u);u=tuple(s*x for x in u)
            for t,q in offsets:
                if s*t in tab[u]:assert tab[u][s*t]==q
                tab[u][s*t]=q
    return tab,raw
def geometries(tab,m):
    for w,ns in m.slope_normals(J,[D]):
        early=[v for v in ns if v in tab]
        if not early:continue
        assert len(early)==1 and 0<w[0]<w[1]<D
        a=early[0];off=tab[a]
        others=[b for b in ns if b!=a];assert others
        start=min(map(mass,others))
        if max(off.values())<start:continue
        yield w,a,off,others,start
def init_worker():
    global M
    M=load('slope','A178253-slope-stream.py')
    M.prepare(J)
def coarse_cutoff(w,x):
    # With z_i = D*x_i-r*w_i (including the omitted zero coordinate),
    # adjacent slope groups at every m<=35 are separated by >=71 bits.
    r=x[2];z=[0,*(D*a-r*b for a,b in zip(x,w))]
    return max(0,(J*(max(z)-min(z))+71*D-r + D-1)//D)
def ray_point(w,a,b,s,t):
    u,v,det=M.cross(a,b);sgn=1 if det>0 else -1
    u,v,det=sgn*u,sgn*v,sgn*det
    assert (u,v,det)==w
    alpha,beta,_=M.bezout3(w)
    L=sgn*(s*b[1]-t*a[1]);K=sgn*(a[0]*t-b[0]*s)
    r=(-alpha*L-beta*K)%D
    x,rx=divmod(L+u*r,D);y,ry=divmod(K+v*r,D)
    assert not rx and not ry
    return (x,y,r)
def parity_at(level,x):
    g,pairs,long=level
    for v,c0,c1,l0,l1,old in pairs:
        t=M.dot(v,x)
        if -l1<t<l0:
            g^=old^((c0+(c1<<t) if t>=0 else (c0<<-t)+c1).bit_count()&1)
    for group,old in long:
        terms=[(M.dot(v,x),c) for v,c in group];lo=min(k for k,c in terms)
        g^=old^(sum(c<<(k-lo) for k,c in terms).bit_count()&1)
    return g
def run_slope(item):
    w,a,off,others,start=item
    pts=set()
    for b in others:
        p=mass(b)
        for s,q in off.items():
            if q<p:continue
            H=2*min(q,J)
            for t in range(-H,H+1):
                pts.add(ray_point(w,a,b,s,t))
    if not pts:return (0,0,[],[])
    levels=[M.slope_groups(w,k) for k in range(start,J+1)]
    hits=[x for x in pts if not any(parity_at(lev,x) for lev in levels[:-1]) and parity_at(levels[-1],x)]
    # Exact grouped parity before "start" equals isolated anchor parity;
    # all generated offsets have q >= start.
    assert all(off[M.dot(a,x)]>=start for x in pts)
    M.slope_groups.cache_clear()
    return 1,len(pts),[(x[2],x) for x in hits],w
def sharp_cutoff(item):
    w,x=item
    # degree-35 composition groups contain exponents of all lower degrees
    # by padding the zero-position component. Separate adjacent groups by
    # at least 71 bits, sufficient for total coefficient <= 2^70.
    groups={}
    for e in M.COEFF[J]:
        s=M.dot(e[1:],w);t=M.dot(e[1:],x)
        if s not in groups:groups[s]=[t,t]
        else:
            g=groups[s];g[0]=min(g[0],t);g[1]=max(g[1],t)
    seq=sorted(groups.items());T=0
    for (s,(_,hi)),(u,(lo,_)) in zip(seq,seq[1:]):
        T=max(T,(hi-lo+71+u-s-1)//(u-s))
    assert T<=coarse_cutoff(w,x)
    # An additional independent check from the full grouped parity sequence.
    assert all(not parity_at(M.slope_groups(w,k),x) for k in range(1,J))
    assert parity_at(M.slope_groups(w,J),x)
    M.slope_groups.cache_clear()
    return T
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--workers',type=int,default=1);ap.add_argument('--output',type=Path,default=HERE/'python-audit.json')
    ap.add_argument('--catalog-output',type=Path,default=HERE/'catalog-selected.json')
    ap.add_argument('--witness-output',type=Path,default=HERE/'witnesses.csv')
    ap.add_argument('--reference',type=Path,default=HERE/'phase-reference.json')
    args=ap.parse_args()
    tab,raw=anchor_catalog()
    args.catalog_output.write_text(json.dumps(dict(orbits=raw),separators=(',',':'))+'\n')
    print('eligible anchor orbits',len(raw),flush=True)
    m=load('geometry','A178253-slope-stream.py')
    rows=list(geometries(tab,m));print('slope geometries',len(rows),flush=True)
    h=[0]*D;nr=dirs=0;best={}
    with ProcessPoolExecutor(max_workers=args.workers,initializer=init_worker) as pool:
        for i,(used,n,hits,w) in enumerate(pool.map(run_slope,rows,chunksize=4),1):
            nr+=n;dirs+=used
            for r,x in hits:
                h[r]+=1;key=(coarse_cutoff(w,x),w,x)
                if r not in best or key<best[r]:best[r]=key
            if i%100==0:print(i,dirs,nr,sum(h),flush=True)
        assert all(h) and len(best)==D
        reps=[(best[r][1],best[r][2]) for r in range(D)]
        # Refine the coarse cutoff and check the full prefix for each representative.
        ts=list(pool.map(sharp_cutoff,reps,chunksize=4))
    assert nr==255710 and dirs==1906 and sum(h)==4910
    if args.reference.exists():
        ref=next(x for x in json.loads(args.reference.read_text()) if x['d']==D)
        assert (ref['nr'],ref['directions'],ref['hit'],ref['h'])==(nr,dirs,sum(h),h)
    # Each residue is covered at N=r+D*T_r. The last possibly uncovered
    # integer in residue r is r+D*(T_r-1); hence the following global onset.
    N0=max(r+D*(t-1) for r,t in enumerate(ts))+1
    with args.witness_output.open('w') as f:
        wr=csv.writer(f);wr.writerow(['r','A','B','d','a0','b0','T_min_certified','first_certified_N'])
        for r,((A,B,d),(a0,b0,r0),t) in enumerate(zip((w for w,x in reps),(x for w,x in reps),ts)):
            assert r==r0 and 0<a0+A*t<b0+B*t<r+d*t
            wr.writerow([r,A,B,d,a0,b0,t,r+d*t])
    out=dict(d=D,directions=dirs,nr=nr,hit=sum(h),min=min(h),max=max(h),occupied=sum(map(bool,h)),h=h,uniform_onset_N=N0)
    args.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print('q=35 full phase verified; N>=',N0,'is certified; min/max',min(h),max(h))
if __name__=='__main__':main()
