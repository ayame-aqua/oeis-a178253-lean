import OeisA178253.FirstExponent.VerifiedChecker

namespace FastChecker
open SparseAffineDraft AffineGapBridgeDraft AutoGaps AffineBlockDraft VerifiedChecker

def fastSep : List AffineBlockDraft.Block → Bool
  | [] => true
  | (c,g,_)::xs => (c == 0 || decide (c.log2 < g)) && fastSep xs

theorem fastSep_sound (rows : List AffineBlockDraft.Block) (h : fastSep rows = true) :
    separated rows := by
  induction rows with
  | nil => trivial
  | cons x xs ih =>
    rcases x with ⟨c,g,v⟩
    simp only [fastSep, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at h
    refine ⟨?_, ih h.2⟩
    rcases h.1 with hc | hc
    · subst c
      positivity
    · by_cases hz : c = 0
      · subst c
        positivity
      · exact (Nat.log2_lt hz).mp hc

def chunkWeight (c : Nat) : Nat :=
  if h : c = 0 then 0
  else (Nat.digits 2 (c % 2^60)).sum + chunkWeight (c / 2^60)
termination_by c
decreasing_by exact Nat.div_lt_self (Nat.pos_of_ne_zero h) (by decide)

theorem chunkWeight_eq (c : Nat) : chunkWeight c = (Nat.digits 2 c).sum := by
  induction c using Nat.strong_induction_on with
  | h c ih =>
    rw [chunkWeight]
    split
    · subst c
      simp
    · rename_i hc
      rw [ih _ (Nat.div_lt_self (Nat.pos_of_ne_zero hc) (by decide))]
      have he : c % 2^60 + 2^60 * (c / 2^60) = c := Nat.mod_add_div _ _
      rw [← LacunaryOdious.digits_two_add_pow_of_lt' (Nat.mod_lt c (by decide : 0 < 2^60)), he]

def fastWeight : List AffineBlockDraft.Block → Nat
  | [] => 0
  | (c,_,_)::xs => chunkWeight c + fastWeight xs

theorem fastWeight_eq (rows : List AffineBlockDraft.Block) : fastWeight rows = blockWeight rows := by
  induction rows with
  | nil => rfl
  | cons x xs ih =>
    rcases x with ⟨c,g,v⟩
    simp [fastWeight, blockWeight, chunkWeight_eq, ih]

def termsCheck (cs : List Term) (T₀ B parity : Nat) : Bool :=
  let rows := gaps T₀ B cs
  decide (decode 0 0 rows = starts T₀ (unfactored cs)) &&
    fastSep rows && decide (fastWeight rows % 2 = parity)

theorem termsCheck_sound (cs : List Term) (T₀ B parity t : Nat)
    (h : termsCheck cs T₀ B parity = true) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) cs)).sum % 2 = parity := by
  simp only [termsCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  have he := eval_decode t 0 0 (gaps T₀ B cs)
  rw [h.1.1, eval_starts, terms_unfactored] at he
  simp only [Nat.zero_mul, Nat.add_zero, pow_zero, one_mul] at he
  rw [he, core_eq_nest, weight_nest _ _ (fastSep_sound _ h.1.2), ← fastWeight_eq]
  exact h.2

def run (base : List Term) (T₀ B : Nat) : Nat → List Term → Bool
  | 0, _ => true
  | r+1, cs =>
    let next := multiplyBy base cs
    termsCheck next T₀ B (if r = 0 then 1 else 0) && run base T₀ B r next

theorem run_sound (base : List Term) (T₀ B t : Nat) (r : Nat) (cs : List Term) (start k : Nat)
    (h : run base T₀ B r cs = true)
    (hc : evalTerms (2^(T₀+t)) cs = evalTerms (2^(T₀+t)) base ^ start)
    (hk : 0 < k) (hle : k ≤ r) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) base ^ (start+k))).sum % 2 =
        (if k = r then 1 else 0) := by
  induction r generalizing cs start k with
  | zero => omega
  | succ r ih =>
    simp only [run, Bool.and_eq_true] at h
    have hn : evalTerms (2^(T₀+t)) (multiplyBy base cs) =
        evalTerms (2^(T₀+t)) base ^ (start+1) := by
      rw [eval_multiplyBy, hc, Nat.pow_succ, Nat.mul_comm]
    by_cases h1 : k = 1
    · subst k
      have hp := termsCheck_sound _ T₀ B _ t h.1
      rw [hn] at hp
      simpa [show (1 = r+1) ↔ r = 0 by omega] using hp
    · have hp := ih _ (start+1) (k-1) h.2 hn (by omega) (by omega)
      rw [show start+1+(k-1)=start+k by omega] at hp
      simpa [show (k-1=r) ↔ k=r+1 by omega] using hp

def check (base : List Term) (q T₀ B : Nat) : Bool :=
  run base T₀ B q [(0,1)]

theorem check_sound (base : List Term) (q T₀ B t n : Nat)
    (h : check base q T₀ B = true) (hn : 0 < n) (hle : n ≤ q) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) base ^ n)).sum % 2 =
      (if n=q then 1 else 0) := by
  simpa using run_sound base T₀ B t q [(0,1)] 0 n h (by simp [evalTerms]) hn hle

theorem check_q2 : check q2Seed 2 32 32 = true := by decide +kernel

end FastChecker

#print axioms FastChecker.check_sound
#print axioms FastChecker.check_q2
