# Leading frequency of square-parity exceptions at fixed even weight

Research supplement: an ordinary counting proof, not a Lean theorem.
This extends the known weight-four square counts to arbitrary fixed
even weight. It uses only the square expansion and bounded-rank
lattice counts; the general first-admissible-exponent result is
not needed. No historical priority claim is made.

## Statement

Let $k\ge2$ be a fixed even integer. Write $s_2$ for the binary digit
sum and put $L=\log_2 X$. Let $F_k(X)$ denote the fraction of all
positive integers $n<X$ of binary weight $k$ for which

$$s_2(n^2)\not\equiv k(k+1)/2\pmod 2.$$

Let $F_k^{\rm odd}(X)$ denote the corresponding fraction restricted
to odd integers. Then

$$
\begin{aligned}
F_k(X)&=\frac{C_k}{L}+O_k(L^{-2}),\\
F_k^{\rm odd}(X)&=\frac{C_k^{\rm odd}}{L}+O_k(L^{-2}),\\
C_k&=\frac{k(k-1)(k^2-2k+12)}{12},\\
C_k^{\rm odd}&=\frac{k-1}{k}C_k.
\end{aligned}
$$

For $k\equiv0\pmod4$, these fractions are exactly the frequencies
of first odd-weight exponent $2$. For $k\equiv2\pmod4$, they are
the complementary frequencies: an even-weight base has first
odd-weight exponent $2$ if and only if its square has odd weight.

## 1. Classify initial collisions

At $X=2^N$ write each base uniquely as
$n=\sum_{i=1}^k2^{a_i}$, $0\le a_1<\cdots<a_k<N$.
Its square, before carrying, is a sum of $k(k+1)/2$ powers of two:

$$
n^2=\sum_i2^{2a_i}+\sum_{i<j}2^{a_i+a_j+1}.
$$

An initial collision means an equality of the exponents of two
distinct summands in this expression. There are exactly three
types, each counted once by its set of occupied positions:

1. **Consecutive pair:** $x<y$ with $y=x+1$. The mixed term
   at $x+y+1$ coincides with $2y$.
2. **Triple:** $x<y<z$ with $2y=x+z+1$. The mixed term
   at $x+z+1$ coincides with $2y$.
3. **Quadruple:** $x<y<z<w$ with $x+w=y+z$.
   The mixed terms for $(x,w)$ and $(y,z)$ coincide.

To exhaust the possibilities, two diagonal terms cannot coincide.
A diagonal and a mixed term with one index in common can coincide
only at the larger of two consecutive positions. If their indices
are disjoint, the diagonal position must be strictly between the
two mixed positions (a possible equality with the upper position
would require a repeated index). Two mixed terms sharing an index
cannot coincide. Of the three pairings of four ordered distinct
positions, only the outside-versus-inside pairing can have equal
sums.

Each listed shape corresponds to exactly one unordered pair of
colliding summands. Distinct occurrences have nonproportional
equation normals in the position variables: in the three types
these are, up to sign, the vectors with nonzero entries
$(1,-1)$, $(1,-2,1)$, and $(1,-1,-1,1)$ on their ordered supports.
Different supports cannot have proportional normals, and there
is only one possible equation of each type on a given support.
Consequently bases with at least two initial collisions satisfy
at least two independent affine equations.

## 2. A single initial collision changes parity, to leading order

If there is no initial collision, all the uncarried exponents are
distinct and the generic parity is unchanged. If there is exactly
one collision, at exponent $E$, replacing its two copies of $2^E$
by a single $2^{E+1}$ reduces the digit count by one. This is the
only carry precisely when no original summand occupies $E+1$.

We show that an original summand at $E+1$ imposes an independent
affine equation in addition to the collision equation. Represent
a summand by a degree-two weak composition vector $b$ (either
$2e_i$ or $e_i+e_j$ for $i\ne j$, where $e_i$ is the unit vector).
Its exponent equals $b\cdot a+\lambda_b$ with $\lambda_b=0$
for a diagonal and $\lambda_b=1$ for a mixed term. Suppose
$b,b'$ are the colliding vectors, so
$(b-b')\cdot a=\lambda_{b'}-\lambda_b$. If a third vector $c$
occupies $E+1$, then

