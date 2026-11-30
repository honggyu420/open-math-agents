# Size limit on improving one complemented orbit at a time

Start from the [translated-polygon cut](forest-translated-polygons.md). A single-orbit move can change any subset of the context colors on one complemented-rotation orbit. Outside an exponentially sparse set of words, every strictly improving such move gives the orbit perfect alternation with normalized parity zero, gains exactly one selected word and has amplitude in

$$1\le |Z|\le1+100(\pi/n)^2$$

for all sufficiently large even orders. Consequently any collection of individually improving moves with disjoint incident arcs gains at most $O(2^n/n^4)$ in total. The [compatible patch theorem](forest-translated-polygon-patches.md) attains this order. The bound concerns comparisons to the fixed polygon cut. A joint move can alter orbits that do not improve on their own.

## The necessary local condition

As in the patch theorem, discard words with a repeated $(n-2)$-string in their antiperiodic extension. There are $O(n^2 2^{n-(n-2)/6})$ such words. For every remaining candidate, the orbit contexts are distinct, and the only arcs between them are the candidate's own consecutive arcs. Thus the two external arcs at each changed context may be counted independently.

No context of any complemented orbit lies between two monochromatic arcs of that orbit, for all sufficiently large $n$. Central orbits alternate. On each exterior orbit the two defects lie at the two axial blocks' edges; each block lies within angular distance at most $\arcsin(\sec(\delta/2)/2)$ of its respective axis, where $\delta=\pi/n$. These neighborhoods, enlarged by one grid step, are separated by more than one further grid step for all large $n$. Consequently changing a single context on its external orbit can never increase the number of bichromatic external arcs. If its two outer colors agree then both incident arcs were bichromatic, and both become monochromatic. If they differ, the total is unchanged.

A strict overall gain must therefore perfect a previously exterior orbit, giving the only available gain of two bichromatic arcs, while every pair of external arcs preserves its total. With $z=(-1)^PZ$, write $e$ for the new common normalized color. For each changed sample $f(z)\ne e$ its two external neighbors must have different normalized colors,

$$f(e^{-i\delta}(2A-z))\ne f(e^{i\delta}(2A-z)),$$

where $A=(-1)^P a_0$. The outer weight parities agree, so this is exactly the physical color test. We use only samples away from real-axis score ties, or strictly inside one of the polygons.

## Two directions force the thin annulus

The candidate radius $R=|z|$ is at least 1, since every smaller orbit already alternates. First suppose $e=1$ and take a sample within $\delta/2$ of the negative imaginary axis. This sample has $f(z)=0$. For $1\le R\le2$, it has $|\Re z|<1$ and is outside the central polygon; for $R\ge2$, it lies below all polygons. Both exterior neighbors $p_\eta=e^{i\eta\delta}(2A-z)$, $\eta=\pm1$, have $f=1$. Indeed for $R\ge2$ their imaginary parts are at least $R\cos(3\delta/2)-2\sin\delta>\sec(\delta/2)$ for large $n$, so the fallback applies. For $1\le R\le2$ their imaginary parts are positive and their real coordinates differ from $2A$ by at most $2(1-\cos\delta)+2\sin(3\delta/2)<1$. The only possible polygon is odd-indexed, also giving 1. This contradiction forces $e=0$.

Take the sample within $\delta/2$ of the positive imaginary axis. Its color is 1 by the same two radius cases. Both neighbors have negative imaginary parts. At $R\ge2$ they lie below all polygons. In the range $1+8\delta\le R\le2$ only the polygon at $2A$ is possible by the preceding real-coordinate bound, but $|p_\eta-2A|\ge R-2|e^{i\delta}-1|\ge R-2\delta>\sec(\delta/2)$. Thus neither neighbor can have color 1, and strict improvement requires $R<1+8\delta$.

Finally assume $R=1+v$ with $100\delta^2<v<8\delta$ and take a sample $z=R e^{it}$ where $|t|\le\delta/2$. For large $n$, $v<1/2$ and

$$|z-2|^2=(1-v)^2+4R(1-\cos t)<1.$$

This sample is in the odd-indexed unit disk at 2, so it must be changed. For $b=2A-2$, each of its two neighbors satisfies

$$|\Re(p_\eta-b)-(1-v)|\le2(1-\cos\delta)+R(1-\cos(3\delta/2))<3\delta^2,$$
$$|\Im p_\eta|\le2\sin\delta+R\sin(3\delta/2)<4.3\delta.$$

Therefore $|p_\eta-b|^2\le(1-v+3\delta^2)^2+19\delta^2<1$. Here $(1-v)^2\le1-3v/2$ and $v>100\delta^2$. Both neighbors lie in the same even-indexed translated polygon at $b$, violating the necessary color test. This proves the announced radius restriction.

The polynomial-resolution [local limit](unit-disk-asymptotic.md) bounds the probability of the resulting annulus by $O(\delta^2/n)=O(n^{-3})$. Every noncentral orbit has $2n$ words, and each generic improving orbit gains just one. The exceptional words contribute exponentially less even if each gains $O(n)$ by changing every incident arc. Summing these bounds proves the order of the obstruction.
