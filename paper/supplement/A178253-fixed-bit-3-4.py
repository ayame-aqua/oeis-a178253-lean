#!/usr/bin/env python3
"""Exact integer certificates for fixed lowest positive bit positions."""
from functools import cache
from fractions import Fraction
from math import comb

def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def weight(c):
    return c.bit_count()

@cache
def least(a,b,c):
    y=a+(1<<b)+(1<<c)
    return next(e for e in range(1,129) if weight(y**e)%2)

def poly_mul(p,q):
    r = [0]*(len(p)+len(q)-1)
    for i,u in enumerate(p):
        for j,v in enumerate(q):
            r[i+j] += u*v
    return r

def ray(b0,db,c0,dc,low=9):
    # y(t)=P(2**t), t=0,1,2,..., with b=b0+db*t and c=c0+dc*t.
    p=[0]*(max(db,dc)+1)
    p[0]=low
    p[db]+=1<<b0
    p[dc]+=1<<c0
    pm=[1]
    for m in range(1,129):
        pm=poly_mul(pm,p)
        nz=[(i,x.bit_length()) for i,x in enumerate(pm) if x]
        if sum(map(weight,pm))%2:
            T=max((w+g-1)//g for (i,w),(j,_) in zip(nz,nz[1:]) for g in (j-i,))
            finite=[]
            for t in range(T):
                b,c=b0+db*t,c0+dc*t
                finite.append((b,c,least(low,b,c)))
            return m,T,finite
    raise ValueError(("missing ray exponent",b0,db,c0,dc))

def families(M,B,m_min):
    # Cover all near coincidences |p*b-q*c|<B in the M-th expansion.
    # For b>=B, 1<=p<q would force |p*b-q*c|>=B.
    for b in range(m_min,B):
        yield b,0,b+1,1
    slopes=sorted({Fraction(p,q) for p in range(1,M+1) for q in range(1,p+1)})
    for slope in slopes:
        p,q=slope.numerator,slope.denominator
        for d in range(1-B,B):
            if p==q and d>=0:
                continue
            b0=next(b for b in range(q) if (p*b-d)%q==0)
            c0=(p*b0-d)//q
            ceil=lambda a,b: -(-a//b)
            t=ceil(B-b0,q)
            if p>q:
                t=max(t,ceil(1-c0+b0,p-q))
            b,c=b0+q*t,c0+p*t
            require(b>=B and c>b and p*b-q*c==d,(p,q,d,b,c))
            require(b-q<B or c-p<=b-q,("first point",p,q,d,b,c))
            yield b,q,c,p

def verify(a,M,expected=None):
    low,m_min=1+(1<<a),a+1
    coeffs=[comb(M,j)*comb(M-j,k)*low**(M-j-k)
            for j in range(M+1) for k in range(M-j+1)]
    B=max(coeffs).bit_length()
    total=sum(map(weight,coeffs))
    require(total%2==1,"separated case")
    rows=[ray(*fam,low) for fam in families(M,B,m_min)]
    tail=[v for m,T,fs in rows for _,_,v in fs]
    distinct={(b,c) for m,T,fs in rows for b,c,v in fs}
    max_tail=max(tail)
    max_infinite=max([M]+[m for m,T,fs in rows])
    require(max_tail>max_infinite,"sharpness not certified")
    attaining=sorted({(b,c) for m,T,fs in rows for b,c,v in fs if v==max_tail})
    stats=(B,total,len(rows),len(tail),len(distinct),max_infinite,max_tail,attaining)
    if expected is not None:
        require(stats==expected,("unexpected certificate result",a,stats))
    print(f"a={a}; separated m={M}; width={B}; separated digit sum={total}",flush=True)
    print(f"{len(rows)} rays; {len(tail)} tail entries ({len(distinct)} distinct)",flush=True)
    print(f"Eventual bound {max_infinite}; sharp uniform bound {max_tail} at {attaining}",flush=True)
    least.cache_clear()

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("a",type=int,nargs="*",default=[3,4])
    args=p.parse_args()
    tests={
        3:(5,(16,97,306,53500,50940,11,18,[(106,116)])),
        4:(6,(25,225,583,200382,192422,12,20,[(52,65),(115,152)])),
    }
    for a in args.a:
        M,expected=tests[a]
        verify(a,M,expected)
