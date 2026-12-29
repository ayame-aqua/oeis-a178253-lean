# First odd-weight exponent three: a mod-four rarity split

Research supplement: ordinary mathematical argument with a small exact
finite coefficient check. It is not a Lean theorem, a global upper
bound, or a claim of literature priority.

## Statement

For an even-weight positive integer $n$, let $q(n)$ be the least
positive exponent whose power has odd binary weight, with
$q(n)=\infty$ if no such exponent exists. Fix an even weight $k$ and
write $L=\log_2 X$. Let $P_{k,3}(X)$ and $P_{k,3}^{\mathrm{odd}}(X)$
be the fractions of weight-$k$ bases below $X$ with $q(n)=3$,
among all bases and among odd bases respectively.

For $k\equiv0\pmod4$,

$$
\begin{aligned}
P_{k,3}(X)&=A_k/L+O_k(L^{-2}),\\
P_{k,3}^{\mathrm{odd}}(X)&=\frac{k-1}{k}A_k/L+O_k(L^{-2}),\\
A_k&=\frac72\binom{k}{3}+\frac43\binom{k}{4}.
\end{aligned}
$$

In particular the weight-four constants are $46/3$ and $23/2$,
consistent with the earlier weight-four counts. For
$k\equiv2\pmod4$ and $k\ge6$, **both** fractions are
$\Theta_k(L^{-2})$. There is no weight-two base with $q(n)=3$.

## 1. Reduce to a single near direction

Write $n=\sum_{i=1}^k2^{a_i}$, with distinct $a_i$ in $[0,N)$
for the cutoff $X=2^N$. We may label the positions arbitrarily,
because the conditions we count are permutation-invariant.

For $m=2,3$ let $e$ run over the nonnegative integer compositions
of degree $m$. The coefficient at shift $e\cdot a$ is
$C_m(e)=m!/\prod_i e_i!$. Its binary weight is counted separately
in the generic sum $G(k,m)=\sum_e s_2(C_m(e))$.
Directly, $G(k,2)=k+\binom{k}{2}$, and
$G(k,3)=k+2k(k-1)+2\binom{k}{3}$. Thus the generic cube
parity is even for even $k$, and the generic square parity is
even precisely when $4\mid k$.

Every nonzero composition difference $e-e'$ is an integer
multiple of a primitive direction $u$ (greatest common divisor
of its nonzero coordinates equals one). The sum of its
coordinates is zero and the sum of its positive coordinates
is at most three. These properties characterize the following
eight primitive direction shapes, up to signs and permutations;
zero coordinates are omitted:

| Shape | Positive mass |
|---|---:|
| $(1,-1)$ | 1 |
| $(2,-1,-1)$ | 2 |
| $(1,1,-1,-1)$ | 2 |
| $(3,-2,-1)$ | 3 |
| $(3,-1,-1,-1)$ | 3 |
| $(2,1,-2,-1)$ | 3 |
| $(2,1,-1,-1,-1)$ | 3 |
| $(1,1,1,-1,-1,-1)$ | 3 |

Indeed, list the partitions of the positive mass $p=1,2,3$
on the positive and negative sides, identify side exchange
and divide out any common factor. All these vectors are
differences of compositions at degree at most three.

Fix an integer gap $H=16$, and call a direction near if
$|u\cdot a|\le H$. Different primitive directions other than
opposites have linearly independent normals. The tuples with at
least two independent near directions are $O_k(N^{k-2})$:
fix the two integer offsets in $[-H,H]$, choose two columns
forming a nonsingular minor, and fix the remaining variables.
There are only finitely many choices of directions and offsets.
In the odd sample we may set the first label to zero.
Deletion of that coordinate is injective on the subspace of
coordinate-sum-zero normals, so the corresponding bound is
$O_k(N^{k-3})$ for $k\ge4$. The weight-two case is treated
separately.

If there are no near directions, distinct composition shifts
are separated by more than $H$ and no coefficient blocks overlap.
Suppose there is only one near direction up to sign, with
$h=u\cdot a$. Partition the compositions of degree $m$ into
chains modulo $\mathbb Z u$. Shifts in a chain differ by integer
multiples of $h$; shifts in different chains are separated
pairwise by more than $H$. If $|h|\ge3$, all distinct shifts
are separated by at least three and each coefficient is at
most six. They have disjoint binary blocks, so generic parity
is unchanged.

