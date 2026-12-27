import OeisA178253.FirstExponent.FastChecker
namespace FactoredChecker
open SparseAffineDraft AffineGapBridgeDraft AutoGaps AffineBlockDraft VerifiedChecker FastChecker

def factored : List Term → List Factored
  | [] => []
  | (d,c)::xs =>
    let l := (c - (c &&& (c-1))).log2
    (d,l,c >>> l) :: factored xs

def gapStarts (B : Nat) : List Start → List AffineBlockDraft.Block
  | [] => []
  | [(_,_,c)] => [(c,B,0)]
  | (s,v,c)::(s',v',c')::xs => (c,s'-s,v'-v)::gapStarts B ((s',v',c')::xs)

def termCheck (cs : List Term) (T₀ B parity : Nat) : Bool :=
  let fs := factored cs
  let ss := starts T₀ fs
  let rows := gapStarts B ss
  let (s,v) := match ss with | [] => (0,0) | (s,v,_)::_ => (s,v)
  decide (terms fs = cs) &&
    decide (decode s v rows = ss) &&
    fastSep rows && decide (fastWeight rows % 2 = parity)

theorem termCheck_sound (cs : List Term) (T₀ B parity t : Nat)
    (h : termCheck cs T₀ B parity = true) :
    (Nat.digits 2 (evalTerms (2^(T₀+t)) cs)).sum % 2 = parity := by
  simp only [termCheck, Bool.and_eq_true, decide_eq_true_eq] at h
  generalize hs : starts T₀ (factored cs) = ss at h
  cases ss with
  | nil =>
    simp only at h
    have he := eval_decode t 0 0 (gapStarts B [])
    rw [h.1.1.2, ← hs, eval_starts, h.1.1.1] at he
    rw [he, hs, core_eq_nest, weight_shifted_nest _ _ _ (fastSep_sound _ h.1.2), ← fastWeight_eq]
    exact h.2
  | cons x xs =>
    rcases x with ⟨s,v,c⟩
    simp only at h
    have he := eval_decode t s v (gapStarts B ((s,v,c)::xs))
    rw [h.1.1.2, ← hs, eval_starts, h.1.1.1] at he
    rw [he, hs, core_eq_nest, weight_shifted_nest _ _ _ (fastSep_sound _ h.1.2), ← fastWeight_eq]
    exact h.2

def run (base : List Term) (T₀ B : Nat) : Nat → List Term → Bool
  | 0, _ => true
  | r+1, cs =>
    let next := multiplyBy base cs
    termCheck next T₀ B (if r = 0 then 1 else 0) && run base T₀ B r next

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
      have hp := termCheck_sound _ T₀ B _ t h.1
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

theorem check_q2 : check q2Seed 2 0 1 = true := by decide +kernel

end FactoredChecker

#print axioms FactoredChecker.check_sound
#print axioms FactoredChecker.check_q2
