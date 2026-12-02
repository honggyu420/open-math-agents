# Rephasing the unit shell forces changes deep inside or defects well outside

Consider **any** context coloring at even order, with $R=|Z|$ and the normalized color $b=c+P\pmod2$ on the signed words. An orbit of the complemented rotation $\tau$ is perfect when $b$ is constant on it; call this constant its phase. Fix $C>0$ and define three counts of orbits:

* $A$ counts the perfect phase-one orbits with $|R-1|\le C/n$.
* $D$ counts the orbits with $R<1/2$ that are not perfect of phase zero.
* $W$ counts the orbits with $2.1<R<2.35$ having at least four monochromatic arcs.

There are constants $c_C,c>0$ such that for all sufficiently large even $n$,

$$D+W\ \ge\ c_C n A - O_C(2^n e^{-cn}).$$

The translated-disk and polygon cuts have $D=W=0$. In particular, prescribing phase one on $\Omega(2^n/n^3)$ orbits of this thin shell forces $D+W=\Omega(2^n/n^2)$. There are only $O(2^n/n^2)$ orbits in the entire deep disk (the [local limit](unit-disk-asymptotic.md) counts its words and all nonzero amplitudes have period $2n$; the shorter periodic words are exponentially sparse). Thus a repair with $o(2^n/n^2)$ additional exterior defects must relinquish phase-zero perfection on a fixed fraction of the deep orbits. The inequality is global and allows simultaneous changes on arbitrarily many orbits.

## Why two opposite perfect neighbors force an excess defect

Join two rotation orbits if two of their physical words differ in one coordinate. Rotating that coordinate to the front realizes a shared suffix context. Its weight parity differs between the two words. Hence a perfect phase-$e$ orbit forces its neighbor to have normalized color $1-e$ at this rooted position. It forces the same value at the antipodal position: $\tau^n$ complements the word and $n$ is even. If an orbit touches both phases it has pairs of antipodal samples fixed to 0 and to 1. Each of the two semicircles from a fixed-zero sample to its antipode contains a fixed-one sample in its interior. Thus the normalized sequence changes at least four times, giving at least four monochromatic arcs. We apply this only to nonzero amplitudes of full period.

## Three radial ranges

We can ignore at most $O(2^n e^{-cn})$ physical words whose nonidentity complemented shift is within Hamming distance four. Choose up to four allowed mismatch coordinates. Except for the full complement shift (which disagrees everywhere), the remaining at least $n-4$ equalities up to signs involve distinct physical coordinates. The undirected constraints have degree at most two and yield a matching of at least $(n-4)/6$ independent equations. The union over shifts and mismatch choices costs a polynomial factor. For an orbit outside this exceptional family, flipping different coordinates gives different neighboring orbits. Indeed, if two such flip words are distinct shifts of each other, rotating back gives a nonidentity shift within distance two of the original word.

For a fringe orbit with $R=1+O_C(n^{-1})$, take those indices $i$ for which $|\Re(\zeta^{-i}Z)|<0.04$. There are $\Omega(n)$, since the projective angular grid has spacing $\delta=\pi/n$. The radius $L$ of the single-flip neighbor satisfies

$$L^2=R^2+4-4a_i\Re(\zeta^{-i}Z).$$

Whatever the letter $a_i$, for all large $n$ this puts $2.1<L<2.35$. Conversely, an orbit in this intermediate annulus touches only $O_C(1)$ distinct shell orbits. For a possible flip direction its angular difference $\theta$ from the amplitude must have

$$\cos\theta=\frac{L^2+3}{4L}+O_C(1/n),$$

where the sign of the letter is included in the direction. Uniformly for $L\in[2.1,2.35]$, the main term stays strictly between zero and one and a fixed distance from one. These directions occupy at most two intervals of length $O_C(1/n)$ on the angular grid. Double counting proves there are $\Omega_C(n A)-O_C(2^n e^{-cn})$ distinct intermediate orbits adjacent to a phase-one fringe orbit.

For every nonexceptional intermediate orbit outside a second exponentially sparse family, at least $c_0 n$ of its neighbors lie in the deep disk $R<1/2$. For a fixed representative, the directions $e^{-ii\delta}$ within $0.05$ radians of the projective amplitude give an index block of length $\Omega(n)$. At least one contiguous subblock of length $\lfloor0.01n\rfloor$ has a fixed choice of required sign of $(-1)^i a_i$ aligning $a_i\zeta^i$ with the amplitude. For a uniform signed word, all such subblocks have at least a quarter of their entries of each sign except with probability $e^{-\Omega(n)}$, by the binomial Chernoff bound and a union over possible starts. This estimate holds even though the required subblock depends on the word. For the matching entries the squared radius after a flip is at most $(L-2)^2+4L(1-\cos0.05)<1/4$. The genericity condition makes these neighbors distinct. One may discard all orbits with an exceptional representative, adding at most a polynomial factor to the number of excluded words.

If such an intermediate orbit avoids $W$, all its deep neighbors must be counted by $D$, by the antipodal argument. A deep orbit has at most $n$ different single-flip neighbors (enumerate all flips of one representative and rotate). Counting incidences gives $D\ge c_0$ times the number of these intermediate orbits outside $W$. Combining the estimates proves the assertion.
