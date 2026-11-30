# The complete eight-descent layer at every odd circumference coprime to 105

Let $n=2h$, $m=n+1$, and $\gcd(m,105)=1$. Let $G_{\le 8}(n)$ be the binary de Bruijn graph induced by words with at most eight occurrences of $10$. Its independence number is
\[
\boxed{\displaystyle
\alpha(G_{\le 8}(n))=
\delta+\frac{h\sum_{j=1}^{8}\binom m{2j}+9\binom m{18}}{m}},
\qquad |V(G_{\le8}(n))|=\sum_{j=0}^{8}\binom m{2j+1}.
\]
Here \(\delta=1\) for the simple graph and \(\delta=0\) with the two constant loops retained. A binomial coefficient with lower argument greater than \(m\) is zero. For example, at word length 100 the simple independence number is 4,142,744,690,101,187,151 on 8,301,842,925,275,026,026 vertices.

The construction supplies a single rotation-equivariant selector on every nonempty descent mask with at most eight marks and every descent mask with at most three odd gaps, regardless of its size. The theorem concerns the induced graph. The full even-order conjecture remains open.

## The selector

A mask is a circle of nonadjacent marks, the starts of the circular descents. For a mask \(S\), let \(L(S)\in S\) be its leader and let \(d(j,a)=(a-j)\bmod m\) be the clockwise distance. The compatibility condition is
\[
d(j,L(S))\equiv d(j,L(S\setminus\{j\}))\pmod2
\quad\text{for every } j\ne L(S).
\]
The [single exceptional gap lemma](prime-selector-layers.md#a-single-exceptional-gap) shows that given fixed leaders below, the allowed set is empty, a singleton, or the two endpoints of a single even gap. A mask splits into blocks at its odd gaps.

* For at most five marks or at most three blocks use the [two losing-block vetoes](eight-descent-layer.md#a-nine-position-obstruction). In a three-block mask, an earlier candidate \(x\) in the winning block ending at \(r\) is vetoed if the following right endpoints \(b,c\) and a nonterminal \(y\) in the block ending at \(c\) make the rooted five geometry \((x,r,b,y,c)\) have code \((9,4,9,5)\) or \((4,9,5,8)\). To obtain the code, rebase at \(x\), scale the circle to circumference 15, and read the nonzero sites' integer parts in order of increasing fractional part. The [five-mark table](prime-selector-five-table.md) prescribes the other decisions at this stage.
* Six marks with five blocks have at most two candidates. Take the unique candidate when forced. Otherwise apply the [improved two-bit six-point switch](eight-descent-layer.md#a-second-table-leaves-six-exceptional-anchor-chambers) to choose between the endpoints. This uses one of four functions of the parity of the index maximizing the affine score \(7x_i-im\) from the clockwise endpoint of the even gap. The switch file has 759,375 entries, packed four to a byte.
* On seven marks with five blocks, if every five-submask keeps its pre-veto leader, use the [five-block scan](seven-point-switches.md) with this improved switch. In all other unassigned seven cases, compute the candidates from the actual six-mark leaders. Take a unique candidate immediately. If there are two, root at the earlier endpoint \(a\) of their even gap, with later endpoint \(b\), and order the marks \(u_0=a,\ldots,u_6\) clockwise. Form an integer from the rooted six-digit 15-grid code in base 15, most significant digit first. Append seven bits \(d(u_i,u_{i+1})\bmod2\) in that order, with cyclic indices. Append seven further bits \(d(u_i,L(S\setminus\{u_i\}))\bmod2\). Take \(b\) precisely when the resulting key appears in the [332-entry tie table](universal-eight-seven-ties.bin.gz). Otherwise take \(a\).
* At eight marks compute all eight deletion forecasts. Take the unique candidate, or the earlier endpoint if there are two. The certificate below proves there is a candidate in every case.

The concrete [integer evaluator](universal_eight.py) implements these rules. Its inputs are the circumference and the sorted tuple of mark positions. Every comparison and every root or endpoint convention commutes with rotation.

## Certifying coverage

Without the vetoes, the improved switch covers the entire unlimited five-block family, and the [seven verifier](check_seven_chambers.cpp) accepts all \(105^6=1{,}340{,}095{,}640{,}625\) pure-seven chambers. The veto changes the lower leaders on 43 of the 48 six-mark/five-block insertions in which a change is possible. Each change replaces a singleton domain of cyclic index 2 by a singleton of index 4, rooted at the earlier endpoint of its even gap. The two choices give the same parity forecast to a mark that splits this gap into two odd gaps. Hence all pure-seven forecasts persist. The [lower-layer replay](check_contextual_seven.py) additionally checks the 8,849 potentially affected seven-mark/five-block chambers even when every six-mark/five-block deletion independently chooses any permitted candidate. Thus all seven domains are nonempty under the new lower rules.

At eight marks the possible block counts are 1, 3, 5, 7. The one- and three-block construction has no mark limit. A changed lower choice must contain a rooted occurrence of one of the two veto geometries with its designated site parities \((0,0,1,0,0)\). With no such occurrence, a five-block eight-mask retains its original construction. For a seven-block eight-mask, the [exact insertion count](eight-descent-layer.md#a-second-table-leaves-six-exceptional-anchor-chambers) on the improved switch gives precisely \(27{,}176{,}919=33\cdot7^7\) failures among \(105^7\) equally sized fine chambers before the vetoes. A 15-grid coarse chamber comprises \(7^7\) fine chambers. The direct verifier exhibits 33 distinct coarse chambers failing on every refinement and checks all contain a veto geometry. This accounts for the entire count, so outside the geometries the original seven-block leader-existence test succeeds.

It remains to check every eight-mask with five or seven blocks containing a veto geometry. Start with either of the two rooted five configurations on a circle of length 75, represented geometrically by \((0,22,29,46,48)\) and \((0,21,28,44,47)\); their designated parities are supplied separately. Insert three distinct points in increasing clockwise order from the root. At each insertion, run over every pair consisting of an integer bin and a slot in the current ordered list of fractional parts, and renormalize the fractional ranks. Supply all eight parity combinations of the new points. This visits all refinements, since any final configuration can delete the added sites in reverse order. Deduplicate identical rooted geometry/parity records, rerooting seven-block masks at the earlier endpoint of their unique even gap. This leaves **838,222 five-block and 72,469 seven-block records**. Distinct roots of the same shape in the five-block count are harmless.

Most comparisons are fixed on that coarse record. For six-mark affine choices that can still vary, write the eight point coordinates as \(b_i+f_i\) on the circle of length 15. The coarse record specifies the integer bins \(b_i\) and the strict order of the fractions \(f_i\). A comparison between two scores is of the form \(d+g_i-g_j>0\), where \(d\) is integral and \(g_i=7f_i\). For a proposed maximizing index, impose its five required comparisons simultaneously. When several six-mark submasks have variable forecasts, their inequalities use the *same* eight fractions.

For completeness the feasibility check uses integer difference constraints. Replace a strict comparison by \(x_i-x_j\ge1-8d\), consecutive fractional ranks by increasing spacings of at least one, and the total span by at most 55. Every simple directed constraint cycle on eight variables has length at most eight. In a strictly feasible real system the integral sum of the original comparison offsets around any cycle has slack at least one, so scaling by eight leaves room for a unit on each edge. Conversely an integer solution divided by eight, translated to start at zero, supplies the strict real inequalities and has span less than seven. Standard positive-cycle detection therefore decides feasibility exactly. Equality of two distinct physical scores or grid fractions cannot occur under \(\gcd(m,105)=1\).

The checker tries the feasible joint assignments, evaluates the fixed seven choices including all table ties, then tests the displayed deletion equation for each proposed eight-mark leader. Across the 910,691 records it accepts all **1,225,854 feasible branch combinations** and discards 265,449 inconsistent branches. This replay uses direct parity comparisons and positive-cycle detection. It requires no SAT solver.

## From the selector to the independence number

On a fully admitted circle the [single-defect membership rule](prime-selector-three-runs.md#selecting-the-words) produces \(h\) independent windows. Circles with one through eight nonzero descents are primitive, since a nontrivial repetition factor divides both \(m\) and the descent count. On a boundary circle with nine descents, only the two omissions at each descent are admitted and exactly one per pair is selected. When two such pairs touch across a gap of two, the deletion equation and the common submask with both descents removed exclude adjacent selections. The [boundary argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph) applies verbatim since that common submask has seven marks. Circles with more descents supply no admitted omissions. Double counting the two completions of each word gives the formula above by the [necklace upper-bound count](descent-layers.md). This proves both attainment and optimality.

## Reproduction

Run `python3 investigation/check_universal_eight.py` with Python 3 and a C++17 compiler. It reconstructs the lower five-mark table, replays the seven- and eight-layer counts, generates the decorated contextual chambers, tests the 33 exceptions directly, and runs the [joint affine checker](check_universal_eight.cpp). It also tests 947 physical contextual samples and every eight-mark necklace of circumferences 23 and 29 against integer-coordinate deletion equations and a rotation. Those small enumerations contain 429 and 9,690 necklaces respectively.

| Compressed table | SHA-256 |
| --- | --- |
| [Six-mark endpoint switches](eight-density-switches.bin.gz) | `e0ce38b6641163e37a3acb66dbd67914db914bd2a3ca68ec261c8655ddb9f3c8` |
| [Seven-mark late endpoint keys](universal-eight-seven-ties.bin.gz) | `78ccee3d5df8e77000537401da71971ce7deae1257defc8a71a18fbb1a8fd808` |
