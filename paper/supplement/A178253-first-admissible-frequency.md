# Sharp frequency at the first admissible exponent for fixed even weight

Research supplement (ordinary mathematical proof, not a Lean theorem).
The argument builds on the block-separation and orbit-parity results of
[the manuscript](../main.tex), especially the orbit-parity formula
(label `thm:orbit-parity`) and its divisibility obstruction. It gives a
matching lower bound to the exceptional-set estimate at the first
admissible generic exponent. No claim of literature priority is made.

## Statement

Write $s_2(n)$ for the binary digit sum. Set $q(n)$ equal to the least
positive $m$ with $s_2(n^m)$ odd, and set $q(n)=\infty$ if no such $m$
exists. Fix an even integer $k\ge 2$, and put
$d=2^{v_2(k)}$ and $\varepsilon=s_2(d!)\bmod 2$.

Let $P_k(X)$ denote the fraction of positive integers $n<X$ of binary
weight exactly $k$ for which $q(n)=d$. The same notation may instead
refer to the fraction restricted to odd $n$. In both interpretations,
as $X\to\infty$,

$$
\begin{cases}
P_k(X)=\Theta_k(1/\log_2 X),&\varepsilon=0,\\
1-P_k(X)=\Theta_k(1/\log_2 X),&\varepsilon=1.
\end{cases}
$$

Thus the first admissible generic exponent is either rare with sharp
order $1/\log X$, or typical with a complementary set of precisely
that order. This is a statement at $d$ only, not at every possible
first exponent.

## Generic parity and the upper estimate

Write $n=\sum_{i=1}^k 2^{a_i}$ with $0\le a_1<\cdots<a_k$.
For a weak composition $e$ of $m$ into $k$ parts, write
$C(e)=m!/\prod_i e_i!$. The multinomial expansion is

$$n^m=\sum_{|e|=m} C(e)2^{e\cdot a}.$$

The generic weight is $G(k,m)=\sum_{|e|=m}s_2(C(e))$.
In an orbit under permutation of the $k$ entries of $e$, each summand
is equal. Only odd-sized orbits contribute modulo two. By the
multinomial form of Lucas's theorem, their multiplicities partition
the binary 1-bits of $k$ without carries. Every such multiplicity is
a multiple of $d$. Hence there are no odd-sized orbits when
$1\le m<d$. At $m=d$ there is exactly one: $d$ entries equal to one and
the other $k-d$ entries equal to zero (if $k=d$, there are no zeros).
Indeed, every nonzero part value must be multiplied by a multiplicity
at least $d$, so the only possibility is the part value one with
multiplicity exactly $d$. Its multinomial coefficient is $d!$.
Consequently $G(k,m)$ is even for $m<d$ and
$G(k,d)\equiv\varepsilon\pmod 2$.