It remains to consider $-2\le h\le2$; for $(1,-1)$, discard
$h=0$ since the bit positions are distinct. Within each chain
the difference in integer multiples of $u$ is at most
$\lfloor m/p\rfloor\le3$, where $p$ is its positive mass.
Hence the span of the shifts in each chain is at most six,
with at most four compositions. A chain's combined integer
relative to its lowest shift is at most $4\cdot6\cdot2^6<2^{11}$.
The chains cannot interleave because their shifts are pairwise
separated by more than $H$ and each span is at most six.
Consequently the combined chain blocks are disjoint, and
their individual popcount changes determine the total parity.

## 2. Exact coefficient-chain check

For any even $k$ large enough to contain the nonzero coordinates
of the shape, the table below lists offsets at which parity
differs from generic. Asymmetric shapes are oriented exactly
as displayed; for symmetric shapes sign exchange of the entire
vector does not give a second direction.

| $u$ on its support | Square flip offsets | Cube flip offsets |
|---|---|---|
| $(1,-1)$ | $-1,1$ | none |
| $(2,-1,-1)$ | $1$ | $2$ |
| $(1,1,-1,-1)$ | $0$ | none |
| $(3,-2,-1)$ | none | $1$ |
| $(3,-1,-1,-1)$ | none | $2$ |
| $(2,1,-2,-1)$ | none | none |
| $(2,1,-1,-1,-1)$ | none | none |
| $(1,1,1,-1,-1,-1)$ | none | none |

Here is why the finite check suffices uniformly for every even
$k$. With support size $r$ and positive mass $p$, a non-singleton
chain has an exterior composition of some degree $t\le m-p$:
the exterior coordinates are identical throughout the chain,
and the positive-part sum of any nonzero difference in the
remaining positions is at least $p$. Thus $t\le2$. For
$\ell=k-r$ exterior labels the only types, with multiplicities,
are the empty type ($1$), a single one ($\ell$), a single two
($\ell$), and two ones ($\binom{\ell}{2}$).
For each such type the chain structure inside the support and
its coefficients depend only on that type, $m$, and $u$,
not on $\ell$. Contributions are added modulo two.
Both $\ell\bmod2$ and $\binom{\ell}{2}\bmod2$ depend only on
$\ell\bmod4$. It therefore suffices to calculate at
$k=8,10$, which represent the two even residue classes and
accommodate every support and exterior type. When a smaller
weight does not accommodate a support, omit it; when it has
too few exterior labels, the corresponding multiplicity is
zero. This proves that the table covers all allowed weights.

For reproducibility the following complete JavaScript check
groups all compositions, not just the non-singleton chains
entered manually. It uses the invariant key
$(u_1e_j-u_je_1)_{j=2}^k$ to group the compositions. Equality
of keys is equivalent to differing by a rational multiple of
$u$, hence by an integer multiple since $u$ is primitive.
Relative shifts are computed exactly and coefficients are
small integers. The check covers both residue classes and
also independently replays the available shapes at smaller
weights.

~~~js
const U = [[1,-1],[2,-1,-1],[1,1,-1,-1],[3,-2,-1],
  [3,-1,-1,-1],[2,1,-2,-1],[2,1,-1,-1,-1],[1,1,1,-1,-1,-1]];
