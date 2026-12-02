# Which adjacent deletions obstruct the affine minimum?

At an odd prime circumference $m$, choose the [affine minimum](skeleton-tilings.md) independently on each pure mask: minimize $k x_i-im$ among its $k$ marks in clockwise order. The single-size proof works with minima and makes every same-size phase conflict impossible. The [two gap moves](pure-gap-rewrites.md) reduce the entire remaining question for this particular choice to checking adjacent pairs of erased marks.

## Exact linear-time test on an upper mask

Rebase the upper circle at its affine winner, so $0=x_0<x_1<\cdots<x_{k-1}$ and $kx_i-mi>0$ for $i>0$. Define
$$T_i=(k-2)x_i-mi.$$
For $k\ge5$, the upper mask is compatible with the affine choices on **all** its smaller pure children if and only if, for every even $j=0,2,\ldots,k-3$, the minimum of $T_0,\ldots,T_j$ occurs at an even rank. The singleton phase makes triples automatically compatible below.

Indeed a contraction can conflict only when the upper phase at the second removed site is one. With root zero, the relevant erased pairs are $(r,r+1)$ for $r=1,3,\ldots,k-2$. The lower affine scores rooted at zero equal $T_i$ at $i<r$, and equal $T_i+2m$ after the erased pair. The latter scores are strictly positive since $T_i> -2mi/k>-2m$. Since $T_0=0$, the lower winner has some rank $b<r$ minimizing the prefix through $r-1$. Its clockwise rank from the first survivor after the erased pair is $k-2-r+b$, including for $r=k-2$ when that survivor is zero. The parity is exactly that of $b$. Therefore this crossing conflicts precisely when $b$ is odd. The minima are unique by coprimality of $k-2,m$.

Equivalently, every odd strict record minimum $T_i$ with $1\le i\le k-4$ must be followed by $T_{i+1}<T_i$. An odd record which fails this condition yields an explicit obstructing child by erasing ranks $i+2,i+3$. The condition compares the outgoing clockwise gap $g_i$ to $m/(k-2)$.

For example at $m=23$, the clockwise gaps $(3,3,3,5,9)$ choose the affine-minimum rank 3. After rebasing the gaps are $(5,9,3,3,3)$. Then $T_0=0,T_1=-8,T_2=-4$ and the two marks at ranks 3 and 4 of this rebased mask give a conflicting contraction. The unrestricted skeleton at this prime is feasible.

Let $\mathcal F_m$ consist of exactly those upper necklaces passing this test, including all triples and the singleton. Taking the affine minimum on every member makes their complete induced phase system feasible, including all shared endpoint conditions between successive sizes. Here each member passes even when its affine lower children are tested outside $\mathcal F_m$. This definition can discard a necklace whose only problematic children have themselves been discarded.

## A positive limiting lower bound for the fraction of pure necklaces retained

Write $\rho=1.324717957\ldots$ for the positive root of $X^3=X+1$. If $D_m$ is the number of all pure rotation classes, then
$$
\liminf_{\substack{m\to\infty\\m\ {\rm prime}}}\frac{|\mathcal F_m|}{D_m}
\ \ge\ \rho^{-18}(1+6\rho^{-2}+15\rho^{-4})=0.0588552571\ldots.
$$
Both counts concern pure necklaces. This fraction does not measure density among all binary words or assert sharpness on any whole de Bruijn graph.

Choose a tail of six gaps, each three or five, with $j\in\{0,1,2\}$ fives. Put $d=18+2j$ and $M=m-d$. Start from any pure necklace at circumference $M$, with $u$ odd gaps and mean $M/u\ge11/2$. Root it at a minimum of $uy_i-iM$, breaking ties by its lexicographically smallest resulting gap word. Write its gaps in this order and append the chosen tail. The result has circumference $m$ and $k=u+6$ gaps.

Every copied prefix has mean at least $M/u$, which is strictly greater than the new mean $m/k$. Uniformly over the allowed base sizes, $m/k\ge m/(2(m-d)/11+6)>5$ for all sufficiently large $m$. Thus the upper affine scores are positive throughout the copied portion after the root and decrease strictly throughout the six added gaps until zero at the final return. The root is the unique upper winner. Moreover $M/u\ge d/4$, which is equivalent to $M/u\ge m/(k-2)$. All copied-prefix values $T_i$ are therefore nonnegative. On the six final gaps they strictly decrease. At any even final-prefix endpoint, the prefix minimum is either the value at zero or the new endpoint itself. There are no ties before the final return by coprimality. The prefix test proves membership in $\mathcal F_m$. At the unique upper winner, the last six gaps recover the tail; removing them recovers the base necklace. This works even when lengths $M$ differ between constructions.

Here are details for the count at the possibly composite circumference $M$. Put $P(z)=z^3/(1-z^2)$. A gap necklace whose word is a $d$-fold repetition contributes $1/d$ to
$$
[z^M]\sum_{u\ge1}\frac{P(z)^u}{u}
=[z^M]\bigl(-\log(1-z^2-z^3)+\log(1-z^2)\bigr).
$$
For odd $M$ this coefficient is $(\rho^M+\alpha^M+\bar\alpha^M)/M$, where $\alpha,\bar\alpha$ are the two nonreal roots of $X^3=X+1$, both of modulus $\rho^{-1/2}$. To replace the weighted count by the unweighted count, every missed contribution comes from repetitions of a gap word of total weight at most $M/3$. The number of such words is $O(\rho^{M/3})$, by the rational series $P/(1-P)$. Allowing at most $M$ possible repetition counts suffices. Thus $D_M\sim\rho^M/M$ along all odd circumferences.

The discarded base necklaces with $u>2M/11$ are exponentially fewer. Their count is bounded by the number of rooted gap words with that many gaps. At $z=3/4$ this is at most
$$
z^{-M}\sum_{u\ge 2M/11}P(z)^u
\ \le\ \frac{\bigl(P(z)^{2/11}/z\bigr)^M}{1-P(z)}.
$$
The exponential base $(27/28)^{2/11}(4/3)=1.324546019\ldots$ is less than $\rho$. This strict inequality also follows by checking that the eleventh power of this base is less than $(13246/10000)^{11}$ and that $(13246/10000)^3<(13246/10000)+1$. Each tail therefore supplies $(1-o(1))D_{m-d}$ distinct images. There are $\binom{6}{j}$ tails of weight $18+2j$. Dividing their disjoint sum by $D_m$ proves the lower bound.

The [independent checker](check_affine_crossings.py) compares the prefix test with all physical adjacent deletions, cross-checks the individual erased pairs, and reconstructs the injected necklaces at the specified prime circumferences.
