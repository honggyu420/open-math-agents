module
public import Summary
@[expose] public section
namespace OMA.DeBruijnCert

/-- The supplied (n+1)-bit circular word is read through a window of n bits.
The checker independently validates all edges and all coverage. -/
def rotationRow (n : ℕ) : ℕ → ℕ → List ℕ
  | 0, _ => []
  | k+1, state => (state/2) :: rotationRow n k ((2*state) % (2^(n+1)) + state/(2^n))

end OMA.DeBruijnCert
