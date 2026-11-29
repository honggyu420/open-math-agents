
import Instance16
import Upper16



namespace OMA.DeBruijnCert

theorem exact16 : OMA.S_oeis_a006946.indepNum 16 = 30841 :=
  Nat.le_antisymm upper16 lower16

#print axioms exact16
end OMA.DeBruijnCert