const expected = [
  [[-1,1],[]], [[1],[2]], [[0],[]], [[],[1]],
  [[],[2]], [[],[]], [[],[]], [[],[]]
];
const fact = [1,1,2,6];
const pop = x => x.toString(2).replace(/0/g,"").length % 2;
function flip(k,m,u,h) {
  const groups = new Map();
  function gen(a,left) {
    if (a.length === k-1) {
      a = [...a,left];
      const coeff = fact[m]/a.reduce((s,x)=>s*fact[x],1);
      const key = a.slice(1).map((e,i)=>
        u[0]*e-(u[i+1]??0)*a[0]).join(",");
      const list = groups.get(key)||[];
      list.push({a:a[0],coeff});
      groups.set(key,list);
      return;
    }
    for (let t=0;t<=left;t++) gen([...a,t],left-t);
  }
  gen([],m);
  let parity=0;
  for (const list of groups.values()) {
    if (list.length===1) continue;
    const lo=Math.min(...list.map(x=>x.a*h));
    let sum=0n, old=0;
    for (const {a,coeff} of list) {
      const shift=(a*h-lo)/u[0];
      if (!Number.isInteger(shift)) throw Error("nonintegral shift");
      sum+=BigInt(coeff)<<BigInt(shift);
      old^=pop(BigInt(coeff));
    }
    parity^=old^pop(sum);
  }
  return parity;
}
for (let i=0;i<U.length;i++) {
  for(let k=2;k<=12;k+=2) {
    if(k<U[i].length) continue;
    const got=[2,3].map(m=>[-2,-1,0,1,2].filter(h=>
      !(i===0&&h===0)&&flip(k,m,U[i],h)));
    if(JSON.stringify(got)!==JSON.stringify(expected[i]))
      throw Error("table mismatch: "+[i,k]);
  }
}
console.log("all chain checks passed");
~~~

The key point is that **every single-direction cube flip in
the table leaves the square parity generic**. Therefore at
$4\mid k$ it gives $q(n)=3$. At $k\equiv2\pmod4$ it does not;
those bases must instead have at least two independent near
directions. This proves the upper bound $O_k(L^{-2})$ in the
second residue class, using the count from Section 1.

## 3. Count the three surviving equations at $4\mid k$

Every leading contribution comes from one of

$$
2a_i-a_j-a_l=2,\qquad
3a_i-2a_j-a_l=1,\qquad
3a_i-a_j-a_l-a_s=2
$$

with distinct labels in each equation. The first two use
three labels and the third uses four. In each case there
is a single positive coefficient $p=2$ or $3$, and the
absolute values of the negative coefficients sum to $p$.

For a fixed assignment to $r$ labelled positions, choose
the negative coordinates in $[0,N)$. The equality determines
the positive coordinate. For integrality it imposes one
congruence modulo $p$ on their weighted sum; one of the
negative coefficients has magnitude one, so fixing all
but its coordinate leaves $N/p+O(1)$ choices.
The bound on the positive coordinate excludes at most
$O(N^{r-2})$ choices, since the weighted average of the
negative coordinates lies in $[0,N-1]$ and the fixed
offset only moves it by a bounded amount. Thus each
equation has $N^{r-1}/p+O(N^{r-2})$ labelled solutions
on its support. Distinctness of labels' positions excludes
at most $O(N^{r-2})$ further solutions there, as repeated
positions impose an independent equation with a two-label
normal. Including the other $k-r$ labelled positions
gives $N^{k-1}/p+O_k(N^{k-2})$ solutions per assigned
equation. Any intersection of distinct counted equations
has rank at least two and contributes only to the error.
Excluding other near directions has the same error by
Section 1.

On a given three-label subset there are three assignments
for the first equation (one positive label), six for the
second (one positive and one weight-two negative label);
on a four-label subset there are four for the third.
The labels within equal-weight negative groups do not
distinguish assignments. Orienting by the unique positive
coefficient avoids sign duplicates. Divide the leading
count of labelled tuples by the total $N^k+O_k(N^{k-1})$
of distinct labelled positions: permutation symmetry gives
exactly the same fraction for unordered bases. This gives

$$
A_k=\left(\frac32+\frac63\right)\binom{k}{3}
+\frac43\binom{k}{4}.
$$

For the odd sample fix one label at position zero. For an
assigned equation with that label outside its support, the
leading count is $N^{k-2}/p$ as above. If the label is in
the support and on the positive side, no solution is
possible (the right-hand offset is positive). If it is
one of the $r-1$ negative labels, the leading count is
again $N^{k-2}/p$: after fixing that zero coordinate there
is still a negative coefficient coprime to $p$ (check
$2,-1,-1$; $3,-2,-1$; $3,-1,-1,-1$), giving the congruence
count as before. Distinctness and rank-two restrictions
are still lower order by the injectivity of deleting the
zero coordinate on the coordinate-sum-zero normals.

