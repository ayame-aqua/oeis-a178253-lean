# Odious Powers of Evil Numbers (OEIS A178253) — Lean 4 Formalization

[![Lean 4 Verification](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24886344.svg)](https://doi.org/10.5281/zenodo.24886344)

Companion Lean 4 formalization and LaTeX manuscript for:

> **Odious Powers of Evil Numbers: Lacunary Exponents and Three Residue Classes at Weight Four**
> Lewis Tang (`ayameaqua.lewis.tang@gmail.com`)

## Additional late-family result

The standalone module `OeisA178253.FirstExponent.LateFamilies` extends the results below specifically at first exponent 61. `LateFamilies.infinite61` and `LateFamilies.exact61_tail` establish infinitely many odd weight-four bases and the explicit family `(32T+22, 89T+46, 136T+80)` for integer `T ≥ 518`, using native computation. This supersedes the earlier point-only scope for 61; the contiguous `Spectrum` theorem remains 2–56, and 60 remains point-only. The exact terminal weight 913,393 is independently reproduced by `node paper/supplement/A178253-affine-61.js`.

## Verified Theorems

The manuscript theorems in the table below compile under Lean `v4.33.1` with `autoImplicit = false`, `relaxedAutoImplicit = false`, **zero `sorry`s**, and standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

| Paper Result | Lean Module | Declaration |
| :--- | :--- | :--- |
| Separated block sums | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.digits_two_sum_separated` |
| Square for separated bases ($k \equiv 2 \pmod 4$, $a(n) = 2$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_two_mod_four_square_odious` |
| $S_4$-involution parity & minimality of $m=24$ | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.G4_even_of_not_dvd`, `G4_mod_two_four_mul`, `G4_even_lt_24`, `G4_odd_24` |
| Explicit gaps (Lacunary weight-4 exact $a(y)=24$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_four_exact_24` |
| Existence (Unconditional weight-4, $y \not\equiv 1 \pmod 8$) | `OeisA178253/Weight4Odious.lean` | `Weight4Odious.weight_four_not_one_mod_eight`, `weight_four_even_shift` |

## First-exponent research supplement

The additional Lean modules under `OeisA178253/FirstExponent/` establish results beyond the current manuscript. For an odd natural number with exactly four binary ones, the first exponent is the least positive power whose binary weight is odd.

| Result | Declaration | Verification scope |
| :--- | :--- | :--- |
| Infinitely many bases for each first exponent 2–16 | `Spectrum.kernel_all_families` | Standard axioms only |
| Infinitely many bases for each first exponent 2–56 | `Spectrum.all_families` | Standard axioms plus native computation for 17–56 |
| One base for each first exponent 56–65 | `FirstExponentPoints.point_spectrum_weight4` | Native computation for finite witnesses |
| One base for each first exponent 2–65 | `FirstExponentSpectrum.points` | Combines the preceding results |

The coefficient recurrence, carry-free separation lemmas, normalization, and checker soundness are proved in Lean. Larger numerical decisions use `decide +native`, which adds generated compiler-backed axioms; they are **not** standard-axioms-only kernel computations. The point module also checks the exact terminal binary weights for exponents 56–65, including both supplied exponent-65 witnesses. The files contain no `sorry`. The two prior manuscript modules are unchanged.

The supplement establishes existence, not a global upper bound or impossibility for larger first exponents. It does not assert infinite families for 57–65 or a historical priority claim. The separate computational supplement covers the same 55 families and three of the remaining finite witnesses. The new family for first exponent 56 is given by positive bit positions `(64T+20, 183T+53, 493T+149)` for every integer `T ≥ 221`; its terminal weight 930,541 is independently certified by the exact JavaScript replay.

The point-existence extension uses the five certificates below. All prior powers have even binary weight; the terminal weights are exact.

| First exponent | Positive set-bit positions | Terminal weight |
| :--- | :--- | ---: |
| 62 | (16310, 45347, 69304) | 942,627 |
| 63 | (16214, 45080, 68896) | 987,907 |
| 64 | (16406, 45614, 69712) | 1,004,135 |
| 65 | (16342, 45436, 69440) | 1,049,079 |
| 65 | (16374, 45525, 69576) | 1,049,061 |

Both 65 cases have explicit oddness, weight-four and first-exponent theorems (`FirstExponentPoints.exact65a` and `exact65b`). Their respective terminal-weight theorems are also checked. Independently reproduce all five with `node paper/supplement/A178253-points-62-65.js` (Node.js 18+).

## Reproducing the Verification

Install [elan](https://github.com/leanprover/elan), then run:

```bash
lake exe cache get
ulimit -s 65536  # optional on POSIX systems for the larger checkers
lake build
```

The original modules are quick to compile; the first-exponent supplement takes several minutes after the Mathlib cache is downloaded. The spectrum and point modules print their axiom dependencies during the build.

## Computational supplements

- [9 modulo 16](paper/supplement/A178253-residue9-proof.md): independent Python
  verification of the sharp bound 18 and its unique equality case, already
  formalized upstream in [science-prince's PR #285328](https://github.com/lefttosolve2/open-math-agents/pull/285328)
  following earlier work, including [ayame-aqua's reduction in PR #191454](https://github.com/lefttosolve2/open-math-agents/pull/191454).
- [17 modulo 32](paper/supplement/A178253-fixed-bit-extension.md): a separate
  exact computational certificate for the sharp bound 20, not formalized here.
- [Fixed lower bits (33, 579)](paper/supplement/A178253-fixed-slice-33-579.md):
  exact computation with maximum 47 on this slice only, not a Lean theorem
  or a bound for every base of weight four.

Reproduce with Python 3.10 or later:

    python3 paper/supplement/A178253-fixed-bit-3-4.py
    python3 paper/supplement/A178253-fixed-slice-33-579.py --full

## Paper & Citation

- **Manuscript**: LaTeX source in [`paper/main.tex`](paper/main.tex) and compiled PDF in [`paper/oeis_a178253.pdf`](paper/oeis_a178253.pdf) (compiles cleanly with `pdflatex` or `tectonic`).
- **Permanent Concept DOI (Zenodo — always resolves to latest release)**: [`10.5281/zenodo.24886344`](https://doi.org/10.5281/zenodo.24886344)
