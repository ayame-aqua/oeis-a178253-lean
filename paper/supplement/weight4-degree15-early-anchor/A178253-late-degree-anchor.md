# Early-anchor reduction beyond the generic exponent 24

The complete mean formula for the weight-four distribution uses the
single-relation model and the signed rank-two correction. The earlier
terminal-active filter applies for cutoffs below 24. This note gives an
exact geometric replacement for the later first exponents. It is an
ordinary mathematical reduction, not a numerical classification of later
means, and it does not assert a stronger uniform bound than the paper's
established bound for the bounded coefficients.

Write \(G_m\) for the generic degree parity (the parity of the sum of
binary weights of the multinomial coefficients). Its first odd index is
24. For an integer cutoff \(J\), let \(g_J=\mathbf1_{J=24}\) and
\(I_J(q)=\mathbf1_{q=J}\). As before, a near relation is a primitive
projected normal of mass at most \(J\), with offset in a safe halo
\([-2J,2J]\); the duplicate-position planes are omitted. On an eventual
ray all its containing relations are perpendicular to its primitive
slope. For each containing normal let \(q_a\) denote the single-normal
model's first index. The signed correction at the target row is
\[
\Delta_J=I_J(q_{\rm ray})-g_J-
\sum_a(I_J(q_a)-g_J).
\]
This reduces to the earlier signed correction when \(J<24\). For
\(J>24\) only single-plane models with first index \(J\) are subtracted.
A normal of mass greater than 24 cannot affect degree 24, and has
single-normal first index 24.

**Proposition (early anchor).** For \(J>24\), every nonzero
\(\Delta_J\) occurs on a ray contained in two independent near
relations, one of which has mass at most 24 and has a raw coefficient
bit overlap at degree 24. In particular the largest coordinate of
its primitive slope satisfies \(d\le24J\).

*Proof.* A nonzero correction at this row implies that either the
actual ray or at least one single-normal model has first index \(J\).
In either case its parity at degree 24 is zero, whereas the generic
parity is one. If the initial multinomial coefficient blocks were
pairwise bit-disjoint, their sum could not change the generic parity.
Thus some pair of initial coefficient bits overlaps at degree 24.
Their two distinct composition indices have difference of coordinate
sum zero and positive mass at most 24. After division by the gcd,
its primitive normal has mass at most 24 and the overlap implies a
bounded integer offset. On an eventual ray the difference has equal
slope, so its primitive normal is perpendicular to the ray.

A ray with only this one near normal has the single-normal model
through every inspected degree: different cosets cannot have
initial starts within \(2J\) of one another, since their composition
difference would produce a second near normal. Coefficient mass is
at most \(4^J\), hence such separated starts cannot transfer a binary
carry between cosets. With no second normal the correction is zero.
Every correcting ray therefore contains a second independent near
normal of mass at most \(J\). Apply the mixed projected determinant
bound to this pair to obtain \(d\le24J\). QED.

At the special row \(J=24\) the generic baseline cannot be omitted:
use the displayed definition of \(\Delta_{24}\). A correcting ray
has a raw overlap in *some* degree at most 24, since otherwise the
actual and every single-plane first index remain 24. The analogous
pair argument gives the usual cutoff-specific determinant bound.
When \(J>24\) and \(G_J=0\), a first index \(J\) also requires a
raw overlap at degree \(J\). This can be used as an extra necessary
test, but the two overlaps need not have independent normals.

## Collinear masks with a nonzero generic sequence

The triangle criterion for collinear equal-slope groups is independent
of the generic parity. For arbitrary cutoff, use the generic mask
\(G=(G_1,\ldots,G_J)\) and a defect mask
\(M_a=(p_{a,1},\ldots,p_{a,J})\oplus G\).
On a certified collinear slope the exact mask is
\[
P_{\rm ray}=G\oplus\bigoplus_a M_a.
\]
A correcting ray must have at least two nonzero defect masks:
with none or only one, the actual distribution indicator equals
the rank-one correction. For \(J>24\), at least one defect must
have bit 24 set. Otherwise every single-plane model and the actual
ray has odd degree-24 parity, and none can have first index \(J>24\).
Consequently the later-degree generator can use pairs of nonzero
defect masks, at least one with bit 24 set, on certified slopes.
On other slopes use the early raw-overlap anchor and the general
exact ray evaluator. In either case, the line contribution to the
mean is still \(\sum_{d,r}h_J(d,r)/d\), with the baseline-aware
signed histogram.

This proves a finite method for later mean rows with an early
anchor of mass at most 24 rather than requiring terminal-only
contacts. It does not compute any later mean, or modify the
previously established global period bounds.

The independent exact Python script in this directory checks the
generic parities through degree 36 via multinomial coefficients.
