# An attainable one-necklace repair that requires exponentially many word changes

For every odd $m\ge65$, put
\[
d=\lfloor m/12\rfloor,\qquad
q=\max\{a\le m/3:a\text{ odd}\},\qquad
K=2\lfloor(m+1)/4\rfloor.
\]
There is an independent set $S$ of the simple binary de Bruijn graph of order $m-1$ and a circle $C$ one word short of sharpness with the following properties.

* The minimum number of changes to sharpen $C$ while retaining **every previously sharp circle** is exactly $D=q+(K-1)(3^d-1)$.
* A global independent repair can also preserve or increase **every circle count**, including those previously below their bounds. The minimum support for this stronger repair is between $D$ and $2D$. It strictly increases the size of the independent set.

Thus attainable single-target repairs for the all-circle nondecrease condition can require $\Theta(m3^{\lfloor m/12\rfloor})$ changes. Moreover one can start within $O(m6^d)$ words of the true independence number and retain the same exponential lower bound and an attainable all-counts repair. The construction selects the seed; it does not impose this distance on the individual published certificates. [Boundary expansion for the same repair condition](forest-boundary-core-expansion.md) · [An exact cost for a near-optimal order-32 seed](forest-exact-repair-size.md)

## A tree made of binary circles

Write $f_u=\lfloor um/6\rfloor$ for $u=0,\ldots,5$. For $1\le l\le d$ define
\[
 A_l=\{f_u+2(l-1):0\le u<6\}.
\]
The sets are disjoint, and no two sites in their union $A$ are adjacent around the circle. Indeed successive $f_u$ differ by at least $2d$, including across the wrap.

Choose a binary circle $C$ at Hamming distance greater than $2d+4$ from every nontrivial rotation. Here is an elementary existence proof. For independent uniform signs $X_i$, let $Z_t=\sum_i X_iX_{i+t}$. Hamming distance at shift $t$ is $(m-Z_t)/2$. The shift edges form disjoint simple odd cycles for every nonzero $t$. In the expansion of $\mathbb E Z_t^4$, a nonzero term requires even vertex degrees among the edges of odd multiplicity. There is no such nonempty even-cardinality edge set of size at most four, since the cycles are odd and have length at least three. Thus only paired edges contribute and $\mathbb E Z_t^4=3m^2-2m$. For $m\ge49$, distance at most $2d+4$ gives $Z_t\ge m/2$. The fourth moment and a union bound over shifts give probability less than $48/m<1$.

For each prefix choice $a_1\in A_1,\ldots,a_l\in A_l$, include the circle obtained from $C$ by flipping $T=\{a_1,\ldots,a_l\}$. Include $T=\varnothing$ as the root. The resulting prescribed family is a rooted tree with six children per nonleaf. Trace position $i$ omits physical site $i$ and reads forward starting at $i+1$.

The rotation separation forces all equal words and shift arcs in this family to have their natural alignments. Indeed a wrong alignment agrees on at least $m-2$ positions outside at most $2d$ flips. In natural alignment two circles share a word only if their masks differ at the one omitted site. This happens precisely at a parent-child edge. Two masks can supply the endpoints of a shift only if their difference is contained in its two consecutive omission sites. A two-site difference is impossible here because $A$ has no adjacent sites. For a one-site difference the shared word makes the arc an arc of one of the two circles. Consequently **any** independent traces agreeing on the unique word shared by each parent and child define a globally independent union when all other words are left out.

## The root and its descendants

Partition $m$ into three odd blocks of lengths $q$ or $q+2$, starting at site $\lfloor m/12\rfloor$. Every block contains exactly two sites of $A_1$. The block boundaries differ by less than three from $m/12,5m/12,9m/12$, since each block length differs from $m/3$ by less than two. These ideal boundaries are halfway between multiples of $m/6$, and $m/12>4$ leaves room for the floors defining $f_u$. Give each block the alternating trace beginning and ending at zero. The root then has $(m-3)/2$ selected positions. Every sharp trace reverses at least one complete block. Two successive whole blocks avoid its unique $00$ edge internally and across their mutual junction, so the new trace alternates throughout them; their odd lengths give opposite new starting bits. Reversing just a shortest block makes the root sharp and changes exactly $q$ words. [Three-block argument](forest-quadratic-ring-repairs.md)

At a child reached by flipping site $j$, let $b$ be its required old membership at $j$. Give it the sharp trace with $00$ edge at $h,h+1$, where $h=j+K-2+b$ modulo $m$. This trace does have bit $b$ at $j$. To see the cost of reversing it, put the old $00$ edge at $0,1$ and index $t=1,\ldots,m$ with $t=m$ representing zero. The bit at $t$ is $(t-1)\bmod2$. Every reversal of this bit in another sharp trace changes a single even-length run from site 1 clockwise or site 0 counterclockwise. The two shortest possible runs in these directions have lengths $t$ and $m+1-t$, each rounded up to an even integer. Our choice makes $t=m+2-K-b$, so the shorter even length is exactly $K$.

