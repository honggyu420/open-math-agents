# Solving an entire near-regular chamber from one punctured slot cycle

Fix an odd prime $K\ge5$. A finite witness on a cycle of $K$ slots gives a **single selector at every odd circumference $m$ coprime to $K$** on the following deletion-hereditary family. Place $K$ equally spaced centers on a circle of circumference $m$. Around each take a cluster of radius $m/(8K)$; successive clusters are disjoint. A mask belongs to the family if a rotation of these clusters contains all its marks, the marks in a given unwrapped cluster have the same coordinate parity, and these parities alternate with the slot index. Keep the usual requirement of no adjacent physical marks. Either global parity is allowed. On making one full turn both the lifted coordinate parity and slot-index parity reverse, so the definition does not depend on the cut. Empty clusters are allowed.

This includes an open chamber of pure $K$-mark masks near the regular polygon, with all of their submasks. For example, require every normalized gap to differ from $1/K$ by less than $1/(10K^2)$ and align one mark with the first center. The accumulated error puts each mark in the prescribed cluster. At each sufficiently large allowed $m$ this supplies $\Omega(m^{K-1})$ distinct ordered odd-gap lists and $\Omega(m^{2K-1})$ fully sharp decorated binary necklaces, a positive fraction within the $K$-descent layer for fixed $K$. The family also permits arbitrarily many marks per cluster as $m$ grows.

## The finite hypothesis

On the abstract $K$-cycle allow neighboring marks. Give all **proper** pure masks (all gaps odd, now of length at least one) an equivariant leader. Give all one-even-gap masks an equivariant choice of one of the even gap's endpoints. Require the physical nonwinner deletion parities of the [skeleton theorem](skeleton-lifting.md) for these ordinal choices. The full $K$-slot mask is deliberately omitted: it is rotation-invariant with no invariant leader.

A proper pure slot mask is the monomer set of a nonempty matching on the $K$-cycle. In each odd gap place a monomer at its starting mark, followed by dominoes. This is a bijection. The number of such rotation classes is $(F_{K-1}+F_{K+1}-1)/K$ with $F_0=0,F_1=1$, by splitting cycle matchings according to the presence of its closing edge. A one-even-gap mask starts with a distinguished domino followed by a linear tiling of the other $K-2$ places into monomers and dominoes. Its count is $F_{K-1}$. The finite hypothesis on $K$ slots is independent of $m$.

## Transfer of the certificate

For each physical gap $g$ round $Kg/m$ to its nearest integer. If its endpoints occupy clusters $r$ slots apart clockwise, the rounded value is $r$ because the total endpoint displacement is at most one fourth of a slot. Gaps within a cluster can round to zero; the closing gap through a full turn can round to $K$. The rounded gaps sum to $K$ and have precisely the physical gap parities. Importantly the rounded values are intrinsic to the observed mask even if several placements of the grid work. For every proper pure physical mask with fewer than $K$ marks, use its projected slot leader. For every almost-pure mask with positive projected even gap, use its projected endpoint bit except for the special upper layer described next.

For a full pure $K$-mask, start at any mark and put the clockwise sites in increasing lifted coordinates $x_0,\ldots,x_{K-1}$. Select the largest $Kx_i-im$. Changing the starting point adds a common constant cyclically, and coprimality prevents ties. On a one-even-gap mask with projected gaps $(2,1,\ldots,1)$, begin at the clockwise second endpoint $q$ of the even gap and enumerate the existing $K-1$ sites through its first endpoint $p$. Maximize the same score on those existing sites. If the maximizing index counted from $q$ is $i$, use bit $1-(i\bmod2)$. Inserting a new mark into the gap from $p$ to $q$ appends it last in this order. Thus either it wins (and its deletion imposes no condition), or the maximizing survivor is unchanged and its clockwise offset from the inserted mark is $i+1$. This proves all top pure deletions.

Changing the bit on $(2,1,\ldots,1)$ also respects its *lower* incidences. Apply the [endpoint-bit criterion](skeleton-endpoint-bits.md) to its ordinary-gap word. Removing the two gaps on the left, the two on the right, or one on each side gives three abstract children with identical gap data $(4,1,\ldots,1)$. They have the same old bit. Consequently neither possible replacement bit can violate a lower implication. All other pure or almost-pure masks with positive projected gaps still satisfy the certificate's parities under projection.

A physical almost-pure mask can have its even gap round to zero, in which case its other gaps round to positive odd integers. This mask is never a deletion child of a pure mask, since merging two positive odd projected gaps gives at least two. For a pair choose bit one. For four or more marks give it the bit opposite to its child after deleting both even-gap endpoints. This child's merged even gap is positive in slot units, so its bit is already defined; opposite bits make both lower implications vacuous. These cases cover all skeleton records. A physical mask with $d>1$ rotational repetitions repeats its rounded list $d$ times, so $d\mid K$. This forces $d=K$, requiring $K\mid m$, contrary to hypothesis. The full [lift](skeleton-lifting.md) therefore applies inside the deletion-hereditary family.

The induced graph includes the monotone words and all words with an admitted visible mask. Fully admitted circles are sharp. On excluded circles admitted omissions must be endpoints of marks whose deletion gives an admitted mask. Each such pair has opposite selection bits, and a join of neighboring pairs is independent by the [common-submask argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph). There is a small boundary case when there are only two marks and both can be hidden. If two eligible pairs touch, their starts differ by two; for sufficiently large $m$ such a pair is itself admitted in one cluster. At any allowed smaller order, even if the two-mark circle is excluded, its two singleton children give the same join test directly: on a singleton at $v$, away from its own endpoints the bit is $[i-v]_m\bmod2$. For starts $u,u+2$, the adjacent omissions $u+1,u+2$ on their respective singleton children both have bit zero. Thus sharpness holds also on the boundary.

## Verified slot counts

| $K$ | Proper pure classes | One-even-gap classes | Required ordinal deletions |
|---:|---:|---:|---:|
| 5 | 2 | 3 | 5 |
| 7 | 4 | 8 | 16 |
| 11 | 18 | 55 | 125 |
| 13 | 40 | 144 | 336 |
| 17 | 210 | 987 | 2,373 |
| 19 | 492 | 2,584 | 6,272 |
| 23 | 2,786 | 17,711 | 43,581 |
| 29 | 39,650 | 317,811 | 792,389 |
| 31 | 97,108 | 832,040 | 2,081,200 |

The [checker](check_slot_blowup.py) verifies the punctured compressed rank streams directly by physical deletion, independently of the SAT encoder. It also tests the transferred and lifted selector on perturbed physical grids with singly occupied slots, repeated marks per slot, and empty slots. For example, run `python3 investigation/check_slot_blowup.py 31 certificates/punctured-slots-31.ranks.gz`. Rank records are ordered by pure then almost-pure, followed by size and lexicographic gap tuple. The finite search uses the same implications as the [ordinary skeleton SAT encoder](prime_skeleton_sat.cpp), replacing the least odd gap three by one and omitting the full pure mask. The theorem for arbitrary prime $K$ is conditional on its punctured witness. The physical result is unconditional for all nine displayed values.
