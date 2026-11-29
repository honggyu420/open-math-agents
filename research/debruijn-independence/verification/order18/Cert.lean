module
public import OMAStatements.S_oeis_a006946
public import Mathlib.Data.Nat.Bitwise
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Finset.Card
public import Mathlib.Order.ConditionallyCompleteLattice.Basic
@[expose] public section

namespace OMA.DeBruijnCert
open OMA.S_oeis_a006946

/-- Read a numeric word with position zero as its least significant bit. -/
def word (n : ℕ) : Fin (2^n) ↪ (Fin n → Bool) where
  toFun x i := x.val.testBit i
  inj' := by
    intro x y h
    apply Fin.ext
    apply Nat.eq_of_testBit_eq
    intro i
    by_cases hi : i < n
    · exact congrFun h ⟨i,hi⟩
    · have powle : 2^n ≤ 2^i := Nat.pow_le_pow_right (by decide) (by omega)
      rw [Nat.testBit_eq_false_of_lt (x.isLt.trans_le powle),
          Nat.testBit_eq_false_of_lt (y.isLt.trans_le powle)]

def child (n x : ℕ) (b : Bool) : ℕ := Nat.bit b x % (2^n)

theorem of_shift {n : ℕ} {x y : Fin (2^n)} (h : shiftsTo (word n x) (word n y)) :
    child n y (x.val.testBit 0) = x.val := by
  apply Nat.eq_of_testBit_eq
  intro i
  by_cases hi : i < n
  · simp only [child, Nat.testBit_mod_two_pow, hi, decide_true, Bool.true_and]
    cases i with
    | zero => exact Nat.testBit_bit_zero _ _
    | succ i => exact (Nat.testBit_bit_succ _ _ _).trans (h i hi).symm
  · have powle : 2^n ≤ 2^i := Nat.pow_le_pow_right (by decide) (by omega)
    unfold child
    rw [Nat.testBit_eq_false_of_lt ((Nat.mod_lt _ (Nat.two_pow_pos n)).trans_le powle),
        Nat.testBit_eq_false_of_lt (x.isLt.trans_le powle)]

/-- A balanced fold over the numeric interval [start,start+2^depth). -/
def tally (f : ℕ → ℕ) : ℕ → ℕ → ℕ
  | 0, s => f s
  | d+1, s => tally f d s + tally f d (s + 2^d)

theorem tally_spec (f : ℕ → ℕ) (d s : ℕ) :
    tally f d s = ∑ i ∈ Finset.range (2^d), f (s+i) := by
  induction d generalizing s with
  | zero => simp [tally]
  | succ d ih =>
    rw [tally, ih, ih, pow_succ, Nat.mul_two, Finset.sum_range_add]
    simp [Nat.add_assoc]

def goodAt (n : ℕ) (sel : ℕ → Bool) (i : ℕ) : Bool :=
  !sel i || ((child n i false == i || !sel (child n i false)) &&
             (child n i true == i || !sel (child n i true)))

def checked (n : ℕ) (sel : ℕ → Bool) (i : ℕ) : ℕ :=
  if sel i && goodAt n sel i then 1 else 0

/-- Count only selected vertices passing the local edge check. Any passing
vertices form an independent set, even if other certificate entries are wrong. -/
theorem certificate (n : ℕ) (sel : ℕ → Bool) :
    tally (checked n sel) n 0 ≤ indepNum n := by
  classical
  let V := (Finset.univ : Finset (Fin (2^n))).filter (fun x => sel x.val && goodAt n sel x.val)
  let S := V.map (word n)
  have noEdge {x y : Fin (2^n)} (hx : x ∈ V) (hy : y ∈ V)
      (hne : word n x ≠ word n y) (hs : shiftsTo (word n x) (word n y)) : False := by
    have hxs := (Bool.and_eq_true_iff.mp (Finset.mem_filter.mp hx).2).1
    obtain ⟨hys, hyg⟩ := Bool.and_eq_true_iff.mp (Finset.mem_filter.mp hy).2
    have hne' : (x : ℕ) ≠ (y : ℕ) := fun e => hne (congrArg (word n) (Fin.ext e))
    have hh := of_shift hs
    cases h0 : x.val.testBit 0 <;> simp [h0] at hh <;>
      simp [goodAt, hys, hh, hxs, hne'] at hyg
  have hind : isIndependent S := by
    intro a ha b hb hab
    obtain ⟨x, hx, rfl⟩ := Finset.mem_map.mp ha
    obtain ⟨y, hy, rfl⟩ := Finset.mem_map.mp hb
    rcases hab.2 with h | h
    · exact noEdge hx hy hab.1 h
    · exact noEdge hy hx (Ne.symm hab.1) h
  have hc : S.card = tally (checked n sel) n 0 := by
    rw [tally_spec]
    simp only [S, Finset.card_map, V]
    rw [Finset.card_filter]
    simpa only [Nat.zero_add, checked] using Fin.sum_univ_eq_sum_range (checked n sel) (2^n)
  apply le_csSup (s := { k : ℕ | ∃ T : Finset (Fin n → Bool), isIndependent T ∧ T.card = k })
  · refine ⟨Fintype.card (Fin n → Bool), ?_⟩
    rintro k ⟨T, _, rfl⟩
    exact Finset.card_le_univ T
  · exact ⟨S, hind, hc⟩

end OMA.DeBruijnCert
