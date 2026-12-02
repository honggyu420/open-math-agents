# Compatible leaders on every pure triple and every arithmetic-progression necklace

Fix an odd prime circumference $m$. Retain every pure mask of size at most three and every pure cyclic arithmetic progression of every size, together with every incident one-even-gap mask. Impose all skeleton endpoint conditions involving these pure masks, including the conditions shared by consecutive odd sizes. This induced problem always has compatible equivariant leaders and endpoints. Furthermore, the construction gives phase zero at **every** tied maximum of the alternating gap sum on the retained three- and five-mark masks.

A progression with $k\ge3$ marks is a proper interval in its step order, since $k\le m/3$. Its step is unique up to sign and its two ends are admissible leaders against constraints internal to its own rotation class. See the [progression classification](progression-leaders.md). Orient its step by the ordinary integer representative $1\le r<m/2$, so a physical translate takes the form $P_k(r)=\{0,r,\ldots,(k-1)r\}$ modulo $m$. We shall choose one of the two ends according only to $r$, consistently across sizes $k\ge5$.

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

**Higher sizes.** If $P_5(r)$ is pure, orient its step by the end selected in the table, using the first sense for rank zero and the last sense otherwise. At every other step use the first sense. At sizes $k\ge7$ select the corresponding end of $P_k(r)$. Within one progression rotation class an end is always admissible. Distinct classes at the same size $k\ge5$ cannot interact by step rigidity. A cross-size conflict between sizes $k$ and $k-2\ge5$ uses two intervals of the same oriented step. If the upper leader survives, it is still the chosen end of the contained interval.

To verify such a cross move, write $j$ for the second removed site in physical order and $q$ for its clockwise successor. If the upper leader is one of the two removed sites then $E_j=0$, since its rank from $j$ is zero or $k-1$. Otherwise the leader is unchanged, and its clockwise rank from $j$ in the upper circle is one more than its rank from $q$ in the lower circle. The two conflicting phases cannot both equal one. The singleton phase is zero. All demands can therefore be extended to endpoint bits.

The [checker](check_progression_chains.py) enumerates all three-gap necklaces and all larger progression step classes, constructs their leaders and checks the maximum-pivot prescriptions at sizes three and five. It tests both gap moves for every active phase. The proof covers every prime circumference. The number of retained rotation classes is polynomial in $m$.
