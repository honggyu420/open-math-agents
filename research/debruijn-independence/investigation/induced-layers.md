# Exact independence numbers on Hamming-weight layers

Write $n$ for the even word length, $m=n+1$, and $N(m,k)$ for the number of binary rotation necklaces of length $m$ and weight $k$. An edge of the binary de Bruijn graph shifts a word by one position and appends a bit. All maxima below are for induced subgraphs, so every shift between allowed words is present.

**Two adjacent layers.** For every even $n\ge2$ and $1\le k\le n$, the maximum on words having $k-1$ or $k$ ones is exactly
$$
\frac{\binom{m}{k}-N(m,k)}2.
$$
This holds both when constant self-loops are retained and when they are deleted.

Each allowed word has exactly one completion to a circular word of length $m$ with weight $k$. The successive length-$n$ windows of each resulting necklace are distinct over its primitive period $d$, as the missing bit is determined by weight. All $d$ are joined in a directed cycle. No necklace in this range is constant, and $d\mid m$ is odd. The cycles partition the allowed words, giving the displayed upper bound. Other shift edges can join different cycles.

For the matching lower bound, regard the $n$-words as arrows between their length-$(n-1)$ prefix and suffix. Picking all arrows from color 0 to color 1 always produces an independent set. Fix the weight $k$, put $\theta=\pi(1-1/m)$, $\zeta=e^{i\theta}$, and $\phi=(\pi+\theta)/2$. If the context occupies positions $1,\ldots,m-2$, both missing coordinates have the same imaginary coefficient in $e^{i\phi}\sum_j w_j\zeta^j$. This coefficient is $\sin(\pi/(2m))$. The sum of the two missing bits is $k$ minus the context weight, so its completed imaginary part is determined by the context. Color by its sign.

On any necklace with nonzero complex sum, each rotation moves the complex number by $(m-1)/2$ angular grid steps on a regular $m$-gon. A smaller half-circle color class consists of $(m-1)/2$ isolated positions in the temporal cyclic sequence. Thus the directed cut selects $(m-1)/2$ positions, even with either assignment at the one possible zero score. These necklaces have full period. When the complex sum is zero its contexts belong to just one such directed cycle. At fixed weight, two different completions of the same context with zero sum would have to exchange the missing bits 01 and 10. Their sums differ by a nonzero number. The same observation excludes repeated contexts within a primitive period. Alternately color each such odd cycle to select $(d-1)/2$ arrows. This handles all parallel shift choices simultaneously and achieves the upper bound. [Fourier background and the two-missing-coordinate lemma](weight-and-radius.md) · [Earlier odd-order Fourier construction](https://curiouscoding.nl/posts/optimal-sampling/)

**Four boundary layers.** For every even $n\ge4$, the maximum on words having at most three ones, in either loop convention, is exactly
$$
\frac{m-1+\binom m3-N(m,3)}2.
$$
Here $N(m,3)=(\binom m3+\mathbf 1_{3\mid m}\,2m/3)/m$. At order 30 this selects 2,190 of the 4,526 permitted words. Complementing every bit gives the same theorem for words with at most three zeros.

For the upper bound partition the permitted vertices into weights $0,1$ and weights $2,3$, and apply the two adjacent-layer bounds with $k=1,3$.

For simultaneous attainment, take the fixed-weight Fourier colorings just constructed for $k=1$ and $k=3$. The former uses contexts of weights zero and one; the latter uses contexts of weights one, two and three. At a shared context, its unique 1 lies at some position $1\le j\le m-2$. Its two scores are $\lambda_j$ and $\lambda_j+2\epsilon$, where
$$
\epsilon=\sin(\pi/(2m)),\qquad \lambda_j=(-1)^j\sin((j+1/2)\pi/m).
$$
Since $m\ge5$, $|\lambda_j|\ge\sin(3\pi/(2m))=3\epsilon-4\epsilon^3>2\epsilon$. Hence the scores have the same strict sign. Zero-score tie choices on either layer cannot affect the overlap. The colorings therefore define a single directed cut on the union, sharp on both necklace families. This cut supplies the loop-retained maximum. The same upper bound for the simple graph proves the formula there as well. The [three-layer matching theorem](three-layers.md) independently yields the simple-graph result for $n\ge6$ and imposes the extra weight-two cycle constraints.

The same gluing rule already encounters a conflict if the two completed weights shift from $1,3$ to $2,4$. For every odd $m\ge7$, the two-ones contexts beginning 110 and 011 (with every remaining bit zero) give scores $2\epsilon\cos(2\pi/m)>0$ and $-2\epsilon\cos(3\pi/m)\in(-2\epsilon,0)$, respectively, on the lower weight. The upper scores add $2\epsilon$. One pair agrees and the other disagrees even with all ties free. This identifies where this method stops in the interior. [Verification program](check_induced.py)
