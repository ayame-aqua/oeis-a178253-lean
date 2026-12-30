#!/usr/bin/env python3
"""Audit selected high ray denominators using exact Python slope-group parity."""
import argparse,csv,importlib.util,itertools,json,math
from pathlib import Path
from collections import defaultdict,Counter
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("ray",P/"A178253-slope-stream.py")
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def late_degree(w,x,degree):
    while len(m.COEFF)<=degree:
        k=len(m.COEFF);fac=[math.factorial(i) for i in range(k+1)]
        m.COEFF.append({e:fac[k]//math.prod(fac[i] for i in e) for e in m.comps(k)})
    p,pairs,long=m.slope_groups(w,degree)
    for v,c,d,lc,ld,old in pairs:
        h=m.dot(v,x)
        if h>=lc or -h>=ld:continue
        n=c+(d<<h) if h>=0 else d+(c<<(-h))
        p^=(n.bit_count()&1)^old
    for group,old in long:
        terms=[(m.dot(e,x),c) for e,c in group];lo=min(a for a,c in terms)
        p^=(sum(c<<(a-lo) for a,c in terms).bit_count()&1)^old
    return p
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--denominators",default="787,773,769,761,798,801,802,806,807");ap.add_argument("--max-degree",type=int,default=65);ap.add_argument("--output",type=Path,required=True);args=ap.parse_args()
    ds=set(map(int,args.denominators.split(",")));assert all(761<=d<=807 for d in ds)
    m.prepare(36)
    early=defaultdict(dict)
    for row in json.loads((P/"catalog.json").read_text())["orbits"]:
        for v in set(itertools.permutations(row["v"])):
            u=v[1:];sgn=1 if next(x for x in u if x)>0 else -1;u=tuple(sgn*a for a in u)
            for t,q in row["offsets"]:
                if sgn*t in early[u]:assert early[u][sgn*t]==q
                early[u][sgn*t]=q
    by_w=defaultdict(list)
    for row in csv.DictReader((P/"cpp-high.csv").open()):
        w=tuple(int(row[k]) for k in ("A","B","d"))
        if w[2] not in ds:continue
        a=tuple(int(row[f"a{i}"]) for i in range(3));b=tuple(int(row[f"b{i}"]) for i in range(3));nu=int(row["m"])
        by_w[w].append((a,b,nu))
    hist=defaultdict(Counter);stats=[];late=[]
    for i,(w,pairs) in enumerate(sorted(by_w.items()),1):
        d=w[2];assert 0<w[0]<w[1]<d
        alpha,beta,_=m.bezout3(w);points={}
        for a,b,nu in pairs:
            for s,q in early[a].items():
                if q<nu:continue
                u,v,D=m.cross(a,b);sgn=1 if D>0 else -1
                u,v,D=sgn*u,sgn*v,sgn*D
                g,rem=divmod(D,d);assert not rem and u==g*w[0] and v==g*w[1]
                for t in range(-2*q,2*q+1):
                    L=sgn*(s*b[1]-t*a[1]);K=sgn*(a[0]*t-b[0]*s)
                    c,rem=divmod(-alpha*L-beta*K,g)
                    if rem:continue
                    r=c%d;x,rx=divmod(L+u*r,D);y,ry=divmod(K+v*r,D)
                    if rx or ry:continue
                    pt=(x,y,r)
                    if pt in points:assert points[pt]==q
                    points[pt]=q
        counts=Counter();nonzero=0
        for x,q0 in points.items():
            q=m.first_ray(w,x,36)
            if not q:
                for degree in range(37,args.max_degree+1):
                    if late_degree(w,x,degree):q=degree;break
                late.append([list(w),list(x),q0,q])
            assert not q or q>=25
            counts[q]+=1
            if q==q0:continue
            hist[d][q0,x[2]]-=1
            hist[d][q,x[2]]+=1
            nonzero+=1
        stats.append(dict(d=d,w=list(w),candidates=len(points),nonzero=nonzero,first_counts=dict(counts)))
        m.slope_groups.cache_clear()
        if i%20==0:print(i,len(by_w),flush=True)
    out=dict(denominators=sorted(ds),max_degree=args.max_degree,slopes=len(stats),candidates=sum(r["candidates"] for r in stats),nonzero_rays=sum(r["nonzero"] for r in stats),stats=stats,late=late,phases={str(d):[[j,r,v] for (j,r),v in sorted(hist[d].items()) if v] for d in sorted(ds)})
    args.output.write_text(json.dumps(out,separators=(',',':'))+'\n')
    print("slopes",out["slopes"],"candidates",out["candidates"],"nonzero rays",out["nonzero_rays"],"beyond 36",len(late))
    for d,rows in out["phases"].items():
        print(d,len(rows),dict(Counter(j for j,r,v in rows)),sorted(set(j for j,r,v in rows)))
if __name__=="__main__":main()
