# Odious Powers of Evil Numbers (OEIS A178253) — Lean 4 Formalization

[![Lean 4 Verification](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml/badge.svg)](https://github.com/ayame-aqua/oeis-a178253-lean/actions/workflows/lean.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24886344.svg)](https://doi.org/10.5281/zenodo.24886344)

Companion Lean 4 formalization and LaTeX manuscript for:

> **Odious Powers of Evil Numbers: Lacunary Exponents and Three Residue Classes at Weight Four**
> Lewis Tang (`ayameaqua.lewis.tang@gmail.com`)

## Verified Theorems

All proofs compile under Lean `v4.33.1` with `autoImplicit = false`, `relaxedAutoImplicit = false`, **zero `sorry`s**, and standard axioms only (`propext`, `Classical.choice`, `Quot.sound`).

| Paper Result | Lean Module | Declaration |
| :--- | :--- | :--- |
| Separated block sums | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.digits_two_sum_separated` |
| Square for separated bases ($k \equiv 2 \pmod 4$, $a(n) = 2$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_two_mod_four_square_odious` |
| $S_4$-involution parity & minimality of $m=24$ | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.G4_even_of_not_dvd`, `G4_mod_two_four_mul`, `G4_even_lt_24`, `G4_odd_24` |
| Explicit gaps (Lacunary weight-4 exact $a(y)=24$) | `OeisA178253/LacunaryOdious.lean` | `LacunaryOdious.lacunary_weight_four_exact_24` |
| Existence (Unconditional weight-4, $y \not\equiv 1 \pmod 8$) | `OeisA178253/Weight4Odious.lean` | `Weight4Odious.weight_four_not_one_mod_eight`, `weight_four_even_shift` |

## Reproducing the Verification

Install [elan](https://github.com/leanprover/elan), then run:

```bash
lake exe cache get
lake build
```

Both modules compile in ~30 seconds total once the Mathlib cache is downloaded.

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
