#!/usr/bin/env python3
"""Exact terminal-degree and denominator-band ray enumeration at weight four.

Standalone standard-library Python. No global-period traversal.
Example: python3 A178253-terminal-bands.py 11 --target-only --workers 6 --output j11.json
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

def lines(normals,H,brute=False,all_pairs=False,low=1,high=10**9,allowed_d=None):
    """Generate allowed rays x0+T*w once, with 0<=x0_c<w_c."""
    by_w=defaultdict(set)
    keys=list(normals)
    for a,b in combinations(keys,2):
        gvec=cross(a,b);g=math.gcd(*gvec)
        if not g:continue
        if gvec[2]<0:a,b=b,a;gvec=tuple(-x for x in gvec)
        w=tuple(x//g for x in gvec)
        if not (0<=w[0]<=w[1]<=w[2] and low<=w[2]<=high and (allowed_d is None or w[2] in allowed_d)):continue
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
WORKER_TARGET=False

def init_worker(J,H,normals,target=False):
    global WORKER_J,WORKER_H,WORKER_NORMALS,WORKER_TARGET
    prepare(J); WORKER_J=J; WORKER_H=H; WORKER_NORMALS=normals; WORKER_TARGET=target

def process_slope(item):
    w,points=item
    J,H,normals=WORKER_J,WORKER_H,WORKER_NORMALS
    orth=[(v,p,row) for v,(p,row,hits) in normals.items() if dot(v,w)==0]
    phase=defaultdict(Counter);nonzero=Counter()
    for x in points:
        delta=Counter()
        q=first_ray(w,x,J)
        if q and (not WORKER_TARGET or q==J):delta[q]+=1
        near=0
        for v,p,row in orth:
            t=dot(v,x)
            if abs(t)>H or (p==1 and t==0):continue
            near+=1
            j=row[t+H]
            if j and (not WORKER_TARGET or j==J):delta[j]-=1
        assert near>=2
        for j,a in delta.items():
            if a:
                phase[j][w[2],x[2]]+=a
                nonzero[j]+=1
    slope_groups.cache_clear()
    return dict(phase),nonzero

# Fresh-contact candidate generator; the broader lines(...) route is retained for audit.

def contact_lines(normals, H, J, workers=1, terminal=None, low=1, high=10**9,allowed_d=None):
    """Initial-overlap pairs plus fresh output-bit contacts."""
    from functools import lru_cache

    by_w = defaultdict(set)

    @lru_cache(131072)
    def geometry(a, b):
        gvec = cross(a, b)
        g = math.gcd(*gvec)
        if not g or gvec[2] <= 0:
            return None
        w = tuple(x // g for x in gvec)
        if not (0 <= w[0] <= w[1] <= w[2] and low<=w[2]<=high and (allowed_d is None or w[2] in allowed_d)):
            return None
        return gvec, g, w, bezout3(w)

    def add(a, s, b, t):
        det = a[0] * b[1] - a[1] * b[0]
        if not det:
            return
        if det < 0:
            a, b, s, t = b, a, t, s
            det = -det
        geom = geometry(a, b)
        if geom is None:
            return
        (u, v, _), g, w, (alpha, beta, _) = geom
        A, B = s * b[1] - t * a[1], a[0] * t - b[0] * s
        c, rem = divmod(-alpha * A - beta * B, g)
        if rem:
            return
        c %= w[2]
        a0, ra = divmod(A + u * c, det)
        b0, rb = divmod(B + v * c, det)
        if ra or rb:
            return
        if w[0] == 0 and a0 <= 0:
            return
        if w[0] == w[1] and b0 <= a0:
            return
        if w[1] == w[2] and c <= b0:
            return
        by_w[w].add((a0, b0, c))

    if terminal is None:terminal={a:hits for a,(_,_,hits) in normals.items()}
    active = [(a, hits) for a, (_, _, hits) in normals.items() if hits]
    for (a, hits_a), (b, hits_b) in combinations(active, 2):
        if not a[0] * b[1] - a[1] * b[0]:
            continue
        for s in hits_a:
            for t in (hits_b if s in terminal[a] else terminal[b]):
                add(a, s, b, t)

    tasks=[(a,p,terminal[a],H,J,low,high,allowed_d) for a,(p,_,hits) in normals.items() if terminal[a]]
    def insert(results):
        for a,second in results:
            for t,equations in second.items():
                for b,off in equations:add(a,t,b,off)
    if workers==1:
        insert(map(contact_anchor,tasks))
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=workers,initializer=prepare,initargs=(J,)) as pool:
            insert(pool.map(contact_anchor,tasks,chunksize=1))
    return dict(by_w)


def contact_anchor(item):
    @lru_cache(None)
    def allowed(b):
        v=cross(a,b)
        if v[2]<0:v=tuple(-x for x in v)
        if not (0<=v[0]<=v[1]<=v[2] and v[2]>0):return False
        d=v[2]//math.gcd(*v)
        return low<=d<=high and (allowed_d is None or d in allowed_d)
    def bits(v):
        while v:
            z=v&-v
            yield z.bit_length()-1
            v^=z
    a,p,hits,H,J,low,high,allowed_d=item
    if not hits:return a,{}
    @lru_cache(65536)
    def relation(e,f):
        b=(e[0]-f[0],e[1]-f[1],e[2]-f[2])
        g=math.gcd(*b)
        assert g
        b=tuple(x//g for x in b)
        if next(x for x in b if x)<0:
            b=tuple(-x for x in b);g=-g
        if not allowed(b):return None
        return b,g
    k = next(i for i, x in enumerate(a) if x)
    # Deduplicate the second equations for each anchor offset across
    # degrees and coefficient bits before solving any lattice equations.
    second = {t: set() for t in hits}
    for m in range(max(2, p), J + 1):
        groups = defaultdict(list)
        raw_terms = []
        for full, c in COEFF[m].items():
            e = full[1:]
            key = tuple(a[k] * e[i] - a[i] * e[k] for i in range(3))
            groups[key].append((e, c))
            raw_terms.append((e, tuple(bits(c)), key))
        chains = [(key, group) for key, group in groups.items() if len(group)>1]
        @lru_cache(4096)
        def raw_contacts(e,u,key):
            dest=set()
            for f,vs,other in raw_terms:
                if key==other:continue
                rel=relation(e,f)
                if rel is None:continue
                b,g=rel
                for v in vs:
                    off,rem=divmod(v-u,g)
                    if not rem:
                        assert abs(off)<=H
                        dest.add((b,off))
            return dest
        for t in hits:
            fresh_terms = []
            # Singleton groups cannot generate a fresh bit.
            for key, group in chains:
                origin = min(group, key=lambda item: item[0][k] * t)[0]
                terms = sorted((((e[k] - origin[k]) // a[k]) * t, e, c)
                               for e, c in group)
                raw = value = 0
                for shift, _, c in terms:
                    raw |= c << shift
                    value += c << shift
                fresh = value & ~raw
                if not fresh: continue
                reps = defaultdict(set)
                at = 0
                for i in bits(fresh):
                    while at + 1 < len(terms) and terms[at+1][0] <= i:
                        at += 1
                    shift, e, _ = terms[at]
                    assert 0 <= i - shift <= 2 * m
                    reps[e].add(i-shift)
                fresh_terms.extend((e, tuple(us), key) for e,us in reps.items())
            if not fresh_terms: continue
            # Every compressed bit is either raw or fresh.
            # Keeping even consumed raw bits only enlarges the candidate set.
            dest = second[t]
            for e, us, key in fresh_terms:
                for u in us:dest.update(raw_contacts(e,u,key))
                for f, vs, other in fresh_terms:
                    if key == other: continue
                    rel=relation(e,f)
                    if rel is None:continue
                    b,g=rel
                    for u in us:
                        for v in vs:
                            off,rem=divmod(v-u,g)
                            if not rem:
                                assert abs(off)<=H
                                dest.add((b,off))
    return a,second


def run(J,progress=False,halo=None,brute=False,all_pairs=False,workers=1,contacts=False,target=False,low=1,high=None,allowed_d=None):
    assert 2<=J<24
    H=2*J if halo is None else halo
    assert 2*J<=H<=47
    high=J*J if high is None else high
    assert 1<=low<=high<=J*J
    prepare(J);normals,means,terminal=classify_normals(J,H)
    normals={a:r for a,r in normals.items() if r[0]*J>=low}
    terminal={a:terminal[a] for a in normals}
    t0=time.monotonic()
    by_w=contact_lines(normals,H,J,workers,terminal if target else None,low,high,allowed_d) if contacts else lines(normals,H,brute,all_pairs,low,high,allowed_d)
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
        init_worker(J,H,normals,target)
        collect(map(process_slope,by_w.items()))
    else:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(max_workers=workers,initializer=init_worker,
                                 initargs=(J,H,normals,target)) as pool:
            collect(pool.map(process_slope,by_w.items(),chunksize=8))
    numer=defaultdict(Counter)
    for j,h in phase.items():
        for (d,r),a in h.items():numer[j][d]+=a
    correction={j:sum((Fraction(a,d) for d,a in numer[j].items()),Fraction())
                for j in ([J] if target else range(2,J+1))}
    print("nonzero correction rays",dict(nonzero),flush=True)
    return correction,{j:dict(sorted((d,a) for d,a in numer[j].items() if a))
                       for j in correction},len(normals),len(by_w),nr,means,phase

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
    ap.add_argument("--contacts",action="store_true",help="use two-active-or-fresh-contact candidate theorem")
    ap.add_argument("--target-only",action="store_true",help="compute only the terminal first-degree row")
    ap.add_argument("--min-d",type=int,default=1)
    ap.add_argument("--max-d",type=int)
    ap.add_argument("--denominators",type=str,help="comma-separated distinct primitive largest coordinates")
    a=ap.parse_args();assert a.workers>=1
    allowed_d=frozenset(map(int,a.denominators.split(","))) if a.denominators else None
    if allowed_d:
        assert min(allowed_d)>=1 and max(allowed_d)<=a.J*a.J
        a.min_d=min(allowed_d);a.max_d=max(allowed_d)
    if a.target_only and not (a.brute or a.all_pairs):a.contacts=True
    high=a.max_d if a.max_d is not None else a.J*a.J
    full=(a.min_d==1 and high==a.J*a.J and allowed_d is None)
    if a.contacts and (a.brute or a.all_pairs):
        ap.error('--contacts is incompatible with --brute and --all-pairs (broader generator audits)')
    corr,detail,nn,nw,nr,planes,phase=run(a.J,a.progress,a.halo,a.brute,a.all_pairs,a.workers,a.contacts,a.target_only,a.min_d,high,allowed_d)
    if not full:
        rows={j:{"partial_line_correction":str(corr[j]),"phase_histogram":[[d,r,v] for (d,r),v in sorted(phase[j].items()) if v],"slope_numerators":detail[j]} for j in corr}
        if a.output:a.output.write_text(json.dumps({"J":a.J,"target_only":a.target_only,"band":[a.min_d,high],"denominators":sorted(allowed_d) if allowed_d else None,"halo":a.halo or 2*a.J,"rays":nr,"directions":nw,"normals":nn,"rows":rows},indent=2)+"\n")
        return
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
    if a.output:a.output.write_text(json.dumps({"J":a.J,"target_only":a.target_only,"band":[a.min_d,high],"contacts":a.contacts,"all_pairs":a.all_pairs,"halo":a.halo or 2*a.J,"normals":nn,"directions":nw,"rays":nr,"rows":rows},indent=2)+"\n")
if __name__=="__main__":main()
