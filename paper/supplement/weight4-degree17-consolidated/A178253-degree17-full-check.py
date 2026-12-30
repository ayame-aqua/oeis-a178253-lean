#!/usr/bin/env python3
"""Exact degree-17 certificate verification and independent reproducible enumeration."""
import argparse, concurrent.futures, csv, importlib.util, json, math, subprocess
from fractions import Fraction
from pathlib import Path
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("check",P/"A178253-slope-stream-check.py")
check=importlib.util.module_from_spec(spec);spec.loader.exec_module(check)
def read(p):return json.loads(p.read_text())
def h(rows):return {(d,r):v for d,r,v in rows}
def verify():
    cert=read(P/"A178253-degree17-full.json")
    with (P/"A178253-degree17-histogram.csv").open() as f:
        cert["row"]["phase_histogram"]=[[int(r["d"]),int(r["r"]),int(r["signed_count"])] for r in csv.DictReader(f)]
    J=cert["J"];assert J==17 and cert["halo"]==34
    hist=h(cert["row"]["phase_histogram"])
    assert len(hist)==len(cert["row"]["phase_histogram"])
    assert all(1<=d<=J*J and 0<=r<d and v for (d,r),v in hist.items())
    seen=set()
    for shard in cert["shards"]:
        ds=set(shard["denominators"]);assert not seen&ds;seen.update(ds)
    assert seen==set(range(1,J*J+1))
    assert sum(s["rays"] for s in cert["shards"])==cert["rays"]
    assert sum(s["directions"] for s in cert["shards"])==cert["directions"]
    assert max(s["largest_set"] for s in cert["shards"])==cert["largest_set"]
    top=read(P/"A178253-degree17-top-audit.json")
    for d,vals in top["hist"].items():
        d=int(d);assert vals==[hist.get((d,r),0) for r in range(d)]
    audit=read(P/"A178253-degree17-python-audit.json")
    assert audit["row"]["phase_histogram"]==[x for x in cert["row"]["phase_histogram"] if x[0] in audit["denominators"]]
    assert json.loads(json.dumps(check.analyze(J,hist)))==cert["row"]
    L=math.lcm(*range(1,J*J+1))
    assert Fraction(sum(v*(L//d) for (d,r),v in hist.items()),L)==Fraction(cert["row"]["line_correction"])
    assert cert["row"]["line_orders"]==list(range(2,J*J+1))
    fac=read(P/"A178253-degree17-factor-stats.json")
    assert len(fac["shards"])==289
    assert sorted(s["denominator"] for s in fac["shards"])==list(range(1,290))
    assert sum(s["rays"] for s in fac["shards"])==fac["rays"]==cert["rays"]
    assert sum(s["directions"] for s in fac["shards"])==fac["directions"]==cert["directions"]
    assert sum(s["certified"] for s in fac["shards"])==fac["certified"]
    assert sum(s["maskRays"] for s in fac["shards"])==fac["maskRays"]
    assert all(s["certified"]<=s["directions"] and s["maskRays"]<=s["rays"] for s in fac["shards"])
    assert max(s["largest_set"] for s in fac["shards"])==fac["largest_set"]
    print("complete certificate:",cert["rays"],cert["directions"],len(hist))
    print("factor candidate count:",fac["rays"],"certified slopes:",fac["certified"])
    print("mean B_17 =",cert["row"]["mean_B_j"])
    return cert,fac
def reproduce(cert,fac,out,workers,ds,engine):
    out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    J=17;todo=[d for d in ds if not (out/f"d{d}.json").exists()]
    if engine in ("cpp","factor"):
        source=P/("A178253-slope-stream-fast.cpp" if engine=="cpp" else "A178253-slope-stream-factor.cpp")
        binary=out/("slope-"+engine)
        subprocess.run(["g++","-O3","-std=c++17",str(source),"-o",str(binary)],check=True)
        command=[str(binary)]
    else:command=["node",str(P/"A178253-slope-stream-batch.cjs")]
    def worker(i):
        group=todo[i::workers]
        if group:subprocess.run(command+[str(J),"0",",".join(map(str,group)),str(out)],check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:list(ex.map(worker,range(workers)))
    expected=h(cert["row"]["phase_histogram"])
    baseline={s["denominators"][0]:s for s in cert["shards"]}
    factors={s["denominator"]:s for s in fac["shards"]}
    for d in ds:
        data=read(out/f"d{d}.json");hist={}
        for k,v in data["hist"][J].items():
            e,r=map(int,k.split(","));assert e==d and 0<=r<d
            if v:hist[e,r]=v
        assert hist=={k:v for k,v in expected.items() if k[0]==d},d
        b=factors[d] if engine=="factor" else baseline[d]
        assert data["nw"]==b["directions"]
        if engine=="factor":assert (data["nr"],data["maxRays"])==(b["rays"],b["largest_set"])
        if engine=="factor":assert (data["certified"],data["maskRays"])==(b["certified"],b["maskRays"])
    print("exact reproduction for",len(ds),"denominators",engine)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--reproduce",type=Path)
    ap.add_argument("--workers",type=int,default=8);ap.add_argument("--denominators",default=",".join(map(str,range(1,290))))
    ap.add_argument("--engine",choices=["cpp","factor","node"],default="factor")
    args=ap.parse_args();cert,fac=verify()
    if args.reproduce:
        ds=sorted(set(map(int,args.denominators.split(","))))
        assert args.workers>=1 and all(1<=d<=289 for d in ds)
        reproduce(cert,fac,args.reproduce,args.workers,ds,args.engine)
