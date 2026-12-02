# Recursive block coloring for composite block counts

Let $q\ge3$ be odd, and suppose that the binary loop-retained necklace bound is attained at order $v-1$ for every divisor $v>1$ of $q$, including $q$ itself. Then for every odd block length $p\ge3$ the [prime block-color conclusion](forest-prime-block-color-lift.md) holds with this $q$. The required color ignores both the current $p$-block and the last bit of the immediately preceding block. It alternates with exactly one equality per primitive block period on every array. Consequently any synchronized binary $p$-block family can be sharp on its entire domain.

The hypothesis gives certified applications even as $p$ varies without bound. For instance $q=9$ uses only the sharp binary cuts at orders 2 and 8. At $m=27$ this fills every previously exceptional necklace in the two-bond neighborhood of the period-three descent center. The proof does not assert that the proper-divisor hypotheses are necessary. Sharpness at the top smaller order $q-1$ remains necessary for the universal color rule by the restriction with all block prefixes constant.

## Recursion at a Fourier tie

Use induction on the odd block count $q$. Split block $j$ into its integer-valued $(p-1)$-bit prefix $a_j$ and its last bit $\beta_j$. As in the prime construction use the sign of the imaginary part of $A_j=\sum_{k=0}^{q-1}a_{j+k}\zeta^k$ when it is nonzero, where $\zeta=\exp(i(\pi-\pi/q))$. If $\operatorname{Im}A_j=0$, the known $q-1$ prefix symbols from the other blocks identify at most one possible omitted prefix that makes the whole sum zero. It must be

$$
 a_j^*=-\sum_{k=1}^{q-1}a_{j+k}\zeta^k .
$$

If this is not a legal integer prefix, give the tie any value. Otherwise reconstruct the candidate primary circle with prefix $a_j^*$ and consider its least period $t\mid q$.

* If $t=1$, use the binary context color from the sharp order $q-1$ cut, on $\beta_{j+1},\ldots,\beta_{j+q-2}$.
* If $t=q$, fix an equivariant root of the reconstructed primary circle, for example the start of its least rotation. Use the parity of the clockwise index of $j$ measured from that root.
* If $1<t<q$, roots of the least primitive rotation give a known lattice of $t$-site packages. Group the binary $\beta$ track into these length-$t$ packages. By induction there is a package coloring for the $q/t$ packages, since every divisor of $q/t$ divides $q$. At position $j$, use the color of its package xor the parity of its zero-based offset in that package.

The third clause only needs accessible information. The unknown final bits are $\beta_j,\beta_{j-1}$. If $j$ lies inside its package, both are in the omitted package. If $j$ starts its package, the other unknown bit is at the very end of the preceding package, which the inductive coloring ignores. Thus each clause satisfies the promised information restriction.

## Why the colors work

For a real primary circle with nonzero Fourier amplitude the imaginary parts have at most one zero. Either tie bit makes the circular signs alternate except for one equality, as in the prime proof. Such a primary circle has primitive period $q$ because its nonzero amplitude rotates by a primitive $q$th root. Hence this is its true joint block period.

If the primary amplitude is zero, every reconstruction recovers the actual primary circle. At $t=1$ the full period is that of the final-bit track. At $t=q$ the full period is already $q$ and the alternating list anchored to the primary root has just one equality. In the intermediate case, let $e$ be the least cyclic period of the binary packages, counted in packages. The joint block period is $te$, since the primary circle imposes the $t$-site lattice. The package colors have one equality per $e$ packages. Replacing each bit by its alternating $t$-list preserves the number of equalities because $t$ is odd. This proves the recursive claim. The physical within-block alternation and the last-site correction are then justified by the same boundary argument as in the prime theorem.

## The complete order-26 neighborhood

The [integer checker](check_composite_block_color_lift.py) reads the exact order-2 and order-8 context colors, verifies them on every binary circle, and uses cyclotomic polynomial remainders for exact-zero reconstruction. On the 27-site domain of descent masks at Hamming distance at most two from a phase of the repeated 001 bond mask, it checks all 4,380 constituent necklaces, all 93,360 touched windows and both outgoing shifts of all 44,542 selected words. Every constituent necklace is sharp. It also tests all 512 binary final-bit tracks on a primary circle of period three to force the divisor-recursive branch. [Earlier projection counting 68 exceptions on the same domain](forest-typical-repeated-neighborhoods.md)
