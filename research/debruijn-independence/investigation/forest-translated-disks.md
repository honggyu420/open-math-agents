# An independent set from translated unit disks

Let $n$ be even. Regard an $n$-word as an arc directed from its $(n-1)$-letter prefix to its $(n-1)$-letter suffix. For any 0/1 coloring of the contexts, the arcs directed from color 0 to color 1 form an independent set in the order-$n$ binary de Bruijn graph, including when the constant loops are retained.

Write $\delta=\pi/n$, $\zeta=\exp(i(\pi-\delta))$, and for a signed word $w=(a_0,\ldots,a_{n-1})\in\{-1,1\}^n$ put

$$Z(w)=\sum_{j=0}^{n-1}a_j\zeta^j,\qquad P(w)=\#\{j:a_j=1\}\pmod 2.$$

Let $K_n$ count the words with $|Z(w)|<1$. There is an explicit independent set of size

$$L_n=\frac{(n-1)2^n+K_n}{2n}.$$

The [unit-disk asymptotic](unit-disk-asymptotic.md) computes the resulting deficit from the necklace upper bound. Previously the [central parity construction](parity-recoloring.md) used a disk of radius $2\sin(\pi/n)$. The color rule below compensates for the larger disk throughout the complex plane.

## Coloring the contexts

For a context $u$, take either incoming completion $w=(a,u)$. Put $z=Z(w)$. Whenever $|z-2k|<1$ for an integer $k$, set

$$c(u)=P(w)+(k\bmod 2)\pmod 2.$$

The open unit disks centered on $2\mathbb Z$ are pairwise disjoint. For a point outside them, set $c(u)=\mathbf1_{\Im z>0}$. Switching $a$ shifts $z$ by $2$ or $-2$ and toggles $P(w)$. Disk membership persists, the center index changes by 1, and the imaginary part stays the same. Thus both incoming completions give the same color.

## Counting by complemented rotations

The complemented shift $\tau(a_0,\ldots,a_{n-1})=(a_1,\ldots,a_{n-1},-a_0)$ decomposes all arcs into cycles of consecutive arcs. It multiplies $Z$ by $\zeta^{-1}=-e^{i\delta}$ and toggles $P$. Its $2n$th power is the identity. Since $\gcd(n-1,2n)=1$, every orbit with $Z\ne0$ has length $2n$. On a full cycle, precisely half of the bichromatic arcs go from 0 to 1.

Every cycle with $|Z|<1$ alternates in color and contributes half its length. This includes any shorter cycles with $Z=0$. We next prove that every remaining cycle has exactly two monochromatic arcs and hence contributes $n-1$.

Take a word $w$ with $R=|Z(w)|\ge1$ and put $w_j=\tau^jw$. Write $c_j$ for the color of the suffix of $w_j$ and $b_j=c_j+P(w_j)\pmod2$. Consecutive $c_j$ agree exactly when the corresponding $b_j$ differ. Define $\theta_j=\arg Z(w)+j\delta$ modulo $2\pi$. Off the real axis and outside the disks, $b_j=P(w)+\mathbf1_{\sin\theta_j>0}\pmod2$. Thus without disk corrections there is exactly one change at each of the two real-axis crossings. If a sample lies on the axis, its two neighbors have opposite values, so either choice at the sample still gives one change.

For $R\ge1$, a circle can meet the open disks at only one positive center distance $2k$ and its negative. Indeed the possible radii lie in the disjoint open intervals $(2k-1,2k+1)$ for $k\ge1$. On such a circle the two disks cut out the open windows $|\theta|<\alpha$ and $|\theta-\pi|<\alpha$ modulo $2\pi$, with $0<\alpha\le\arcsin(1/(2k))\le\pi/6$. Multiplication by $(-1)^j$ interchanges these windows, and $k$ and $-k$ have the same parity. Throughout either window $b_j=k\bmod2$.

Around each crossing, the sampled window is either empty or a consecutive block of indices. The exterior neighbors of a nonempty block lie on opposite sides of the same real axis, since $\alpha+\delta<\pi$ and $2\alpha+\delta<\pi$ for even $n\ge2$. They lie outside both windows and have opposite values. Replacing the intervening values by a constant therefore gives exactly one change. At an empty window the unaltered square wave has one change across the crossing. If the radius belongs to none of the open intervals there are no corrections. In every case the two crossings give exactly two monochromatic arcs. Summing the contributions of the $K_n$ interior and $2^n-K_n$ exterior words proves the formula.

## Exact boundary decisions

In fact no signed word ever satisfies $|Z-2k|=1$. Take any prime ideal over 2 in $\mathbb Z[\zeta]$. In the residue field $\zeta^n=1$ and every letter reduces to 1. The geometric sum $\sum_{j<n}\zeta^j$ vanishes if the reduced $\zeta\ne1$, and equals $n=0$ otherwise. Hence $Z-2k$ belongs to the ideal and cannot multiply by its complex conjugate to give 1.

The [exact checker](forest-translated-disks-check.py) bounds errors in both coordinates using rational root isolation and integer arithmetic. It tests both completions at each context, traces every complemented rotation cycle, counts directed cut arcs independently, and checks the cardinality formula. The two integers in each row are $K_n$ and $L_n$.

| $n$ | $K_n$ | $L_n$ |
|---:|---:|---:|
| 2 | 0 | 1 |
| 4 | 0 | 6 |
| 6 | 4 | 27 |
| 8 | 16 | 113 |
| 10 | 84 | 465 |
| 12 | 280 | 1,889 |
| 14 | 1,012 | 7,643 |
| 16 | 3,584 | 30,832 |
| 18 | 13,132 | 124,155 |
| 20 | 48,216 | 499,279 |
