# The binary source and residues modulo three

Let an even unitary perfect number be written as
$N=2^a c\prod_{p\in S}p$, where $c$ is odd and powerful, the simple odd primes form $S$, and $\gcd(c,\prod S)=1$.
Write $C=\prod_{q^e\parallel c}(q^e+1)$. Then
$(2^a+1) C\prod_{p\in S}(p+1)=2N$.

**All-exponent obstruction.** Assume $3\nmid c$. Suppose no prime factor of $c$ congruent to $2\pmod3$ divides the binary source $2^a+1$. If an odd simple prime $x\equiv2\pmod3$ has a source other than the binary source, the balance is impossible.

Indeed, $3\mid x+1$ forces $3\in S$. The 3 on the right is simple, so $3\nmid 2^a+1$ and $x$ is the only member of $S$ that is 2 modulo 3. Because the occurrence of $x$ on the right is also simple and it has a nonbinary source on the left, $x\nmid 2^a+1$. Every prime dividing $2^a+1$ divides $N$. These primes are odd, none equals 3, none is a core prime congruent to 2 modulo 3, and none equals the only remaining possible simple prime $x\equiv2\pmod3$. All are therefore 1 modulo 3. Their product with multiplicities gives $2^a+1\equiv1\pmod3$, which is impossible for any $a$.

**Infinite family.** If every prime dividing $c$ is 1 modulo 3 and some $q^e\parallel c$ has $e$ odd and $v_2(q+1)$ even, no completion exists for any $a$. To see this, $v_2(q^e+1)=v_2(q+1)$: the quotient $(q^e+1)/(q+1)$ is an alternating sum of an odd number of odd terms. Since $q\equiv1\pmod3$, the odd part of $q^e+1$ is 2 modulo 3 and has an odd prime divisor $x\equiv2\pmod3$. This prime is outside $c$, and is forced into $S$ by $q^e+1$. The preceding obstruction applies. In particular for any fixed prime $r\equiv1\pmod3$, $r\ne19$, every core $19^{2j+1}r^2$, $j\ge1$, is excluded. An additional prime of $c$ could also be 2 modulo 3 provided it has odd multiplicative order for 2, which keeps it out of the binary source; that broader case also requires the obstructing forced prime to be outside $c$.

The same argument excludes infinitely many square cores. If every core prime is 1 modulo 3 and an exact core component is $q^{4j+2}$ with $q\equiv 2$ or $3\pmod5$, then $5\mid q^{4j+2}+1$. Here 5 is outside the core and is necessarily a simple prime with a nonbinary source. For example, $13^{4j+2}$ is excluded for every $j\ge0$. An arbitrary coprime powerful number built from primes 1 modulo 3 can be adjoined to each of these cores.

**Abundancy bound for odd $a$.** Suppose instead that all core primes exceed 3. Write $B=\sum_{q^e\parallel c} (e/(q-1)+q^{-e})$. Organize simple primes into increasing supplier paths as in [Graham, pp. 318–321](https://www.fq.math.ca/Scanned/27-4/graham.pdf). A simple prime can terminate at the binary source or a core shift. Every simple prime is covered by a path starting at a Mersenne prime or at a simple prime $s$ with a core prime $q\mid s+1$. This follows by walking down a non-Mersenne prime's shifted odd factors until a core prime is found or a Mersenne prime is reached. Overlaps are harmless for an upper bound. Each extra starting point can be charged to one such $q$, at most $e$ times in total. Since $s\ge2q-1$, the telescoping upper bound for its path is $(s+1)/(s-1)\le q/(q-1)$. The extra paths together with $C/c$ contribute at most $\exp(B)$.

For odd $a$, the binary source consumes the simple 3, so this Mersenne path contributes only $4/3$. For the other Mersenne starts with exponents 3, 5, 7, use $4/3,16/15,64/63$ respectively. The remaining exponents are odd and at least 11, and their contribution is at most $768/767$: use $\prod_i(1-t_i)\ge1-\sum_i t_i$ with $t_i=2^{-10-2i}$. In consequence the full abundance is bounded by
$$
 (1+2^{-a})\frac43\frac43\frac{16}{15}\frac{64}{63}\frac{768}{767}\exp(B).
$$
For $a\ge5$ and $B\le1/200$, this is below 2. Indeed $\exp(B)\le 200/199$ and the resulting rational upper bound is $57671680/28847637<2$. This excludes arbitrarily large repeated prime powers of bounded total multiplicity and arbitrary sufficiently large minimum core prime. It does not bound the support for unrestricted cores.

If $4\mid a$ and every core prime is 1 modulo 3, the binary source has a simple prime divisor $r\equiv2\pmod3$. Since $2^a=-1\pmod r$ with $4\mid a$, $r\equiv1\pmod8$, so $r\equiv17\pmod{24}$. The value $r=17$ would force $9\mid N$, hence $r\ge41$. The 3-path terminates at $r$, giving one additional factor at most $42/41$. For $a\ge8$, $B\le1/200$ gives $336855040/168964731<2$. No full claim for $a\equiv2\pmod4$ is needed for the all-exponent obstruction above.
