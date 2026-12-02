# An order-32 independent set 2,200 words below the necklace bound

The simple binary de Bruijn graph of order 32 has an independent set of **2,082,406,155** words. Its necklace upper bound is 2,082,408,355. Retaining both constant loops gives a set of **2,082,406,154** words against the upper bound 2,082,408,354. In either convention the gap is **2,200**.

The [defect-migration bitmap](forest-order32-migration-delta.bin.gz) encodes 1,080,827 toggled memberships relative to the archived set of 2,082,402,558 simple-graph words. It adds 542,212 words and removes 538,615, gaining **3,597** words in each convention. The [separate +3,234 certificate](forest-order32-lazy-repair.md) starts from the same archive and has gap 2,563. The two bitmap sizes therefore differ by 363 selected words.

## Moving deficiencies between circles

For an independent set $A$, take an independent family $B$ of proposed additions. Form the bipartite graph on $B$ and the old selected neighbors $N_A(B)$. For a subset $T$ of the proposals, replacing $N_A(T)$ by $T$ changes the size by $|T|-|N_A(T)|$. A maximum matching finds a subset attaining the greatest gain, by the deficiency form of Hall's theorem.

Even when every proposal is matched, a selected group can sometimes change at zero cost. From a chosen proposal, include all its old neighbors and then include the proposal matched to each of those neighbors. Repeat until the group closes. If every reached old neighbor is matched, the matching pairs the reached proposals with their entire old neighborhood. The exchange preserves cardinality. The search accepted exchanges that increased the sum of selected incidences in chosen families of difficult circles. It then tried to restore the newly deficient circles, including circles with primitive descent masks. Families of candidate additions came from transporting partial and complete earlier searches to circles with the same aligned descent positions. Maximum matching combined overlapping candidates.

The resulting bitmap can be checked independently of these search choices. From the repository root run

```sh
python3 investigation/check_forest_order32_delta.py investigation/forest-order32-migration-delta.bin.gz
python3 investigation/check_forest_order32_defects.py investigation/forest-order32-migration-delta.bin.gz
```

The [membership replay](check_forest_order32_delta.py) checks cardinality and the four possible shifts at every newly selected word in both conventions. The [defect audit](check_forest_order32_defects.py) accounts for all **4,400 missing incidences** of the simple set, twice the cardinality gap. Among repeated-mask necklaces, 4,248 are one short and two are two short. Both two-short necklaces have primitive descent gaps $(5,6)$. A further 148 primitive-mask necklaces are one short. Every other necklace meets its bound. The audit counts each claimed shortage directly and compares their sum with the global loss.

For comparison, running the defect audit on `forest-order32-lazy-delta.bin.gz` gives 5,126 one-short necklaces spread across ten repeated-mask shapes and no primitive-mask shortage. That is the +3,234 construction. In the +3,597 construction, the number of deficient necklaces with primitive gaps $(2,4,5)$ falls from 572 to 38.
