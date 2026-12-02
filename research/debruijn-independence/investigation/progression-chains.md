# Compatible leaders on every pure triple and every arithmetic-progression necklace

Fix an odd prime circumference $m$. Retain every pure mask of size at most three and every pure cyclic arithmetic progression of every size, together with every incident one-even-gap mask. Impose all skeleton endpoint conditions involving these pure masks, including the conditions shared by consecutive odd sizes. This induced problem always has compatible equivariant leaders and endpoints. The affine minimum on **every retained mask**, at every size, gives such a solution. It has phase zero at **every tied maximum** of the alternating gap sum.

A progression with $k\ge3$ marks is a proper interval in its step order, since $k\le m/3$. Its step is unique up to sign and its two ends are admissible leaders against constraints internal to its own rotation class. See the [progression classification](progression-leaders.md). Orient its step by the ordinary integer representative $1\le r<m/2$, so a physical translate takes the form $P_k(r)=\{0,r,\ldots,(k-1)r\}$ modulo $m$. The affine score of rank $i$ is $kx_i-im$ for clockwise coordinates $x_0<\cdots<x_{k-1}$. Changing the physical root adds a common constant to the unwrapped scores. Coprimality of $k,m$ gives a unique minimum.

**An affine minimum on a pure progression satisfies all the maximum pivots.** Consider $P+r$ versus $P$. These two pure masks differ by replacing 0 with $kr$. Their common part has exactly one even gap, into which both the departing and incoming sites must fit. Replacing $kr$ by 0 therefore preserves its place in circular order. Consequently advancing each progression term to the next and sending the last back to 0 is a rotation of the $k$ ordered sites by a fixed number $h$ coprime to $k$. In particular $r$ has physical rank $h$, and the time index of physical rank $i$ is $j_i=[i h^{-1}]_k$.

Put $\Delta=kr-hm$. For every time step before the last, adding $r$ wraps the physical position across $m$ exactly when adding $h$ wraps its rank across $k$: the new site ranks below $r$ exactly in that case. Starting from time and rank zero, it follows that
$$k x_i-im=j_i\Delta.$$
Thus the affine minimum chooses the first end when $\Delta>0$ and the last end, at rank $[-h]_k$, when $\Delta<0$. The number $\Delta$ cannot vanish.

In the even gap of the common part, replacing 0 by $kr$ displaces the site by the signed amount $\Delta$. Indeed the last time term at rank $k-h$ has $x_{k-h}+r=m+\Delta$. If positive, $\Delta<r$ and the replacement falls on the outgoing side of 0. If negative, $m+\Delta\ge r$ places it on the incoming side. Label the incoming site's slot by 0. The replacement adds $\Delta$ to $g_{k-1}$ and subtracts $\Delta$ from $g_0$. On the other hand the new gaps are just the old gaps shifted by $h$ places. For the alternating sums this gives
$$
S_{[-h]_k}=S_0,\qquad
S_{[i-h]_k}=S_i+2(-1)^i\Delta\quad(1\le i<k).
$$
For $\Delta>0$, a maximizing index cannot be even and nonzero. Every other possible maximizer has even clockwise rank distance to the first end. For $\Delta<0$, an index $[i-h]_k$ with even nonzero $i$ cannot maximize. Every remaining position has even distance to the last end at $[-h]_k$. This proves phase zero at every maximum, for any pure progression and all $k\ge3$.

**Step rigidity.** Two distinct pure progression rotation classes of the same size $k\ge5$ cannot impose opposite endpoint demands together. For classes of sizes $k,k-2$ with $k\ge7$, a shared conflict requires the same step up to sign.

To see this, write the larger progression in its own step coordinates as $I=\{0,\ldots,k-1\}$. By the [two phase moves](pure-gap-rewrites.md), masks in any same-size conflict share $k-1$ sites in suitable rotations. In a cross-size conflict the smaller one is contained in the larger. Let $s$ be the step of the other progression, in these interval coordinates. At least $k-3$ successive pairs of that progression lie wholly in $I$. Indeed, omitting one term from a sequence of $k$ destroys at most two of its $k-1$ consecutive pairs. A contained sequence of length $k-2$ already has $k-3$ such pairs. Thus $|I\cap(I+s)|\ge k-3$, which gives $d=\min([s]_m,[-s]_m)\le3$ whenever $k\ge5$. For $d=2,3$, the progression has all clockwise gaps at least $d$ in interval coordinates, because even its closing gap is at least $m-(k-1)d\ge d$. The interval $I$ then holds at most $\lceil k/2\rceil$ terms, fewer than $k-1$ for $k\ge5$ and fewer than $k-2$ for $k\ge7$. Hence $d=1$ in these cases.

