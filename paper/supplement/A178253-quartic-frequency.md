# Exact leading frequency of first odd-weight exponent four

Research supplement: ordinary mathematical proof with an exact finite
coefficient calculation. This note is independent of the manuscript
and the Lean spectrum modules. No historical priority claim is made.

## Statement

Fix an even binary weight $k\ge2$. Let $q(n)$ be the least
positive $m$ for which $s_2(n^m)$ is odd, taking $q(n)=\infty$ if
none exists. Put $L=\log_2 X$. Among all positive weight-$k$
integers $n<X$, the fraction with $q(n)=4$ is

$$P_{k,4}(X)=C_4(k)/L+O_k(L^{-2}),$$

where

$$
C_4(k)=
\begin{cases}
2\binom{k}{2}+\dfrac32\binom{k}{3},& k\equiv2\pmod4,\\[5pt]
2\binom{k}{2}+5\binom{k}{3}+\dfrac{206}{9}\binom{k}{4}
+\dfrac{355}{12}\binom{k}{5}+\dfrac{59}{6}\binom{k}{6},
& k\equiv0\pmod4.
\end{cases}
$$

The corresponding fraction among odd weight-$k$ bases has leading
coefficient $(k-1)C_4(k)/k$ and the same error order. As usual
$\binom{k}{r}=0$ for $r>k$. In particular this recovers the
earlier weight-four constants $494/9$ (all) and $247/6$ (odd).
At weight six the two coefficients are $60$ and $50$.

## 1. Reduce to one primitive near direction

At the cutoff $X=2^N$, write each base as $\sum_i2^{a_i}$ with
distinct positions $0\le a_i<N$. We can count labelled tuples of
positions and divide by their total, since the event does not depend
on labeling. For degree $m$, a weak composition $e$ of $m$ into
$k$ parts has coefficient $M(e)=m!/\prod_i e_i!$ at shift
$e\cdot a$. Let $G(k,m)=\sum_e s_2(M(e))$ denote the separated
coefficient weight. For even $k$ the generic parities of the
square, cube and fourth power are

$$\big(k(k+1)/2\bmod2,\ 0,\ 0\big).$$

To verify the fourth parity directly, the composition types
$(4),(3,1),(2,2),(2,1,1),(1,1,1,1)$ have coefficients
$1,4,6,12,24$. Their respective weights are $1,1,2,2,2$.
The two odd-weight types occur $k$ and $k(k-1)$ times, giving
even total parity. For the cube the types $(3),(2,1),(1,1,1)$
have coefficients $1,3,6$ of weights $1,2,2$. For the square
each diagonal or mixed composition contributes one bit.

Consider nonzero composition differences at degrees $m=2,3,4$.
Each is a nonzero integer multiple of a primitive vector $u$
of coordinate sum zero, with positive mass
$p=\sum_{u_i>0}u_i\le4$. Conversely, the positive and negative
parts of such a vector are degree-$p$ compositions (or, if
$p=1$, they can be padded with a common unit to degree two).
Thus the directions are precisely the vectors made from
two integer partitions $P,Q$ of $p$ by taking positive entries
$P$ and negative entries $-Q$, discarding nonprimitive vectors,
and identifying sign changes and permutations. This gives
twenty shapes (listed below); a shape with support larger than
$k$ is omitted.

Fix a gap $H=32$ and call $u$ near if $|u\cdot a|\le H$.
Two different oriented primitive directions, not equal up
to sign, are linearly independent. Tuples with two independent
near directions form $O_k(N^{k-2})$ of the labelled sample:
choose the two directions and their bounded integer offsets,
fix $k-2$ coordinates and solve for a nonsingular two-column
minor. This is uniform in $N$ for fixed $k$. Since we seek
leading counts of order $N^{k-1}$, we can disregard this
rank-two set at an error of $O_k(N^{k-2})$.

If no direction is near, coefficients occupy disjoint blocks
and fourth parity is even. If just one direction $u$ is near,
write $h=u\cdot a$. Partition the compositions of degree $m$
into cosets modulo $\mathbb Z u$. Within a coset the shifts
differ by multiples of $h$. Between different cosets each
pairwise shift difference has magnitude greater than $H$,
since its primitive direction is not $u$. If $|h|\ge5$,
all individual shifts differ by at least five bits and all
coefficients are at most 24, so parity remains generic.

