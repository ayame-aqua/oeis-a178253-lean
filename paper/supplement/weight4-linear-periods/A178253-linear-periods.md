# Linear-coefficient oscillations at binary weight four

Research supplement for the weight-four distribution problem. This is an
analytic reduction followed by an exact finite computational classification,
not a Lean formalization. It uses the stated rank-one decomposition of the
counting theorem as a hypothesis; it does not re-establish the full range
of first exponents or modify the manuscript.

## 1. Result and hypotheses

Let $F_j(N)$ count the odd four-bit bases $1+2^a+2^b+2^c$,
$0<a<b<c\le N$, with first odd-weight exponent $j$. Assume the
distribution theorem and rank-one reduction

$$F_j(N)=\mathbf1_{j=24}\binom N3+A_jN^2+B_j(N)N+C_j(N),$$

$$
F_j(N)=\mathbf1_{j=24}\binom N3+
\frac1{24}\sum_H U_H(N)
 (\mathbf1_{m(H)=j}-\mathbf1_{j=24})+R_j(N).
\tag{1}
$$

Here the first formula holds for sufficiently large $N$, $B_j,C_j$
are periodic, and $H=(v,t)$ ranges over labelled primitive,
coordinate-sum-zero normals of positive mass $p\le24$, $|t|\le47$,
identifying $(v,t)$ with $(-v,-t)$ and excluding $p=1,t=0$.
$U_H$ counts distinct labelled positions with minimum zero and maximum
at most $N$. The model $m(H)$ is the first odd-weight degree obtained by
grouping weak compositions modulo $\mathbb Z v$. The correction $R_j$
is supported on finitely many affine lines and has constant linear coefficient.

Write $D_j=B_j-\overline B_j$. The result is a uniform exact formula
(Section 4), and a complete finite classification:

- Every $j=2,\ldots,34$ and $j=36$ has nonconstant $B_j$; $D_{35}=0$.
  The stipulated higher-exponent result says $D_j=0$ for $j\ge37$.
- For $2\le j\le24$ the exact Fourier orders are $\{2,\ldots,j\}$,
  except $j=6$, where order 4 vanishes. In this range the least
  period is $\operatorname{lcm}(1,\ldots,j)$ except $P_6=30$.
- The least common period is exactly
  $5,354,228,880=\operatorname{lcm}(1,\ldots,24)$. The original uniform
  bound is sharp, including for $D_{23}$ and $D_{24}$ individually.
- $D_j(-1-N)=-D_j(N)$ for the periodic extension, and
  $\sum_{j=2}^{36}D_j(N)=0$. Both identities also hold on every
  exact-order Fourier component.

| $j$ | Least period $P_j$ | Nonzero exact orders |
|---:|---:|---|
| 2 | 2 | 2 |
| 3 | 6 | 2, 3 |
| 4 | 12 | 2, 3, 4 |
| 5 | 60 | 2, 3, 4, 5 |
| 6 | 30 | 2, 3, 5, 6 |
| 7 | 420 | 2, 3, 4, 5, 6, 7 |
| 8 | 840 | 2, 3, 4, 5, 6, 7, 8 |
| 9 | 2520 | 2, 3, 4, 5, 6, 7, 8, 9 |
| 10 | 2520 | 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| 11 | 27720 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |
| 12 | 27720 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 |
| 13 | 360360 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 |
| 14 | 360360 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 |
| 15 | 360360 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 |
| 16 | 720720 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 |
| 17 | 12252240 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 |
| 18 | 12252240 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 |
| 19 | 232792560 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 |
| 20 | 232792560 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 |
| 21 | 232792560 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21 |
| 22 | 232792560 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 |
| 23 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 |
| 24 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |
| 25 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |
| 26 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |
| 27 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 |
| 28 | 5354228880 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 |
| 29 | 140900760 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 20, 21, 22, 23, 24 |
| 30 | 2677114440 | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 22, 23 |
| 31 | 235620 | 2, 3, 4, 5, 6, 7, 9, 10, 11, 17, 18, 20 |
| 32 | 5544 | 2, 3, 6, 7, 8, 9, 11, 22 |
| 33 | 504 | 2, 3, 4, 7, 8, 9, 21 |
| 34 | 30 | 2, 3, 5 |
| 35 | 1 | none |
| 36 | 2 | 2 |

A period of 1 means the zero function. The complete rational mode data
are in [A178253-linear-periods-modes.csv](A178253-linear-periods-modes.csv).
The [summary CSV](A178253-linear-periods-summary.csv) also gives the
quadratic coefficients and plane-only mean linear coefficients.
The latter are not the full means until the line correction is added.

