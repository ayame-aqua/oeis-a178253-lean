import OeisA178253.FirstExponent.FamilyFramework

/-! Whole-integer witnesses, not an affine-family proof.
The generic checker soundness is proved; finite row checks use native computation. -/
namespace FirstExponentPoints

def byteTable : Array Nat :=
  Array.ofFn (fun i : Fin (2^8) => (Nat.digits 2 i.val).sum)

def byteWeight (n : Nat) : Nat :=
  if h : n < 2^8 then byteTable[n]'(by simpa [byteTable] using h)
  else FastChecker.chunkWeight n

theorem byteWeight_eq (n : Nat) : byteWeight n = (Nat.digits 2 n).sum := by
  unfold byteWeight
  split
  · simp [byteTable]
  · exact FastChecker.chunkWeight_eq _

def leafWeight : Nat → Nat → Nat
  | 0, n => byteWeight n
  | d+1, n => byteWeight (n % 2^8) + leafWeight d (n / 2^8)

theorem leafWeight_eq (d n : Nat) : leafWeight d n = (Nat.digits 2 n).sum := by
  induction d generalizing n with
  | zero => exact byteWeight_eq _
  | succ d ih =>
    rw [leafWeight, byteWeight_eq, ih, ← LacunaryOdious.digits_two_add_pow_of_lt'
      (Nat.mod_lt n (by decide : 0 < (2:Nat)^8)), Nat.mod_add_div]

def balancedWeight : Nat → Nat → Nat
  | 0, n => leafWeight 3 n
  | d+1, n =>
    if n < 2^32 then leafWeight 3 n
    else
      let b := 32 <<< d
      let hi := n >>> b
      let lo := n - (hi <<< b)
      balancedWeight d lo + balancedWeight d hi

theorem balancedWeight_eq (d n : Nat) :
    balancedWeight d n = (Nat.digits 2 n).sum := by
  induction d generalizing n with
  | zero => exact leafWeight_eq _ _
  | succ d ih =>
    rw [balancedWeight]
    split
    · exact leafWeight_eq _ _
    · dsimp only
      rw [ih, ih, Nat.shiftLeft_eq (n >>> (32 <<< d)), Nat.shiftRight_eq_div_pow]
      let b := 32 <<< d
      have h : n % 2^b + 2^b * (n / 2^b) = n := Nat.mod_add_div _ _
      have hlo : n - n / 2^b * 2^b = n % 2^b := by
        rw [Nat.mul_comm (n / 2^b)]
        omega
      change (Nat.digits 2 (n - n / 2^b * 2^b)).sum +
        (Nat.digits 2 (n / 2^b)).sum = (Nat.digits 2 n).sum
      rw [hlo, ← LacunaryOdious.digits_two_add_pow_of_lt'
        (Nat.mod_lt n (by positivity : 0 < (2 : Nat)^b)), h]

def base (a b c : Nat) : Nat := 1 + 2^a + 2^b + 2^c

def step (a b c u : Nat) : Nat := u + (u <<< a) + (u <<< b) + (u <<< c)

theorem step_eq (a b c u : Nat) : step a b c u = base a b c * u := by
  simp only [step, base, Nat.shiftLeft_eq]
  ring

def run (a b c : Nat) : Nat → Nat → Bool
  | 0, _ => true
  | r+1,u =>
    let v := step a b c u
    (balancedWeight 18 v % 2 == (if r = 0 then 1 else 0)) && run a b c r v

theorem run_sound (a b c : Nat) (r u start k : Nat)
    (h : run a b c r u = true) (hu : u = base a b c ^ start)
    (hk : 0 < k) (hle : k ≤ r) :
    (Nat.digits 2 (base a b c ^ (start+k))).sum % 2 =
        (if k = r then 1 else 0) := by
  induction r generalizing u start k with
  | zero => omega
  | succ r ih =>
    simp only [run, Bool.and_eq_true, beq_iff_eq] at h
    have hv : step a b c u = base a b c ^ (start+1) := by
      rw [step_eq, hu, Nat.pow_succ, Nat.mul_comm]
    by_cases h1 : k = 1
    · subst k
      rw [balancedWeight_eq, hv] at h
      simpa [show (1 = r+1) ↔ r = 0 by omega] using h.1
    · have hp := ih _ (start+1) (k-1) h.2 hv (by omega) (by omega)
      rw [show start+1+(k-1)=start+k by omega] at hp
      simpa [show (k-1=r) ↔ k=r+1 by omega] using hp

def good (q a b c : Nat) : Prop := ∀ n, 0 < n → n ≤ q →
  (Nat.digits 2 (base a b c ^ n)).sum % 2 = (if n=q then 1 else 0)

theorem good_of_check (q a b c : Nat) (h : run a b c q 1 = true) : good q a b c := by
  intro n hn hle
  simpa using run_sound a b c q 1 0 n h (by simp) hn hle

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

