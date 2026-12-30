#!/usr/bin/env python3
"""Check or independently re-enumerate the selected degree-13 denominators."""
import argparse, concurrent.futures, importlib.util, json, math, subprocess
from pathlib import Path
from fractions import Fraction
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("core",P/"A178253-slope-stream.py")
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
def mobius(n):
    a=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;a=-a
            if n%p==0:return 0
        p+=1
    return -a if n>1 else a
def ramanujan(e,k):
    g=math.gcd(e,k)
    return sum(d*mobius(e//d) for d in range(1,g+1) if g%d==0)
def read(p):return json.loads(p.read_text())
def verify():
    a=read(P/"A178253-degree13-selected.json");J=a["J"];n=J*J
    assert J==13 and a["halo"]==26
    h={(d,r):v for d,r,v in a["histogram"]}
    assert len(h)==len(a["histogram"])
    ps=[p for p in range(2,n+1) if all(p%d for d in range(2,math.isqrt(p)+1))]
    qs=[]
    for p in ps:
        q=p
        while q*p<=n:q*=p
        qs.append(q)
    ds=sorted({q*(n//q) for q in qs})
    assert set(map(int,a["witnesses"]))==set(ds)
    assert all(d in ds and 0<=r<d and v for (d,r),v in h.items())
    assert sorted(s["denominator"] for s in a["shards"])==ds
    assert sum(s["rays"] for s in a["shards"])==a["rays"]
    assert sum(s["directions"] for s in a["shards"])==a["directions"]
    assert max(s["largest_set"] for s in a["shards"])==a["largest_set"]
    for d in ds:
        assert d>n//2
        v=[h.get((d,r),0) for r in range(d)]
        _,rem=core.poly_divmod(v,core.cyclotomic(d))
        c=[ramanujan(d,k) for k in range(d)]
        norm=sum(x*y*c[(i-j)%d] for i,x in enumerate(v) if x for j,y in enumerate(v) if y)
        assert norm>0 and any(rem)
        assert a["witnesses"][str(d)]==dict(sum=sum(v),cyclotomic_remainder=rem,ramanujan_norm=str(norm))
    L=math.lcm(*ds)
    assert L==math.lcm(*range(1,n+1))
    assert all(a[k]==str(L) for k in ("forced_period","upper_period","minimum_C_period"))
    b=read(P/"A178253-degree13-audit.json")
    assert b["row"]["phase_histogram"]==[x for x in a["histogram"] if x[0] in b["denominators"]]
    core.prepare(J);_,plane,_=core.classify_normals(J,2*J)
    assert plane[J]==Fraction(b["row"]["plane"])==Fraction(-28051049229947,19978358400)
    for d,p in [(149,149),(151,151),(157,157),(163,163),(167,167),(169,13)]:
        assert d>n//2 and d%p==0
        assert plane[J].denominator%d!=0
        assert a["witnesses"][str(d)]["sum"]%p!=0
    print("C_13 exact least period:",L)
    print("all",len(ds),"selected cyclotomic remainders and integer Ramanujan norms nonzero")
    print("six new maximal mean-denominator prime powers certified")
    return ds,h,a
def reproduce(ds,h,a,out,workers):
    J=13;out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    todo=[d for d in ds if not (out/f"d{d}.json").exists()]
    def worker(i):
        group=todo[i::workers]
        if group:
            subprocess.run(["node",str(P/"A178253-slope-stream-batch.cjs"),str(J),"0",",".join(map(str,group)),str(out)],check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:list(ex.map(worker,range(workers)))
    hist={};rays=directions=largest=0
    for d in ds:
        b=read(out/f"d{d}.json")
        for k,v in b["hist"][J].items():
            e,r=map(int,k.split(","));assert e==d and 0<=r<d
            if v:hist[e,r]=v
        rays+=b["nr"];directions+=b["nw"];largest=max(largest,b["maxRays"])
    assert hist==h and (rays,directions,largest)==(a["rays"],a["directions"],a["largest_set"])
    print("all selected denominator shards reproduced exactly")
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--reproduce",type=Path);ap.add_argument("--workers",type=int,default=8);args=ap.parse_args()
    ds,h,a=verify()
    if args.reproduce:
        assert args.workers>=1
        reproduce(ds,h,a,args.reproduce,args.workers)
