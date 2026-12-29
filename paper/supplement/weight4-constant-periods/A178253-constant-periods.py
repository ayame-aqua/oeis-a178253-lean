#!/usr/bin/env python3
"""Exact rank-two ray phases and bounded-coefficient periods at weight four.

Standalone standard-library Python. No global-period traversal.
Example: python3 A178253-constant-periods.py 6 --output phases6.json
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
    q={};active=set()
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
                        if not rem and t in allowed:active.add(t)
        for t in allowed-q.keys():
            parity=generic
            for chain in chains:
                lo=min(i*t for i,c in chain)
                parity^=sum(c.bit_count() for i,c in chain)%2
                parity^=sum(c<<(i*t-lo) for i,c in chain).bit_count()%2
            if parity:q[t]=m
    return q,active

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
    normals={};means=defaultdict(Fraction)
    for p,v,mult in directions(J):
        js,active=coset_model(v,p,J,H)
        for t,j in js.items():means[j]+=Fraction(mult,24)*plane_mean(v,t)
        for a in set(permutations(v)):
            u=a[1:]
            sign=1 if next(x for x in u if x)>0 else -1
            u=tuple(sign*x for x in u)
            row=tuple(js.get(sign*t,0) if 0<js.get(sign*t,0)<=J else 0
                      for t in range(-H,H+1))
            hits=frozenset(sign*t for t in active if not(p==1 and t==0))
            if u in normals:assert normals[u]==(p,row,hits)
            else:normals[u]=(p,row,hits)
    return normals,means

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def lines(normals,H,brute=False,all_pairs=False):
    """Generate allowed rays x0+T*w once, with 0<=x0_c<w_c."""
    by_w=defaultdict(set)
    keys=list(normals)
    for a,b in combinations(keys,2):
        gvec=cross(a,b);g=math.gcd(*gvec)
        if not g:continue
        if gvec[2]<0:a,b=b,a;gvec=tuple(-x for x in gvec)
        w=tuple(x//g for x in gvec)
        if not (0<=w[0]<=w[1]<=w[2] and w[2]>0):continue
        det=gvec[2]
        alpha,beta,gamma=bezout3(w)
        rows=by_w[w]
        # c=0 rational point (A/det,B/det,0).
        # The unique residue c0 modulo w_c is forced by Bezout.
        for t1 in range(-H,H+1):
            if normals[a][0]==1 and t1==0:continue
            choices=range(-H,H+1) if all_pairs or t1 in normals[a][2] else normals[b][2]
            for t2 in choices:
                if normals[b][0]==1 and t2==0:continue
                A=t1*b[1]-t2*a[1]
                B=a[0]*t2-b[0]*t1
                if brute:
                    found=[]
                    for c0 in range(w[2]):
                        a0,ra=divmod(A+gvec[0]*c0,det)
                        b0,rb=divmod(B+gvec[1]*c0,det)
                        if not ra and not rb:found.append((a0,b0,c0))
                    assert len(found)<=1
                    if not found:continue
                    a0,b0,c0=found[0]
                else:
                    C=-(alpha*A+beta*B)
                    c0,rem=divmod(C,g)
                    if rem:continue
                    c0%=w[2]
                    a0,ra=divmod(A+gvec[0]*c0,det)
                    b0,rb=divmod(B+gvec[1]*c0,det)
                    if ra or rb:continue
                if w[0]==0 and a0<=0:continue
                if w[1]==w[0] and b0<=a0:continue
                if w[2]==w[1] and c0<=b0:continue
                rows.add((a0,b0,c0))
    return {w:r for w,r in by_w.items() if r}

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

WORKER_NORMALS={}
WORKER_J=WORKER_H=0

def init_worker(J,H,normals):
    global WORKER_J,WORKER_H,WORKER_NORMALS
    prepare(J); WORKER_J=J; WORKER_H=H; WORKER_NORMALS=normals

def process_slope(item):
    w,points=item
    J,H,normals=WORKER_J,WORKER_H,WORKER_NORMALS
    orth=[(v,p,row) for v,(p,row,hits) in normals.items() if dot(v,w)==0]
    phase=defaultdict(Counter);nonzero=Counter()
    for x in points:
        delta=Counter()
        q=first_ray(w,x,J)
        if q:delta[q]+=1
        near=0
        for v,p,row in orth:
            t=dot(v,x)
            if abs(t)>H or (p==1 and t==0):continue
            near+=1
            j=row[t+H]
            if j:delta[j]-=1
        assert near>=2
        for j,a in delta.items():
            if a:
                phase[j][w[2],x[2]]+=a
                nonzero[j]+=1
    slope_groups.cache_clear()
    return dict(phase),nonzero

def run(J,progress=False,halo=None,brute=False,all_pairs=False,workers=1):
    assert 2<=J<24
    H=2*J if halo is None else halo
    assert 2*J<=H<=47
    prepare(J);normals,means=classify_normals(J,H)
    t0=time.monotonic()
    by_w=lines(normals,H,brute,all_pairs)
    nr=sum(map(len,by_w.values()))
    print("J",J,"normals",len(normals),"directions",len(by_w),"rays",nr,
          "enumeration seconds",round(time.monotonic()-t0,2),flush=True)
    phase=defaultdict(Counter);nonzero=Counter()
    def collect(results):
        for ix,(h,c) in enumerate(results):
            for j,row in h.items():phase[j].update(row)
            nonzero.update(c)
            if progress and ix%100==0:print("slope",ix,"/",len(by_w),flush=True)
    if workers==1:
        init_worker(J,H,normals)
        collect(map(process_slope,by_w.items()))
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=workers,initializer=init_worker,
                                 initargs=(J,H,normals)) as pool:
            collect(pool.map(process_slope,by_w.items(),chunksize=8))
    numer=defaultdict(Counter)
    for j,h in phase.items():
        for (d,r),a in h.items():numer[j][d]+=a
    correction={j:sum((Fraction(a,d) for d,a in numer[j].items()),Fraction())
                for j in range(2,J+1)}
    print("nonzero correction rays",dict(nonzero),flush=True)
    return correction,{j:dict(sorted((d,a) for d,a in numer[j].items() if a))
                       for j in range(2,J+1)},len(normals),len(by_w),nr,means,phase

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

def square_count(N):
    return sum(((1+(1<<a)+(1<<b)+(1<<c))**2).bit_count()%2
               for c in range(3,N+1) for b in range(2,c) for a in range(1,b))

def main():
    ap=argparse.ArgumentParser();ap.add_argument("J",type=int)
    ap.add_argument("--output",type=Path);ap.add_argument("--progress",action="store_true")
    ap.add_argument('--halo',type=int,help='increase the near-relation cutoff for independent checks')
    ap.add_argument('--brute',action='store_true',help='independent c-residue enumeration of lattice rays')
    ap.add_argument('--all-pairs',action='store_true',help='disable the proven initial-overlap filter')
    ap.add_argument("--workers",type=int,default=1,help="optional parallel slope evaluation")
    a=ap.parse_args();assert a.workers>=1
    corr,detail,nn,nw,nr,planes,phase=run(a.J,a.progress,a.halo,a.brute,a.all_pairs,a.workers)
    rows={j:{"plane":str(planes[j]),"line_correction":str(corr[j]),
            "mean_B_j":str(planes[j]+corr[j]),"slope_numerators":detail[j]}
          for j in corr}
    for j,row in rows.items():
        row.update(phase_analysis(j,phase[j]))
        if j==2:
            assert row["upper_period"]==2
            assert square_count(49)==4834 and square_count(50)==5034
            row["minimum_C_period"]=2
        elif row["forced_period"]==row["upper_period"]:
            row["minimum_C_period"]=row["upper_period"]
        else:
            row["minimum_C_period"]=None
        print(j, row["mean_B_j"], row["line_orders"], row["forced_period"], row["upper_period"],flush=True)
        # Decimal strings preserve large periods in JSON readers using binary64.
        for k in ("forced_period","upper_period","minimum_C_period"):
            if row[k] is not None:row[k]=str(row[k])
    if a.output:a.output.write_text(json.dumps({"J":a.J,"all_pairs":a.all_pairs,"halo":a.halo or 2*a.J,"normals":nn,"directions":nw,"rays":nr,"rows":rows},indent=2)+"\n")
if __name__=="__main__":main()