#print axioms FirstExponentPoints.balancedWeight_eq
#print axioms FirstExponentPoints.good_of_check

set_option maxRecDepth 1000000
set_option maxHeartbeats 0

theorem base_odd (a b c : Nat) (ha : 0 < a) (hab : a < b) (hbc : b < c) :
    base a b c % 2 = 1 := by
  have ea := FamilyFramework.pow_even a ha
  have eb := FamilyFramework.pow_even b (by omega)
  have ec := FamilyFramework.pow_even c (by omega)
  unfold base
  omega

def power (a b c : Nat) : Nat → Nat
  | 0 => 1
  | n+1 => step a b c (power a b c n)

theorem power_eq (a b c n : Nat) :
    power a b c n = base a b c ^ n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [power, step_eq, ih, Nat.pow_succ, Nat.mul_comm]

def weightCheck (q a b c w : Nat) : Bool :=
  balancedWeight 18 (power a b c q) == w

theorem weight_of_check (q a b c w : Nat) (h : weightCheck q a b c w = true) :
    (Nat.digits 2 (base a b c ^ q)).sum = w := by
  simpa [weightCheck, balancedWeight_eq, power_eq] using h

theorem check56 : run 9534 11553 69996 56 1 = true := by decide +native
theorem witness56 : good 56 9534 11553 69996 := good_of_check _ _ _ _ check56
theorem checkWeight56 : weightCheck 56 9534 11553 69996 859507 = true := by decide +native
theorem terminalWeight56 : (Nat.digits 2 (base 9534 11553 69996 ^ 56)).sum = 859507 :=
  weight_of_check _ _ _ _ _ checkWeight56

theorem check57 : run 43588 64177 78386 57 1 = true := by decide +native
theorem witness57 : good 57 43588 64177 78386 := good_of_check _ _ _ _ check57
theorem checkWeight57 : weightCheck 57 43588 64177 78386 921099 = true := by decide +native
theorem terminalWeight57 : (Nat.digits 2 (base 43588 64177 78386 ^ 57)).sum = 921099 :=
  weight_of_check _ _ _ _ _ checkWeight57

theorem check58 : run 9364 11347 68748 58 1 = true := by decide +native
theorem witness58 : good 58 9364 11347 68748 := good_of_check _ _ _ _ check58
theorem checkWeight58 : weightCheck 58 9364 11347 68748 955397 = true := by decide +native
theorem terminalWeight58 : (Nat.digits 2 (base 9364 11347 68748 ^ 58)).sum = 955397 :=
  weight_of_check _ _ _ _ _ checkWeight58

theorem check59 : run 44312 65243 79688 59 1 = true := by decide +native
theorem witness59 : good 59 44312 65243 79688 := good_of_check _ _ _ _ check59
theorem checkWeight59 : weightCheck 59 44312 65243 79688 1029775 = true := by decide +native
theorem terminalWeight59 : (Nat.digits 2 (base 44312 65243 79688 ^ 59)).sum = 1029775 :=
  weight_of_check _ _ _ _ _ checkWeight59

theorem check60 : run 19113 23090 42228 60 1 = true := by decide +native
theorem witness60 : good 60 19113 23090 42228 := good_of_check _ _ _ _ check60
theorem checkWeight60 : weightCheck 60 19113 23090 42228 504831 = true := by decide +native
theorem terminalWeight60 : (Nat.digits 2 (base 19113 23090 42228 ^ 60)).sum = 504831 :=
  weight_of_check _ _ _ _ _ checkWeight60

theorem check61 : run 18873 22800 41698 61 1 = true := by decide +native
theorem witness61 : good 61 18873 22800 41698 := good_of_check _ _ _ _ check61
theorem checkWeight61 : weightCheck 61 18873 22800 41698 527233 = true := by decide +native
theorem terminalWeight61 : (Nat.digits 2 (base 18873 22800 41698 ^ 61)).sum = 527233 :=
  weight_of_check _ _ _ _ _ checkWeight61


theorem check62 : run 16310 45347 69304 62 1 = true := by decide +native
theorem witness62 : good 62 16310 45347 69304 := good_of_check _ _ _ _ check62
theorem checkWeight62 : weightCheck 62 16310 45347 69304 942627 = true := by decide +native
theorem terminalWeight62 : (Nat.digits 2 (base 16310 45347 69304 ^ 62)).sum = 942627 :=
  weight_of_check _ _ _ _ _ checkWeight62

theorem check63 : run 16214 45080 68896 63 1 = true := by decide +native
theorem witness63 : good 63 16214 45080 68896 := good_of_check _ _ _ _ check63
theorem checkWeight63 : weightCheck 63 16214 45080 68896 987907 = true := by decide +native
theorem terminalWeight63 : (Nat.digits 2 (base 16214 45080 68896 ^ 63)).sum = 987907 :=
  weight_of_check _ _ _ _ _ checkWeight63

