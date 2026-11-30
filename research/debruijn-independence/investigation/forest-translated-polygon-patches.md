# An additional positive fourth-order gain from individual word orbits

Let $H_n$ be the regular-polygon count in the [translated-polygon construction](forest-translated-polygons.md). As $n$ tends to infinity through the even orders, there is an independent set of size at least

$$\frac{(n-1)2^n+H_n}{2n}+\left(\frac{\pi^2}{8}+o(1)\right)\frac{2^n}{n^4}.$$

Together with the polygon gain, this improves the unit-disk construction by at least $(\pi^2/6+o(1))2^n/n^4$. The additional orbits have one prescribed signed letter. Angular and radial separation make their simultaneous recoloring compatible. All statements below also apply with loops retained.

## Colored amplitudes and a local test

Use $\delta=\pi/n$ and the signed amplitude $Z$ from the [disk construction](forest-translated-disks.md). Write $P$ for the parity of a word's weight and $z=(-1)^P Z$. Define $f(z)=k\bmod2$ for $z\in B_n+2k$, and $f(z)=\mathbf 1_{\Im z>0}$ otherwise. Away from real-axis ties, the suffix color plus $P$ modulo 2 is exactly $f(z)$. A complemented shift rotates $z$ through $+\delta$. There are two incoming words at this suffix. The other has normalized amplitude $z'=2A-z$, where $A=(-1)^P a_0$ and $a_0$ is the first signed letter. This follows by flipping that first letter in $Z$ and toggling $P$.

We propose changing the suffix colors of a single noncentral orbit to their incident words' weight parities. A color needs changing exactly at its samples $z$ with $f(z)=1$. There is a sufficient test on its external incident arcs. At each such sample require

$$f(e^{-i\delta}z')\ne f(e^{i\delta}z').$$

The external arcs belong to the complemented-rotation orbit of the other incoming word. Their two outer context colors are opposite under the test, since their weight parities agree. Changing the proposed context therefore preserves the number of bichromatic arcs among those two external arcs. Assume for now that no exterior arc joins two contexts of the candidate and that its contexts are all distinct. The candidate itself goes from two monochromatic arcs to zero. Exactly two bichromatic arcs are gained in total, giving one more selected word in the directed cut.

## A positive-area choice of amplitudes

Take $(t,U)$ in the triangle $0<t<1/2$, $0<U<1-2t$ and set $u=t^2/2+U$. For uniform estimates we first work in a compact triangle inside this open triangle. Require one representative to satisfy

$$Z=(1+u\delta^2)e^{it\delta},\qquad a_0=-1.$$

Here $t,U$ range continuously over the indicated region. Every such representative lies outside $B_n$, since $(1+u\delta^2)\cos(t\delta)=1+U\delta^2+O(\delta^4)$. The representative or its antipode has normalized amplitude $z=Z$ and $A=a_0=-1$. At the sample $j$ thereafter the normalized amplitude is $z_j=e^{ij\delta}z$. The antipodal sample $j+n$ negates both $z_j$ and $A_j$, since $n$ is even.

First suppose $z_j=x+iy$ satisfies $|y|>12\delta$. Then $1-|x|\ge (y^2-O(\delta^2))/(1+|x|)$, where the absolute radial error $|Z|^2-1$ is below $2.3\delta^2$ for large $n$. In particular $|x|<1$, and even $|x|+|y|\sin\delta+3.1(1-\cos\delta)<1$. Both neighbors $p_\eta=e^{i\eta\delta}(2A_j-z_j)$, $\eta=\pm1$, therefore have real coordinate strictly between $2A_j-1$ and $2A_j+1$. Only the translated polygon at $2A_j$ can meet them. Both imaginary parts have sign opposite to $y$. Their squared distances from $2A_j$ are, in some order,

$$|Z|^2+4(1-\cos\delta)(2-A_jx)\ \pm\ 4|y|\sin\delta.$$

