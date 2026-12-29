# Exact periods of the bounded coefficient at binary weight four

Research supplement to the single-relation linear-period classification
([PR #11](https://github.com/ayame-aqua/oeis-a178253-lean/pull/11))
and the rank-two means
([PR #12](https://github.com/ayame-aqua/oeis-a178253-lean/pull/12)).
No manuscript or Lean files are changed.

## 1. Theorem and scope

For odd weight-four bases, write the eventual count as
$$F_j(N)=\mathbf1_{j=24}\binom N3+A_jN^2+B_j(N)N+C_j(N).$$
Here $C_j$ denotes the **bounded** periodic coefficient, not the
oscillation of the linear coefficient $B_j$.

The following is a computer-assisted theorem. The reduction to
finite cyclotomic tests is mathematical; the signed ray
histograms and their nonzero Fourier modes are computed exactly.

| $j$ | Present ray orders $e>j$ | Exact least period of $C_j$ |
|---:|:---|---:|
| 2 | none | 2 |
| 3 | 5–9 (all) | 2520 |
| 4 | 5–15 (all) | 360360 |
| 5 | 6–25 (all) | 26771144400 |
| 6 | 7–36 (all) | 144403552893600 |
| 7 | 8–49 (all) | 3099044504245996706400 |
| 8 | 9–64 (all) | 1182266884102822267511361600 |
| 9 | 10–81 (all) | 97301577764381948734868316916891200 |

In particular the per-exponent upper bound
$\operatorname{lcm}(1,\ldots,j^2)$ proved in PR #12 is attained
for every computed $j\ge5$ (through nine). Indeed, for these
five exponents the line part has every exact Fourier order
from 2 through $j^2$; the table reports only those above $j$,
which are immune to plane cancellation. This shows why very
short periods of
the linear coefficient do not imply short periods of the bounded
coefficient. We do not assert the same equality for uncomputed
exponents. The mean computation is extended from $j=8$ to $j=9$:

$\overline B_9=-\frac{1098525730066594059489826418476674999143}{8845597978580177157715301537899200}.$

Its plane part is $-337417393/705600$; the exact line
correction is
$-273573942929963922604162086875005329023/2211399494645044289428825384474800$.
This extends the full means, not only the period classification.

## 2. Rank-two phase formula

For a cutoff $J<24$ use the complete arrangement of primitive
coordinate-sum-zero relations of positive mass $p\le J$ and offset
$|t|\le2J$, excluding coincident positions. The truncated
arrangement, its exact ray enumeration, the initial-overlap
filter, and the plane mean are proved in PR #12. Briefly, if
there is at most one near-relation direction the degree-$m$
coefficient blocks separate into cosets for that direction,
since their total coefficient mass is at most $4^m\le2^{2J}$.
The generic first degree is 24. Thus for $j\le J$ the indicator
difference is supported on intersections of pairs of independent
near equations. The finitely many bounded lines or intersections
of different lines contribute eventual constants only.

Let $x=x_0+Tw$ be a canonical unbounded integer line in the
strict sorted chamber $0<a<b<c$. Here $w$ is primitive and
oriented with $0\le w_a\le w_b\le w_c$, $d=w_c>0$ and
$r=(x_0)_c\in[0,d)$. Let $\delta_j(w,x_0)$ be the eventual
actual first-degree-$j$ indicator minus the sum of the
containing single-model plane indicators. It is computed by
grouping multinomial terms by their integer slope and adding
the equal-slope terms with exact residual shifts.

The count of the eventually allowed tail under $c\le N$ is
$$\left\lfloor\frac{N-r}{d}\right\rfloor+k,$$
where $k$ is a fixed integer. Define the signed phase histogram
$$h_j(d,r)=\sum_{w,x_0:\, w_c=d,\,(x_0)_c=r}\delta_j(w,x_0).$$
Then the contribution of the lines to the mean linear
coefficient is exactly $\sum_{d,r}h_j(d,r)/d$, and their
contribution to the bounded coefficient is, up to an eventual
constant,
$$-\sum_{d,r}\frac{h_j(d,r)}{d}\big((N-r)\bmod d\big).\tag{1}$$
The phase histogram refines the slope-numerator certificate of
PR #12, since $b_{j,d}=\sum_r h_j(d,r)$. It can be accumulated
during the same finite ray enumeration.

## 3. Exact cyclotomic tests and period bounds

For an integer $e>1$ let
$$Q_{j,e}(X)=\sum_{d:\,e\mid d}\frac1d\sum_r h_j(d,r)X^{r\bmod e}.$$
The order-$e$ frequency is present in (1) if and only if
$Q_{j,e}\not\equiv0\pmod{\Phi_e}$, where $\Phi_e$ is the
$e$th cyclotomic polynomial.

Indeed the backward difference of the corresponding floor
term is the indicator $N\equiv r\pmod d$. Its coefficient
at $\zeta^{-N}$ for a primitive $e$th root $\zeta$ is
$\zeta^r/d$ if $e\mid d$, and zero otherwise. Subtracting
the constant mean of the backward difference affects only
order one. The backward difference multiplies a nonzero
frequency by $1-\zeta$, which is invertible for $e>1$.
Hence the test follows from the minimal polynomial of
$\zeta$ over the rationals.

A bounded plane coefficient has frequencies of orders at most
$j$: the weighted partition generating functions of the
unrestricted and repeated-coordinate-excluded cube counts
have poles at roots of orders dividing a nonzero weight,
each of absolute value at most $j$. Substitution of affine
integer arguments and finite differences cannot increase
these orders. Thus no plane contribution can cancel a line
frequency of order $e>j$.

The largest primitive direction coordinate satisfies
$d\le j^2$. Indeed each projected normal $(v_1,v_2)$ is in
the hexagon $|v_1|,|v_2|,|v_1+v_2|\le j$; the maximum
absolute determinant of two vectors there is $j^2$, by
checking the six vertices. Taking primitive directions
only reduces the determinant. Write $E_j$ for the set
of nonzero cyclotomic tests, and $P_j$ for the actual
least period of $C_j$. Then
$$\operatorname{lcm}\{e\in E_j:e>j\}\mid P_j\mid
\operatorname{lcm}(1,\ldots,j,E_j).\tag{2}$$
Whenever these two bounds agree the full period is determined
without computing the low-order bounded plane coefficients.
This avoids any traversal of a global period.

There is a necessary and sufficient sharpness criterion for
this geometric bound. For every prime $\ell\le j^2$, let
$\ell^a$ be its largest power not exceeding $j^2$. Then
$\ell^a>j$: otherwise $\ell^{a+1}\le j^2$ when $\ell\le j$,
contradicting maximality, and the case $\ell>j$ is immediate.
Thus the full period attains $\operatorname{lcm}(1,\ldots,j^2)$
if and only if, for every such maximal prime power, some
$e\in E_j$ is divisible by $\ell^a$. No bounded plane terms
can supply a missing maximal prime power or cancel its
witness. This criterion is valid for every $2\le j<24$,
independently of the finite computations below.

## 4. A uniform stabilization cutoff for the truncated arrangement

For $2\le j<24$, the same arrangement supplies an explicit,
though not optimized, eventual cutoff $N>6j^3$. Include the
three chamber walls in the arrangement for geometric purposes;
their projected normals have positive mass one. Every vertex
formed from three independent planes has
$|c|\le 3(2j)j^2=6j^3$
by Cramer's rule: each offset is at most $2j$ in absolute
value, each projected two-by-two minor is at most $j^2$,
and the nonzero integer determinant has absolute value at
least one. On an unbounded allowed line, all crossings
with independent near-equations or chamber walls therefore
occur by this bound. In particular the ordering of terms
of distinct slopes has stabilized by then (an ordering
change would cross a zero-offset relation or a chamber wall).
The gaps between distinct slope groups are greater than
$2j$ there, hence all their binary coefficient blocks are
separated. Bounded parts of lines in the closed chamber
end at vertices: a finite endpoint lies on a wall
independent of the two defining normals; a line of constant
height is contained in a bounded chamber slice. Isolated
multiple intersections are vertices as well. Thus outside
the bounded cutoff every rank-two correction is the fixed
tail correction used in (1).

For the plane terms, use the weighted cube inclusion–exclusion
counts with primitive merged normals after equality-partition
Möbius inversion. The arguments of the weighted partition
counts are affine integers of the form $a n+t'-p'$,
where $|t'|\le2j$ and $p'\le j$. A nonzero slope has constant
sign for $n>3j$; zero slopes give fixed arguments.
The partition coefficient is quasi-polynomial on every
nonnegative argument, as follows from its root-of-unity
partial fractions. The cube difference is therefore in its
eventual quasi-polynomial regime at $N>6j^3$.

Consequently, once the plane terms and the signed histograms
are known, an exact count at any single anchor $N_0>6j^3$
determines the remaining additive constant of the full
bounded coefficient. This is a finite exact reconstruction
principle, not a claim that evaluating such a large anchor
by direct enumeration is computationally efficient.

## 5. Illustrative exact certificates

For $j=4$, order 16 vanishes: the only possible contribution
is the $d=16$ histogram, with coefficient $-6$ at each of
$r=2,6,10,14$ and zero elsewhere. For a primitive 16th
root the sum of the four corresponding powers is zero.
Orders 5 through 15 are all present, so (2) yields 360360.

For $j=5$, the constant coefficients in the reduced
rational polynomials $Q_{5,e}\bmod\Phi_e$, at orders
$16,9,25,7,11,13,17,19,23$, respectively, are
$$\frac12,-\frac56,\frac4{25},\frac{32}{21},
-\frac6{11},\frac{20}{13},\frac9{17},-\frac{16}{19},
\frac6{23}.$$
These nonzero entries alone force all prime powers of
$\operatorname{lcm}(1,\ldots,25)$. All these orders
exceed five, so none can be canceled by the plane counts.
The computation records every exact-order remainder, not
just these witnesses.

For $j=2$, (2) gives an upper period of two. The leading
coefficient is $5/2$, the full mean is $-103/4$, and the
linear oscillation is $-(-1)^N/4$ (PRs #11--12).
The arrangement with $H=4$ stabilizes by $N=48$:
each rank-three vertex has $|c|\le48$ by Cramer's rule,
since each offset has absolute value at most four,
the relevant minors have absolute value at most four,
and a nonzero determinant is an integer. Include chamber
walls among the equations. On any ray, changes of chamber
or relation membership occur only at such vertices.
Beyond these crossings the separated chains have their
eventual parity. Bounded line segments also have endpoints
on the walls. Plane counts are already quasi-polynomial
by this cutoff from the weighted cube formula: each
nonzero affine slope in the argument of a partition count
has fixed sign for $n>6$, and the count is quasi-polynomial
on its nonnegative range. Consequently the direct counts
$F_2(49)=4834$ and $F_2(50)=5034$ determine the two
bounded coefficients, 81 and 84, respectively. They differ;
the period is exactly two.

## 6. Independent reproduction

The standalone Python program uses integers and fractions,
with no external dependencies. It repeats the full-coset
plane classification, the canonical integer ray construction,
the slope-group parity test, the signed histogram, and the
cyclotomic remainder calculation. The optional parallel
evaluation changes only the scheduling of independent
slope groups, not the calculation.

~~~sh
python3 A178253-constant-periods.py 9 --workers 6 --output reproduced.json
python3 A178253-constant-periods.py 9 --workers 6 --halo 20 --output audit9.json
python3 A178253-constant-periods.py 5 --all-pairs --brute --halo 12 --output audit5.json
python3 A178253-constant-periods-audit.py
python3 A178253-constant-periods-check.py
~~~

The cutoff-five audit disables the overlap filter, brute-tests every
possible highest-coordinate residue, and increases the safe
halo. This independently enumerates 595911 candidate rays;
its signed histograms for $j=2,3,4,5$ match those from the
larger cutoff. A distinct full-coset Node audit at cutoff
five and halo ten, enumerating 420343 rays, produced the same
histograms; the Python audit is independently runnable.
Serial and four-worker Python evaluations at cutoff six
match all exact rows. The degree-eight serial run considered 6225965 distinct candidate rays, and the degree-nine run (six workers) considered 18467416 candidate rays, 1201 normals and 17303 slope directions. All lower-degree histograms, cyclotomic remainders and mean corrections agree exactly between the two cutoffs. The independent plane classification in PR #11 also gives the same mean plane contribution at degree nine, $-337417393/705600$. Increasing the degree-nine halo from 18 to 20 increased the candidate-ray count to 20833024; every complete JSON row (including the exact phase histogram, Fourier remainders, and mean at degree nine) was identical. The direct-power audit independently sampled 384 canonical rays at cutoff nine and replayed each ordinary integer power past the stabilization cutoff, by shifts and additions. It matched the optimized slope-group parity on every ray (including 112 rays of first degree nine).

The exact JSON certificate lists $(d,r,h_j(d,r))$ for each
nonzero histogram entry, all nonzero cyclotomic remainders
(coefficient arrays in increasing degree), the forced
period and the upper period. The arithmetic of the remainder
test uses a common integer denominator and division by
monic cyclotomic polynomials. The JSON also gives the full
mean and slope numerator for each row. The certificate is
computed, not a hard-coded input to the program. Large periods
are stored as decimal strings for lossless use by JSON readers.

The separate certificate checker does not use cyclotomic polynomial division.
For a common integer denominator $L$, write $q_r$ for the coefficients
of $LQ_{j,e}$. It evaluates the exact nonnegative sum
$\sum_{r,s}q_rq_s c_e(r-s)$, with the Ramanujan sum
$c_e(k)=\sum_{d\mid\gcd(e,k)}d\mu(e/d)$. This is the sum of
$|LQ_{j,e}(\zeta)|^2$ over primitive roots and vanishes exactly
when the frequency is absent. All listed orders and all mean
corrections in the certificate were independently reproduced by
this check.

These results are not Lean-formalized, and the existing
Lean theorem files are untouched.