## 2. Translation and removal of repeated positions

Let $V_H(n)$ count all labelled solutions in $[0,n-1]^4$,
initially allowing equal positions. Let $V_H^{\ne}(n)$ restrict
to distinct positions. The coordinate-sum-zero identity implies
translation invariance. Every tuple has a unique minimum-zero
translate and a nonnegative shift, whence

$$U_H(N)=V_H^{\ne}(N+1)-V_H^{\ne}(N). \tag{2}$$

This fixes the phase for the convention $c\le N$.

Möbius inversion on the partition lattice gives exactly

$$V_H^{\ne}(n)=\sum_\pi\mu(\pi)V_{v^\pi,t}(n),
\quad
\mu(\pi)=\prod_{S\in\pi}(-1)^{|S|-1}(|S|-1)!,
\quad v^\pi_S=\sum_{i\in S}v_i. \tag{3}$$

For a nontrivial partition there are at most three variables.
If the merged vector vanishes, its count is zero or a pure power
of $n$. Otherwise reduce by the gcd of its nonzero entries,
if this gcd divides $t$; if not, its count is zero.
The pole argument below shows that for a primitive sum-zero
normal in $b$ variables the nonconstant part of the count has
degree at most $b-3$ (and is absent for support two).
For $b\le3$ it is therefore bounded. Its finite difference
is bounded too, although the polynomial part can contribute a
constant linear term. Thus only the unrestricted count $V_H$
is needed for the mean-zero linear coefficient in (2).

Likewise, an affine line containing an integer point has integer
points $x_0+\mathbb Z w$ with primitive integer direction $w$.
Intersect it with the ordered counting region. The endpoints
of the allowed interval in the integer parameter are eventually
affine in $N$ with rational slopes, or the interval is empty.
The number of its integer points is a constant times $N$ plus
a bounded periodic remainder. Finitely many such lines and
finite partitions into intervals retain this property.
Distinct lines intersect at most at a point. In particular
the given correction in (1) cannot change $D_j$. This explains
the distinction between its mean and oscillating contributions.

## 3. Weighted sum count and root poles

Remove the zero entries of $v$; write $w_i=|v_i|$ for the
$r$ nonzero weights, $z=4-r$, and
$p=\sum_{v_i>0}v_i=\tfrac12\sum_iw_i$.
Reflect negative coordinates by $x_i\mapsto n-1-x_i$.
Define $W(M)=[u^M]\prod_i(1-u^{w_i})^{-1}$, with $W(M)=0$
for $M<0$. Inclusion–exclusion of upper bounds gives

$$
V_H(n)=n^z\sum_{S\subseteq[r]}(-1)^{|S|}
W(a_S n+t-p),\qquad a_S=p-\sum_{i\in S}w_i.
\tag{4}
$$

For a primitive $d$-th root $\xi$, let
$s_d=\#\{i:d\mid w_i\}$. Its pole order is $s_d$ if positive,
with leading Laurent coefficient in powers of $(1-u/\xi)^{-1}$

$$
A_{v,d}(\xi)=
\left(\prod_{d\mid w_i}w_i\prod_{d\nmid w_i}(1-\xi^{w_i})\right)^{-1}.
\tag{5}
$$

Crucially, for $d>1$ we have $s_d\le r-2$: if all but one
nonzero entry were divisible by $d$, the sum-zero condition
would make the remaining entry divisible by $d$, contradicting
primitivity. For support two the weights are $1,1$ and there
are no nontrivial poles.

Partial fractions and
$[u^M](1-u/\xi)^{-s}=\xi^{-M}\binom{M+s-1}{s-1}$
give a contribution $\xi^{-M}$ times a polynomial in $M$
of degree at most $s-1$, with leading coefficient
$A_{v,d}(\xi)/(s-1)!$. For $a_S>0$, after substitution in (4)
and multiplication by $n^z$, the nontrivial-pole contribution
has degree $z+s-1\le1$. For $a_S<0$ the term is eventually
zero; for $a_S=0$ it is polynomial. In $b$ variables the
same argument bounds the nonconstant degree by $b-3$.
Only $s_d=r-2$ matters for a nonconstant linear coefficient.
Here $r=3,s_d=1$ or $r=4,s_d=2$, and $(s_d-1)!=1$.
Every relevant order satisfies $2\le d\le p\le24$.

## 4. Uniform exact formula