Fix a positive integer $B$ with $2^B>2d!$.
If $|(e-e')\cdot a|\ge B$ for every distinct pair of weak
compositions of the same degree $1\le m\le d$, the binary coefficient
blocks are disjoint and $s_2(n^m)=G(k,m)$ in this range.
There are only finitely many pairs for fixed $k$.

At $X=2^N$, any violation lies in one of the strips
$|(e-e')\cdot a|<B$ with $0\le a_i<N$. Write the nonzero
difference vector as $\delta=e-e'$. By fixing $k-1$ coordinates
and solving for a coordinate with nonzero coefficient, each strip
contains $O_k(N^{k-1})$ integer tuples. In the odd sample $a_1=0$,
we can solve for some coordinate other than the first, since
$\sum_i\delta_i=0$ and $\delta\ne0$. This gives $O_k(N^{k-2})$ tuples.
The total sample sizes are $\binom Nk$ and $\binom{N-1}{k-1}$,
respectively. Away from the strips, $q(n)=d$ if and only if
$\varepsilon=1$. Thus the stated exceptional fraction is
$O_k(1/N)$ in both samples.

## Lower estimate: a single collision on a full-dimensional slice

Assume $k\ge4$. Work in the odd sample $a_1=0$ and impose the
single exact relation

$$a_4-a_3=(d-1)a_2.$$

Let $H$ be this linear subspace of the $k-1$ free real coordinates,
of dimension $k-2$. There are strictly increasing positive
coordinates in $H$ that avoid all other collision hyperplanes
of degree at most $d$. To see this explicitly, put $T=d^2+1$ and use

$$u=(0,T,T^2,T^2+(d-1)T,T^3,\ldots,T^{k-2}).$$

For $k=4$ the list ends at its fourth entry. Since $d\ge2$, all
entries are strictly increasing. If $\delta=e-e'$ with
$|e|=|e'|=m\le d$, then each $|\delta_i|\le d$. Substitution gives

$$
\delta\cdot u =
(\delta_2+(d-1)\delta_4)T+(\delta_3+\delta_4)T^2+
\sum_{i=5}^k \delta_i T^{i-2}.
$$

All coefficients have absolute value at most $d^2=T-1$.
If this expression vanishes, each coefficient is zero: a nonzero
highest term of degree $j$ has magnitude at least $T^j$, while
all lower terms together have magnitude at most $T^j-1$.
Using also $\sum_i\delta_i=0$, we find that

$$\delta=h(d-1,-(d-1),-1,1,0,\ldots,0),\qquad h\in\mathbb Z.$$

The positive entries of the primitive vector sum to $d$, whereas
those of any composition difference of degree $m$ sum to at most
$m$. Thus there can be no nonzero such difference for $m<d$.
For $m=d$ the only possible differences are the primitive vector
and its negative. Since its positive and negative parts each sum
to $d$, there is only one unordered pair of compositions giving
this difference:

$$
e=(d-1,0,0,1,0,\ldots,0),\qquad
e'=(0,d-1,1,0,0,\ldots,0).
$$

Both multinomial coefficients equal $d$.

Now normalize $u$ by a positive scalar so that its largest coordinate
is strictly below one. A sufficiently small relatively open bounded
neighborhood $U\subset H$ around that point lies in
$0<a_2<\cdots<a_k<1$. Since the set of composition differences
of degrees up to $d$ is finite, we can shrink $U$ so that, for
each difference not proportional to the primitive vector above,
$|\delta\cdot a|>\eta$ throughout $U$, for a common fixed
$\eta>0$. This follows by continuity and nonvanishing at the
normalized point.

Parametrize $H$ by the free coordinates $a_2,a_3,a_5,\ldots,a_k$;
the omitted coordinate $a_4=a_3+(d-1)a_2$ is an integral linear
combination of two of them. The preimage of $U$ contains an
open rectangular box of positive side lengths. After dilation by
$N$, this box contains $\Omega_k(N^{k-2})$ integer free-coordinate
tuples, yielding as many distinct strictly increasing integer
tuples in $NU$. All their nonzero inter-block distances for
degrees up to $d$ are greater than $N\eta$.

For sufficiently large $N$ these distances exceed $B$.
At degrees below $d$ every block is disjoint. At degree $d$ there
is just one coincident pair, with coefficients $d,d$.
After combining the two blocks the coefficient becomes $2d$,
and blocks remain disjoint since each coefficient is at most
$2d!<2^B$. As $d$ is a power of two,

$$s_2(d)+s_2(d)-s_2(2d)=1.$$

It follows that $s_2(n^m)=G(k,m)$ for $m<d$ and
$s_2(n^d)=G(k,d)-1$. If $\varepsilon=0$, these bases have
$q(n)=d$; if $\varepsilon=1$, they do not have $q(n)=d$.
Dividing the count $\Omega_k(N^{k-2})$ by $\binom{N-1}{k-1}$
proves the matching lower estimate in the odd sample.

For the sample of all bases, apply the odd construction with
$L=\lfloor N/2\rfloor$ in place of $N$. For every resulting odd
$n<2^L$, use all shifts $2^t n$ with $0\le t\le N-L$.
These are distinct because their odd parts and 2-adic valuations
uniquely determine them. All lie below $2^N$ and satisfy
$s_2((2^t n)^m)=s_2(n^m)$ at each positive $m$.
This gives $\Omega_k(N^{k-1})$ exceptions among $\binom Nk$ bases.

## Weight two and general cutoffs

For $k=2$, $d=2$ and $\varepsilon=1$. Every odd weight-two base
has the form $1+2^a$, $a\ge1$. Its square is
$1+2^{a+1}+2^{2a}$. For $a\ge2$ the three exponents are distinct,
so $q(n)=2$. For $a=1$ the square is nine, of weight two,
so $q(3)\ne2$. Thus the only odd exception is three, and the
exceptions among all bases are exactly its shifts. Their respective
counts at $2^N$ are $1$ and $N-1$ for $N\ge2$. This proves the
same bounds.

Lastly, bracket arbitrary $X$ between $2^N$ and $2^{N+1}$ with
$N=\lfloor\log_2 X\rfloor$. Both the numerator counting exceptional
bases and the sample size are monotone in $X$; the bounds at
adjacent powers of two have the same orders. This proves the claim
for all sufficiently large $X$.

## Exact illustrations

| $k$ | Bit positions | Weights of powers $1,\ldots,d$ |
|---:|---|---|
| 2 | (0, 1) | 2, 2 |
| 2 | (0, 2) | 2, 3 |
| 4 | (0, 17, 289, 340) | 4, 10, 36, 53 |
| 4 | (0, 17, 289, 4913) | 4, 10, 36, 54 |
| 6 | (0, 5, 25, 30, 125, 625) | 6, 20 |
| 6 | (0, 5, 25, 125, 625, 3125) | 6, 21 |

The first pair illustrates the weight-two exception. At weight
four the single collision creates an odd fourth power; at weight
six it removes an odd square. The table can be checked by computing
the literal integer $n=\sum_i2^{a_i}$, raising it to powers
$1,\ldots,d$, and counting binary ones. These examples illustrate
the proof; they are not the source of the asymptotic bounds.

This supplement leaves the manuscript and Lean declarations unchanged.
It makes no claim about a global upper bound.

For first exponents 57, 58, and 59 at weight four, the
[Lean development](../../OeisA178253/FirstExponent/) proves individual
examples. The infinite families of odd bases for these exponents have
yet to be formalized in this repository.
