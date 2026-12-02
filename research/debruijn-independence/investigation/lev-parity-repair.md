# A parity selector on smallest exact-winner obstructions

Let $m$ be an odd prime, $2^v$ the highest power of two dividing $m+1$, and $t=(m+1)/2^v$. Assume $t\ge129$. There is a single admissible top mask of the *minimum* size $\lceil\log_2m\rceil+1$ whose hereditary family forces some winner to change, yet has a fully explicit equivariant selector satisfying **every nonwinner deletion parity**. This covers every prime circumference up to $X$ except at most $64\log_2(X+1)$ possibilities, since each excluded $m+1$ is an odd integer at most 127 times a power of two.

For comparison, existence on a suitably dilated minimum obstruction at *every* prime $m\ge17$ also follows from earlier results. At $m\ge67$ use multiplier six. The two largest ceiling-halving marks yield physical positions $3$ and a point in $[m/2,m/2+6)$. All others are even positive multiples of six, the largest in $[3m/4,3m/4+6)$ and the rest below $3m/8+6$. These ranges give admissibility. At most two odd positions give at most five odd circular gaps, so the [five-block theorem](prime-selector-five-table.md) applies. Smaller prime orders have optimal tops of at most eight marks and fall under the [eight-descent theorem](universal-eight.md). The formula proved here gives much finer control on changed deletions. The [high-block extension](high-block-lev-repair.md) treats tops with an unbounded number of odd gaps.

The top is a dilation of Lev's ceiling-halving construction. The [exact-winner threshold](dilated-priority.md) proves its minimality and explains its additive-combinatorial origin. The selector below works on every translate of every subset and uses the actual clockwise parity on the physical circle. Consequently the [word construction](skeleton-lifting.md) attains the odd-cycle maximum on every binary necklace whose nonempty circular descent mask belongs to this family. It leaves the global compatibility problem on other necklaces open.

## Coordinates and physical spacing

Put $L=\lceil\log_2m\rceil$, $H=(m+1)/2$, $C=3\cdot2^v$, and $c=2C$. In auxiliary coordinates take
$$
S=\{0\}\cup\{\lceil m/2^j\rceil:1\le j\le L\}\subset[0,H].
$$
The physical top consists of $cx\bmod m$ for $x\in S$. We call $0,H$ its ends in auxiliary coordinates. Their physical positions are $0,C$, respectively.

The physical marks on the arc $[0,C]$ all have even coordinates. The top is admissible. To check both assertions let $x_j=\lceil m/2^j\rceil$. For $1\le j\le v$, $cx_j\bmod m=3\cdot2^{v+1-j}$. These give the even marks $6,12,\ldots,C$ inside the arc. The term $j=v+1$ gives $C+3$. For $j=v+2$ the physical position belongs to $[m/2,m/2+c)$, while $j=v+3$ gives a point in $[3m/4,3m/4+c)$. For all $j\ge v+3$ the physical coordinate is the ordinary integer $cx_j$, a positive multiple of $c$. Those with $j\ge v+4$ lie below $3m/8+c$. Since $m=2^v t-1\ge43C-1$, these estimates put the $j=v+2$ point at distance greater than two from every other mark. The large unwrapped multiples are spaced at least $c$ apart, and their distance from $[0,C+3]$ is at least $c-(C+3)=C-3\ge3$. All marked sites are separated by at least two, including the wraparound.

## The election rule and translation consistency

For a nonempty $Q\subseteq S$, first make the following choice in auxiliary coordinates and then return its physical image.

* If $Q$ omits at least one end, elect its smallest member.
* If $Q$ contains both ends and some other mark has physical coordinate outside $[0,C]$, elect $0$.
* In the remaining case $Q$ contains both ends and all its other marks lie physically inside $[0,C]$. Elect the second-smallest member of $Q$. For the pair of ends this elects $H$.

This prescription descends to translation classes. A subset omitting one end has auxiliary span at most $H-1<m/2$. Its least member is the first mark after its unique gap greater than $m/2$. The end pair elects $H$, the same intrinsic mark under this large-gap rule. A set with both ends and at least one interior mark has largest auxiliary gap exactly $H-1$, so it cannot coincide with a translate of such a short-span set. Its two ends are recovered from the gap $H$ to zero unless another gap also has length $H-1$. That tie can only occur for the three-point set $\{0,1,H\}$ or $\{0,H-1,H\}$. The latter cannot lie in $S$ since its second-largest possible mark is $\lceil m/4\rceil<H-1$. Thus the embedding of every such end-containing shape into the auxiliary top is unique. The physical multiplier is invertible modulo $m$, which carries this consistency to physical rotations.

## Full deletion check

A short-span parent retains its least mark after every nonwinner deletion in its own embedding. If both ends and an exterior mark occur, the winner is zero. Deleting $H$ retains zero. Every other nonwinner deletion also retains zero unless it removes the final exterior mark. In that event the new winner lies on $[0,C]$ and has even coordinate. A deleted exterior observer sees zero and every mark on this arc at the same clockwise-distance parity.

In the last case write $q$ for the second-smallest auxiliary mark. It survives deletion of zero as the smallest remaining mark. Deleting another interior nonwinner retains $q$. When $H$ is a nonwinner and is deleted, the lower choice is zero. From physical observer $C$, the physical sites of $q$ and zero are both strictly before $C$ and at even coordinates, so their clockwise-distance parities agree. These arguments cover every parent and every nonwinner, including the end pair.

On the unrooted base top there are $I=v-1$ critical interior marks on $[0,C]$ and $E=L-v$ exterior interior marks. Across all nonempty subsets viewed in this fixed embedding, the exact number of changed nonwinner deletions is
$$
E\,2^I+(2^I-1)=(L-v+1)2^{v-1}-1.
$$
The first term removes a unique exterior mark with any chosen critical subset. The second removes $H$ from a special-only end-containing set with a nonempty critical subset. Every change in these two cases preserves parity. There are $(L-1)2^L+1$ nonwinner deletions in total.

The [direct physical checker](check_lev_parity_repair.py) enumerates every subset of the indicated top, reconciles winners on all translation-identical subsets, and verifies actual clockwise distances for every nonwinner deletion. It tests $m=257,523,1031,2063,4127,9151$, covering $v=1,\ldots,6$.
