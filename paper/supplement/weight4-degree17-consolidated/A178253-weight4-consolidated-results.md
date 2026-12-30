# Consolidated weight-four distribution results

This reference collects the independently checked results of the research
supplements for *The range and distribution of first odious powers at
binary weight four*. It is a separate supplement, not an edit to the
manuscript. Throughout, the original eventual distribution theorem and
single-plane reduction are assumed. The enumerated classifications are
exact computer-assisted proofs; they are not new Lean formalizations.

Let
\[
F_j(N)=\mathbf 1_{j=24}\binom N3+A_jN^2+B_j(N)N+C_j(N),
\qquad D_j(N)=B_j(N)-\overline B_j.
\]
The counting convention is \(0<a<b<c\le N\) for odd bases
\(1+2^a+2^b+2^c\).

## Theorem 1: complete linear-coefficient oscillation classification

For every \(2\le j\le36\), there are rational pure exact-order
rows \(f_{j,e}\) for \(2\le e\le24\) such that
\[
D_j(N)=\sum_{e=2}^{24} f_{j,e}(N\bmod e).
\]
The entire collection is represented by the 432 nonzero rows in
`A178253-weight4-D-modes.csv`, and their exact orders occur in
`A178253-weight4-distribution-summary.csv`. Each row has mean zero
and is supported only on primitive roots of its stated order.
It is encoded by its common denominator and first \(\lfloor e/2\rfloor\)
integer numerators; the remaining values are obtained by the
anti-reflection \(f_{j,e}(e-1-r)=-f_{j,e}(r)\).
In particular, the center entry at odd \(e\) is zero.

The least period is exactly the least common multiple of its
nonzero exact orders. Thus \(D_{35}=0\) and every other
\(D_j\), \(2\le j\le36\), is nonconstant. By the original
distribution theorem, \(D_j\equiv0\) for \(j\ge37\).
The common least period is
\[
\operatorname{lcm}(1,\ldots,24)=5,354,228,880;
\]
the original uniform period bound is attained. The exact orders for
\(2\le j\le24\) comprise \(2,\ldots,j\) except order 4 at
\(j=6\), so \(P_6=30\) and all other least periods in that range
are \(\operatorname{lcm}(1,\ldots,j)\).
For \(25\le j\le36\) the least periods are as follows.

| \(j\) | Least period of \(D_j\) |
|---:|---:|
|25|5354228880|
|26|5354228880|
|27|5354228880|
|28|5354228880|
|29|140900760|
|30|2677114440|
|31|235620|
|32|5544|
|33|504|
|34|30|
|35|1|
|36|2|

The exact-order rows also satisfy the identities
\[
D_j(-1-N)=-D_j(N),\qquad \sum_{j=2}^{36}D_j(N)=0.
\]
In particular, the cancellations in the latter identity occur at
each exact Fourier order separately. The original bound cannot
be decreased for the joint linear-coefficient period.

### Proof and uniform evaluation

