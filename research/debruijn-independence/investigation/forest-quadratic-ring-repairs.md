# An exact quadratic cost for repairing a binary necklace

Let the binary de Bruijn graph have even order $n=m-1$. For every odd $m\ge45$, set
\[
 q=\max\{a\le m/3:a\text{ is odd}\},\qquad K=2\left\lfloor\frac{m+1}{4}\right\rfloor .
\]
There is a circle $C$ and a global independent set $S$ whose trace on $C$ is one word short of its maximum and whose traces on all $m$ single-bit changes of $C$ attain their maxima. Among **global independent sets** that sharpen $C$ and preserve sharpness on those $m$ circles, the minimum Hamming distance from $S$ is exactly
\[
                         K(q-1)+2=\frac{m^2}{6}+O(m).
\]
The minimizing construction is supported on the same circles as $S$. The exterior circle counts are unrestricted in this theorem. Its lower bound also holds if further exterior conditions are imposed, including the requirement to be sharp everywhere.

## A ring with no accidental shifts

Choose $C$ at Hamming distance greater than four from each of its nontrivial rotations. Such circles exist at these orders. For a rotation by $t$, each prescribed difference vector $C\mathbin{\rm xor}R^t C$ has at most $2^{\gcd(m,t)}$ preimages. At odd $m$ every proper divisor is at most $m/3$. The number of excluded words is at most
\[
 (m-1)2^{m/3}\sum_{i=0}^4\binom mi
 < m^5 2^{m/3}<2^m\qquad(m\ge45).
\]
The last inequality holds at 45, and $2^{2m/3}/m^5$ increases thereafter.

Let $D_j$ be $C$ with site $j$ flipped. Write $W_j(i)$ for the word obtained by omitting site $i$ of $D_j$, starting the reading at site $i+1$. All $m^2$ words $W_j(i)$ are distinct. Indeed, equality at two differently aligned omissions would give a nontrivial rotation of $C$ differing in at most three sites. At the same omission two different single-site flips cannot both disappear. In particular all $D_j$ have full period and their word sets are disjoint. The $i$th window of $C$ is $W_i(i)$.

An arc from $W_j(i)$ to $W_k(t)$ requires $t=i+1$. Otherwise its $m-2$ overlapping symbols give a nontrivial rotation of $C$ differing at at most four sites, including the two possible flips. With $t=i+1$ the arc is on $D_j$ when $j=k$. For $j\ne k$ both flips must be among the two omitted sites. The remaining possibilities are
\[
 W_i(i)\longrightarrow W_{i+1}(i+1),\qquad
 W_{i+1}(i)\longrightarrow W_i(i+1).
\]
The first is on $C$. For the second arc, if either of the center bits at $i,i+1$ is selected, independence on the two neighboring circles already prevents a conflict. At a $00$ center edge it suffices to give $D_i$ its own $00$ edge at $i,i+1$. This description checks every shift inside the entire support.

## The cost of one forced bit on a sharp circle

A sharp independent trace on an odd circle has precisely one $00$ edge. Put that edge at $0,1$ and number positions $t=1,\ldots,m$, with $m$ representing site zero. Their bits are $(t-1)\bmod2$. Relative to this trace, any other sharp trace changes precisely one even-length run, extending clockwise from site 1 or counterclockwise from site 0. Conversely each positive even length at most $m-1$ in either direction gives a sharp trace. This follows by following the alternating bits from the old $00$ edge up to the new one.

The minimum cost to reverse the bit at $t$ is the smaller of the even roundings up of $t$ and $m+1-t$, with a length exceeding $m-1$ discarded. At the two consecutive positions $K-1,K$ this minimum is exactly $K$, and their old bits are zero and one respectively. Thus, for either requested old bit at a named site, one can choose a sharp trace on which reversing that bit costs exactly $K$ changes. Reversing an endpoint of the $00$ edge costs two.

## Three odd blocks

Partition the center into three consecutive odd blocks of lengths $q$ or $q+2$ whose sum is $m$. Assign each block the alternating pattern beginning and ending at zero. Call its last site exceptional. There are three $00$ center edges, one at each block junction. On $D_j$ choose a sharp trace agreeing with the prescribed center bit at $j$. For each exceptional $j$ put its $00$ edge at $j,j+1$, giving reversal cost two. At every other $j$ use the sharp trace of reversal cost $K$. Select the indicated ring words and leave every other word unselected. The shift check above proves independence. The center count is $(m-3)/2$.

Any sharp target trace has a unique $00$ edge. Two consecutive complete blocks avoid that edge internally and across their common junction. The target alternates throughout their union. As the first block has odd length, the target bits at the starts of those two blocks are opposite. The original bits there are both zero. The new trace therefore reverses **every bit of at least one complete block**. Its nonexceptional sites cost at least $K$ each and its exceptional site costs at least two. The neighboring circle windows are disjoint, giving the claimed lower bound.

For equality reverse all bits of a shortest block. Its neighboring junctions become alternating, and the junction between the other two blocks remains $00$. On each changed $D_j$ choose a minimum-cost sharp trace with the reversed center bit. Retain every unchanged trace. The exceptional tail of the surviving $00$ junction was unchanged, so the global shift test still holds. This achieves exactly $K(q-1)+2$ changes.

More generally, if $m=(2r+1)p$ with $p$ odd, use $2r+1$ equal alternating blocks. Apart from any block meeting the new defect, the other $2r$ complete blocks form an alternating chain and at least $r$ of those blocks are fully reversed. Reversing $r$ alternate blocks attains equality by leaving one original $00$ junction. The exact minimum is $r[K(p-1)+2]$ for this seed.

The [direct checker](check_forest_quadratic_ring.py) constructs physical independent sets, checks every successor of every selected word, and compares the formula with all sharp center phases on representative orders.
