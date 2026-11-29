# Every sharp simple-graph set breaks reversal symmetry

Write $R(x)$ for reversal of an $n$-word and $P(v)$ for the word formed by repeating each bit of $v$ twice. Let even $n\ge4$. If an independent set $S$ in the simple binary de Bruijn graph attains Lichiardopol's necklace upper bound, then

$$
|S\mathbin{\triangle}R(S)|\ \ge\ 2\bigl(2^{\lfloor n/4\rfloor}-1\bigr).
$$

The [paired-word theorem](/Users/hong-gyulee/Projects/debruijn-independence/paired-words.md) says that $P(v)$ belongs to every such $S$. Consequently each nonconstant word $0P(v)0$ is excluded: the distinct word $P(v)00$ is paired and is its successor.

**A reflected rotation cycle.** Put $m=n+1$. Complete each $n$-word to even weight by appending a bit and partition the completed $m$-words into rotation necklaces. Identify the $d$ vertices of a necklace of primitive period $d$ with consecutive omission positions. At position $i$ the vertex is the $n$-window beginning immediately after the omitted position. A sharp set selects $(d-1)/2$ vertices on every nonsingleton necklace. The selected positions therefore alternate around the cycle apart from a unique edge whose endpoints are both unselected.

If the necklace word has a reflection axis, reversing the windows acts as the corresponding cycle reflection on positions. A primitive odd word has at most one reflection axis, because two different axis reflections compose to a nonidentity rotation. On its position cycle the reflection fixes one omission position and the edge opposite. If the pattern of selected words is invariant, its unique unselected-unselected edge must be that opposite edge. The fixed position is $(d-1)/2$ steps from either endpoint, along the alternating part. It is selected precisely when $d\equiv3\pmod4$.

**Orders $n=4k$.** Take $x=P(v)$ for each nonzero palindrome $v$ of length $2k$. There are $2^k-1$ such words $x$, all palindromic and all selected. The even completion $x0$ has full period $m$. To see this, observe that the circular word $P(v)$ has only even runs. Inserting the final zero into the circular word creates or extends exactly one zero run to odd length and leaves every other run even. The word $x0$ is nonconstant since $x\ne0^n$. A nontrivial repetition would repeat its unique odd run. Reflection fixes the appended position because $x$ is palindromic. Here $m\equiv1\pmod4$, so reversal invariance on this necklace would require $x$ to be unselected.

**Orders $n=4k+2$.** Take $x=0P(v)0$ for each nonzero palindrome $v$ of length $2k$. Again there are $2^k-1$ such $x$. Each is palindromic and is excluded by its paired successor. Its completion $x0$ is nonconstant with a unique odd zero run: it consists cyclically of the paired word $P(v)$ and three additional consecutive zeros. All other runs are even. Thus its period is $m$ and its reflection fixes the appended position. Here $m\equiv3\pmod4$, so reversal invariance on this necklace would require $x$ to be selected.

In either case different chosen windows give different necklaces. On a full-period necklace the unique reflection axis has a single fixed omission position, and that position determines the palindromic window. Each of these $2^k-1$ pairwise disjoint necklaces has a selected pattern different from its reflected pattern. The two patterns have the same cardinality, so their symmetric difference has at least two members. Summing over the necklaces proves the inequality.

For example, at order 26 at least 126 memberships differ between any extremizer and its reversal. The argument is conditional only on attainment, which has been certified independently at that order.
