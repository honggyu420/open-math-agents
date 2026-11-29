import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace OMA.Sun.Switch

variable {R : Type*} [CommRing R]

/-- Change in adjacent products when a consecutive block A,B,C,D is read as A,C,B,D. -/
def delta (A B C D : R) : R := (A - D) * (C - B)

theorem swap_change (A B C D : R) :
    (A*C + C*B + B*D) - (A*B + B*C + C*D) = delta A B C D := by
  unfold delta
  ring

/-- Inverse of P-a in terms of the inverse x of a, when P²=0. -/
def negLift (P x : R) : R := -x - P*x^2

theorem negLift_mul (P a x : R) (hP : P^2 = 0) (hax : a*x = 1) :
    (P-a) * negLift P x = 1 := by
  calc
    _ = a*x + P*x*(a*x-1) - P^2*x^2 := by unfold negLift; ring
    _ = 1 := by rw [hax,hP]; ring

/-- Swapping one block and reversing the same swap in its complementary block
cancels the leading contribution; the surviving coefficient is explicit. -/
theorem mirror_delta (P A B C D : R) (hP : P^2 = 0) :
    delta A B C D - delta (negLift P A) (negLift P B) (negLift P C) (negLift P D) =
      -P * (A-D) * (C-B) * (A+B+C+D) := by
  calc
    _ = -P * (A-D) * (C-B) * (A+B+C+D)
          - P^2 * (A^2-D^2) * (C^2-B^2) := by unfold delta negLift; ring
    _ = _ := by rw [hP]; ring

theorem prime_cast_sq (p : ℕ) : (p : ZMod (p^2)) ^ 2 = 0 := by
  rw [← Nat.cast_pow, ZMod.natCast_self]

theorem complement_inv {p a : ℕ} (hp : p.Prime) (ha : 0 < a) (hap : a < p) :
    ((p-a : ℕ) : ZMod (p^2))⁻¹ = negLift (p : ZMod (p^2)) (a : ZMod (p^2))⁻¹ := by
  have hunit : IsUnit (a : ZMod (p^2)) :=
    (ZMod.isUnit_natCast_iff_not_dvd_pow hp (by decide)).2 (Nat.not_dvd_of_pos_of_lt ha hap)
  apply ZMod.inv_eq_of_mul_eq_one
  rw [Nat.cast_sub hap.le]
  exact negLift_mul _ _ _ (prime_cast_sq p) (ZMod.mul_inv_of_unit _ hunit)

end OMA.Sun.Switch
