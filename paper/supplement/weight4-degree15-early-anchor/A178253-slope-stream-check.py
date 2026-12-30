#!/usr/bin/env python3
"""Merge disjoint degree-twelve shards, recover Bbar and certify C periods.
The independent Ramanujan test uses exact integers; no full-cycle traversal.
"""
import argparse,json,math,importlib.util
from pathlib import Path
from fractions import Fraction
from collections import Counter
spec=importlib.util.spec_from_file_location('stream',Path(__file__).with_name('A178253-slope-stream.py'))
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)

def mobius(n):
    mu=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;mu=-mu
            if n%p==0:return 0
        p+=1
    return -mu if n>1 else mu

def ramanujan(e,k):
    g=math.gcd(e,k)
    return sum(d*mobius(e//d) for d in range(1,g+1) if g%d==0)

def analyze(J,h):
    s.prepare(J)
    _,planes,_=s.classify_normals(J,2*J)
    row=s.phase_analysis(J,h)
    plane=planes[J]
    line=sum((Fraction(a,d) for (d,r),a in h.items()),Fraction())
    L=math.lcm(*range(1,J*J+1))
    modes=[]
    for e in range(2,J*J+1):
        v=[0]*e
        for (d,r),a in h.items():
            if d%e==0:v[r%e]+=a*(L//d)
        c=[ramanujan(e,k) for k in range(e)]
        norm=sum(a*b*c[(i-j)%e] for i,a in enumerate(v) if a for j,b in enumerate(v) if b)
        assert norm>=0
        if norm:modes.append(e)
    assert modes==row['line_orders']
    row.update(plane=str(plane),line_correction=str(line),mean_B_j=str(plane+line))
    for k in ('forced_period','upper_period'):row[k]=str(row[k])
    row["minimum_C_period"]=row["upper_period"] if row["forced_period"]==row["upper_period"] else None
    return row

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('J',type=int);ap.add_argument('directory',type=Path)
    ap.add_argument('--output',type=Path,required=True)
    a=ap.parse_args();J=a.J
    h=Counter();seen=set();rays=directions=largest=0;shards=[]
    for p in sorted(a.directory.glob('shard*.json')):
        n=p.stem.removeprefix('shard')
        ds=set(map(int,(p.parent/('ds'+n)).read_text().strip().split(',')))
        assert not seen&ds
        seen.update(ds)
        data=json.loads(p.read_text())
        for k,v in data['hist'][J].items():
            d,r=map(int,k.split(','))
            assert d in ds and 0<=r<d
            h[(d,r)]+=v
        rays+=data['nr'];directions+=data['nw'];largest=max(largest,data['maxRays'])
        shards.append(dict(denominators=sorted(ds),rays=data['nr'],directions=data['nw'],largest_set=data['maxRays']))
    assert seen==set(range(1,J*J+1))
    h={k:v for k,v in h.items() if v}
    row=analyze(J,h)
    out=dict(J=J,halo=2*J,rays=rays,directions=directions,largest_set=largest,shards=shards,row=row)
    a.output.write_text(json.dumps(out,indent=2)+'\n')
    print('rays',rays,'directions',directions,'largest live set',largest,'phase entries',len(h))
    print('plane',row['plane'],'line',row['line_correction'],'Bbar',row['mean_B_j'])
    print('orders',row['line_orders'],'minimal period',row['minimum_C_period'])

if __name__=='__main__':main()