Summing over assignments, a fraction $(k-r)/k$ avoid the
fixed label and a fraction $(r-1)/k$ put it in a negative
position. The single excluded positive position gives the
common factor $(k-1)/k$. Divide by the odd sample size of
distinct labelled positions, $N^{k-1}+O_k(N^{k-2})$, proving
the stated odd-only constant and remainder.

## 4. A codimension-two construction in the other residue class

Let $k\equiv2\pmod4$, $k\ge6$, and $\ell=k-3\equiv3\pmod4$.
Use bases

$$n=7+\sum_{i=1}^{\ell}2^{b_i}.$$

There are $\Omega_k(N^\ell)$ choices of integer
$2<b_1<\cdots<b_\ell<N$ for which all distinct exterior
composition shifts through degree three are separated by
gaps growing linearly in $N$. Indeed choose the ray
$(1,4,\ldots,4^{\ell-1})$, whose digit sums with
coefficients between zero and three are distinct by radix
uniqueness, and scale into a small strictly increasing
open box within $(0,1)^\ell$. Shrink the box to keep all
finitely many nonzero shift differences bounded away
from zero. Dilating by $N$ then gives the asserted integer
count. All coefficient blocks below have bounded bit width
for fixed $k$, so they are disjoint for large $N$.

For degree $m=2,3$, the coefficient at the shift of an
exterior composition $f$ of total degree $t\le m$ equals

$$\frac{m!}{(m-t)!\prod_i f_i!}\,7^{m-t}.$$

The square has one coefficient $49$ of weight three,
$\ell$ copies of $14$ of weight three, $\ell$ copies of
$1$ of weight one, and $\binom{\ell}{2}$ copies of $2$ of
weight one. Because $\ell$ and $\binom{\ell}{2}$ are both
odd, its total parity is even.

For the cube, the $t=0,1$ coefficients $343,147$ have
even weight. For $t=2$, the coefficients are $21,42$ of
odd weight, occurring $\ell$ and $\binom{\ell}{2}$ times,
so their total parity is even. At $t=3$ the coefficients
are $1,3,6$ for the three composition types; only the
$\ell$ pure exterior cubes contribute odd weight. The
cube therefore has odd weight, so every constructed odd
base has $q(n)=3$.

Dividing $\Omega_k(N^{k-3})$ by the odd sample size
$\binom{N-1}{k-1}$ gives $\Omega_k(N^{-2})$. Applying the
same construction to $\lfloor N/2\rfloor$ positions and
shifting by $0\le t\le N-\lfloor N/2\rfloor$ produces
$\Omega_k(N^{k-2})$ distinct all-base examples below $2^N$.
A shift leaves every power's binary weight unchanged, and
distinct odd cores and shift values uniquely determine
the base. Thus the all-base lower bound is also
$\Omega_k(N^{-2})$. Together with Section 2 this proves
the exact order for $k\equiv2\pmod4$, $k\ge6$.

Two literal checks of the construction are given by exterior
positions $b_i=20\cdot4^{i-1}$ for $1\le i\le\ell$:

| Weight | Weights of powers $1,2,3$ |
|---:|---|
| 6 | 6, 18, 53 |
| 10 | 10, 52, 279 |

The lower bound comes from the separated open region,
not these individual finite examples.

For $k=2$, the odd part is $1+2^a$. If $a\ge2$ its
square is odd-weight and $q=2$; if $a=1$, its square
and cube have weights two and four. Neither case has
$q=3$. Shifting preserves this conclusion.

To pass from dyadic cutoffs to general $X$, bracket
between $2^N$ and $2^{N+1}$, $N=\lfloor\log_2 X\rfloor$.
Both the numerator counting bases of first exponent
three and the total sample size are monotone. The
boundary estimates at $N$ and $N+1$ have the same
leading terms to within the given errors; for the
second residue class their orders agree. This completes
both density claims.

This analytic result is independent of the manuscript and the Lean
spectrum modules.

For first exponents 57, 58, and 59 at weight four, the
[Lean development](../../OeisA178253/FirstExponent/) proves individual
examples. The infinite families of odd bases for these exponents have
yet to be formalized in this repository.
