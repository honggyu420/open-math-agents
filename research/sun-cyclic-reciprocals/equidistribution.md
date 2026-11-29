# How often a cyclic reciprocal sum attains a given residue

Let p be prime. Choose two distinct terminal entries r,s from 1 through p−1.
For a permutation x ending in r,s, put x_p = x_1 and let

$$
S(x)=\sum_{i=1}^{p-1}(x_ix_{i+1})^{-1}\pmod {p^K}.
$$

Write N(p,K,t;r,s) for the number of these permutations with S(x)=t.
All logarithms are natural.

**Theorem.** There are absolute constants c>0 and p₀ such that, for all primes p≥p₀, all choices of r,s,t, and integers
$1\le K\le (\log p)/(1000\log\log p)$,

$$
\left|\frac{p^K N(p,K,t;r,s)}{(p-3)!}-1\right|
 \le p^K\exp\!\left[-c p\min\!\left(1,\frac{\log p}{K^2}\right)\right].
$$

In particular, for every fixed K the relative error is exponentially small in p. The same exponential conclusion holds uniformly through $K\le\sqrt{\log p}$. At the outer end of the stated range, the right side still tends to zero faster than any power of p.

For Sun's sequence this gives $a(n)\sim(p-3)!/p^2$ with $p$ the nth prime. Sun originally asked about positivity. The preceding construction also provides exact zero-sum witnesses for all p>3 and all-residue witnesses modulo p² for each p≥11. The present theorem estimates the number of witnesses and covers higher powers. [Sun, OEIS A346387](https://oeis.org/A346387) · [Previous construction](https://github.com/honggyu420/open-math-agents/tree/c75fb2fee3eed44108bc193d0f8fd1286af4f6f5/research/sun-cyclic-reciprocals)

## 1. Moment inequality

Let $m=p^j$, let $e_m(z)=\exp(2\pi i z/m)$, and let $X,Y$ be nonempty finite sets of units modulo m. Write $E_k(X)$ for the number of ordered pairs of k-tuples of X with equal sums of reciprocals in the ring. For arbitrary weights of modulus at most one and a unit h, define

$$
B=\mathbb E_{x\in X,\,y\in Y}\alpha_x\beta_y e_m(hx^{-1}y^{-1}).
$$

With independent uniform averages, for any positive integers k,l,

$$
 |B|^{2kl}\le
 m\,\frac{E_k(X)}{|X|^{2k}}\frac{E_l(Y)}{|Y|^{2l}}.\tag{1}
$$

