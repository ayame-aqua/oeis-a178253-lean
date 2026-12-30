#!/usr/bin/env python3
"""Exact slope-first streaming terminal-degree ray enumeration at weight four.

Standalone standard-library Python. No global-period traversal.
Example: python3 A178253-slope-stream.py 12 --workers 8 --output j12.json
"""
import argparse, json, math, time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, combinations
from pathlib import Path

@lru_cache(None)
def comps(n,k=4):
    if k==1:return ((n,),)
    return tuple((i,)+a for i in range(n+1) for a in comps(n-i,k-1))

@lru_cache(None)
def parts(p,cap,length):
    if p==0:return ((),)
    if length==0:return ()
    return tuple((i,)+q for i in range(min(p,cap),0,-1) for q in parts(p-i,i,length-1))

def directions(J):
    for p in range(1,J+1):
        ps=parts(p,p,3)
        for i,P in enumerate(ps):
            for Q in ps[i:]:
                if len(P)+len(Q)>4 or math.gcd(*P,*Q)!=1:continue
                v=P+tuple(-q for q in Q)+(0,)*(4-len(P)-len(Q))
                mult=24//math.prod(math.factorial(c) for c in Counter(v).values())
                if P==Q:mult//=2
                yield p,v,mult

COEFF=[]
def prepare(J):
    COEFF.clear()
    for m in range(J+1):
        COEFF.append({e:math.factorial(m)//math.prod(math.factorial(x) for x in e) for e in comps(m)})

def coset_model(v,p,J,H):
    """Independent complete-coset calculation, plus exact initial-overlap offsets."""
    q={};active=set();terminal=set()
    allowed=set(range(-H,H+1))
    if p==1:allowed.remove(0)
    for m in range(2,J+1):
        if m<p:continue
        groups=defaultdict(list)
        for e,c in COEFF[m].items():
            key=tuple(v[0]*e[i]-v[i]*e[0] for i in range(1,4))
            groups[key].append((e[0],c))
        generic=sum(c.bit_count() for c in COEFF[m].values())%2
        chains=[]
        for group in groups.values():
            if len(group)<2:continue
            lo=min(x for x,c in group)
            chain=[]
            for x,c in group:
                rank,rem=divmod(x-lo,v[0])
                assert rem==0
                chain.append((rank,c))
            chain.sort()
            chains.append(chain)
            for (i,c),(j,d) in combinations(chain,2):
                for a in range(c.bit_length()):
                    if not(c>>a&1):continue
                    for b in range(d.bit_length()):
                        if not(d>>b&1):continue
                        t,rem=divmod(a-b,j-i)
                        if not rem and t in allowed:
                            active.add(t)
                            if m==J:terminal.add(t)
        for t in allowed-q.keys():
            parity=generic
            for chain in chains:
                lo=min(i*t for i,c in chain)
                parity^=sum(c.bit_count() for i,c in chain)%2
                parity^=sum(c<<(i*t-lo) for i,c in chain).bit_count()%2
            if parity:q[t]=m
    return q,active,terminal

def slice_lead(v):
    w=[abs(x) for x in v if x];r=len(w);p=sum(x for x in v if x>0)
    num=sum((-1)**mask.bit_count()*max(p-sum(w[i] for i in range(r) if mask>>i&1),0)**(r-1)
            for mask in range(1<<r))
    return Fraction(num,math.factorial(r-1)*math.prod(w))

def partitions(n):
    if n==0:yield ();return
    for P in partitions(n-1):
        yield P+((n-1,),)
        for i in range(len(P)):
            yield P[:i]+(P[i]+(n-1,),)+P[i+1:]

def plane_mean(v,t):
    lead=slice_lead(v)
    v2=Fraction(-abs(t)) if sum(bool(x) for x in v)==2 else Fraction()
    for P in partitions(4):
        if len(P)==4:continue
        mu=math.prod((-1)**(len(B)-1)*math.factorial(len(B)-1) for B in P)
        u=tuple(sum(v[i] for i in B) for B in P)
        g=math.gcd(*u)
        if g==0:
            if len(P)==2 and t==0:v2+=mu
            assert len(P)!=3 or t!=0
        elif len(P)==3 and t%g==0:v2+=mu*slice_lead(tuple(x//g for x in u))
    return 3*lead+2*v2

def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]

def egcd(a,b):
    if b==0:return abs(a),(1 if a>=0 else -1),0
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y

def bezout3(w):
    g,s,t=egcd(w[0],w[1]);g2,u,v=egcd(g,w[2])
    assert g2==1
    return s*u,t*u,v

def classify_normals(J,H):
    """Normalized sorted-coordinate normals, map each allowed offset to q<=J or 0."""
    normals={};means=defaultdict(Fraction);terminal_hits={}
    for p,v,mult in directions(J):
        js,active,terminal=coset_model(v,p,J,H)
        for t,j in js.items():means[j]+=Fraction(mult,24)*plane_mean(v,t)
        for a in set(permutations(v)):
            u=a[1:]
            sign=1 if next(x for x in u if x)>0 else -1
            u=tuple(sign*x for x in u)
            row=tuple(js.get(sign*t,0) if 0<js.get(sign*t,0)<=J else 0
                      for t in range(-H,H+1))
            hits=frozenset(sign*t for t in active if not(p==1 and t==0))
            last=frozenset(sign*t for t in terminal)
            if u in normals:
                assert normals[u]==(p,row,hits) and terminal_hits[u]==last
            else:
                normals[u]=(p,row,hits);terminal_hits[u]=last
    return normals,means,terminal_hits

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

@lru_cache(None)
def slope_groups(w,m):
    groups=defaultdict(list)
    for e,c in COEFF[m].items():groups[dot(e[1:],w)].append((e[1:],c))
    patterns=set()
    generic=sum(c.bit_count() for c in COEFF[m].values())%2
    for group in groups.values():
        if len(group)<2:continue
        a=group[0][0]
        pattern=tuple((tuple(e[i]-a[i] for i in range(3)),c) for e,c in group)
        if pattern in patterns:patterns.remove(pattern)
        else:patterns.add(pattern)
    pairs=[];long=[]
    for g in patterns:
        old=sum(c.bit_count() for e,c in g)%2
        if len(g)==2:
            c,d=g[0][1],g[1][1];p=g[1][0]
            pairs.append((p,c,d,c.bit_length(),d.bit_length(),old))
        else:long.append((g,old))
    return generic,pairs,long

def first_ray(w,x,J):
    for m in range(2,J+1):
        parity,pairs,long=slope_groups(w,m)
        for p,c,d,lc,ld,old in pairs:
            h=dot(p,x)
            if h>=lc or -h>=ld:continue
            val=c+(d<<h) if h>=0 else (c<<(-h))+d
            parity^=(val.bit_count()%2)^old
        for group,old in long:
            terms=[(dot(e,x),c) for e,c in group]
            lo=min(a for a,c in terms)
            parity^=(sum(c<<(a-lo) for a,c in terms).bit_count()%2)^old
        if parity:return m
    return 0

def slope_normals(J, denominators=None):
    """Yield ((A,B,d), sorted primitive normal tuple) with rank two.

    Normals are three coordinates, their omitted entry being minus their sum.
    Each projected coordinate tuple is primitive and sign-normalized.
    """
    if denominators is None:
        denominators = range(1, J*J + 1)
    for d in sorted(set(denominators)):
        if not 1 <= d <= J*J:
            raise ValueError("invalid primitive denominator")
        for B in range(d + 1):
            g = math.gcd(B, d)
            M = d // g
            beta = pow(B // g, -1, M) if M != 1 else 0
            for A in range(B + 1):
                if math.gcd(A, g) != 1:
                    continue
                normals = []
                for i in range(J // g + 1):
                    x = g * i
                    r = (-A * i * beta) % M
                    lo = 0 if i == 0 else -J
                    y0 = lo + (r - lo) % M
                    for y in range(y0, J - x + 1, M):
                        if x == 0 and y == 0:
                            continue
                        z, rem = divmod(-A*x - B*y, d)
                        assert rem == 0
                        if math.gcd(x, y, z) != 1:
                            continue
                        p = sum(max(0, v) for v in (-x-y-z, x, y, z))
                        if p <= J:
                            normals.append((x, y, z))
                if len(normals) >= 2:
                    yield (A, B, d), tuple(normals)



WORKER_J=WORKER_H=0
WORKER_NORMALS={}
WORKER_TERMINAL={}

def init_stream(J,H,normals,terminal):
    global WORKER_J,WORKER_H,WORKER_NORMALS,WORKER_TERMINAL
    WORKER_J,WORKER_H,WORKER_NORMALS,WORKER_TERMINAL=J,H,normals,terminal
    prepare(J)

def stream_slope(item):
    """One slope, one finite de-duplicated set of canonical intercepts."""
    w,ns=item
    J,H=WORKER_J,WORKER_H
    normals,terminal=WORKER_NORMALS,WORKER_TERMINAL
    alpha,beta,_=bezout3(w)
    d=w[2]
    points=set()
    for a,b in combinations(ns,2):
        u,v,det=cross(a,b)
        assert det
        if det<0:
            a,b=b,a
            u,v,det=-u,-v,-det
        g,rem=divmod(det,d)
        assert not rem and u==g*w[0] and v==g*w[1]
        for s in range(-H,H+1):
            if normals[a][0]==1 and s==0:continue
            choices=range(-H,H+1) if s in terminal[a] else terminal[b]
            for t in choices:
                if normals[b][0]==1 and not t:continue
                A=s*b[1]-t*a[1]
                B=a[0]*t-b[0]*s
                c0,rem=divmod(-alpha*A-beta*B,g)
                if rem:continue
                c0%=d
                a0,ra=divmod(A+u*c0,det)
                b0,rb=divmod(B+v*c0,det)
                if ra or rb:continue
                if not w[0] and a0<=0:continue
                if w[0]==w[1] and b0<=a0:continue
                if w[1]==d and c0<=b0:continue
                points.add((a0,b0,c0))
    orth=[(v,*normals[v][:2]) for v in ns]
    hist=Counter()
    nonzero=0
    for x in points:
        a=int(first_ray(w,x,J)==J)
        for v,p,row in orth:
            t=dot(v,x)
            if abs(t)<=H and (p!=1 or t!=0):
                a-=row[t+H]==J
        if a:
            hist[x[2]]+=a
            nonzero+=1
    slope_groups.cache_clear()
    return d,len(points),nonzero,hist

def run_stream(J,H,ds,workers):
    from concurrent.futures import ProcessPoolExecutor,wait,FIRST_COMPLETED
    prepare(J)
    normals,means,terminal=classify_normals(J,H)
    hist=Counter()
    rays=directions=nonzero=largest=0
    def add(result):
        nonlocal rays,directions,nonzero,largest
        d,n,k,row=result
        rays+=n;directions+=1;nonzero+=k;largest=max(largest,n)
        hist.update({(d,r):v for r,v in row.items()})
        if directions%5000==0:print(directions,rays,flush=True)
    iterator=iter(slope_normals(J,ds))
    if workers==1:
        init_stream(J,H,normals,terminal)
        for item in iterator:add(stream_slope(item))
    else:
        with ProcessPoolExecutor(max_workers=workers,initializer=init_stream,
                                 initargs=(J,H,normals,terminal)) as pool:
            pending=set()
            for item in iterator:
                pending.add(pool.submit(stream_slope,item))
                if len(pending)>=workers*4:
                    done,pending=wait(pending,return_when=FIRST_COMPLETED)
                    for f in done:add(f.result())
            while pending:
                done,pending=wait(pending,return_when=FIRST_COMPLETED)
                for f in done:add(f.result())
    return hist,means[J],rays,directions,nonzero,largest

def poly_divmod(a,b):
    a=list(a); q=[0]*max(0,len(a)-len(b)+1)
    for k in range(len(q)-1,-1,-1):
        q[k]=a[k+len(b)-1]
        for i,x in enumerate(b): a[k+i]-=q[k]*x
    return q,a[:len(b)-1]

@lru_cache(None)
def cyclotomic(e):
    a=[-1]+[0]*(e-1)+[1]
    for d in range(1,e):
        if e%d==0:
            a,r=poly_divmod(a,cyclotomic(d))
            assert not any(r)
    return tuple(a)

def phase_analysis(j,h):
    h={k:a for k,a in h.items() if a}
    L=math.lcm(*(d for d,r in h))
    residues={}
    for e in range(2,j*j+1):
        v=[0]*e
        for (d,r),a in h.items():
            if d%e==0: v[r%e]+=a*(L//d)
        _,rem=poly_divmod(v,cyclotomic(e))
        if any(rem): residues[e]=[str(Fraction(c,L)) for c in rem]
    orders=list(residues)
    forced=math.lcm(*(e for e in orders if e>j))
    upper=math.lcm(*range(1,j+1),*orders)
    return {"phase_histogram":[[d,r,a] for (d,r),a in sorted(h.items())],
            "line_orders":orders,"forced_period":forced,"upper_period":upper,
            "cyclotomic_remainders":residues}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("J",type=int)
    ap.add_argument("--halo",type=int)
    ap.add_argument("--workers",type=int,default=1)
    ap.add_argument("--denominators")
    ap.add_argument("--output",type=Path,required=True)
    args=ap.parse_args()
    J=args.J;H=args.halo or 2*J
    assert 2<=J<24 and 2*J<=H<=47 and args.workers>=1
    ds=sorted(set(map(int,args.denominators.split(",")))) if args.denominators else list(range(1,J*J+1))
    hist,plane,rays,directions,nonzero,largest=run_stream(J,H,ds,args.workers)
    h={k:a for k,a in hist.items() if a}
    row={"phase_histogram":[[d,r,a] for (d,r),a in sorted(h.items())],
         "plane":str(plane),"partial_line_correction":str(sum((Fraction(a,d) for (d,r),a in h.items()),Fraction()))}
    full=ds==list(range(1,J*J+1))
    if full:
        row.update(phase_analysis(J,h))
        row["line_correction"]=row["partial_line_correction"]
        row["mean_B_j"]=str(plane+Fraction(row["line_correction"]))
        for k in ("forced_period","upper_period"):row[k]=str(row[k])
        row["minimum_C_period"]=row["upper_period"] if row["forced_period"]==row["upper_period"] else None
    out={"J":J,"halo":H,"denominators":ds,"rays":rays,"directions":directions,"nonzero":nonzero,"largest_set":largest,"full":full,"row":row}
    args.output.write_text(json.dumps(out,indent=2)+"\n")
    print(J,directions,rays,nonzero,largest,row.get("mean_B_j"),flush=True)

if __name__=="__main__":main()

