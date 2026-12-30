# Integer-range extension for cutoffs up to 23

The baseline and factorized C++ streams in this directory use unsigned
128-bit factorials, rather than unsigned 64-bit factorials. For
\(2\le J\le23\), the largest factorial is \(23!<2^{75}\).
Every multinomial coefficient is evaluated by exact integer division,
then checked before conversion to unsigned 64-bit. Indeed, the total
coefficient mass of a degree-\(m\) expansion is \(4^m\le4^{23}=2^{46}\).

The coefficient-block evaluator uses an unsigned 128-bit accumulator only
when the maximum nominal bit extent plus a conservative 16-bit carry margin
fits in 128 bits. There are at most \(\binom{26}{3}=2600<2^{12}\)
weak four-part compositions through the supported degrees, so that margin
is sufficient. Longer blocks use exact unsigned 64-bit limbs with explicit
carry propagation, not floating-point arithmetic.

The primitive slope denominator is at most \(J^2\le529\), the mass
bound gives projected coordinate magnitudes at most 23, and the allowed
halo is at most 47. The packed intercept bound from Cramer's rule is
\(M=2HJ+d\le2691\), so the packed index is below
\((2M+1)^2d<2^{35}\). Projected determinant/cross-product entries and dot
products fit signed 32-bit arithmetic; the Bezout-numerator
multiplications are explicitly performed in signed 64-bit. Coefficients
and counts retain their checked integer types, and masks have 32 bits,
sufficient for degrees through 23.

Thus widening the factorial table and Bezout intermediate preserves the
exact arithmetic rather than relying on overflow. It does not extend
the generic-zero-parity assumption beyond degree 23. At degree 24 the
separate baseline-aware reduction is required.

The widened program reproduces degree-16 denominators 4 and 256
byte-for-byte (histogram, ray counts, direction counts and factor
statistics). The independent mass-17 top-band endpoint computation at
denominators 281, 283 and 289 agrees exactly with the widened kernel.
