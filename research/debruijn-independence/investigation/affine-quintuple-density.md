# Counting quintuple leaders forced away from both affine extrema

Let $D_{m,5}$ be the number of pure five-mark gap necklaces at prime circumference $m$. In any compatible skeleton choice, let $Q_m$ count five-mark necklaces whose leader is neither the minimum nor the maximum of $5x_i-im$. Then, uniformly in the compatible choice,
$$
Q_m/D_{m,5}\ \ge\ 353/3375-o(1)=0.10459259259\ldots-o(1).
$$
The local three-mark-to-five-mark crossing alone gives the bound $29/675$ even without using rigidity across different triple choices. Both estimates concern the fraction of five-mark pure necklaces. The [earlier reciprocal obstruction](affine-extrema-obstruction.md) also forces nonextremal quintuple leaders at every individual prime from 23 onwards.

## A single active triple forbids both extrema on all its small splits

Let $(b,t,s)$ be rooted at the active phase of a pure triple. Split $s=x+y+z$ into three odd gaps of length at least three. If $x,y,z<m/5$ and the two unsplit gaps $b,t>m/5$, then $B=(x,y,z,b,t)$ has its affine minimum at rank 3 and maximum at rank 0. Indeed, the consecutive score increments are $5g-m$, negative for the first three gaps and positive for the last two. Either extremum activates rank 2. The [two-gap rewrites](pure-gap-rewrites.md) contract rank 2 to the given active triple rooting, so $B$ must use a different leader. Every such $B$ has a unique run of three small gaps. Consequently its root and its originating triple are recoverable, and none of the resulting quintuples is counted twice.

Normalize all lengths by $m/5$. The odd-gap grid has spacing $10/m$, and the unrestricted number of quintuple necklaces satisfies $D_{m,5}\sim m^4/1920$. Every integration below is over bounded polytopes; lower gap limits of three and equality boundaries affect only lower-order terms.

**Without triple rigidity.** Consider a triple with all three normalized gaps larger than one. The number of ordered three-small-gap splits of a normalized length $v$ is
$$
(m/10)^2 f(v)+O(m),\qquad
f(v)=\begin{cases}
-v^2+3v-3/2&1\le v\le2,\\
(3-v)^2/2&2\le v\le3.
\end{cases}
$$
This follows by inclusion-exclusion on the number of bounded integral three-part compositions, or by slicing the unit cube by the sum of its three coordinates. The $O(m)$ bound is uniform, since each count is a sum of a fixed number of quadratic binomial coefficients with rounding errors of size $O(m)$.

Among the three gaps the smallest split count to leading order occurs at their largest length $S$. When $5/3\le S\le2$, the other lengths lie in $[5-2S,S]$. The concave quadratic $f$ has its minimum at an endpoint and $f(5-2S)\ge f(S)$, since $|5-2S-3/2|\le S-3/2$. When $S\ge2$, the other lengths lie in $[1,2]$, where $f\ge1/2\ge f(S)$. After rooting each necklace at its unique largest gap, the next gap ranges over a segment of length $3S-5$ for $5/3\le S\le2$ and $3-S$ for $2\le S\le3$. Ties occur on a lower-dimensional set. Thus the forced count is at least $(m/10)^4$ times
$$
\int_{5/3}^2(3S-5)f(S)\,dS+
\int_2^3(3-S)f(S)\,dS=145/648,
$$
up to $o(m^4)$. Multiplying by $1920/10^4$ gives $29/675$.

## Applying rigidity on triples

Any compatible pure skeleton at prime circumference lifts to a compatible equivariant descent selector by [the skeleton theorem](skeleton-lifting.md). The [pair rigidity classification](pair-selector-rigidity.md) shows that its pure triples all use the affine maximum, or all use the affine minimum after reversing the global orientation.

This corollary also follows directly from the pure phase graph. If a gap length ever occurs as first in an active triple rooting, color it zero; if it ever occurs as the middle gap, color it one. These two roles are mutually exclusive: for any active words $(a,b,c)$ and $(b,d,e)$, their equal total gives $a+c=d+e$, and a transfer forbids their simultaneous use. Unused lengths may be colored arbitrarily. Every pure triple must have exactly one active phase, so its three gap colors cannot all agree. The integer coloring classification in the [pair rigidity proof](pair-selector-rigidity.md) applies to all odd gap lengths from 3 to $m-6$. Up to interchanging colors, it assigns the opposite colors to the two sides of $m/3$. There is only one transition from zero to one in any nonmonochromatic cyclic triple. The root of the active phase is therefore determined by which adjacent gaps lie on the opposite sides of this single threshold.

In the minimum orientation, at the root of $(b,t,s)$ the affine scores are $0,3b-m,3b+3t-2m$. The root phase is one exactly when rank 1 is the minimum, or $b<m/3<t$. The maximum orientation reverses these inequalities. Interchanging the two consecutive large gaps is a bijection between the two families of quintuples, so their counts agree.

In units $m/5$, count $x,y,z\in(0,1)$ and $1<b<5/3<t=5-b-x-y-z$. There is no lower bound of one on the triple gap $s=x+y+z$ in this calculation. The counting volume is
$$
\int_{1}^{5/3}F(10/3-b)\,db=\int_{5/3}^{7/3}F(v)\,dv=353/648,
$$
where inclusion-exclusion on three coordinates of the unit cube gives
$$
F(v)=\tfrac16\sum_{j=0}^3(-1)^j\binom3j(v-j)_+^3.
$$
Every lattice point under these strict inequalities is a different forced quintuple. Dividing its asymptotic count $(m/10)^4(353/648)$ by $D_{m,5}$ proves $353/3375$.

The [checker](check_affine_quintuple_density.py) evaluates both integrations in rational arithmetic and enumerates physical five-gap shapes. It verifies each forced leader in both orientations directly from the affine scores and checks distinctness of all reported quintuples.
