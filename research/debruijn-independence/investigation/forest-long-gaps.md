# Bridging Dyck gaps up to a prescribed length

Fix an even $n\ge6$, write $m=n+1$ and choose an even $0\le K\le m-3$. In a positive-total binary circle, circular parenthesis matching leaves unmatched ones separated by Dyck words. Call such an intervening Dyck word a long gap when it has more than $K$ letters. Join two successive unmatched ones into the same group if their intervening gap has at most $K$ letters. On negative-total circles apply reverse complementation first.

**Two-gap theorem.** There is one context coloring, specified below for $K$, with the following guarantee. Take any circle with at least two long gaps in its length-$m$ word. In its primitive period of length $d$, let $o_K$ count the groups containing an odd number of unmatched ones. The directed cut selects exactly $(d-o_K)/2$ windows. In particular **every circle with exactly two long gaps is sharp**, however large its surplus or the distances being bridged: the two group sizes have opposite parity. If its full word contains exactly two long gaps, it must be primitive, since a proper repeat count is odd and at least three.

For a fixed positive or negative surplus, restrict the graph to all windows from the circles satisfying the two-gap hypothesis and $o_K=1$. This induced graph has independence number exactly the sum of $(d-1)/2$ over those necklaces in either loop convention. The known fixed weight determines the omitted bit, so these odd cycles partition the allowed vertices and give the upper bound. The one directed cut gives the lower bound even with all additional edges between cycles. The same conclusion holds for any subfamily at the fixed surplus.

The colors below may lose words on circles outside the stated hypothesis. For example at $n=10,K=2$ they leave five equal edges on the primitive total-one circle $00000111111$. The separate [nine-bit bridge](forest-dyck-bridges.md) preserves every odd-cluster score while improving explicit families with three separated odd runs.

## The rule

Start with the [ordinary ballot colors](ballot-words.md). For a context $u$ and $j=0,1,\ldots,K$ in order, test whether the suffix beginning at position $j$ has every nonempty prefix strictly positive. Use zero-based positions. If none does, the positive flip bit is zero. Otherwise factor the first such suffix as
$$
             1D_1\,1D_2\cdots1D_s
$$
by its usual unmatched ones and Dyck blocks. If a block has length $>K$, take the first index $t$ with this property and use $t$ modulo two as the flip bit. If there is no such block, use zero. Change the old color if the positive test succeeds on $u$ or on its reverse complement. The directed cut is an independent set on the full graph.

## Why the context can locate its mark

On a positive circle satisfying the hypothesis, the largest single Dyck gap has length at most $m-R-K-2$, where $R$ is the positive total, since some other long gap uses at least $K+2$ letters. Every matched opening closes within its own gap. The shortest suffix ever tested has length $m-2-K$, which exceeds the largest gap. Thus it cannot mistake a matched opening for a strictly positive start. Conversely each unmatched one starts an indefinitely strictly positive walk. The analogous negative test never succeeds: every zero has its matched opening within the same length bound, so it cannot end a walk whose suffixes are all strictly negative. The positive scan finds exactly the first unmatched one no more than $K$ positions ahead.

Call that mark $B$ and its distance from the context start $j\le K$. Starting at $B$, go through the first subsequent long gap, including that gap. A different long gap of length at least $K+2$ and its preceding unmatched one remain outside that segment. Hence the whole segment fits in the visible $m-2-j$ letters, with at least its last letter visible. Its successive real unmatched ones remain unmatched on truncation. Its completed intervening Dyck blocks remain intact. In particular the first long block found by the context is the real one. Finite truncation inside a later block may create additional unmatched symbols, which occur after this decision.

## Counting the remaining defects

On the old positive ballot circle the equal-color arcs start exactly at its unmatched ones. Consider a group of $q$ consecutive marks and number them $1,\ldots,q$. The scan assigns an interval to each mark $B$: from the later of the position just after its predecessor and $B-K$, up to and including $B$. Its flip bit is the parity of $q-l+1$ for mark number $l$. For $l\ge2$ this interval reaches the position just after the previous mark because that gap has length at most $K$. A flip then changes two previously equal boundary arcs to unequal. At the first mark the preceding long gap leaves a nonempty fixed interval, so the entering boundary arc was unequal and the exiting arc equal, giving zero net change. Consecutive marks within a group are never both flipped. Distinct groups have a fixed interval between the regions they can flip. Thus the changes add and exactly $\lfloor q/2\rfloor$ selections are gained. This counting is per primitive period even when the full word is a repeat. The negative case follows by symmetry.

As a consequence, a portfolio of the explicit colorings, one for each possible even $K$, attains sharpness on every circle having a strict drop from its second largest Dyck gap to its third largest. Choose $K$ equal to the third largest length to obtain exactly two long gaps. This statement allows different circles to use different colorings. The proof does not give a single global choice realizing all those decisions.

[Exhaustive verification](forest-long-gap-check.py)
