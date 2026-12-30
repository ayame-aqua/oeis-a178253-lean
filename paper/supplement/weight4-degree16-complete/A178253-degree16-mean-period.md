# Complete degree-sixteen mean and bounded-coefficient period

This is a research supplement to *The range and distribution of first
odious powers at binary weight four*. The slope-first reduction,
terminal-active anchor and collinear-mask factorization in the
accompanying notes justify the exact finite enumeration. These numerical
results are computer-assisted, not Lean formalizations.

**Theorem.** In the eventual weight-four distribution at first exponent 16,
the mean linear coefficient is
\[
\overline B_{16}=
-\frac{1579129491339978539414188134619611931838132694161476102409528353072788347845403127940355213736286801762382794235053}
{595517528817708666844964598277728048223940161032487566069837631840674620568929747692559520167107431619272000}.
\]
The least period of the bounded coefficient is
\[
\operatorname{lcm}(1,\ldots,256)
=16674490806895842671659008751776385350270324508909651849955453691538889375930032935391666564679008085339616000.
\]
In particular the positive-mass determinant bound for this period is
sharp for every degree 5 through 16, combining the earlier verified
cases.

**Proof.** Let \(h_{16}(d,r)\) be the canonical signed ray histogram,
where \(1\le d\le16^2\), \(0\le r<d\).
The mixed determinant bound and terminal-active-anchor theorem give a
finite exhaustive enumeration. The geometric collinearity criterion
and cached complete parity masks are used on precisely the certified
directions, with exact shift-add evaluation on all other directions.

The exact calculation covers all 256 denominators, and 451,699
primitive slope directions. It certifies 336,844 directions as
collinear and visits 887,755,020 candidates in total, including
138,970,823 evaluated using cached masks on certified directions.
The largest slope-local intercept set contains 125,223 elements.
The signed histogram contains 32,774 nonzero phase entries.

A primitive ray count is eventually \(\lfloor(N-r)/d\rfloor\)
plus a constant. Hence the line correction to the linear coefficient's
mean is
\[
\sum_{d=1}^{256}\frac1d\sum_r h_{16}(d,r)
=-\frac{2761975805528786163890711199800397346869345433130512714649257024493881563633894058835806716216272424087812658260869}
{1042155675430990166978688046986024084391895281806853240622215855721180585995627058461979160292438005333726000}.
\]
Its common-denominator integer evaluation agrees with the direct
rational sum. The independently computed plane mean is
\(-187009913157973/129859329600\). Adding the two means gives
the displayed rational.

At each order \(2\le e\le256\), the polynomial
\[
\sum_{e\mid d}\frac1d\sum_r h_{16}(d,r)X^{r\bmod e}
\]
has nonzero remainder modulo \(\Phi_e(X)\); the independent exact
integer Ramanujan norm is also positive. Plane terms have orders
at most 16, so the least common multiple of the forced higher
line orders is the full upper bound \(\operatorname{lcm}(1,\ldots,256)\).
This proves the asserted least period. QED.

## Independent replay

The independent top-band endpoint verifier at denominators
241, 243, 251 and 256 visits 27,562 candidates in 1,644
directions and reproduces every signed phase. These rows are in
the band \(d>16\cdot15\); the verifier uses the exact formula
\((k\bmod2)-k\) for \(k\) containing odd planes, without computing
general ray powers.

The standard-library Python reference solver independently replays
denominators 4, 243, 251 and 256: 1,300,161 candidates in 1,097 directions,
and all 673 nonzero signed phase entries agree exactly.

## Reproduction

Run from this directory:

```sh
python3 A178253-degree16-full-check.py
# Reproduce all 256 denominator shards with collinear factorization.
# Requires g++ C++17 (unsigned __int128 extension).
python3 A178253-degree16-full-check.py --reproduce factored16 --workers 8
# Independent reference C++/Node replays are also possible.
python3 A178253-degree16-full-check.py --reproduce baseline16 --engine cpp --workers 8
python3 A178253-slope-stream.py 16 --workers 6 \
  --denominators 4,243,251,256 --output audit16.json
node A178253-collinear-top-band.cjs 16 241 243 251 256
```

Every completed denominator is atomically checkpointed, allowing
independent full replay to resume from completed files. The baseline
engine need not have the same candidate count as the factorized
engine, which avoids proven zero corrections, but the signed
histograms and direction counts coincide. The full stored certificate
contains all signed phase entries and cyclotomic remainders. This
supplement does not modify the manuscript or existing Lean theorems.
