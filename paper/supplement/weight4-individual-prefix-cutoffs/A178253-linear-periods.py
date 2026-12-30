#!/usr/bin/env python3
"""Exact rank-one calculation for weight-four linear-coefficient oscillations.

Python 3.10+, standard library only. No enumeration of a global period.
Run: python3 A178253-linear-periods.py --csv-dir . --audit
Use --output periods.json for a full uncompressed rational representation.
"""
from __future__ import annotations
import argparse, csv, json, math, time
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path

MAX_P, MAX_T, MAX_M = 24, 47, 36
OFFSETS = tuple(range(-MAX_T, MAX_T+1))
ALL = (1 << len(OFFSETS)) - 1
FACT = [math.factorial(i) for i in range(MAX_M+1)]

@lru_cache(None)
def comps(m, k=4):
    if k == 1: return ((m,),)
    return tuple((i,)+a for i in range(m+1) for a in comps(m-i,k-1))

@lru_cache(None)
def parts(p, cap, length):
    if p == 0: return ((),)
    if length == 0: return ()
    return tuple((i,)+a for i in range(min(p,cap),0,-1)
                 for a in parts(p-i,i,length-1))

def directions():
    """One representative of each sign-permutation orbit, with multiplicity."""
    for p in range(1,MAX_P+1):
        ps = parts(p,p,3)
        for i,P in enumerate(ps):
            for Q in ps[i:]:
                if len(P)+len(Q)>4 or math.gcd(*P,*Q)!=1: continue
                v=P+tuple(-q for q in Q)+(0,)*(4-len(P)-len(Q))
                mult=24//math.prod(math.factorial(c) for c in Counter(v).values())
                if P == Q: mult//=2
                yield p,v,mult

def coeff(m,e):
    return FACT[m]//math.prod(FACT[x] for x in e)

COEFF = [dict((e,coeff(m,e)) for e in comps(m)) for m in range(MAX_M+1)]
GENERIC = [sum(c.bit_count() for c in row.values())%2 for row in COEFF]

@lru_cache(maxsize=160000)
def flip_mask(c):
    """Offsets where this chain reverses generic parity."""
    old=sum(x.bit_count() for x in c)%2
    mask=((sum(c).bit_count()%2)^old)<<MAX_T
    for h in range(1,min(MAX_T,max(c).bit_length()-1)+1):
        a=b=0
        for x,y in zip(c,reversed(c)):
            a=(a<<h)+x
            b=(b<<h)+y
        # b aligns c[0] at 0 and c[i] at +i*h; a reverses it.
        mask|=((b.bit_count()%2)^old)<<(MAX_T+h)
        mask|=((a.bit_count()%2)^old)<<(MAX_T-h)
    return mask

