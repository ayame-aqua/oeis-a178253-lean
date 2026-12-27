import OeisA178253.FirstExponent.AutoGaps
import OeisA178253.FirstExponent.AffineBlock

namespace VerifiedChecker

open SparseAffineDraft AffineGapBridgeDraft AutoGaps AffineBlockDraft

theorem core_eq_nest (t : Nat) (xs : List AffineBlockDraft.Block) :
    nestCore t xs = nest t xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rcases x with ⟨c,g,v⟩
    simp [nestCore, nest, ih]

def isSeparated : List AffineBlockDraft.Block → Bool
  | [] => true
  | (c,g,_)::xs => decide (c < 2^g) && isSeparated xs

theorem separated_of_check (xs : List AffineBlockDraft.Block)
    (h : isSeparated xs = true) : separated xs := by
  induction xs with
  | nil => trivial
  | cons x xs ih =>
    rcases x with ⟨c,g,v⟩
    simp only [isSeparated, Bool.and_eq_true, decide_eq_true_eq] at h
    exact ⟨h.1, ih h.2⟩

def powerCheck (base : List Term) (n T₀ B parity : Nat) : Bool :=
  let coeffs := coefficientPower base n
  let rows := gaps T₀ B coeffs
  decide (decode 0 0 rows = starts T₀ (unfactored coeffs)) &&
    isSeparated rows && decide (blockWeight rows % 2 = parity)

theorem powerCheck_sound (base : List Term) (n T₀ B parity t : Nat)
    (h : powerCheck base n T₀ B parity = true) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) base ^ n)).sum % 2 = parity := by
  simp only [powerCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  have he := eval_generated base n T₀ B t h.1.1
  rw [he, core_eq_nest]
  change (Nat.digits 2 (nest t (gaps T₀ B (coefficientPower base n)))).sum % 2 = parity
  rw [weight_nest _ _ (separated_of_check _ h.1.2)]
  exact h.2

def prefixCheck (base : List Term) (q T₀ B : Nat) : Bool :=
  (List.range q).all (fun n => powerCheck base n.succ T₀ B (if n.succ = q then 1 else 0))

theorem prefixCheck_sound (base : List Term) (q T₀ B t n : Nat)
    (h : prefixCheck base q T₀ B = true) (hn : 0 < n) (hle : n ≤ q) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) base ^ n)).sum % 2 =
      (if n = q then 1 else 0) := by
  have hm : n-1 ∈ List.range q := List.mem_range.mpr (by omega)
  have hp := List.all_eq_true.mp h (n-1) hm
  have he : (n-1).succ = n := by omega
  rw [he] at hp
  exact powerCheck_sound _ _ _ _ _ _ hp

theorem q2_check : prefixCheck q2Seed 2 32 32 = true := by decide

theorem q2_checked_all (t n : Nat) (hn : 0 < n) (hle : n ≤ 2) :
    (Nat.digits 2 (evalTerms (2^(32+t)) q2Seed ^ n)).sum % 2 =
      (if n = 2 then 1 else 0) :=
  prefixCheck_sound _ _ _ _ _ _ q2_check hn hle

end VerifiedChecker

#print axioms VerifiedChecker.powerCheck_sound
#print axioms VerifiedChecker.prefixCheck_sound
#print axioms VerifiedChecker.q2_checked_all
