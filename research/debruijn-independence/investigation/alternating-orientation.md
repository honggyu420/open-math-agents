# Two nested strings determine the orientation of a sharp set

Let $n=2h\ge4$. For $0\le k\le h$ form the two $n$-words

$$
A_k=(01)^k0^{n-2k},\qquad B_k=0^{n-2k}(10)^k.
$$

They are reversals. At $k=h$ these are the two alternating words; exactly one belongs to any independent set attaining the necklace upper bound in either loop convention. [Alternating-pair theorem](periodic-tests.md)

**Simple graph.** For every sharp set, the ordered membership pairs on $(A_k,B_k)$ start with $(1,1)$ at $k=0$. At some $1\le k_0\le h-1$ they change to $(1,0)$ or $(0,1)$ and retain that same ordered pair through $k=h$. In particular at least one of $A_k,B_k$ is selected at every weight in this range. Once one is absent, the choices on all the remaining pairs are fixed.

**Loops retained.** The pair at $k=0$ is $(0,0)$. From $k=1$ through $h$, every pair is $(1,0)$ if $A_h$ is selected and $(0,1)$ if $B_h$ is selected. Applying this also to the complemented set prescribes one selected and one unselected word at *every* weight $1,\ldots,n-1$, from the choice between the alternating words alone. Consequently two sharp loop-retained sets selecting different alternating words disagree on at least $2(n-1)$ memberships.

A subsequent [endpoint theorem](first-endpoint.md) proves $k_0=1$ for every sharp simple set, so its orientation is visible from weight one in both conventions.

## Transfer across an interval of even length

For $1\le k\le h-1$ consider the $(n+1)$-bit circle
$$
(10)^{k-1}1\,0^L,\qquad L=n-2k+2\ge4 .
$$
Its unique long zero run makes it primitive, including for $k=1$. Index the zeros of that run as $1,\ldots,L$ in forward order. Omitting zero $i$ gives the window $0^{L-i}(10)^{k-1}1\,0^{i-1}$. In particular omissions $L-1$ and $2$ give $A_k$ and $B_k$.

Travel from omission $L-1$ through the end of the zero run and the entire alternating segment, then stop at zero $2$. This arc has $2k+2$ edges. Omitting the first and last ones of the segment gives $A_{k-1}$ and $B_{k-1}$, at distances $2$ and $2k$ along the arc. For $k=1$ these two omissions coincide. Thus the four marked memberships occur in the order
$$
A_k,\ A_{k-1},\ B_{k-1},\ B_k
$$
at even distances from one another. Every sharp necklace alternates except on one edge with two unselected endpoints. Across an even distance its endpoint memberships differ precisely if the exceptional edge lies on that portion. Therefore the four marked memberships, in the displayed order, change at most once. If the inner pair differs, the outer pair must have the same two values in the same order. If an outer pair is equal, the inner pair has that same common value.

In the simple graph $A_0=B_0=0^n$ is selected. Recursion excludes $(0,0)$ at every level through $h-1$. At the last step $A_{h-1}$ is adjacent to $B_h$ and $B_{h-1}$ to $A_h$. Whichever alternating word is selected therefore excludes its opposite partner at $h-1$. The pair at $h-1$ differs and agrees in orientation with the alternating choice. This proves the threshold assertion.

With loops retained, $0^n$ is excluded. In the unique weight-one necklace the two windows immediately flanking $0^n$ are $10^{n-1}$ and $0^{n-1}1$. They are shift-neighbors of each other. They cannot both be selected, and if both were absent there would be two consecutive equal-membership edges on the necklace. Exactly one is selected, so its unique equal edge is incident with $0^n$. The windows at distance two on the two sides are $A_1$ and $B_1$. Their memberships are opposite. The even-interval argument propagates that orientation through level $h-1$, and the same alternating-word adjacencies settle level $h$. Complementation interchanges the two alternating words and transfers the result to weights $n-h,\ldots,n-1$. The distance bound counts two different words at each weight, counting weight $h$ just once.

## Unique reconstruction from either parity of Hamming weight

Two sharp full sets for the same loop convention that agree outside a collection of isolated Hamming weights must agree everywhere. In particular, specifying **only the even-weight memberships**, or **only the odd-weight memberships**, uniquely determines a sharp set if one exists.

The [disagreement-arc argument](middle-gluing.md) shows that two such sets can differ only by exchanging the two alternating words. Their words at weight $h-1$ then agree, and the orientation theorem shows that equal memberships on $A_{h-1},B_{h-1}$ force the same choice at $h$. This rules out the exchange. The restriction $n\ge4$ matters: at order two the loop-retained singletons $\{01\}$ and $\{10\}$ give distinct sharp sets with the same even-weight memberships. The order-two simple maximum is uniquely $\{00,11\}$.

As a further consequence, at $n\ge4$ **every ordinary rotation orbit of a nonconstant word has a member forbidden by a selected neighbor at a different weight**. After deleting all such forbidden vertices from a single nonconstant orbit, every nonempty remaining path has an odd number of vertices and the sharp set selects its unique maximum. Otherwise a different maximum filling of one orbit would change only that weight while preserving the size and independence of the full set. An unblocked nonconstant cycle also has multiple maximum fillings. The [even-weight reconstruction](even-weight-reduction.md) uses this rigidity to recover all odd memberships without searching.

## Distance between the two loop conventions

If $S$ is sharp in the simple graph, let $r$ be its threshold in the theorem and $r'$ the corresponding threshold for its bitwise complement (the set obtained by complementing every word). For any sharp loop-retained set $T$,

$$
|S\mathbin\triangle T|\ \ge\ n+1+
2\left(\left\lfloor r/2\right\rfloor+\left\lfloor r'/2\right\rfloor\right).
$$

The [layer recurrence](../loop-transfer.md) gives at least one disagreement in each weight and exactly one fewer word in $S$ than in $T$ at every odd weight. At each odd $k<r$, $S$ nevertheless contains both $A_k,B_k$ while $T$ contains just one. This forces at least one deletion and two insertions in the layer. Complementation gives the same improvement in each weight $n-k$ for odd $k<r'$. These two lists are disjoint. A sharp simple set at minimum distance $n+1$ from any sharp loop-retained set must therefore have both thresholds equal to one.
