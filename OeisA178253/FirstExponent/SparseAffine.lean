import Lean

/-!
Sparse coefficient recurrence and evaluation semantics.
This file concerns coefficient evaluation, not bit weight or any numerical data row.
The merge by degree has a fuel parameter and an exact, slower fallback.
-/

namespace SparseAffineDraft

abbrev Term := Nat × Nat

def evalTerms (x : Nat) : List Term → Nat
  | [] => 0
  | (d, c) :: xs => c * x ^ d + evalTerms x xs

def shiftTerms (d c : Nat) : List Term → List Term
  | [] => []
  | (e, a) :: xs => (e + d, a * c) :: shiftTerms d c xs

theorem eval_append (x : Nat) (xs ys : List Term) :
    evalTerms x (xs ++ ys) = evalTerms x xs + evalTerms x ys := by
  induction xs with
  | nil => simp [evalTerms]
  | cons p ps ih =>
    rcases p with ⟨d, c⟩
    simp [evalTerms, ih, Nat.add_assoc]

theorem eval_shift (x d c : Nat) (xs : List Term) :
    evalTerms x (shiftTerms d c xs) = c * x ^ d * evalTerms x xs := by
  induction xs with
  | nil => simp [shiftTerms, evalTerms]
  | cons p ps ih =>
    rcases p with ⟨e, a⟩
    simp only [shiftTerms, evalTerms, Nat.pow_add, ih]
    simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

-- On sorted streams, consumes at least one input element per successor case.
-- The fuel-zero append preserves evaluation even if called with insufficient fuel.
def mergeFuel : Nat → List Term → List Term → List Term
  | 0, xs, ys => xs ++ ys
  | _ + 1, [], ys => ys
  | _ + 1, p :: ps, [] => p :: ps
  | fuel + 1, (d, c) :: ps, (e, a) :: qs =>
    if d < e then (d, c) :: mergeFuel fuel ps ((e, a) :: qs)
    else if e < d then (e, a) :: mergeFuel fuel ((d, c) :: ps) qs
    else (d, c + a) :: mergeFuel fuel ps qs

theorem eval_mergeFuel (x fuel : Nat) (xs ys : List Term) :
    evalTerms x (mergeFuel fuel xs ys) = evalTerms x xs + evalTerms x ys := by
  induction fuel generalizing xs ys with
  | zero => simpa only [mergeFuel] using eval_append x xs ys
  | succ fuel ih =>
    cases xs with
    | nil => simp [mergeFuel, evalTerms]
    | cons p ps =>
      rcases p with ⟨d, c⟩
      cases ys with
      | nil => simp [mergeFuel, evalTerms]
      | cons q qs =>
        rcases q with ⟨e, a⟩
        by_cases h : d < e
        · simp only [mergeFuel, if_pos h, evalTerms, ih]
          simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]
        · by_cases h' : e < d
          · simp only [mergeFuel, if_neg h, if_pos h', evalTerms, ih]
            simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]
          · have he : e = d := by omega
            subst e
            simp only [mergeFuel, Nat.lt_irrefl, if_false, evalTerms, ih]
            simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

def mergeTerms (xs ys : List Term) : List Term :=
  mergeFuel (xs.length + ys.length) xs ys

def multiplyBy : List Term → List Term → List Term
  | [], _ => []
  | (d, c) :: ps, xs => mergeTerms (shiftTerms d c xs) (multiplyBy ps xs)

theorem eval_multiplyBy (x : Nat) (base xs : List Term) :
    evalTerms x (multiplyBy base xs) = evalTerms x base * evalTerms x xs := by
  induction base with
  | nil => simp [multiplyBy, evalTerms]
  | cons h ps ih =>
    rcases h with ⟨d, c⟩
    simp only [multiplyBy, mergeTerms, eval_mergeFuel, eval_shift, ih, evalTerms]
    simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

def coefficientPower (base : List Term) : Nat → List Term
  | 0 => [(0, 1)]
  | n + 1 => multiplyBy base (coefficientPower base n)

theorem eval_coefficientPower (x : Nat) (base : List Term) (n : Nat) :
    evalTerms x (coefficientPower base n) = evalTerms x base ^ n := by
  induction n with
  | zero => simp [coefficientPower, evalTerms]
  | succ n ih =>
    simp only [coefficientPower, eval_multiplyBy, ih, Nat.pow_succ]
    simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

-- The already formalized q=2 family, at T=3+t with X=2^t.
def q2Seed : List Term :=
  [(0,1), (1,8), (2,32), (5,32768)]

theorem q2_square_data :
    coefficientPower q2Seed 2 =
      [(0,1), (1,16), (2,128), (3,512), (4,1024),
       (5,65536), (6,524288), (7,2097152), (10,1073741824)] := by
  decide

theorem q2_seed_eval (x : Nat) :
    evalTerms x (coefficientPower q2Seed 2) =
      (1 + 8*x + 32*x^2 + 32768*x^5)^2 := by
  rw [eval_coefficientPower]
  simp [q2Seed, evalTerms] <;> simp [Nat.mul_add, Nat.add_mul, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

end SparseAffineDraft

#print axioms SparseAffineDraft.eval_coefficientPower
#print axioms SparseAffineDraft.q2_square_data
#print axioms SparseAffineDraft.q2_seed_eval
