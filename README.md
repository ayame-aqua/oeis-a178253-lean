# Odious Powers of Evil Numbers (OEIS A178253) — Lean 4 Formalization

[![Lean 4 Verification](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24886344.svg)](https://doi.org/10.5281/zenodo.24886344)

Companion Lean 4 formalization and LaTeX manuscript for:

> **Odious Powers of Evil Numbers: Lacunary Exponents and Three Residue Classes at Weight Four**
> Lewis Tang (`ayameaqua.lewis.tang@gmail.com`)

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

For an odd positive integer $y$ with exactly four ones in binary, let $q(y)$ be the least positive integer $m$ for which $y^m$ has odd binary weight, when such an exponent exists.

The [Lean supplement](OeisA178253/FirstExponent/) proves that **every first exponent from 2 through 65 occurs**. It also proves that **each exponent from 2 through 56, and 61, occurs infinitely often**. For 57–60 and 62–65, the current Lean results give individual examples. Whether 65 is a global upper bound for all weight-four bases remains open in this formalization.

| Result | Declaration | Verification scope |
| :--- | :--- | :--- |
| Infinitely many bases for each first exponent 2–16 | `Spectrum.kernel_all_families` | Standard axioms only |
| Infinitely many bases for each first exponent 2–56 | `Spectrum.all_families` | Native computation for 17–56 |
| Infinitely many bases with first exponent 61 | `LateFamilies.exact61_tail`, `LateFamilies.infinite61` | Explicit family and strict monotonicity, using native computation |
| A witness for each first exponent 56–65 | `FirstExponentPoints.point_spectrum_weight4` | Native computation for finite witnesses |
| A witness for each first exponent 2–65 | `FirstExponentSpectrum.points` | Combines `Spectrum.all_families` with the finite witnesses |

Lean proves the coefficient recurrence, carry-free separation lemmas, normalization and checker soundness. Larger numerical decisions use `decide +native` and rely on generated compiler-backed axioms. The supplement contains no `sorry`. The two manuscript modules are unchanged.

### Explicit infinite families

The triples below give the positive set-bit positions of $y=1+2^a+2^b+2^c$. Each formula holds for every integer $T$ in the indicated range.

| First exponent | $(a,b,c)$ | Range | Terminal weight from JavaScript replay |
| :--- | :--- | :--- | ---: |
| 56 | `(64T+20, 183T+53, 493T+149)` | `T ≥ 221` | 930,541 |
| 61 | `(32T+22, 89T+46, 136T+80)` | `T ≥ 518` | 913,393 |

[LateFamilies.lean](OeisA178253/FirstExponent/LateFamilies.lean) proves the first-exponent statement for the entire 61 family. The [independent replay](paper/supplement/A178253-affine-61.js) also computes the exact terminal weight of 913,393.

### Finite witnesses through 65

[PointWitnesses.lean](OeisA178253/FirstExponent/PointWitnesses.lean) checks the exact terminal binary weights for first exponents 56–65. For each example below, all positive powers before the indicated exponent have even binary weight.

| First exponent | Positive set-bit positions | Terminal weight |
| :--- | :--- | ---: |
| 62 | (16310, 45347, 69304) | 942,627 |
| 63 | (16214, 45080, 68896) | 987,907 |
| 64 | (16406, 45614, 69712) | 1,004,135 |
| 65 | (16342, 45436, 69440) | 1,049,079 |
| 65 | (16374, 45525, 69576) | 1,049,061 |

For the two examples with first exponent 65, `FirstExponentPoints.exact65a` and `FirstExponentPoints.exact65b` prove oddness, binary weight four and the first exponent. The corresponding `terminalWeight65a` and `terminalWeight65b` theorems give the exact final weights.

Run both independent checks from the repository root with Node.js 18 or later.

```bash
node paper/supplement/A178253-affine-61.js
node paper/supplement/A178253-points-62-65.js
```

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
