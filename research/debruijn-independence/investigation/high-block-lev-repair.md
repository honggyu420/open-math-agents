# Minimum obstructions with many odd gaps

For all sufficiently large primes $m$, except $O(\sqrt X)$ possible orders up to $X$, there is an admissible top mask with all three of the following properties.

1. It has the minimum $\lceil\log_2m\rceil+1$ marks needed to force a winner change on its translated subsets.
2. At least $(\log_2m)/48$ of its clockwise gaps are odd.
3. One explicit rotation-equivariant selector satisfies the de Bruijn nonwinner parity condition on **every** translate of **every** subset. The number of changes on the base top and its subsets is known exactly.

Thus the number of odd gaps can grow proportionally to the number of marks even where a single consistent priority is impossible. The construction chooses one hereditary family at each covered order. Its selectors need not agree with unrelated families at the same order. The [exact-winner threshold](dilated-priority.md) attributes the underlying additive example to Lev. The point here is the choice of physical dilation and the ensuing deletion parities.

## A flexible dilation

Put $\lambda=2^v$, the exact power of two dividing $m+1$, and $t=(m+1)/\lambda$. Use the ceiling-halving top in auxiliary coordinates, with $L=\lceil\log_2m\rceil$, $H=(m+1)/2$ and $x_j=\lceil m/2^j\rceil$ for $1\le j\le L$. Fix an odd $d\ge3$ of binary length $B$. Set $C=\lambda d$ and $c=2C$ and use physical coordinates $cx\bmod m$. A sufficient condition for the same [parity election rule](lev-parity-repair.md) to work is
$$
t\ge 2^{3B+5}.
$$

For $1\le j\le v$ the marks $cx_j\bmod m=d\,2^{v+1-j}$ form the even chain through $C$. At $j=v+1$ the mark is $C+d$. For $j=v+q+1$, $q\ge1$, before reduction modulo $m$ the coordinate is
$$
(d/2^q)m+\epsilon_q,\qquad 0\le\epsilon_q<c.
$$
The size assumption gives $m>8c\,2^{2B}$. For $1\le q\le2B$, the fractional parts $r_q=\{d/2^q\}$ are distinct nonzero points of the $2^{-2B}$ grid since $d$ is odd. The reduced physical coordinates are exactly $m r_q+\epsilon_q$, separated by more than $7c$, and all well away from zero and $m$. For $q\ge B$ there is no wrap: up to $2B$ this follows from the grid separation from one, and beyond $2B$ the raw coordinate is less than $m/2^{B+1}+c$. All unwrapped points are distinct positive multiples of $c$. A wrapped point ($q<B$) is at least $m/2^{B-1}$, so it cannot approach the tail $q>2B$. The unwrapped points are at least $c$ and the special point $C+d$ lies at least $d$ below $c$. Thus the top is admissible, the even arc $[0,C]$ contains only the even chain and zero, and the uniqueness-of-embedding and deletion proofs from the parity repair apply verbatim. The number of changed nonwinner deletions is $(L-v+1)2^{v-1}-1$ out of $(L-1)2^L+1$.

The sufficient size bound is deliberately coarse. At smaller orders the proof only needs admissibility, the auxiliary placement described there, and even coordinates for every physical mark in $[0,C]$. The [physical checker](check_high_block_lev.py) verifies each translated-subset coincidence and every nonwinner deletion for the following examples.

| $m$ | $d$ | Top marks | Odd gaps | Deletions checked | Winner changes |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 137 | 11 | 9 | 7 | 1,793 | 7 |
| 373 | 23 | 10 | 9 | 4,097 | 8 |
| 1,429 | 103 | 12 | 11 | 20,481 | 10 |
| 4,721 | 235 | 14 | 13 | 98,305 | 12 |

## Prescribing many parity transitions

Write $b_0,b_1,\ldots,b_{B-1}$ for the digits of $d$ from least to most significant. For $1\le q<B$, the parity of $cx_{v+q+1}\bmod m$ is $b_q$: the raw position is even and the number of full turns is $\lfloor d/2^q\rfloor$. The binary expansion of $r_q$ after its radix point starts with $b_{q-1}b_{q-2}\cdots b_0$.

Fix $s\ge1$. Choose a binary word containing every $(s+1)$-digit word consecutively. A cyclic binary de Bruijn sequence provides a linear word of length $2^{s+1}+s$ after copying its first $s$ digits at the end. Such a cycle is an Euler tour on the directed graph of $s$-digit words with the two possible one-bit shifts leaving each vertex; this graph is balanced and strongly connected. Add one digit 1 at each end and take the resulting sequence as the digits of $d$ from low to high, so $B=2^{s+1}+s+2$.

For each of the $2^s$ dyadic cells in $[0,1)$, two occurrences realize its $s$-bit prefix in $r_q$ followed in the low-to-high word by the two alternatives for $b_q$. Here $q\ge s+1$ and the terminal digit $b_0=1$ keeps each $r_q$ strictly inside its cell. The physical perturbation $\epsilon_q/m<2^{-2B}$ cannot cross a cell boundary. Every cell therefore contains physical marks of both parities. Two consecutive marks in that cell must differ in parity, giving an odd gap, and the cells supply distinct gaps. This gives at least $2^s$ odd gaps.

For large $t$, choose the greatest $s$ for which $3(2^{s+1}+s+2)+5\le\log_2t$. The failure of this inequality at $s+1$ gives $\log_2t<12\cdot2^s+3s+14\le24\cdot2^s$. Thus the number of odd gaps exceeds $(\log_2t)/24$. If $t\ge\sqrt m$, the claimed $(\log_2m)/48$ follows. The number of integers $m\le X$ with $t<\sqrt m$ is $O(\sqrt X)$: writing $m+1=\lambda t$ gives $t<\lambda$. Sum the available $t$ up to $\lambda$ over dyadic $\lambda\le\sqrt X$, and up to $(X+1)/\lambda$ over the remaining dyadic $\lambda$. Both geometric sums are $O(\sqrt X)$.

The checker also constructs the multiplier bits by Euler tours for cell depths one through six and verifies both physical parities in every prescribed cell by integer arithmetic. These large geometry checks apply to integer circumferences satisfying the stated separation inequalities; the four small examples in the table use prime circumferences and exhaust their selector deletion tests.