The complete proof is in the linear-periods research certificate
(PR #11). For a labelled primitive normal \(v\), let its nonzero
absolute weights be \(w_1,\ldots,w_r\), positive mass \(p\),
and \(z=4-r\). Put
\[
W(M)=[u^M]\prod_{i=1}^r(1-u^{w_i})^{-1},\quad
a_S=p-\sum_{i\in S}w_i.
\]
Inclusion-exclusion after reflecting the negative coordinates gives
\[
V_H(n)=n^z\sum_{S\subseteq[r]}(-1)^{|S|}W(a_S n+t-p).
\]
At a primitive root \(\xi\) of order \(d>1\), the pole multiplicity
\(s_d=\#\{i:d\mid w_i\}\) is at most \(r-2\), since
primitivity and the coordinate-sum-zero condition exclude divisibility
of all but one weight. Only multiplicity \(s_d=r-2\) can contribute
a nonconstant linear term. Its root trace is
\[
T_{v,d}(b)=\sum_{\operatorname{ord}\xi=d}
 \frac{\xi^{-b}}
 {\prod_{d\mid w_i}w_i\prod_{d\nmid w_i}(1-\xi^{w_i})},
\qquad
G_{v,t,d}(n)=\sum_{a_S>0}(-1)^{|S|}a_S^{s_d-1}T_{v,d}(a_Sn+t-p).
\]
By translation invariance, the distinct-coordinate count with minimum
zero is the backward difference from the cube of side \(N+1\)
and of side \(N\). Partition Möbius inversion removes coincident
positions. Those lower-dimensional terms and the affine-line
correction cannot contribute a nonconstant linear coefficient.
Consequently,
\[
D_j(N)=\frac1{24}\sum_H(\mathbf1_{m(H)=j}-\mathbf1_{j=24})
\sum_{\substack{2\le d\le p\\s_d=r-2}}
\left[G_{v,t,d}(N+1)-G_{v,t,d}(N)\right].
\]
Every trace is computed by rational cyclic convolution using Ramanujan
sums; projection onto exact Fourier orders by divisor averages then
gives the stored short rows. This avoids traversing the common period.
The finite evaluation enumerates all normal orbits and offsets as
specified in the original reduction and independently reproduces the
four check sequences given for \(D_2,D_3,D_4,D_{36}\).

## Theorem 2: full linear means and bounded-coefficient periods through 17

For \(2\le j\le17\), the exact mean \(\overline B_j\) is the
rational in the summary CSV. In that file, the plane contribution and
signed line correction are separately stored, and their rational sum
equals the stated mean. The least periods of the bounded coefficients
are
\[
\operatorname{per}(C_2)=2,\quad
\operatorname{per}(C_3)=2520,\quad
\operatorname{per}(C_4)=360360,\quad
\operatorname{per}(C_j)=\operatorname{lcm}(1,\ldots,j^2)
\quad(5\le j\le17).
\]
These are minimal periods, not merely upper bounds. For ease of
manuscript use, the CSV contains their exact decimal integers and
the full exact rational means without rounding.

For the rank-two correction, a primitive ray with largest slope
coordinate \(d\) and residue \(r\) contributes a signed multiple of
\(\lfloor(N-r)/d\rfloor\) up to an eventual additive constant.
Let \(h_j(d,r)\) be the signed phase histogram. Then
\[
\overline B_j=\overline B_j^{\rm plane}
+\sum_{d,r}\frac{h_j(d,r)}{d}.
\]
The nontrivial line order \(e\) is present exactly when
\[
\sum_{e\mid d}\frac1d\sum_r h_j(d,r)X^{r\bmod e}
\not\equiv0\pmod{\Phi_e(X)}.
\]
For \(j<24\) the determinant upper bound is \(d\le j^2\),
and plane orders are at most \(j\). The full enumerations and
cyclotomic/Ramanujan checks in the source certificates establish the
minimal periods above; for \(j=5,\ldots,17\) every maximal prime
power in the cutoff-specific upper bound is forced by an exact line
order greater than \(j\). For \(j=2\) the direct bounded-term
calculation supplies the order-two witness.

The mean column is intentionally blank for \(18\le j\le36\);
the plane-only mean is not a substitute for the full mean. The
bounded-period column is likewise blank beyond 17. No assertion
is made here about the exact means or least bounded periods in
the uncomputed rows. This is separate from the complete
linear-oscillation classification of Theorem 1.

## Computational and structural advances

The original plane model, exact rational root traces, partition Möbius
inversion and exact-order projection determine all oscillations.
The subsequent research supplements give the signed affine-ray mean
and phase correction, a mixed mass determinant bound, a fresh-contact
sufficiency criterion, denominator sharding, an exact orthogonal
normal iterator, integer-limb arithmetic and collinear-mask
factorization. On a certified collinear slope, equal-slope
composition groups are full one-normal cosets; their parity defects
XOR, which significantly reduces the candidate count without changing
the result. For target rows after the generic degree 24, a raw
overlap at degree 24 is a necessary anchor, giving an exact
baseline-aware finite method rather than a numerical conjecture
about those later means.

## Provenance and reproduction

The summary and compressed mode CSVs are reference data, not new
inputs to the original enumeration. `A178253-weight4-summary-check.py`
uses only Python integers and fractions, checks the pure-order
orthogonality, all individual/common periods, anti-reflection and
order-wise cancellation, the four check rows, the mean arithmetic and
the exact bounded-period entries. It does not claim to independently
re-enumerate the underlying arrangements. The following source
certificates contain the exact enumeration and independent audits.

| Result | Research supplement |
|---|---|
| All exact \(D_j\) orders, rational short modes, \(A_j\) and plane means | [PR #11](https://github.com/ayame-aqua/oeis-a178253-lean/pull/11) |
| Signed rank-two means 2–8 and determinant bound | [PR #12](https://github.com/ayame-aqua/oeis-a178253-lean/pull/12) |
| Complete means and bounded periods 2–9 | [PR #13](https://github.com/ayame-aqua/oeis-a178253-lean/pull/13) |
| Exact degree-10 correction; fresh contacts | [PR #14](https://github.com/ayame-aqua/oeis-a178253-lean/pull/14) |
| Complete degree-11; denominator sharding | [PR #15](https://github.com/ayame-aqua/oeis-a178253-lean/pull/15) |
| Complete degree-12; slope-first geometry | [PR #16](https://github.com/ayame-aqua/oeis-a178253-lean/pull/16) |
| Complete degree-13; exact accelerated C++ | [PR #17](https://github.com/ayame-aqua/oeis-a178253-lean/pull/17) |
| Complete degree-14; collinear-group XOR theorem | [PR #18](https://github.com/ayame-aqua/oeis-a178253-lean/pull/18) |
| Complete degree-15; early degree-24 anchor | [PR #19](https://github.com/ayame-aqua/oeis-a178253-lean/pull/19) |
| Complete degree-16 | [PR #20](https://github.com/ayame-aqua/oeis-a178253-lean/pull/20) |
| Complete degree-17 | This supplement |

The source data used for early rows were cross-compared across PRs
#12–14; the later full means were checked against the identical plane
mean from PR #11. The quadratic coefficients are the known plane
values, not additional novelty claims. The oscillation rows are
re-expressed without alteration. No manuscript or existing Lean theorem
has been edited.
