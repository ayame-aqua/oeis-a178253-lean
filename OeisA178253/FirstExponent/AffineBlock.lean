import OeisA178253.LacunaryOdious

/-!
Carry-free digit-weight lemma for separated affine blocks.
It proves the carry-free weight statement for a preassembled gap list.
The list-to-polynomial identity and numerical certificates are handled by other modules.
-/

namespace AffineBlockDraft

abbrev Block := ℕ × ℕ × ℕ

def nest (t : ℕ) : List Block → ℕ
  | [] => 0
  | (c, gap0, gapStep) :: xs =>
      c + 2 ^ (gap0 + gapStep * t) * nest t xs

def separated : List Block → Prop
  | [] => True
  | (c, gap0, _) :: xs => c < 2 ^ gap0 ∧ separated xs

def blockWeight : List Block → ℕ
  | [] => 0
  | (c, _, _) :: xs => (Nat.digits 2 c).sum + blockWeight xs

theorem weight_nest (t : ℕ) (xs : List Block) (hs : separated xs) :
    (Nat.digits 2 (nest t xs)).sum = blockWeight xs := by
  induction xs with
  | nil =>
    simp [nest, blockWeight]
  | cons x xs ih =>
    obtain ⟨c, gap0, gapStep⟩ := x
    change c < 2 ^ gap0 ∧ separated xs at hs
    have hg : gap0 ≤ gap0 + gapStep * t := by omega
    have hc : c < 2 ^ (gap0 + gapStep * t) :=
      lt_of_lt_of_le hs.1 (Nat.pow_le_pow_right (by decide : 0 < (2 : ℕ)) hg)
    simp only [nest, blockWeight]
    rw [LacunaryOdious.digits_two_add_pow_of_lt' hc, ih hs.2]

theorem weight_shift (k n : ℕ) :
    (Nat.digits 2 (2 ^ k * n)).sum = (Nat.digits 2 n).sum := by
  rcases eq_or_ne n 0 with rfl | hn
  · simp
  · exact LacunaryOdious.digits_two_pow_mul (Nat.pos_of_ne_zero hn)

theorem weight_shifted_nest
    (k t : ℕ) (xs : List Block) (hs : separated xs) :
    (Nat.digits 2 (2 ^ k * nest t xs)).sum = blockWeight xs := by
  rw [weight_shift, weight_nest t xs hs]

theorem stable (r s : ℕ) (xs : List Block) (hs : separated xs) :
    (Nat.digits 2 (nest r xs)).sum = (Nat.digits 2 (nest s xs)).sum := by
  rw [weight_nest r xs hs, weight_nest s xs hs]

end AffineBlockDraft


#print axioms AffineBlockDraft.weight_nest
#print axioms AffineBlockDraft.stable
