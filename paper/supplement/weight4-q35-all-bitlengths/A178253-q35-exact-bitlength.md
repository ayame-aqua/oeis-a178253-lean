# Completing the exact-bit-length support theorem: first index 35

This is a targeted supplement to *The range and distribution of first odious powers at binary weight four*. It uses the rank-one catalogue and prefix-lock theorem of [PR #22](https://github.com/ayame-aqua/oeis-a178253-lean/tree/c2197dc308b3c24c9754eddcac331d5a45d2d753/paper/supplement/weight4-sharp-bounded-prefix) and the shell theorem of [PR #24](https://github.com/ayame-aqua/oeis-a178253-lean/pull/24), but the explicit existence certificate below can be checked independently without any rank-one catalogue or geometric enumeration.

Let S_j(N) count odd weight-four integers whose highest set bit is N and whose first odd-weight power is j.

**Theorem.** For every sufficiently large N, all 35 first indices 2 through 36 are realized by odd weight-four integers of binary length N+1. Uniformly over these lengths, S_j(N)=Theta(N) for 2<=j<=36, j not in {24,35}; S_24(N)=binom(N-1,2)-Theta(N); and S_35(N)=Theta(1).

The only missing support statement in PR #24 was j=35. In fact the explicit certificate in this supplement proves S_35(N)>=1 for every N>=86,979, a sufficient cutoff and not a claim of optimality.

## 1. Direct, independently replayable witness certificate

For every residue r modulo d=701 the attached table contains integers A,B,a0,b0 and a nonnegative integer T_r. Its candidate integer is
```
y(T) = 1 + 2^(a0+A T) + 2^(b0+B T) + 2^(r+701 T).
```
The slopes satisfy 0<A<B<701. At T=T_r the four bit positions are strictly increasing. Each row is verified directly as follows.

For every degree-35 composition (e0,e1,e2,e3), separate the exponent into slope s=A e1+B e2+701 e3 and residual t=a0 e1+b0 e2+r e3. Group compositions by exact slope. For each pair of consecutive distinct slopes s<s', require at T=T_r
```
(s'-s) T_r + min(t' : slope s') - max(t : slope s) >= 71.
```
This inequality remains true for every T>=T_r. A group contains a subcollection of the degree-35 multinomial coefficients, whose full sum is 4^35=2^70. Thus the largest bit position in the integer sum for a group lies at most 70 above its largest monomial position. The gap of at least 71 prevents carries across groups. Every degree m<=35 embeds in the degree-35 exponent set by padding the coordinate corresponding to bit position zero; the same separation bound applies since its coefficient sum is 4^m<=4^35. Within an equal-slope group, all monomial positions shift by s for each additional unit of T, without changing the group's binary digit sum. Hence the parities of all powers through degree 35 are constant over T>=T_r.

Independently of the slope-group classifier, the verifier computes the full ordinary integer powers at T=T_r using sparse multiplication by the four-bit base, then checks that the first 34 digit sums are even and the 35th is odd. This is an exact finite certificate for every row. Since the highest bit is r+701T, the union of the 701 residue witnesses covers every integer N above
```
N0 = 1 + max_{0<=r<701} [r + 701 (T_r-1)].
```
The attached explicit table yields N0=86,979 (binary length at least 86,980). Strict bit order persists because the slopes are strictly ordered. PR #24 proves the eventual bounded periodicity of S_35 and all the other shell growth statements; together with the positive lower bound this proves the theorem.

## 2. Exact denominator-701 enumeration and arithmetic consequence

The following targeted enumeration explains how the witnesses were discovered and verifies the entire signed phase row at this denominator. It is not required for the direct existence proof above.

At a primitive ordered slope w=(A,B,d) with d=701, there cannot be two independent perpendicular primitive normals of mass at most 24, since the mixed determinant inequality would force d<=24². To have first odd power 35, the generic odd parity at degree 24 must be suppressed; hence the ray has a unique early normal a with mass p(a)<=24 and an active offset |t|<=47. Let q0 be the first index of its single-normal model. From the prefix-lock theorem, an independent primitive perpendicular normal b with mass <=min(q0,35) and absolute offset <=2 min(q0,35) is necessary: otherwise all nearby compositions through the degree where the first-parity sequences differ belong to single-normal cosets, and separated clusters cannot carry across distinct cosets. The mixed determinant bound then implies p(a) min(q0,35)>=701. Exact rank-one classification of these eligible masses and offsets yields 46 sign-permutation orbits and 49 orbit-offset pairs; none has single-normal label 35. Other perpendicular normals have mass greater than 24 and generic first index 24.

Every independent pair has projected cross product an integer multiple of the primitive w. Its third coordinate has absolute value at most 24*35<2*701, so the multiplier is +1 or -1. Cramer's rule and a Bezout identity produce the unique integral canonical intercept (a0,b0,r) with 0<=r<701; deduplication within each w is essential. An exhaustive slope enumeration by orthogonal congruences, followed by the exact equal-slope grouped parity test through degree 35, gives 1,906 directions, 255,710 canonical candidates, and 4,910 rays of first index 35. The count at each residue is contained in the certificate: its minimum is one, its maximum fourteen. The separate Node replay using a larger offset halo gives the identical phase row. The independently computed direct witness check for all 701 Python-selected rows confirms the stated onset. Thus every residue is occupied. Since at j=35 the rank-one model does not contribute a non-generic degree-two plane term and the eligible early model has no label 35, at d=701 the signed histogram is simply the nonnegative count of actual eventual q=35 rays.

The phase array sum 4910 is not divisible by 701. Since 701 is prime, the array is nonconstant and its phase polynomial is not divisible by Phi_701. The bounded-coefficient primitive order 701 therefore occurs in C_35: at this order only denominator 701 is possible under the uniform bound on ray denominators of PR #22 (which is <1402), so no other phase or plane mode can cancel it. Also the contribution to the full mean linear coefficient Bbar_35 is 4910/701; no other denominator can contain the prime 701, and plane means contain only primes at most 24. Thus the reduced denominator of Bbar_35 has 701-adic valuation exactly one. These are exact prime-factor statements, not a computation of the full mean or the unrestricted minimum period.

## 3. Reproduction and status

All 701 direct ordinary integer power checks and gap checks were run before submission. The reference Python rank-one classifier and slope geometry module are copied unchanged from PR #22. The new verifier independently regenerates the necessary anchor catalogue, enumerates orthogonal normals by congruences, computes ordinary integer grouped parity and reconstructs one explicit witness per residue. The separate Node implementation enumerates via cross products and can extend the halo by two to replay the full phase array. The direct verifier needs only the witness CSV: it checks all 701 gap certificates and ordinary powers at their first certified points, without any ray search.

```sh
# Sufficient by itself for the all-residue existence statement:
python3 check-witnesses.py --workers 4
# Full independent enumeration of denominator 701:
python3 verify-q35.py --workers 6
# Independent cross-product enumeration with wider halo:
HALO_EXTRA=2 node verify-q35.cjs catalog-selected.json 701 761 769 > node-wide.json
```

The explicit witness proof is elementary and the 701 finite checks are exact computer-assisted certificates. The full signed row and residue counts are also computer-assisted, not Lean formalizations. No original manuscript, existing Lean theorem, high-weight direction, or broad mean sweep is changed.
