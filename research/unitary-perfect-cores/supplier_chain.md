# A large Mersenne prime requires four simple odd primes off its supplier path

Let $n=2^a c\prod_{p\in S}p$ be unitary perfect with $a\ge5$. A supplier path is a sequence of increasing simple odd primes $x_0,\ldots,x_d$ with $x_i\mid x_{i+1}+1$. If $x_0=2^k-1$ is Mersenne and at most three members of $S$ lie outside the path, then $k\le3$. The conclusion allows any number of edges and any powerful odd core.

For each edge $x_{i+1}\ge2x_i-1$. The product of unitary-divisor ratios along a path starting at $x$ is therefore at most $(x+1)/(x-1)$ by the telescope in [the core sieve](README.md). Bound all off-path factors and core factors using the product of $(1+q^{-2})$ over all odd primes, times the corrections $R(q)=q(q+1)/(q^2+1)$ at the off-path simple primes. For three such primes the corrections are at most those at 3, 5, 7. For two, use 3 and 5. The product over all odd primes is at most
$$ D_{201}=\frac{801}{799}\prod_{3\le q<201,\ q\ \mathrm{prime}}(1+q^{-2}), $$
using [the odd-integer telescope](four_primes.md). Including primes of the path in this baseline only enlarges the estimate.

If $k>3$, either the Mersenne prime is 31 or it is at least 127, since composite $k$ gives composite $2^k-1$. For $x_0\ge127$ the path contributes at most $128/126$, and the binary factor at most $33/32$. The resulting upper bound is below 1.979. For $x_0=31$ and at most two off-path simple primes the corresponding bound is below 1.856, using $32/30$ for the path. Both contradict perfection.

It remains to take $x_0=31$ with three off-path simple primes. If the path is a singleton, $a\ge7$ by counting twos in the four simple shifts. The upper bound using $32/31$ is below 1.965. With any edge, $a\ge8$. The first supplier is 61 or is at least 123: its shift is an even multiple of 31. In the latter case use $32/31$ for the first prime and $124/122$ for the rest. This yields an upper bound below 1.990. If the first supplier is 61, the next is at least 487, since 121, 243 and 365 are all composite. Use $(32/31)(62/61)(488/486)$ even if the path ends at 61. This gives a bound below 1.998. Exact rational checks for all five cases are in [supplier_chain.py](supplier_chain.py).

**Consequences for the assignment.** The assigned branch requires a simple supplier for the Mersenne prime. With at most five simple primes, the two-vertex path consisting of that prime and its supplier leaves at most three others. Thus $k\le3$ throughout this case, independently of $c$. More generally every simple supplier path beginning at a Mersenne prime of exponent $k\ge5$ must leave at least four members of $S$ off the path. If $|S|=6$, the path can have at most one edge. Above the core divisor sum, the proven seed-path theorem then forces this immediate supplier to divide $2^a+1$.

**A bound for five simple primes without a path assumption.** For $|S|=5$, if its largest prime is greater than 508, the other four are $3,5,7,13$. To see this, remove the correction $R(p)$ of the largest from the five cases in [the four-prime support proof](four_support.md). If the first four differ from those stated, the remaining upper bound is at most $M=92935011824/46558835323$. The argument for $a\ge8$ still holds once 3, 5, 7 are present: $a$ is even and the five shifts supply at least eight twos. Thus $2\le M R(p)\le M(1+1/p)$, giving $p\le M/(2-M)=46467505912/91329411<509$. The assertion follows for integer primes $p>508$.

## A constraint with arbitrarily many simple primes

Let $s=|S|\ge5$, list its members in increasing order, and write $T$ for the primes after the first four. If the first four differ from $3,5,7,13$, exactly the same five cases give
$$ 2\le M\prod_{p\in T}R(p),\qquad M=92935011824/46558835323. $$
In particular $\sum_{p\in T}1/p\ge1-M/2$. Indeed, if the sum is below one, the product is at most the reciprocal of one minus the sum, by the geometric series. If the sum is at least one the conclusion holds immediately. As a consequence the fifth prime is at most $2(s-4)/(2-M)<510(s-4)$, independently of the odd powerful core.

When the first four *are* $3,5,7,13$, the unitary balance instead gives
$$ (1+2^{-a})(C/c)\prod_{p\in T}(1+1/p)=65/64. $$
The product on the left without the binary and core factors is at least $1+\sum_{p\in T}1/p$, whereas the binary factor is strictly greater than one. Thus $\sum_{p\in T}1/p<1/64$ and every further simple prime is at least 67.

## Six simple primes give an explicit fixed-core bound

Suppose $|S|=6$ and $p=2^k-1$ has a simple supplier $r$. Then
$$p\le\max(1024,256C),\qquad C=\sigma^*(c).$$
For the proof assume $p\ge1024$. Remove the two large simple corrections $R(p),R(r)$ in the four-support argument, keeping the full odd-square baseline. If the four other simple primes are not $3,5,7,13$, the same five cases bound what remains by $M$. In the case involving an extra 19, neither 13 nor 17 can be one of the two removed primes. When 3, 5 and 7 are present, the shifts from the six simple primes guarantee $a\ge8$ as required. Thus
$$ 2\le M(1+1/p)(1+1/r)\le M(1025/1024)^2<2, $$
a contradiction. The four other primes must therefore be $3,5,7,13$.

Substitute them in the unitary balance:
$$ 0<65c-64C=64C\big[(1+2^{-a})(1+1/p)(1+1/r)-1\big]. $$
The left side is a positive integer. On the right, the five simple shifts other than $p+1$ and the $k$ twos from $p+1$ give $a+1\ge k+5$. Hence $2^{-a}<1/p$, and $r>p$. The bracket is less than $(1+1/p)^3-1<4/p$ for $p\ge4$. It follows that $1<256C/p$. This is an explicit fixed-core bound in the six-simple-prime case of [the assigned problem](https://lefttosolve.com/p/Erdos1052.erdos_1052.R2.H2.R1.H3.R3.H2.R3.H1).