For $|h|\le4$, a coset contains at most
$\lfloor m/p\rfloor+1\le5$ compositions and the internal
shift span is at most 16. Its coefficients add to an integer,
relative to the smallest shift, of size at most
$5\cdot24\cdot2^{16}<2^{23}$. The other cosets are separated
by more than $H$; no coset can interleave with another (their
internal spans are at most 16). Thus their combined integers
occupy disjoint blocks. The parity change is exactly the XOR
of the within-coset changes in binary weight.

## 2. Uniform finite table

The following table reports offsets $h$ for which the
parities of powers $2,3,4$ are respectively even, even, odd,
assuming that the displayed vector on its support is the
only near direction up to sign. For $(1,-1)$ omit $h=0$,
which would violate distinctness of positions. All
asymmetric rows are oriented as displayed. A sign-symmetric
row is one whose positive and negative multisets coincide.

| Primitive direction | $k\equiv0\pmod4$ offsets | $k\equiv2\pmod4$ offsets |
|---|---|---|
| (1, -1) | -2, 2 | -1, 1 |
| (2, -1, -1) | 3 | 1 |
| (1, 1, -1, -1) | none | none |
| (3, -2, -1) | 3 | none |
| (3, -1, -1, -1) | 1, 4 | none |
| (2, 1, -2, -1) | -1, 1 | none |
| (2, 1, -1, -1, -1) | 2 | none |
| (1, 1, 1, -1, -1, -1) | none | none |
| (4, -3, -1) | 2 | none |
| (4, -2, -1, -1) | 3 | none |
| (4, -1, -1, -1, -1) | 4 | none |
| (3, 1, -3, -1) | 0 | none |
| (3, 1, -2, -2) | 0 | none |
| (3, 1, -2, -1, -1) | 1 | none |
| (3, 1, -1, -1, -1, -1) | 2 | none |
| (2, 2, -2, -1, -1) | none | none |
| (2, 2, -1, -1, -1, -1) | none | none |
| (2, 1, 1, -2, -1, -1) | none | none |
| (2, 1, 1, -1, -1, -1, -1) | none | none |
| (1, 1, 1, 1, -1, -1, -1, -1) | none | none |

To see why checking representatives $k=8,10$ proves the
table for all even $k$, fix a support of size $r$ and mass
$p$, and let $\ell=k-r$ be the number of exterior labels.
Every non-singleton coset has fixed exterior composition
of total degree $t\le m-p\le3$. The bound follows because
two distinct members differ by at least one primitive
direction, of positive-part sum $p$ within the support.
For a given exterior type (its multiset of positive parts),
the inside cosets and the multinomial coefficients depend
only on that type, not on $\ell$. The multiplicities of
exterior types, for $t\le3$, are

- empty: $1$;
- one part of size 1, 2 or 3: $\ell$;
- two equal ones: $\binom{\ell}{2}$;
- distinct parts 2 and 1: $\ell(\ell-1)$;
- three ones: $\binom{\ell}{3}$.

All these multiplicities modulo two depend only on $\ell\bmod4$
(for binomial coefficients this follows directly from Lucas's
theorem, or from the counts modulo two of subsets of size at
most three). The representatives $8$ and $10$ accommodate
every support; missing exterior types at smaller weights have
zero multiplicity. Consequently the two checks cover every
allowed shape at the corresponding residue class. The
attached reproduction below also checks the available shapes
at weights $2,4,6,12$.

## 3. Count an assigned primitive equation

Let $r$ be the support size, $w_i=|u_i|>0$, and
$p=\sum_{u_i>0}u_i=\sum_{u_i<0}|u_i|$. For a fixed
integer offset $h$, reflect each negative coordinate by
$a_i\mapsto N-1-a_i$. Then the equation $u\cdot a=h$ becomes
a positive weighted sum of $r$ coordinates in $[0,N)$
equal to $p(N-1)+h$.

