# Rank-two corrections to the mean linear coefficient

Weight-four research supplement, following the linear-period
classification (PR #11). This is an exact analytic reduction
with finite integer and rational computations for low first
exponents. It is not Lean-formalized. It does not change the
manuscript, search for high-exponent witnesses, or make any
claim about higher binary weights.

## 1. Result

For the odd weight-four distribution
$F_j(N)=\mathbf1_{j=24}\binom N3+A_jN^2+B_j(N)N+C_j(N)$,
write $\overline B_j$ for the average of the periodic function
$B_j$. The full means below include the rank-two corrections,
not merely the plane contributions.

| $j$ | Plane mean | Line correction | Full $\overline B_j$ |
|---:|---:|---:|---:|
| 2 | -31/4 | -18 | -103/4 |
| 3 | -89/12 | -13271/630 | -35887/1260 |
| 4 | -475/18 | -2977517/9009 | -714501/2002 |
| 5 | -72181/720 | -2939466290287/787386600 | -6036805781059/1574773200 |
| 6 | -18397/144 | -252748610925360163/36100888223400 | -514721500193024351/72201776446800 |
| 7 | -196481/630 | -254269719447086594584153/6707888537328997200 | -256361739522805544899793/6707888537328997200 |
| 8 | -24204457/88200 | -278247806408171870392234292296/6157640021368865976621675 | -746500343411019221958124472209/16420373390316975937657800 |

The [exact JSON certificate](A178253-linear-means.json) gives,
for each computed $j$, the plane mean, correction and full mean,
and the integer correction numerator for every primitive
direction's largest coordinate. Specifically, if that
numerator at $d$ is $b_{j,d}$, the correction is
$\sum_d b_{j,d}/d$. All data can be regenerated using the
standalone Python verifier in this directory.

The method also gives the following structural bound, regardless
of how many rows are computed: for $2\le j\le24$, the bounded
periodic coefficient $C_j$ has a period dividing

$$\operatorname{lcm}(1,2,\ldots,j^2). \tag{10}$$

This is a per-exponent bound, not a claim of the minimal
period for $C_j$. The full mean computation through degree 36
would require a substantially larger rank-two enumeration;
no such computation is claimed here.

## 2. An independent truncated arrangement

For a cutoff $J<24$, it suffices to inspect powers $2,\ldots,J$
to decide the events $q(y)=j$ for every $j\le J$.
Write the sorted positions as $(0,a,b,c)$ with $0<a<b<c$.
For each primitive coordinate-sum-zero vector $v$ of positive
mass $p\le J$, take its restriction $u=(v_1,v_2,v_3)$ to the
three free coordinates. Identify opposite normals and consider
the affine equations $u\cdot x=t$, $|t|\le H$, where $H=2J$.
Discard the repeated-position equations $p=1,t=0$.

Every difference between two distinct weak compositions of
degree at most $J$ is a nonzero integer multiple of one of these
primitive directions (with its offset not necessarily in range).
If none of the equations holds, all composition shifts are
separated by more than $H$ and each coefficient block is isolated.
If exactly one direction is near, partition the compositions
at each degree into cosets modulo $\mathbb Z v$.
Successive terms in each non-singleton chain have shifts
separated by $|t|\le H$, whereas any two shifts in different
chains differ by more than $H$. These facts preclude
interleaving of different chains. At degree $m\le J$ the sum
of all multinomial coefficients is $4^m\le2^H$.
Each combined chain therefore ends no more than $H$ bits
above its largest shift. The next chain begins more than
$H$ positions after that largest shift. Thus the actual
parity equals the single-direction model at every power
up to $J$. For $J<24$ the generic parity is even through
$J$, so the corresponding generic indicator for each of
the counted first exponents is zero.

It follows that the difference between the actual indicator
and the sum of single-model indicators vanishes off the
intersections of pairs of independent near equations.
These intersections are affine lines in the three free
coordinates. This proves the rank-two reduction for the
truncated low-degree problem directly and justifies using
a much smaller arrangement instead of enumerating the full
set of relations through degree 24.

For any $j\le J$, the contributing single-model planes have
$p\le j$. Moreover a model which changes parity by degree
$j$ has an initial duplicate bit in a coefficient expansion
by that degree, so $|t|\le2j$. Hence for $j<24$ the plane
means of the truncated and original rank-one arrangements
agree. The standalone program recalculates them; it does not
read the earlier coefficient CSV.

## 3. Exact plane means

For completeness, put $w_i=|v_i|$ on the nonzero support,
$r$ its size, and $p=\tfrac12\sum w_i$. The leading
coefficient of the unrestricted four-coordinate cube count is

$$
c_3(v)=\frac{\sum_{S\subseteq[r]}(-1)^{|S|}
(p-\sum_{i\in S}w_i)_+^{r-1}}
{(r-1)!\prod_i w_i}.
$$

This follows by reflecting negative coordinates,
inclusion–exclusion for the upper bounds, and the pole at one
of $\prod_i(1-z^{w_i})^{-1}$. Its next polynomial coefficient
$c_2$ is $-|t|$ for support two; for support three or four
it is zero by the symmetry of the differentiable slice density
about its midpoint. On the partition lattice of the four
labels, apply the partition Möbius weights to merged normals
to remove repetitions. A nonzero merged normal on three blocks
contributes its leading quadratic coefficient after primitive
reduction, if its gcd divides $t$. A zero merged normal on two
blocks contributes one if $t=0$. These are all possible
quadratic corrections. They produce the distinct-position
coefficient $c_2^{\ne}$; the cubic coefficient is unchanged.
The mean of the linear term of the translation difference is
$3c_3+2c_2^{\ne}$; the oscillating term has mean zero.
Multiply each sign-permutation orbit by its number of labelled
normals and divide by 24, exactly as in PR #11. The
standalone verifier calculates the full cosets independently
through degree $J$ and obtains these means from their first
odd-degree labels.

## 4. Enumerate each lattice ray exactly once

Let independent normals $a,b\in\mathbb Z^3$ and offsets
$t_1,t_2$ be given. Put $g=\gcd(a\times b)>0$ (gcd of
absolute entries) and $w=(a\times b)/g$; choose the pair
orientation so $w_c>0$. There is no unbounded ray in the
sorted region unless $0\le w_a\le w_b\le w_c$.
In this case put $\Delta=a_1b_2-a_2b_1=g w_c>0$ and

$$
A=t_1b_2-t_2a_2,\qquad B=a_1t_2-b_1t_1.
$$

At $c=0$ the rational point is $(A/\Delta,B/\Delta,0)$.
Any point on the line has

$$a=(A+g w_a c)/\Delta,\qquad b=(B+g w_b c)/\Delta.$$

If the line contains integer points, their parameterization
is by a primitive direction, so it has exactly one integer
point with $0\le c_0<w_c$. To find it without a search,
take Bezout coefficients $\alpha,\beta,\gamma$ with
$\alpha w_a+\beta w_b+\gamma w_c=1$.
For an integer point, $\alpha a+\beta b+\gamma c$ must
be integral; substituting the rational point and direction
gives

$$c_0\equiv-(\alpha A+\beta B)/g\pmod{w_c}.$$

Require the displayed numerator to be divisible by $g$.
Choose the residue in $[0,w_c)$, compute $a_0,b_0$ by
the two rational expressions, and test both for integrality.
This is necessary and sufficient for the existence of
a lattice point. The optional brute mode independently
tests every residue $c_0$ instead.

The ray is unbounded in the strict sorted region precisely
when its tied slopes obey the corresponding strict intercept
inequalities: if $w_a=0$ require $a_0>0$; if $w_b=w_a$
require $b_0>a_0$; and if $w_c=w_b$ require $c_0>b_0$.
Other strict inequalities eventually hold. Store the pair
$(w,x_0)$, with $x_0=(a_0,b_0,c_0)$, in a set: it is a
canonical key, independent of the chosen defining equations.
This removes all multiple enumeration of the same line.

## 5. Compute the eventual correction and filter inactive rays

For an allowed ray $x=x_0+T w$ and each $m\le J$,
group the complete weak compositions by the integer slope
$e\cdot(0,w)$. In a slope group the residual shifts
$e\cdot(0,x_0)$ are fixed. Combine the coefficient blocks
exactly using these residual shifts relative to their minimum.
Different slope groups become disjoint for all sufficiently
large integers $T$. Thus the resulting parity pattern
is the actual eventual pattern, and it determines the
first odd degree through $J$ on the ray. Equal relative
coefficient patterns may be cancelled in pairs modulo two.

The near equations containing the whole line are exactly
those with $u\cdot w=0$ and $u\cdot x_0=t\in[-H,H]$.
All other intersections with individual near planes
affect finitely many points only. With the generic first
exponent 24 outside the range, let

$$\Delta_j(w,x_0)=
\mathbf1_{\text{actual first degree}=j}
-\sum_{H\supset\text{line}}\mathbf1_{m(H)=j}.
$$

(The labelled factor $1/24$ disappears in sorted coordinates
by permutation symmetry.) The number of lattice points
on the allowed tail under $c\le N$ is $N/w_c+O(1)$.
The correction from distinct lines is therefore exactly

$$
\overline B_j=B_j^{\rm plane}
+\sum_{(w,x_0)}\frac{\Delta_j(w,x_0)}{w_c}.
\tag{11}
$$

There is a useful exact filter for the enumeration. Call an
offset active for a direction when, at some $m\le J$,
two bits in two distinct multinomial coefficient blocks
within a coset coincide. This is a finite test of exact bit
positions: if two chain ranks are $i<l$ and coefficient
bits are at positions $b_i,b_l$, equality requires
$(l-i)t=b_i-b_l$. Compute the union of all such integer
offsets, not a parity sum. A nonzero correction ray must
have at least one active near equation. Indeed, without
any initial duplicate bit at any of these powers the
actual expansion, and every containing single-direction
model, retain generic parity. An initial duplicate on
the eventual ray necessarily comes from compositions
of equal slope, and its primitive difference direction
is one of the containing equations; its offset is in
range because the coefficient bit positions are bounded
by $H$. Therefore the canonical line can be generated
from an active equation and any other independent near
equation it contains. No correction ray is lost by
skipping pairs in which neither defining offset is
active. The optional all-pairs mode disables this filter.

## 6. A smaller bound on the constant-term period

For a primitive normal of mass at most $J$, its coordinates
$(v_1,v_2)$ lie in the hexagon
$|x|,|y|,|x+y|\le J$. The maximum absolute determinant
of two vectors in this hexagon is $J^2$: by bilinearity
it suffices to check its six vertices
$(\pm J,0),(0,\pm J),(J,-J),(-J,J)$.
Thus for any independent pair its primitive ray direction
satisfies $w_c=|\Delta|/g\le J^2$.
The integer count on an eventual allowed ray is a linear
term plus a periodic remainder of period $w_c$, with finite
exceptions contributing eventual constants.

The periodic terms of the plane counts have orders dividing
one of the nonzero weights of the original or merged normals,
all at most $J$. This follows from the weighted generating
function and remains true under finite difference.
All finite pairwise intersections of different lines
contribute eventual constants. Hence for the event $q(y)=j$,
using $J=j$, the bounded periodic coefficient's period divides
the lcm in (10). The argument also works at $j=24$ after
including the generic binomial term and subtracting its
indicator in both plane and line contributions. This proves
(10) without asserting the minimal period. In particular it
is a geometric bound specific to a fixed small first exponent.

## 7. Two explicit cancellations in the period classification

The earlier calculation found that order 4 is absent from
$D_6$, and that order 24 is absent from $D_{27}$ despite being
present in neighboring exponents. These illustrate two
different reasons for vanishing.

For order 4 at $j=6$ the only eligible normals up to sign
and permutation are $(4,-3,-1,0)$, $(5,-4,-1,0)$,
$(4,1,-4,-1)$. The exact model calculation gives their
first-exponent-six offsets respectively $5$; $1,4$;
and $-1,1$. No root order above 6 can project onto order 4.
For the first normal, at primitive fourth roots the trace
$T(b)$ is even in $b$, zero for odd $b$, and alternates
on even $b$. The phase $t-p=1$ gives
$G(n)=T(4n+1)-T(n+1)-T(3n+1)=0$.
For the second normal, the positive targets are 5,4,1,
with signs $+,-,-$. Since $5n\equiv n\bmod4$,
$G(n)=-T(t-p)$ is constant for every offset.
For the last normal, the trace at fourth roots is zero
for even $b$ and alternates on odd $b$. The positive
targets, with their signed linear weights, are
$5,-8,3,-2$ at $a_S=5,4,3,1$ respectively.
Writing $b=t-5$ (even), their combination is
$3(T(n+b)+T(3n+b))-8T(b)=0$.
Thus the missing order 4 is caused by local finite-difference
vanishing, not an accidental cancellation between normals.

For order 24 at $j=27$, the only contributing normals
and offsets in the finite model are
$(24,-23,-1,0),t=4$ and $(24,-17,-7,0),t=8$.
Root order 24 cannot come from a lower root order.
Support four would require two weights divisible by 24
and the mass bound rules this out; hence the eligible
normal has weights $(24,a,24-a)$ with $\gcd(a,24)=1$.
Let $T_a$ denote its trace (6) of PR #11. Multiplication
of a primitive root by the automorphism $\xi\mapsto\xi^a$
shows $T_a(b)=T_1(a^{-1}b)$ (indices modulo 24).
The nonconstant part of $G(n)$ for such a normal is
$-T_1(n+a^{-1}t)-T_1(-n+a^{-1}t)$.
For $a=1,t=4$ the phase is 4; for $a=7,t=8$ it is 8
because $7^{-1}\equiv7\bmod24$.
For every primitive 24th root,
$\xi^4+\xi^{-4}=1$ and $\xi^8+\xi^{-8}=-1$.
Since the trace multiplier for weights $(24,1,23)$
is invariant under $\xi\mapsto\xi^{-1}$, the two dynamic
terms are exactly opposite. So are their cyclic differences.
The sign-permutation multiplicities are equal. This is
a genuine inter-plane cancellation, explaining why the
order-24 component of $D_{27}$ vanishes.

The finite identification of the offsets in these two
examples is certified by the earlier rank-one verifier;
the subsequent cancellations are exact root-of-unity
identities.

## 8. Reproduction and scope

Use Python 3.10+ with no external dependencies:

~~~sh
python3 A178253-linear-means.py 8 --output reproduced.json
~~~

The program independently groups full degree compositions
into cosets rather than importing the optimized PR #11
checker. It computes the plane means from the partition
formula, canonicalizes each lattice ray, determines the
actual slope-group parity, and sums (11) as rational numbers.
The JSON contains per-largest-coordinate integer sums and
the exact fractions. The --brute, --all-pairs and --halo
options provide independent checks of lattice residue
selection, the initial-overlap filter, and invariance under
larger safe near-relation cutoffs. The exact results for
lower $j$ remain the same when the arrangement is enlarged.
This is a finite computer-assisted count, with the geometric
bounds and reductions proved above.

The degree-eight computation considered 841 normalized normals, 8,485 primitive allowed slope directions and 6,225,965 distinct candidate rays after the proven overlap filter. Its exact lower-degree rows match the independently run cutoffs 2, 4, 6 and 7, including the all-pairs brute-residue recheck at cutoff 4 with halo 10. At degree two the correction is -18 and the mean is -103/4. The full verification of the two cancellation examples can be repeated with the PR #11 program: select the directions with support at least three and exactly r-2 weights divisible by the specified order (4 or 24), restrict p to the indicated degree limit, and retain offsets classified as j=6 or j=27. Their finite lists are those in Section 7.
