# Exact independent sets with at most two or three descents

A linear descent of a binary word is an occurrence of 10, counted only between consecutive letters inside the word. Let $G_k(n)$ be the subgraph of the binary de Bruijn graph induced by words with at most $k$ linear descents. Write $n=2h\ge2$, $m=n+1$, and set $\delta=1$ for the simple graph or $0$ when loops are retained. Define

$$
A_k=\delta+\frac{h\sum_{r=1}^k\binom m{2r}+(k+1)\binom m{2k+2}}{m},
$$

with binomial coefficients zero above $m$. Then

* $\alpha(G_2(n))=A_2$ for every even $n$.
* $\alpha(G_3(n))=A_3$ whenever $3\nmid m$.
* If $m=3g$, put $c=(g-1)/2$. The cycle upper bound is $B_3=A_3-c/3$, and an explicit construction has size $B_3-(c^3-c)/3$. This gives equality also at $n=2,8$. For example, at $n=14$ the gap between the construction and the upper bound is two. Separate finite certificates attain the upper bound at $n=14$ and $20$ as well.

The graph $G_3(n)$ has $\sum_{j=0}^3\binom{n+1}{2j+1}$ vertices. Indeed a word with $j$ descents splits uniquely as an optional initial run of zeros, then $j$ positive runs of ones followed by positive runs of zeros, then an optional final run of ones. The bounds concern these induced graphs. A selected set can face further constraints when words with more descents are admitted.

## Counting the circles

Circulate the $n$-letter windows of each $m$-letter binary necklace and count distinct phases in its primitive period. Every $n$-word is counted twice, from its two possible completions. Every de Bruijn shift appears on a circle, by using the shifted-out and shifted-in letters as the two ends of the completion.

On a circle with $r$ cyclic descents, an omission destroys one descent if it removes an endpoint of a descent, and otherwise destroys none. Distinct descents have disjoint endpoint pairs. For $1\le r\le k$, the whole circle belongs to the induced graph, so a primitive circle contributes at most $h$. On a circle with $r=k+1$, the only admitted omissions are those endpoint pairs. The members of each pair are consecutive, so at most one can be selected. There are no admitted windows on circles with more descents. Constant circles each contribute at most $\delta$.

There are $2\binom m{2r}$ rooted circles with $r$ cyclic descents: choose the $2r$ bit-change positions and the first bit. For $r\le 2$ the circles are primitive since an odd repetition factor would divide $r$. At the boundary $r=k+1$, the sum of the pair bounds is always $2r\binom m{2r}/m$: a necklace of primitive period $d$ has $dr/m$ marked pairs in that period and $d$ rooted representatives. Thus half the sum of the upper bounds is $A_2$ for $k=2$. It is $A_3$ for $k=3$, except when $3\mid m$. In that case the shorter circles of three descents are triple repetitions of a $g$-circle with one descent. There are $g-1$ such necklaces, determined by the length of the one-run. Their bound per primitive period is $(g-1)/2$ rather than $h/3$. The correction after division by two is $(g-1)/6=c/3$.

## Two descents

Select a nondecreasing word when the number of its leading zeros is even in the simple graph, odd with loops retained. In particular both constants are selected only in the simple graph. On all other admitted words, select the word if the first descent starts at an even position, numbered from one.

On a circle with one descent, omitting its two endpoints yields two nondecreasing words with consecutive leading-zero counts, of which one is selected. The remaining windows have first descent positions $1,\ldots,m-2$, supplying $h-1$ more selections. Their memberships alternate there. The endpoints adjacent to the two nondecreasing words in the circular order both have odd first-descent position, so independence holds at these joins.

On a circle with two descents, let the cyclic distances between successive descent starts be $g_0,g_1\ge2$. The first visible descent positions on the $g_i$ omissions beginning at one descent start and ending just before the next are $g_i,g_i-1,\ldots,1$. Thus selections alternate on each interval, ending at an unselected word. The two contributions sum to $\lfloor g_0/2\rfloor+\lfloor g_1/2\rfloor=h$. On a three-descent circle the two omissions at any marked descent have first visible descent positions $g_i,g_i-1$, and select exactly one. If two endpoint pairs touch, their gap is two; the first pair ends at first-position one and therefore at an unselected word. This also applies inside a shorter primitive period. Every circle is independent and attains its bound.

## Three descents

For two successive visible descents separated by $d$ positions, write $a\in\{1,\ldots,d-1\}$ for the distance from the first descent start to the intervening 01 start. Define the bit $e$ of this decorated gap to be zero for even $d$. For odd $d$ use

$$
e(d,a)=\begin{cases}
0&3d<m,\\
1&3d>m,\\
[2a>d]&3d=m.
\end{cases}
$$

Keep the zero- and one-descent choices. For two visible descents, select according to the previous first-even bit XOR $e$ of their gap.

