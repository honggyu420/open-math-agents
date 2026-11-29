# A necessary change of Fourier signs at every even order

One candidate for the full conjecture is to assign a context its midpoint Fourier sign whenever the magnitude of its score exceeds a threshold. For the simple binary graph, **every such threshold below $1/2$ is impossible at every even order $n\ge4$**.

Write $m=n+1$, $\delta=\pi/m$, and $\epsilon=\sin(\delta/2)$. When the two unknown letters occupy positions $0,m-1$, rotate the highest primitive Fourier harmonic to make their imaginary coefficients both $\epsilon$. The midpoint imaginary score of a context $u$ of length $n-1$ is
$$
H(u)=\epsilon+\sum_{j=1}^{n-1}(-1)^j\sin((j+1/2)\delta)u_j.
$$
The coefficients at positions $j$ and $n-j$ coincide, so $H(u)=H(\operatorname{rev}u)$.

Let $r=\lfloor n/4\rfloor$ and $p=1^{2r}0^{n-2r-1}$. The word $p0$ is nonconstant and obtained by doubling every letter of a shorter word. By the [paired-word theorem](../paired-words.md), it must belong to every set attaining the necklace bound. The same holds for its reversal. In the directed cut corresponding to the independent set, $p$ is therefore a source and its reversal is a sink. Neither context is constant. They must receive opposite colors.

In fact both scores are exactly $1/2$. Combining the terms in successive pairs gives
$$
H(p)=\epsilon\left(1+2\sum_{i=1}^r\cos(2i\delta)\right)
=\frac{\sin((2r+1)\delta)}{2\cos(\delta/2)}
=\frac12.
$$
Here $2r+1=(m+1)/2$ or $(m-1)/2$, according to $n$ modulo four. Bitwise complementation changes the sign of this midpoint score and yields the corresponding obstruction at $-1/2$.

In particular a threshold $K\sin(\pi/(2m))$ with fixed $K$ eventually forces the wrong colors. A construction seeking equality can make decisions depending on the direction of reading, or explicitly leave these contexts adjustable. This argument concerns the simple-graph optimum. It leaves open the use of midpoint signs on specific collections of necklaces in either loop convention.
