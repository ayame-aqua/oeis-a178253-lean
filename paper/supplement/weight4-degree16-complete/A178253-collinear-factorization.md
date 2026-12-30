# Independent-plane factorization on collinear slopes

The cutoff \(J\) in this note satisfies \(2\le J<24\). The generic
parity is zero in every degree at most \(J\), as in the established
weight-four reduction. The proof concerns the exact eventual ray model.

## A geometric criterion

Let \(w\) be a primitive ray slope, embedded with fixed-zero coordinate
in four labels. Let \(\mathcal N(w)\) consist of sign-normalized primitive
integer normals perpendicular to \(w\), of coordinate sum zero and
positive mass at most \(J\). For distinct normals \(a,b\), define
\[
T(a,b)=\min_{s,t\in\{-1,1\}}\sum_{i=0}^3\max(0,-sa_i,-tb_i).
\]

**Lemma.** All equal-slope groups of weak four-part compositions of
degrees at most \(J\) are collinear if and only if
\(T(a,b)>J\) for all distinct \(a,b\in\mathcal N(w)\).

*Proof.* Three noncollinear equal-slope compositions would be
\(e,e+ka,e+\ell b\), with \(a,b\) distinct primitive normals in the
set and \(k,\ell\ne0\) integers. Since these three vectors are
nonnegative,
\[
e_i\ge\max(0,-ka_i,-\ell b_i).
\]
For fixed signs of \(k,\ell\), the right-hand side is nondecreasing in
their absolute values. Its sum is therefore at least \(T(a,b)\).
Conversely, for minimizing signs, take \(e_i=\max(0,-sa_i,-tb_i)\).
Then \(e,e+sa,e+tb\) are nonnegative equal-slope compositions of
degree \(T(a,b)\), noncollinear since the normals are independent.
Adding one common nonnegative vector preserves this property at
all larger degrees. QED.

## Exact mask factorization

**Theorem.** On a slope certified by the lemma, the eventual
degree-\(m\) parity is
\[
p_{\mathrm{ray},m}
=G_m\oplus\bigoplus_{a\in\mathcal N(w)}
  \bigl(G_m\oplus p_{a,m}(a\cdot X_0)\bigr),
\]
where \(G_m\) is the generic degree parity and \(p_{a,m}\) is the
single-normal model. Here \(\oplus\) denotes addition modulo two.

*Proof.* Each nonsingleton equal-slope group is collinear and lies
on an integral affine line parallel to a unique primitive normal
\(a\). Primitivity implies that every integral difference on the
line is an integral multiple of \(a\). Conversely, every composition
in that coset has the same slope; thus the equal-slope group is
exactly a full coset of that normal. Its correction to the generic
parity is exactly the correction of that coset in the single-plane
model. Distinct equal-slope groups have separated coefficient blocks
on the eventual ray. XOR their parity defects, accounting for each
nonsingleton group exactly once. All offsets outside the safe halo
have generic plane parity because the coefficient blocks are disjoint.
QED.

For \(J<24\), \(G_m=0\). The first odd degree of the ray is
therefore the first nonzero bit in the XOR of the complete cached
plane parity masks. XOR of first-exponent labels alone would not work.
A nonzero correction in the terminal row \(j=J\) requires at least
two nonzero masks from distinct normals: otherwise the actual
indicator equals the sum of model indicators. Also at least one
must have its degree-\(J\) bit set; if all masks have that bit zero,
neither the actual indicator nor any contributing plane can be one.
Hence candidates on certified slopes may be generated from pairs
of nonzero masks with at least one terminal bit set, deduplicated
as before, and evaluated by XOR. This generation is exhaustive
for the signed terminal correction, even when earlier odd degrees
cancel. Other slopes retain the original terminal-overlap anchor
and exact integer ray-power evaluation.

## Top-band corollary

Suppose \(d=\max w>J(J-1)\). Every normal on a rank-two slope
must have positive mass exactly \(J\): otherwise the mixed
determinant bound with a second independent normal gives
\(d\le J(J-1)\). In degrees at most \(J\), two distinct
equal-slope compositions must consequently have degree \(J\)
and disjoint supports. If there were three compositions in a
group, their supports would be pairwise disjoint, so among three
nonempty disjoint subsets of four labels at least two are
singletons. The difference of those two compositions has primitive
mass one, a contradiction. Thus all nonsingleton groups consist
of exactly two endpoint compositions of a mass-\(J\) normal,
and all earlier parities are zero. Its two multinomial coefficients
determine the terminal-odd offsets via exact shift-add. When \(k\)
odd planes contain a ray, its signed terminal correction is simply
\[
(k\bmod2)-k.
\]
Only pairs of odd offsets are required. Moreover, a tied slope
coordinate or a zero smallest slope coordinate would give an
orthogonal mass-one normal, impossible in this band; hence the
strict chamber conditions are automatic there.

## Implementation boundaries

The optimized C++ kernel caches complete masks, tests the triangle
criterion once per slope, and uses the above reduced generation and
XOR only when certified. The independent baseline C++ and reference
Python programs retain the general integer calculations. No
claim about runtime or larger-weight problems is used in the proof.
