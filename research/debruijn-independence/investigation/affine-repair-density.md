# A positive fraction of affine leaders must change

At prime circumference $m$, write $D_m$ for the number of pure gap necklaces. Every compatible choice in the pure skeleton differs from the affine-minimum choice on at least
$$
\left(\tfrac12\rho^{-22}-o(1)\right)D_m
$$
necklaces as $m$ tends to infinity through the primes. Here $\rho^3=\rho+1$ and $\tfrac12\rho^{-22}=0.0010286193\ldots$. The same statement holds for distance from the affine **maximum**. This is a restriction on possible compatible witnesses. It does not assume such a witness exists at every prime.

Use the [affine crossing criterion and necklace count](affine-crossings.md). Put $M=m-22$. Start from a pure gap necklace $G$ of weight $M$ and size $u$ with $11/2\le M/u\le13/2$. Root it at a minimum affine score of its own circle; break ties by the least resulting word. Append the six gaps $(3,3,7,3,3,3)$. The resulting upper word $U$ has $k=u+6$ marks. For all sufficiently large $m$ its upper mean $m/k$ is greater than 5, less than $M/u$, and every nonempty suffix of the six added gaps has mean at most 4. All copied prefixes have average at least $M/u$. This proves that the start of $G$ is the unique upper affine minimum.

Put $\lambda=m/(k-2)$. The hypothesis $M/u\ge11/2$ gives $\lambda\le M/u$, and for large $m$ we have $5<\lambda<7$. All copied prefixes have normalized lower-tilt scores $x_i-i\lambda\ge0$. At ranks $u,u+1,u+2,u+3$ the scores are respectively
$$
4\lambda-22,\quad 3\lambda-19,\quad 2\lambda-16,\quad\lambda-9.
$$
The first two appended gaps of 3 lower these scores. The score $2\lambda-16$ is negative and is a strict new record at odd rank $u+2$. Its outgoing gap of 7 raises the score. The criterion gives a conflicting lower child by deleting ranks $u+4,u+5$. The lower affine winner is exactly the record at rank $u+2$.

Root each necklace at its own affine minimum. In these coordinates the upper word reads $(G,3,3,7,3,3,3)$, and the smaller word reads $(7,9,G,3,3)$, where the 9 joins the three trailing threes. Hence one recovers $G$ from **either endpoint** of this conflicting edge. Distinct bases produce distinct uppers and distinct lowers. A pure necklace can be incident to at most two edges in this family. Every compatible assignment must change the leader on an endpoint of every edge, so at least half the number of edges must change.

The number of eligible base necklaces is $(1-o(1))D_M$. The estimate for means below $11/2$ was proved in the [positive construction](affine-crossings.md). For the other tail take $P(z)=z^3/(1-z^2)$ and $z=4/5$. Then $P(z)=64/45>1$. The number of gap words with $u<2M/13$ is at most $O(M)z^{-M}P(z)^{2M/13}$. The exponential base $(5/4)(64/45)^{2/13}<1.324<\rho$, as can be checked by raising to the thirteenth power. Finally $D_{m-22}/D_m\to\rho^{-22}$, which proves the claim for minima.

For maxima, reflect physical sites by $x\mapsto-x$. The affine scores change sign up to an additive constant, so the two extrema are exchanged. An original phase at a site $j$ with winner $t$ becomes the same phase at the reflection of the predecessor of $j$: the two distances are $[t-j]_k$ and $[-1-(t-j)]_k=k-1-[t-j]_k$. Reversing a transfer exchanges the two sides of the gap. Reversing a contraction exchanges the two consecutive erased positions, and the predecessor of the lower rooting is the new first survivor. Hence reflection preserves the phase-conflict graph and takes compatible choices to compatible choices. Applying the minimum bound after reflection proves the maximum bound.

The [checker](check_affine_repair_density.py) verifies both affine winners in physical coordinates, the conflicting erasure, and injectivity at each endpoint for all eligible base necklaces at the specified circumferences.