For eligible $(v,d)$ define a rational period-$d$ row

$$
T_{v,d}(b)=\sum_{\operatorname{ord}\xi=d}
 A_{v,d}(\xi)\xi^{-b}.
\tag{6}
$$

and

$$
G_{v,t,d}(n)=\sum_{\substack{S\subseteq[r]\\a_S>0}}
 (-1)^{|S|}a_S^{s_d-1} T_{v,d}(a_S n+t-p).
\tag{7}
$$

Equations (4)–(5) show that, up to a constant times $n$,
the nonconstant linear part of $V_H(n)$ is represented by
$n\sum_d G_{v,t,d}(n)$, over $d\ge2$ with $s_d=r-2$.
Taking the difference (2) gives the single-plane mean-zero
linear coefficient

$$
E_H(N)=\sum_{\substack{2\le d\le p\\s_d=r-2}}
 \left(G_{v,t,d}(N+1)-G_{v,t,d}(N)\right).
\tag{8}
$$

Every summand of (8) has mean zero on its own period.
By (1),

$$
\boxed{D_j(N)=\frac1{24}\sum_H
 (\mathbf1_{m(H)=j}-\mathbf1_{j=24})E_H(N).}
\tag{9}
$$

### Rational evaluation, without evaluating complex roots

Let $c_d(b)=\sum_{\operatorname{ord}\xi=d}\xi^{-b}$ be the
Ramanujan sum. It is computed recursively by
$d\,\mathbf1_{d\mid b}=\sum_{e\mid d}c_e(b)$.
Start with this integer row. For each $w$ not divisible by
$d$, put $h=d/\gcd(w,d)>1$. At a primitive $d$-th root,

$$
\frac{1}{1-\xi^w}=\frac1h
 \sum_{\ell=0}^{h-1}(h-1-\ell)\xi^{\ell w}.
\tag{10}
$$

Multiplication by $1-\xi^w$ gives
$h-\sum_{\ell=0}^{h-1}\xi^{\ell w}=h$ before division by $h$.
In the trace row this is the rational cyclic convolution
$g(b)\mapsto h^{-1}\sum_{\ell=0}^{h-1}(h-1-\ell)g(b-\ell w)$.
For every divisible weight divide by $w$. This yields (6)
by integer numerator vectors and integer denominators.
Formula (7) is a finite sum of cyclic index maps, and (8)
is a cyclic difference. No numerical approximations or
enumeration of the common period are necessary.

## 5. Exact Fourier projection, least periods and identities

For a rational row $f$ of period $d$ and $e\mid d$, define

$$
(\mathcal A_e f)(r)=\frac ed\sum_{0\le n<d,\ n\equiv r\bmod e}f(n).
$$

Orthogonality on the cyclic group shows this projects onto
Fourier orders dividing $e$. Process divisors in increasing
order, subtracting from $\mathcal A_e f$ the already obtained
proper-divisor components. This gives the exact-order-$e$
component. Apply this to every short row in (9), adding
components of the same order across all planes. Denote
the resulting rational period-$e$ vector by $f_{j,e}$. Then

$$D_j(N)=\sum_{e=2}^{24} f_{j,e}(N\bmod e).$$

The least period is precisely
$P_j=\operatorname{lcm}\{e:f_{j,e}\ne0\}$, with empty lcm 1.
This criterion includes all cross-plane cancellations.
Since the coefficients are rational, a nonzero exact-order
component has nonzero Fourier coefficient at all primitive
roots of that order, by Galois conjugacy. Equivalently
the reduced denominator of $\sum_{N\ge0}D_j(N)z^N$
is $\prod_{e:f_{j,e}\ne0}\Phi_e(z)$.
This is a cyclotomic representation of the classification.

For $j<24$, $m(H)=j$ implies $p\le j$ since no compositions
of degree less than $p$ differ by a nonzero multiple of $v$;
their powers retain generic parity. Consequently $e\le j$
for these $j$. For all $j$, $e\le24$.
The actual nonvanishing statements and cancellations
in Section 1 are established by the exact finite computation.

### Anti-reflection

For every eligible $\xi$ consider

$$
\sum_S(-1)^{|S|}a_S^{s_d-1}\xi^{-a_S n}.
$$

