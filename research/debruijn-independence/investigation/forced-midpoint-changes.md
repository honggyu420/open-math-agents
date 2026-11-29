# How many strict midpoint colors must change

Let $n=2h\ge4$, $m=n+1$, $\epsilon=\sin(\pi/(2m))$. Let $c$ be any color labeling representing a simple-graph independent set that attains the necklace upper bound, with constant contexts split as in [the matching criterion](necklace-matchings.md). The midpoint sign prescription colors a context $u$ by the sign of $M(u)=\operatorname{Im}z$, with strict pins wherever $|M(u)|>\epsilon$.

**Claim.** At least $2^{h-1}$ separate strict pins disagree with $c$. In fact at least $(1-O(h^{-1/2}))2^h$ do as $h$ tends to infinity through orders where the bound is attained.

For a binary $h$-word $v$, let $P(v)$ repeat each bit twice, and let $p_v$ be $P(v)$ with its last bit removed. If $v$ is nonconstant, $P(v)$ and $P(\operatorname{rev}v)$ are both selected by the paired-word theorem. The prefix $p_v$ must therefore have color zero, and its reversal, the suffix of $P(\operatorname{rev}v)$, must have color one. The unordered pairs $\{p_v,\operatorname{rev}p_v\}$ for these $v$ are pairwise disjoint. In fact $v\mapsto p_v$ is injective, and a word paired from both the left and the right has every consecutive pair equal and is constant. The two midpoint scores on each pair agree because the individual Fourier coefficients $(-1)^j\sin((2j+1)\pi/(2m))$, $1\le j\le m-2$, are symmetric under $j\mapsto m-1-j$. Each such pair of strict midpoint scores forces a separate disagreement.

Take $v_h=0$ and let $A=\{i\le h-1:v_i=1\}$. The coefficients at positions $2i-1$ and $2i$ sum to $2\epsilon\cos(2\pi i/m)$. Therefore

$$
M(p_v)=\epsilon\left(1+2\sum_{i\in A}\cos(2\pi i/m)\right).
$$

Over all $1\le i\le h-1$ the sum of these cosines is $-1/2+\cos(\pi/m)>0$. Pair every subset with its complement inside this index set. At least one of each pair has positive cosine sum, and thus yields a strict positive pin. This gives $2^{h-2}$ nonconstant choices of $v$. The bitwise complements give the same number of different nonconstant choices with strict negative pins, since the midpoint changes sign under bitwise complementation. This proves the bound $2^{h-1}$.

For the asymptotic bound use $t=\lfloor m/6\rfloor$. The first $t$ cosine coefficients are strictly greater than $1/2$. After fixing all other bits of $v$, the condition $|M(p_v)|\le\epsilon$ places their subset sum in a closed interval of length one, including for $v_h=1$ since that bit contributes a fixed additional term. Any strict inclusion chain has at most two subsets whose sums lie in the interval. Count appearances in a uniformly random maximal chain on $t$ elements; a set of size $j$ occurs with probability $1/\binom tj$. The exceptional family therefore contains at most $2\binom{t}{\lfloor t/2\rfloor}$ members, a proportion $O(t^{-1/2})$. Both constant $v$ have weak midpoint scores, so all remaining strict-score choices indeed correspond to the disjoint nonconstant pairs above.