One value is below 1, the other above $\sec^2(\delta/2)$. The polygon contains the open unit disk and lies within the disk of radius $\sec(\delta/2)$. Exactly one neighbor is in its odd-indexed translate. If the candidate requires a flip, then $y>0$, since $|x|<1$ and the candidate is outside $B_n$. Its external neighbor outside the translated polygon has negative imaginary part and color $f=0$, whereas the neighbor inside has $f=1$.

It remains to check finitely many samples near the two axes. Write $s=t+j$ for the sample near the positive axis. For all large $n$ the antecedent $|y|\le12\delta$ implies $|j|\le14$ here or at the antipode. For $p=1+X\delta^2+iY\delta+O(\delta^3)$ with bounded $X,Y$, the polygon norm is

$$\|p\|_B=1+\big(X+(Y^2-\operatorname{dist}(Y,\mathbb Z)^2)/2\big)\delta^2+O(\delta^3).$$

Indeed the norm is the modulus times the cosine of the distance to the nearest normal direction. All imaginary coefficients below are $\pm t$ plus an integer. Put $D=s^2-U-t^2$. The positive-axis sample lies in $B_n+2$ exactly if $D<0$, by applying the expansion to $2-z_j$. The antipode has the same condition for $B_n-2$. Thus the sample requires a flip when $D<0$ or $s>0$; its antipode does so when $D<0$ or $s<0$.

For a candidate value $A=\pm1$ at the positive-axis sample write $h=2A-1\in\{1,-3\}$. The external neighbors have the expansion $p_\eta=h+X\delta^2+iY\delta+O(\delta^3)$, where

$$X=-u+s^2/2-h/2+\eta s,\qquad Y=-s+\eta h,\qquad G=(Y^2-t^2)/2.$$

The available centers are $h-1$ and $h+1$, whose indices are respectively even and odd. If $X+G<0$, the neighbor belongs to the left polygon and the two values $(f(p_\eta),f(-p_\eta))$ are $(0,0)$. If $-X+G<0$, both values are 1. Otherwise the pair is $(\mathbf1_{Y>0},\mathbf1_{Y<0})$. Compare the two $\eta$ values at each sample and antipode requiring a flip.

The [rational check](check_translated_polygon_patch.py) evaluates the signs at the three vertices $(0,0),(1/2,0),(0,1)$. Each of $s,D,X+G,-X+G,Y$ is affine in $t,U$, as all quadratic terms in $t$ cancel. The weak signs agree at all vertices and at least one sign is strict for every case, determining a common strict sign throughout the open triangle. For every $-14\le j\le14$ either bit passes, except at $j=0$, where exactly $A=-1$ passes. Compactness bounds the absolute comparison values away from zero, so the Taylor errors preserve the signs for sufficiently large $n$. The prescribed first letter supplies the required $j=0$ value. This proves the external-arc test over the entire candidate orbit.

## Avoiding interacting recolorings

Discard words whose $2n$-letter antiperiodic extension has two equal rooted strings of length $n-2$ at different locations. Equality across a displacement of $n$ is impossible. For any other nonzero displacement, this condition imposes $n-2$ equalities up to signs between distinct physical bit coordinates modulo $n$. The undirected constraint graph has maximum degree two and at least $(n-2)/2$ different edges. Greedily choosing a matching supplies at least $(n-2)/6$ independent fair-bit constraints. Over all starting positions and displacements, the number discarded is at most $(2n)^2 2^{n-(n-2)/6}$. The surviving orbit has distinct contexts. An exterior arc connecting two of them would require a repeated $(n-2)$-string to realize their overlap, unless they are consecutive in the original orbit. An ordered pair of such overlapping contexts determines its arc uniquely. This gives the single-orbit gain already proved.

Join two candidate orbits when they share a context or there is an arc between their contexts. In either case, after aligning their antiperiodic extensions the corresponding $n$-words agree except possibly at two adjacent positions modulo $n$. Indeed the common block has length at least $n-2$ and its complement consists of consecutive positions. Fix a representative of the first orbit and write $\Delta$ for the resulting amplitude difference after rotating both words back to this frame. Apart from zero, the possible differences have the forms

