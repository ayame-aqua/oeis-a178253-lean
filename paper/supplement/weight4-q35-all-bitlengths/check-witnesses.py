#!/usr/bin/env python3
"""Independent direct integer and separation audit of the 701 residue witnesses."""
import argparse,csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
J,D=35,701
# Degree-35 monomial positions; all lower degrees embed by padding e0.
COMPS=tuple((a,b,c) for a in range(J+1) for b in range(J-a+1) for c in range(J-a-b+1))
def check(row):
    r,A,B,d,a0,b0,T,N=(int(row[k]) for k in ('r','A','B','d','a0','b0','T_min_certified','first_certified_N'))
    assert d==D and 0<A<B<d and 0<=r<d and T>=0
    a,b,c=a0+A*T,b0+B*T,r+d*T
    assert c==N and 0<a<b<c
    # Gap bound at T, then forever because slopes are strictly increasing.
    groups={}
    for i,j,k in COMPS:
        s=i*A+j*B+k*d;t=i*a+j*b+k*c
        if s in groups:
            lo,hi=groups[s];groups[s]=(min(lo,t),max(hi,t))
        else:groups[s]=(t,t)
    seq=sorted(groups.items())
    assert all(lo2-hi1>=2*J+1 for (_,(_,hi1)),(_, (lo2,_)) in zip(seq,seq[1:]))
    # Direct ordinary binary integer powers at the certified start; no coset
    # classifier or candidate-ray code. Multiplication by four-bit y uses shifts.
    n=1
    for m in range(1,J+1):
        n=n+(n<<a)+(n<<b)+(n<<c)
        assert n.bit_count()%2==int(m==J),(r,m)
    return r,N
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--witnesses',type=Path,default=Path(__file__).resolve().parent/'witnesses.csv')
    p.add_argument('--workers',type=int,default=1)
    args=p.parse_args()
    with args.witnesses.open() as f:rows=list(csv.DictReader(f))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(check,rows,chunksize=4))
    assert sorted(r for r,N in results)==list(range(D))
    N0=max(N-D for r,N in results)+1
    print('All 701 direct integer power and gap checks passed. Certified N >=',N0,'(bit length >=',N0+1,').')
if __name__=='__main__':main()
