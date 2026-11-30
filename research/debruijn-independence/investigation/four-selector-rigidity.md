# Exactly which triple decisions are forced at four marks

Let \(m\ge11\) be odd and coprime to three. Normalize the pair rule by the [pair rigidity theorem](pair-selector-rigidity.md). A three-odd-gap triple then has its unique affine leader. Each one-odd-gap triple, unwrapped as \(x<y<z\) with two even spacings, can select either its median \(y\) or the winner of the outer pair \(\{x,z\}\).

Write \(G\) for the largest odd integer strictly less than \(m/3\). Among the \(\binom{(m-3)/2}{2}\) one-odd-gap triple orbits, exactly
\[
F(m)=\frac{(G-1)(G-2)}2
\]
are forced to choose their median in *every* selector through four marks. Every other one-odd-gap triple can take either of its two choices in a simultaneous selector on the entire four layer. Thus the fraction forced tends to **four ninths**. The constraints on which of the remaining choices can coexist are directed implications, independent for each even gap, all pointing forward in an explicit scalar order.

## The exact implications

Put \(K=m/3\). A four-mark mask with one odd gap imposes no constraints on the triples, by the [second-from-the-end extension](pair-selector-rigidity.md#which-triples-can-vary). Otherwise root the four marks at the start of the unique even gap and write them clockwise as \(p=0,q=e,a=e+u,b=e+u+v\), with closing gap \(w=m-e-u-v\). Here \(e\ge2\) is even and \(u,v,w\ge3\) are odd.

Deleting \(p\) or \(q\) leaves a pure triple with its unique leader. Deleting \(a\) gives the one-block triple \((p,q,b)\); write \(A=1\) if it chooses its outer pair winner and \(0\) if it chooses its median. Deleting \(b\) gives the one-block triple \((a,p,q)\), in its unwrapped order; define \(B\) the same way. The necessary and sufficient restrictions are as follows.

| Gap condition | Restriction |
| --- | --- |
| \(u,v,w<K\) | \(A=0\) |
| \(w<K<u\) and \(v<K\) | \(A\le B\) |
| \(w<K<u\) and \(v>K\) | \(B\le A\) |
| All other cases | Both choices free |

To verify the table write \(t_j=(L_j\bmod2)\mathbin{\mathrm{xor}}[L_j<j]\), where \(L_j\) is the leader after deleting \(j\). By the [single exceptional gap criterion](prime-selector-layers.md#a-single-exceptional-gap), the four values cyclically extended by \(1-t_p\) must change exactly once, with only the rising change allowed at \(p\to q\). The source of the pure triple after deleting \(p\) is \(a\) exactly if \(u>K,v<K\). The source after deleting \(q\) is \(b\) exactly if \(v>K,w<K\). For the other deletions only the outer winner on the far side of the observer can change its forecast from the median's value. Consequently
\[
t_p=[u>K,\ v<K],\quad t_q=1-[v>K,\ w<K],\quad
t_a=1-A[w<K],\quad t_b=1-B[u>K].
\]
If the first two values are \(0,1\), the last two must both equal one. If they are \(1,1\) the last two must be nonincreasing; if \(0,0\) they must be nondecreasing. They cannot be \(1,0\). Substituting the three cases gives the displayed restrictions, using that \(u,v,w\) cannot all exceed \(K\).

A switch appearing as \(A\) in an implication has \(w<K\), so its outer winner is its rightmost mark. It is uniquely indexed by \((e,w)\), since its first even gap is \(e\) and its odd gap is \(w\). A switch appearing as \(B\) has \(u>K\), with its leftmost mark the outer winner. It is indexed by \((e,u)\), with \(e\) its second even gap. Thus these are disjoint types of triple switches and no implication connects distinct values of \(e\). Assign their scalar coordinates
\[
s(A_{e,w})=2K-e-w,\qquad s(B_{e,u})=u.
\]
The comparison \(v<K\) is exactly \(s(A)<s(B)\), and \(v>K\) reverses this inequality. Every implication points strictly upwards. Specifying any upward-closed set of switches on this directed graph that avoids the forced zeros gives a simultaneous four-mark solution, by choosing a permitted four-leader after all triples have been set.

## Counting the forced choices

For an \(A_{e,w}\) to be forced to zero directly, its odd gap must satisfy \(3\le w\le G\) and its second even gap \(D=m-e-w\) must split into two odd integers in \([3,G]\). This holds precisely for even \(6\le D\le2G\). For every such pair \((w,D)\) the remaining even gap \(e=m-w-D\) is at least two since \(m-3G\ge2\). There are \((G-1)/2\) choices of \(w\) and \(G-2\) choices of \(D\).

No other switch is forced. A direct zero has \(s(A)=D-K<K\), while the scalar of every \(B\) in an implication exceeds \(K\). A forced zero therefore has no incoming edges. Both the empty set of active switches and the set of all switches except the direct zeros satisfy every implication. They give the two possible values of each remaining switch in two simultaneous selectors. This proves the exact count and the limiting ratio. The two tail pair orientations do not enter the constraints, since the odd gaps of a four-mask with three odd gaps are all at most \(m-8\).

Run `python3 investigation/check_four_rigidity.py` to compare the implication table against all four actual deletion tests for every four-mask with three odd gaps and for both switches at all odd circumferences coprime to three from 11 through 85. The same checker audits the scalar ordering, the absence of incoming edges at direct zeros, and the exact count.