$$\pm2\zeta^j,\qquad \pm2\zeta^j(1+\zeta),\qquad \pm2\zeta^j(1-\zeta).$$

The last length approaches 4 and is incompatible with both radii $1+O(\delta^2)$. For length 2, subtracting the squared radii gives $2\Re(\bar Z\Delta)+|\Delta|^2=O(\delta^2)$. The direction of $\Delta$ therefore lies within $O(\delta)$ of the direction opposite to $Z$, because its cosine differs from $-1$ by $O(\delta^2)$. For $|\Delta|=2|1+\zeta|\asymp\delta$, the same equation places the direction within $O(\delta)$ of a perpendicular to $Z$. These restrictions actually exclude every collision for all sufficiently large $n$ on the fixed compact triangle. Write the first representative as $Z=(1+u\delta^2)e^{it\delta}$. In the length-2 case, $\Delta=-2e^{ij\delta}$ with bounded integer $j$. Then

$$Z+\Delta=-1+i(t-2j)\delta+O(\delta^2).$$

Its angle divided by $\delta$ has fractional part approaching $-t$ modulo 1, whereas every candidate phase lies in a compact subinterval of $(0,1/2)$. This is impossible.

For the small difference write $\Delta=2\lambda e^{-ij\delta}(1-e^{-i\delta})$ with $\lambda=\pm1$ and bounded integer $j$, using the direction restriction. Its expansion is $\lambda(2i\delta+(2j+1)\delta^2)+O(\delta^3)$. The fractional angular parameter of $Z+\Delta$ is $t'=t+O(\delta)$, since the imaginary coordinate increases by $2\lambda\delta+O(\delta^2)$. The new radial parameter defined by $|Z+\Delta|=1+u'\delta^2$ satisfies

$$u'-u=2+\lambda(2j+1+2t)+O(\delta).$$

The main term is an odd integer plus or minus $2t$, of absolute value at least $1-2t$. But $U=u-t^2/2$ and $U'=u'-(t')^2/2$ lie a fixed positive distance inside their respective intervals $(0,1-2t)$ and $(0,1-2t')$. Thus $|u'-u|$ is bounded strictly below $1-2t$ uniformly as $n$ grows. This contradiction proves the claimed separation. The zero difference for two aligned words with at most two changes forces no physical changes because the displayed possible differences are nonzero. Hence all distinct surviving candidates can be recolored together, and the gains add.

## Counting candidates

The parameter triangle maps into a single angular sector of width less than $\delta$. Each candidate orbit has exactly one representative in it, since its $2n$ amplitudes have angular spacing $\delta$. For any compact inner triangle of area $V$, the polar area of its image is $(1+o(1))V\delta^3$. With $a_0=-1$ fixed, the [Fourier local limit under finite conditioning](polygon-recoloring.md) gives probability asymptotic to area divided by $\pi n$. For example, smoothing at radius $n^{-6}$ changes the area by $O(n^{-7})$ on this region of perimeter $O(n^{-1})$. Apply the polynomial-frequency bound after deleting one factor of the characteristic function. Including the probability $1/2$ of the prescribed letter gives $(V\pi^2/2+o(1))2^n/n^4$ representatives. The exponentially small deletion has no effect on this term. Taking inner triangles with area tending to $1/4$ proves the stated coefficient.

The [finite patch checker](translated_patch_counts.py) uses the first triangle to propose concrete orbits, verifies their changes by exact integer colors on every incident arc, and certifies compatible gains over the polygon of 55, 157, 570, 1,551 and 4,404 at orders 24, 26, 28, 30 and 32. Numerical rounding in the proposal filter can only omit candidates or send extra candidates to the exact verification. A [second compatible triangle](forest-translated-patch-second-band.md) improves the asymptotic coefficient further.
