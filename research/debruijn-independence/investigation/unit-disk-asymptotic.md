# The unit Fourier disk and a third-order bound at every even order

Let $n$ be even, $\zeta=\exp(i\pi(n-1)/n)$, and let $K_n$ count the sign vectors $\sigma\in\{-1,1\}^n$ with $|\sum_{j=0}^{n-1}\sigma_j\zeta^j|<1$. Then
$$\frac{K_n}{2^n}=\frac1n-\frac{3}{2n^2}+\frac2{n^3}+O(n^{-4}).$$
The proof works for the open and the closed disk; even a possible boundary atom would be smaller than any fixed inverse power.

The [translated-disk cut](forest-translated-disks.md) has loop-retained size $L_n=((n-1)2^n+K_n)/(2n)$. Write $U_n=2^{n-1}-N_2(n+1)/4$ for Lichiardopol's upper bound, where $N_2(m)$ counts binary rotation necklaces. Since $n+1$ is odd, Burnside's formula gives $N_2(n+1)=2^{n+1}/(n+1)+O(2^{(n+1)/3})$. Hence
$$U_n-L_n=\frac{2^n}{4n^3}-\frac{2^n}{2n^4}+O(2^n/n^5).$$
A loop-retained set is also simple-independent and the simple upper bound is $U_n+1$. In particular the unrestricted independence number in either convention agrees with the conjectured value through the complete term of size $2^n/n^2$. The asymptotic for the displayed gap concerns this explicit construction.

## Decay at every fixed polynomial frequency scale

In distribution the root directions may be replaced by $v_j=(\cos(\pi j/n),\sin(\pi j/n))$: reflection and independent sign changes do not affect the radial law. The characteristic function is $\chi_n(t)=\prod_j\cos(t\cdot v_j)$. Put $d(x)=\operatorname{dist}(x,\pi\mathbb Z)$ and
$$D_n(s,\theta)=\sum_{j=0}^{n-1} d(s\cos(\theta+\pi j/n))^2.$$
Then $|\chi_n(t)|\le\exp(-D_n(|t|,\arg t)/2)$ by $|\cos x|\le\exp(-d(x)^2/2)$.

For any integer stride $1\le h\le n$, subtract two samples $h$ places apart. Their difference is a sinusoid of amplitude $s'=2s\sin(\pi h/(2n))$. The triangle inequality modulo $\pi$, followed by $(a+b)^2\le2a^2+2b^2$, gives
$$D_n(s,\theta)\ge\tfrac14D_n(s',\theta')$$
for the new phase. The squared distances are periodic over $n$ samples, so this includes indices that wrap. On a compact range $1/2\le s\le 6$ their mean is bounded below uniformly for large $n$. Indeed the continuous angular integral is positive for each such amplitude and the Riemann sums converge uniformly in both amplitude and phase.

Fix $A>0$. Starting from $n\le s\le n^A$, use stride one while $s\ge n$. Each step multiplies $s$ by $2\sin(\pi/(2n))\in[2/n,\pi/n]$; at most $\lceil A\rceil+1$ steps are needed for large $n$, and the last amplitude is at least 2. For $6<s<n$, take $h=\lceil n/s\rceil$. Then $s'\ge 2$ and $s'\le\pi(1+s/n)<2\pi$. The same compact-interval bound above holds with upper endpoint $2\pi$. This proves, uniformly in direction,
$$\sup_{1/2\le |t|\le n^A}|\chi_n(t)|\le\exp(-c_A n)$$
for some $c_A>0$. It supplies the high-frequency control needed to integrate an Edgeworth expansion against a sharp disk indicator.

## Expansion at zero

Use a nonnegative smooth unit-integral mollifier supported in the disk of radius $\delta=n^{-4}$. Convolving it with the indicators of disks of radii $1-\delta$ and $1+\delta$ gives lower and upper approximations for either unit-disk convention. Their Fourier transforms are bounded by $O_M((1+\delta|t|)^{-M})$ for every fixed $M$, uniformly in $n$. The integral over $|t|>n^6$ is consequently $O(n^{-10})$ by choosing $M$ large. The intermediate region from $1/2$ to $n^6$ is exponentially small by the preceding result. On $|t|<1/2$, $|\chi_n(t)|\le\exp(-n|t|^2/4)$. The Fourier transform of each smooth approximation differs uniformly from the Fourier transform of the unit disk by $O(\delta)$ since the real-space difference has $L^1$ norm $O(\delta)$. Its contribution to the integral is $O(n^{-5})$.

Set $u=\sqrt n\,t$ and $r=|u|$. For $n>3$, the grid averages of the second, fourth and sixth powers of the angular cosine are $1/2,3/8,5/16$ exactly. Expanding $\log\cos$ gives
$$\log\chi_n(u/\sqrt n)=-r^2/4-r^4/(32n)-r^6/(144n^2)+O(r^8/n^3).$$
Use this on $r\le\log n$; beyond this range the Gaussian bound gives a superpolynomially small contribution. In the same variables the unit disk's Fourier transform, divided by $\pi$, is
$$1-r^2/(8n)+r^4/(192n^2)+O(r^6/n^3),$$
by its second and fourth coordinate moments. After exponentiation the remainders integrate against a Gaussian times a fixed polynomial, and contribute $O(n^{-4})$ to the probability, including the Jacobian. Inversion with normalization $(2\pi)^{-2}$ gives leading term $1/n$. Under the normalized density proportional to $e^{-r^2/4}$ on $\mathbb R^2$ one has $\mathbb E r^{2j}=4^j j!$. The first relative correction is $-\mathbb E(r^2/8+r^4/32)=-3/2$. The second is
$$\mathbb E\left(r^4/192+r^6/256+r^8/2048-r^6/144\right)=2.$$
This proves the expansion. The same smoothing argument, with a smaller polynomial scale if needed, gives a finite local expansion of any prescribed fixed order. [Earlier small-ball estimate](small-ball.md)
