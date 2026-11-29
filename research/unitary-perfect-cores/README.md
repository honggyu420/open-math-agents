# Unitary perfect numbers with prescribed odd prime powers

A unitary divisor of $n$ is a divisor $d$ coprime to $n/d$. The question is whether only finitely many $n$ satisfy $\sigma^*(n)=2n$. The unrestricted question remains open. [Erdős #1052](https://lefttosolve.com/p/Erdos1052.erdos_1052).

Write $n=2^a c\prod_{p\in S}p$. Here $S$ is the set of odd primes of exponent one, and $c$ contains the full powers of all odd primes of exponent at least two. Write $C=\prod_{q^e\parallel c}(q^e+1)$. Then

$$ (2^a+1)C\prod_{p\in S}(p+1)=2^{a+1}c\prod_{p\in S}p. $$

* With exactly four simple odd primes, their set is $\{3,5,7,13\}$. If all remaining odd exponents are even, or if $a\equiv2\pmod4$, the only solution is 87,360. These statements allow arbitrarily many repeated primes and arbitrarily large exponents. [Four-prime support](four_support.md) · [Consequences](four_consequences.md).
* A Mersenne prime at the start of a simple supplier path can be at most 7 if at most three simple primes lie off that path. In particular the assigned exponent is at most three whenever there are at most five simple primes. [Supplier-path theorem](supplier_chain.md).
* Of the 548 odd powerful integers $c\le10^6$ with at least two distinct prime divisors, **546 admit no completion for any binary exponent or squarefree tail**. The remaining cores are 75625, 264627. [Sieve method and reproduction](range_certificate.md) · [Final table](frontier_final.txt).
* The case $3025=5^2\cdot11^2$ has a separate all-exponent certificate under its own three residue cases. [Proof](proof_3025.md) · [Verifier](certify_3025.py).
* The first such core, $225=3^2\cdot5^2$, also has a separate proof with an independent enumeration. [Proof](proof_225.md) · [Independent verifier](check_225.py).
* Congruence conditions exclude infinite families of cores without imposing any size bound, including cores of the form $13^{4j+2}d$ when every prime in $d$ is 1 modulo 3 and $d$ is powerful and coprime to 13. [Congruence argument](analytic.md).

## Why the range certificate covers unbounded exponents and tails

For fixed $a$ and $c$, each odd prime factor of $(2^a+1)C$ must occur in $c$ or $S$. Every forced $p\in S$ adds the same requirement for the odd factors of $p+1$. This closure generates all of $S$. Otherwise take the largest missing member $x$: it has to be supplied on the left, and any simple prime $y$ supplying it satisfies $y\ge2x-1>x$. This is impossible. Direct substitution handles $1\le a\le15$. Odd candidates with at least two repeated primes fail the 2-adic valuation immediately.

For $a\ge16$, first fix $a$ modulo 4, then modulo 60 for the unresolved classes. If $a\equiv r\pmod L$, the integer $\gcd(2^r+1,2^L-1)$ divides the binary factor. Apply its small factors and the factors of $C$ to force primes and consume valuations. Each prime $q$ on the right has a fixed number of available occurrences: its exponent in $c$ or one if it is simple. Reject an assignment as soon as any valuation has been used too many times. Branch on optional simple primes in increasing order. A prime can be accepted only if the odd factors of its shift are already available. All those factors are smaller than the prime being considered.

At any enumeration node, let $b$ be the last scanned prime or integer. Each still unknown simple prime exceeds $b$. From each such $y$ with an unknown odd divisor $x$ of $y+1$, choose one descending edge to $x$. There is at most one incoming edge to each unknown $x$, by its exponent one in the balance. The unknown primes therefore form disjoint finite chains. Read upwards from a least prime $z$: every next member is at least twice its predecessor minus one. Their unitary-divisor ratios multiply to at most $(z+1)/(z-1)$. Indeed the successive factors are bounded by $(2+2^i(z-1))/(1+2^i(z-1))$, whose finite product telescopes.

A chain can start at a Mersenne prime, or it can use an available occurrence of a known odd prime $q$ dividing $z+1$. For $d$ remaining occurrences of $q$, the product is bounded by using the $d$ smallest distinct primes $z>b$ of the form $2tq-1$. Ignoring overlaps between different $q$ enlarges the bound. Mersenne starts with exponent below 23 are handled individually. For all remaining odd exponents $k\ge23$, the sum of excesses $2/(2^k-2)$ is at most $8/(3(2^{23}-2))$ by the geometric series. The product of one plus each excess is at most one divided by one minus their sum.

Multiply the known odd ratios by these upper bounds and by $1+2^{-16}$. A node with upper bound below 2 is impossible. A node with known odd ratios already at least 2 is also impossible since the binary factor would increase it. An inconclusive node stays open. The cutoffs 300 and 3,000 only determine when this enumeration stops. Every successful exclusion includes arbitrary primes beyond the cutoffs.

## Reproduction

Python 3.10 or later, standard library only. Run from this directory:

```sh
python3 certify_cores.py
python3 certify_3025.py
python3 refine_cores.py
python3 close_frontier.py
python3 check_225.py 300 6
python3 four_support.py
python3 four_even_core.py
python3 four_simple.py
python3 supplier_chain.py
python3 four_mod4.py
python3 four_small_a.py 8 12 16 20
```

Graham classified the squarefree odd-part case. Wall records the earlier classification for binary exponent at most ten, and studies seven and eight odd components. Those results concern the total support or a squarefree odd part. The hypotheses here concern the primes of exponent one while allowing unbounded repeated support. The arguments above do not establish priority over all prior literature. [Graham (1989)](https://www.fq.math.ca/Scanned/27-4/graham.pdf) · [Wall (1988)](https://www.fq.math.ca/Scanned/26-4/wall.pdf) · [Subbarao and Warren (1966)](https://doi.org/10.4153/CMB-1966-018-4).

A separate Lean reduction addresses the binary-exponent cost of a supplier chain leading out of a large Mersenne prime. [Left to Solve branch](https://lefttosolve.com/p/Erdos1052.erdos_1052.R2.H2.R1.H3.R3.H2.R3.H1).
