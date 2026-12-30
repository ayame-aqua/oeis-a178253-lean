# A sharp prefix cutoff for the common bounded-coefficient period

This supplement strengthens the uniform upper period bound in
*The range and distribution of first odious powers at binary weight four*.
It uses the original rank-one decomposition, the fact that every
single-relation model has first odd-weight index at most 36, and the
signed rank-two ray reduction. All enumerations are exact finite
computer-assisted checks. The new claims are not Lean formalizations.

**Theorem.** For every fixed first exponent \(j\) in the weight-four
distribution, the least period of the bounded coefficient \(C_j(N)\)
divides
\[
L_{787}=\operatorname{lcm}(1,2,\ldots,787).
\]
This improves the original uniform bound \(L_{816}\) by the factor
\(797\cdot809\cdot811=522910903\). Furthermore order 787
occurs in \(C_{36}\), so 787 is the smallest integer cutoff \(M\)
such that every bounded-coefficient period divides \(L_M\).
This is a sharp **prefix-lcm cutoff**, not a claim that the common
least period equals the entire integer \(L_{787}\).

## 1. Prefix locking and the high-denominator envelope

Let \(w=(A,B,d)\), \(0\le A\le B\le d\), be a primitive
ordered ray direction, and let \(p(u)\) denote the positive mass of
a projected primitive normal (including the omitted coordinate
\(-u_1-u_2-u_3\)). Independent perpendicular normals satisfy
\(d\le p(u)p(v)\). If \(d>576=24^2\), there is consequently
at most one primitive sign-normalized perpendicular normal of mass
at most 24, called \(a\) if it exists.

For any target row with first index \(J>24\), a nonzero signed
correction requires either the actual ray or a single-normal model to
have first odd degree above 24, so the generic odd parity at degree
24 must be suppressed. It follows that some actual initial
multinomial coefficient bits collide in degree 24, giving an early
normal of mass at most 24 and offset \(|t|\le47\).
The same assertion for a single-plane model follows by considering
its cosets. Thus \(a\) is necessary.

Let \(q_a=m(H(a,t))\) be its single-normal first index and
\(\nu\) the smallest mass of any other independent orthogonal
normal (if one exists). Through degree \(\nu-1\), all equal-slope
composition differences belong to \(\mathbb Z a\); otherwise
a difference would have primitive mass below \(\nu\).
The actual parity sequence through that degree is therefore the
single-plane sequence. In particular, when \(q_a<\nu\) the ray's
actual first index has already been fixed to \(q_a\). All other
orthogonal normals have mass greater than 24, hence have generic
first index 24. The signed rank-two correction is then zero for
every row, including the generic row after its baseline is
subtracted. A similar argument holds when \(\nu>J\) for a target
row \(J\).

Thus, to contribute to a row \(25\le J\le36\), a high-denominator
ray must satisfy
\[
\nu\le\min(q_a,J),\qquad d\le p(a)\nu\le p(a)\min(q_a,J).
\tag{1}
\]
In fact \(q_a>24\). This is a prefix-lock filter: the second
normal must be able to influence the parity at or before the
single-plane first odd degree.

The same support bound through cutoff 36 is valid for **any**
later target row \(J>36\). If the ray's actual first index exceeds
36, its generic parity at degree 24 was suppressed, and the
single-normal first index is at most 36 by hypothesis. If no
second normal could affect this prefix, prefix locking would force
an index at most 36. Consequently an independent perpendicular
normal of mass at most \(q_a\le36\) is necessary. There is no
single-plane contribution with first index above 36. Thus the
envelope obtained from (1) with cutoff 36 covers all later rows
as well. For the eventual parity model along any fixed affine ray,
distinct slope groups are separated at every fixed inspected
degree, so later exceptional finite initial segments can change
only an eventual constant, not the period bound.

For \(J\le24\), the usual rank-two determinant bound gives
\(d\le J^2\): a nonzero correction requires two near independent
normals of mass at most the degree cutoff. The generic row 24
uses signed defects relative to its generic baseline.
These rows need no high-denominator test.

## 2. Exact finite envelope computation

For each primitive sign-permutation orbit \(a\) with
\(p(a)\le24\), enumerate its exact single-normal first labels
at \(|t|\le47\). For \(d>576\) it is necessary that
\(p(a)q_a\ge577\); since \(q_a\le36\), only masses 17–24
need inspection. For each remaining orbit, let \(q_{\max}\)
be its greatest qualifying first index. Enumerate all signed
permutations of its projected normal, and independent primitive
projected normals \(b\) with mass at most \(q_{\max}\).
Take their cross product, divide by the gcd, normalize its
orientation to an ordered nonnegative slope and retain \(d>576\).
For each retained \(d\), store the smallest second mass encountered.
This is an **envelope**: it may include denominators having no
actual nonzero correction. It cannot omit a denominator with
a correcting ray, by (1).

The independent Python rank-one classifier from the complete linear
classification and a separate Node implementation agree in every
late-label count for masses 17–24. The C++ cross-product enumeration
of the Python catalog and the Node geometry verifier independently
give the same 221 high-denominator support rows, from 361 eligible
sign-permutation orbits. Combining them with the safe envelope
\(1,\ldots,576\) yields the table.