This modification preserves the maximum on every two-descent circle. Write its gaps as $d$ odd and $b$ even. Only omissions strictly between the two endpoint pairs in the $b$-gap can change, where both visible descents have separation $d$. Number the omissions in the $b$-gap from zero at the preceding descent start. At indices 0 and 1, the single remaining descent gives memberships 1 and 0. At index $b$, the next descent start, the membership is 0 because the following gap is odd. Indices $2,\ldots,b-1$ are an even-length alternating interval between two zeros. Complementing that interval preserves its size and independence, including when the interval is empty.

Now take a circle with three descents and cyclic starting gaps $g_i$, with indices modulo three. Write $e_i$ for the bit of gap $g_i$ and $p_i=g_i\bmod2$. At omission of the first site of descent $i$, the first remaining descent is $g_i$ positions away and the two remaining marks have separation $g_{i+1}$. The two endpoint omissions have complementary memberships. Their first value is
$$
s_i=1\mathbin{\oplus}p_i\mathbin{\oplus} e_{i+1}.
$$
Between descent starts $i$ and $i+1$, the prescribed endpoints require an equal-membership edge precisely when
$$
b_i=s_i\mathbin{\oplus}s_{i+1}\mathbin{\oplus}p_i
=p_{i+1}\mathbin{\oplus}e_{i+1}\mathbin{\oplus}e_{i+2}=1.
$$
If only one gap is odd there is exactly one such index, whether its $e$ is zero or one. If all are odd, $b_i=1$ exactly when $e_{i+1}=e_{i+2}$. Unequal gap lengths necessarily include one below $m/3$ and one above, so exactly one defect is needed. For equal lengths, the same holds unless the three ascent offsets have the same color.

Complete a segment requiring no defect by alternation. In a segment needing a defect, use exactly one 00 edge. Place it immediately after the second omission of the initial descent when $1-s_i=0$; otherwise place it immediately before the first omission of the next descent. One of the two choices always works. For odd $g_i$, the values $1-s_i$ and $s_{i+1}$ are opposite when $b_i=1$. For even $g_i$ with $b_i=1$, the only odd gap is either the next gap with bit zero or the preceding gap with bit one, so $e_{i+1}=0$ and both values are zero. The rule works also for $g_i=2$, when the two possible defect edges coincide. All full three-descent windows within the gap therefore alternate.

This defines a single membership for each linear three-descent word. In fact the distances $d,e$ between its three visible marks determine the enclosing gap $g_i=m-d-e$ and the offset $g_i-p$ of its omission, where $p$ is the first visible descent position. The two intervening ascent positions determine $e_{i+1}$ and $e_{i+2}$. These data suffice for both prescribed endpoints and the placement rule. The decorations of the unobserved gap are unnecessary.

On any four-descent circle, the two endpoint omissions of one descent display the same three other marks and their same internal gaps and decorations, with every position shifted by one. Both offsets are interior to the enclosing gap for the three-mark rule. The selections therefore alternate across each marked pair. When two marked pairs touch, write the four cyclic gaps as $2,b,c,d$, with the touching descent starts at positions zero and two. The join runs from omission one to omission two. The first window has visible spacings $b,c$ and first descent position one. It is the last interior window of a three-mark segment, immediately before an endpoint of prescribed value $v=[b\text{ even}]\mathbin{\oplus}e(c)$. The second window has visible spacings $c,d$ and first descent position $b$. It is the first interior window of a segment of length $b+2$, immediately after an endpoint of value $1-([b+2\text{ even}]\mathbin{\oplus}e(c))=1-v$. The decoration of the common gap $c$ is unchanged. Each window is compatible with its prescribed endpoint, so they cannot both be selected. This checks all joins, including longer strings of touching pairs.

The only remaining loss occurs when all three gaps equal $g=m/3$ and all three offsets have the same color. The rule then uses three defects on the full circle. If all three offsets are identical, its primitive period is $g$ and the rule is sharp in that period. Otherwise it falls short by one selection on this primitive necklace. Each color class contains $c=(g-1)/2$ offsets. For each class there are $(c^3-c)/3$ nonconstant cyclic triples of offsets, since the rotation action on a nonconstant triple is free. The two classes give twice this number of misses before the double counting is divided by two. This proves the stated lower bound. The balanced split is optimal within the choice of a single bit for each intervening ascent offset at equal gap length. If the two classes instead have sizes $u,v$ with $u+v=g-1$, the same count gives $(u^3-u+v^3-v)/6$ missed selections. This is minimized at $u=v$. Whether a rule using more of the word closes the gap is open here.

The [order-fourteen bitmap](../certificates/binary-14-three-descents.bits.gz) and [order-twenty bitmap](../certificates/binary-20-three-descents.bits.gz) attain the respective simple upper bounds 4,738 and 67,550. Toggling the $n+1$ nondecreasing words gives loop-retained partners of sizes 4,737 and 67,549. Run `python3 check_descent_layers.py --depth 3 --certificate 14 20` in this directory to verify membership in the induced graph, sizes and every shift directly.

[Direct checker comparing the construction to the count and testing every shift](check_descent_layers.py)
