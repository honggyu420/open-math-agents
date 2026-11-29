module
public import Cert
public section
namespace OMA.DeBruijnCert

theorem tally_join (f : ℕ → ℕ) (d i j a b c : ℕ)
    (left : tally f d i = a) (right : tally f d j = b)
    (splitPoint : i+2^d = j) (total : a+b=c) : tally f (d+1) i = c := by
  subst j
  rw [tally,left,right,total]

theorem certified_count (n : ℕ) (sel : ℕ → Bool) (k : ℕ)
    (h : tally (checked n sel) n 0 = k) : k ≤ OMA.S_oeis_a006946.indepNum n := by
  rw [← h]
  exact certificate n sel

end OMA.DeBruijnCert