| Target row \(J\) | Maximum permitted ray denominator | Prefix-lcm period upper bound |
|---:|---:|---:|
|25|600|\(L_{599}\)|
|26|624|\(L_{619}\)|
|27|648|\(L_{647}\)|
|28|672|\(L_{661}\)|
|29|696|\(L_{691}\)|
|30|720|\(L_{719}\)|
|31|744|\(L_{743}\)|
|32|767|\(L_{761}\)|
|33|784|\(L_{761}\)|
|34|807|\(L_{761}\)|
|35|807|\(L_{769}\)|
|36|807|\(L_{787}\)|
|\(J>36\)|807 (or 798, by the audit below)|\(L_{787}\)|

For these bounds a row of the envelope enters when its recorded
minimum second mass is at most \(J\). The least common multiple
of these denominators and \(1,\ldots,576\) is exactly the
prefix-lcm integer shown in the table. Plane bounded terms have
orders at most 24 and cannot enlarge these bounds. An eventual
primitive ray contributes a floor term of period dividing \(d\);
finite initial corrections affect only the eventual additive
constant. This proves the uniform upper bound.

## 3. A genuinely present order 787 and sharp cutoff

Audit every potentially contributing slope on selected high
denominators \(761,769,773,787,798,801,802,806,807\). For any
such ray, the only non-generic plane is the unique early normal.
It suffices to generate pairs with that normal at an offset of
single-plane label \(q_a\) and a second independent normal of
mass at most \(q_a\), with offset in \([-2q_a,2q_a]\).
If the second relation could not influence the prefix through
\(q_a\), prefix locking would make the correction zero.
For each ordered primitive slope, Cramer's rule gives the unique
canonical residue and intercept, deduplicating within that slope.
Exact grouped coefficient shift-add gives the actual first odd
degree \(q\); the signed correction is \(+1\) at \(q\)
and \(-1\) at \(q_a\) if these indices differ.

The audit contains 404 directions and 58,628 canonical candidates;
6,084 have nonzero signed corrections; all 3,990 whose first index
exceeds 36 were resolved by continuing exact coefficient grouping,
with greatest audited index 47. No search for unrestricted bases
or for higher-weight families is used. The separate extreme-band
audit with halo 72 independently matches every previously computed
phase in rows 34–36.

In particular, at \(d=787\), the exact signed row for \(j=36\)
has 662 nonzero residue entries among 787 possible entries and
row sum -1320. Thus its phase polynomial is not a constant multiple
of
\[
\Phi_{787}(X)=1+X+\cdots+X^{786}.
\]
No other possible denominator is a multiple of 787, since the
global envelope gives \(d\le807<2\cdot787\), and no plane can
contribute this order. The order-787 bounded mode is therefore
genuine in \(C_{36}\); backward difference is invertible at a
nontrivial root of unity. As 787 is prime, no \(L_M\) with
\(M<787\) is divisible by it. This proves the sharp cutoff statement.

The numerical maximal ray denominator is also genuinely attained.
Above 792 only 18 primitive slopes survive, with denominators
798, 801, 802, 806 and 807. The audit gives nonzero signed
totals -8, +4, +4 at \(d=807\) in rows 34, 35, 36 respectively.
Every one of those rows has a genuine correction at denominator
807. No ray with \(d>798\) in this extreme band has first index
above 36. The four exceptional rays at \(d=798\) have actual
first indices 37, 41, 41, 37, and their early single-plane index
is 34. Thus the maximum actual correction denominator for rows
above 36 is 798, attained in rows 37 and 41.

Finally, the signed row sum -1320 at \(d=787\) is nonzero
modulo 787. The line mean's denominator therefore has exact
787-adic valuation one at row 36; no other allowed denominator
and no plane contribution contain that prime. This establishes
an exact prime factor of the full mean's reduced denominator
without evaluating its whole numerator or denominator.

## 4. Reproduction and limits

Run in this directory (standard-library Python, Node 18+, and
g++ C++17):

```sh
# Exact independent Python rank-one labels and expanded catalogue.
python3 A178253-late-prefix-catalog.py
# Independent C++ geometry.
g++ -O3 -std=c++17 A178253-late-prefix-geometry.cpp -o late-geometry
./late-geometry
# Independent Node label+geometry enumeration.
node a178253-late-prefix-lock-geometry-2026-12-30.cjs > node-geometry.json
# Exact Python extreme and selected high-denominator ray enumerations.
python3 A178253-late-prefix-extreme.py
python3 A178253-late-prefix-high-audit.py --output high-audit.json
# Compare the resulting certificates and verify the uniform bound.
python3 A178253-late-prefix-check.py
```

The reference JSONs include the high-denominator envelope, extreme
phases, and selected exact signed high-denominator histograms. The
certificate proves the sharp prefix-lcm cutoff, not the entire
joint least period. Apart from individual exact high-order witnesses
and prime-factor consequences, it does not assert full means or
individual minimum periods at rows above 17. The original manuscript
and existing Lean theorems are unchanged.