def chain_patterns(v,p,m):
    """Odd-multiplicity non-singleton chains. Each start has e-v invalid."""
    neg=tuple(max(-x,0) for x in v)
    pos=tuple(i for i,x in enumerate(v) if x>0)
    ni=tuple(i for i,x in enumerate(v) if x<0)
    patterns=set()
    for w in comps(m-p):
        e=tuple(x+y for x,y in zip(neg,w))
        if all(e[i]>=v[i] for i in pos): continue
        length=1+min(e[i]//(-v[i]) for i in ni)
        chain=tuple(COEFF[m][tuple(e[i]+j*v[i] for i in range(4))]
                    for j in range(length))
        if chain in patterns: patterns.remove(chain)
        else: patterns.add(chain)
    return patterns

def classify(v,p):
    unresolved=ALL
    if p==1: unresolved ^= 1<<MAX_T
    result={}
    for m in range(1,MAX_M+1):
        mask=ALL if GENERIC[m] else 0
        if not unresolved: break
        if m>=p:
            for c in chain_patterns(v,p,m): mask ^= flip_mask(c)
        hit=mask&unresolved
        while hit:
            bit=hit&-hit
            result[bit.bit_length()-1-MAX_T]=m
            hit^=bit
            unresolved^=bit
    if unresolved:
        raise AssertionError(("unclassified",v,[t for t in OFFSETS if unresolved>>(t+MAX_T)&1]))
    return result

def divisors(d):
    return [e for e in range(1,d+1) if d%e==0]

@lru_cache(None)
def ramanujan(d):
    # Sum over roots of exact order d, using all-root orthogonality.
    proper=[e for e in divisors(d) if e<d]
    return tuple((d if n==0 else 0)-sum(ramanujan(e)[n%e] for e in proper)
                 for n in range(d))

def root_trace(v,d):
    """Return integer numerator vector and denominator for trace A(z) z^-n.

    A(z)=1/(prod_{d|w} w * prod_{d∤w}(1-z^w)).
    Only called at pole order r-2.
    """
    w=[abs(x) for x in v if x]
    g=list(ramanujan(d));den=1
    for a in w:
        if a%d==0: den*=a
        else:
            order=d//math.gcd(d,a)
            g=[sum((order-1-l)*g[(n-l*a)%d] for l in range(order))
               for n in range(d)]
            den*=order
    return g,den

def local_periods(v,p):
    """Yield (d, denominator, map offset -> integer period-d differences).

    These are the periodic linear coefficients in V(N+1)-V(N).
    """
    w=[abs(x) for x in v if x];r=len(w)
    if r<3: return
    for d in range(2,max(w)+1):
        s=sum(a%d==0 for a in w)
        if s!=r-2: continue
        g,den=root_trace(v,d)
        # Inclusion-exclusion, only positive leading targets.
        terms=Counter()
        for mask in range(1<<r):
            a=p-sum(w[i] for i in range(r) if mask>>i&1)
            if a>0:
                terms[a]+=(-1)**mask.bit_count()*a**(s-1)
        terms={a:c for a,c in terms.items() if c}
        # Depends only on t modulo d. Difference is automatically mean-zero.
        rows=[]
        for t in range(d):
            u=[sum(c*g[(a*n+t-p)%d] for a,c in terms.items()) for n in range(d)]
            rows.append(tuple(u[(n+1)%d]-u[n] for n in range(d)))
        if any(any(row) for row in rows): yield d,den,rows

def addrow(dst, row, scale):
    for i,x in enumerate(row):
        if x: dst[i]+=scale*x

def exact_order_components(row):
    """Decompose period d into exact Fourier orders e | d by rational averages."""
    d=len(row); result={}
    for e in divisors(d):
        av=[sum(row[r::e],Fraction())/(d//e) for r in range(e)]
        for f,part in result.items():
            if e%f==0:
                for r in range(e): av[r]-=part[r%f]
        if any(av): result[e]=av
    return result


def slice_lead(v):
    """Leading coefficient V(n)/n^(b-1) of primitive nonzero sum-zero vector."""
    w=[abs(x) for x in v if x]; r=len(w)
    p=sum(x for x in v if x>0)
    num=sum((-1)**mask.bit_count() * max(p-sum(w[i] for i in range(r) if mask>>i&1),0)**(r-1)
            for mask in range(1<<r))
    return Fraction(num,math.factorial(r-1)*math.prod(w))

def unfiltered_v2(v,t):
    w=[abs(x) for x in v if x];r=len(w)
    if r==2:return Fraction(-abs(t))
    p=sum(x for x in v if x>0)
    # Pole at 1 second coefficient, including t-p shift (sum w/2=p).
    num=sum((-1)**mask.bit_count()*a**(r-2)
            for mask in range(1<<r)
            if (a:=p-sum(w[i] for i in range(r) if mask>>i&1))>0)
    assert num==0  # symmetry about p, derivative of continuous slice density
    return Fraction(t*num,math.factorial(r-2)*math.prod(w))

def set_partitions(n):
    if n==0:
        yield ()
        return
    for P in set_partitions(n-1):
        yield P+((n-1,),)
        for i in range(len(P)):
            yield P[:i]+(P[i]+(n-1,),)+P[i+1:]

PARTITIONS=tuple(set_partitions(4))
assert len(PARTITIONS)==15

@lru_cache(None)
def repeat_terms(v):
    """Terms in [n²] of the distinct-position count, apart from the original."""
    terms=[]
    for P in PARTITIONS:
        if len(P)==4:continue
        mu=math.prod((-1)**(len(B)-1)*math.factorial(len(B)-1) for B in P)
        u=tuple(sum(v[i] for i in B) for B in P)
        g=math.gcd(*u)
        if g==0:
            if len(P)==2: terms.append((0,Fraction(mu)))
            # len(P)==3 and t=0 would be a forbidden repeated-position normal.
        elif len(P)==3:
            terms.append((g,mu*slice_lead(tuple(x//g for x in u))))
    return terms

def plane_coefficients(v,t,lead):
    v2=unfiltered_v2(v,t)+sum((c for g,c in repeat_terms(v)
                               if (t==0 if g==0 else t%g==0)),Fraction())
    return 3*lead, 3*lead+2*v2

def slow_classify(v,t):
    """Independent full-coset calculation for selected audit cases."""
    for m in range(1,MAX_M+1):
        groups=defaultdict(list)
        for e,c in COEFF[m].items():
            key=tuple(v[0]*e[i]-v[i]*e[0] for i in range(1,4))
            groups[key].append((e[0]*t,c))
        parity=0
        for row in groups.values():
            lo=min(a for a,c in row)
            s=0
            for a,c in row:
                shift,rem=divmod(a-lo,v[0])
                assert rem==0
                s+=c<<shift
            parity^=s.bit_count()%2
        if parity:return m
    raise AssertionError((v,t))

def audit():
    """Independent lattice DP + local-period interpolation; no root traces in DP."""
    count=0; slow_count=0
    for idx,(p,v,mult) in enumerate(directions()):
        w=[abs(x) for x in v if x];r=len(w);z=4-r
        P=math.lcm(*w)
        N=80+idx%P
        offsets=(-47,((17*v[0]+13*v[1]+7*v[2]+idx)%95)-47,47)
        limit=p*(N+2*P+2)+47
        dp=[0]*(limit+1);dp[0]=1
        for a in w:
            for j in range(a,limit+1):dp[j]+=dp[j-a]
        terms=Counter()
        for mask in range(1<<r):
            a=p-sum(w[i] for i in range(r) if mask>>i&1)
            terms[a]+=(-1)**mask.bit_count()
        def V(n,t):
            return n**z*sum(c*dp[a*n+t-p] for a,c in terms.items() if a*n+t-p>=0)
        def U(n,t):return V(n+1,t)-V(n,t)
        locals_=list(local_periods(v,p));lead=slice_lead(v)
        for t in offsets:
            for n in (N,N+1):
                u0,u1,u2=(U(n+i*P,t) for i in range(3))
                aa=Fraction(u2-2*u1+u0,2*P*P)
                bb=Fraction(u1-u0,P)-aa*(2*n+P)
                dynamic=sum((Fraction(rows[t%d][n%d],den) for d,den,rows in locals_),Fraction())
                assert aa==3*lead,(v,t,n,aa,lead)
                assert bb==3*lead+2*unfiltered_v2(v,t)+dynamic,(v,t,n,bb,dynamic)
                count+=1
        if idx%41==0:
            for t in (offsets[1], 1):
                if p==1 and t==0:continue
                assert slow_classify(v,t)==classify(v,p)[t],(v,t)
                slow_count+=1
    print("independent DP/interpolation checks:",count,
          "full-coset checks:",slow_count,flush=True)

def run(progress=False):
    accum=defaultdict(lambda:defaultdict(lambda:defaultdict(lambda:None)))
    # accum[j][d][den] integer vector; defer Fraction arithmetic to aggregation.
    count=0;hist=Counter(); vectors=list(directions()); planeA=defaultdict(Fraction); planeB=defaultdict(Fraction)
    t0=time.monotonic()
    for index,(p,v,mult) in enumerate(vectors,1):
        js=classify(v,p);count+=len(js)
        hist.update(js.values())
        lead=slice_lead(v)
        for t,j in js.items():
            if j==24:continue
            A,B=plane_coefficients(v,t,lead)
            for q,sgn in [(j,mult),(24,-mult)]:
                planeA[q]+=sgn*A/24
                planeB[q]+=sgn*B/24
        for d,den,rows in local_periods(v,p):
            for t,j in js.items():
                if j==24:continue
                row=rows[t%d]
                if not any(row):continue
                for q,sgn in [(j,mult),(24,-mult)]:
                    if accum[q][d][den] is None: accum[q][d][den]=[0]*d
                    dst=accum[q][d][den]
                    for n,x in enumerate(row):dst[n]+=sgn*x
        if progress and index%50==0:
            print("classified",index,"/",len(vectors),
                  "time",round(time.monotonic()-t0,1),flush=True)
    modes={}
    for j in range(2,MAX_M+1):
        by_e=defaultdict(lambda:None)
        for d,denrows in accum[j].items():
            row=[Fraction() for _ in range(d)]
            for den,x in denrows.items():addrow(row,x,Fraction(1,24*den))
            for e,r in exact_order_components(row).items():
                if by_e[e] is None:by_e[e]=[Fraction() for _ in range(e)]
                addrow(by_e[e],r,1)
        modes[j]={e:tuple(r) for e,r in sorted(by_e.items()) if any(r)}
        assert 1 not in modes[j]
        for e,r in modes[j].items():
            assert all(r[n]==-r[(-1-n)%e] for n in range(e))
            assert all(sum(r[i::f],Fraction())==0 for f in divisors(e) if f<e for i in range(f))
            if j<24:assert e<=j
    # All identities are checked on short modes, never on a global period.
    for e in set(e for row in modes.values() for e in row):
        assert all(sum((modes[j].get(e,(0,)*e)[i] for j in modes),Fraction())==0
                   for i in range(e))
    assert sum(planeA.values())==sum(planeB.values())==0
    return modes, len(vectors),count,hist,planeA,planeB

def values(modes,d):
    return [sum((r[n%e] for e,r in modes.items()),Fraction()) for n in range(d)]

def period(modes):
    return math.lcm(*modes.keys())

def write_csv(directory,modes,A,B):
    directory.mkdir(parents=True,exist_ok=True)
    with (directory/"A178253-linear-periods-summary.csv").open("w",newline="") as f:
        wr=csv.writer(f,lineterminator="\n")
        wr.writerow(["j","least_period","exact_orders","A_j","plane_mean_B_j"])
        for j,row in modes.items():
            wr.writerow([j,period(row)," ".join(map(str,row)),str(A[j]),str(B[j])])
    with (directory/"A178253-linear-periods-modes.csv").open("w",newline="") as f:
        wr=csv.writer(f,lineterminator="\n")
        wr.writerow(["j","order","denominator","first_half_numerators_N_mod_order"])
        for j,row in modes.items():
            for e,r in row.items():
                den=math.lcm(*(x.denominator for x in r))
                half=[int(x*den) for x in r[:e//2]]
                reconstructed=tuple(Fraction(half[n],den) if n<e//2 else
                    -Fraction(half[e-1-n],den) if e-1-n<e//2 else Fraction()
                    for n in range(e))
                assert reconstructed==r
                wr.writerow([j,e,den," ".join(map(str,half))])

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",type=Path)
    ap.add_argument("--csv-dir",type=Path,help="write the two exact compact CSV tables")
    ap.add_argument("--progress",action="store_true")
    ap.add_argument("--audit",action="store_true",help="independent local lattice DP and full-coset checks")
    a=ap.parse_args()
    modes,nvec,nh,hist,planeA,planeB=run(a.progress)
    if a.audit:audit()
    # Independent supplied reference checks; not used to compute any table entry.
    refs={2:([ -1,1],4),3:([-1,-3,7,-7,3,1],12),
          4:([5,-9,-23,59,-27,-41,41,27,-59,23,9,-5],36),
          36:([1,-1],22)}
    for j,(nums,den) in refs.items():
        assert period(modes[j])==len(nums),(j,period(modes[j]),modes[j])
        assert values(modes[j],len(nums))==[Fraction(x,den) for x in nums],(j,values(modes[j],len(nums)))
    if a.csv_dir:write_csv(a.csv_dir,modes,planeA,planeB)
    print("representatives:",nvec,"representative/offset pairs:",nh)
    print("labelled hyperplanes:",sum(mult*(95-(p==1)) for p,v,mult in directions()))
    print("j,period,orders,A_j,plane_mean_B_j")
    for j,row in modes.items(): print(j,period(row)," ".join(map(str,row)),planeA[j],planeB[j],sep=",")
    print("common period:",math.lcm(*(period(r) for r in modes.values())))
    print("nonzero exact-order modes:",sum(map(len,modes.values())))
    data={"direction_orbits":nvec,"orbit_offset_pairs":nh,
          "histogram":dict(sorted(hist.items())),
          "common_period":math.lcm(*(period(r) for r in modes.values())),
          "rows":{str(j):{"period":period(row),"A":str(planeA[j]),"plane_mean_B":str(planeB[j]),"modes":{
              str(e):[str(x) for x in r] for e,r in row.items()}}
              for j,row in modes.items()}}
    if a.output:a.output.write_text(json.dumps(data,indent=2)+"\n")

if __name__=="__main__": main()


