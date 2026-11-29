# A sharp Mersenne exponent bound for four simple odd primes

Let $n=2^a c\prod_{q\in S}q$ be unitary perfect, where $a\ge5$, $c$ is
odd and powerful, and $S$ consists of exactly four distinct odd primes
coprime to $c$. If $p=2^k-1$ belongs to $S$, then $k\le3$.
Equality occurs for $87360=2^6\cdot3\cdot5\cdot7\cdot13$.

Write $R(q)=q(q+1)/(q^2+1)$. The unitary-divisor ratio at any odd
prime power of exponent at least two is at most $1+1/q^2$.
At a simple prime the ratio is exactly $(1+1/q^2)R(q)$. Consequently

$$
2\le(1+2^{-a})\prod_{q\ {\rm odd\ prime}}(1+q^{-2})
                  \prod_{q\in S}R(q).
$$

The product may equivalently be taken over the finite odd-prime support
and bounded by the same expressions below. The function $R$ decreases
for $q\ge3$. For $3\le x\le y$, the numerator of $R(x)-R(y)$ after
cross multiplication is $(y-x)(xy-x-y-1)\ge0$.

For odd $j\ge11$, set $F(j)=(4j-3)/(4j-5)$. Then

$$
\frac{F(j)}{F(j+2)}
 =1+\frac{16}{16j^2-25}>1+\frac1{j^2}.
$$

The product over any finite set of odd primes at least 11 is therefore
at most $F(11)=41/39$, by filling the missing odd integers and
telescoping. The only smaller odd primes are 3, 5, 7.

If $p\ge31$ is Mersenne then $k\ge5$, and the numerator of the
unitary divisor sum has at least $k+3\ge8$ twos from its four simple
factors alone. Unitary perfection gives $a+1\ge8$. Bounding the four
corrections at 3, 5, 7 and 31 gives

$$
2\le\frac{129}{128}\frac43\frac65\frac87\frac{41}{39}
     \frac{31\cdot32}{31^2+1}
 =\frac{437224}{218855}<2.
$$

Thus $p<31$. Since $2^4-1=15$ is composite, $k\le3$.

## A bound for every simple prime

For any $a\ge5$, the same argument with threshold 17 and with the
additional factors for 11 and 13 bounds the largest element of $S$.
If it were at least 83, then

$$
2\le\frac{33}{32}\frac43\frac65\frac87
    \frac{122}{121}\frac{170}{169}\frac{65}{63}
    \frac{83\cdot84}{83^2+1}
 =\frac{1377136}{689689}<2.
$$

Every simple prime is therefore at most 79. For fixed $c$, there are
only finitely many such $S$. For each $S$, the 2-adic valuation of
the unitary divisor sum gives
$a+1=v_2(\sigma^*(c))+\sum_{q\in S}v_2(q+1)$.
In particular, $a\le v_2(\sigma^*(c))+23$, since $2^7>80$.
