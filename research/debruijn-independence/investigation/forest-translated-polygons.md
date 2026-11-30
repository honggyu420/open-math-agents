# A regular polygon in place of the translated disk

Use the [translated-disk construction](forest-translated-disks.md), replacing each open disk by a translate of the open polygon

$$B_n=\{z\in\mathbb C:|\Re(e^{ij\pi/n}z)|<1\text{ for every }0\le j<n\}.$$

Write $H_n=\#\{w:Z(w)\in B_n\}$. The resulting independent set has exactly

$$\frac{(n-1)2^n+H_n}{2n}$$

vertices. This exceeds the unit-disk count by $(\pi^2/24+o(1))2^n/n^4$ along the even orders.

## Proof of the finite construction

Write $\delta=\pi/n$ and let $\|z\|_B=\max_j|\Re(e^{ij\delta}z)|$. The open translates $B_n+2k$, $k\in\mathbb Z$, are disjoint because their real projections lie in disjoint open intervals. As in the disk construction, a completion in translate $k$ gives its suffix context the color $P(w)+k\pmod2$, and any other completion uses the sign of $\Im Z(w)$ with a fixed convention at zero. This rule agrees for both incoming completions. Rotation through $\delta$ preserves $B_n$, so every central orbit alternates perfectly.

Fix a noncentral orbit with representative amplitude $z\ne0$, and for each positive integer $k$ examine the indices $j\bmod 2n$ with $e^{ij\delta}z\in B_n+2k$. Equivalently $\|z-2ke^{-ij\delta}\|_B<1$. On the regular $2n$-gon of candidate centers $2ke^{-ij\delta}$, the distance to $z$ in this norm is nondecreasing in the ordinary angular distance from the center to $z$.

To see this, take any two distinct centers $p,q$. Reflection across their angular bisector interchanges them and preserves $B_n$. In coordinates parallel and perpendicular to the bisector write them as $(a,b),(a,-b)$, $b>0$. For each first coordinate $x$, the function $y\mapsto\|(x,y)\|_B$ is even and convex, hence nondecreasing on $y\ge0$. A point $z$ nearer in angle to $p$ lies on the $p$ side of the bisector, and the absolute second coordinate of $z-p$ is at most that of $z-q$. This gives the claimed ordering, including ties.

Consequently the accepted angles at any given positive center distance form a consecutive block around the positive real axis, and every nonempty block contains all grid samples closest to that axis. Two different positive $k$ cannot both have a nonempty block, because at their common closest sample two distinct translates would overlap. Central symmetry gives the antipodal block for $-2k$. Swapping these two translated polygons has no effect on the parity of the center index.

For $n\ge4$, each polygon lies in the open disk of radius $\sec(\delta/2)$ about its center. Its positive-axis sample block is contained in $|\theta|<\alpha=\arcsin(\sec(\delta/2)/2)$, where $2\alpha+\delta<\pi$. A nonempty block's exterior neighbors must straddle its axis. Indeed the nearest samples on the two sides occur at angular distances $t$ and $\delta-t$ for $0\le t\le\delta/2$ after a possible reflection. A block containing a nearest sample is an initial segment of the angular-distance ordering, so either it contains both of these samples or its immediate exterior neighbor on the other side is the second-nearest one. The two exterior neighbors therefore have opposite half-plane signs unless one is exactly on the axis. An exact axis sample is closest and belongs to every nonempty block, ruling that exception out. The bound $2\alpha+\delta<\pi$ separates the exterior neighbors from the antipodal block. The constant normalized color across each block shifts the square-wave change to one of its edges. There is still exactly one change per axis. An orbit without accepted samples has the original two changes. For $n=2$ each amplitude is $(\pm1,\pm1)$, every translated open square is empty on the sample, and the formula is immediate.

This proves the exact cardinality, including for amplitudes on polygon boundaries. The polygon is maximal in the following restricted geometric sense. A centrally symmetric convex open set invariant under $\delta$-rotation and disjoint from its translate by 2 cannot contain a real point of absolute value at least 1 in its interior when it also has reflection symmetry across the real axis. Reflection and convexity then force its entire real projection into $(-1,1)$. Rotating this vertical strip gives exactly $B_n$.

## Asymptotic increase

The polygon's area is $2n\tan(\pi/(2n))=\pi+\pi^3/(12n^2)+O(n^{-4})$. The polynomial-frequency Fourier estimates and smoothing argument in the [unit-disk asymptotic](unit-disk-asymptotic.md) or the [previous shrinking-sector local limit](polygon-recoloring.md) give

$$\Pr\{Z\in B_n\setminus\{|z|<1\}\}=(1+o(1))\frac{|B_n|-\pi}{\pi n}.$$

For detail, the annulus between the polygon and the disk has perimeter at most their combined perimeters, uniformly bounded. At smoothing radius $n^{-5}$ its inner and outer approximants have area error $O(n^{-5})$, by the strip bounds for the two convex boundary curves. Their areas are asymptotic to the original $\Theta(n^{-2})$ area. Use a compactly supported smooth mollifier at this radius and split the Fourier inversion integral at $|t|=1/2$ and $n^7$. The low-frequency contribution is asymptotic to area divided by $\pi n$, uniformly since the region has bounded radius. The intermediate-frequency bound beats every polynomial, and the high-frequency mollifier tail is also negligible. Dividing the extra word count by $2n$ proves the stated gain.

## Finite counts

The [integer meet-in-the-middle counter](count_translated_polygons.py) uses a bounding-box tree to count both central regions. The two cuts agree through $n=24$. At the next orders their sizes are as follows.

| $n$ | Disk cut | Polygon cut |
|---:|---:|---:|
| 26 | 32,310,716 | 32,310,756 |
| 28 | 129,586,492 | 129,586,642 |
| 30 | 519,542,612 | 519,543,065 |
| 32 | 2,082,377,317 | 2,082,378,932 |
| 34 | 8,344,404,228 | 8,344,409,067 |
