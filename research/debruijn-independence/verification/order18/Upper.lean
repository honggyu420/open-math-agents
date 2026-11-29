module
public import Cert
public import Mathlib.Data.Fintype.EquivFin
@[expose] public section

namespace OMA.DeBruijnCert
open OMA.S_oeis_a006946

def asFin (n x : ℕ) : Fin (2^n) := ⟨x % (2^n), Nat.mod_lt _ (Nat.two_pow_pos n)⟩
def decode (n x : ℕ) := word n (asFin n x)

def edge (n a b : ℕ) : Bool :=
  ((asFin n a).val != (asFin n b).val) &&
    ((child n (asFin n a).val false == (asFin n b).val) ||
     (child n (asFin n a).val true == (asFin n b).val))

theorem child_shift {n a b : ℕ} {flag : Bool}
    (h : child n (asFin n a).val flag = (asFin n b).val) :
    shiftsTo (decode n b) (decode n a) := by
  intro i hi
  change ((asFin n b).val.testBit (i+1)) = (asFin n a).val.testBit i
  rw [← h, child, Nat.testBit_mod_two_pow]
  simp [hi, Nat.testBit_bit_succ]

theorem edge_spec {n a b : ℕ} (h : edge n a b = true) : deBruijnAdj (decode n a) (decode n b) := by
  simp only [edge, Bool.and_eq_true_iff, bne_iff_ne, Bool.or_eq_true_iff, beq_iff_eq] at h
  refine ⟨fun eq => h.1 (congrArg Fin.val ((word n).injective eq)), Or.inr ?_⟩
  rcases h.2 with t | t <;> exact child_shift t

def lastFrom (a : ℕ) : List ℕ → ℕ
  | [] => a
  | b :: bs => lastFrom b bs

def walk (n a : ℕ) : List ℕ → Bool
  | [] => true
  | b :: bs => edge n a b && walk n b bs

def valid (n : ℕ) : List ℕ → Bool
  | [] => true
  | [_] => true
  | a :: b :: bs => walk n a (b::bs) && edge n (lastFrom a (b::bs)) a

def cap (l : List ℕ) := if l.length = 1 then 1 else l.length/2

theorem walk_bound {n : ℕ} (f : ℕ → ℕ)
    (hedge : ∀ a b, edge n a b = true → f a + f b ≤ 1) (a : ℕ) (l : List ℕ)
    (hw : walk n a l = true) :
    2 * (l.map f).sum + f a ≤ l.length + f (lastFrom a l) := by
  induction l generalizing a with
  | nil => simp [lastFrom]
  | cons b bs ih =>
    obtain ⟨h1,h2⟩ := Bool.and_eq_true_iff.mp hw
    have hab := hedge a b h1
    have hb := ih b h2
    simp only [List.map_cons, List.sum_cons, List.length_cons, lastFrom]
    omega

theorem cycle_bound {n : ℕ} (f : ℕ → ℕ) (h1 : ∀ a, f a ≤ 1)
    (hedge : ∀ a b, edge n a b = true → f a + f b ≤ 1)
    (l : List ℕ) (hl : valid n l = true) : (l.map f).sum ≤ cap l := by
  rcases l with _ | ⟨a, _ | ⟨b,bs⟩⟩
  · simp [cap]
  · simpa [cap] using h1 a
  · obtain ⟨hw, he⟩ := Bool.and_eq_true_iff.mp hl
    have hw' := walk_bound f hedge a (b::bs) hw
    have he' := hedge (lastFrom a (b::bs)) a he
    simp only [List.map_cons, List.sum_cons, List.length_cons] at hw' ⊢
    simp [cap]
    omega

def maskRow : List ℕ → ℕ
  | [] => 0
  | a :: l => (1 <<< a) ||| maskRow l

def maskRows : List (List ℕ) → ℕ
  | [] => 0
  | a :: l => maskRow a ||| maskRows l

theorem in_row (l : List ℕ) (x : ℕ) : (maskRow l).testBit x = true ↔ x ∈ l := by
  induction l with
  | nil => simp [maskRow]
  | cons a l ih =>
    simp only [maskRow, Nat.shiftLeft_eq, one_mul, Nat.testBit_or, Bool.or_eq_true_iff, Nat.testBit_two_pow,
      decide_eq_true_eq, ih, List.mem_cons]
    rw [eq_comm (a := a)]

theorem in_rows (l : List (List ℕ)) (x : ℕ) : (maskRows l).testBit x = true ↔ x ∈ l.flatten := by
  induction l with
  | nil => simp [maskRows]
  | cons a l ih => simp [maskRows, Nat.testBit_or, in_row, ih]

theorem upper_certificate (n : ℕ) (rows : List (List ℕ))
    (hc : maskRows rows = 2^(2^n)-1) (hv : rows.all (valid n)) :
    indepNum n ≤ (rows.map cap).sum := by
  classical
  apply csSup_le
  · exact ⟨0, ∅, by simp [isIndependent], by simp⟩
  rintro _ ⟨S, hS,rfl⟩
  let f (a : ℕ) := if decode n a ∈ S then 1 else 0
  have h1 (a : ℕ) : f a ≤ 1 := by simp [f]; split <;> omega
  have he (a b : ℕ) (h : edge n a b) : f a + f b ≤ 1 := by
    have hab := edge_spec h
    by_cases ha : decode n a ∈ S <;> by_cases hb : decode n b ∈ S <;> simp [f, ha, hb]
    exact hS _ ha _ hb hab
  have rows_bound (L : List (List ℕ)) (hL : L.all (valid n)) :
      (L.flatten.map f).sum ≤ (L.map cap).sum := by
    induction L with
    | nil => simp
    | cons a l ih =>
      obtain ⟨h1',h2'⟩ := Bool.and_eq_true_iff.mp hL
      simp only [List.flatten_cons,List.map_append,List.sum_append,List.map_cons,List.sum_cons]
      exact Nat.add_le_add (cycle_bound f h1 he a h1') (ih h2')
  let selected (L : List ℕ) := (L.map (decode n)).filter (fun v => decide (v ∈ S))
  have tally_length (L : List ℕ) : (selected L).length = (L.map f).sum := by
    induction L with
    | nil => simp [selected]
    | cons a l ih =>
      by_cases ha : decode n a ∈ S <;>
        simp [selected, ha, f] at ih ⊢ <;> omega
  have hs : S ⊆ (selected rows.flatten).toFinset := by
    intro v hv'
    have bij := (Fintype.bijective_iff_injective_and_card (word n)).mpr
      ⟨(word n).injective, by simp⟩
    obtain ⟨x,rfl⟩ := bij.2 v
    have hh : x.val ∈ rows.flatten := by
      apply (in_rows rows x.val).mp
      rw [hc, Nat.testBit_two_pow_sub_one]
      simp [x.isLt]
    have hw : decode n x.val = word n x := congrArg (word n) (Fin.ext (Nat.mod_eq_of_lt x.isLt))
    simp only [selected, List.mem_toFinset,List.mem_filter,List.mem_map, decide_eq_true_eq]
    exact ⟨⟨x.val, hh, hw⟩, hv'⟩
  calc
    _ ≤ _ := Finset.card_le_card hs
    _ ≤ _ := List.toFinset_card_le _
    _ = _ := tally_length _
    _ ≤ _ := rows_bound _ hv

end OMA.DeBruijnCert
