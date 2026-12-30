# Uniform exact-bit-length distribution at binary weight four

A research corollary to *The range and distribution of first odious powers at binary weight four*. The notation and asymptotic formula are those of the paper. The calculation uses only the already certified quadratic coefficients and linear oscillations from [PR #11](https://github.com/ayame-aqua/oeis-a178253-lean/pull/11), as consolidated in [PR #21, commit 37f504e](https://github.com/ayame-aqua/oeis-a178253-lean/tree/37f504e002f80c59845b8883704f333820fd8539/paper/supplement/weight4-degree17-consolidated). No new search for affine rays or bases is required.

Let S_j(N)=F_j(N)-F_j(N-1), the number of odd four-bit-weight bases with highest set bit exactly N (and hence binary length N+1). Write B_j(N)=mean(B_j)+D_j(N), where D_j has mean zero.

**Theorem (exact-length shells).** For each fixed j and sufficiently large N,
```
S_j(N) = 1_{j=24} binom(N-1,2) + N E_j(N) + O(1),
E_j(N) = 2 A_j + D_j(N) - D_j(N-1).
```
For j=2,...,36, E_j has the same least period as D_j and satisfies E_j(-N)=E_j(N). Its exact minima and maxima by residue, with attaining residues and their multiplicities, are in `shell-slopes.csv`.

For every j in {2,...,36} except 24 and 35, the exact minimum of E_j is strictly positive. Consequently all these 33 indices occur with multiplicity Theta(N) at *every* sufficiently large exact binary length N+1, not just on average over lengths. In fact the smallest slope among these rows and all residue classes is 313/209 (j=36, N odd). The j=24 shell has a deficiency of order Theta(N) relative to the total binomial shell size, uniformly over lengths. The j=35 count is eventually bounded and periodic. The same bounded-periodic conclusion holds for each fixed j>=37 under the stated rank-one decomposition, since its quadratic coefficient is zero and its linear coefficient constant. These latter statements do not identify the support or unrestricted minimum period of the bounded shell counts.

## Analytic reduction

Use the eventual expansion
```
F_j(N) = 1_{j=24} binom(N,3) + A_j N² + B_j(N) N + C_j(N).
```
Taking the backward difference gives a cubic-term difference binom(N-1,2), a quadratic-term difference 2A_j N-A_j, and
```
N B_j(N) - (N-1) B_j(N-1)
  = N [D_j(N)-D_j(N-1)] + B_j(N-1).
```
The remaining expression -A_j+B_j(N-1)+C_j(N)-C_j(N-1) is bounded and eventually periodic. In particular no missing full mean for j>=18 and no knowledge of the true minimum period of its bounded coefficient enters the leading shell slope.

The backward difference operator multiplies each Fourier mode of D_j at a nontrivial root of unity by 1-z^(-1), which is nonzero. Thus all and only the nontrivial exact Fourier orders of D_j survive, and adjoining the constant 2A_j does not change the least period. The previously proved reflection D_j(-1-N)=-D_j(N) implies E_j(-N)=E_j(N). Taking finite differences likewise preserves the order-wise cancellation, so sum_{j=2}^{36} E_j=0 (the constant sum is zero by the quadratic-coefficient identity). The row j>=37 has no quadratic term because the non-generic rank-one contributions are confined to indices at most 36 and line corrections have degree at most one. The hypotheses give D_j=0 for j=35 and j>=37, and A_35=0 from the archive. The remaining expression in these rows is periodic.

For any of the 33 positive-slope rows, let m_j and M_j be its minimum and maximum. If m_j>0, the bounded remainder gives S_j(N) between m_j N-O(1) and M_j N+O(1) for every sufficiently large N. Since E_24 has strictly negative maximum, the same reasoning applies to binom(N-1,2)-S_24(N). No explicit uniform numerical threshold is claimed.

One further distributional interpretation follows. Conditional on exact binary length and binary weight four, a uniformly selected odd base has
```
Pr(q=j | length=N+1, weight=4, odd)
    = 1_{j=24} + 2 E_j(N)/N + O(N^(-2)).
```
Among bases in that shell whose first index is not 24, the conditional proportion with a specified first index j≠24 is E_j(N)/(-E_24(N))+O(1/N), interpreting E_j=0 for the bounded-shell rows. The denominator is bounded away from zero. Thus the leading population of the exceptional bases itself has a completely specified periodic profile from the archived quadratic coefficients and modes.

## Exact finite extrema by Chinese remaindering

The archived rational modes write D_j as a sum of functions, one for each nonzero exact Fourier order e dividing its least period P_j. Each function depends only on N modulo e. Reconstruct its omitted half by the reflection law, then take its backward difference in that small cyclic group.

Construct a graph on the prime divisors of P_j: join two primes if they divide a common active order e. For a connected component T, let L_T be the lcm of the active orders whose prime factors lie in T. These L_T are pairwise coprime and their product is P_j. Assign each active order to the unique component containing its prime factors and define the partial sum of its difference modes as a function of N mod L_T. The Chinese remainder theorem gives a bijection from residues modulo P_j to the product of the residues modulo each L_T. Therefore the exact minimum (respectively maximum) of the sum is the sum of the component minima (maxima), plus 2 A_j. The count of attaining residues is the product of local counts, and the CRT combines local witnesses to a global attaining residue. The constant case uses the empty sum.

Choose one common positive integer scale for the rational coefficients in each row; every comparison is then an exact integer comparison. No global-period traversal is necessary. The largest component period among all 35 rows is 55,440, even though the joint least period of the linear modes is 5,354,228,880.

The Python program independently computes the component graph and exact extrema, checks each mode is primitive by proper-divisor residue sums, verifies the reflection and cancellation, checks every saved witness directly, and brute cross-checks the small periods for j=2,...,12. A separate Node implementation uses a different graph construction and CRT combination. Both agree on all 35 extrema and minima multiplicities. In particular E_2 ranges from 9/2 to 11/2, E_3 from 8/3 to 14/3, and E_36 takes the values 313/209 on odd and 351/209 on even N. This certifies the signs in the theorem.

The analytic implication from the eventual expansion and mode identities is an ordinary proof. The finite positivity and extrema table is an exact computer-assisted result conditional on the previously certified source tables; it is not a new Lean formalization.

## Reproduction

These two source CSV files are exact copies of the pinned PR #21 certificate inputs. The supplied `shell-slopes.csv` is the independently generated Python output. Run in this directory:

```sh
python3 verify-shell-slopes.py
# Regenerate the entire table, including attaining residue counts:
python3 verify-shell-slopes.py --output regenerated.csv
# Separate BigInt implementation:
node shell-slopes.cjs A178253-weight4-distribution-summary.csv A178253-weight4-D-modes.csv
```

The separate Node output may choose a different residue attaining the same extremum; each such witness was checked against the source formula. No original paper or existing Lean theorem is modified.
