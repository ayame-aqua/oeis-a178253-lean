# Independent verification: weight four, 9 modulo 16

This Python certificate independently verifies an existing result, not a new sharp bound. The upstream Lean theorem is in [science-prince's merged PR #285328](https://github.com/lefttosolve2/open-math-agents/pull/285328), which builds on [QYshen-0521's PR #203997](https://github.com/lefttosolve2/open-math-agents/pull/203997) and credits the statement and earlier reductions, including [ayame-aqua's PR #191454](https://github.com/lefttosolve2/open-math-agents/pull/191454). This repository's exact-integer checker, [`A178253-fixed-bit-3-4.py`](A178253-fixed-bit-3-4.py), is separate from that Lean formalization.

## Statement

Write s₂(n) for the number of ones in the binary expansion of n. For every 4 ≤ b < c, let y = 9 + 2ᵇ + 2ᶜ. There is an m ≤ 18 for which s₂(yᵐ) is odd. The bound is sharp, and equality for the least such m occurs exactly at (b,c) = (106,116). By binary shifting, the same upper bound applies when the odd part of a weight-four integer has this form.

## 1. The separated region

In the fifth power, the 21 terms indexed by j,k ≥ 0 with j+k ≤ 5 have respective exponents jb+kc and coefficients

    C(5,j) C(5−j,k) 9^(5−j−k).

The largest coefficient is 59049 < 2^16, and the sum of their binary weights is 97. If their exponent starts differ pairwise by at least 16, there are no carries between blocks. Therefore s₂(y^5) = 97 in this region.

## 2. Covering the complement by 306 one-parameter families

For each b with 4 ≤ b < 16, use the single family b fixed, c = b+1+t, t ≥ 0. There are 12 such families.

Suppose b ≥ 16. Any pair of exponent starts at distance less than 16 gives a nonzero relation |p b−q c| < 16 with 1 ≤ q ≤ p ≤ 5. Indeed, if one difference coefficient is zero or both nonzero coefficients have the same sign, the distance is at least b. If the coefficients have opposite signs we can orient the difference as p b−q c with p,q > 0. If p<q, then q c−p b ≥ b since c>b. Thus none of these other cases can produce a distance less than 16.

Reduce p,q by their gcd. It suffices to cover all reduced slopes obtained from 1 ≤ q ≤ p ≤ 5 and all integer d with |d|≤15 in p b−q c=d. When p=q=1 only d<0 is possible. For each slope and d, the integral solutions with b≥16 and c>b are exactly

    (b,c) = (b₀+qt,c₀+pt),  t ≥ 0,

where b₀ is the smallest admissible representative and c₀ = (p b₀−d)/q. The script constructs b₀ by a congruence modulo q and imposes the two inequalities by integer ceilings. This gives 294 families in addition to the 12 with fixed b. The families need not be disjoint.

## 3. Exact ray certificates and finite tails

For a family write y(t)=P(2^t) for the polynomial

    P(X) = 9 + 2^b₀ X^q + 2^c₀ X^p.

For fixed-b families take q=0, p=1 and combine the constant terms. The script multiplies polynomials over the nonnegative integers and finds a positive m such that the sum of binary weights of the coefficients of P(X)^m is odd. If e<e' are consecutive exponents with nonzero coefficients and the coefficient at e has binary length w, then the two adjacent blocks are disjoint whenever (e'−e)t ≥ w. Thus the maximum of ceil(w/(e'−e)) provides an explicit threshold T above which y(t)^m has odd binary weight. These are proofs of the infinitely many cases t≥T, not tests of samples.

All 306 families have an eventual witness m≤11. The remaining 53,500 family entries (counting repeats) with 0≤t<T are tested by successive exact exponentiation and bit counting. The largest first exponent is 18 and the only distinct pair attaining it is (106,116); the weights of its first 18 powers are

    4, 10, 36, 54, 82, 142, 196, 240, 322,
    390, 486, 566, 644, 728, 782, 812, 860, 971.

The separated region has a witness m=5, and outside the finite tails each family has a witness at most 11, so the finite calculation also proves uniqueness of the maximizing pair.

## Reproduce

From the repository root, run

```sh
python3 paper/supplement/A178253-fixed-bit-3-4.py 3
```

Requires Python 3.10 or later (int.bit_count); no third-party packages. This settles the fixed lowest positive bit position a=3 inside the manuscript's remaining class y≡1 (mod 8). It does not settle all a≥4, the general weight-four case, or the full OEIS conjecture.
