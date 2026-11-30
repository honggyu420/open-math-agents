# Packing necklace matchings outside an arbitrary independent set

Let $n=2k\ge4$ and $m=n+1$. The bipartite necklace graph has one vertex for each rotation orbit of binary $m$-tuples, with parts distinguished by weight parity. Its edges are labeled by $n$-words. The edge labeled $w$ joins the necklaces of $w0$ and $w1$. Keep parallel edges as distinct labels. The primitive period $p_C$ of a necklace $C$ is its orbit size.

**Theorem.** If $m$ is prime, the graph on nonconstant necklaces contains $k$ edge-disjoint perfect matchings avoiding any independent set $S$ of $n$-words, for either loop convention. For an arbitrary loop-retained independent set there is also a perfect matching of the *whole* necklace graph avoiding $S$. No sharpness or maximality assumption on $S$ is needed.

**Square construction at every circumference.** First remove the two constant words from $S$ if present. The resulting $S'$ is independent with loops retained. An edge of the ordinary cube $Q_m$ has a unique varying coordinate $i$. Give it the word label read cyclically immediately after $i$, omitting coordinate $i$. Rotation acts freely on the cube edges, and each word label has exactly $m$ lifts. At any cube vertex the two edges in consecutive directions have consecutive window labels. Both cannot lie in $S'$. This includes a constant cube vertex, where the repeated constant window was removed from $S'$.

For a fixed pair of consecutive directions, partition the cube into squares on those two directions. On every square the forbidden edges form a matching. One of its two perfect matchings therefore survives. Take one on each square. Use the $k$ disjoint pairs of directions $(0,1),(2,3),\dots,(2k-2,2k-1)$. The resulting $k$ physical cube matchings are edge-disjoint and each covers every cube vertex.

**Prime circumference.** Project their union to necklace edges, giving each chosen cube edge weight $1/m$. Every labeled edge receives at most one unit, and total weight at each orbit $C$ is $kp_C/m$. Each weight-parity part has one constant orbit of size one. Every other orbit has size $m$. Delete both constant orbits. Each of the $q=(2^{m-1}-1)/m$ remaining vertices per side has weight at most $k$. The surviving total weight is $kq-k/m$, since exactly $k/m$ leaves the nonconstant left vertices for the unique right constant. All surviving labels avoid the original $S$, because re-enabled constant labels only touch deleted orbits.

Use a bipartite flow with vertex capacity $k$ and labeled edge capacity one. The fractional flow has value strictly greater than $kq-1$. Integrality gives a flow of value $kq$, a spanning $k$-regular bipartite subgraph. Removing perfect matchings successively gives $k$ disjoint ones. Their union also has the loop-retained balanced marking degrees $(p_C-1)/2$ on the whole graph. This last statement concerns the degree prescription only. [Directed cycle requirements for a roundable marking](balanced-markings.md)

For a full loop-retained matching, a single physical cube matching suffices. For any collection $T$ of left orbits, its surviving neighbors satisfy $\sum_{C\in T}p_C\le\sum_{C\in N(T)}p_C$. At prime circumference each side of this inequality consists of terms of size $m$ and at most one term of size one. One extra orbit on the left would give strictly greater total weight even if the left includes the constant and the right does not. Hence Hall's condition holds for the full graph.

**Sharp universal packing number.** Take $S$ to be the one-hot words with their one in an even position. They form an independent set in both conventions because shifting to another one-hot word moves its occupied position by one cyclically among $2k$ positions. The necklace with one occupied bit has only $2k$ incident nonconstant labels. Exactly $k$ are forbidden, leaving degree $k$. For comparison, a sharp simple independent set has $k+1$ disjoint compatible matchings when $m$ is prime, because its nonconstant residual graph is $(k+1)$-regular. [Sharp-set argument](necklace-holes.md)

## A bounded missing degree sum at composite circumference

Use the surviving square matchings for *every* consecutive direction pair. Take half their sum and project with weight $1/m$ per physical edge. The resulting fractional edge set $f$ has degree $p_C/2$ at every necklace and respects unit capacities since every physical direction lies in exactly two pairs. As before, temporarily restored constant labels are immaterial to the integral degree target $b_C=(p_C-1)/2$, whose value at constants is zero.

There is an integral edge set disjoint from $S$ with degrees at most $b_C$ and total size within
$$\left\lfloor\frac{mN/2-2^{m-1}}{2m}\right\rfloor$$
of $\sum_{C\text{ left}}b_C$, where $N$ is the total number of necklaces. To see this, use the bipartite flow with upper bounds $b_C$ and unit edge capacities. The deficiency from its target is the largest value of $b(A)-b(B)-e(A,R\setminus B)$ over subsets $A$ of the left part and $B$ of the right part, where $e$ counts available labels. Write $t=|B|-|A|$ and $d(C)=m-p_C$. Comparing the cut to the flow $f$ bounds its deficiency by $t/2$. Comparing it to zero capacity gives the second bound $(d(B)-d(A)-(m-1)t)/2$. Taking the weighted average with weights $(m-1)/m,1/m$ bounds the deficiency by $(d(B)-d(A))/(2m)$, at most $(mN/2-2^{m-1})/(2m)$ because the right orbits partition $2^{m-1}$ tuples. Integrality gives the floor.

This proves the full balanced degree prescription even at composite circumference $9$. At word lengths $32$ and $34$ the possible edge deficit is respectively at most $31$ and $5$. In general it is $O(2^{m/3}/m)$: the numerator is $\sum_{j=1}^{m-1}2^{\gcd(m,j)-1}$ by orbital counting on odd-weight tuples. At most two terms have greatest common divisor $m/3$, and all other terms have divisor at most $m/5$. These are bounds on the balanced marking problem with a specified forbidden independent set; the directed-cycle restrictions are additional.

The [checker](check_avoiding_factors.py) verifies the flow on every simple-independent set at order four and on reproducible larger examples, and verifies the sharp obstruction at each tested prime circumference.

## A direct formula for the fractional factor

For the half-degree construction there is also a proof on the context graph alone. Delete the constants from the forbidden set and give a context color one if it is the head of a remaining forbidden word, zero otherwise. Independence ensures that each forbidden arc goes from zero to one. On each word $x:u\to v$ put
$$f(x)=(1+c(u)-c(v))/2.$$
This lies in $[0,1]$, vanishes on every remaining forbidden word and has incident sum $p_C/2$ on each necklace by telescoping. In the simple convention the capacity demanded at both constant necklaces is zero, so their incident labels can be dropped when taking the final integral factor. Substituting this explicit $f$ in the cut bound above gives the same prime packing and composite deficit.
