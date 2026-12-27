import OeisA178253.FirstExponent.Spectrum

/-! Late affine families. The separated-block checker is sound in Lean;
large finite coefficient checks use native computation. -/
namespace LateFamilies
open FamilyFramework FactoredChecker
set_option maxRecDepth 1000000
set_option maxHeartbeats 0

/-- For T = 518 + t, the positive bit positions are
32*T+22, 89*T+46, 136*T+80. -/
def f61 : Family := ⟨61,518,6000,0,32,89,136,22,46,80,16598,46148,70528⟩
theorem valid61 : f61.valid := by decide
theorem check61 : check f61.seed f61.q f61.T₀ f61.B = true := by decide +native

def y61 (T : Nat) : Nat :=
  1 + 2^(32*T+22) + 2^(89*T+46) + 2^(136*T+80)

theorem y61_eq (T : Nat) (hT : 518 ≤ T) :
    y61 T = f61.y (T-518) := by
  unfold y61 Family.y
  change 1 + 2^(32*T+22) + 2^(89*T+46) + 2^(136*T+80) =
    1 + 2^(16598+32*(T-518)) + 2^(46148+89*(T-518)) + 2^(70528+136*(T-518))
  rw [show 32*T+22 = 16598+32*(T-518) by omega,
    show 89*T+46 = 46148+89*(T-518) by omega,
    show 136*T+80 = 70528+136*(T-518) by omega]

theorem exact61_tail (T : Nat) (hT : 518 ≤ T) :
    y61 T % 2 = 1 ∧ (Nat.digits 2 (y61 T)).sum = 4 ∧
      (∀ n, 0 < n → n ≤ 61 → (Nat.digits 2 (y61 T ^ n)).sum % 2 =
        (if n=61 then 1 else 0)) := by
  rw [y61_eq T hT]
  refine ⟨y_odd f61 (T-518) valid61, y_four f61 (T-518) valid61, ?_⟩
  intro n hn hle
  exact parity f61 (T-518) n valid61 check61 hn hle

theorem infinite61 :
    ∃ y : Nat → Nat, StrictMono y ∧ (∀ t, y t % 2 = 1) ∧
      (∀ t, (Nat.digits 2 (y t)).sum = 4) ∧
      (∀ t n, 0 < n → n ≤ 61 → (Nat.digits 2 (y t ^ n)).sum % 2 =
        (if n=61 then 1 else 0)) := by
  refine ⟨f61.y, y_strictMono f61 valid61, fun t => y_odd f61 t valid61,
    fun t => y_four f61 t valid61, ?_⟩
  intro t n hn hle
  exact parity f61 t n valid61 check61 hn hle

end LateFamilies
#print axioms LateFamilies.exact61_tail
#print axioms LateFamilies.infinite61
