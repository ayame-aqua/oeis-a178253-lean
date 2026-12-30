# Sharp individual prefix-lcm cutoffs for the bounded coefficients

This research supplement to *The range and distribution of first odious powers at binary weight four* builds on the rank-one reduction of the paper, the exact low-degree periods in [PR #21](https://github.com/ayame-aqua/oeis-a178253-lean/pull/21) (commit `37f504e002f80c59845b8883704f333820fd8539`), and the rank-two prefix-lock theorem and verified denominator envelope of [PR #22](https://github.com/ayame-aqua/oeis-a178253-lean/pull/22) (commit `c2197dc308b3c24c9754eddcac331d5a45d2d753`). The following is an exact computer-assisted theorem, not a Lean formalization.

**Theorem.** Write L(M)=lcm(1,...,M), and let K_j be the least positive M for which L(M) is a period of the eventual bounded coefficient C_j. For j=2,...,36 respectively, the exact values of K_j are

    2, 9, 13, 25, 32, 49, 64, 81, 97, 121, 139, 169, 193, 223, 256, 289,
    317, 361, 397, 439, 479, 529, 571, 599, 619, 647, 661, 691, 719, 743,
    761, 761, 761, 769, 787.

The smallest prefix-lcm cutoff is not in general the unrestricted least period; for j>=18 this theorem does not assert that the latter is L(K_j).

## Proof

For j<=17, compute K_j from the actual least periods established in PR #21 (in particular, L(13)=360360, so K_4=13). For 18<=j<=24, the determinant bound d<=j² for primitive rank-two ray directions gives L(j²) as a period. For 25<=j<=36 use the exact safe denominator envelope of PR #22. Taking least common multiples of the possible denominators gives exactly the upper bounds L(K_j) in the table. Bounded plane terms have orders at most j for j<=24 and at most 24 otherwise.

For each listed e=K_j, j>=18, e is a prime power and exceeds half the maximum possible ray denominator in that row. Consequently only d=e can contribute a bounded mode of exact order e. No plane contributes such a mode. Write h_j(e,r) for the sum of the integer signed corrections over all canonical rays with direction denominator e and intercept residue r (0<=r<e). Each ray contributes a floor count with increment at residue r. After subtracting its constant mean increment, the backward difference of its bounded term is h_j(e,r) times the indicator of that residue minus its mean. At a primitive e-th root the backward-difference multiplier is nonzero; thus the mode is present precisely when H(X)=sum_r h_j(e,r) X^r is nonzero modulo the cyclotomic polynomial Phi_e. If e=p^a and s=e/p, then Phi_e(X)=1+X^s+...+X^((p-1)s). The remainder coefficient at exponent b<e-s is

    h_j(e,b) - h_j(e,e-s+(b mod s)).

A nonzero remainder implies e divides the least period, and no smaller prefix L(M) contains that prime power. This proves sharpness given the signed phase witnesses below.

### Early top band: 18<=j<=24

Here e>j(j-1). Independent primitive perpendicular normals have masses whose product is at least e; therefore on a contributing slope every perpendicular normal of mass at most j has mass exactly j. Chamber walls are impossible, since a wall gives an additional perpendicular normal of mass 1. For two distinct degree-j compositions at the same slope, their difference is primitive up to a positive integer factor and has mass at least j, hence exactly j, with factor one. Their coordinatewise supports are disjoint and the compositions equal the positive and negative parts of the unique primitive normal. Three pairwise disjoint nonempty supports on four labels force two of them to be singletons. The difference between those two compositions would have primitive mass one, a contradiction. Thus all nonsingleton slope groups at degree j contain precisely two terms and each is described by one mass-j normal.

For each normal, compute the parity defect from the two multinomial coefficients at every offset in [-2j,2j]. All earlier parities are generic since no normal of smaller mass exists. Let k denote the number of nonzero defects at a canonical intercept. For j<24 the generic parity at degree j is even, and the signed correction is (k mod 2)-k. In row 24 the generic parity is odd, and the sign reverses to k-(k mod 2). Both formulas vanish for k<2. Enumerate all intersecting pairs of nonzero defect offsets, and deduplicate canonical intercepts within each ordered slope. This exhausts the signed histogram. The halo 2j is safe since the total of all degree-j multinomial coefficients is 4^j; two clusters whose exponent ranges are separated by more than 2j cannot carry into one another.

### Late top band: 25<=j<=31

Here e>23j and e>24(j-1), with e>576. The early-anchor and prefix-lock theorem requires a unique perpendicular early normal a of mass at most 24, and a second independent normal of mass at most j. The determinant inequalities force p(a)=24 and every independent perpendicular normal of mass at most j to have mass exactly j. Thus a potentially correcting point has single-normal first index q_a>=j. Up to degree j-1, the actual slope model agrees with the early normal and has even parity. Every other plane is generic. At degree j, compute the actual parity P_j by exact grouping of the degree-j composition coefficients according to their dot product with the primitive slope. The signed correction in row j is exactly P_j-1_{q_a=j}.

Enumerate all eligible anchor offsets using the exact rank-one classifier from PR #11 and all mass-j independent perpendicular normals. If all exponent differences between distinct early-normal cosets in degree j exceeded 2j in absolute value, grouping sorted exponent positions into clusters with consecutive gaps at most 2j would produce clusters contained in individual cosets. No carry from a cluster can reach the next cluster: after factoring out its largest exponent, the sum of coefficients is at most 4^j. The separated clusters therefore give the same parity in the single-normal model and the actual slope. A nonzero correction requires a pair of degree-j compositions from distinct early-normal cosets with absolute exponent difference at most 2j. Dividing their difference by its content gives an independent primitive normal with offset at most 2j. Hence the search with second offset in [-2j,2j] is exhaustive.

The cross product of an independent pair in either top band is an integer multiple of the primitive ordered ray w=(A,B,e); its third coordinate is bounded by the relevant mass product (<2e). The multiple is therefore +1 or -1. Cramer's rule and a Bezout identity for (A,B,e) give the unique integral intercept with third coordinate in [0,e-1]; deduplication avoids counting the same ray twice. All retained slopes lie in the strict ordered chamber, so each ray corresponds to a valid ordered triple for sufficiently large ray parameter. Finite initial exclusions affect only the constant term, not periodic modes.

For j=32,...,36, use the full audited signed rows at denominators 761,769,787 from PR #22's pinned `high-audit.json` certificate. These rows are only extracted, not newly enumerated in the present supplement.

### Exact remainder certificates

| j | e | b | remainder coefficient |
|---:|---:|---:|---:|
|18|317|0|54|
|19|361|0|84|
|20|397|0|-24|
|21|439|0|48|
|22|479|0|166|
|23|529|0|-4|
|24|571|0|-118|
|25|599|0|2|
|26|619|0|-8|
|27|647|0|-3|
|28|661|0|20|
|29|691|0|-12|
|30|719|2|-6|
|31|743|91|1|
|32|761|14|-1|
|33|761|14|1|
|34|761|6|-3|
|35|769|3|3|
|36|787|0|4|

Each nonzero coefficient is derived from the full signed phase row, not supplied to the calculation as an input. This finishes the exact finite part of the proof.

## Mean denominators do not detect all phase modes

At j=24, C_24 has a primitive order-571 component, but the reduced denominator of the full mean linear coefficient (mean B_24) is not divisible by 571. The total signed correction at the only possible denominator divisible by 571 is 61668=108*571, and its contribution to the mean is the integer 108. All other ray denominators are coprime to 571; the plane mean involves only weights at most 24 and factorial denominators at most 3!, so cannot contribute this prime. Thus an actual bounded oscillation can survive even when its prime is absent from the full mean's denominator.

Similarly C_19 contains primitive order 361, but the signed row sum -209152 is divisible by 19, so the ray mean has 19-adic denominator valuation at most one. For the plane mean in row 19, the slice-leading formula and repeated-coordinate exclusion use primitive normals of positive mass at most 19. At most one nonzero absolute coordinate of such a normal can be divisible by 19 (two would require the nonprimitive vector (19,-19,0,0) up to permutation). The factorial denominators do not involve 19. Thus the full mean's reduced denominator cannot be divisible by 19². Neither statement requires the full mean to be computed.

## Reproduction

The standard-library Python verifier independently enumerates every complete phase row for 18–31, using the orthogonal congruence method and exact integer multinomial arithmetic. It also independently derives all upper prefix cutoffs from the supplied exact previous periods and audited high-denominator envelope. The copied rank-one and slope-stream modules are unmodified reference code from PR #22. The Node scripts use independent enumeration of early terminal defects and late rank-one anchors with cross products; their results (including the larger halo 2j+2 for late rows) agree exactly with all fourteen Python phase rows. For the last five rows, `phase-witnesses.json` includes the complete phase arrays extracted from PR #22's pinned audit. Use the cited PR #22 replication instructions to regenerate the underlying geometry and late arrays.

```sh
python3 verify.py --workers 6
# Only check the previously generated exact phase certificate and prefix bounds:
python3 verify.py --certificate-only
# Independent Node enumeration (optional):
node early.cjs > early-replay.json
node late.cjs 2 > late-replay.json
python3 - <<'PY'
import json
h=json.load(open('phase-witnesses.json'))
for row in json.load(open('early-replay.json')):
    assert h[str(row['j'])]==row['hist'][str(row['d'])]
for row in json.load(open('late-replay.json')):
    assert h[str(row['j'])]==row['phase']
PY
```

All arithmetic affecting the certificate is exact integer arithmetic. The Python and larger-halo Node replays were executed before submission. No full mean sweep, global period traversal, manuscript modification, or existing Lean-theorem modification is needed. The exact minimal C_j periods for j>=18 and the full mean linear coefficients for j>=18 remain uncomputed.

