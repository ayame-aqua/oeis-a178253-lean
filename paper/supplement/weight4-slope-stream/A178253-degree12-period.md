# Degree 12: sharpness of the bounded-coefficient period

**Theorem (computer-assisted).** Under the rank-one and rank-two
counting reduction, the least eventual period of the bounded
coefficient \(C_{12}\) is
\[
\operatorname{lcm}(1,\ldots,144)
=33312720618553145840562713089120360606823375590405920630576000.
\]
In particular, the bound \(\operatorname{lcm}(1,\ldots,j^2)\) is
sharp for every \(5\le j\le12\), combining this certificate with
the earlier degree-five through degree-eleven certificates.

*Proof.* The general upper bound follows from the primitive
denominator bound \(d\le j^2\) for the affine-ray count and the
order-\(e\le j\) plane terms. For a maximal prime power \(q\le144\),
let \(d=q\lfloor144/q\rfloor\). Then \(72<d\le144\), and so
\(d\) is the only multiple of itself among the admissible ray
denominators. Its primitive frequency is present if the integer
polynomial
\[
P_d(X)=\sum_{r=0}^{d-1}h_{12}(d,r)X^r
\]
does not vanish modulo \(\Phi_d(X)\). No plane term can cancel
it because \(d>12\). The 34 chosen values of \(d\) are all distinct.
Exact slope-first enumeration gives nonzero cyclotomic remainders
at each of these orders. An independent integer Ramanujan norm test
also gives a strictly positive norm at each order:
\[
\sum_{r,s=0}^{d-1}h_{12}(d,r)h_{12}(d,s)c_d(r-s)>0,
\]
where \(c_d\) is the Ramanujan sum. Hence every maximal prime power
within the upper bound divides the minimal period. This proves the
claimed equality. QED.

The certificate includes all 3,944 nonzero signed histogram entries
for these denominators, generated from 27,945,464 candidate rays
in 20,502 directions. The largest intercept set for a single slope
has 2,735 elements; no full common-period traversal is used.
All six shared high-order rows agree with the previous unrestricted
seven-row certificate (order 144 is not required by the selected set).

## Exact pair compression

The faster Node evaluator uses the fact that the contribution of an
isolated two-term slope group to the parity is determined solely by
the difference of the two composition vectors. Normalize that
difference as \(k u\), where \(u\) is a primitive projected normal.
If the coefficients, in increasing order of projected normal
multiple, are \(b,c\), the parity correction as a function of
\(t=u\cdot X_0\) is
\[
\operatorname{poppar}(b+c2^{kt})
-\operatorname{poppar}(b)-\operatorname{poppar}(c)
\pmod2
\]
for \(kt\ge0\), with the equivalent shifted sum
\(b2^{-kt}+c\) for negative \(kt\). It is zero outside the
interval of overlapping coefficient bit ranges. All two-term
groups parallel to the same primitive normal can therefore be
XOR-accumulated into one short exact table. Groups of three or more
terms are still evaluated by direct shift-add. This replaces
repeated big-integer parity calculations at each intercept by
exact table lookups without changing any candidate or count.
The optimized and original implementations give byte-identical
histograms for degree four and all seven earlier high rows at degree
twelve.

## Reproduction

```sh
python3 A178253-slope-stream-selected-check.py
# The Python solver can reproduce the complete selected histogram:
python3 A178253-slope-stream.py 12 --workers 8 \
  --denominators 73,79,81,83,89,97,98,101,103,106,107,109,111,113,116,118,121,122,123,124,125,127,128,129,131,133,134,136,137,138,139,141,142,143 \
  --output selected-python.json
# Equivalent faster Node implementation (same signed histogram):
node A178253-slope-stream-fast.cjs 12 0 \
  73,79,81,83,89,97,98,101,103,106,107,109,111,113,116,118,121,122,123,124,125,127,128,129,131,133,134,136,137,138,139,141,142,143 > selected-node.json
```

The result proves the exact bounded-coefficient period, not the
complete mean \(\overline B_{12}\); the unenumerated low-denominator
rows still contribute to the latter.
