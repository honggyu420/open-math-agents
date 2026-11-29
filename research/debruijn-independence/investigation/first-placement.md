# Classifying the first insertion in the simple-graph matching

At even order $n\ge4$ a sharp full solution must match the weight-one necklace of length $m=n+1$ by an $n$-word with a single one. Let $p$ be the one-based position of that one. Then
$$
2\le p\le n-1,\qquad \min(p,n+1-p)\equiv 0\pmod2 .
$$
Conversely, every such $p$ admits consistent matching and color choices through weights one and two, with no collisions among their weight-three targets, when $n\ge6$. This classifies what those first two layers alone can enforce. For a globally sharp set the [endpoint theorem](first-endpoint.md) proves that only $p=2$ and $p=n-1$ remain.

To see necessity, reversal interchanges $p$ and $n+1-p$, so choose $p\le n/2$. The positions $1,n$ both touch the deleted adjacent-two-ones necklace. Completing a single-one matching word with another one gives the two cyclic distances $p,m-p$. Integrating the [split-constant color equation](necklace-matchings.md) along the single-one path makes the color of a context with a one at position $j$ equal to
$$
c_j=j+[j\ge p]\pmod2.
$$
Indeed the first outgoing edge of the zero state has its bit at position $n$ and the path subsequently moves that bit left one place per edge. This yields the formula including both endpoint colors once $2\le p\le n-1$.

A gap of distance $a$ between the two ones gives an insertion path of length $R=a-1$. For $1\le R\le n-1$ its forced demand equals
$$
D(R)= R+c_R+c_{n-R}
     =R\bmod 2\ \mathbin{\oplus}\ [R<p\ \text{or}\ R>n-p].
$$
A gap of length one gives no insertion positions, so define $D(0)=0$. The two demands on the weight-two necklace already matched from below have $R=p-1$ and $S=n-p$. Both are $p\bmod2$. Both must vanish. Thus $p$ must be even in this orientation.

Conversely take such an even $p$. In each remaining two-ones necklace the two path lengths satisfy $R+S=n-1$. On the adjacent-ones deletion the lengths are $0,n-1$ and both demands vanish. Exclude this and the matched pair $\{p-1,n-p\}$. For all other pairs the two bracketed indicators in $D(R),D(S)$ agree and $R,S$ have opposite parity. Exactly one path is required. Choose its first insertion position. A source with demanded distance $a$ and other distance $b$ then has target with ordered cyclic gaps $(1,a-1,b)$, where $a,b\ge2$. If $a>2$, its sole unit gap identifies the ordered split. If $a=2$, its two consecutive unit gaps identify the single possible source with both distances at least two. The only all-unit target would have length three, outside this range. This proves injectivity. For $n\ge6$ weight three contains no upper deleted necklace. Colors of the path interiors extend consistently by [path integration](three-layers.md). At $n=4$ necessity remains valid, and positions two and three give the known two reflected solutions.

The statement allows internal positions at arbitrarily large orders. For example $p=4$ is allowed through two layers at $n=8$; this local construction supplies no assertion of extendability to a full solution.
