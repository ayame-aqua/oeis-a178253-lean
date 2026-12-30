# Complete degree-seventeen mean and bounded-coefficient period

This supplement concerns the second weight-four distribution paper.
It uses the exact slope-first and collinear-mask reduction. The
appendix contains a consolidated result table covering all requested
linear oscillations and the full means and bounded periods proved to
date. The numerical classifications are exact computer-assisted
results, not Lean formalizations.

**Theorem.** At first exponent 17 the average linear coefficient is
\[
\overline B_{17}=
-\frac{6790577516554203476569894845826609510555962422762677613911259240049099491262707830569163505896854135596085309963247164690770013883}
{1344768200595831822068163850263953970212937998044991008367259997250013112403571503186798511616106309923791947518401229152000}.
\]
The least period of the bounded coefficient is
\[
\operatorname{lcm}(1,\ldots,289)
=30766951661432036257097520730189002884501808457271349280434541477083049998681312421410763147264896264746435967273501721768608000.
\]
The cutoff-specific determinant period bound is sharp for all
\(5\le j\le17\), combining the preceding verified cases.

**Proof.** The normalized signed histogram \(h_{17}(d,r)\) of affine
ray corrections has \(1\le d\le17^2\), \(0\le r<d\), by the
mixed determinant bound. The terminal-anchor theorem ensures that
every correcting ray is enumerated; the collinear criterion and
complete parity-mask factorization give an equivalent reduced
generator on certified directions. We use exact widened
integer arithmetic as described in the accompanying note.

The full calculation covers all 289 denominators and 688,429 primitive
directions, certifying 522,294 directions as collinear. It visits
1,528,881,765 candidate rays, 250,615,427 of them evaluated by the
cached mask method. The largest slope-local intercept set contains
167,265 elements. The complete signed histogram has 41,897 nonzero
entries.

The line correction mean, summing the linear contributions of
eventual ray counts, is
\[
\sum_{d=1}^{289}\frac1d\sum_{r=0}^{d-1}h_{17}(d,r)
=-\frac{3393812187875591660450668381883926750532895658813746128767961058769943269458659870756009880054091426765780512316539766038456812099}
{672384100297915911034081925131976985106468999022495504183629998625006556201785751593399255808053154961895973759200614576000}.
\]
The independently computed plane mean is
\(-19391829879141059/8830434412800\).
Their exact rational sum equals the mean in the theorem. Scaling
the signed line sum to the common integer denominator independently
recovers the identical fraction.

For every \(2\le e\le289\), reduction of
\[
\sum_{e\mid d}\frac1d\sum_rh_{17}(d,r)X^{r\bmod e}
\]
modulo \(\Phi_e(X)\) gives a nonzero remainder. The independent
integer Ramanujan norm is positive at every one of the 288
orders as well. Plane terms have orders at most 17, and the
nonzero higher orders force the entire upper period bound.
This gives the stated least period. QED.

## Independent audits and reproduction

The independent top-band endpoint verifier at denominators
281, 283, 289 visits 93,126 candidates in 3,822 primitive
directions, and agrees in every signed phase. It uses only the exact
odd-plane-count formula, a separate computational route.
The reference Python audit uses one low and three top denominators
(4, 281, 283, 289): 4,406,171 candidates in 3,831 directions;
all 857 signed phase entries agree.

The full certificate is split into two files for convenient reading:
the signed phase entries are in the histogram CSV and the exact
rational and cyclotomic results are in the JSON. The checker reads
both and reproduces the full arithmetic. From this directory:

```sh
python3 A178253-degree17-full-check.py
# Exact full replay with resumable denominator checkpoints.
python3 A178253-degree17-full-check.py --reproduce factor17 --workers 8
# Independent general baseline evaluation is available.
python3 A178253-degree17-full-check.py --reproduce baseline17 --engine cpp --workers 8
python3 A178253-slope-stream.py 17 --workers 6 \
  --denominators 4,281,283,289 --output audit17.json
node A178253-collinear-top-band.cjs 17 281 283 289
# Verify the consolidated 35-row table and all 432 exact-order rows.
python3 A178253-weight4-summary-check.py
```

The baseline and optimized kernels may have different candidate
counts, because the factorization provably removes zero-correction
candidates. Their signed histograms must agree. The complete numerical
certificate does not modify the existing manuscript or Lean theorems.