The number of these solutions is

$$c(u)N^{r-1}+O_u(N^{r-2}),$$

where

$$
c(u)=\frac{\displaystyle\sum_{S\subseteq\{1,\ldots,r\}}
 (-1)^{|S|}\big(p-\sum_{i\in S}w_i\big)_+^{\,r-1}}
 {(r-1)!\prod_{i=1}^r w_i}.
$$

Here $z_+=\max(0,z)$. To prove the formula, first count
unbounded nonnegative solutions to $\sum_iw_i x_i=M$ by
the coefficient of $z^M$ in $\prod_i(1-z^{w_i})^{-1}$.
At $z=1$ the pole has order $r$, with leading coefficient
$1/\prod_iw_i$ in powers of $(1-z)^{-1}$. Since
$\gcd(w_1,\ldots,w_r)=1$, all other poles (at roots of unity)
have pole order at most $r-1$. Partial fractions gives
$M^{r-1}/((r-1)!\prod_iw_i)+O_u(M^{r-2})$ for
$M\ge1$. To restrict every $x_i<N$, apply inclusion-exclusion:
for each subset $S$ subtract $N$ from its coordinates and
replace $M$ by $p(N-1)+h-N\sum_{i\in S}w_i$.
Negative targets give zero, and targets independent of $N$
contribute at most $O_u(1)$. The displayed formula follows
since $r\ge2$.

When there are $r\ge3$ support coordinates, imposing equality
of two positions adds an independent two-label equation
(normal $(1,-1)$ on its two labels). It removes only
$O_u(N^{r-2})$ solutions. For $r=2$ the only surviving
offsets are nonzero so repeated positions are impossible.
Allowing the other $k-r$ labels to vary freely, and excluding
repeated positions anywhere, gives $c(u)N^{k-1}+O_k(N^{k-2})$
per equation. Excluding the rank-two near set from Section 1
also costs $O_k(N^{k-2})$.

For each unordered choice of $r$ labels the number of
assignments of the signed multiset $u$ is
$r!/\prod_v m_v!$, where $m_v$ is the multiplicity of signed
value $v$. Divide this by two if the shape is sign-symmetric:
then the orientations $u$ and $-u$ enumerate the same
directions and their offset sets are invariant under
$h\mapsto-h$. For asymmetric shapes no such divide-by-two
is needed, since we use one prescribed orientation.
Different offsets on a fixed direction are disjoint.
Different directions give rank-two intersections of order
$O_k(N^{k-2})$. Counts over all equations can thus be added
to leading order.

## 4. Evaluate the constants

Multiplying $c(u)$ by the number of direction assignments,
surviving offsets, and $\binom{k}{r}$ yields the following
coefficients of $\binom{k}{r}$:

| Support size | $k\equiv0\pmod4$ | $k\equiv2\pmod4$ |
|---:|---:|---:|
| 2 | $2$ | $2$ |
| 3 | $3/2+2+3/2=5$ | $3/2$ |
| 4 | $8/3+10+3+32/9+11/3=206/9$ | $0$ |
| 5 | $55/6+5/4+115/6=355/12$ | $0$ |
| 6 | $59/6$ | $0$ |
| 7, 8 | $0$ | $0$ |

The reproduction below evaluates both the finite parity table
and these rational coefficients exactly. Dividing the result
by the total number $(N)_k=N^k+O_k(N^{k-1})$ of distinct
labelled tuples proves the all-base fraction.

## 5. Odd part, and nondyadic cutoffs

Here are details for transferring the leading coefficient
with its error term to odd bases. For a fixed labelled
equation on $r$ support variables, let $A(N)$ count its
distinct-position solutions and $B(N)$ those whose
minimum support position is zero. The equation has
coordinate-sum-zero normal, so shifting all its positions
preserves the offset, and

$$A(N)=\sum_{j=1}^N B(j).$$

