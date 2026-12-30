#!/usr/bin/env python3
"""Independent exact generic weight-four parity through degree 36."""
from math import factorial
def generic(m):
    f=[factorial(i) for i in range(m+1)]
    p=0
    for a in range(m+1):
        for b in range(m-a+1):
            for c in range(m-a-b+1):
                d=m-a-b-c
                p^=(f[m]//(f[a]*f[b]*f[c]*f[d])).bit_count()&1
    return p
if __name__=="__main__":
    odd=[m for m in range(1,37) if generic(m)]
    assert odd==[24,32,36],odd
    print("generic odd parities through 36:",odd)
