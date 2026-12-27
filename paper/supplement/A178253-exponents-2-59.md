# Exact first-exponent certificates for odd weight-four bases (2–59)

Let $s_2(n)$ denote the number of ones in the binary expansion of $n$. For a base $y=1+2^a+2^b+2^c$, $0<a<b<c$, write $q(y)=\min\{m\ge1:s_2(y^m)\text{ is odd}\}$ when such an exponent exists.

This supplement certifies the following statements by exact integer arithmetic:

* For each integer $2\le q\le56$, there are infinitely many odd weight-four bases with $q(y)=q$.
* For every $57\le q\le59$, an explicit individual odd weight-four base has $q(y)=q$. Thus every integer in $2\le q\le59$ is realized. The latter three rows are not claimed to give infinite families.

Neither statement supplies a universal upper bound, settles existence for all bases of weight four, asserts historical priority, or constitutes a Lean formalization. This computational supplement is separate from the manuscript and from its companion Lean theorems. In particular, the exact terminal weights below are independently calculated here; the Lean spectrum checker proves the first-exponent parity conclusion.

## Reproduction

Run the standalone program with Node.js 18 or later (no packages):

```sh
node paper/supplement/A178253-exponents-2-59.js
# A smaller selection:
node paper/supplement/A178253-exponents-2-59.js 51 53 55 56 59
```

The [CSV](A178253-exponents-2-59.csv) has one row per exponent. In a family row, the positive set-bit positions are $a=d_a T+h_a$, $b=d_b T+h_b$, $c=d_c T+h_c$ for every integer $T\ge\texttt{min\_T}$. The sample columns $a,b,c$ use $T=\texttt{min\_T}$. In a witness row, the positions are fixed and the affine columns are blank. The last column is the exact digit weight at the first odd-weight power; in a family row that weight is constant throughout the certified tail.

## Why the family certificate is finite and exact

Set $d_0=h_0=0$, $d=(d_0,d_a,d_b,d_c)$, $h=(h_0,h_a,h_b,h_c)$, and $H=\min_i h_i$. Form the polynomial

$$
P(X)=\sum_{i=0}^{3}2^{h_i-H}X^{d_i}.
$$

Then $P(2^T)=2^{-H}y(T)$; multiplication by a power of two leaves binary weight unchanged. For each $m=1,\ldots,q$, the program computes all nonzero integer coefficients $C_{m,j}$ of $P(X)^m$ by the exact recurrence

$$
C_{m+1,j}=\sum_i 2^{h_i-H}C_{m,j-d_i},\qquad C_{0,0}=1.
$$

Let $L_{m,j}=v_2(C_{m,j})$ and $U_{m,j}=\lfloor\log_2(C_{m,j})\rfloor$, computed by integer bit lengths rather than floating-point logarithms. The set bits of $C_{m,j}2^{jT}$ lie in the interval $[jT+L_{m,j},jT+U_{m,j}]$. For consecutive nonzero degrees $i<j$, these intervals are guaranteed to be strictly ordered and disjoint whenever

$$
T\ge \left\lfloor\frac{U_{m,i}-L_{m,j}}{j-i}\right\rfloor+1.
$$

The verifier takes the maximum of all these integer thresholds, 1, and the thresholds ensuring $0<a<b<c$. Therefore for every integer $T$ at or above the certified threshold, no carry between different coefficient blocks is possible, and

$$
s_2(y(T)^m)=\sum_j s_2(C_{m,j}).
$$

It verifies that this sum is even for every $1\le m<q$ and odd for $m=q$. The positive positions vary with $T$, so each family contains infinitely many distinct odd bases. As an independent check, the program also computes the full integer powers at the stated threshold and compares all digit weights against the coefficient sums.

For the three individual witnesses, it computes each whole integer power directly using shift-and-add multiplication and checks that the first odd digit weight is exactly at the listed exponent. All coefficients and full powers use exact BigInt arithmetic; the degree, bit-length and threshold parameters are small integers. The threshold need not be minimal.

## Selected results

| q | status | sample (a,b,c) | digit weight at q |
|---:|---|---|---:|
| 51 | infinite family | (13513, 47671, 69697) | 651033 |
| 52 | infinite family | (9069, 35268, 44312) | 352995 |
| 53 | infinite family | (12870, 39097, 87629) | 805147 |
| 54 | infinite family | (20193, 24395, 44613) | 383207 |
| 55 | infinite family | (13521, 33117, 74599) | 835677 |
| 56 | infinite family | (14164, 40496, 109102) | 930541 |
| 57 | individual witness | (43588, 64177, 78386) | 921099 |
| 58 | individual witness | (9364, 11347, 68748) | 955397 |
| 59 | individual witness | (44312, 65243, 79688) | 1029775 |

The q=56 family uses the positive bit positions $(64T+20,183T+53,493T+149)$ for every integer $T\ge221$. The earlier individual q=56 witness is preserved in the Lean point-witness module.

The complete table and replay cover all 58 exponents. The family proof is a finite exact computational certificate, not an inference from a sample or a claim about the entire exponent spectrum. The constructive search is not claimed exhaustive.