It is the $(s_d-1)$-st derivative at zero of
$e^{p x}\xi^{-pn}\prod_i(1-e^{-w_i x}\xi^{w_i n})$.
At least $s_d$ factors vanish at zero, so the derivative
vanishes. Complementing $S$ sends $a_S$ to $-a_S$ and
multiplies the coefficient by $(-1)^{r+s_d-1}=-1$.
The zero-$a_S$ part vanishes, either by the factor $a_S$
or by complementary signs when $r=3$. Therefore the
sum restricted to $a_S>0$ is even in $n$.
Multiplying by $A_{v,d}(\xi)\xi^{-(t-p)}$ and tracing
proves $G_{v,t,d}(-n)=G_{v,t,d}(n)$.
Hence $E_H(-1-N)=-E_H(N)$ and the same is true of $D_j$.
Cyclic averaging commutes with this reflection, so the
identity holds separately for every $f_{j,e}$.

### Cancellation and sharpness

Summing the indicator difference in (9) over $2\le j\le36$
gives zero, since every model is classified by degree 36
(as verified computationally). Thus $\sum_jD_j=0$, and
separately $\sum_jf_{j,e}=0$ for each exact order.

For a finite certificate that the common period is sharp,
the order components of $D_{24}$ have these nonzero
values at residue zero:

| Order $e$ | $f_{24,e}(0)$ |
|---:|---:|
| 16 | $31/32$ |
| 9 | $-149/54$ |
| 5 | $1189/200$ |
| 7 | $-671/196$ |
| 11 | $345/484$ |
| 13 | $61/169$ |
| 17 | $-125/289$ |
| 19 | $892/361$ |
| 23 | $-5/23$ |

The displayed prime powers force the full lcm.
Order 24 is also present ($f_{24,24}(0)=1/6$).

## 6. Exact finite verification and output format

Generate primitive directions from pairs of integer partitions
$P,Q$ of the same $p=1,\ldots,24$ with $\#P+\#Q\le4$.
Use $(P,-Q,0,\ldots,0)$, discard gcd greater than one
and take one orientation of each pair. The number of
labelled permutations is $4!/\prod m_i!$ over repeated
coordinate values. Divide by two if $P=Q$: sign reversal
is then one of the permutations and the offset sum includes
both signs. This handles $t=0$ as well. Omit $p=1,t=0$.
The enumeration gives 954 direction orbits, 90,629
orbit-offset pairs, and 1,915,289 labelled hyperplanes.

At each degree $m\le36$ generate the non-singleton
composition chains modulo $\mathbb Z v$. A chain start
has $e=v^-+w$, where $w$ is a weak composition of $m-p$,
with $e-v$ not nonnegative. Advance by $v$ until a coordinate
would be negative. This enumerates every non-singleton
chain exactly once; no such chain exists for $m<p$.
Calculate exact factorial coefficients and their shifted
sums along the chain, taking binary weights and subtracting
generic parity modulo two. Equal coefficient tuples cancel
in pairs. If $|t|$ is at least the largest coefficient
bit length, no chain blocks overlap. At each degree XOR
all chain changes into the generic parity. Retain the
first odd degree for each offset; the program asserts
that every allowed offset has one by degree 36.
It also computes the generic first odd degree as 24.

The algorithm then applies (6)–(10) and the sign-permutation
multiplicities, decomposes into exact Fourier orders,
and uses rational arithmetic throughout. It checks zero
average on every proper divisor of each retained component,
anti-reflection, and the order-wise cancellation identity.

The numerical classification is a computer-assisted proof
using the finite exact checks, not a symbolic nonvanishing
proof for every individual order.

Run using standard Python 3.10+ (no external packages):

~~~sh
python3 A178253-linear-periods.py --audit --csv-dir reproduced
~~~

This regenerates both CSV files. The optional audit independently
counts weighted solutions with coin-change dynamic programming
and inclusion–exclusion, then interpolates quadratic and
linear coefficients of the exact finite difference at three
points on a local arithmetic progression. Its step is the
lcm of the weights of one vector, never the common period.
It checks three selected offsets and two residues per orbit
(5,724 checks), without using the root trace for the
interpolated counts. A second independent audit groups
complete compositions by the key
$(v_1e_i-v_i e_1)_{i=2}^4$ and replays 48 selected model
classifications, rather than using the optimized chain starts.

The given checks $D_2=(-1,1)/4$, $D_3=(-1,-3,7,-7,3,1)/12$,
$D_4=(5,-9,-23,59,-27,-41,41,27,-59,23,9,-5)/36$ and
$D_{36}=(-1)^N/22$ are asserted only after the whole
calculation, and all pass.

