# A selector at every order when a descent gap exceeds one third

Let the word length be even, $n=2h\ge4$, and put $m=n+1$. On the $m$-site circle, call a nonempty descent mask admissible here if a clockwise gap between successive marks has length strictly greater than $m/3$. A singleton has gap $m$. Deleting marks preserves this family until it becomes empty. Every member is primitive, because an odd proper repetition would repeat a longest gap at least three times. These claims allow every odd circumference, including multiples of three.

**Theorem.** The induced binary de Bruijn graph on words with an admissible visible descent mask, together with all words without a descent, has a single explicit independent set attaining the individual necklace bounds simultaneously. This allows arbitrarily many descents and odd gaps. The visible mask uses the ordinary descent positions of the linear word as sites of the $m$-circle, leaving both hidden bonds unmarked.

## An endpoint rule

Use the [endpoint-bit reduction](skeleton-endpoint-bits.md). Write an almost-pure circular gap tuple from its unique even gap as $(e,g_{-t},\ldots,g_0,\ldots,g_t)$, so its other gaps are positive odd integers. Measure distances in numbers of gaps, not their physical lengths. If the list has any $g_i>m/3$, put $d=\min\{|i|:3g_i>m\}$ and return bit $(t-d)\bmod2$. If the list contains no such gap, return one. On a pure mask, decode the leader from the unique equal adjacent pair of its deletion bits. On a singleton use its only mark.

To verify the implications between almost-pure masks, write the rule as $f_t(W)$ on the odd-length word $W$ of ordinary gaps. The two relevant child windows in any such word, after removing its first or last two entries, correspond to the two-step deletions on opposite sides of the original even gap. Equivalently, for overlapping lower windows centered at consecutive sites $i,i+1$, any lower-row pair 01 forces 10 at the same pair of centers in the row of radius $t+1$. Indeed, a zero has a visible long gap at some distance $d\le t$ with $t-d$ even. At its own center the bit flips, since no newly seen site is closer. At the neighboring center the nearest long gap has distance at most $t+1$. If it was previously visible, its bit flips too. If it was previously invisible, its new distance is exactly $t+1$, so its new bit is zero. This proves both implications without any hypothesis about a long gap beyond the visible windows.

On a pure mask with $k=2s+1\ge3$ gaps, its deletion bits form the row of radius $s-1$ on the circle of *gap indices*. The center of the visible odd-gap list is at a constant rotation relative to the deleted mark, so this statement preserves circular adjacencies. There are either one or two long gaps. At distance $s$ from the nearest long gap the default bit one agrees with $(s-1-s)\bmod2$, so the entire row is the parity of a constant minus distance to the nearest long gap. Along an arc of $a$ index-edges between successive long gaps this distance rises then falls, with exactly one equal-neighbor edge if $a$ is odd and none if $a$ is even. For one long gap there is a single odd arc; for two, their two arc lengths sum to odd $k$, so exactly one is odd. The required unique equality follows.

The [skeleton lifting proof](skeleton-lifting.md) now applies inside this deletion-hereditary family. Its formal-split representatives are subsets of the original marks, and the recursion only consults such subsets. Primeness was needed to exclude rotation stabilizers, which the strict long-gap condition excludes directly. The resulting leader gives a sharp selection on every admitted circle. On a boundary circle, the only admitted omissions are the two endpoints of a mark whose removal creates a long gap. Each such pair has opposite bits. Independence across touching pairs follows by deleting both marks as in the [boundary-join argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph). The common lower mask is nonempty, since every two-mark mask is admitted. Boundary necklaces may be periodic, and all these statements hold within their primitive periods.

## Counting the exact independence number

