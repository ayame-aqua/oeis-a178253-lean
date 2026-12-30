# Slope-first enumeration of the rank-two correction at weight four

This supplement concerns the eventual asymptotic expansion in
*The range and distribution of first odious powers at binary weight four*.
It uses the paper's rank-one reduction and the signed rank-two ray correction.
The proofs below are ordinary mathematical arguments. The numerical
classification is an exact finite computer-assisted result, not a Lean theorem.

## Direct enumeration of the orthogonal normals

Fix an integer cutoff \(2\le J<24\), and write a point of the ordered
three-dimensional chamber as \((a,b,c)\). Normalize a nonzero
four-coordinate normal of coordinate sum zero by projecting to
\(u=(x,y,z)\), the omitted first coordinate being \(-x-y-z\). Choose the
sign so the first nonzero projected coordinate is positive, and divide
by the gcd. Its mass is
\[
p(u)=\max(0,x)+\max(0,y)+\max(0,z)+\max(0,-x-y-z).
\]
Only normals with \(p(u)\le J\) occur in differences of composition
vectors of degrees at most \(J\). The halo \(H=2J\) suffices: the entire
coefficient mass of the degree-\(m\) expansion is \(4^m\), so gaps larger
than \(2m\) between initial powers of two separate the carry blocks.
Consequently a rank-two correction ray is on two independent near
relation planes \(u\cdot X=s,v\cdot X=t\), with \(|s|,|t|\le H\).
The duplicate-bit planes of mass one and offset zero are omitted.

**Lemma (slope-first normal enumeration).** Let
\(w=(A,B,d)\) be primitive with \(0\le A\le B\le d\) and \(d>0\).
Put \(g=\gcd(B,d)\), \(M=d/g\).
Every sign-normalized primitive normal of mass at most \(J\)
orthogonal to \(w\) is obtained by the following enumeration:
\[
x=gi,\quad 0\le i\le\lfloor J/g\rfloor,\qquad
y\equiv -i A(B/g)^{-1}\pmod M,
\qquad z=-(Ax+By)/d.
\]
For \(i=0\) take \(0\le y\le J\); otherwise take
\(-J\le y\le J-x\). Drop \((x,y)=(0,0)\) and retain precisely the
primitive triples of mass at most \(J\). The congruence modulo one is
vacuous.

*Proof.* Primitivity of \(w\) yields \(\gcd(A,g)=1\).
Reducing \(Ax+By=0\pmod d\) modulo \(g\) therefore gives \(g\mid x\).
Division by \(g\) gives the stated invertible congruence, which is
equivalent to integrality of \(z\). The normalization and the mass
bound imply \(x\ge0\), and if \(x=0\) then \(y>0\) (since \(d>0\)).
Also \(|y|\le J\) and, if \(y>0\), \(x+y\le J\).
These are exactly the stated search bounds. Testing primitivity and
mass removes all remaining inadmissible triples. Conversely every
retained triple meets all the defining conditions. QED.

Two distinct normalized primitive orthogonal normals are independent.
A rank-two slope thus passes the test if and only if the normal list
has size at least two. By the mixed hexagon determinant bound
\(d\le p(u)p(v)\le J^2\), we need only enumerate primitive slopes in
the finite range \(1\le d\le J^2\). This is not enumeration of all
normal pairs followed by storage of the resulting global ray set.

## A terminal-active anchor suffices

Call an offset of a normal *terminal-active* if at degree \(J\) two
distinct multinomial contributions within one coset of that normal
share an initial binary bit. It is computed by exact coefficient
bit positions: for composition vectors \(e,f\) in one coset, write
\(f-e=\ell u\) in projected coordinates. If bit positions \(r,s\)
occur in their respective multinomial coefficients, an overlap
requires \(\ell t=r-s\). No carry simulation is needed to identify
these necessary anchor offsets.

**Lemma (terminal-anchor filter).** For \(J<24\), a nonzero correction
to the single-plane count of first exponent \(J\) on a rank-two ray
requires at least one containing terminal-active relation. It is
therefore sufficient to solve all pairs of containing near-plane
equations for which at least one offset is terminal-active.

*Proof.* The generic parity at degree \(J<24\) is even. If the true
first exponent on the ray is \(J\), at least one pair of initial
bits in its degree-\(J\) expansion must overlap; otherwise no carries
are possible and the generic parity is unchanged. Along the tail
such an overlap has equal slope, so its projected primitive normal
is orthogonal to \(w\), has mass at most \(J\), and its offset is
terminal-active. If instead a subtracted single-plane model first
has exponent \(J\), the same disjoint-bits argument applied in its
cosets gives a terminal-active offset for that normal. A nonzero
signed correction must be of one or both types. On a rank-two ray
there is at least one independent containing near-plane normal, so
the asserted pair is enumerated. QED.

This is a broader filter than a fresh-contact test: it does not claim
that every candidate ray needs correction. Candidates are
de-duplicated and evaluated exactly. Importantly, the filter is
specific to the terminal row, not all rows at lower exponents.

## Canonical integer intercepts

