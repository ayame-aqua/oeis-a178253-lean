#!/usr/bin/env python3
"""Exact integer verifier for the fixed (a, b) = (33, 579) slice.

Python 3.10+, standard library only. Pass --full for the finite sweep
and the arithmetic certificate for the infinite separated tail.
"""
import argparse
from collections import Counter
from math import comb

D = 1 + (1 << 33) + (1 << 579)
START = 580
WIDTH = D.bit_length() + 1  # D + 1 < 2**WIDTH
TAIL = 36 * WIDTH
LIMIT = 47


def require(condition, description):
    if not condition:
        raise ValueError(description)


def direct(c, limit=LIMIT):
    y = D + (1 << c)
    z = 1
    weights = []
    for _ in range(limit):
        z *= y
        weights.append(z.bit_count())
    return weights


def first_odd(weights):
    return next((m for m, w in enumerate(weights, 1) if w & 1), None)


def rows_through(limit):
    d_powers = [D**m for m in range(limit + 1)]
    return [tuple(comb(m, j) * d_powers[m - j] for j in range(m + 1))
            for m in range(limit + 1)]


def shifted_weight(row, c):
    """Weight of sum(row[j] << (j*c)), without storing empty gaps."""
    result, block, start = 0, row[0], 0
    for j, coeff in enumerate(row[1:], 1):
        shift = j * c
        distance = shift - start
        if distance >= block.bit_length():
            result += block.bit_count()
            block, start = coeff, shift
        else:
            block += coeff << distance
    return result + block.bit_count()


def check_examples():
    expected = {19562: (36, 126643), 19563: (47, 234337), 19564: (37, 132223)}
    for c, (m, weight) in expected.items():
        weights = direct(c, m)
        require((first_odd(weights), weights[-1]) == (m, weight), f"direct c={c}")
        print(f"c={c}: least exponent {m}; binary weight {weight:,}")


def check_slice():
    rows = rows_through(LIMIT)
    require(D + 1 < 1 << WIDTH and TAIL == 20916, "tail parameters")
    for m in range(1, 37):
        row = rows[m]
        require(sum(row) == (D + 1)**m < 1 << (WIDTH * m), f"width, m={m}")
        weight = sum(v.bit_count() for v in row)
        require(weight % 2 == (m == 36), f"separated parity, m={m}")

    # Cross-check weighted merging against full powers at representative points.
    for c in (580, 581, 1162, 10_000, 19_562, 19_563, 19_564, 20_915, 20_916):
        require([shifted_weight(row, c) for row in rows[1:]] == direct(c),
                f"block-weight cross-check, c={c}")

    counts = Counter()
    extremizers = []
    for c in range(START, TAIL):
        # m <= c // WIDTH is separated and < 36, so its weight is even.
        for m in range(c // WIDTH + 1, LIMIT + 1):
            if shifted_weight(rows[m], c) & 1:
                counts[m] += 1
                if m == LIMIT:
                    extremizers.append(c)
                break
        else:
            raise ValueError(f"No hit through {LIMIT} for c={c}")
    require(sum(counts.values()) == 20_336, "finite sweep size")
    require(extremizers == [19_563], f"extremizers: {extremizers}")
    print(f"Checked c={START}..{TAIL - 1}: {sum(counts.values()):,} bases; "
          f"unique maximum {LIMIT} at c={extremizers[0]}.")
    print(f"For every c >= {TAIL}, separated binomial blocks give least exponent 36.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--full", action="store_true", help="also verify the full fixed slice")
    options = cli.parse_args()
    check_examples()
    if options.full:
        check_slice()