For $r\ge3$, fix a label at zero. The remaining $r-1$
weights still have greatest common divisor one: a common
divisor of all remaining signed entries divides the
deleted entry by the coordinate-sum-zero identity. Thus
the same weighted-sum coefficient estimate as Section 3
applies to the remaining labels, with the reflection target
equal to the sum of the remaining negative weights times
$N-1$, plus $h$. It follows that the count with that given
label at zero has a leading constant times $N^{r-2}$,
with error $O_u(N^{r-3})$ (including a possible zero
leading constant). Repeated positions are lower order:
deleting the anchored coordinate is injective on
coordinate-sum-zero normals, preserving the independence
of the repeated-position constraint. Summing over the
unique zero label gives
$B(N)=bN^{r-2}+O_u(N^{r-3})$.
The shifting identity and the all-labelled coefficient
$A(N)=c(u)N^{r-1}+O_u(N^{r-2})$ give $b=(r-1)c(u)$.
For $r=2$ and a nonzero surviving offset, $A(N)=N-|h|$
for $N>|h|$ and $B(N)=1$; the same relation holds.

For the entire $k$-label event the minimum may be on the
support or outside it. In the first case the anchored
support count has leading $(r-1)c(u)N^{r-2}$ followed by
$N^{k-r}+O_k(N^{k-r-1})$ ways to place the distinct exterior
labels (interpret the factor as exactly one if $k=r$).
In the second case the support count has leading
$c(u)N^{r-1}$ (excluding zero affects only lower order);
there are $k-r$ choices of the zero label and
$N^{k-r-1}+O_k(N^{k-r-2})$ completions (the second case is
absent for $k=r$). Together, the leading anchored count
is $(k-1)c(u)N^{k-2}$ over all choices of the single zero
label. The sum of all these counts over equations has
the corresponding error order $O_k(N^{k-3})$ for $k\ge4$:
for independent normal constraints with the zero label
fixed, the rank stays two by the injectivity noted above.
There are $k(N-1)_{k-1}=kN^{k-1}+O_k(N^{k-2})$ labelled
odd sample tuples. Hence the leading fraction is
$(k-1)/k$ times the all-base one, as claimed.

For $k=2$, the odd part is $1+2^a$, $a\ge1$. When $a\ge2$,
the square has three ones and $q=2$. For $a=1$ the base is
three and the power weights through degree four are
$2,2,4,3$ (the square, cube and fourth power are $9,27,81$).
Thus the unique odd base of weight two and first exponent
four is $3$; all even examples are shifts. The constants
are respectively one and two, as stated.

For arbitrary $X$, bracket by $2^N$ and $2^{N+1}$ with
$N=\lfloor\log_2 X\rfloor$. The numerator and denominator
counts are monotone under this bracketing and their adjacent
dyadic estimates have the same leading term to the stated
error orders. Dividing gives the assertion with $L=\log_2 X$.

## 6. Reproduce the exact finite calculation

The following JavaScript generates the twenty primitive
shapes, groups complete compositions by an exact coset
key, verifies the survivor table for both residue classes
and computes the rational support coefficients. The key
is $(u_1e_j-u_je_1)_{j=2}^k$; equality of keys means a
rational multiple of $u$, which is integral since $u$
is primitive. Each shift in a group is computed relative
to its lowest shift. Integer coefficient sums use BigInt;
the small factorials and rational coefficient computations
are exact integer operations within the safe integer range.