**The bottom two sizes.** On every pure triple, choose the mark minimizing $3x_i-im$, where the sites $x_i$ are in clockwise order. The [single-layer proof](skeleton-tilings.md) works with the minimum throughout. Therefore these leaders are mutually compatible. They also satisfy every maximum alternating-gap zero prescription by the [triple pivot calculation](pure-gap-rewrites.md).

For any pure five-mask with physical clockwise gaps $g_0,\ldots,g_4$, write $j$ for the second of two consecutive sites to be removed and $q$ for the next surviving site. The three-mask resulting from removal has gaps starting $u=g_{j+1}$ and $v=g_{j+2}$ at $q$. Its phase at $q$ is one exactly when its affine-minimum leader is the second mark. The three affine scores rooted at $q$ are $0,3u-m,3u+3v-2m$. Thus the cross-size constraint from this triple is exactly
$$
3g_{j+1}<m<3g_{j+2}\quad\Longrightarrow\quad E_j=0.
$$
This accounts for all pure triple children, including triples with three distinct gaps.

Write a five-progression as $P_5(r)$ with $0<r<m/2$. The physical orders of its term indices in the three ranges $0<r<m/4$, $m/4<r<m/3$, and $m/3<r<m/2$ are respectively $(0,1,2,3,4)$, $(0,4,1,2,3)$, and $(0,3,1,4,2)$. The middle range cannot be pure because it has gaps $r$ and $m-3r$ of opposite parity. In the first range the gap word is $A=(a,a,a,a,b)$, with $a=r$ and $b=m-4r$. Its progression ends have ranks 0 and 4. In the last range the word is $B=(a,b,a,b,b)$, with $a=3r-m$ and $b=m-2r$. Its ends have ranks 0 and 3. Equality $a=b$ is impossible since $m$ is prime and a pure five-mask requires $m\ge15$.

Let $S_i=g_i-g_{i+1}+g_{i+2}-g_{i+3}+g_{i+4}$. The table records the chosen leader rank, all maximizers of $S_i$, and all indices required to have phase zero by the displayed cross-size implication.

| Shape | Condition | Leader | Maximizers | Triples requiring a zero |
|---|---|---:|---|---|
| $A$ | $b>a$ | 4 | 0, 2, 4 | 2 if $b>2a$ |
| $A$ | $b<a$ | 0 | 1, 3 | none |
| $B$ | $a>b$ | 0 | 0, 3 | 0 and 3 if $a>3b$ |
| $B$ | $a<b$ | 3 | 4 | none |

For $A$, the unique gap $b$ enters the alternating sum positively at even indices and negatively at odd indices. Here $3a<m$ and $3b>m$ exactly when $b>2a$. For $B$, the five scores are $2a-b,b,b,2a-b,3b-2a$. Here $3b<m$ and $3a>m$ exactly when $a>3b$. In each row the clockwise rank distance to the chosen leader is even from every listed index. This verifies the assertions on phases, including all tied maximizers. Each selected leader is a progression end and is therefore admissible against every rotation of its own class.

**Higher sizes.** The four choices in the table are precisely the five-mark affine minima: $\Delta=a-b$ in both shapes, and the first end is at rank 0. At sizes $k\ge7$ take the affine minimum of each progression as well. Within its own rotation class either end is admissible. Distinct classes at the same size $k\ge5$ cannot interact by step rigidity.

Suppose that a cross move exists from size $k$ to $k-2\ge5$. The smaller progression is a subinterval of the larger in their common step coordinates. The two removed time indices are therefore consecutive modulo $k$: they come from the first two, last two, or the two opposite ends of the interval. Their physical ranks differ by $\pm h$ and must also be consecutive physically. Hence $h=1$ or $h=k-1$. The latter is impossible since $0<r<2r<m$ and the physical rank of $r$ equals $h$. Therefore the physical order agrees with the time order.

Write $j$ for the physically second removed site and $q$ for its clockwise successor. If either removed site is the upper leader, then $E_j=0$, since the winner is at rank distance zero or $k-1$. In the remaining cases the pair removed is the first two or last two time terms, so $q$ is the first surviving term. The lower leader is one of its two ends, at rank distance zero or $k-3$ from $q$. Both distances are even; the lower phase is zero. This verifies every cross conflict for any two end choices independently. Finally the singleton has phase zero. The two moves account for all conflicts, so these pure phases extend to endpoint bits.

The [checker](check_progression_chains.py) enumerates all three-gap necklaces and all larger progression step classes, takes the affine minimum on each class and checks every maximum-pivot prescription at every size. It tests both gap moves for every active phase. The proof covers every prime circumference. The number of retained rotation classes is polynomial in $m$.