For each orthogonal normal pair \(u=(x,y,z),v=(x',y',z')\), order them
so \(D=xy'-yx'>0\). Then \(u\times v=G w\), where \(G=D/d\)
is positive integral. For offsets \(s,t\) put
\(L=sy'-ty\), \(K=xt-x's\). A point on the line must satisfy
\[
Da=L+GA c,\qquad Db=K+GB c.
\]
Choose integers \(\alpha,\beta,\gamma\) with
\(\alpha A+\beta B+\gamma d=1\). If the point is integral,
\[
Gc\equiv -\alpha L-\beta K\pmod D.
\]
Thus there is at most one possible residue \(r=c\bmod d\)
in \(0\le r<d\). If \(G\) does not divide the right-hand side there
are no integer points; otherwise use this unique residue and test
the two original divisibilities. The accepted point
\(X_0=(a_0,b_0,r)\) is the unique normalized intercept on the line.
It is retained only if the eventual strict chamber conditions hold:
when \(A=0\), require \(a_0>0\); when \(A=B\), require
\(b_0>a_0\); and when \(B=d\), require \(r>b_0\).
These are precisely the equal-slope cases; strict slope differences
ensure the remaining inequalities on sufficiently long tails.

## Streaming the signed correction

For each qualifying slope retain only the set of normalized
intercepts for that slope. For each intercept calculate the actual
first exponent on the ray by grouping the multinomial compositions
by their slope and adding their shifted coefficients as exact
integers. Subtract the number of containing single-plane models
with first exponent \(J\), regardless of which pair generated the
intercept. This ensures a ray with many containing hyperplanes
is corrected exactly once. The phase histogram is
\[
h_J(d,r)=\sum_{w_c=d,\ (X_0)_c=r}
\left(\mathbf 1_{q_{\rm ray}=J}-
\sum_{H\supset\mathrm{ray}}\mathbf 1_{m(H)=J}\right).
\]
A finite initial segment of a ray may affect the additive constant
but not its linear or periodic tail. A ray count eventually has the
form \(\lfloor(N-r)/d\rfloor+\mathrm{constant}\). Consequently
\[
\overline B_J=\overline B_J^{\rm plane}
   +\sum_{d,r}\frac{h_J(d,r)}d.
\]
For every order \(e>1\), the nonconstant bounded line term has an
order-\(e\) component if and only if
\[
\sum_{e\mid d}\frac1d\sum_{r=0}^{d-1}h_J(d,r)X^{r\bmod e}
\not\equiv0\pmod{\Phi_e(X)}.
\]
This follows by taking the backward difference of the floor count:
its difference is the residue indicator, and backward difference
is invertible on each nontrivial Fourier order. Plane terms have
orders at most \(J\), so the lcm of the nonzero line orders above
\(J\) is a lower bound for the least period of \(C_J\), while the
lcm of all nonzero line orders and \(1,\ldots,J\) is an upper bound.
When these coincide, the minimal period is determined without
traversing any full period. This argument concerns the bounded
coefficient \(C_J\), not the linear oscillation \(D_J\).

The algorithm keeps only one intercept set per worker; the Python
implementation also bounds the queue of pending slopes. Global
storage consists of the normal models, coefficient tables and
phase histogram, rather than all candidate rays.

## Degree-twelve independent high-band check

At \(J=12\), enumeration gives 83,885 primitive rank-two directions.
Seven denominator rows are independently reproduced by the terminal-anchor
stream in Python and Node, and by an unrestricted plane-pair audit at
halo 26. The terminal-anchor stream visits 1,257,378 distinct candidates
in 1,660 slopes for these rows, with at most 1,179 intercepts live per
slope. All 833 nonzero signed histogram entries coincide across the
three calculations. The unrestricted check involves 4,662,940 candidates.

For each of the selected orders the denominator exceeds 72, so it is
the only possible multiple up to 144. The nonzero remainder of its
signed phase polynomial modulo its cyclotomic polynomial certifies
that order even without the remaining rows. In particular the six
new maximal prime powers 125, 127, 128, 131, 137, 139 (relative to
\(\operatorname{lcm}(1,\ldots,121)\)) divide the minimal period of
\(C_{12}\); order 144 also occurs. This partial result alone does
not establish the full minimal period.

The mean denominator has exact valuations 3 at 5 and 1 at
127, 131, 137 and 139: the only possible line denominator divisible
by each designated maximal prime power is that power itself, and its
signed row sum is nonzero modulo the underlying prime. The plane mean
is \(-1221603863/1270080\), which has smaller valuations.

The degree-four Python and Node full phase histograms coincide, and
the reconstructed mean is \(-714501/2002\), as found independently
by the earlier ray-based enumeration. A direct shift-add audit of 512
degree-twelve rays checks the tail parity model against the actual
integer powers, with 79 samples whose first exponent is 12.

### Reproduction

All programs require only the Python standard library or Node 18+.

```sh
python3 A178253-slope-stream.py 12 --workers 4 \
  --denominators 125,127,128,131,137,139,144 --output high.json
python3 A178253-slope-stream-high-check.py
node A178253-slope-stream-high-audit.cjs 2 > unrestricted.json
python3 A178253-slope-stream-audit.py
```

For the full calculation, omit the denominator restriction from the
Python command. An alternative Node implementation allows independent
disjoint denominator shards; the exact merge script checks that the
shards partition the entire interval \([1,J^2]\), reconstructs the
mean, and cross-checks all cyclotomic tests using integer Ramanujan sums.