theorem check64 : run 16406 45614 69712 64 1 = true := by decide +native
theorem witness64 : good 64 16406 45614 69712 := good_of_check _ _ _ _ check64
theorem checkWeight64 : weightCheck 64 16406 45614 69712 1004135 = true := by decide +native
theorem terminalWeight64 : (Nat.digits 2 (base 16406 45614 69712 ^ 64)).sum = 1004135 :=
  weight_of_check _ _ _ _ _ checkWeight64

theorem check65a : run 16342 45436 69440 65 1 = true := by decide +native
theorem witness65a : good 65 16342 45436 69440 := good_of_check _ _ _ _ check65a
theorem checkWeight65a : weightCheck 65 16342 45436 69440 1049079 = true := by decide +native
theorem terminalWeight65a : (Nat.digits 2 (base 16342 45436 69440 ^ 65)).sum = 1049079 :=
  weight_of_check _ _ _ _ _ checkWeight65a

theorem check65b : run 16374 45525 69576 65 1 = true := by decide +native
theorem witness65b : good 65 16374 45525 69576 := good_of_check _ _ _ _ check65b
theorem checkWeight65b : weightCheck 65 16374 45525 69576 1049061 = true := by decide +native
theorem terminalWeight65b : (Nat.digits 2 (base 16374 45525 69576 ^ 65)).sum = 1049061 :=
  weight_of_check _ _ _ _ _ checkWeight65b

/-- Explicit weight-four, odd-base, and first-exponent certificate for the supplied point. -/
theorem exact65a :
    base 16342 45436 69440 % 2 = 1 ∧
      (Nat.digits 2 (base 16342 45436 69440)).sum = 4 ∧
      good 65 16342 45436 69440 := by
  exact ⟨base_odd _ _ _ (by decide) (by decide) (by decide),
    FamilyFramework.four_bits _ _ _ (by decide) (by decide) (by decide), witness65a⟩

/-- Explicit weight-four, odd-base, and first-exponent certificate for the supplied point. -/
theorem exact65b :
    base 16374 45525 69576 % 2 = 1 ∧
      (Nat.digits 2 (base 16374 45525 69576)).sum = 4 ∧
      good 65 16374 45525 69576 := by
  exact ⟨base_odd _ _ _ (by decide) (by decide) (by decide),
    FamilyFramework.four_bits _ _ _ (by decide) (by decide) (by decide), witness65b⟩

theorem point_spectrum (q : Nat) (hq1 : 56 ≤ q) (hq2 : q ≤ 65) :
    ∃ a b c : Nat, 0 < a ∧ a < b ∧ b < c ∧ good q a b c := by
  have h : q=56 ∨ q=57 ∨ q=58 ∨ q=59 ∨ q=60 ∨ q=61 ∨ q=62 ∨ q=63 ∨ q=64 ∨ q=65 := by omega
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · exact ⟨9534,11553,69996,by decide,by decide,by decide,witness56⟩
  · exact ⟨43588,64177,78386,by decide,by decide,by decide,witness57⟩
  · exact ⟨9364,11347,68748,by decide,by decide,by decide,witness58⟩
  · exact ⟨44312,65243,79688,by decide,by decide,by decide,witness59⟩
  · exact ⟨19113,23090,42228,by decide,by decide,by decide,witness60⟩
  · exact ⟨18873,22800,41698,by decide,by decide,by decide,witness61⟩
  · exact ⟨16310,45347,69304,by decide,by decide,by decide,witness62⟩
  · exact ⟨16214,45080,68896,by decide,by decide,by decide,witness63⟩
  · exact ⟨16406,45614,69712,by decide,by decide,by decide,witness64⟩
  · exact ⟨16342,45436,69440,by decide,by decide,by decide,witness65a⟩

theorem point_spectrum_weight4 (q : Nat) (hq1 : 56 ≤ q) (hq2 : q ≤ 65) :
    ∃ y : Nat, y % 2 = 1 ∧ (Nat.digits 2 y).sum = 4 ∧
      (∀ n, 0 < n → n ≤ q → (Nat.digits 2 (y^n)).sum % 2 = (if n=q then 1 else 0)) := by
  obtain ⟨a,b,c,ha,hab,hbc,hg⟩ := point_spectrum q hq1 hq2
  exact ⟨base a b c,base_odd a b c ha hab hbc,FamilyFramework.four_bits a b c ha hab hbc,hg⟩

#print axioms FirstExponentPoints.point_spectrum_weight4
#print axioms FirstExponentPoints.weight_of_check
#print axioms FirstExponentPoints.terminalWeight61
#print axioms FirstExponentPoints.exact65a
#print axioms FirstExponentPoints.exact65b
#print axioms FirstExponentPoints.terminalWeight65a
#print axioms FirstExponentPoints.terminalWeight65b
end FirstExponentPoints
