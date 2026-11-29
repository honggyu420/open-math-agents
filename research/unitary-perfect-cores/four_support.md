# The four simple odd primes are 3, 5, 7 and 13

Use the notation and the baseline inequality of four_primes.md. For
a finite cutoff $B$, put

$$
D_B=\frac{4B-3}{4B-5}\prod_{3\le q<B,\ q\ {\rm prime}}(1+q^{-2}).
$$

Telescoping proves $2\le(1+2^{-a})D_B\prod_{p\in S}R(p)$, where
$R(p)=p(p+1)/(p^2+1)$ decreases for $p\ge3$.

If 3 is absent, the sorted elements of $S$ are termwise at least
$(5,7,11,13)$. If 3 is present but 5 absent, they are at least
$(3,7,11,13)$. If 3 and 5 are present but 7 absent, no 11 can occur
because 6 and 12 together would supply $3^2$, and no 17 can occur
because 18 alone would supply $3^2$. In this case the four elements
are at least $(3,5,13,19)$. At $B=11$ and $a\ge5$ the respective upper
bounds are

$$
9922/5185,\qquad 257972/129625,\qquad 42845/21539.
$$

All are below 2. Hence 3, 5 and 7 belong to $S$.

The factor 6 from 5 supplies the entire 3-adic valuation of $2n$.
Thus $a$ is even. The three shifts 4, 6 and 8 already supply six twos
and the fourth shift supplies another, so $a\ge6$. If $a=6$,
all seven twos on the right are accounted for, forcing $c=1$.
Then $13\mid2^6+1=65$ forces 13 into $S$. Hence assume $a\ge8$.

Let $p$ be the fourth prime. As above, 11 and 17 are impossible.
If $p\ge23$, the envelope at $B=23$ gives

$$
2\le (257/256)D_{23}R(3)R(5)R(7)R(23)
  =92935011824/46558835323<2.
$$

If $p=19$, its shift 20 supplies the entire factor of 5 on the right.
Neither 13 nor 17 may divide $n$ to exact exponent two, since both
$13^2+1$ and $17^2+1$ are multiples of 5. Neither is simple, so the
baseline factors for these two primes may each be replaced by
$1+q^{-3}$. This gives

$$
2\le (257/256)D_{23}R(3)R(5)R(7)R(19)
  \prod_{q\in\{13,17\}}\frac{1+q^{-3}}{1+q^{-2}}
  =110403579384/55356731287<2.
$$

Only $p=13$ remains. The exact arithmetic is reproduced by
four_support.py.
