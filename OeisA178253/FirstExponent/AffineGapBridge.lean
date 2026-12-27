import OeisA178253.FirstExponent.SparseAffine

/-!
Bridge from sparse coefficient recurrence to affine gap nesting.
The proof uses no additional axioms beyond propext and Quot.sound.
The final weight theorem is in the existing variable-gap module, not here.
-/

namespace AffineGapBridgeDraft

open SparseAffineDraft

abbrev Block := Nat × Nat × Nat   -- core, gap at t=0, gap slope
abbrev Start := Nat × Nat × Nat   -- absolute start at t=0, slope, core
abbrev Factored := Nat × Nat × Nat -- degree, extracted power of two, core

def nestCore (t : Nat) : List Block → Nat
  | [] => 0
  | (c, g, v) :: xs => c + 2 ^ (g + v*t) * nestCore t xs

def decode (s v : Nat) : List Block → List Start
  | [] => []
  | (c, g, k) :: xs => (s,v,c) :: decode (s+g) (v+k) xs

def evalStarts (t : Nat) : List Start → Nat
  | [] => 0
  | (s,v,c) :: xs => c * 2 ^ (s+v*t) + evalStarts t xs

theorem eval_decode (t s v : Nat) (rows : List Block) :
    evalStarts t (decode s v rows) = 2^(s+v*t) * nestCore t rows := by
  induction rows generalizing s v with
  | nil => simp [decode, evalStarts, nestCore]
  | cons r rs ih =>
    rcases r with ⟨c,g,k⟩
    have he : s+g+(v+k)*t = (s+v*t)+(g+k*t) := by
      rw [Nat.add_mul]
      omega
    simp only [decode, evalStarts, nestCore, ih, he, Nat.pow_add, Nat.mul_add]
    simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

def terms : List Factored → List Term
  | [] => []
  | (d,l,c) :: xs => (d, 2^l*c) :: terms xs

def starts (T₀ : Nat) : List Factored → List Start
  | [] => []
  | (d,l,c) :: xs => (d*T₀+l,d,c) :: starts T₀ xs

theorem eval_starts (T₀ t : Nat) (fs : List Factored) :
    evalStarts t (starts T₀ fs) = evalTerms (2^(T₀+t)) (terms fs) := by
  induction fs with
  | nil => simp [starts, terms, evalStarts, evalTerms]
  | cons r rs ih =>
    rcases r with ⟨d,l,c⟩
    have he : d*T₀+l+d*t = l+(T₀+t)*d := by
      rw [Nat.add_mul, Nat.mul_comm T₀ d, Nat.mul_comm t d]
      omega
    simp only [starts, terms, evalStarts, evalTerms, ih, he, Nat.pow_add, Nat.pow_mul]
    simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem evaluate_power_as_nest
    (base : List Term) (n T₀ t s v : Nat) (fs : List Factored) (rows : List Block)
    (hc : terms fs = coefficientPower base n)
    (hg : decode s v rows = starts T₀ fs) :
    evalTerms (2^(T₀+t)) base ^ n = 2^(s+v*t) * nestCore t rows := by
  rw [← eval_coefficientPower, ← hc, ← eval_starts, ← hg, eval_decode]

-- At the existing q=2 threshold the seed has coefficients 1,8,32,32768.
def q2Factors : List Factored :=
  [(0,0,1),(1,4,1),(2,7,1),(3,9,1),(4,10,1),
   (5,16,1),(6,19,1),(7,21,1),(10,30,1)]

def q2Gaps : List Block :=
  [(1,4,1),(1,3,1),(1,2,1),(1,1,1),(1,6,1),
   (1,3,1),(1,2,1),(1,9,3),(1,1,0)]

theorem q2_bridge (t : Nat) :
    evalTerms (2^t) q2Seed ^ 2 = nestCore t q2Gaps := by
  simpa using evaluate_power_as_nest q2Seed 2 0 t 0 0 q2Factors q2Gaps
    (by decide) (by decide)

end AffineGapBridgeDraft

#print axioms AffineGapBridgeDraft.eval_decode
#print axioms AffineGapBridgeDraft.evaluate_power_as_nest
#print axioms AffineGapBridgeDraft.q2_bridge