For a nonleaf child, each of these shortest runs contains **exactly three** sites of $A_{l+1}$, where $j\in A_l$. To check this, measure offsets from $j$. The next class has six offsets differing by less than one from $2+um/6$ for $u=0,\ldots,5$. Its $u=3$ offset is at least $2+\lfloor m/2\rfloor>K$. The first three offsets are at least 2 and at most $\lceil m/3\rceil+2<K-2$. The last three are at least $K+1$ and at most $\lceil5m/6\rceil+2<m-1$. Thus they lie on opposite sides of the old hole and stay away from the neighbors of $j$. The two runs extend from opposite ends of the hole toward $j$ and overlap only within $j-1,j,j+1$. No next-class site is there. Every longer reversal in either direction contains its corresponding shortest run. The starting set now takes the assigned traces throughout the tree.

## Exact cost and all previously sharp circles

After any successful change of the root, at least two first-level children receive a reversed bit. Each such child must change at least $K$ of its words, forcing at least three of its children to reverse their shared bit. Continue to depth $d$, keeping only two first children and three successors at each later step. This forces $2(1+3+\cdots+3^{d-1})=3^d-1$ nonroot nodes. Each contributes at least $K$ changes. Counting the root and these nodes can duplicate at most one word at each tree edge, giving the lower bound $D$.

For equality, reverse a shortest root block. At each changed child use the shorter reversal of length $K$, and keep every other child's trace unchanged. The changed subtree has exactly the branching counts just given. Exactly one changed word is shared along each of its edges, and there are no other overlaps. The shift test for the tree proves the global independence of the resulting union $T$, which has distance $D$ from $S$.

Every other nonconstant circle with an old selected word has full period and meets at most seven tree circles. In fact it is represented by a mask $U$ at one flip from a tree mask, so $|U|\le d+1$. Rotation separation ensures full period and rules out further alignments. If adding a site to $U$ gives a tree prefix, exactly one class in that prefix was missing, giving at most six possibilities. Such a $U$ has no repeated class and can have at most one tree neighbor by removal. If no addition produces a tree mask, at most two removals can do so, since two choices require a single duplicated class. Each neighboring circle shares just one word. Thus $U$ has at most seven old selections, below its circle bound. Circles disjoint from the tree have zero; its separation also rules out constant words in the support. This proves the exact result with all previously sharp circles protected.

## Restoring the remaining circle counts

An exterior circle that loses count in $T$ has a removed word, hence a uniquely aligned mask $U$ at one flip from the tree. Choose a common set $J$ of $(m-1)/2$ pairwise nonadjacent physical omission sites. At most 24 sites on $U$ need be avoided to exclude all coincidences or shift conflicts with the tree.

Indeed each of at most seven neighboring tree masks differs from $U$ in one site, so excluding that site and its immediate neighbors costs at most 21 positions. Two-site differences can create shifts only if those two sites are adjacent. If $U\subset A$ this is impossible. Otherwise $U$ has a single flip $a$ outside $A$, inherited from its representation as a one-flip neighbor of a tree node. Any adjacent two-site difference with a tree mask must include $a$, so it costs at most the further three sites $a-1,a,a+1$. Other masks cannot share words or shifts with $U$. Distinct alignments remain excluded by the choice of $C$.

For every losing exterior circle, add selections from its remaining $J$ positions until its old count is restored. At $m\ge65$ there are at least eight safe choices, and the old count was at most seven. Any additions on distinct or equal circles are mutually independent: their omissions are in $J$, and a wrong alignment would contradict the $2d+4$ rotation separation since the two masks have size at most $d+1$. The additions avoid all tree words and their selected neighbors. Each original removal belongs to the tree and therefore to at most one exterior circle, so the sum of positive exterior losses is at most the number of removals and at most $D$. This gives a repair of support at most $2D$. Finally each word lies on exactly one completion circle of either weight parity. Summing over the root's parity shows the global independent size strictly increases.

## Grafting into a near-maximum background

Let $B$ be any independent set, including a maximum one. Let $W$ contain all words of the tree and all the auxiliary additions of the all-counts repair, and discard from $B$ the words of $W$ and their shift neighbors. The remaining set $E$ is disjoint from, and has no shift edges to, either the tree seed $S$ or its repaired set $T^+$. Thus $S\cup E$ and $T^+\cup E$ are independent. The root and every tree trace in the new seed are unchanged, so every admissible repair still has support at least $D$. Adding the same $E$ to both sets leaves every circle-count difference unchanged, so the all-counts repair of support at most $2D$ still works.

There are $(6^{d+1}-1)/5$ tree circles, at most $m$ words per circle, and at most $D$ auxiliary words. Each has at most four shift neighbors. The new seed therefore has size at least $|B|-O(m6^d)$. In particular this can be within $O(m6^d)$ of the true maximum, an exponentially small proportion of the graph when $d=\lfloor m/12\rfloor$. The same argument holds at every smaller chosen depth with the corresponding $D=q+(K-1)(3^d-1)$, including depths growing faster than $\log m$ and slower than $m$.

The [physical checker](check_forest_exponential_repair.py) constructs both repairs, computes the exact tree minimum by a separate dynamic program, and verifies the final shift edges and all changed circle counts.
