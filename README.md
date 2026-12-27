# Odious Powers of Evil Numbers (OEIS A178253) — Lean 4 Formalization

[![Lean 4 Verification](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24886344.svg)](https://doi.org/10.5281/zenodo.24886344)

Companion Lean 4 formalization and LaTeX manuscript for:

> **Odious Powers of Evil Numbers: Lacunary Asymptotics and Mechanized Classification of Weight-4 Bases**  
> Lewis Tang (`ayameaqua.lewis.tang@gmail.com`)

## Verified Theorems

The manuscript theorems in the table below compile under Lean `v4.33.1` with `autoImplicit = false`, `relaxedAutoImplicit = false`, **zero `sorry`s**, and standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

| Paper Result | Lean Module | Declaration |
| :--- | :--- | :--- |
| Lemma 2 (Separated block sums) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.digits_two_sum_separated` |
| Theorem 6 ($k \equiv 2 \pmod 4$, $a(n) = 2$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_two_mod_four_square_odious` |
| $S_4$-involution parity & minimality of $m=24$ | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.G4_even_of_not_dvd`, `G4_mod_two_four_mul`, `G4_even_lt_24`, `G4_odd_24` |
| Theorem 7 (Lacunary weight-4 exact $a(y)=24$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_four_exact_24` |
| Theorem 8 (Unconditional weight-4, $y \not\equiv 1 \pmod 8$) | `OeisA178253/Weight4Odious.lean` | `Weight4Odious.weight_four_not_one_mod_eight`, `weight_four_even_shift` |

## First-exponent research supplement

The additional Lean modules under `OeisA178253/FirstExponent/` establish results beyond the current manuscript. For an odd natural number with exactly four binary ones, the first exponent is the least positive power whose binary weight is odd.

| Result | Declaration | Verification scope |
| :--- | :--- | :--- |
| Infinitely many bases for each first exponent 2–16 | `Spectrum.kernel_all_families` | Standard axioms only |
| Infinitely many bases for each first exponent 2–55 | `Spectrum.all_families` | Standard axioms plus native computation for 17–55 |
| One base for each first exponent 56–61 | `FirstExponentPoints.point_spectrum_weight4` | Native computation for finite witnesses |
| One base for each first exponent 2–61 | `FirstExponentSpectrum.points` | Combines the preceding results |

The coefficient recurrence, carry-free separation lemmas, normalization, and checker soundness are proved in Lean. Larger numerical decisions use `decide +native`, which adds generated compiler-backed axioms; they are **not** standard-axioms-only kernel computations. The point module also checks the exact terminal binary weights for exponents 56–61. The files contain no `sorry`. The two prior manuscript modules are unchanged.

The supplement establishes existence, not a global upper bound or impossibility for larger first exponents. It does not assert infinite families for 56–61 or a historical priority claim. The separate computational supplement in PR #2 covers the same 54 families and four of the six finite witnesses.

## Reproducing the Verification

Install [elan](https://github.com/leanprover/elan), then run:

```bash
lake exe cache get
ulimit -s 65536  # optional on POSIX systems for the larger checkers
lake build
```

The original modules are quick to compile; the first-exponent supplement takes several minutes after the Mathlib cache is downloaded. The spectrum and point modules print their axiom dependencies during the build.

## Paper & Citation

- **Manuscript**: LaTeX source in [`paper/main.tex`](paper/main.tex) and compiled PDF in [`paper/oeis_a178253.pdf`](paper/oeis_a178253.pdf) (compiles cleanly with `pdflatex` or `tectonic`).
- **Permanent Concept DOI (Zenodo — always resolves to latest release)**: [`10.5281/zenodo.24886344`](https://doi.org/10.5281/zenodo.24886344)
