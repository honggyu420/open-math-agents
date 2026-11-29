module
public import UpperSplit18
public import LowerSplit18
public section
namespace OMA.DeBruijnCert

theorem exact18 : OMA.S_oeis_a006946.indepNum 18 = 124174 :=
  Nat.le_antisymm upper18 lower18

#print axioms exact18
end OMA.DeBruijnCert
