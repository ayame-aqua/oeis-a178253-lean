# Sharp bounded-coefficient period at first exponent thirteen

This supplement applies the slope-first rank-two reduction in the accompanying
note to the second paper, *The range and distribution of first odious powers
at binary weight four*. It assumes the paper's established rank-one reduction.
All enumerations and harmonic tests are exact integers or rational numbers.
These are computer-assisted results, not Lean formalizations.

**Theorem.** The least period of the bounded coefficient \(C_{13}(N)\) is
\[
\operatorname{lcm}(1,\ldots,169)
=41640927904370300154508936603455936348626591748630593262827592445686864000.
\]
Thus the determinant-bound period is sharp for \(j=5,\ldots,13\), combining
the present certificate with the preceding verified cases.

**Proof.** For a cutoff \(J<24\), let \(h_J(d,r)\) be the signed correction
histogram of normalized primitive rays having largest slope coordinate \(d\)
and residue \(r\). The determinant bound gives \(1\le d\le J^2\).
The nontrivial order-\(e\) line component is nonzero exactly when
\[
\sum_{e\mid d}\frac1d\sum_r h_J(d,r)X^{r\bmod e}
\not\equiv0\pmod{\Phi_e(X)}.
\]
The plane terms have orders at most \(J\). In particular, whenever
\(J^2/2<e\le J^2\), the only possible denominator contributing at
order \(e\) is \(d=e\). For every maximal prime power \(q\le J^2\),
choose \(d=q\lfloor J^2/q\rfloor\). Then \(d>J^2/2\),
and \(q\mid d\).

For \(J=13\) this gives 39 distinct denominators, listed in
the certificate. Exact slope-first enumeration with halo 26 produces
61,829,238 candidate rays in 38,036 primitive slope directions;
the largest live intercept set has 3,264 elements.
The signed phase histogram contains 5,383 nonzero entries.
For every chosen \(d\), the integer polynomial
\[
P_d(X)=\sum_r h_{13}(d,r)X^r
\]
has a nonzero remainder modulo \(\Phi_d(X)\).
Independently, the integer Ramanujan norm
\[
\sum_{r,s}h_{13}(d,r)h_{13}(d,s)c_d(r-s)
\]
is strictly positive for each of the same 39 denominators. Here
\(c_d\) is the Ramanujan sum. These modes are above the maximum
plane order and cannot be cancelled by planes, or by any other line
denominator. Their least common multiple is the stated upper bound.
QED.

## Six new maximal prime powers in the mean denominator

Let \(v_p\) denote the prime valuation of a reduced rational's denominator
in this paragraph (a nonnegative integer). It is possible to certify
part of the exact denominator of \(\overline B_{13}\) even without enumerating
all low-denominator rays. The single-plane mean is
\[
\overline B^{\rm plane}_{13}=-28051049229947/19978358400.
\]
For each of the maximal prime powers in the table, the corresponding
denominator \(d\) is greater than 84 and is its sole multiple not
exceeding 169. Its signed row sum is nonzero modulo the underlying prime.

| \(d\) | Underlying prime \(p\) | \(\sum_r h_{13}(d,r)\) | Residue modulo \(p\) |
|---:|---:|---:|---:|
|149|149|-58628|78|
|151|151|-56956|122|
|157|157|-26520|13|
|163|163|-15796|15|
|167|167|-5972|40|
|169|13|-29680|12|

Indeed, \(\sum_r h_{13}(d,r)/d\) has denominator of valuation
\(v_p(d)\) and every other line term has strictly smaller valuation.
The plane fraction also has smaller valuation (one at 13, zero at
the five large primes). Hence the exact denominator of
\(\overline B_{13}\) has valuation two at 13 and valuation one
at 149, 151, 157, 163 and 167. This is not a computation of the
complete mean.

## Independent replay and reproduction

An independent standard-library Python run for precisely the six
denominators in the table visits 3,257,066 candidates in 4,048 slopes.
All 956 signed phase entries agree with the selected Node histogram.
In both runs the coefficient blocks are handled by exact integer
arithmetic. Collinear slope group corrections depend only on the
primitive normal offset and can be collected into short exact tables;
noncollinear groups use shift-add. No traversal of the common period
is used.

From this directory:

```sh
python3 A178253-degree13-check.py
# Re-enumerate all 39 selected denominators (resumable Node.js 18+).
python3 A178253-degree13-check.py --reproduce reproduced13 --workers 8
# Independent Python replay of the six new maximal prime-power rows.
python3 A178253-slope-stream.py 13 --workers 8 \
  --denominators 149,151,157,163,167,169 --output audit13.json
```

The certificate verifies only the least period of \(C_{13}\) and the
six stated denominator valuations. It makes no claim for the full
mean or any degree above 13.
