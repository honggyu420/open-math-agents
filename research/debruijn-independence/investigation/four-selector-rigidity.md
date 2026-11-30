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

## Counting all triple systems that extend through four

Let \(m=6t+1\) or \(6t-1\), and put \(J=t-1\) or \(t-2\), respectively. Set \(N=\binom{(m-3)/2}{2}\). For fixed normalized pair choices, the number of distinct triple systems admitting a simultaneous four-layer extension is
\[
\boxed{\displaystyle
2^{N-F(m)-J(J+t-1)}\prod_{a=1}^{J}\left(2^{t-1}+2a-1\right)}.
\]
This counts choices *at triples*. A single counted system can have several different four-layer completions. The binary logarithm of the count is \(m^2/24+O(m)\); the unrestricted through-three choice count for the same fixed pairs has binary logarithm \(m^2/8+O(m)\).

To see the structure of the implications, discard the forced zero variables and all edges incident to them. A remaining \(A\) that participates in an implication has second even gap \(D=m-e-w\ge2G+2=4t\). Indeed \(D=2\) or 4 cannot be split into the two odd gaps of a four-mask. Fix \(e=2r\). The possible \(D\ge4t\) are \(4t,4t+2,\ldots,m-e-3\). The last value comes from \(w=3\); the first has \(3\le m-e-4t\le G\) whenever the list is nonempty. The number \(a\) of these values is \(J-r+1\) for \(1\le r\le J\), and zero afterwards. Write \(A_i\) for the switch with \(D=4t+2i\), \(0\le i<a\), and \(B_i\) for the switch with \(u=G+2+2i\), whenever it exists. Their scalar coordinates start in strict alternating order
\[
s(A_0)<s(B_0)<s(A_1)<s(B_1)<\cdots .
\]
The comparisons between successive distinct types all arise from actual four-masks: the middle odd gap \(v=D-u\) is \(G\) for \(A_i,B_i\) and \(G+2\) for \(A_{i+1},B_i\). Thus the alternating list through \(A_{a-1}\) is a chain of length \(2a-1\).

There are \(a+t\) possible \(B_i\), since \(u\) ranges through the odd integers from \(G+2\) to \(m-e-2\). Its last two values leave too little room for two odd gaps and give isolated switches. Each of the \(t-1\) values from \(B_{a-1}\) through \(B_{a+t-3}\) lies above the whole chain: it is linked from \(A_{a-1}\) because \(u\le m-e-6\). They are pairwise incomparable since their scalars exceed that of every \(A\). If \(a=0\), there are no surviving edges at this \(e\). All additional edges lie in the transitive closure just described.

The component with parameter \(a\) therefore admits \(2^{t-1}\) upward sets containing none of the chain, plus \(2a-1\) choices of a nonempty terminal chain segment that force all its maxima. The \(J\) components together contain \(\sum_{a=1}^J(2a+t-2)=J(J+t-1)\) switches. Every other unpinned triple is an isolated binary decision. This proves the product. The checker compares the transitive closure of these explicit chains and maxima with the directly generated implication graph.
