#!/usr/bin/env python3
"""Verify full degree-13 mean and bounded-coefficient period, optionally reproduce all rows."""
import argparse, concurrent.futures, importlib.util, json, math, subprocess
from fractions import Fraction
from pathlib import Path
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("check",here/"A178253-slope-stream-check.py")
check=importlib.util.module_from_spec(spec);spec.loader.exec_module(check)
def read(p):return json.loads(p.read_text())
def h(rows):return {(d,r):v for d,r,v in rows}
def verify():
    cert=read(here/"A178253-degree13-full.json");J=cert["J"]
    assert J==13 and cert["halo"]==26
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
    for name,key in (("A178253-degree13-selected.json","histogram"),
                     ("A178253-degree13-audit.json","row"),
                     ("A178253-degree13-low-python.json","row")):
        data=read(here/name)
        rows=data[key]["phase_histogram"] if key=="row" else data[key]
        audit=h(rows);ds={d for d,r in audit}
        assert audit=={k:v for k,v in hist.items() if k[0] in ds},name
    assert json.loads(json.dumps(check.analyze(J,hist)))==cert["row"]
    L=math.lcm(*range(1,J*J+1))
    assert Fraction(sum(v*(L//d) for (d,r),v in hist.items()),L)==Fraction(cert["row"]["line_correction"])
    assert cert["row"]["line_orders"]==list(range(2,J*J+1))
    print("complete certificate verified:",cert["rays"],cert["directions"],len(hist))
    print("mean B_13 =",cert["row"]["mean_B_j"])
    return cert
def reproduce(cert,out,workers,ds,engine):
    out=out.resolve();out.mkdir(parents=True,exist_ok=True)
    J=13;todo=[d for d in ds if not (out/f"d{d}.json").exists()]
    if engine=="cpp":
        binary=out/"slope-fast"
        subprocess.run(["g++","-O3","-std=c++17",str(here/"A178253-slope-stream-fast.cpp"),"-o",str(binary)],check=True)
        command=[str(binary)]
    else:
        command=["node",str(here/"A178253-slope-stream-batch.cjs")]
    def worker(i):
        group=todo[i::workers]
        if group:subprocess.run(command+[str(J),"0",",".join(map(str,group)),str(out)],check=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:list(ex.map(worker,range(workers)))
    expected=h(cert["row"]["phase_histogram"]);hist={};rays=directions=largest=0
    for d in ds:
        data=read(out/f"d{d}.json")
        for k,v in data["hist"][J].items():
            e,r=map(int,k.split(","));assert e==d and 0<=r<d
            if v:hist[e,r]=v
        rays+=data["nr"];directions+=data["nw"];largest=max(largest,data["maxRays"])
    assert hist=={k:v for k,v in expected.items() if k[0] in ds}
    if len(ds)==J*J:assert (rays,directions,largest)==(cert["rays"],cert["directions"],cert["largest_set"])
    print("exact reproduction for",len(ds),"denominators:",rays,directions,largest)
if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--reproduce",type=Path)
    ap.add_argument("--workers",type=int,default=8)
    ap.add_argument("--denominators",default=",".join(map(str,range(1,170))))
    ap.add_argument("--engine",choices=["cpp","node"],default="cpp")
    args=ap.parse_args();cert=verify()
    if args.reproduce:
        ds=sorted(set(map(int,args.denominators.split(","))))
        assert args.workers>=1 and all(1<=d<=169 for d in ds)
        reproduce(cert,args.reproduce,args.workers,ds,args.engine)
