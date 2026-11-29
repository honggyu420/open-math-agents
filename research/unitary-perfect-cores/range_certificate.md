# Certificates for exact odd powerful cores through one million

**Theorem.** Let $n$ be unitary perfect, and let $c$ be the product of the full powers of its odd prime divisors that occur at exponent at least two. If at least two different primes divide $c$, then $c>1{,}000{,}000$.

An odd candidate with at least two odd prime divisors is impossible by parity: its unitary divisor sum is divisible by four, whereas twice the candidate is divisible by two exactly once. The certificates below cover even candidates, with no upper bound on $n$, its binary exponent $a$, or its remaining prime factors. The bound in the theorem is solely on $c$.

1. Run [certify_cores.py](certify_cores.py) to obtain [results.txt](results.txt). Trial division enumerates all 548 qualifying cores. It checks the 8,220 fixed pairs with $1\le a\le15$ by forced closure, and rules out all completions for 530 cores by the path estimates in [the overview](README.md). Each surviving line records exactly which residue classes were inconclusive.
2. Run [refine_cores.py](refine_cores.py) to obtain [refined_results.txt](refined_results.txt). It checks all 18 surviving cores at $16\le a<36$, then enumerates the possible *entire odd part* of the shift of the smallest unprocessed prime. If that prime is $p$, then $p+1=2^j d$ with $d$ dividing the product of the unused capacities. Every actual minimum is retained. The arithmetic and the upper bounds on paths beyond the enumeration horizon are detailed in [the independent 3025 certificate](proof_3025.md). This step excludes ten more cores.
3. Run [close_frontier.py](close_frontier.py) to obtain [frontier_final.txt](frontier_final.txt). The table of cutoffs in the script gives a checkable witness for each further exclusion. For every core, its fixed-exponent checks close the entire interval below the largest lower bound used in its witnesses. Its final congruence check verifies coverage of every previously unresolved residue in the least common multiple of the relevant periods.

The core $75625=5^4\cdot11^2$ has its own [proof](proof_75625.md) and [verifier](certify_75625.py). It handles the possible simple prime congruent to 2 modulo 3 separately, then checks the three exponent classes by exact rational bounds.

The last core is $264627=3^7\cdot11^2$. Its [proof](proof_264627.md) and [standalone checker](certify_264627.py) cover all exponents. In the last case $2^{14}\mid a$, a Fermat number dividing the binary seed supplies a distinguished terminal prime congruent to 2 modulo 3. Reserving its forced factor of 3 allows the remaining paths to be bounded. The exact computation closes this case in 90,615 search states.

For an even exponent $a$, the seed $2^a+1$ is 2 modulo 3. It has a prime divisor of that class. If none of the core primes of that class can divide the seed and 3 is outside the core, this prime is simple. Its shift consumes the unique 3. Consequently any simple prime of that class must be that seed prime. It cannot occur in another shift. The exact order test decides whether $p$ can divide the seed for $a\equiv r\pmod L$. For a prime $p$, let $h$ be the order of 2 modulo $p$. The condition is that $h$ be even and $h/2\equiv r\pmod{\gcd(h,L)}$. The code removes excess factors from $p-1$ at primes dividing $2L$. The remaining number is $h$ times an odd factor coprime to $L$, which gives the same congruence. If a forced simple prime 2 modulo 3 already comes from any nonbinary shift, it cannot also come from the seed.

When the computed upper bound after a cutoff $b$ is already below two, no completion can have its smallest additional prime greater than $b$. The accelerated search therefore retains every eligible root through $b$, including $b$ itself. All inequalities use exact rational arithmetic. Candidate filters reject only explicit witnesses of compositeness. Fixed-exponent prime factorizations in [finite_exponents.py](finite_exponents.py) use trial division at small values and Lucas certificates with complete recursively verified factorizations of $p-1$ otherwise. An inconclusive check is reported as unresolved throughout.

To compare all three stages with the recorded results, run these commands in this directory with standard Python assertions enabled. Empty diffs mean that every recorded result was reproduced.

```sh
python3 certify_cores.py | diff results.txt -
python3 refine_cores.py | diff refined_results.txt -
python3 close_frontier.py | diff frontier_final.txt -
```
