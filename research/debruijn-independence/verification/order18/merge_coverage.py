"""Combine already-proved block summaries by explicit congruence."""
from pathlib import Path
p=Path('slim/UpperSplit18.lean')
s=p.read_text()
imps=s.split('@[expose]')[0]
units=[x.split()[-1] for x in imps.splitlines() if 'public import' in x]
def tree(lst, combine):
    if len(lst)==1: return lst[0]
    mid=len(lst)//2
    return combine(tree(lst[:mid],combine),tree(lst[mid:],combine))
vals=tree([x+'Value' for x in units],lambda a,b:f'({a}.join {b})')
h=tree(['(witnessed '+x+'Ok)' for x in units],lambda a,b:f'(glue {a} {b})')
body="""
@[expose] public section
set_option maxRecDepth 100000
set_option maxHeartbeats 0
set_option exponentiation.threshold 1048576
namespace OMA.DeBruijnCert

private def Verified (v : CoverSummary) := ∃ rows, summary 18 rows = v

private theorem witnessed {rows v} (h : summary 18 rows = v) : Verified v := ⟨rows,h⟩

private theorem glue {v w} (h : Verified v) (g : Verified w) : Verified (v.join w) := by
  obtain ⟨a,ha⟩ := h
  obtain ⟨b,hb⟩ := g
  exact ⟨a++b, by rw [summary_append, ha, hb]⟩
"""
body+=f'\nprivate def combined := {vals}\nprivate theorem audit : Verified combined := {h}\n'
body+="""
theorem upper18 : OMA.S_oeis_a006946.indepNum 18 ≤ 124174 := by
  have h : combined = ⟨2^(2^18)-1,true,124174⟩ := by rfl
  obtain ⟨rows,hr⟩ := audit
  exact upper_summary 18 rows 124174 (hr.trans h)

#print axioms upper18
end OMA.DeBruijnCert
"""
p.write_text(imps+body)
