# Three asymptotic terms for words with bounded Hamming weight

Let $n$ be even, and let $S_K(n)=\sum_{j=0}^K\binom nj$ count its binary words with at most $K$ ones. Write $\alpha_K(n)$ for the independence number of the graph induced by those words under the usual one-bit shifts. The following estimate holds with either convention on constant loops. Put $m=n+1$ and let $N(m,k)$ count the rotation necklaces on $m$ positions with $k$ ones. Define

$$
U_K(n)=\frac12\sum_{\substack{1\le k\le K\\k\equiv K\pmod2}}
\left[\binom mk-N(m,k)\right].
$$

The necklace upper bound $B_K$ is $U_K$ with loops retained. For the simple graph it is $U_K+1$ if $K$ is even and $U_K$ if $K$ is odd.

**Theorem.** There is an absolute constant $C$ such that, for every even $n$ and every $5\le K\le n/2$, one explicit directed cut on the allowed words attains the necklace bound on the top two layers and has size at least

$$
B_K-C\frac{K^2}{n^3}S_K(n).
$$

The relative gap from $B_K$ is therefore $O(K^2/n^3)$, uniformly in this range. In particular, for every fixed $K\ge5$, as $n$ tends to infinity through the even integers,

$$
\alpha_K(n)=\frac{n}{2K}\binom n{K-1}
+\frac{n}{2(K-2)}\binom n{K-3}+O_K(n^{K-3}).
$$

This determines the coefficients of $n^K$, $n^{K-1}$, and $n^{K-2}$. For example, with at most five ones the answer is $n^5/240-n^4/40+31n^3/240+O(n^2)$. The error bound permits a positive deficit. It leaves the even-order equality conjecture open.

## One cut on the union of layers

An $n$-word is an arrow from its $(n-1)$-bit prefix to its suffix. Select arrows that go from color 0 to color 1. This always gives an independent set, including when constant loops are retained.

At each completed weight $k$ in the sum use the [sharp adjacent-layer coloring](induced-layers.md). It acts on contexts of weights $k-2,k-1,k$ in the legal range and selects exactly $(\binom mk-N(m,k))/2$ arrows of weights $k-1,k$. Indeed, these words partition into odd necklace cycles by uniquely completing the omitted bit to total weight $k$. The coloring attains the maximum on each cycle. The cycle lengths are odd and at least three, since $0<k<m$. This proves the stated upper bounds too. At even $K$, the extra word $0^n$ lies outside the pairs and its loop determines whether it can contribute. In particular $U_K\ge (S_K-1)/3$.

For a context $u$ with bit positions $1,\ldots,m-2$ write

$$
\epsilon=\sin\frac{\pi}{2m},\qquad
A(u)=\sum_{j=1}^{m-2}u_j(-1)^j\sin\frac{\pi(j+1/2)}m.
$$

The weight-$k$ coloring takes the sign of $A(u)+\epsilon(k-|u|)$. At zero it uses the tie choices of the adjacent-layer construction. For a deterministic choice one may start each zero-amplitude cycle at its lexicographically first rotation with color 0, alternate to the end of its primitive period, and assign every remaining zero score color 0.

At every context take the color from the **highest applicable** completed weight. The top pair is preserved in full. The only change to the weight-$r$ coloring can occur at a context of weight exactly $r$, where the coloring for $r+2$ takes precedence. This replaces the sign at $A$ by the sign at $A+2\epsilon$. A change is possible only when $-2\epsilon\le A\le0$, which includes both tie endpoints. Each changed context costs at most one arrow from its lower pair. Its only eligible arrows there are $0u$ and $u0$, and their selection requires opposite colors at $u$. Summing this loss bound is valid even if both endpoints of a lost arrow change or the new coloring gains other arrows.

## A uniform small-interval estimate

For $3\le r\le n/2$ choose a uniformly random size-$r$ subset of $\{1,\ldots,m-2\}$ for the positions of the ones. Uniformly in any real $s$,

$$
\Pr\big(|A-s|\le\pi/m\big)\le C_0/m
$$

for an absolute $C_0$. To see this, first expose $r-3$ positions of a uniformly sampled ordered tuple without replacement. The remaining ordered triple is uniform on distinct entries of a set of size $M=m-2-(r-3)\ge m/2$. The already exposed sum merely shifts the interval.

On the entire grid there are $O(m^2)$ ordered triples whose signed sine sum lies in any interval of radius $\pi/m$. Divide triples into the eight choices of coordinate signs. Attach to a grid triple $(j_1,j_2,j_3)$ the box $\prod_i[j_i/m,(j_i+1)/m]$. Its volume is $m^{-3}$ and interiors of different boxes are disjoint. Across a box the signed sum of $\sin(\pi x_i)$ differs from its value at the center by at most $3\pi/(2m)$. The volume of all eligible boxes for a given sign choice is therefore at most the probability that three independent signed sines land in an interval of length $5\pi/m$.

For $X$ uniform on $[0,1]$, the density of $\sin(\pi X)$ is $g(y)=2/(\pi\sqrt{1-y^2})$ on $(0,1)$ and zero elsewhere. It belongs to $L^{3/2}$. Reflections preserve this norm. Two applications of Young's convolution inequality take the first two densities to $L^3$, then the third to $L^\infty$, with norm at most $\|g\|_{3/2}^3$. This bounds the volume by an absolute constant times $1/m$ and proves the grid count. Dividing by $M(M-1)(M-2)$ gives the asserted probability, even after the conditioning. [Young's inequality](https://doi.org/10.1073/pnas.72.2.638)

## Counting losses and expanding the bound

The number of changed contexts at any overlap $r\ge3$ is at most $(C_0/m)\binom{n-1}r$, since $2\epsilon\le\pi/m$. Put $t=r+2$. The exact ratio

$$
\frac{\binom{n-1}{t-2}}{\binom nt}=\frac{t(t-1)}{n(n-t+1)}
$$

is at most $2K^2/n^2$ when $t\le K\le n/2$. Summation over the distinct $t$ gives the asserted gap. The overlap $r=1$ has strict agreement by the adjacent-layer proof. The overlap $r=2$ occurs only for even $K\ge6$, where its trivial bound $\binom{n-1}2$ and the possible extra constant fit the same estimate, since $S_K\ge\binom n6$ and $n\ge12$. This also gives the uniform relative bound from $U_K\ge(S_K-1)/3$.

For fixed $k$, Burnside's formula gives the identity term $\binom mk/m$ in $N(m,k)$. The other terms are $\varphi(d)\binom{m/d}{k/d}/m$ for divisors $d>1$ of $\gcd(m,k)$. Each such $d$ is at least three since $m$ is odd. The contribution of completed weight $k$ is thus $n\binom n{k-1}/(2k)$ up to an error $O_k(n^{\lfloor k/3\rfloor-1})$, with zero error when there are no such divisors. The pairs below $K-2$ contribute $O_K(n^{K-4})$. Substituting in the constructive bound gives the expansion.

[Executable check on induced graphs](check_sparse_asymptotic.py)