Set $L=\lfloor m/3\rfloor$. Introduce the gap polynomials or series
\[
G(z)=z^2/(1-z)^2,\qquad C(z)=\sum_{2\le g\le L}(g-1)z^g,\qquad
B(z)=\sum_{2\le a,b\le L,\ a+b>L}(a-1)(b-1)z^{a+b}.
\]
The weights count choices of the ascent between successive descents. The number $F$ of admitted nonconstant binary necklaces and number $E$ of boundary marks counted once per primitive period are
\[
F=[z^m]\log\frac{1-C(z)}{1-G(z)},\qquad E=[z^m]\frac{B(z)}{1-C(z)}.
\]
Indeed summing the ordered admitted gap tuples of size $k$ and dividing by $k$ counts each admitted necklace once by primitivity. For a boundary mark distinguished up to rotation, its two neighboring gaps must merge to exceed $L$, with every original gap at most $L$. Rooting at that mark explains the second series, also for repeated circles. Each full necklace contributes $m$ vertices counted with completions and $h$ selected. Each distinguished boundary mark contributes two and one respectively. The two constant circles and the two completions per word give
\[
|V|=1+mF/2+E,\qquad \alpha=\delta+(hF+E)/2,
\]
where $\delta=1$ in the simple graph and zero if the constant loops are retained.

## Interlacing of successive rows

For any binary cyclic row $x$, let $R(x)$ be the starts of its rises $01$. For an upper row $y$ the sole transition constraint is that every member of $R(x)$ starts a fall of $y$. Given a nonempty independent proposed rise set $S=R(y)$, it is achievable precisely when it is disjoint from $R(x)$ and, for each pair of successive old rises, the open interval between them contains a member of $S$. In fact exactly one fall must be placed in each open interval between consecutive members of $S$, so at most one prescribed fall can lie there. Conversely any interval missing a prescribed fall has room to insert one, by independence. This gives maximum possible new rise count $\sum_d\lfloor d/2\rfloor$ when the old rise set is nonempty, summing its cyclic gap lengths. The maximum is attained independently in each open interval between old rises. In particular a top row with one defect is reachable in one step exactly when the old rise set is empty or has only one odd-length gap. This pointwise freedom alone does not ensure that compatible decisions are made on masks shared by different pure circles.

The [standard-library verifier](check_long_gap_skeleton.py) checks membership on every binary word and both successors in both loop conventions. Exhaustive checks through order 18 give the following examples.

| Word length | Full necklaces | Pointed boundary marks | Induced vertices | Simple maximum |
|---:|---:|---:|---:|---:|
| 8 | 52 | 16 | 251 | 113 |
| 14 | 1,344 | 2,862 | 12,943 | 6,136 |
| 16 | 5,088 | 10,064 | 53,313 | 25,385 |
| 18 | 12,880 | 46,834 | 169,195 | 81,378 |

## Size of the family

As $m$ runs through the odd integers and $L=\lfloor m/3\rfloor$, the counts above satisfy
\[
 |V|\sim \frac{L^3}{24}\,2^{m-L},\qquad
 \alpha\sim\frac{L^3}{48}\,2^{m-L}.
\]
To see this, let $R=1/(1-G)=(1-z)^2/(1-2z)$ and $Q=(G-C)R=z^{L+1}(L-(L-1)z)/(1-2z)$. Because $3(L+1)>m$, the full-necklace count uses only $Q-Q^2/2$ in the logarithm, and the boundary count uses only $BR-BRQ$ in $BR/(1+Q)$. In particular $F=O(L2^{m-L})$. As $\deg B\le2L$ and the coefficient of $z^j$ in $R$ is $2^{j-2}$ for $j\ge2$, for large $m$ we have $[z^m]BR=2^{m-2}B(1/2)$.

The nonnegative weights $(g-1)2^{-g}$ give a probability distribution on $g\ge2$. Its tail beyond $L$ is $(L+1)2^{-L}$. Its self-convolution has weights $\binom{k-1}{3}2^{-k}$ and tail $2^{-L}\sum_{i=0}^3\binom Li$ (equivalently, the fourth head in successive fair coin tosses occurs after toss $L$). Subtract the probability that at least one individual gap exceeds $L$ to get
\[
 B(1/2)=2^{-L}\left(\binom L3+\binom L2-L-1\right)+(L+1)^2\,2^{-2L}
 \sim \frac{L^3}{6}\,2^{-L}.
\]
Finally the coefficient of $z^j$ in $RQ$ is $O(mL2^{j-L})$ for $j\le m$, by multiplying the explicit series for $R$ and $Q$. Consequently $[z^m]BRQ=O(mL\,2^{m-L}B(1/2))=o(2^mB(1/2))$. The stated asymptotics follow since the full-necklace term $mF$ has lower polynomial degree.
