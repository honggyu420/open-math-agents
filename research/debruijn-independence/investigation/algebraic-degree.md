# Algebraic degree forced by saturation

Let $n\ge4$ be even and write $N$ for the number of binary rotation necklaces of length $n+1$. If a simple-graph extremizer attains the necklace bound, every cut labeling $c$ representing it in the [matching construction](necklace-matchings.md) has Boolean algebraic degree at least

$$
\left\lceil\frac{n}{1+v_2(N/2+2)}\right\rceil.
$$

For an extremizer with loops retained the corresponding bound has $N/2$ in place of $N/2+2$. Here $v_2(w)$ denotes the exponent of 2 in a nonzero integer $w$. Degree means the degree of the unique multilinear polynomial over $\mathbb F_2$ representing $c$ on the Boolean cube.

Indeed let $G(x)=1+c(x_1\ldots x_{n-1})+c(x_2\ldots x_n)$. Its degree does not exceed that of $c$ when $c$ is nonconstant. In the loop-retained problem $G$ is the indicator of the perfect matching, and so has weight $N/2$. In the simple convention $G$ differs from the four-deletion matching indicator at exactly the four outgoing edges of the two constant contexts. Neither constant word belongs to the matching. The other two edges $0^{n-1}1$ and $1^{n-1}0$ also miss the matching, since each has a completion with two adjacent minority symbols, a necklace omitted by the matching construction. The weight of $G$ is therefore $(N-4)/2+4=N/2+2$. In either case these weights are strictly between zero and $2^n$, excluding constant $c$.

For completeness, a Boolean polynomial on $n$ variables of degree $d\ge1$ has weight divisible by $2^{\lceil n/d\rceil-1}$. Remove its constant term if needed; the weights of complementary functions sum to $2^n$. For a polynomial equal to the XOR of monomials $M_1,\ldots,M_s$, the identity $1-2G=\prod_j(1-2M_j)$ holds pointwise over the ordinary integers. In the expansion for the total weight of $G$, a product of $j\ge1$ monomials using $t$ different variables contributes a signed multiple of $2^{j-1+n-t}$. Since $t\le\min(n,jd)$, one has $j+n-t\ge \lceil n/d\rceil$. This proves the divisibility and hence the degree bound.

In particular, if $m=n+1$ is a prime congruent to 1 modulo 4, the necklace formula gives $N/2+2=(2^n+3n+2)/m$. The numerator is 2 modulo 4. Thus every simple-graph cut labeling attaining the bound must have degree at least $n/2$ at all such orders. There are infinitely many primes congruent to 1 modulo 4. Similarly, for primes $m\equiv3\pmod4$ the loop-retained weight $N/2=(2^n+n)/m$ is 2 modulo 4, giving degree at least $n/2$ for that convention.
