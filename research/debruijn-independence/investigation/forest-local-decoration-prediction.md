# Local prediction at a primitive descent mask

Consider the equal-gap necklaces of odd circumference $m=pq$, with $p,q\ge3$ odd. Their blocks are $0^{k_j}1^{p-k_j}$, $1\le k_j\le p-1$. Write $a=p-1$, $f=(p-2)/(p-1)$, and let $\mathcal W$ be the words read after omitting the first site of block zero when $k_0\ge2$. There are $F=fa^q$ such words, each with the same rooted primitive sibling mask $B$. Each word recovers its unique rooted decoration string by adjoining the original omitted 0. [Construction and circle bounds](forest-primitive-decoration-obstruction.md)

A local predictor can use the whole rooted mask $B$ and the decorations at any specified offsets $S\subseteq\mathbb Z/q$ from the omitted block. Include $0$ in $S$ for convenience, adding it when necessary. The predictor is an arbitrary function of these observations and may be different for each $p,q$. Put $K=|S-S|$ and let $\Delta$ be the deficit in independent-set size from the complete necklace incidence upper bound divided by two.

**Prediction theorem.** For a sharp independent set, the success probability $P$ of every such predictor on a uniform word of $\mathcal W$ satisfies

$$
 \left|P-\tfrac12\right|
 \le \frac{6\sqrt{K/q}+1/q+2a^{-2q/3}}{2f}.
$$

In particular any predictor using a contiguous interval of $r=o(q)$ decoration letters, including the root, is correct on a fraction $1/2+o(1)$. The estimate is uniform in $p$. A predictor using only the primitive mask has the same limit. Thus each membership value occurs on asymptotically half of $\mathcal W$. A predictor observing binary letters within distance $o(m)$ of the omission reads only a contiguous cyclic interval of $o(q)$ blocks when $q$ tends to infinity, and obeys the same bound.

**Size tradeoff.** Let $E$ be the number of prediction errors on $\mathcal W$ for an arbitrary independent set. For any odd $1\le t<q$ with $S\cap(S+t)=\varnothing$,

$$
  2E+4t\Delta \ \ge\ \tfrac12f^2a^q-tN_a(q),
$$

where $N_a(q)$ is the number of length-$q$ necklaces on $a$ letters. For predictors on consecutive intervals of length $r=o(q)$, one may take the odd member of $\{r,r+1\}$ for all sufficiently large $q$. Since $N_a(q)\le a^q/q+2a^{q/3}$, an independent set following such a predictor exactly on $\mathcal W$ loses $\Omega(a^q/r)$ words from the full bound.

## Proof of the prediction estimate

Sample the $q$ decorations independently and uniformly on $[a]$. At each rooted start $j$ let $Y_j$ equal the predictor's sign, valued in $\{-1,1\}$, if $k_j\ge2$, and set $Y_j=0$ otherwise. Write $\mu=\mathbb E Y_j$, independent of $j$. Write $s_j\in\{-1,1\}$ for the actual independent-set membership sign at start $j$, using the same sign convention as the predictor.

For a decoration string of full period $q$, sharpness makes the sampled sequence $(s_j)$ alternate except for one equal neighboring pair. On the linear interval $0,\ldots,q-1$, the signs $s_j(-1)^j$ therefore change at most once, and $|\sum_j s_j|=1$. Define

$$
 M=\max_{0\le h\le q}\left|\sum_{j<h}(-1)^j(Y_j-\mu)\right|.
$$

Splitting at the sole possible sign change gives $|\sum_j s_jY_j|\le 3M+1$. The exceptional strings of smaller period number at most $\sum_{d=1}^{\lfloor q/3\rfloor}a^d\le2a^{q/3}$, since $q$ is odd. On them the absolute sum is at most $q$.

To bound $\mathbb E M$, form a dependency graph on starts $j$ by joining translates $j+S$ that intersect. Its degree is at most $K-1$, so a greedy coloring uses at most $K$ colors. In each color group the variables $(-1)^j(Y_j-\mu)$ are independent, centered, and have variance at most one. For a color of size $u$ the expected maximum of its absolute partial sums is at most $2\sqrt{u}$. Indeed the probability of reaching level $z$ before the final sum is at most $u/z^2$, by conditioning on the first crossing of absolute value $z$. Centered independent increments after that crossing contribute nonnegative conditional expected squared gain. Integrating $\min(1,u/z^2)$ yields the asserted expectation. By the triangle inequality and Cauchy-Schwarz, summing the maxima over color groups gives $\mathbb E M\le2\sqrt{Kq}$.

Rotational invariance of the uniform decoration distribution gives $\mathbb E(\sum_j s_jY_j)/q=f(2P-1)$. Combining the bounds proves the theorem.

## Proof of the size tradeoff

The qualifying status and predicted bit at roots $0,t$ are independent and identically distributed when the two observed decoration sets are disjoint. If the conditional chance of predicting 1 at a qualifying site is $\rho$, the chance that both roots qualify and receive equal predictions is

$$
 f^2\big(\rho^2+(1-\rho)^2\big)\ge f^2/2.
$$

Thus at least $f^2a^q/2$ rooted decoration strings have this property. Equivalently, count arcs from start $j$ to start $j+t$, taking each start once per primitive period in each decoration necklace. In this count a word on which the predictor errs can spoil at most two arcs, as first or last endpoint. The surviving arcs have equal actual membership at both ends. Each traverses exactly $pt$ binary edges, an odd number, and hence encounters a $00$ edge of the independent pattern. The statement includes arcs that wrap more than once around a shorter primitive period.

On each necklace, every binary edge belongs, with multiplicity, to exactly $t$ of these arcs. If it contains $h$ equal edges, they are all $00$. Its own incidence deficit is $(h-1)/2$. Consequently the sum of all $h$ on these decoration necklaces is at most $N_a(q)+4\Delta$, since the total incidence deficit over every binary necklace is $2\Delta$. Bounding the surviving arcs by $t$ times this sum proves the tradeoff. The estimate on $N_a(q)$ follows by giving every full-period orbit weight $1/q$ per rooted string and counting all shorter-period strings as above.

The [finite checker](check_local_decoration_prediction.py) enumerates every predictor on five small observed-offset families and independently checks the separated-pair counts and sharp-phase estimates.