$$(c-b)\cdot a=1+\lambda_b-\lambda_c.$$

For a triple or a quadruple collision, $b-b'$ is a primitive
integer vector whose positive and negative parts each sum to two.
If $c-b$ were proportional to $b-b'$, integrality and
primitivity would make it an integer multiple of $b-b'$. The
positive-part sum bound of two for differences of degree-two
compositions then allows only zero or one step in either
direction. Since the two endpoints already have distance one
along this line, a third distinct vector would be two steps
away from at least one endpoint, violating that bound.
Thus no such third vector is collinear.

For a consecutive-pair collision, the line through the two
colliding compositions has only the three possible degree-two
integer vectors supported on the two associated indices. At
positions $x,x+1$ these three summands have exponents
$2x,2x+2,2x+2$. The third one is at $E-2$, not $E+1$.
Every other third vector is again noncollinear with the
colliding pair. Hence in all cases a next-bit continuation
requires a second independent affine equation.

There are finitely many choices of summands and equations for
fixed $k$. For two independent affine equations in the $k$
position variables, there are $O_k(N^{k-2})$ integer solutions:
choose a nonsingular two-column minor and fix the other $k-2$
variables. The two remaining coordinates are determined
uniquely, whether or not they are integers in range.
In the odd sample $a_1=0$, the same argument gives
$O_k(N^{k-3})$ solutions for $k\ge4$. Indeed, every equation
normal here has coordinate sum zero, and deletion of its first
coordinate is injective on that subspace; independence is
preserved. The weight-two case is handled directly below.

The number of distinct initial collision occurrences, counted
with multiplicity across all bases, therefore equals the number
of parity exceptions up to $O_k(N^{k-2})$ (all bases), or
$O_k(N^{k-3})$ (odd bases). A base outside the rank-two
exceptional set has either no collision, or one collision
with exactly one carry. A base inside that set contributes
a bounded number of initial collision occurrences, since
$k$ is fixed. No claim about parity after multiple carries
is necessary.

## 3. Count collision shapes

For $r=2,3,4$ let $A_r(N)$ count the ordered shapes of that
size from Section 1 within $[0,N)$. Let $A_r^0(N)$ count the
shapes whose smallest entry equals zero. The leading terms are

| $r$ | $A_r(N)$ | $A_r^0(N)$ |
|---:|---:|---:|
| 2 | $N+O(1)$ | $1$ |
| 3 | $N^2/4+O(N)$ | $N/2+O(1)$ |
| 4 | $N^3/12+O(N^2)$ | $N^2/4+O(N)$ |

For pairs, $A_2=N-1$ for $N\ge1$. For triples, one chooses
two endpoints of opposite parity (there are
$\lfloor N/2\rfloor\lceil N/2\rceil$ such unordered pairs), except
consecutive endpoints, which do not give a strictly interior
middle. The middle is then forced to be $(x+z+1)/2$.
If $x=0$, the possible $z$ are odd integers at least three.
These yield the two triple estimates.

For quadruples, every solution is uniquely of the form
$(x,x+s,x+s+t,x+2s+t)$ with $x\ge0$, $s,t\ge1$ and
$x+2s+t<N$. For a fixed $s$ and $M=N-1-2s\ge1$, the
number of choices for $x,t$ is $M(M+1)/2$. Summing over
$s$ gives $N^3/12+O(N^2)$. With $x=0$, the count for
each $s$ is $M$; its sum is $N^2/4+O(N)$.

Thus $A_r(N)=c_r N^{r-1}+O(N^{r-2})$ for
$(c_2,c_3,c_4)=(1,1/4,1/12)$, and
$A_r^0(N)=(r-1)c_r N^{r-2}+O(N^{r-3})$.
For $r=2$ the anchored expression is exact.

