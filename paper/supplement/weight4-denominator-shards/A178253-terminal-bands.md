# Terminal-degree and denominator-band reductions for rank-two corrections

A research supplement to [PR #13](https://github.com/ayame-aqua/oeis-a178253-lean/pull/13) and [PR #14](https://github.com/ayame-aqua/oeis-a178253-lean/pull/14).
The results concern binary weight four and the low-degree distribution.
The manuscript and Lean theorem files are untouched.

## 1. Mixed mass bound and disjoint denominator bands

Let $u,v\in\mathbb Z^3$ be restrictions to the three free
coordinates of two primitive four-coordinate relations
whose full coordinate sums vanish. Write $p(u)$ and $p(v)$
for the sums of the positive entries of the respective full
normals. Let the line of intersection have primitive
direction $w$ oriented in the nonnegative sorted chamber,
with largest coordinate $d=w_c>0$.

For a projected normal of mass $p$, its first two coordinates
lie in the hexagon $|x|,|y|,|x+y|\le p$. The maximum absolute
determinant of two vectors of masses $p,q$ is $pq$: scale
each to the unit hexagon and apply bilinearity and its six
vertices. Consequently, if the two normals are independent,
$$d=\frac{|u_1v_2-u_2v_1|}{\gcd(u\times v)}\le p(u)p(v).\tag{1}$$
For a line in the band $d\ge D$ of an arrangement of mass
at most $J$, each of its two defining normals must have
mass at least $\lceil D/J\rceil$. The same is true of
**every** containing normal: it is independent of at
least one of the two original independent normals and
(1) applies to that pair. Thus one may discard all
lower-mass normals in the band both when generating
candidate rays and when subtracting one-relation model
indicators. There is no change in any delta correction
in the band.

The canonical direction and intercept key $(w,x_0)$ fixes
$d$ uniquely, so disjoint bands partition the signed phase
histogram exactly. For a band $S\subseteq\{1,\ldots,J^2\}$,
compute only its entries $h_j(d,r)$ for $d\in S$.
The full line correction is obtained by adding the rational
band corrections $\sum_{d\in S,r}h_j(d,r)/d$; add the
**unfiltered** rank-one plane mean only once. The bands can
be processed separately and their histograms merged,
without holding the global candidate-ray set in memory.
One may select an arbitrary set of denominators rather
than an interval.

## 2. Terminal-degree restriction

Fix $2\le J<24$ and wish to calculate only the first-degree-$J$
indicator correction $\Delta_J$. The generic degree-$J$
parity is even because the generic first odd degree is 24.
If $\Delta_J$ is nonzero, either the actual first degree is
$J$ or some containing single-plane model has first degree
$J$. Both alternatives require an initial raw-coefficient
bit overlap at degree $J$ itself: otherwise all raw bits
are disjoint, and both actual and single-model degree-$J$
parities are generic. Therefore some active relation on
the ray is active specifically at degree $J$.

Combine this observation with the fresh-contact theorem of
PR #14. If at least two distinct relations are active at
some inspected degrees, select one active at degree $J$
and intersect it with any independent active relation.
If exactly one is active through $J$, it is active at
degree $J$, and a nonzero correction forces a fresh
compressed bit in one coset to contact a different coset
at some degree at most $J$. The same active terminal
anchor is used. These two cases retain every nonzero
$\Delta_J$. The secondary fresh contact must still be
checked at all inspected degrees, not only at the terminal
degree.

This is a target-only reduction; it does not certify
other rows using the restricted candidate list. The
standalone implementation retains the earlier all-degrees
generator and the broader brute-residue all-pairs mode
for auditing. It caches raw contact equations across
anchor offsets and supports both disjoint bands and
explicit denominator subsets.

## 3. High-order witnesses for the full bounded period

The full line frequency at primitive order $e>1$ is
nonzero precisely when
$$Q_{j,e}(X)=\sum_{e\mid d}\frac1d\sum_r h_j(d,r)X^{r\bmod e}$$
has a nonzero remainder modulo $\Phi_e$, as proved in
PR #13. Since $d\le j^2$, for $e>j^2/2$ the only
possible contributing denominator is $d=e$.
Write $H_e(X)=\sum_r h_j(e,r)X^r$.
Then the order is present if and only if
$H_e\not\equiv0\pmod{\Phi_e}$. Such orders exceed $j$,
so no plane contribution can cancel them.

This gives a sufficient sharpness certificate requiring
only selected high-denominator rows. For every prime
$\ell\le j^2$ let $q$ be its maximal power at most $j^2$.
Choose any multiple $d$ of $q$ in $(j^2/2,j^2]$; one
always exists by taking $d=q\lfloor j^2/q\rfloor$.
If for each such $q$ at least one chosen $d$ has
$H_d\not\equiv0\pmod{\Phi_d}$, then the least period of
$C_j$ is the full geometric upper bound
$\operatorname{lcm}(1,\ldots,j^2)$. A zero test for a
particular choice of $d$ does not prove the absence of
$q$; one may test other multiples.

## 4. Exact degree-eleven high-band certificate

For $J=11$, the band $d\ge101$ requires only normals of
masses ten and eleven. The exact Python terminal
enumeration found 390,314 candidate rays in 6,058
primitive allowed directions, matching the independent
fresh-contact calculation and an all-pairs brute-residue
audit with halo 24 (14,727,658 candidate rays).
Every signed phase entry agrees. In particular the
following six witnesses use unique multiples in the range
$d\le121$:

| $d$ | Constant coefficient of $H_d\bmod\Phi_d$ | $H_d(1)$ | Remainder modulo corresponding prime |
|---:|---:|---:|---:|
| 101 | 133 | -37374 | 97 |
| 103 | 112 | -30246 | 36 |
| 107 | 42 | -23418 | 15 |
| 109 | 80 | -18862 | 104 |
| 113 | 90 | -9852 | 92 |
| 121 | 32 | -16048 | 1 (mod 11) |

Nonzero cyclotomic remainders force all six factors in
the least period of $C_{11}$. They also force the exact
corresponding prime valuations of the reduced denominator
of the full mean $\overline B_{11}$. For the five primes
greater than 11 there is no other ray denominator
divisible by that prime (all denominators are at most 121).
The corresponding signed sum is nonzero modulo the prime,
so no other ray term can cancel it. For $11^2=121$ this
is the only ray denominator with 11-adic valuation two,
and its signed sum is nonzero modulo 11. The other ray
terms have denominator valuation at most one.

The plane mean denominators contain no prime greater than
11; the formula in PR #12 uses products of nonzero
primitive weights, factorials of size at most three and
label factors dividing 24. At 11 a primitive normal of
mass at most 11 cannot have two nonzero weights divisible
by 11: they would be opposite weights $11,-11$, leaving
no other nonzero weight, contradicting primitivity.
This continues to hold for the primitive merged normals
in the repeated-position correction (their mass cannot
increase). The plane mean therefore has 11-adic denominator
valuation at most one. Consequently in the **full** mean
denominator each of 101,103,107,109,113 occurs to valuation
one and 11 to valuation two. Their product is
$1,658,947,674,197$. This argument does not require computing
the lower-denominator rays.

More generally, let $\ell^k$ be the largest power of a prime
not exceeding $j^2$. If the plane mean has denominator
valuation strictly below $k$, the highest possible
$\ell$-adic denominator valuation is attained if and only if
$\sum_{d:\,v_\ell(d)=k} H_d(1)(d/\ell^k)^{-1}\not\equiv0\pmod\ell.$
This follows by multiplying the mean by $\ell^k$ and reducing
its terms modulo $\ell$ in the localized rationals. Only the
indicated denominator shard is needed for this test.

## 5. Complete period from selected high denominators

For $J=11$, we additionally computed the following
16 denominators outside the preceding high band:
$61,64,67,71,73,79,81,82,83,86,89,93,94,97,98,100.$
These are the remaining largest multiples of the maximal
prime powers up to 121. Their target-only candidate set
consisted of 3,593,888 rays in 12,506 directions.
Every one of the selected orders has a nonzero primitive
frequency. Together with the band $101\le d\le121$, this
gives 3,984,202 candidate rays in the disjoint shards and
3,623 nonzero signed phase entries. An independent
Ramanujan-norm check of these entries forces exactly the
geometric upper bound:

$P(C_{11})=\operatorname{lcm}(1,\ldots,121)
=10514768575588513054648621420819083891762891880353600.$

In particular the bound is now known to be sharp for every
$j=5,\ldots,11$. This degree-eleven conclusion requires no
ray of denominator at most 60, and uses only selected rows
above 60.

The additional high prime phase sums give the following
nonzero residues, with each sum taken in its corresponding
row $d=\ell$:

| $\ell$ | $H_\ell(1)\bmod\ell$ |
|---:|---:|
| 61 | 4 |
| 67 | 62 |
| 71 | 61 |
| 73 | 25 |
| 79 | 51 |
| 83 | 52 |
| 89 | 19 |
| 97 | 2 |

Combining with the preceding table proves exact denominator
valuation one for every prime $61\le\ell\le121$ and valuation
two at 11. Specifically, the reduced denominator of the full
mean is divisible by
$121\prod_{61\le\ell\le121,\,\ell\text{ prime}}\ell
=1989232101225597776817484897$. These valuations do not
depend on any uncomputed low ray denominators.

## 6. Full degree-eleven mean

A subsequent full terminal-only enumeration considered
28,252,680 canonical candidate rays, 56,099 primitive
directions and 2,161 normals. It yielded 7,355 nonzero
signed phase entries and 13,470,842 rays with nonzero
correction. Every selected high-denominator row matches
the independently obtained shard certificates entry for
entry. Every line order from 2 through 121 occurs.

The full average linear coefficient is

$\overline B_{11}=
-\frac{238914117445606623951696826875393584584133833528237714933}
{467323047803933913539938729814181506300572972460160}.$

The independently computed plane mean is
$-6018983903/6652800$, agreeing with PR #11, and the full
signed line correction is
$-894342437003911306198241322191930811944096165841306651649/
1752461429264752175774770236803180648627148646725600$.
The exact rational sum of these terms gives the displayed
mean. The full independent Ramanujan checker reproduces
all 120 nonzero orders and verifies all fourteen high
prime-power denominator witnesses directly on the reduced
full fraction. The high-shard certificate alone requires
only about 14.1% of the full candidate count; the period was
certified before the full mean calculation completed.
The full computation is not claimed for degrees above 11.

## 7. Reproduction

The standalone Python generator computes exact integer
histograms and rational means. When a proper band or
denominator subset is selected it emits partial line
corrections only, not a purported full mean or period.

~~~sh
python3 A178253-terminal-bands.py 11 --target-only --min-d 101 --workers 6 --output high11.json
python3 A178253-terminal-bands.py 11 --target-only --denominators 61,64,67,71,73,79,81,82,83,86,89,93,94,97,98,100 --workers 6 --output orders11.json
python3 A178253-terminal-bands.py 11 --target-only --workers 8 --output full11.json
~~~

The companion JSON contains the complete selected high
shards, all exact signed phases, and the forced period as a
decimal string. The independent checker applies the
Ramanujan norm to each high order rather than polynomial
division and verifies every stated prime valuation
witness. The second high-band verifier is a separate
Node program using direct full-coset arithmetic and an
optional brute-residue lattice enumeration. The Python
direct-powers audit replays 512 sampled degree-eleven
canonical rays, including 127 with first exponent eleven,
after the stabilization cutoff; all parities agree.

~~~sh
python3 A178253-terminal-bands-check.py
python3 A178253-terminal-bands-check.py --merge high11.json orders11.json --output reproduced-shards.json
python3 A178253-terminal-bands-audit.py
node A178253-degree11-high-audit.cjs
node A178253-degree11-high-audit.cjs brute
~~~

The brute audit is deliberately slower. A cutoff-six terminal-only replay matched the complete earlier
certificate exactly. The selected high-shard period and all
fourteen denominator factor witnesses are independently checked.
To verify the complete degree-eleven mean and the complete
phase histogram against the independent high shards, run:

~~~sh
python3 A178253-terminal-bands-check.py --full A178253-degree11-full.json
~~~

The mathematical reductions are proved above. The finite
histogram and frequency calculations are computer-assisted,
not new Lean formalizations.
