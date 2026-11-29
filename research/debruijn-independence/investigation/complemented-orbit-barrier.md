# Perfect complemented-rotation orbits and Fourier choices that must change

Let $n\ge4$ be even. Use signed letters $w_j\in\{-1,1\}$ and the complemented rotation
$$ \tau(w_0\ldots w_{n-1})=w_1\ldots w_{n-1}(-w_0). $$
It is a shift edge. Its orbits have even length because every step changes the parity of the Hamming weight, and their lengths divide $2n$ since $\tau^n w=-w$. Call an orbit perfect for an independent set $S$ if exactly half its words are selected. In that case the selected words alternate around the orbit.

**Exact necessary condition.** At least
$$ 2^n-2n\big(2^{n-1}-|S|\big) $$
words lie on perfect orbits. Indeed every imperfect orbit misses at least one word relative to its own half-size bound, and has at most $2n$ words. This applies to either loop convention. At the conjectured maximum it requires at least $(1-o(1))2^n/n$ words on perfect orbits: for $m=n+1$ odd, Burnside gives $N(m)=2^m/m+O(2^{m/3})$ since a nonidentity rotation fixes at most $2^{m/3}$ words.

On a perfect orbit the set selects one Hamming-weight parity throughout. In particular $w$ and its bitwise complement have identical membership there, since $n$ is even. This exact counting condition limits any Fourier construction that can change only words close to a zero score.

## Quantitative obstruction at a fixed score

Put $\zeta=\exp(i\pi(1-1/n))$ and $Z(w)=\sum_{j=0}^{n-1}w_j\zeta^j$. Fix $0\le q<1$. Suppose the necklace bound is attained along a sequence of even orders. For any attaining sets $S$, the number of words where $|\operatorname{Im} Z(w)|>q$ and membership disagrees with the prescription $\mathbf1\{\operatorname{Im}Z(w)>0\}$ is at least
$$
\left(\frac{\arccos q-q\sqrt{1-q^2}}{\pi}-o(1)\right)\frac{2^n}{n}.
$$
The bound holds equally with the opposite sign convention. At $q=0$ its coefficient is $1/2$; at $q=1/2$ it is approximately $0.1955$.

To prove it, choose whole perfect orbits with total size $(1+o(1))2^n/n$ using the counting inequality (the overshoot is at most $2n$). Rotation multiplies $Z$ by $\zeta^{-1}$. A nonzero orbit therefore has length $2n$ and uniformly spaced angles. At radius $r>q$ the fraction of angles with strict imaginary magnitude greater than $q$ is
$$ f_q(r)=\frac{2}{\pi}\arccos(q/r) $$
up to $O(1/n)$ uniformly in $r$. Put $f_q(r)=0$ below the threshold, including $r=0$. Antipodal pairs of these words have opposite prescribed signs and equal actual memberships. Exactly half give disagreements. The angle errors summed over the chosen orbits are $o(2^n/n)$.

For each fixed $r>0$ the number of **all** words with $|Z|\le r$ is $(r^2+o(1))2^n/n$. This follows by Fourier inversion for a fixed disk from the [signed-sum local limit](small-ball.md); the signed directions modulo $\pi$ are the evenly spaced $n$ directions in that proof. The atom at radius zero is $o(2^n/n)$. Since $f_q$ is nondecreasing, the smallest possible sum of its values on the chosen number of words is obtained by taking the smallest radii. More explicitly, for any fixed partition of $[0,1]$ the radial counts on its subintervals converge after division by $2^n/n$ to their integrals against $2r\,dr$. The full disk of radius one has the chosen mass up to $o(2^n/n)$; exchanging surplus or missing words changes the sum by at most that amount. Refining the partition gives the lower bound $\tfrac12\int_0^1 f_q(r)2r\,dr$, equal to the coefficient above. At $q=0$ the vanishing atom handles the jump at zero.

More generally let the deficit from the necklace bound be at most $(c+o(1))2^n/n^2$ with $0\le c<1/2$. The same proof takes a smallest-radii disk of radius $\rho=\sqrt{1-2c}$ and gives coefficient
$$ \frac{\rho^2\arccos(q/\rho)-q\sqrt{\rho^2-q^2}}{\pi},\qquad 0\le q<\rho . $$
Thus a rule with only $o(2^n/n)$ wrong strict pins outside a band of width $q<1$ has asymptotic normalized deficit at least $(1-q^2)/2$. If the band shrinks to zero, such a rule cannot improve the leading deficit coefficient $1/2$ of the [complemented-rotation construction](../even-lower.md).

## Transfer to the ordinary midpoint and search scores

The obstruction is stable under replacing the sine grid by the nearby one used in the ordinary necklace construction. With $M$ the raw midpoint context score of [the adjacent-layer proof](induced-layers.md), one has
$$
2M(\operatorname{prefix} w)=\operatorname{Im}Z(w)+E_1(w),
\qquad
2M(\operatorname{suffix} w)=-\operatorname{Im}Z(w)+E_2(w).
$$
Each error is a signed sum with all coefficients $O(1/n)$. Indeed $2M$ uses centered signed bits and coefficient $(-1)^j\sin(\pi(j+1/2)/(n+1))$ in context position $1\le j\le n-1$. Match indices beginning at word position zero and apply the Lipschitz bound for sine, including the single end coefficient of size $O(1/n)$. For a uniformly random word, Hoeffding's inequality bounds each $\Pr(|E_i|>\eta)$ by $2\exp(-c_0 n\eta^2)$ for an absolute $c_0>0$. At fixed $\eta>0$ this exceptional set has size $o(2^n/n)$.

It follows that the raw midpoint cut and **every** independent set attaining the upper bound differ on at least $(1/2-o(1))2^n/n$ word memberships. Indeed outside the two error sets the cut agrees with the negative sign whenever $|\operatorname{Im}Z|>\eta$. Apply the strict-pin bound and let $\eta$ decrease to zero. The same reasoning applies to the individual word score $\sum_{j=1}^n b_j\sin(\pi n j/(n+1))$ used in [the guided search](../search-method.md), where $b_j$ are ordinary binary bits. The coefficients sum to zero, so twice this score is a signed sum differing from $-\operatorname{Im}Z$ by coefficients $O(1/n)$. In particular any fixed absolute cutoff below $1/2$ for that unscaled score eventually excludes **every** sharp solution, if the pins are mandatory. These statements do not constrain a search that can release them.

The [integer orbit checker](check_perfect_orbits.py) computes the exact counting bound and the number of words actually lying on perfect orbits in a packed certificate, without a Fourier calculation.