## 4. Complete the count and normalize

Take $k\ge4$. Each occurrence of a size-$r$ shape in an
arbitrary weight-$k$ base is completed by choosing $k-r$
other occupied positions from $N-r$ positions. Its total
count over all bases is

$$
A_r(N)\binom{N-r}{k-r}
=\frac{c_r}{(k-r)!}N^{k-1}+O_k(N^{k-2}).
$$

In an odd base, either the zero position lies in the shape or
is an extra position. This gives

$$
A_r^0(N)\binom{N-r}{k-r}+
\big(A_r(N)-A_r^0(N)\big)\binom{N-r-1}{k-r-1}.
$$

The second term is interpreted as zero if $k=r$.
Its leading coefficient, together with the first term, is

$$
\frac{(r-1)c_r}{(k-r)!}+
\frac{(k-r)c_r}{(k-r)!}
=\frac{(k-1)c_r}{(k-r)!}.
$$

The combined count is this constant times $N^{k-2}$,
with error $O_k(N^{k-3})$, including $k=r$.
By Section 2 these sums count parity exceptions to the
indicated error. Divide by $\binom Nk=N^k/k!+O_k(N^{k-1})$
and $\binom{N-1}{k-1}=N^{k-1}/(k-1)!+O_k(N^{k-2})$
for all and odd bases respectively. The resulting all-base
leading constant is

$$
\begin{aligned}
C_k &= k(k-1)
+\frac{k(k-1)(k-2)}4
+\frac{k(k-1)(k-2)(k-3)}{12}\\
&=\frac{k(k-1)(k^2-2k+12)}{12}.
\end{aligned}
$$

The odd-base constant is $(k-1)C_k/k$.

For $k=2$, write the odd part as $1+2^a$. Its square has three
distinct 1-bits when $a\ge2$ and two when $a=1$. The unique odd
exception is $3$, and the all-base exceptions are precisely
$3\cdot2^t$. For $N\ge2$, their counts are $1$ and $N-1$,
respectively, so the corresponding fractions are exactly
$1/(N-1)$ and $2/N$. These agree with the formula.

Finally, for general $X$, bracket between $2^N$ and $2^{N+1}$
where $N=\lfloor\log_2 X\rfloor$. Both the count of exceptions
and the sample size are monotone in the cutoff. Their respective
estimates at $N$ and $N+1$ have identical leading terms to the
required error orders (expanding $N+1$ changes each leading
term only by its stated error order). Dividing yields the
claimed remainder $O_k(L^{-2})$.

## Examples and scope

| Weight $k$ | Generic square parity | All-base constant | Odd-base constant |
|---:|---|---:|---:|
| 2 | odd | 2 | 1 |
| 4 | even | 20 | 15 |
| 6 | odd | 90 | 75 |
| 8 | even | 280 | 245 |

The weight-four constants agree with the weight-four counting
result. As a finite sanity check, exact enumeration of all
subsets of $[0,16)$ gives the following counts. Direct binary
digit sums of the integer squares agree with the stated
classification of zero initial collisions and single initial
collisions with no continuation.

| $k$ | All bases | Parity exceptions | Odd bases | Odd parity exceptions |
|---:|---:|---:|---:|---:|
| 2 | 120 | 15 | 15 | 1 |
| 4 | 1,820 | 1,084 | 455 | 261 |
| 6 | 8,008 | 3,897 | 3,003 | 1,425 |

The finite counts are illustrations, not estimates from which
the leading constants were fitted. Their asymptotic derivation
is valid for every fixed even $k$. The result concerns square
parity only. It gives no leading constants for higher powers or global
bound for first exponents.

For first exponents 57, 58, and 59 at weight four, the
[Lean development](../../OeisA178253/FirstExponent/) proves individual
examples. The infinite families of odd bases for these exponents have
yet to be formalized in this repository.
