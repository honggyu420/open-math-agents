# An exact signed deletion problem one dimension lower

Let $n$ be even and $q=n-1$. Map a binary $n$-word $x$ to its $q$ successive differences $D(x)_j=x_j+x_{j+1}$ modulo two. Each $q$-word $y$ has two lifts indexed by the first physical bit. On the shift arc from $y$ to $z$ in the order-$q$ graph, place the binary label $g(y)=1+\mathrm{wt}(y)\pmod 2$. Keep separate constraints for opposite arcs. Discard the loops in this signed graph.

Call an induced subgraph *balanced* if there is a coloring $c$ of its vertices satisfying $c(z)=c(y)+g(y)$ on every retained arc. Equivalently, each undirected closed walk has label sum zero, with the same label used when traversing an arc backward. Write $i(H)$ for the number of isolated vertices of $H$, excluding $1^q$ from this count even if isolated.

**Theorem.** With physical loops deleted, the exact independence number at order $n$ is

$$
2^q-\min_Z\bigl(|Z|-i(B_q-Z)\bigr),
$$

where the minimum is over sets whose deletion leaves a balanced graph. With physical loops retained, the formula is the same with the additional requirement $0^q\in Z$.

**Proof.** In a physical independent set, let $Z$ be the set of completely empty fibers. Retain one lift per nonempty fiber and write $b(y)$ for its first physical bit. A shift from a lift of $y$ with first bit $b$ to the fiber of $z$ ends at the lift with first bit $b+y_1$. For distinct fibers, the two chosen lifts therefore avoid adjacency on this arc exactly when $b(z)=b(y)+1+y_1$. Set

$$
c(y)=b(y)+y_2+y_4+\cdots+y_{q-1}.
$$

The sums at the two ends of an arc differ by $\sum_{j=2}^q y_j$, since $q$ is odd. This gives the asserted labels. It also proves sufficiency of balance for choosing one lift throughout. The loop above $0^q$ consists of the self-loops of the two physical constants. Above $1^q$ the two lifts are adjacent to each other, but a single lift is allowed. These are the only quotient loops.

If a fiber contributes both lifts, each of its adjacent distinct fibers must be empty: either lift in a neighboring fiber conflicts with one of the pair. Conversely, both lifts of an isolated vertex can be selected except at $1^q$. Choices in different such fibers are independent. Thus for fixed feasible $Z$ the largest physical set has $2^q-|Z|+i(B_q-Z)$ members. Maximizing proves the formula.

**Known exact cost before the isolated-vertex gain.** Requiring at most one lift per fiber is exactly complement-disjointness. Consequently the [complement-disjoint theorem](complement-disjoint.md) gives

$$
\min_{B_q-Z\ {\rm balanced}} |Z|
=Q_2(n)=\frac1{2n}\sum_{\substack{k\mid n\\k\ {\rm odd}}}\varphi(k)2^{n/k}.
$$

The minimum stays the same when $0^q\in Z$ is required. If $N(m)$ is the number of binary necklaces of length $m$, a proof of the full loop-retained conjecture can equivalently exhibit a balanced deletion with
$i(B_q-Z)-(|Z|-Q_2(n))=Q_2(n)-N(n+1)/4$.
For the simple convention add one to the right. The equality trades the cost beyond a minimum balanced deletion against the exact number of fibers that can be doubled.

The necessary holes themselves have a simple description. Extend each difference word $y$ by the one bit that makes its length-$n$ weight odd; rotate the resulting word and erase its final bit again. This permutation of the $q$-words is the projection of complemented rotation upstairs. A projected cycle of length $d$ has even length and lifts to one cycle of length $2d$. The signed sum on its edges is odd: a compatible choice of first physical bit changes by $1+y_1$ at each step, whose sum is $d$ plus the primitive period's weight. That primitive weight is odd since the full weight is odd. Thus every balanced deletion hits every one of these vertex-disjoint cycles. The displayed exact minimum attains this lower bound. Every minimum balanced deletion takes exactly one vertex from each of them. On each remaining path all signed colors are forced by either choice of the initial color.
