#!/usr/bin/env python3
"""Exact extrema of fixed-bit-length shell slopes, using only the archived D modes.
Python 3.10+, standard library. No traversal of the global period.
"""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction
from math import gcd, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent

def primes(n):
    out = set()
    d = 2
    while d*d <= n:
        if n % d == 0:
            out.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out

def read_modes(path):
    modes = defaultdict(dict)
    with path.open() as f:
        for row in csv.DictReader(f):
            j, e, den = (int(row[k]) for k in ('j','order','denominator'))
            half = list(map(int,row['first_half_numerators_N_mod_order'].split()))
            assert len(half) == e//2 and den > 0 and e not in modes[j]
            a = half + ([0] if e % 2 else []) + [-x for x in reversed(half)]
            assert len(a) == e and any(a)
            # Exact primitive mode: all proper divisor residue class sums vanish.
            for d in range(1,e):
                if e % d == 0:
                    assert all(sum(a[r::d]) == 0 for r in range(d))
            b = [a[r]-a[(r-1)%e] for r in range(e)]
            assert any(b) and sum(b)==0 and all(b[r]==b[-r%e] for r in range(e))
            modes[j][e] = (den,b)
    return modes

def crt(residues):
    x, P = 0, 1
    for r,p in residues:
        assert gcd(P,p)==1
        # p=1 can occur only in the constant row.
        x += P*((r-x)*pow(P,-1,p)%p)
        P *= p
    return x%P

def extrema(A, modes, period, brute=False):
    if not modes:
        assert period == 1
        return 2*A,2*A,0,0,1,1,1
    assert lcm(*modes)==period
    # Graph components via union of shared primes, independent of ordering.
    adj={p:set() for p in primes(period)}
    for e in modes:
        ps=primes(e)
        for p in ps:
            adj[p].update(ps-{p})
    comps=[]
    remain=set(adj)
    while remain:
        stack=[min(remain)];comp=set()
        while stack:
            p=stack.pop()
            if p not in comp:
                comp.add(p);stack.extend(adj[p]-comp)
        remain-=comp;comps.append(comp)
    scale=lcm(A.denominator,*(den for den,b in modes.values()))
    base=int(2*A*scale)
    weights={e:[v*(scale//den) for v in b] for e,(den,b) in modes.items()}
    mi=ma=base
    lows=[];highs=[];nmin=nmax=1;ps=[]
    for c in comps:
        orders=[e for e in weights if primes(e)<=c]
        assert orders
        p=lcm(*orders);ps.append(p)
        # Sum short-period sequences by repeating each integer row.
        vals=[0]*p
        for e in orders:
            w=weights[e]
            for r in range(p):
                vals[r]+=w[r%e]
        lo,hi=min(vals),max(vals)
        mi+=lo;ma+=hi
        lows.append((vals.index(lo),p));highs.append((vals.index(hi),p))
        nmin*=vals.count(lo);nmax*=vals.count(hi)
    assert prod(ps)==period
    rmi,rma=crt(lows),crt(highs)
    def value(n):
        return base+sum(w[n%e] for e,w in weights.items())
    assert value(rmi)==mi and value(rma)==ma
    if brute:
        values=[value(n) for n in range(period)]
        assert (min(values),max(values),values.count(mi),values.count(ma))==(mi,ma,nmin,nmax)
    return Fraction(mi,scale),Fraction(ma,scale),rmi,rma,nmin,nmax,max(ps)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--summary',type=Path,default=HERE/'A178253-weight4-distribution-summary.csv')
    ap.add_argument('--modes',type=Path,default=HERE/'A178253-weight4-D-modes.csv')
    ap.add_argument('--output',type=Path)
    ap.add_argument('--check',type=Path,default=HERE/'shell-slopes.csv')
    args=ap.parse_args()
    modes=read_modes(args.modes);rows=[];sA=Fraction();sum_modes=defaultdict(dict)
    with args.summary.open() as f:
        for row in csv.DictReader(f):
            j=int(row['j']);A=Fraction(row['A_j']);P=int(row['least_period_D_j'])
            sA+=A
            for e,(den,b) in modes[j].items():
                dst=sum_modes[e]
                for r,v in enumerate(b):
                    dst[r]=dst.get(r,Fraction())+Fraction(v,den)
            lo,hi,rmi,rma,nmin,nmax,block=extrema(A,modes[j],P,brute=(j<=12))
            rows.append(dict(j=j,least_period=P,min_shell_slope=f'{lo.numerator}/{lo.denominator}',
                max_shell_slope=f'{hi.numerator}/{hi.denominator}',residue_attaining_min=rmi,
                residue_attaining_max=rma,min_residue_count=nmin,max_residue_count=nmax,largest_CRT_block=block))
            if j==24:assert hi<0
            elif j==35:assert lo==hi==0
            else:assert lo>0
    assert [r['j'] for r in rows]==list(range(2,37))
    assert sA==0 and all(v==0 for d in sum_modes.values() for v in d.values())
    assert min(Fraction(r['min_shell_slope']) for r in rows if r['j'] not in (24,35))==Fraction(313,209)
    assert max(r['largest_CRT_block'] for r in rows)==55440
    if args.output:
        with args.output.open('w') as f:
            w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    if args.check.exists():
        with args.check.open() as f:
            old=list(csv.DictReader(f))
        assert len(old)==len(rows)
        # CRT may return a different attaining residue; directly replay saved one.
        for r,s in zip(rows,old):
            j=r['j'];assert int(s['j'])==j
            for k in r:
                if k not in ('residue_attaining_min','residue_attaining_max'):
                    assert str(r[k])==s[k],(j,k,r[k],s[k])
            for k,end in [('residue_attaining_min','min_shell_slope'),('residue_attaining_max','max_shell_slope')]:
                n=int(s[k]);assert 0<=n<r['least_period']
                # Mean slope 2A recovered from source summary, not from extrema.
                with args.summary.open() as af:
                    a=next(Fraction(t['A_j']) for t in csv.DictReader(af) if int(t['j'])==j)
                assert 2*a+sum(Fraction(b[n%e],den) for e,(den,b) in modes[j].items())==Fraction(s[end])
    print('Verified 35 exact shell extrema, primitive modes, all signs and witnesses; largest CRT block = 55440.')
if __name__=='__main__':
    main()
