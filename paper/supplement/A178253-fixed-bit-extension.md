# Extension: the next fixed low bit (17 modulo 32)

Use A178253-fixed-bit-3-4.py to reproduce both the 9 modulo 16 case
and the extension below. Requires Python 3.10+, standard library only.
Run with argument `4` to check only the residue-17 case. The certificate is
not formalized in Lean and makes no claim about priority.

**Claim.** For every 5 ≤ b < c, the least exponent m for which
(17 + 2ᵇ + 2ᶜ)ᵐ has odd binary digit sum is at most 20. The bound
is attained at exactly (b,c)=(52,65) and (115,152). Thus every
odd weight-four base congruent to 17 modulo 32 has an odious power.

Use the same proof as in the 9 modulo 16 note, with low term 17,
test exponent 6 and block width 25. In the sixth power the shifted
coefficients are C(6,j) C(6−j,k) 17^(6−j−k), for j,k ≥ 0 and j+k≤6.
The greatest coefficient is 17^6=24137569<2^25, and the sum of
the coefficient binary weights is 225. Thus when the exponent starts
jb+kc are pairwise at least 25 apart, witness exponent 6 suffices.

Otherwise, b<25 gives one fixed-b family for each b=5,…,24.
For b≥25 the argument of the original note reduces a near coincidence
to p b−q c=d with coprime 1≤q≤p≤6 and |d|≤24. Each relation
with solutions in c>b≥25 is a single ray, and the complete cover,
including the fixed-b families, has 583 rays. For each ray, polynomial
multiplication and the block-width threshold exhibit an eventual witness
at most 12. There are 200,382 tail entries, or 192,422 distinct pairs.
For every tail pair the checker scans powers in increasing exponent order.
The maximum least exponent is 20, and the two pairs in the claim are
the only ones attaining it. No base outside the tails can attain 20.

This repository supplies exact Python certificates for lowest positive bit positions 3 and 4.
The 9 modulo 16 result also has an [upstream Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/285328).
The 17 modulo 32 result is not formalized here. The general case of higher positions remains open.
