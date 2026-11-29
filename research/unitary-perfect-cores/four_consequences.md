# Consequences of the four-prime support

Let the four odd primes of exponent one be 3, 5, 7 and 13, as proved in [the support calculation](four_support.md). Write the remaining odd part as a powerful integer $c$ and $C=\sigma^*(c)$. The four simple factors have unitary-divisor ratio $128/65$, so

$$ (1+2^{-a}) C/c = 65/64. $$

The four shifts contribute seven powers of two and use the entire supply of 3 and 7. In particular $a$ is even. At $a=6$ they use the entire supply of twos as well. This forces $c=1$ and gives $n=87360$.

## A square repeated part

Assume every exponent in $c$ is even. Every odd prime factor of $2^a+1$ or of any $q^e+1$ from the core is 1 modulo 4, since each is a divisor of a square plus one coprime to its base. The odd factors of the four simple shifts are 3 and 7, both outside $c$. Every prime divisor of $c$ must divide the left-hand side of the unitary balance. It follows that every such prime is 1 modulo 4 and at least 17.

For $a\ge8$ bound $C/c$ using $1+q^{-2}$ at these primes below 403, then include every odd integer from 403 upwards. The telescoping estimate $F(j)=(4j-3)/(4j-5)$ from [the Mersenne bound](four_primes.md) gives the following strict contradiction:

$$ (1+2^{-a}) C/c
\le \frac{257}{256} F(403)
\prod_{17\le q<403,\ q\equiv1\ (4),\ q\ \mathrm{prime}}
(1+q^{-2}) < 65/64. $$

The companion script [four_even_core.py](four_even_core.py) checks the finite inequality using integers. Thus 87,360 is the only unitary perfect number with four simple odd primes and all remaining odd exponents even. For small $a$ one may use Wall's account of the prior classification of all new unitary perfect numbers with $a\le10$. [Wall (1988), p. 312](https://www.fq.math.ca/Scanned/26-4/wall.pdf).

## The binary exponent is divisible by four in any new example

If $a\equiv2\pmod4$, the binary factor consumes the sole 5. In bounding $C/c$ replace the exponent of each prime by the smallest possible integer at least two for which the shifted power avoids 3, 5 and 7. All but at most one core component must also avoid 13. The prime with an exceptional shift divisible by 13 can increase this product by at most the largest single ratio between the two envelopes. A prime beyond the cutoff $B$ increases it by at most $1+B^{-2}$.

Apply this calculation first with the exact component $31^2$ disallowed. For $a\ge22$ the result falls below the required $65/(64(1+2^{-a}))$, forcing $31^2$. Its shift supplies 13. Now remove each of $29^2$ and $41^2$ in turn by raising its minimum exponent. Each removal also lowers the bound too far. The shift $41^2+1=2\cdot29^2$ therefore supplies the entire 29-adic valuation. Requiring all the other shifts to avoid 29 brings the final upper bound on $C/c$ below $1.015623733$. Even after multiplying by $1+2^{-22}$ this is less than $65/64$.

The proof uses only integer upper rounding. The program [four_simple.py](four_simple.py) gives all cutoffs, the numerical certificates, and the tail estimate. At $a=10$ the binary factor is divisible by 25. At $a=14$ the 2-adic valuation permits at most eight repeated odd primes, so use the eight largest allowed factors. At $a=18$ the binary factor consumes both 5 and 13. The program checks the latter two strict bounds.

Combining these results, any further unitary perfect number with four simple odd primes has $4\mid a$, has precisely the simple primes $3,5,7,13$, and has at least one odd exponent of size three or more in its repeated part. The case with those three properties remains open here.

## The first compulsory repeated factors

In the unresolved class the exponent $a$ is a multiple of four at least 24. The exact power of 11 dividing the odd part is $11^2$, so its shift forces 61 into the core. In addition, at least one of $17^2$ and $19^2$ is an exact component, forcing 29 or 181 respectively.

Here is an elementary bound for $11^2$. If $11^2$ is absent, either 11 is absent or its exponent is at least four: exponent three would use the unavailable 3. At most one other shift may use 5. Outside that exception, every prime congruent to 2 or 3 modulo 5 has exponent at least three. Multiplying those upper bounds through 2001, with one exceptional factor at most $1+1/17^2$ and the usual tail bound, gives $C/c<1.01166$. At $a=8$ the required lower bound is already $260/257$. A second product with both candidate squares removed gives $C/c<1.015244$ when $17^2$ and $19^2$ are absent, below the required value for $a$ at least 12. [Exact inequalities](four_mod4.py).

The finite cases 8, 12, 16 and 20 can also be checked starting from the known factors of the binary seed. Each additional repeated prime consumes at least one unit of the remaining binary valuation. With $b$ units left and ratio $r>1$ still needed, the smallest unused component is at most $br/(r-1)$. Otherwise the product of the at most $b$ remaining factors is less than $r$, using the geometric series in their reciprocal sum. The verifier exhausts all four inputs and explicitly reports any unresolved leaves. [Fixed-exponent verifier](four_small_a.py).