There are 432 nonzero exact-order vectors with lengths at
most 24. Anti-reflection compresses them into 2,092 integer
numerators and one denominator per vector. Each modes CSV
row gives $j,e$, its integer denominator, and the numerator
entries for $0\le r<\lfloor e/2\rfloor$. Divide by the
denominator. Recover the remaining entries by
$f(e-1-r)=-f(r)$, inserting a zero at the middle residue
when $e$ is odd. Missing $(j,e)$ pairs mean zero.
The sum in Section 5 evaluates $D_j(N)$ at arbitrary $N$.
The optional --output argument produces the full vectors
as exact rational JSON instead.

## 7. Method for the mean linear coefficient

In the unrestricted count (4), write the polynomial terms
of degrees three and two as $c_3 n^3+c_2 n^2$. We have

$$
c_3=\frac{\sum_S(-1)^{|S|}(a_S)_+^{r-1}}
{(r-1)!\prod_i w_i}.
$$

For support two $V_H(n)=n^2(n-|t|)$ eventually,
so $c_2=-|t|$. For support three or four, expanding
the pole at one gives the first two polynomial terms
$M^{r-1}/((r-1)!\prod w_i)$ and
$pM^{r-2}/((r-2)!\prod w_i)$ of $W(M)$.
Substituting gives $c_2=t\sum_{a_S>0}(-1)^{|S|}
a_S^{r-2}/((r-2)!\prod w_i)=0$.
The sum vanishes because the truncated-power slice density
is symmetric about $p$ and differentiable there for $r\ge3$.
Terms with $a_S=0$ only affect lower degrees for these supports.

Apply (3) to obtain the distinct-position coefficient
$c_2^{\ne}$: each nonzero merged normal on three blocks
contributes its leading quadratic coefficient, after primitive
reduction if its gcd divides $t$; a zero merged normal on
two blocks contributes one if $t=0$. Weight by $\mu(\pi)$.
A zero merged normal on three blocks at $t=0$ would require
the excluded repeated-position hyperplane. The remaining
partitions only affect lower degrees, and $c_3^{\ne}=c_3$.

Taking (2), the quadratic coefficient is $3c_3$ and the
mean linear coefficient is $3c_3+2c_2^{\ne}$. The remaining
linear term is a mean-zero cyclic difference.
The summary CSV gives the corresponding exact $A_j$ and
plane-only mean $B_j^{\rm plane}$ after weighting by
(9). Independent quadratic checks at $j=2,3,4$ give
$5/2,23/12,247/36$; the sums of both plane coefficient
columns over $j$ are zero. A full mean requires adding
the line corrections.

For that remaining calculation we give an exact finite
algorithm. Work in sorted coordinates $(0,a,b,c)$ and
canonicalize the distinct intersections of two independent
rank-one equations as affine lines. Use Smith normal form
(or equivalent integer elimination) to determine whether
each contains an integer point, and parametrize the lattice
as $x_0+\mathbb Z w$ with primitive $w$. For an unbounded
allowed ray orient $w$ so that $0\le w_a\le w_b\le w_c$,
$w_c>0$; when slopes tie, check strict ordering using
constant terms. Other lines contribute at most bounded
counts. For each such ray, group weak compositions through
degree 36 by equal slope $e\cdot(0,w)$; combine coefficients
at fixed residual shifts $e\cdot(0,x_0)$, separating
different slope groups for sufficiently large parameter.
This identifies the eventual parity pattern for the actual
base. For each $j\le36$, use zero as actual indicator if
no odd power has appeared through degree 36.

Determine which rank-one hyperplanes contain the entire
line; intersections with other hyperplanes create only
finitely many special points. Subtract their indicator
contributions and the generic-24 term in (1) from the
actual indicator, obtaining a constant integer correction
weight $\Delta_j$ on the tail of the ray. In sorted
coordinates, sum the labelled contributions divided by 24
(equivalently count each sorted relation once, since
every distinct-position tuple has 24 labellings).
The number of ray parameters up to $c\le N$ is
$N/w_c+O(1)$. Count each line once, since intersections
of distinct lines contribute at most bounded corrections.
It follows that

$$
\overline B_j=B_j^{\rm plane}
+\sum_{\text{distinct allowed rays}}\Delta_j/w_c.
$$

This is an exact method under the given rank-one reduction,
not a completed computation of every line term. The large
number of intersections makes naive pair enumeration
expensive; this is neither necessary for the oscillations
nor undertaken here. It identifies a separate rank-two
lattice problem for the full means and bounded periodic
terms without ever traversing the global period.
