# A conservation law for weight layers

Let $n=2^s v$ be even, $v$ odd, and $m=n+1$. In the [affine matching formulation](necklace-matchings.md), let $D$ be the parity of matching labels on an insertion run of a weight-$t$ necklace of length $m$. It is 0 or 1 because a matching uses at most one label in that run. At interior weights $2\le t\le n-2$, every such run occurs once among the following equations, with different descriptions of the same run modulo the circular word's primitive period identified.

Take a length-$(n-1)$ context $u$ of weight $t-1$ and write $u=0^r1w$, where $r$ is its leading zero count. The candidate labels are $0^r1w1,0^{r-1}1w10,\ldots,1w10^r$. They are the edges of a path from $u$ to $T(u)=w10^r$. Thus

$$D(u)=r+1+c(u)+c(T(u))\pmod2.$$

Conversely every nonempty zero run has this description, found by starting the circular word at the first one after the run. Two equal contexts give the same representative circular word and matching-label path, so the correspondence respects true periods.

In the weak-composition coordinates $u=0^{g_0}1\,0^{g_1}1\cdots1\,0^{g_{t-1}}$, the permutation $T$ rotates $(g_0,\ldots,g_{t-1})$ to $(g_1,\ldots,g_{t-1},g_0)$. Its orbits are weight-$t$ necklaces of length $n$, represented by cyclic distances $g_i+1$. The *upper* necklace of length $m$ to which the present equation refers instead has distances $(g_0+2,g_1+1,\ldots,g_{t-1}+1)$. For an orbit of the permutation, summing the equations modulo two cancels the context colors. The resulting parity is the primitive period of its length-$n$ binary necklace: this period is precisely the sum of the first $g_i+1$ over one primitive rotation of the composition.

**Forced runs.** If $t\mid n$ and $L=n/t$, the fixed weak composition $(L-1,\ldots,L-1)$ has a one-element orbit. The length-$m$ necklace with distances $(L+1,L,\ldots,L)$ therefore has demand $L\bmod2$ on its unique longer gap for every affine labeling. When $L$ is odd, any saturating matching must split that longer gap and match upward. When $L$ is even, splitting the gap is forbidden. For example $n=18$, $t=6$ forces a split of the 4-gap of $(4,3,3,3,3,3)$. Here the weight-five context is 00100100100100100, which is fixed by $T$; the run has three candidate edges.

**Layer counts.** An odd-period length-$n$ binary necklace is exactly a $2^s$-fold repetition of a length-$v$ necklace (which may itself be periodic). Thus the number of demand orbits requiring odd total is

$$ H_t=\begin{cases}
N(v,t/2^s)&\text{if }2^s\mid t,\\
0&\text{otherwise},
\end{cases} $$

where $N(a,b)$ counts binary necklaces of length $a$ with $b$ ones. If $M_t$ is the required number of upward matching edges from weight $t$, necessarily $M_t\ge H_t$ and $M_t\equiv H_t\pmod2$. In fact both tests hold at all orders. Every necklace of odd length has odd primitive period, so $N(m,t)\equiv\binom mt\bmod2$. The degree recurrence $M_t+M_{t-1}=N(m,t)-\delta_t$, with the holes at $t=0,2,m-2,m$, gives $M_t\equiv\binom nt\bmod2$ in the interior range. Equally, summing primitive period parity over the weight-$t$ length-$n$ necklaces gives $H_t\equiv\binom nt\bmod2$.

For the inequality, let $D_t$ count the $t$-subsets of $\{1,\ldots,n\}$ with sum divisible by $m$. With $\omega$ a primitive $m$-th root, averaging $\prod_{j=1}^{m-1}(1+z\omega^{aj})$ over $0\le a<m$ gives $\sum_t D_t z^t$ by root-of-unity filtering. Including the factor $j=0$ multiplies this polynomial by $1+z$. The expanded product for a particular $a$ is $(1+z^{m/g})^g$ for $g=\gcd(a,m)$, since $m/g$ is odd. This is also the enumerator of bit vectors fixed by the rotation through $a$ places. Burnside's lemma therefore gives $D_t+D_{t-1}=N(m,t)$. Accounting for the deletions at zero and two in the upward recurrence gives

$$M_t=D_t-2(-1)^t\qquad (2\le t\le n-2).$$

For odd $t$ this immediately gives $M_t\ge2>H_t=0$. For even $t$ there are at least $\binom{n/2}{t/2}$ zero-sum choices, obtained from opposite residue pairs. If $2^s\nmid t$, then $H_t=0$. Otherwise put $j=t/2^s$. Among the $n/2$ pairs make $v$ blocks of $2^{s-1}$ pairs; choosing $j$ full blocks gives $\binom{v}{j}$ choices. Here $0<j<v$, and every such weight-$j$ necklace of odd length $v$ has at least three different rotations. Thus $H_t=N(v,j)\le\binom vj/3\le\binom{n/2}{t/2}/3$. It follows that $M_t-H_t\ge\frac23\binom{n/2}{t/2}-2$ for even interior $t$, strictly positive for $n\ge8$. Direct substitution gives the remaining cases $n=4,6$. The orbit constraints can still determine specific compulsory or forbidden runs even when these aggregate tests have slack.

**Constant contexts.** Weight $t=1$ has no first one in the lower context, so the permutation formula does not apply. Its unique run is the full weight-one path from $0^{n-1}$ to itself. The outgoing split contributes once and the demand is one. For $t=n-1$ each context has one zero. The context $01^{n-2}$ is the only one with $r=1$, and its path contains the all-one state as an interior state, contributing one extra bit to its equation. All the other paths have a single edge with a nonconstant tail. They form one permutation orbit, with corrected total parity one. For $t=n$ the only state is $1^{n-1}$, and its length-one path is the constant word. The outgoing split changes the naive demand one to zero. These corrections are for the simple convention; none occurs with loops retained.

**Sliding a previous matching position.** Moving a lower-layer insertion forward by one slot flips the color of exactly the intervening context. This toggles the two incident demand edges on its permutation orbit, one in the old upper necklace and one in the new. If the two edges are distinct, the change in half the total excess of occupied or demanded places is $1-D_{\rm old}-D_{\rm new}$, counting lower occupancy transfers as zero total. A self-loop's two toggles cancel. A move across two occupied demand edges removes two excess places, as in the tied-maximum repair of [the three-layer construction](three-layers.md).
