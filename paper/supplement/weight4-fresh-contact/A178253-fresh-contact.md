# Fresh-contact reduction for rank-two corrections at weight four

This supplement advances the low-degree mean computation in
[PR #13](https://github.com/ayame-aqua/oeis-a178253-lean/pull/13).
It changes the candidate generator, not the exact indicator
evaluation or the phase/cyclotomic reduction. No manuscript or
Lean theorem files are changed.

## 1. Candidate theorem

Fix a cutoff $2\le J<24$. Write an eventual canonical lattice
ray in the strictly sorted chamber as $x=x_0+Tw$ with $w$
primitive. For every degree $m\le J$ and weak composition $e$
of $m$ into four parts, consider the binary bits of its
multinomial coefficient shifted to the position
$e\cdot(0,x)$. We call a primitive relation $(v,t)$
*active* on the ray if, at some inspected degree, two distinct
raw coefficient blocks overlap in at least one bit and the
difference of their exponent vectors is a nonzero multiple
of $v$. The offset $t=v\cdot(0,x)$ is constant on the ray.
This condition concerns initial bit overlap, not odd parity.
All active relations have positive mass at most $J$ and
$|t|\le2J$.

Let $\Delta_j$ be the eventual true first-degree-$j$
indicator minus the sum of the containing one-relation model
indicators, for $j\le J$. The generic first degree is 24.
The following theorem gives a complete candidate set for rays
on which any $\Delta_j$ is nonzero:

1. Intersect any two independent active relations.
2. Choose one active relation as anchor. At any inspected
   degree, group compositions into cosets modulo its primitive
   direction and add the shifted multinomial coefficients
   exactly in each coset. Call a bit of a compressed coset
   *fresh* when it was absent from the union of raw bits
   of that coset. Intersect the anchor with an equation
   requiring a fresh bit in one coset to meet a compressed
   output bit in another coset.

**Proof.** If no relation is active, the raw bit sets are
pairwise disjoint at all inspected degrees. Then the true
parity and all single-model parities are generic. If at least
two relations are active, their primitive directions must be
independent: parallel directions are identified up to sign,
and a fixed direction has a unique offset on the ray. This
gives case 1.

Otherwise exactly one active relation exists. Every other
plane model retains the generic parity. If the compressed
coset bit sets for the anchor are disjoint at all inspected
degrees, adding them produces exactly the anchor-only parity
pattern, hence every correction vanishes. Therefore a nonzero
correction requires a shared compressed output bit across two
distinct cosets at some degree. If the shared bit belonged to
the raw union on both sides, two original coefficient blocks
would overlap, producing another active primitive relation
transverse to the anchor. This contradicts uniqueness.
Thus a shared compressed output bit is fresh in at least one
of the two cosets, proving case 2. The argument only uses
generic-baseline subtraction; applying it at or above degree
24 would require the corresponding baseline-aware evaluator,
which is not implemented in this supplement.

## 2. Integer contact equations and safe superset

For a fixed anchor $(v,t)$, every relative exponent shift
within a coset is a fixed integer. A fresh bit can be
written as $e\cdot(0,x)+u$, choosing $e$ to have the
largest original starting shift no greater than the bit.
Terms starting higher than the bit do not affect it. The
sum of all degree-$m$ coefficients is $4^m$, so the bit
distance $u$ from this start satisfies $0\le u\le 2m$.
A compressed output bit in another coset is either raw
or fresh. In the raw case its original composition $f$
and coefficient bit position $v'$ give
$f\cdot(0,x)+v'$ with $0\le v'\le2m$; in the fresh case
use the same nearest-start rule. Their contact is the
integer affine equation
$$(e-f)\cdot(0,x)=v'-u.$$
It is transverse to the anchor, since the cosets are
distinct. Divide by the gcd of the projected normal if the
offset is divisible by it, otherwise discard the equation.
The projected gcd agrees with the full gcd because the
four coordinates sum to zero. This produces a primitive
normal of positive mass at most $m$ and offset of absolute
value at most $2m$.

For computational efficiency the implementation allows the
fresh bit to meet **any** raw bit of another coset, even
one consumed during compression, or any fresh bit there.
This is a harmless superset of the theorem's second case.
Singleton cosets cannot create fresh bits; no need to
compress them. The program deduplicates all transverse
primitive equations per anchor offset, discards normals
whose cross product cannot be oriented in the sorted
positive chamber, and uses the exact Cramer/Bezout
canonicalization and eventual parity evaluation of PR #13.
Optional parallel processing only changes the evaluation
order, not the set or the signed sums.

All rays with a nonzero correction occur in the generated
set. Extraneous rays are permitted: their eventual
indicator differences are independently computed, not
assumed nonzero. Consequently the complete signed phase
histograms $h_j(d,r)$, rather than only their means, must
agree with the former broader enumeration.

## 3. Computation and results

| Cutoff | Broader generator candidate rays | Fresh-contact candidate rays |
|---:|---:|---:|
| 6 | 696,760 | 150,112 |
| 9 | 18,467,416 | 4,445,172 |
| 10 | not rerun | 11,043,660 |

At cutoff nine the new candidate set is 75.93% smaller,
while **every exact JSON row**, including all signed
phase histogram entries, means, and cyclotomic remainders,
agrees with PR #13's broader enumeration. At cutoff six,
the sharper version using only compressed output bits,
rather than the raw superset, used 150,104 candidates and
gave the same full rows. The goal is smaller candidate
sets, especially reduced memory at higher cutoffs; the
fresh-contact preprocessing has a cost, so these counts
do not imply an equal runtime reduction.

The full mean is now determined through degree ten. The new row is

$\overline B_{10}=-\frac{18118081618849637734891823277648667034334617771}{69720375229712477164533808935312303556800}.$

Its plane mean is $-4256429329/6350400$, as independently
computed in PR #11; the signed line correction is
$-26891890964120488982044032771701986334898299/103750558377548329113889596629929023150$.

The line histogram at degree ten has 5,001 nonzero entries.
Every exact order $2,3,\ldots,100$ is present in the line
part. In particular every order above ten is immune to
plane cancellation. Thus the full bounded coefficient has
least period

$P(C_{10})=\operatorname{lcm}(1,\ldots,100)
=69720375229712477164533808935312303556800.$

This extends the sharpness result to every computed degree
from five through ten. The degree-ten run considered
1,561 normals and 29,351 allowed slopes. Every lower row of
its full certificate agrees with the independently obtained
PR #13 certificate. No claim is made for degrees above ten.

The period conclusions concern $C_j$, the bounded term, not
the linear-coefficient oscillation $D_j$. The rank-two phase
histogram and exact residue tests are those of PR #13.
Frequencies of order greater than $j$ cannot cancel against
plane terms; the upper bound is $\operatorname{lcm}(1,\ldots,j^2)$.
For each computed row, the certificate records the exact
histogram and every nonzero cyclotomic remainder, computed
with integer and rational arithmetic.

## 4. Reproduction

The Python verifier is standalone and retains the broader
candidate generator as the default for independent tests.
Use the new flag to select the fresh-contact reduction:

~~~sh
python3 A178253-fresh-contact.py 9 --contacts --workers 6 --output j9.json
python3 A178253-fresh-contact.py 10 --contacts --workers 6 --output j10.json
~~~

The cutoff-ten result used the cached contact generator
with five workers; the cutoff-nine replay used the
uncached relation lookup with six workers. Both versions
generate the same mathematical superset; the cache changes
only repeated calculations of transverse primitive
directions. A further cutoff-six run of the committed
program verified all lower rows. The independent direct
replay tests 512 sampled degree-ten rays using actual
integer powers after the stabilization cutoff (124 have
first exponent ten). All agree with the slope-group
parities. Finally the independent checker uses
Ramanujan sums to recompute the nonzero root-order tests
without cyclotomic polynomial division. It also checks
the signed histogram sums and every full mean.

~~~sh
python3 A178253-fresh-contact-audit.py
python3 A178253-fresh-contact-check.py
~~~

The provided JSON is the complete cutoff-ten certificate;
all large periods are exact decimal strings. The degree-nine
replay can be compared against PR #13 by exact equality of
the parsed `rows` objects. The broader generator remains
available without `--contacts` for independent replays.

These are finite computer-assisted results under the
proved candidate theorem, not Lean-formalized results.