~~~js
const fact = [1,1,2,6,24,120,720,5040,40320];
function parts(n,max=n) {
  if(n===0) return [[]];
  const out=[];
  for(let i=Math.min(n,max);i>=1;i--)
    for(const p of parts(n-i,i)) out.push([i,...p]);
  return out;
}
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const rat=(n,d)=>{const g=gcd(n,d);return [n/g,d/g]};
const add=(x,y)=>rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const pop=x=>x.toString(2).replace(/0/g,"").length%2;
const U=[];
for(let p=1;p<=4;p++) {
  const ps=parts(p);
  for(let i=0;i<ps.length;i++) for(let j=i;j<ps.length;j++) {
    const P=ps[i],Q=ps[j];
    if([...P,...Q].reduce(gcd,0)===1)
      U.push({p,u:[...P,...Q.map(x=>-x)],sym:i===j});
  }
}
function flip(k,m,u,h) {
  const groups=new Map();
  function gen(a,left) {
    if(a.length===k-1) {
      a=[...a,left];
      const coeff=fact[m]/a.reduce((s,x)=>s*fact[x],1);
      const key=a.slice(1).map((e,i)=>
        u[0]*e-(u[i+1]??0)*a[0]).join(",");
      const list=groups.get(key)||[];
      list.push({a:a[0],coeff});
      groups.set(key,list);
      return;
    }
    for(let t=0;t<=left;t++) gen([...a,t],left-t);
  }
  gen([],m);
  let parity=0;
  for(const list of groups.values()) {
    if(list.length===1) continue;
    const lo=Math.min(...list.map(x=>x.a*h));
    let sum=0n,old=0;
    for(const {a,coeff} of list) {
      const shift=(a*h-lo)/u[0];
      if(!Number.isInteger(shift)) throw Error("noninteger shift");
      sum+=BigInt(coeff)<<BigInt(shift);
      old^=pop(BigInt(coeff));
    }
    parity^=old^pop(sum);
  }
  return parity;
}
function survivors(k,u) {
  const base=[(k*(k+1)/2)%2,0,0];
  return [-4,-3,-2,-1,0,1,2,3,4].filter(h=>{
    if(u.length===2&&h===0) return false;
    return [2,3,4].map((m,i)=>base[i]^flip(k,m,u,h))
      .join("")==="001";
  });
}
function density(u,p) {
  const w=u.map(Math.abs),r=w.length;
  let s=0;
  for(let mask=0;mask<(1<<r);mask++) {
    let t=p,bits=0;
    for(let i=0;i<r;i++) if(mask>>i&1) {t-=w[i];bits++}
    if(t>0) s+=(-1)**bits*t**(r-1);
  }
  return rat(s,fact[r-1]*w.reduce((a,b)=>a*b,1));
}
const totals={8:{},10:{}};
const expected=[[[-2,2],[-1,1]],[[3],[1]],[[],[]],[[3],[]],[[1,4],[]],[[-1,1],[]],[[2],[]],[[],[]],[[2],[]],[[3],[]],[[4],[]],[[0],[]],[[0],[]],[[1],[]],[[2],[]],[[],[]],[[],[]],[[],[]],[[],[]],[[],[]]];
if(U.length!==expected.length) throw Error("direction count");
for(let i=0;i<U.length;i++) {
  const {p,u,sym}=U[i],r=u.length;
  for(let k=2;k<=12;k+=2) {
    if(k<r) continue;
    const got=survivors(k,u),want=expected[i][k%4===0?0:1];
    if(JSON.stringify(got)!==JSON.stringify(want))
      throw Error("table mismatch: "+[i,k]);
  }
  const counts={};
  for(const x of u) counts[x]=(counts[x]||0)+1;
  const assignments=fact[r]/Object.values(counts)
    .reduce((s,m)=>s*fact[m],1)/(sym?2:1);
  const c=density(u,p);
  for(const k of [8,10]) {
    const v=rat(c[0]*assignments*expected[i][k===8?0:1].length,c[1]);
    totals[k][r]=add(totals[k][r]||[0,1],v);
  }
}
const target={8:{2:[2,1],3:[5,1],4:[206,9],5:[355,12],6:[59,6],7:[0,1],8:[0,1]},
10:{2:[2,1],3:[3,2],4:[0,1],5:[0,1],6:[0,1],7:[0,1],8:[0,1]}};
if(JSON.stringify(totals)!==JSON.stringify(target)) throw Error("constant mismatch");
console.log("all quartic chain and constant checks passed");
~~~

Literal integer-power checks give the weight sequences
$(4,10,32,47)$ at positions $(0,2,50,250)$ and
$(6,20,76,153)$ at positions $(0,1,50,250,1250,6250)$.
The finite checks validate the local parity classification,
not a large-exponent search or a fit of the asymptotic.

This note adds no Lean declarations and makes no claim about a global
upper bound.

For first exponents 57, 58, and 59 at weight four, the
[Lean development](../../OeisA178253/FirstExponent/) proves individual
examples. The infinite families of odd bases for these exponents have
yet to be formalized in this repository.