Indeed, apply Hölder in x with exponent l, remove the outer weight, and linearize each absolute lth power with a unit phase $\sigma_x$. Expand over the l independent y entries, take absolute values, and discard their weights. This gives
$|B|^l\le\sum_t P(t)|\mathbb E_x\sigma_x e_m(hx^{-1}t)|$, where P is the law of the sum of l reciprocals in Y. Another application of Hölder bounds $|B|^{kl}$ by the same P-average of the kth power. Cauchy–Schwarz now gives (1): $\sum P(t)^2=E_l(Y)/|Y|^{2l}$, and orthogonality bounds the sum of the 2kth powers of the inner average by $m E_k(X)/|X|^{2k}$. This is the weighted moment argument used by Bourgain and Garaev. [Bourgain–Garaev, *Kloosterman sums in residue rings*, §4.1, equation (5)](https://arxiv.org/pdf/1309.1124)

## 2. A positive density of integers with useful prime factors

Fix an integer conductor exponent $1\le j\le K$. For an integer u write $H_u=p/u$. Select the multipliers satisfying

$$
 0.52\le \theta=\frac{\log H_u}{\log p}\le0.98,
 \qquad
 \left\{\lambda=\frac{j}{2\theta}\right\}\in[2/3,5/6].
$$

Then $\sum_{u\text{ selected}}1/u\ge c_0\log p$ for some absolute $c_0>0$ and all sufficiently large p. To see this, the permitted range of λ before the fractional-part restriction is $[j/1.96,j/1.04]$. For $j=1,2$ it contains respectively $[2/3,5/6]$ and $[1+2/3,1+5/6]$. For $j\ge3$ its length L exceeds 1. Each length-one interval has allowed measure 1/6, so the allowed part has length at least $\lfloor L\rfloor/6\ge L/12$. Since $|d\theta/d\lambda|=j/(2\lambda^2)$ is bounded below by an absolute constant times $1/j$, the allowed θ set has measure bounded below uniformly. The associated u set comprises $O(j+1)$ intervals, all with $u\ge p^{0.02}$. On each interval $\sum 1/u$ differs from its integral by $O(p^{-0.02})$. Integration with $du/u=-(\log p)d\theta$ proves the assertion.

For each selected u take all primes $\ell\in(H_u/2,H_u]$ and form the labels $u\ell$. Every such label lies in $(p/2,p)$ since $u>1$ and p is prime. For large p, $\ell>\sqrt p$ since $H_u\ge p^{0.52}$. Each label therefore has a unique representation. The prime number theorem gives at least $d H_u/\log p$ primes in each of these intervals for an absolute $d>0$, uniformly since $H_u\to\infty$. Their disjoint union A thus contains at least $\gamma p$ labels for an absolute $\gamma>0$.

Suppose up to $\gamma p/8$ labels become unavailable. Discard every group in which more than half of its labels have disappeared. The original sizes of those discarded groups sum to at most twice the total number removed. The surviving labels in the other groups form a set D of size at least $\gamma p/2$. Each retained group still contains a subset X of the primes in its defining interval with $|X|\ge dH_u/(2\log p)$. These bounds hold after arbitrary deletions of the allowed size.

## 3. Exact reciprocal moments within each group

For a retained group write $H=H_u$, $k=\lceil\lambda\rceil$. By construction $1/6\le k-\lambda\le1/3$, $m=H^{2\lambda}$, and $k\le2j$. For large p,

$$
2kH^{2k-1}<m,
$$

because $m/H^{2k-1}\ge H^{1/3}$. A congruence counted by $E_k(X)$ can thus be cleared of its 2k prime denominators. The resulting integer numerator has absolute value at most $2kH^{2k-1}<m$ and is a multiple of m. Hence the two sums of rational reciprocals are equal.

Multiply the rational equality by the product of its *distinct* prime denominators and reduce modulo each such prime. This says the difference of the left and right multiplicities of that prime is zero modulo the prime. Each prime exceeds k, so the multiplicities agree exactly. The second tuple must be a reordering of the first. Consequently $E_k(X)\le k!|X|^k$. The arithmetic behind this argument also appears in the work of Bourgain and Garaev cited above.

The contribution needed in (1) therefore satisfies

$$
 \sqrt m\,E_k(X)/|X|^{2k}
 \le H^{\lambda-k}(2k\log p/d)^k\le p^{-1/20}.\tag{2}
$$

For the last inequality, the logarithm of the first factor is at most $-(0.52/6)\log p$. For sufficiently large p, the logarithm of the second is at most $3k\log\log p\le(6/1000)\log p$. The bounds are uniform in j.

Now let a and c be independently uniform in D. For any two other invertible labels b,d and any unit h, write $A=a^{-1},B=b^{-1},C=c^{-1},D'=d^{-1}$ in the ring. Conditional on the two selected multipliers u,v for a,c, the phase
$e_m(h(A-D')(C-B))$ is a constant times separate weights in their primes times a bilinear reciprocal phase with unit coefficient $h/(uv)$. Combining (1) and (2), and using $k,l\le2j$, gives

$$
 \left|\mathbb E e_m(h(A-D')(C-B))\right|
 \le \exp[-(\log p)/(80j^2)].\tag{3}
$$

The bound persists after averaging over the groups by the triangle inequality. Requiring the two draws to be distinct changes the complex expectation by at most $2/(|D|-1)$. This is $o(\min(1,\log p/j^2))$ uniformly in the stated range.

## 4. Independent swaps and Fourier inversion

Take a uniform permutation with the specified ending r,s. Among its free positions use the first $4M$ positions, with $M=\lfloor\gamma p/64\rfloor$, as M disjoint consecutive blocks of four. After conditioning on each block's end entries, its unordered middle pair, and all positions outside the blocks, the middle-pair orientations are independent fair bits. In a block $(a,b,c,d)$ the difference when its middle entries are exchanged is exactly $(A-D')(C-B)$ in the sum of reciprocal products. Adjacent blocks have fixed outside edges under these changes. For a nontrivial character of conductor $m=p^j$, write it as $e_m(h\,\cdot)$ with h a unit. The modulus of its conditional mean is consequently the product of $M$ factors

$$
 Z=\left|\frac{1+e_m(h(A-D')(C-B))}{2}\right|.
$$

This Z is invariant under swapping the middle two positions. To bound the mean of the product, one may therefore expose a uniform *ordered* permutation. Expose the blocks in order, and within a given block expose b,d first. At that time the used entries plus the two prescribed terminals exclude at most $4M+4\le\gamma p/8$ labels, for large p. The remaining a,c are a uniform ordered distinct pair. Both land in the set D constructed from the remaining labels with conditional probability bounded below by an absolute positive constant. Given that event they are a uniform distinct pair in D, and (3) bounds their character expectation as above. On its complement the real part is at most one. Writing $\eta_j=\min(1,\log p/j^2)$ yields $\mathbb E\Re e_m(h(A-D')(C-B))\le1-c_1\eta_j$ with absolute $c_1>0$.

Since $Z^2=(1+\Re e_m(h(A-D')(C-B)))/2$, Cauchy–Schwarz gives a conditional expectation for Z of at most $1-c_2\eta_j$. Iterating from the last block backwards gives $|\mathbb E e_m(h S)|\le \exp(-c_3 p\eta_j)$. Every nontrivial character modulo $p^K$ has such a conductor, with $j\le K$. Fourier inversion of the distribution and the triangle inequality over the $p^K-1$ nontrivial characters give the theorem.

## Numerical checks and scope

The accompanying Python program compares an exact subset recurrence with exhaustive cyclic sums, recovers published terms of Sun's sequence, and checks a higher-power histogram. These computations check examples and conventions. The asymptotic estimate follows from the argument above. The theorem has a written proof, and no Lean verification is claimed for it.

The November 2026 literature search by the sequence identifier, the cyclic reciprocal-product statistic, prime powers and prescribed endpoints found Sun's original entry and work on related Kloosterman sums. It located no earlier source proving this distribution theorem. This is a limited priority search, and the method above explicitly credits its analytic precedent.
