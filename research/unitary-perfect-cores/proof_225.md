# No unitary perfect number has exact odd powerful part 225

Suppose the odd part is $225s$, where $s$ is squarefree and coprime to 15.
Write $S$ for the primes in $s$ and $a$ for the exponent of 2.
The core contributes $(9+1)(25+1)=260$ to the unitary divisor sum.
Consequently 13 belongs to $S$, and then 7 belongs to $S$ because 7 divides
14. The four factors 10, 26, 14 and 8 supply six twos. An odd candidate
would give only one two in $2n$. An even candidate has $a≥5$.
At $a=5$, the binary factor 33 forces 11 into $S$, which supplies two
more twos from 12. Thus $a≥6$.

Fix $B=300$. To enumerate the possible part of $S$ at most $B$,
start with the mandatory 7 and 13 and with two spare factors of 3 and
one of 5 on the right-hand side of the unitary-perfect balance.
Process each remaining prime through $B$ in increasing order.
One may omit a prime $p$. To include it one must consume from the spare
multiplicities the odd prime factors of $p+1$ and create one spare $p$.
All odd factors of $p+1$ are smaller than $p$. This enumeration
therefore contains the small support of any solution. Ignoring the
further demands of the binary factor enlarges the enumeration.

For each remaining prime $p>B$, choose an odd prime divisor $q>B$ of $p+1$
in $S$ if possible, and draw an edge from $p$ to $q$. Every chosen edge
decreases. Every vertex has at most one incoming edge since each odd
prime above $B$ has multiplicity one in $2n$. The graph is a
disjoint union of finite chains. If the smallest prime in a chain is
$r$, the primes along it, read upwards, grow at least as fast as
$1+2^i(r-1)$. Hence its factors $(p+1)/p$ have product at most
$(r+1)/(r-1)$, by telescoping.

A chain whose least prime is Mersenne starts at $r=2^k-1>B$.
Here $k≥9$. Even after admitting every exponent $k≥9$,
the sum of the excesses $2/(2^k-2)$ is at most $4/510$, by a
geometric series. The product of the corresponding upper bounds is
at most $1/(1-4/510)$, since the product of one plus each nonnegative
excess is bounded above by the geometric series on their sum.

Every other chain can be charged to a spare occurrence of one small
odd prime $q$ dividing $r+1$. If $q$ has $t$ spare occurrences, these can
fund at most $t$ chains. Their distinct least primes each exceed
$B$ and are congruent to $-1$ modulo $q$. The product of their bounds
is at most the product of $(r+1)/(r-1)$ for the first $t$ such primes,
because that ratio decreases as $r$ increases.

For each small support, multiply the known unitary-divisor ratio by
these chain bounds and the binary upper bound $65/64$. The companion
script enumerates all 1,302 possible small supports using exact
rational arithmetic. Its largest upper bound is
$10687086592/5344062075<2$, attained on the small support
$\{7,11,13,19,23,31,37,43,61,73,127\}$. This contradicts unitary
perfection in every case.

Run `python3 check_225.py 300 6` to reproduce the finite calculation.
