import OeisA178253.FirstExponent.AffineGapBridge

namespace AutoGaps
open SparseAffineDraft AffineGapBridgeDraft

def unfactored : List Term → List Factored
  | [] => []
  | (d,c) :: xs => (d,0,c) :: unfactored xs

theorem terms_unfactored (xs : List Term) : terms (unfactored xs) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rcases x with ⟨d,c⟩
    simp [unfactored, terms, ih]

-- A generated certificate. The decode equality is checked, so subtraction
-- truncation, unsorted input, or an accidental malformed list is not trusted.
def gaps (T₀ B : Nat) : List Term → List Block
  | [] => []
  | [(_,c)] => [(c,B,0)]
  | (d,c)::(e,a)::xs => (c,(e-d)*T₀,e-d)::gaps T₀ B ((e,a)::xs)

def powerGaps (base : List Term) (n T₀ B : Nat) : List Block :=
  gaps T₀ B (coefficientPower base n)

theorem eval_generated (base : List Term) (n T₀ B t : Nat)
    (h : decode 0 0 (powerGaps base n T₀ B) =
      starts T₀ (unfactored (coefficientPower base n))) :
    evalTerms (2^(T₀+t)) base ^ n = nestCore t (powerGaps base n T₀ B) := by
  simpa using evaluate_power_as_nest base n T₀ t 0 0
    (unfactored (coefficientPower base n)) (powerGaps base n T₀ B)
    (terms_unfactored _) h

theorem generated_q2 (t : Nat) :
    evalTerms (2^(32+t)) q2Seed ^ 2 = nestCore t (powerGaps q2Seed 2 32 32) := by
  exact eval_generated _ _ _ _ _ (by decide)

end AutoGaps

#print axioms AutoGaps.eval_generated
#print axioms AutoGaps.generated_q2
