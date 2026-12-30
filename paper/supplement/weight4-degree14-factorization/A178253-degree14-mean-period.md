# Complete degree-fourteen mean and bounded-coefficient period

This supplement concerns the second weight-four paper only. The
slope-first reduction and independent-plane factorization in the
accompanying notes give exact finite computer-assisted proofs,
not Lean formalizations.

**Theorem.** In the eventual weight-four distribution at first
exponent 14,
\[
\overline B_{14}=
-\frac{14974931408679956172850618887217678410979440815081997585983062233157689950217526433863741}
{6983579411348353455578575329239508891455977535535919143248359560949028261086677000}.
\]
The least period of the bounded coefficient is
\[
\operatorname{lcm}(1,\ldots,196)
=8603769834781171457272804805623074954273764323780252384481978979089202817658786064000.
\]
In particular the general cutoff-specific period bound is sharp
for every \(5\le j\le14\), combining the verified earlier cases.

**Proof.** Use the signed canonical ray histogram
\(h_{14}(d,r)\), where the primitive largest slope coordinate
satisfies \(1\le d\le14^2\) and \(0\le r<d\).
The exact baseline computation with halo 28 covers all 196
denominators, 212,069 primitive directions and 666,632,527 candidate
rays. The largest local intercept set is 82,693. The complete
histogram has 19,217 nonzero phase entries.

Independently re-enumerating every denominator with the collinear-mask
factorization yields the same 19,217 signed phases and the same
direction counts, using only 337,552,528 candidates. Of the 212,069
directions, 158,500 satisfy the collinearity criterion; these use
53,115,330 candidates evaluated by cached XOR masks rather than
rank-two coefficient blocks. The remaining slopes use the exact
general fallback. The candidate count is reduced by 49.36%; no
runtime superiority is assumed for the proof.

The signed ray contribution to the mean is
\[
\sum_{d=1}^{196}\frac{\sum_{r=0}^{d-1}h_{14}(d,r)}{d}
=-\frac{9217128531344924467910775946391023624370954127359318668158854803164775314703248986359984201}
{4301884917390585728636402402811537477136882161890126192240989489544601408829393032000}.
\]
The plane mean is \(-74754290265313/43286443200\). Adding the
two fractions gives the stated rational. The line sum was also
verified by scaling all denominator terms to their integer common
denominator.

All 195 orders \(2\le e\le196\) have nonzero primitive
line component: for each order the polynomial
\[
\sum_{e\mid d}\frac1d\sum_r h_{14}(d,r)X^{r\bmod e}
\]
has nonzero cyclotomic remainder, and the independent integer
Ramanujan norm is positive. Plane terms can contribute only orders
at most 14, so the nonzero line orders above 14 force the full
upper bound \(\operatorname{lcm}(1,\ldots,196)\). QED.

## Independent checks and top-band simplification

The exact Python replay at denominators 4 and 196 visits 529,439
candidates, in 297 directions, and all 116 nonzero signed phases
match. The independent top-band endpoint verifier uses only
15,104 candidates in 774 directions at denominators 191, 193 and
196; every signed phase agrees with the baseline. The top-band
formula \((k\bmod2)-k\) avoids the full ray parity calculation.
For comparison, the general candidate enumerator visits
196,106, 180,528, and 177,552 candidates in these three rows,
respectively. The reduced enumerator visits 5,684, 5,020, and
4,400, respectively.

The complete histogram also independently verifies the new
large-prime denominator valuations: the signed row sums at
191 and 193 are respectively -11,368 and -10,040, both nonzero
modulo the underlying prime, and neither prime occurs in the
plane denominator. These conclusions follow from the now complete
mean calculation as well.

## Reproduction

The following commands run from this directory; the first command
checks stored exact data, and the full replays use resumable atomic
denominator checkpoints.

```sh
python3 A178253-degree14-full-check.py
# Mask-factorized C++17 replay (g++ with unsigned __int128).
python3 A178253-degree14-full-check.py --reproduce factored14 --workers 8
# Independent baseline C++17 replay.
python3 A178253-degree14-full-check.py --reproduce baseline14 --engine cpp --workers 8
# Exact independent Python replay of sampled denominators.
python3 A178253-slope-stream.py 14 --denominators 4,196 --workers 6 --output audit14.json
# Independent top-band endpoint replay (Node 18+).
node A178253-collinear-top-band.cjs 14 191 193 196
```

The reference Python and baseline Node programs can also reproduce
the entire histogram, with substantially more computation.
The results do not modify the manuscript or existing Lean theorems.
