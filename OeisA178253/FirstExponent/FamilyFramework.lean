import OeisA178253.FirstExponent.FactoredChecker

namespace FamilyFramework
open SparseAffineDraft AffineGapBridgeDraft AffineBlockDraft FactoredChecker

structure Family where
  q : Nat
  T₀ : Nat
  B : Nat
  l : Nat
  d1 : Nat
  d2 : Nat
  d3 : Nat
  h1 : Nat
  h2 : Nat
  h3 : Nat
  p1 : Nat
  p2 : Nat
  p3 : Nat
deriving Repr

def Family.seed (f : Family) : List Term :=
  [(0,2^f.l),(f.d1,2^f.h1),(f.d2,2^f.h2),(f.d3,2^f.h3)]

def Family.y (f : Family) (t : Nat) : Nat :=
  1 + 2^(f.p1+f.d1*t) + 2^(f.p2+f.d2*t) + 2^(f.p3+f.d3*t)

def Family.valid (f : Family) : Prop :=
  f.h1 + f.T₀ * f.d1 = f.l + f.p1 ∧
  f.h2 + f.T₀ * f.d2 = f.l + f.p2 ∧
  f.h3 + f.T₀ * f.d3 = f.l + f.p3 ∧
  0 < f.p1 ∧ f.p1 < f.p2 ∧ f.p2 < f.p3 ∧
  f.d1 ≤ f.d2 ∧ f.d2 ≤ f.d3 ∧ 0 < f.d3

instance (f : Family) : Decidable f.valid := by
  unfold Family.valid
  infer_instance

theorem seed_eval (f : Family) (t : Nat) (h : f.valid) :
    evalTerms (2^(f.T₀+t)) f.seed = 2^f.l * f.y t := by
  rcases h with ⟨h1,h2,h3, _⟩
  have e1 : f.h1+(f.T₀+t)*f.d1 = f.l+(f.p1+f.d1*t) := by
    rw [Nat.add_mul, Nat.mul_comm t f.d1]
    omega
  have e2 : f.h2+(f.T₀+t)*f.d2 = f.l+(f.p2+f.d2*t) := by
    rw [Nat.add_mul, Nat.mul_comm t f.d2]
    omega
  have e3 : f.h3+(f.T₀+t)*f.d3 = f.l+(f.p3+f.d3*t) := by
    rw [Nat.add_mul, Nat.mul_comm t f.d3]
    omega
  simp only [Family.seed, Family.y, evalTerms, Nat.pow_zero, Nat.mul_one, Nat.add_zero, ← Nat.pow_mul, ← Nat.pow_add, e1, e2, e3]
  simp [Nat.pow_add, Nat.mul_add, Nat.add_assoc]

theorem parity (f : Family) (t n : Nat) (hv : f.valid)
    (hc : check f.seed f.q f.T₀ f.B = true)
    (hn : 0 < n) (hle : n ≤ f.q) :
    (Nat.digits 2 (f.y t ^ n)).sum % 2 = (if n=f.q then 1 else 0) := by
  have h := check_sound _ _ _ _ t n hc hn hle
  rw [seed_eval _ _ hv, Nat.mul_pow, ← Nat.pow_mul, weight_shift] at h
  exact h

theorem ordered (f : Family) (t : Nat) (hv : f.valid) :
    0 < f.p1+f.d1*t ∧ f.p1+f.d1*t < f.p2+f.d2*t ∧
      f.p2+f.d2*t < f.p3+f.d3*t := by
  rcases hv with ⟨_,_,_,h1,h2,h3,h4,h5,_⟩
  have e1 := Nat.mul_le_mul_right t h4
  have e2 := Nat.mul_le_mul_right t h5
  omega

theorem four_bits (a b c : Nat) (ha : 0<a) (hab : a<b) (hbc : b<c) :
    (Nat.digits 2 (1+2^a+2^b+2^c)).sum = 4 := by
  have e : 1+2^a+2^b+2^c =
      1+2^a*(1+2^(b-a)*(1+2^(c-b)*1)) := by
    simp only [Nat.mul_one, Nat.mul_add, ← Nat.pow_add]
    rw [show b-a+(c-b)=c-a by omega, show a+(b-a)=b by omega,
        show a+(c-a)=c by omega]
    omega
  rw [e, LacunaryOdious.digits_two_add_pow_of_lt' (by exact Nat.one_lt_two_pow (by omega : a ≠ 0)),
    LacunaryOdious.digits_two_add_pow_of_lt' (by exact Nat.one_lt_two_pow (by omega : b-a ≠ 0)),
    LacunaryOdious.digits_two_add_pow_of_lt' (by exact Nat.one_lt_two_pow (by omega : c-b ≠ 0))]
  decide

theorem y_four (f : Family) (t : Nat) (hv : f.valid) :
    (Nat.digits 2 (f.y t)).sum = 4 := by
  obtain ⟨h1,h2,h3⟩ := ordered f t hv
  exact four_bits _ _ _ h1 h2 h3

theorem pow_even (a : Nat) (ha : 0 < a) : (2^a : Nat) % 2 = 0 := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt ha)
  rw [Nat.pow_succ, Nat.mul_mod]
  simp

theorem y_odd (f : Family) (t : Nat) (hv : f.valid) : f.y t % 2 = 1 := by
  obtain ⟨h1,h2,h3⟩ := ordered f t hv
  have b := pow_even _ (by omega : 0 < f.p2+f.d2*t)
  have c := pow_even _ (by omega : 0 < f.p3+f.d3*t)
  have a := pow_even _ h1
  unfold Family.y
  omega

theorem y_strictMono (f : Family) (hv : f.valid) : StrictMono f.y := by
  intro x y hxy
  have h1 := Nat.mul_le_mul_left f.d1 (Nat.le_of_lt hxy)
  have h2 := Nat.mul_le_mul_left f.d2 (Nat.le_of_lt hxy)
  have h3 := Nat.mul_lt_mul_of_pos_left hxy hv.2.2.2.2.2.2.2.2
  have e1 := Nat.pow_le_pow_right (by decide : 0 < (2:Nat)) (Nat.add_le_add_left h1 f.p1)
  have e2 := Nat.pow_le_pow_right (by decide : 0 < (2:Nat)) (Nat.add_le_add_left h2 f.p2)
  have e3 := Nat.pow_lt_pow_right (by decide : 1 < (2:Nat)) (Nat.add_lt_add_left h3 f.p3)
  unfold Family.y
  omega

end FamilyFramework
#print axioms FamilyFramework.parity
#print axioms FamilyFramework.y_four
#print axioms FamilyFramework.y_odd
#print axioms FamilyFramework.y_strictMono
