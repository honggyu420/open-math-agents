module
public import Upper
@[expose] public section

namespace OMA.DeBruijnCert

structure CoverSummary where
  covered : ℕ
  edgesOK : Bool
  capacity : ℕ

def CoverSummary.join (u v : CoverSummary) : CoverSummary :=
  ⟨u.covered ||| v.covered,u.edgesOK && v.edgesOK,u.capacity+v.capacity⟩

def summary (n : ℕ) (rows : List (List ℕ)) : CoverSummary :=
  ⟨maskRows rows,rows.all (valid n),(rows.map cap).sum⟩

theorem maskRows_append (a b : List (List ℕ)) :
    maskRows (a++b) = maskRows a ||| maskRows b := by
  induction a with
  | nil => simp [maskRows]
  | cons x xs ih => simp [maskRows, ih, Nat.or_assoc]

theorem summary_append (n : ℕ) (a b : List (List ℕ)) :
    summary n (a++b) = (summary n a).join (summary n b) := by
  simp [summary, CoverSummary.join, maskRows_append, List.map_append, List.sum_append]

theorem upper_summary (n : ℕ) (rows : List (List ℕ)) (c : ℕ)
    (h : summary n rows = ⟨2^(2^n)-1,true,c⟩) :
    OMA.S_oeis_a006946.indepNum n ≤ c := by
  have h₁ := congrArg CoverSummary.covered h
  have h₂ := congrArg CoverSummary.edgesOK h
  have h₃ := congrArg CoverSummary.capacity h
  exact (show (rows.map cap).sum = c from h₃) ▸ upper_certificate n rows h₁ h₂

end OMA.DeBruijnCert
