# Exact mean linear coefficient at first exponent twelve

This supplement extends the selected-denominator period certificate to all
primitive ray denominators. It uses the rank-one reduction in the paper and
the rank-two signed-ray correction proved in the accompanying research notes.
The enumeration and arithmetic below constitute an exact computer-assisted
proof, not a new Lean formalization.

**Theorem.** For the eventual weight-four distribution at first exponent 12,
the average of the periodic linear coefficient is

\[
\overline B_{12}=
-\frac{515730937376878107018813378533716058768067300222338795781359562301}
{757107286785298769103698024752735468336894899781952741604000}.
\]

Every order 2 through 144 occurs in the line-phase correction. In particular,
the least period of the bounded coefficient is
\(\operatorname{lcm}(1,\ldots,144)\), as already shown by the selected
high-order certificate.

**Proof.** Let \(h_{12}(d,r)\) be the signed phase histogram of primitive
rank-two rays with largest slope coordinate \(d\) and largest intercept
coordinate \(r\), normalized by \(0\le r<d\). For each such ray its signed
contribution to the eventual count is an integer multiple of
\(\lfloor(N-r)/d\rfloor\), up to an additive constant. Consequently
\[
\overline B_{12}=\overline B^{\rm plane}_{12}
                 +\sum_{d=1}^{144}\frac{\sum_{r=0}^{d-1}h_{12}(d,r)}d.
\]
The bound \(d\le 12^2\) follows from the projected normal determinant
bound. The terminal-active-anchor theorem and direct orthogonal-normal
congruence ensure that the slope-first enumeration contains every
ray with nonzero correction. No lattice point of a full common period is
enumerated.

For the complete enumeration the denominator sets partition
\(\{1,\ldots,144\}\). There are 83,885 sorted primitive directions and
180,286,083 candidate rays after slope-local intercept deduplication.
The largest live intercept set has 41,541 elements, and the complete
signed histogram contains 10,316 nonzero entries. The rank-one mean and
the exact line mean are, respectively,
\[
\overline B^{\rm plane}_{12}=-\frac{1221603863}{1270080},
\qquad
\overline B^{\rm line}_{12}=-
\frac{12716116720894474156474021530547675827404076260606689233907736067}
{18694007081118488126017235179079888107083824685974141768000}.
\]
Adding these fractions gives the stated result. The sum was also checked
by scaling every ray denominator to the integer common denominator
\(\operatorname{lcm}(1,\ldots,144)\).

For each \(2\le e\le144\), reduce
\[
\sum_{e\mid d}\frac1d\sum_{r=0}^{d-1}h_{12}(d,r)X^{r\bmod e}
\quad\bmod \Phi_e(X).
\]
All 143 remainders are nonzero. An independent integer Ramanujan norm
test agrees at every order. All 34 selected high rows (3,944 entries),
the seven unrestricted halo-26 rows (833 entries), and an additional
four-denominator Python replay (373 entries), as well as a low-band
Python replay of denominators 1 and 15 (801,759 candidates, 16 nonzero
entries), agree exactly with their
restrictions in the full histogram. These comparisons include both
independent enumeration and exact rational arithmetic. The plane terms
have orders at most 12, and therefore cannot cancel the higher orders.
Their least common multiple already equals the upper period bound. QED.

## Additional exact compression and checkpointing

Consider a slope group with collinear differences among its composition
vectors. Write those differences as distinct integer multiples
\(k_i u\) of a primitive projected normal \(u\), and put
\(t=u\cdot X_0\). The group's parity correction is
\[
\operatorname{poppar}\left(\sum_i c_i2^{k_it-\min_j k_jt}\right)
-\sum_i\operatorname{poppar}(c_i)\pmod2.
\]
It depends only on \(t\). If \(|t|>2J\), the distinct integer multiples
separate adjacent shift positions by more than \(2J\). Since the
total coefficient mass of a degree at most \(J\) is at most \(4^J\),
the coefficient bit blocks are disjoint and the parity correction
vanishes. Thus every collinear group, including groups of three or
more terms, can be accumulated in the same short primitive-normal
table. Noncollinear groups are evaluated exactly by shift-add.
This generalizes the earlier pair-only compression without changing
which slope/intercept pairs are enumerated.

The batch implementation classifies the relevant normals once per
denominator batch and writes each completed denominator atomically.
It produces the same results as the earlier per-denominator code;
the low-denominator test at \(d=1\) and the high tests at 125 and 127
agree exactly.

## Reproducibility

All arithmetic in the parity calculations is exact integer arithmetic.
The counts and lattice coordinates in the Node program use safe integer
ranges; coefficient blocks use BigInt. The check uses Python integers
and fractions. The certificate stores the full histogram, the exact
harmonic remainders and a disjoint denominator partition.

From this directory:

```sh
# Verify the stored complete certificate, including independent audit rows.
python3 A178253-degree12-full-check.py

# Re-enumerate all 144 denominators, with resumable atomic checkpoints.
# Requires Node.js 18+; the number of workers is configurable.
python3 A178253-degree12-full-check.py --reproduce reproduced12 --workers 8

# An independent Python-only solver can reproduce the histogram.
python3 A178253-slope-stream.py 12 --workers 8 --output full-python12.json
```

The first command is short; the full replay is substantially more
expensive. The reference Python and optimized Node implementations
remain independent paths for reproducing the signed histogram. No
manuscript or existing Lean theorem is modified by this supplement.
