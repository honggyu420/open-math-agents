# A fractional phase assignment and a one-third threshold

Write a rooted pure gap word as \(G=(g_0,\ldots,g_{k-1})\), of odd length and odd circumference \(m\). Its alternating score is \(A(G)=g_0-g_1+\cdots+g_{k-1}\). The two [conflict rewrites](pure-gap-rewrites.md) give especially simple identities. For redistribution from \((b,V,a)\) to \((V,a',b')\), where \(a+b=a'+b'\), the two scores sum to \(2b'\). For contraction from \((b,V,a,c)\) to \((V,a+c+b)\), they sum to \(2(b+c)\). These follow by cancellation on \(V\). In particular all negative-score phases form an independent selection in the full conflict graph.

The rotation-equivariant probabilities
\[
 p(G)=\frac{m-A(G)}{2m}
\]
sum to \((k-1)/2\) on each pure necklace, because its \(k\) scores sum to \(m\). They satisfy every pair conflict with slack at least \(3/m\). On each individual necklace they are marginals of actual maximum phase patterns. Sample an elementary arc uniformly on the physical circle. At a root set the phase to one when the sampled arc lies in an odd-indexed gap, starting with index zero. As the root turns, the phases alternate except at the two roots bracketing the sampled gap, where both phases are zero.

**A simultaneous partial prescription.** On every pure circle, one can impose zero at every site of score greater than \(m/3\) and one at every site of score less than \(-m/3\), while attaining its own maximum. Moreover, every conflict involving one of the prescribed ones has its other endpoint prescribed zero. Thus these local extensions can only disagree on conflicts between the remaining sites.

Indeed, consider three roots whose three clockwise distances in mark indices are odd. In the three intervening odd blocks let the signed alternating block sums be \(u,v,w\). The scores at the roots are \(u-v+w,v-w+u,w-u+v\), with total \(u+v+w\le m\). Thus no such triple lies among the sites of score greater than \(m/3\). These sites admit a maximum phase pattern with zeros at all of them by the [odd-gap triple criterion](skeleton-phase-conflicts.md). The two immediate neighbors of a site of score below \(-m/3\) have scores greater than \(m/3\) by the redistribution identity, or directly by \(A_i+A_{i+1}=2g_i\). Two zero neighbors force a one between them in every maximum phase pattern on an odd cycle of length at least three. The singleton always has zero phase. The same score-sum identities across both rewrites force the opposite endpoint of every conflict at a low site above the positive threshold.

The fractional assignment alone need not round to maximum patterns by taking a majority. Three nearly equal gaps have all their scores positive, leaving all three sites zero under the negative-score rule. The remaining simultaneous choices in the middle range are open.
