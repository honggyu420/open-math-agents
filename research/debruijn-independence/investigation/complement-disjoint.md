# Exact maximum when complementary words cannot both be selected

Let the alphabet have even size $a$ and let $x\mapsto\bar x$ be a fixed-point-free involution of its letters. Apply it separately to every letter of a word. A set is complement-disjoint if it contains at most one word of every pair $w,\bar w$. Binary bitwise complementation is the case $a=2$.

**Theorem.** At every even order $n\ge2$, the maximum size of a complement-disjoint independent set is the same with either convention for constant loops. It is

$$
 \frac{a^n}{2}-Q_a(n),\qquad
 Q_a(n)=\frac1{2n}\sum_{\substack{k\mid n\\ k\ \mathrm{odd}}}
       \varphi(k)a^{n/k}.
$$

In the binary case the subtracted term is the classical co-necklace count, also the number of cycles of the complementing cycling register. The register and its orbit enumeration predate this extremal question. [Gabric and Sawada](https://www.cis.uoguelph.ca/~sawada/papers/ccr.pdf) · [OEIS A000016](https://oeis.org/A000016)

One set attains the individual upper bound simultaneously on every orbit of the complemented rotation. Consequently the construction also solves the weighted problem whenever the nonnegative vertex weights are constant on each such orbit.

## Upper bound and orbit count

Set $\tau(w_0\ldots w_{n-1})=w_1\ldots w_{n-1}\bar w_0$. This is always a shift to a distinct vertex. We have $\tau^n w=\bar w$ and $\tau^{2n}w=w$. If an orbit has length $L$, shifting $n$ places within it gives a fixed-point-free involution, hence $L=2d$, $n\equiv d\pmod {2d}$. In particular $n/d$ is odd and $d$ is even. The only independent sets of size $d$ on this even cycle are the two alternating ones. Each contains both a word and its antipode, since those positions differ by $d$. Thus at most $d-1$ words can be selected.

For the count, represent an orbit element by the length-$2n$ word $w\bar w$. Rotation by $j$ fixes this word precisely when its period divides $g=\gcd(2n,j)$. If $g\mid n$, this contradicts complementation. Otherwise $g=2n/k$ for an odd $k\mid n$. The shift by $n$ acts on the $g$ residue classes as $g/2$ disjoint pairs. Their first letters are arbitrary, and their second letters are forced complements. There are $a^{g/2}$ fixed words. Burnside's lemma gives $Q_a(n)$. Summing the individual bounds gives the claimed upper bound.

## Attainment on every orbit

Give the letters distinct real labels so that complementary letters have opposite labels, for example by using the odd integers from $-(a-1)$ to $a-1$. Put $\zeta=\exp(i\pi(n-1)/n)$. For the labeled word $w$, define $Z(w)=\sum_{j=0}^{n-1}w_j\zeta^j$. For a context $u$ of length $n-1$ put $F(u)=\operatorname{Im}\sum_{j=1}^{n-1}u_j\zeta^j$, indexing its symbols from one. Select the words directed from a prefix colored zero to a suffix colored one. This set is independent even with loops retained. Color every nonzero $F$ by its sign, and make all the remaining choices in complementary pairs so that $c(\bar u)=1-c(u)$. This makes the selected set complement-disjoint.

As in the [complemented-rotation construction](../even-lower.md), $Z(\tau w)=\zeta^{-1}Z(w)$. A nonzero orbit therefore has length $2n$ and its successive suffix scores are imaginary parts of these rotations. The positive half-plane occupies $n$ consecutive vertices of the regular $2n$-gon. If the boundary meets two antipodal vertices, their opposite colors again give $n$ consecutive vertices of each color. A step of $n-1$ angular positions crosses from the zero block to the one block exactly $n-1$ times. This attains the upper bound on the orbit.

The zero-amplitude words are disjoint directed cycles of contexts. Indeed, the zero condition determines the first letter from the suffix and also determines the last letter from the prefix, since labels are distinct. Rotation gives the successor within these cycles. On a cycle of length $2d$, label its successive suffix contexts $u_0,\ldots,u_{2d-1}$. They are distinct, and $u_{j+d}=\bar u_j$. Set $c(u_j)=j\bmod2$ for $0\le j<d$, and color its antipodal half by complementation. As $d$ is even, all except the two edges between halves change color. Exactly $d-1$ edges go from zero to one. These color assignments on distinct zero-amplitude cycles are compatible; any remaining zero-score context pair can be colored arbitrarily with opposite colors. This completes the construction.

## Binary transition classes and the unrestricted problem

For a binary word, count its $n-1$ internal changes together with the change from its last bit to the complement of its first. This gives an odd integer $r$ invariant under $\tau$. Its change indicators form an ordinary cyclic binary $n$-word of weight $r$. There are two lifts, exchanged by complementation. Their rotations belong to the same $\tau$-orbit because $\tau^n$ is complementation. Thus the number of orbits in the class is the number $N(n,r)$ of ordinary weight-$r$ necklaces. The exact maximum restricted to that class is $\binom nr-N(n,r)$. The same selection attains these values in every class.

At binary even orders $2,4,6,8,10,12,14,16,18$, the unrestricted-by-weight complement-disjoint maxima are $1,6,26,112,460,1876,7606,30720,123786$. The [integer checker](check_complement_disjoint.py) constructs the set, checks all ordinary shifts and antipodes, and verifies every individual orbit cap and weight-class necklace count. For example, run `python3 investigation/check_complement_disjoint.py 2 4 6 8 10 12 14 16 18`.

For binary even $n\ge6$ the exact subclass maximum falls strictly below even the loop-retained conjectural target $2^{n-1}-N(n+1)/4$. Here $N(m)$ counts all binary length-$m$ necklaces. Indeed $Q_2(n)\ge2^{n-1}/n$, while $N(n+1)\le(2^{n+1}+n2^{(n+1)/3})/(n+1)$ since $n+1$ is odd. For $n\ge10$, $2^{(2n+2)/3}>n^2$, giving $4Q_2(n)>N(n+1)$. Directly, $Q_2(6)=6>N(7)/4=5$ and $Q_2(8)=16>N(9)/4=15$. At order four the complement-disjoint optimum equals the loop-retained optimum. The asymptotic shortfall from the loop-retained target is $(1+o(1))2^{n-1}/(n(n+1))$.

Odd orders behave differently. In the [known odd-order Fourier cut](../odd-proof.md), assign the same distinct opposite real labels and color nonzero scores by sign. Ordinary rotation orbits have odd lengths, so no orbit can coincide with its complement. On every pair of zero-amplitude cycles, choose a maximum alternating coloring on one cycle and complementary colors on the other. Distinctness of labels again makes these cycles disjoint at their contexts. The usual odd-cycle count still gives the unrestricted loop-retained optimum. The minimum-labeled constant can be added in the simple graph by the one-constant argument in the odd-order proof. Its complement is absent because the cut contains no constant. Thus a complement-disjoint set attains the full independence number in either convention at every odd order. At order one this is immediate directly.

## Distance to a larger independent set

Let $A$ be any optimal complement-disjoint set at even order, and list the complemented-rotation half-periods with multiplicity as $d_1\le\cdots\le d_{Q_a(n)}$. If an arbitrary independent set $S$ has $|S|=|A|+g$ with $g>0$, then

$$
 |A\setminus S|\ \ge\ \sum_{j=1}^g (d_j/2-1).
$$

Indeed $A$ saturates each individual cap $d-1$. The only way $S$ can improve on this cap is to use a full alternating parity class of size $d$, so at least $g$ orbits do so. That parity class consists of $d/2$ complementary pairs. At most $d/2$ of its elements already lie in $A$, hence at least $d/2-1$ members of $A$ in that orbit must be deleted. Summing gives the assertion. When $n$ is a power of two every $d_j=n$ and gaining even one net word requires at least $n/2-1$ deletions. For binary $n=40$ there are $16$ orbits of half-period $8$ and all the rest have half-period $40$. Starting from any optimal complement-disjoint set, attaining the simple target $536347135501$ therefore requires deleting at least $6{,}369{,}122{,}231$ original members.

If $4$ divides $n$, every half-period is at least four. Every optimal complement-disjoint independent set is then already maximal in the whole graph with the same loop convention. For binary $n$ congruent to two modulo four, any independent superset of a complement-disjoint optimum gains at most one word. Indeed an improvement with no deletions can only occur on a half-period-two orbit, and there is just one such binary orbit, obtained by extending the four rotations of the periodic pattern 0011.
