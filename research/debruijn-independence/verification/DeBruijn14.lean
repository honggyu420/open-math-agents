import OMAStatements.S_oeis_a006946
set_option maxRecDepth 100000
set_option maxHeartbeats 0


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
    rw [Nat.testBit_eq_false_of_lt ((Nat.mod_lt _ (by positivity : 0 < 2^n)).trans_le powle),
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


namespace OMA.DeBruijnCert
open OMA.S_oeis_a006946

def asFin (n x : ℕ) : Fin (2^n) := ⟨x % (2^n), Nat.mod_lt _ (by positivity)⟩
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
  | a :: l => 2^a ||| maskRow l

def maskRows : List (List ℕ) → ℕ
  | [] => 0
  | a :: l => maskRow a ||| maskRows l

theorem in_row (l : List ℕ) (x : ℕ) : (maskRow l).testBit x = true ↔ x ∈ l := by
  induction l with
  | nil => simp [maskRow]
  | cons a l ih =>
    simp only [maskRow, Nat.testBit_or, Bool.or_eq_true_iff, Nat.testBit_two_pow,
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
      exact add_le_add (cycle_bound f h1 he a h1') (ih h2')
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

namespace OMA.DeBruijnCert

/-- Witness selected by its zero-based word index. -/
private def selected14 (i : ℕ) : Bool :=
  (0x9c0dfd0c000cfd0ddf5dff0d000cff0c0c00cc0c0000fd0cdf5dff0d0000ff0dff0fffdd0d0dff0ffffffffd000cff0d0c00cc0c0000fd0cfffffffd0000ff0c0000dd0000000c0cdf0cdf0c0000ff00000000000000000cdf5ddf0d0000ff0cff0dffdd0d0dff0dfffdfffd000cff0d000000000000000cffffffff0000ff0dffffffdf0c0cff0dfffffffd4d0fff0f0c00fd0d0c00ff0dfffdffff0000ff0dffffffdd5d4dff0dfffffffdfdffff0d0c00cc0c0c00fd0cfffffffd0000ff0d0000dd0c00000c0cdf0cdf0c0000ff0c0000000c0000000cdf5ddf0d0000ff0cffffffff5ffffffffffffffdffffff0f0000000000000000ffffffff0000ff0c0000000000000c00df0dff0d0000ff0c000000000000000ccf0cff000000ff00ff0dff5d000cff0cff0dffff0000ff0c0000000c00000000fffffffd0000ff0c0000000000000c0ccc0ccf0c0000ff0c000000000000000c000c00000000ff0cff0dff5d0d0dff0dff0dffdd000cff0d000000000000000cffffffff0000ff0cffdfffdd0c0cff0dfffdfffd4d0dff0d0c00fd0d0c00ff0ffffdffff0000ff0dffddffdd5d4dff0ffffdfffffd5dff0d0c00cc0c0c00ff0cfffffffd0000ff0d0000000000000000cc00000000000000000000000000000c000000000000ff00ffffffffffffffddfffffffdffffff7f0000000000000000ffffffff0000ff0dffffff5fdf0dffefffffffff4d0dff0d0c00df0c0000ff0cffffff7f0000ff0fffffffdfefcfff0ffffffffffd4dff0d0d00fd0d0000fd0dffffffff0000ff0f0000dd0c0000cc0cfffdff0f0000ff0f0000df0c00000000df5ddffd0000ff0dff5fffdf4f4fff0ffffdfffd4fcdff1f000000000000000cffffffff0000ff0fffdfffdd4f0dff0ffffffffdcf0fff0f0d0dfd0f0f00ff0ffffdffff0000ff0dffdfffdfff4dff0ffffffffffdffff0d5ddddf0f0f05fd0ffffffffd0000ff0d0000ff0c0000cc0cff0cdf0c0000ff0c0000df0c00000c0cffddff0d0000ff0cffffffffffffffddfffffffdffffff0f0000000000000000ffffffff0000ff0d00000c0000000c0cdf0dff0d0000ff0c0000000c0000000ccf0cff0c0000ff0cff0dff5d000cff0cff0dfffd0000ff000000000c00000000fffffffd0000ff0c00000c0c00000c0ccc0ccf0c0000ff000000000c00000000000ccc0c0000ff0cff0dff5d0d0dff0dff0dffdd0000ff0d000000000000000cffffffff0000ff0cffdffffdfffffffffffffffdffffffed0f0fff3d9d39ffffffffffff4007ff0dfffffffdfdfdffcdffffffffffffff0fff9dffcfedd5ff0ffffffffd0000ff4f00000000000000000000000000000c0c000000000000000c000000000000c000ffffffff7fffffddfffffffdfffdffff0000000000000000ffffffff0000ff0c000000000000cc000c00ff0c000003000000000000000000cf0cff0c0000ff0cff0fffdd0c00ff0ffffffffd0000ff0d000000000000c000fffffffd0000ff000000000000000c0003000f000000ff000000000000000000000ccf0c0000ff0cff0cffdd000cff0cfffdfffd000cff0c0000000000000000ffffffff0000ff00ffffffdf0c0cff0dfffffffd0d0fff0f0000000c0000ff00fffdffff0000ff00ffffffdd0c00ff0dfffffffdfdffff0d0c00cc0c0c00000cfffffffd0000ff0c0000cc0000000c00cf00cf000000ff000000000c0000000ccf000f0c0000fc00ffffffff5ffffffffffffffdffffff0f0000000000000000ffffffff0000ff0000000c0000000c0ccf00ff0c0000ff00000000000000000c0f00ff000000ff00ff0cff0c000cff00ff00ffff0000ff000000000c00000000fffffffd0000ff0c00000c0000000c000000cf0c0000ff000000000000000000000c00000000ff0ccc0c0c0c0c00ff00ff00ffcc000cff00000000000000000cffffffff0000ff0cffdfffdd0000ff0dfffdfffd0d0dff0d0000fd0d0c00ff0ffffdffff0000ff0dffddffdd0c00ff0ffffdfffffd0dff0d00000c0c0000ff0cfffffffd0000ff0d00000000000000000000000000000c0c000000000000000c000000000000ff00ffffffffffffffddfffffffdffffff7f0000000000000000ffffffff0000ff0cffffff5fdf0dffefffffffff4d0dff0d0c00df0c0000ff0cffffff7f0000ff0fffffffdfefcfff0ffffffffffd4dff0d0d00fd0d0000fd0dffffffff0000ff0f0000dd0c0000cc0cfffdff0f0000ff0f0000df0c0000000cdf5ddffd0000ff0dff5fffdf4f4fff0ffffdfffd4fcdff1f000000000000000cffffffff0000ff0fffdfffdd4f0dff0ffffffffdcf0fff0f0d0dfd0f0f00ff0ffffdffff0000ff0dffdfffdfff4dff0ffffffffffdffff0d5ddddf0f0f05fd0ffffffffd0000ff0d0000ff0c0000cc0cff0cdf0c0000ff0c0000df0c00000c0cffddff0d0000ff0cffffffffffffffddfffffffdffffff0f0000000000000000ffffffff0000ff0d00000c000000000c0000000000000000000000000000000c000000000000030cff00ff000000f00c3c0cf03c000000000000000000000000cfffffc00000ff0c000000000000000c000c000c00000f0c0000000000000000000000000000ff0000003c0c00000f00030c0ccc0000ff00000000000000000cffffffff0000cf00ffdffffdfffffffffffffffdffffffed0f0fff3d9d39ffffffffffff4007ff0dfffffffdfdfdffcdffffffffffffff0fff9dffcfedd5ff0ffffffffd0000ff4f0000000000000000c000000000000c0c000000000000000c0000000c00000000ffffffff7fffffddfffffffdfffdffff0000000000000000ffffffff0000ff0d : ℕ).testBit i

theorem lower14 : 7645 ≤ OMA.S_oeis_a006946.indepNum 14 := by
  have h : OMA.DeBruijnCert.tally (OMA.DeBruijnCert.checked 14 selected14) 14 0 = 7645 := by
    rfl
  exact h ▸ OMA.DeBruijnCert.certificate 14 selected14

end OMA.DeBruijnCert

namespace OMA.DeBruijnCert
private def U14row (length start : ℕ) : List ℕ :=
  match length with
  | 0 => []
  | k+1 => (start / 2) :: U14row k ((2*start) % (2^15) + start / (2^14))
private def U14chunk0 : List (List ℕ) := [U14row 1 0, U14row 15 3, U14row 15 5, U14row 15 9, U14row 15 15, U14row 15 17, U14row 15 23, U14row 15 27, U14row 15 29, U14row 15 33, U14row 15 39, U14row 15 43, U14row 15 45, U14row 15 51, U14row 15 53, U14row 15 57, U14row 15 63, U14row 15 65, U14row 15 71, U14row 15 75, U14row 15 77, U14row 15 83, U14row 15 85, U14row 15 89, U14row 15 95, U14row 15 99, U14row 15 101, U14row 15 105, U14row 15 111, U14row 15 113, U14row 15 119, U14row 15 123]
private def U14chunk1 : List (List ℕ) := [U14row 15 125, U14row 15 129, U14row 15 135, U14row 15 139, U14row 15 141, U14row 15 147, U14row 15 149, U14row 15 153, U14row 15 159, U14row 15 163, U14row 15 165, U14row 15 169, U14row 15 175, U14row 15 177, U14row 15 183, U14row 15 187, U14row 15 189, U14row 15 195, U14row 15 197, U14row 15 201, U14row 15 207, U14row 15 209, U14row 15 215, U14row 15 219, U14row 15 221, U14row 15 225, U14row 15 231, U14row 15 235, U14row 15 237, U14row 15 243, U14row 15 245, U14row 15 249]
private def U14chunk2 : List (List ℕ) := [U14row 15 255, U14row 15 263, U14row 15 267, U14row 15 269, U14row 15 275, U14row 15 277, U14row 15 281, U14row 15 287, U14row 15 291, U14row 15 293, U14row 15 297, U14row 15 303, U14row 15 305, U14row 15 311, U14row 15 315, U14row 15 317, U14row 15 323, U14row 15 325, U14row 15 329, U14row 15 335, U14row 15 337, U14row 15 343, U14row 15 347, U14row 15 349, U14row 15 353, U14row 15 359, U14row 15 363, U14row 15 365, U14row 15 371, U14row 15 373, U14row 15 377, U14row 15 383]
private def U14chunk3 : List (List ℕ) := [U14row 15 387, U14row 15 389, U14row 15 393, U14row 15 399, U14row 15 401, U14row 15 407, U14row 15 411, U14row 15 413, U14row 15 417, U14row 15 423, U14row 15 427, U14row 15 429, U14row 15 435, U14row 15 437, U14row 15 441, U14row 15 447, U14row 15 449, U14row 15 455, U14row 15 459, U14row 15 461, U14row 15 467, U14row 15 469, U14row 15 473, U14row 15 479, U14row 15 483, U14row 15 485, U14row 15 489, U14row 15 495, U14row 15 497, U14row 15 503, U14row 15 507, U14row 15 509]
private def U14chunk4 : List (List ℕ) := [U14row 15 523, U14row 15 525, U14row 15 531, U14row 15 533, U14row 15 537, U14row 15 543, U14row 15 547, U14row 15 549, U14row 15 553, U14row 15 559, U14row 15 561, U14row 15 567, U14row 15 571, U14row 15 573, U14row 15 579, U14row 15 581, U14row 15 585, U14row 15 591, U14row 15 593, U14row 15 599, U14row 15 603, U14row 15 605, U14row 15 609, U14row 15 615, U14row 15 619, U14row 15 621, U14row 15 627, U14row 15 629, U14row 15 633, U14row 15 639, U14row 15 643, U14row 15 645]
private def U14chunk5 : List (List ℕ) := [U14row 15 649, U14row 15 655, U14row 15 657, U14row 15 663, U14row 15 667, U14row 15 669, U14row 15 673, U14row 15 679, U14row 15 683, U14row 15 685, U14row 15 691, U14row 15 693, U14row 15 697, U14row 15 703, U14row 15 711, U14row 15 715, U14row 15 717, U14row 15 723, U14row 15 725, U14row 15 729, U14row 15 735, U14row 15 739, U14row 15 741, U14row 15 745, U14row 15 751, U14row 15 753, U14row 15 759, U14row 15 763, U14row 15 765, U14row 15 777, U14row 15 783, U14row 15 785]
private def U14chunk6 : List (List ℕ) := [U14row 15 791, U14row 15 795, U14row 15 797, U14row 15 801, U14row 15 807, U14row 15 811, U14row 15 813, U14row 15 819, U14row 15 821, U14row 15 825, U14row 15 831, U14row 15 839, U14row 15 843, U14row 15 845, U14row 15 851, U14row 15 853, U14row 15 857, U14row 15 863, U14row 15 867, U14row 15 869, U14row 15 873, U14row 15 879, U14row 15 881, U14row 15 887, U14row 15 891, U14row 15 893, U14row 15 903, U14row 15 907, U14row 15 909, U14row 15 915, U14row 15 917, U14row 15 921]
private def U14chunk7 : List (List ℕ) := [U14row 15 927, U14row 15 931, U14row 15 933, U14row 15 937, U14row 15 943, U14row 15 945, U14row 15 951, U14row 15 955, U14row 15 957, U14row 15 963, U14row 15 965, U14row 15 969, U14row 15 975, U14row 15 977, U14row 15 983, U14row 15 987, U14row 15 989, U14row 15 993, U14row 15 999, U14row 15 1003, U14row 15 1005, U14row 15 1011, U14row 15 1013, U14row 15 1017, U14row 15 1023, U14row 15 1059, U14row 15 1061, U14row 15 1065, U14row 15 1071, U14row 15 1073, U14row 15 1079, U14row 15 1083]
private def U14chunk8 : List (List ℕ) := [U14row 15 1085, U14row 15 1091, U14row 15 1093, U14row 15 1097, U14row 15 1103, U14row 15 1105, U14row 15 1111, U14row 15 1115, U14row 15 1117, U14row 15 1127, U14row 15 1131, U14row 15 1133, U14row 15 1139, U14row 15 1141, U14row 15 1145, U14row 15 1151, U14row 15 1157, U14row 15 1161, U14row 15 1167, U14row 15 1169, U14row 15 1175, U14row 15 1179, U14row 15 1181, U14row 15 1191, U14row 15 1195, U14row 15 1197, U14row 15 1203, U14row 15 1205, U14row 15 1209, U14row 15 1215, U14row 15 1223, U14row 15 1227]
private def U14chunk9 : List (List ℕ) := [U14row 15 1229, U14row 15 1235, U14row 15 1237, U14row 15 1241, U14row 15 1247, U14row 15 1251, U14row 15 1253, U14row 15 1257, U14row 15 1263, U14row 15 1265, U14row 15 1271, U14row 15 1275, U14row 15 1277, U14row 15 1295, U14row 15 1297, U14row 15 1303, U14row 15 1307, U14row 15 1309, U14row 15 1319, U14row 15 1323, U14row 15 1325, U14row 15 1331, U14row 15 1333, U14row 15 1337, U14row 15 1343, U14row 15 1351, U14row 15 1355, U14row 15 1357, U14row 15 1363, U14row 15 1365, U14row 15 1369, U14row 15 1375]
private def U14chunk10 : List (List ℕ) := [U14row 15 1379, U14row 15 1381, U14row 15 1385, U14row 15 1391, U14row 15 1393, U14row 15 1399, U14row 15 1403, U14row 15 1405, U14row 15 1415, U14row 15 1419, U14row 15 1421, U14row 15 1427, U14row 15 1429, U14row 15 1433, U14row 15 1439, U14row 15 1443, U14row 15 1445, U14row 15 1449, U14row 15 1455, U14row 15 1457, U14row 15 1463, U14row 15 1467, U14row 15 1469, U14row 15 1475, U14row 15 1477, U14row 15 1481, U14row 15 1487, U14row 15 1489, U14row 15 1495, U14row 15 1499, U14row 15 1501, U14row 15 1511]
private def U14chunk11 : List (List ℕ) := [U14row 15 1515, U14row 15 1517, U14row 15 1523, U14row 15 1525, U14row 15 1529, U14row 15 1535, U14row 15 1563, U14row 15 1565, U14row 15 1575, U14row 15 1579, U14row 15 1581, U14row 15 1587, U14row 15 1589, U14row 15 1593, U14row 15 1599, U14row 15 1607, U14row 15 1611, U14row 15 1613, U14row 15 1619, U14row 15 1621, U14row 15 1625, U14row 15 1631, U14row 15 1635, U14row 15 1637, U14row 15 1641, U14row 15 1647, U14row 15 1649, U14row 15 1655, U14row 15 1659, U14row 15 1661, U14row 15 1671, U14row 15 1675]
private def U14chunk12 : List (List ℕ) := [U14row 15 1677, U14row 15 1683, U14row 15 1685, U14row 15 1689, U14row 15 1695, U14row 15 1699, U14row 15 1701, U14row 15 1705, U14row 15 1711, U14row 15 1713, U14row 15 1719, U14row 15 1723, U14row 15 1725, U14row 15 1733, U14row 15 1737, U14row 15 1743, U14row 15 1745, U14row 15 1751, U14row 15 1755, U14row 15 1757, U14row 15 1767, U14row 15 1771, U14row 15 1773, U14row 15 1779, U14row 15 1781, U14row 15 1785, U14row 15 1791, U14row 15 1811, U14row 15 1813, U14row 15 1817, U14row 15 1823, U14row 15 1827]
private def U14chunk13 : List (List ℕ) := [U14row 15 1829, U14row 15 1833, U14row 15 1839, U14row 15 1841, U14row 15 1847, U14row 15 1851, U14row 15 1853, U14row 15 1861, U14row 15 1865, U14row 15 1871, U14row 15 1873, U14row 15 1879, U14row 15 1883, U14row 15 1885, U14row 15 1895, U14row 15 1899, U14row 15 1901, U14row 15 1907, U14row 15 1909, U14row 15 1913, U14row 15 1919, U14row 15 1929, U14row 15 1935, U14row 15 1937, U14row 15 1943, U14row 15 1947, U14row 15 1949, U14row 15 1959, U14row 15 1963, U14row 15 1965, U14row 15 1971, U14row 15 1973]
private def U14chunk14 : List (List ℕ) := [U14row 15 1977, U14row 15 1983, U14row 15 1991, U14row 15 1995, U14row 15 1997, U14row 15 2003, U14row 15 2005, U14row 15 2009, U14row 15 2015, U14row 15 2019, U14row 15 2021, U14row 15 2025, U14row 15 2031, U14row 15 2033, U14row 15 2039, U14row 15 2043, U14row 15 2045, U14row 15 2185, U14row 15 2191, U14row 15 2199, U14row 15 2203, U14row 15 2205, U14row 15 2215, U14row 15 2219, U14row 15 2221, U14row 15 2227, U14row 15 2229, U14row 15 2233, U14row 15 2239, U14row 15 2247, U14row 15 2251, U14row 15 2253]
private def U14chunk15 : List (List ℕ) := [U14row 15 2259, U14row 15 2261, U14row 15 2265, U14row 15 2271, U14row 15 2275, U14row 15 2277, U14row 15 2281, U14row 15 2287, U14row 15 2295, U14row 15 2299, U14row 15 2301, U14row 15 2327, U14row 15 2331, U14row 15 2333, U14row 15 2343, U14row 15 2347, U14row 15 2349, U14row 15 2355, U14row 15 2357, U14row 15 2361, U14row 15 2367, U14row 15 2375, U14row 15 2379, U14row 15 2381, U14row 15 2387, U14row 15 2389, U14row 15 2393, U14row 15 2399, U14row 15 2403, U14row 15 2405, U14row 15 2409, U14row 15 2415]
private def U14chunk16 : List (List ℕ) := [U14row 15 2423, U14row 15 2427, U14row 15 2429, U14row 15 2443, U14row 15 2445, U14row 15 2451, U14row 15 2453, U14row 15 2457, U14row 15 2463, U14row 15 2467, U14row 15 2469, U14row 15 2473, U14row 15 2479, U14row 15 2487, U14row 15 2491, U14row 15 2493, U14row 15 2501, U14row 15 2505, U14row 15 2511, U14row 15 2519, U14row 15 2523, U14row 15 2525, U14row 15 2535, U14row 15 2539, U14row 15 2541, U14row 15 2547, U14row 15 2549, U14row 15 2553, U14row 15 2559, U14row 15 2603, U14row 15 2605, U14row 15 2611]
private def U14chunk17 : List (List ℕ) := [U14row 15 2613, U14row 15 2617, U14row 15 2623, U14row 15 2631, U14row 15 2635, U14row 15 2637, U14row 15 2643, U14row 15 2645, U14row 15 2649, U14row 15 2655, U14row 15 2659, U14row 15 2661, U14row 15 2665, U14row 15 2671, U14row 15 2679, U14row 15 2683, U14row 15 2685, U14row 15 2699, U14row 15 2701, U14row 15 2707, U14row 15 2709, U14row 15 2713, U14row 15 2719, U14row 15 2723, U14row 15 2725, U14row 15 2729, U14row 15 2735, U14row 15 2743, U14row 15 2747, U14row 15 2749, U14row 15 2761, U14row 15 2767]
private def U14chunk18 : List (List ℕ) := [U14row 15 2775, U14row 15 2779, U14row 15 2781, U14row 15 2791, U14row 15 2795, U14row 15 2797, U14row 15 2803, U14row 15 2805, U14row 15 2809, U14row 15 2815, U14row 15 2841, U14row 15 2847, U14row 15 2851, U14row 15 2853, U14row 15 2857, U14row 15 2863, U14row 15 2871, U14row 15 2875, U14row 15 2877, U14row 15 2889, U14row 15 2895, U14row 15 2903, U14row 15 2907, U14row 15 2909, U14row 15 2919, U14row 15 2923, U14row 15 2925, U14row 15 2931, U14row 15 2933, U14row 15 2937, U14row 15 2943, U14row 15 2959]
private def U14chunk19 : List (List ℕ) := [U14row 15 2967, U14row 15 2971, U14row 15 2973, U14row 15 2983, U14row 15 2987, U14row 15 2989, U14row 15 2995, U14row 15 2997, U14row 15 3001, U14row 15 3007, U14row 15 3015, U14row 15 3019, U14row 15 3021, U14row 15 3027, U14row 15 3029, U14row 15 3033, U14row 15 3039, U14row 15 3043, U14row 15 3045, U14row 15 3049, U14row 15 3055, U14row 15 3063, U14row 15 3067, U14row 15 3069, U14row 5 3171, U14row 15 3173, U14row 15 3177, U14row 15 3183, U14row 15 3191, U14row 15 3195, U14row 15 3197, U14row 15 3213]
private def U14chunk20 : List (List ℕ) := [U14row 15 3219, U14row 15 3221, U14row 15 3225, U14row 15 3231, U14row 15 3237, U14row 15 3241, U14row 15 3247, U14row 15 3255, U14row 15 3259, U14row 15 3261, U14row 15 3273, U14row 15 3279, U14row 15 3287, U14row 15 3291, U14row 15 3293, U14row 15 3303, U14row 15 3307, U14row 15 3309, U14row 15 3315, U14row 15 3317, U14row 15 3321, U14row 15 3327, U14row 15 3359, U14row 15 3365, U14row 15 3369, U14row 15 3375, U14row 15 3383, U14row 15 3387, U14row 15 3389, U14row 15 3401, U14row 15 3407, U14row 15 3415]
private def U14chunk21 : List (List ℕ) := [U14row 15 3419, U14row 15 3421, U14row 15 3431, U14row 15 3435, U14row 15 3437, U14row 15 3443, U14row 15 3445, U14row 15 3449, U14row 15 3455, U14row 15 3471, U14row 15 3479, U14row 15 3483, U14row 15 3485, U14row 15 3495, U14row 15 3499, U14row 15 3501, U14row 15 3507, U14row 15 3509, U14row 15 3513, U14row 15 3519, U14row 15 3527, U14row 15 3531, U14row 15 3533, U14row 15 3539, U14row 15 3541, U14row 15 3545, U14row 15 3551, U14row 15 3557, U14row 15 3561, U14row 15 3567, U14row 15 3575, U14row 15 3579]
private def U14chunk22 : List (List ℕ) := [U14row 15 3581, U14row 15 3643, U14row 15 3645, U14row 15 3657, U14row 15 3663, U14row 15 3671, U14row 15 3675, U14row 15 3677, U14row 15 3687, U14row 15 3691, U14row 15 3693, U14row 15 3699, U14row 15 3701, U14row 15 3705, U14row 15 3711, U14row 15 3727, U14row 15 3735, U14row 15 3739, U14row 15 3741, U14row 15 3751, U14row 15 3755, U14row 15 3757, U14row 15 3763, U14row 15 3765, U14row 15 3769, U14row 15 3775, U14row 15 3787, U14row 15 3789, U14row 15 3795, U14row 15 3797, U14row 15 3801, U14row 15 3807]
private def U14chunk23 : List (List ℕ) := [U14row 15 3813, U14row 15 3817, U14row 15 3823, U14row 15 3831, U14row 15 3835, U14row 15 3837, U14row 15 3879, U14row 15 3883, U14row 15 3885, U14row 15 3891, U14row 15 3893, U14row 15 3897, U14row 15 3903, U14row 15 3915, U14row 15 3917, U14row 15 3923, U14row 15 3925, U14row 15 3929, U14row 15 3935, U14row 15 3941, U14row 15 3945, U14row 15 3951, U14row 15 3959, U14row 15 3963, U14row 15 3965, U14row 15 3987, U14row 15 3989, U14row 15 3993, U14row 15 3999, U14row 15 4005, U14row 15 4009, U14row 15 4015]
private def U14chunk24 : List (List ℕ) := [U14row 15 4023, U14row 15 4027, U14row 15 4029, U14row 15 4041, U14row 15 4047, U14row 15 4055, U14row 15 4059, U14row 15 4061, U14row 15 4071, U14row 15 4075, U14row 15 4077, U14row 15 4083, U14row 15 4085, U14row 15 4089, U14row 15 4095, U14row 15 4683, U14row 15 4685, U14row 15 4691, U14row 15 4693, U14row 15 4703, U14row 15 4709, U14row 15 4719, U14row 15 4727, U14row 15 4731, U14row 15 4733, U14row 15 4755, U14row 15 4757, U14row 15 4767, U14row 15 4773, U14row 15 4783, U14row 15 4791, U14row 15 4795]
private def U14chunk25 : List (List ℕ) := [U14row 15 4797, U14row 15 4815, U14row 15 4823, U14row 15 4827, U14row 15 4829, U14row 15 4839, U14row 15 4843, U14row 15 4845, U14row 15 4851, U14row 15 4853, U14row 15 4863, U14row 15 4911, U14row 15 4919, U14row 15 4923, U14row 15 4925, U14row 15 4943, U14row 15 4951, U14row 15 4955, U14row 15 4957, U14row 15 4967, U14row 15 4971, U14row 15 4973, U14row 15 4979, U14row 15 4981, U14row 15 4991, U14row 15 5015, U14row 15 5019, U14row 15 5021, U14row 15 5031, U14row 15 5035, U14row 15 5037, U14row 15 5043]
private def U14chunk26 : List (List ℕ) := [U14row 15 5045, U14row 15 5055, U14row 15 5067, U14row 15 5069, U14row 15 5075, U14row 15 5077, U14row 15 5087, U14row 15 5093, U14row 15 5103, U14row 15 5111, U14row 15 5115, U14row 15 5117, U14row 5 5285, U14row 15 5295, U14row 15 5303, U14row 15 5307, U14row 15 5309, U14row 15 5327, U14row 15 5335, U14row 15 5339, U14row 15 5341, U14row 15 5351, U14row 15 5355, U14row 15 5357, U14row 15 5363, U14row 15 5365, U14row 15 5375, U14row 15 5423, U14row 15 5431, U14row 15 5435, U14row 15 5437, U14row 15 5455]
private def U14chunk27 : List (List ℕ) := [U14row 15 5463, U14row 15 5467, U14row 15 5469, U14row 15 5479, U14row 15 5483, U14row 15 5485, U14row 15 5491, U14row 15 5493, U14row 15 5503, U14row 15 5527, U14row 15 5531, U14row 15 5533, U14row 15 5543, U14row 15 5547, U14row 15 5549, U14row 15 5555, U14row 15 5557, U14row 15 5567, U14row 15 5579, U14row 15 5581, U14row 15 5587, U14row 15 5589, U14row 15 5599, U14row 15 5615, U14row 15 5623, U14row 15 5627, U14row 15 5629, U14row 15 5723, U14row 15 5725, U14row 15 5735, U14row 15 5739, U14row 15 5741]
private def U14chunk28 : List (List ℕ) := [U14row 15 5747, U14row 15 5749, U14row 15 5759, U14row 15 5783, U14row 15 5787, U14row 15 5789, U14row 15 5799, U14row 15 5803, U14row 15 5805, U14row 15 5811, U14row 15 5813, U14row 15 5823, U14row 15 5837, U14row 15 5843, U14row 15 5845, U14row 15 5855, U14row 15 5871, U14row 15 5879, U14row 15 5883, U14row 15 5885, U14row 15 5939, U14row 15 5941, U14row 15 5951, U14row 15 5965, U14row 15 5971, U14row 15 5973, U14row 15 5983, U14row 15 5999, U14row 15 6007, U14row 15 6011, U14row 15 6013, U14row 15 6047]
private def U14chunk29 : List (List ℕ) := [U14row 15 6063, U14row 15 6071, U14row 15 6075, U14row 15 6077, U14row 15 6095, U14row 15 6103, U14row 15 6107, U14row 15 6109, U14row 15 6119, U14row 15 6123, U14row 15 6125, U14row 15 6131, U14row 15 6133, U14row 15 6143, U14row 15 6555, U14row 15 6557, U14row 15 6567, U14row 15 6571, U14row 15 6573, U14row 15 6581, U14row 15 6591, U14row 15 6605, U14row 15 6613, U14row 15 6623, U14row 15 6639, U14row 15 6647, U14row 15 6651, U14row 15 6653, U14row 15 6763, U14row 15 6765, U14row 15 6773, U14row 15 6783]
private def U14chunk30 : List (List ℕ) := [U14row 15 6811, U14row 15 6813, U14row 15 6823, U14row 15 6827, U14row 15 6829, U14row 15 6837, U14row 15 6847, U14row 15 6869, U14row 15 6879, U14row 15 6895, U14row 15 6903, U14row 15 6907, U14row 15 6909, U14row 15 6975, U14row 15 6997, U14row 15 7007, U14row 15 7023, U14row 15 7031, U14row 15 7035, U14row 15 7037, U14row 15 7071, U14row 15 7087, U14row 15 7095, U14row 15 7099, U14row 15 7101, U14row 15 7119, U14row 15 7127, U14row 15 7131, U14row 15 7133, U14row 15 7143, U14row 15 7147, U14row 15 7149]
private def U14chunk31 : List (List ℕ) := [U14row 15 7157, U14row 15 7167, U14row 15 7407, U14row 15 7415, U14row 15 7419, U14row 15 7421, U14row 15 7487, U14row 15 7509, U14row 15 7519, U14row 15 7535, U14row 15 7543, U14row 15 7547, U14row 15 7549, U14row 15 7583, U14row 15 7599, U14row 15 7607, U14row 15 7611, U14row 15 7613, U14row 15 7631, U14row 15 7639, U14row 15 7643, U14row 15 7645, U14row 15 7659, U14row 15 7661, U14row 15 7669, U14row 15 7679, U14row 15 7803, U14row 15 7805, U14row 15 7839, U14row 15 7855, U14row 15 7863, U14row 15 7867]
private def U14chunk32 : List (List ℕ) := [U14row 15 7869, U14row 15 7895, U14row 15 7899, U14row 15 7901, U14row 15 7915, U14row 15 7917, U14row 15 7925, U14row 15 7935, U14row 15 8023, U14row 15 8027, U14row 15 8029, U14row 15 8043, U14row 15 8045, U14row 15 8053, U14row 15 8063, U14row 15 8107, U14row 15 8109, U14row 15 8117, U14row 15 8127, U14row 15 8149, U14row 15 8159, U14row 15 8175, U14row 15 8183, U14row 15 8187, U14row 15 8189, U14row 15 10923, U14row 15 10943, U14row 15 10975, U14row 15 10991, U14row 15 10999, U14row 15 11003, U14row 15 11103]
private def U14chunk33 : List (List ℕ) := [U14row 15 11119, U14row 15 11127, U14row 15 11131, U14row 15 11183, U14row 15 11191, U14row 15 11195, U14row 15 11223, U14row 15 11227, U14row 15 11243, U14row 15 11263, U14row 15 11631, U14row 15 11639, U14row 15 11643, U14row 15 11695, U14row 15 11703, U14row 15 11707, U14row 15 11735, U14row 15 11739, U14row 15 11775, U14row 15 11963, U14row 15 11995, U14row 15 12031, U14row 15 12159, U14row 15 12223, U14row 15 12255, U14row 15 12271, U14row 15 12279, U14row 15 12283, U14row 3 14043, U14row 15 14079, U14row 15 14207, U14row 15 14271]
private def U14chunk34 : List (List ℕ) := [U14row 15 14303, U14row 15 14319, U14row 15 14327, U14row 15 15295, U14row 15 15327, U14row 15 15343, U14row 5 15855, U14row 15 16383]
private def U14rows := [U14chunk0, U14chunk1, U14chunk2, U14chunk3, U14chunk4, U14chunk5, U14chunk6, U14chunk7, U14chunk8, U14chunk9, U14chunk10, U14chunk11, U14chunk12, U14chunk13, U14chunk14, U14chunk15, U14chunk16, U14chunk17, U14chunk18, U14chunk19, U14chunk20, U14chunk21, U14chunk22, U14chunk23, U14chunk24, U14chunk25, U14chunk26, U14chunk27, U14chunk28, U14chunk29, U14chunk30, U14chunk31, U14chunk32, U14chunk33, U14chunk34].flatten
theorem upper14 : OMA.S_oeis_a006946.indepNum 14 ≤ 7645 := by
  have h1 : maskRows U14rows = 2^(2^14)-1 := by rfl
  have h2 : U14rows.all (valid 14) = true := by rfl
  have h3 : (U14rows.map cap).sum = 7645 := by rfl
  rw [← h3]
  exact upper_certificate 14 U14rows h1 h2
end OMA.DeBruijnCert

namespace OMA.DeBruijnCert

/-- The exact independence number of the binary de Bruijn graph at order 14. -/
theorem exact14 : OMA.S_oeis_a006946.indepNum 14 = 7645 := by
  exact Nat.le_antisymm upper14 lower14

#print axioms exact14
end OMA.DeBruijnCert
