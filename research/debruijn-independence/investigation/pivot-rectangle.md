# A larger chamber for the seventeen-mark fixed-pivot obstruction

The [fourteen-necklace certificate](smallest-pivot-chamber.md) rules out fixing the phase to zero at the lexicographically smallest maximizing alternating rotation on an infinite family of circumferences. The same two implication paths work at **every odd circumference at least 137** and at the primes **97, 103, 109, 113, 127 and 131** below 137. This is an obstruction to that prescribed pivot. The unrestricted one-layer system has an affine solution.

Assign the four letters the integer gap values

\[
 a=u,\qquad b=u+2v,\qquad c=u+2w,\qquad d=u+2v+2w,
\]

where \(u\ge3\) is odd and \(v,w\ge1\). The seventeen gaps in every word in the two paths sum to \(m=17u+28v+6w\). All are permitted pure gaps. Every witness contains both \(b\) and \(d\), so the seventeen-mark necklaces, whose mark count is prime, remain primitive. Some of the original fourteen necklaces can coincide when \(v=w\), yielding twelve physical necklaces at \(m=85\).

On a fixed odd layer, adding a uniform constant to the gaps adds this same constant to every alternating score. Shared deletion children are preserved because their distinguished entries are both sums of two gaps and their other entries are unchanged single gaps. More generally, replace each letter by the pair of coefficients of \((2v,2w)\). Both path implications still hold as identities between these integer pairs. To verify a chosen pivot uniformly, compare its alternating score vector against every competing rotation. For an identically tied score, use the first unequal gap vector in lexicographic direction instead. Every resulting difference has two nonnegative coordinates, at least one positive. Thus each strict comparison holds for all positive \(v,w\), even when the numerical ordering of \(b,c\) changes. The [checker](check_pivot_rectangle.py) verifies these integer certificates and the opposite-phase path endpoints using only the original lists of words.

The realized circumferences are exactly \(85+34j+28i+6k=85+2(14s+3t)\), with nonnegative indices. Indeed, \(17=14+3\) in the normalized semigroup. Every integer at least 26 is representable by 14 and 3, since 26, 27, and 28 are and adding 3 preserves feasibility. This gives the asserted tail. Below the tail the attainable odd values are 85, 91, 97, 103, 109, 113, 115, 119, 121, 125, 127, 131 and 133.
