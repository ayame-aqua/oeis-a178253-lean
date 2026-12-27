import OeisA178253.FirstExponent.Spectrum
import OeisA178253.FirstExponent.PointWitnesses

/-! Existence of a point for each first exponent from 2 through 65.
The infinite-family conclusion remains restricted to 2 through 56. -/
namespace FirstExponentSpectrum

theorem points (q : Nat) (hlo : 2 ≤ q) (hhi : q ≤ 65) :
    ∃ y : Nat, y % 2 = 1 ∧ (Nat.digits 2 y).sum = 4 ∧
      (∀ n, 0 < n → n ≤ q → (Nat.digits 2 (y^n)).sum % 2 = (if n=q then 1 else 0)) := by
  by_cases h56 : q ≤ 56
  · obtain ⟨y, _, ho, hw, hp⟩ := Spectrum.all_families q hlo h56
    exact ⟨y 0, ho 0, hw 0, hp 0⟩
  · exact FirstExponentPoints.point_spectrum_weight4 q (by omega) hhi

end FirstExponentSpectrum
#print axioms FirstExponentSpectrum.points
