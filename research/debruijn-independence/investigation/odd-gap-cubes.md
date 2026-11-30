# An exactly solvable family of overlapping necklaces

Choose odd $s\ge3$ and odd $g\ge7$, and put $m=3(s-1)+g$ and $n=m-1$. On a circle of $m$ sites put a descent on each bond in $D=\{0,3,\ldots,3(s-1)\}$. Of the bonds strictly inside each gap choose either the first or the second as the ascent. These choices give $2^s$ binary necklaces. Let $W$ contain every $n$-word occurring as a window of these necklaces. In either loop convention,

$$
 |W|=2^{s-1}(2m-s),\qquad
 \alpha(B_n[W])=2^{s-2}(2m-s-1).
$$

One optimum is sharp on every one of the $2^s$ individual odd necklaces. At $s=3$, however, a different independent set can be sharp on all eight necklaces and make a common odd-run hole matching impossible on this component. These are local results; agreement with the necklaces outside $W$ remains a separate constraint.

## The induced graph

The gap $g$ distinguishes a root, so every binary necklace has primitive period $m$. Changing the ascent between the first two available bonds flips the bit at offset two after the preceding descent. These $s$ mutable sites are separated by odd distances $3,\ldots,3,g$. On a circle labeled by $v\in\{0,1\}^s$, omitting mutable site $i$ gives the same word as omitting it in the circle labeled by $v\oplus e_i$. The shared word starts with an odd run of ones and ends with an odd run of zeros. These shared words are precisely the edges of $Q_s$ in the [odd-run matching construction](necklace-holes.md#an-unconditional-matching-that-preserves-every-descent).

To check for further identifications or shifts, no two distinct rotations of $D$ can differ only on three consecutive bonds. If $3\mid m$, a shift not divisible by three gives disjoint masks, and otherwise two distinct points of their symmetric difference lie at least three apart cyclically. If $3\nmid m$, differences $3a$ between marks for $-(s-1)\le a\le s-1$ are distinct modulo $m$: equality would make $m$ divide the difference of the indices, which has absolute value below $m$. A nonzero translation preserving at least $s-1$ marks is then $\pm3$, with discrepant sites separated by $3s$ and $g-3$ in the two cyclic directions, both at least four. All other translates have symmetric difference of size at least four.

Any two completions of a word differ at one site, affecting at most two consecutive bonds. Thus among the chosen circles they have the same aligned mask and differ at a mutable site. Every other window belongs to just one circle. Likewise, a shift edge between two words from $W$ comes from their consecutive omissions on a common $m$-circle. If the latter were outside the family, toggling either omitted site would give two members of the family differing at two adjacent sites. Their masks would agree outside three consecutive bonds, so they would have identical masks. Their binary strings could differ only at mutable sites, which are never adjacent. This proves that every actual shift between words in $W$ is already tested on one of the chosen circles. There are $s2^{s-1}$ shared words. Subtracting this from $m2^s$ window incidences gives the vertex count.

## Counting independent words

Choose some shared words, represented by a set $F$ of cube edges. Between successive mutable sites at distance $2k+1$ on a circle there are $2k$ private words. Regardless of the endpoints' choices one can take $k$ private words, except when both endpoints are selected, in which case the maximum is $k-1$. The paths have no further interactions. Hence the best size for fixed $F$ is

$$ 2^{s-1}(m-s)+|F|-b(F), $$

where $b(F)$ counts pairs of edges of $F$ at a common cube vertex having consecutive directions in circular order. Removing one shared word per conflict gives a conflict-free subfamily of size at least $|F|-b(F)$. In a conflict-free family at most $(s-1)/2$ edges meet each cube vertex; dividing this incidence bound by two gives at most $2^{s-2}(s-1)$ edges. Conversely fix $(s-1)/2$ pairwise nonconsecutive directions and take every edge of each such direction. All stars reach their bound without a conflict. This proves the formula; the maximum private-path extensions select $(m-1)/2$ words on each physical necklace.

## Why individual sharpness does not supply a matching of holes

There is a sharp threshold against local matching failure at $s=3$. More generally, let $S$ be independent and sharp on every circle, put $k=(s-1)/2$, and write $\ell=\alpha(B_n[W])-|S|$. Then the graph of unselected shared words has a matching leaving at most $\lfloor\ell/(k+1)\rfloor$ vertices unmatched on each side. In particular a perfect matching exists whenever $\ell\le k$.

Indeed, at the $s$ mutable sites of one sharp circle the cyclic membership bits alternate except at a single pair of equal bits, because the distances between sites are odd. Therefore $k$ or $k+1$ shared words are selected on each circle. For the $2^{s-1}$ cube vertices of either parity the sum of the selected shared degrees is the same number $|F|$. Since the selected circle incidences total $2^s(m-1)/2$, subtracting $|F|$ gives $|S|$. Substituting the optimum formula shows exactly $\ell$ vertices on each side have $k+1$ selected edges. All other vertices have $k$. The unselected graph has degrees $k+1$ and $k$, with just $\ell$ lower-degree vertices in each part. A left subset $T$ sends at least $(k+1)|T|-\ell$ edges to neighbors of capacity $k+1$ each. Thus $|T|-|N(T)|\le\lfloor\ell/(k+1)\rfloor$, proving the claim by Hall's deficiency formula.

For $s=3$ take precisely these unselected shared words, given as edges between three-bit cube vertices:

$$
 000{-}001,\quad 000{-}100,\quad 011{-}010,\quad 011{-}001,\quad
 101{-}111,\quad 110{-}111 .
$$

Every cube vertex has one or two selected shared words. A circle with one selected shared word has no adjacent selected direction pair, and a circle with two such words has exactly one. The private-path count therefore extends either kind to $(m-1)/2$ selections. All shared choices agree by construction, so the result is independent on $W$. Nevertheless the vertices $101$ and $110$ have the same single unselected neighbor $111$. Hall's condition fails at $\ell=2$, the least possible local loss by the preceding bound. The construction works at every even order $n\ge12$ with $s=3$; the large gap has length $n-5$. The [checker](check_odd_gap_cubes.py) verifies all physical shifts, the optimum construction and the obstructed construction.

## Obstructions inside two sharp full-graph certificates

There are even **globally sharp simple sets** admitting no common-hole matching of the prescribed odd-run kind. In both examples normalize the set by reversing words so that the alternating word starting in zero is selected.

* At $n=8$ the [114-word certificate](../certificates/binary-8-sparse-rc.bits) selects 10110110. The necklace 011011011 has this as its only distinct odd-run label, leaving no allowed hole. The same reasoning applies to 001001001 and its selected word 10010010.
* At $n=18$ the [124,174-word certificate](../certificates/binary-18.bits) is sharp at the prime circumference 19. The distinct necklaces 0010011001110010111 and 0011001110110111011 each have exactly one neighbor by an unselected odd-run word. In both cases that neighbor is 0010011001110110111. Hall's condition fails. The component contains eight necklaces and twelve shared labels; seven of the shared labels are selected. Its circular gap lengths are $4,5,3,4,3$, and the separation test on the descent mask holds. Thus the same private-path computation gives induced optimum 68, while this globally sharp set selects 65 words there.

The computation applies to arbitrary fixed decorated masks when their rotations satisfy the separation test above and the mutable sites are separated by odd distances of at least three. Even gaps can be present: fixing their ascent placement introduces no mutable site and preserves the distance parity between successive odd-gap sites. Thus the order-18 example is an actual sharp certificate containing the same cubical Hall obstruction. At a prime circumference the positive odd-run matching theorem for descent-dependent sharp sets has the additional hypothesis that memberships depend on nonempty descent positions. The present examples concern arbitrary sharp sets. Whether at least one capable choice always exists remains open. [Independent certificate and neighborhood checks](check_fixed_hole_obstructions.py)
