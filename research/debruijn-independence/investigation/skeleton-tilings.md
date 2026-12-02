# The prime skeleton on circular tilings of weight two and three

At prime circumference $m$, the [endpoint-bit criterion](skeleton-endpoint-bits.md) uses exactly one independent binary variable for each *linear composition of $m-2$ into twos and threes*. This gives the exponential base of the residual problem. It also isolates the compatibility needed between different mark counts.

## Bijections and size

In a pure mask tile each odd gap $3+2z$ by a three followed by $z$ twos. Conversely, the three-tile starts in a circular tiling are the marks. At odd circumference there is at least one three. In an almost-pure mask write its uniquely rooted even gap as $2+2z_0$ and its other gaps as $3+2z_i$. The corresponding linear composition begins with $z_0$ twos, then a three and $z_1$ twos, and continues through the final gap. Its weight is $m-2$. This description is uniquely invertible, also when $z_0=0$.

Let $T_0=1$, $T_j=0$ for $j<0$, and $T_j=T_{j-2}+T_{j-3}$ for $j>0$. There are $T_{m-2}$ endpoint bits. Let $C_0=3,C_1=0,C_2=2$ and $C_j=C_{j-2}+C_{j-3}$ for $j\ge3$. The number of pure necklaces is $C_m/m$. To see this, put $P(z)=z^3/(1-z^2)$. A cyclic list of $k$ odd gaps at prime circumference has $k$ distinct gap rootings, so the count is the coefficient of $z^m$ in
$$\sum_{k\ge1}P(z)^k/k=-\log(1-z^2-z^3)+\log(1-z^2).$$
The final logarithm has only even terms. Factoring the cubic denominator shows that the odd coefficient of the first logarithm is the sum of the $m$-th powers of the three roots of $X^3-X-1$, divided by $m$. Those power sums have the indicated initial conditions and recurrence.

The sum of the numbers of marks over all pure necklaces equals the coefficient of $z^m$ in $P/(1-P)$, namely $T_{m-3}$. It follows that the number of required nonwinner deletions in the rank certificate is exactly $T_{m-3}-C_m/m+T_{m-2}=T_m-C_m/m$. In particular the variable count and the number of required deletions both grow as $\Theta(\rho^m)$, where $\rho=1.324717957\ldots$ is the positive root of $X^3=X+1$. By comparison, nonadjacent circular descent masks up to rotation have exponential base $(1+\sqrt5)/2$. This counts test instances and variables. It supplies no bound of that order on the time to *find* a satisfying assignment.

| Circumference | Pure necklaces | Endpoint bits | Required deletions |
| ---: | ---: | ---: | ---: |
| 31 | 197 | 1,432 | 2,316 |
| 43 | 4,148 | 41,824 | 69,248 |
| 53 | 56,010 | 696,081 | 1,165,527 |
| 59 | 271,913 | 3,761,840 | 6,329,656 |
| 61 | 461,529 | 6,601,569 | 11,123,417 |

## An unconditional assignment for each individual pure size

Fix an odd $k\ge3$ and an odd circumference $m\ge3k$. An equivariant assignment of leaders to all pure $k$-mark masks and endpoints to all almost-pure masks of sizes $k-1$ and $k+1$, compatible at every incidence between those pure masks and their two neighboring sizes, exists **if and only if $\gcd(k,m)=1$**.

For sufficiency, at pure sites $x_0<\cdots<x_{k-1}$ maximize $kx_t-tm$. Two scores are equal only if $k$ divides the difference of their ranks. Changing the root or rotating the configuration adds the same constant to every score once ranks are unwrapped cyclically, so this strict maximizer is equivariant.

Consider an almost-pure $(k-1)$-mask with even gap $p\to q$. Root it at $p$ with coordinate zero. Give its existing marks ranks $0,2,3,\ldots,k-1$, reserving rank one for a possible insertion inside the even gap. Take the existing mark of greatest score, and give this almost-pure mask the bit $[t-1]_k\bmod 2$, where $t$ is its rank. In every pure completion the existing scores stay the same. Either the new mark wins and its deletion is exempt, or the existing maximizer wins and the declared bit has its required parity. This handles all the upper deletions with a single choice per mask, including gaps with several possible insertions.

On each almost-pure $(k+1)$-mask give its even gap the bit opposite to that on deleting both its endpoints. The lower implication in the [endpoint criterion](skeleton-endpoint-bits.md) is then satisfied automatically, and the already constructed pure $k$-mark leaders satisfy both neighboring levels. If $g=\gcd(k,m)>1$, choose an odd gap list of total $m/g$ with $k/g$ gaps of length at least three. This is possible since $m\ge3k$ and the excess is even. Repeat that list $g$ times. Its nontrivial stabilizing rotation fixes no mark and precludes any equivariant pure leader. This proves necessity.

The construction works simultaneously for any selected odd sizes separated by at least four, since their almost-pure layers are disjoint. At every prime, individual pure sizes can therefore be solved outright, even with all incident deletion checks. The unresolved condition is agreement on the almost-pure layer **shared by consecutive odd sizes**.

## How the shared layers interact

On a pure circle of $k=2s+1$ marks, remove a centered interval of $2d+1$ consecutive marks, leaving at least two marks. The resulting almost-pure mask has one bit; write it at the center of the removed interval. This gives a circular row for each $d$. At the longest deletion interval the surviving pair records just the odd gap opposite the center. At the shortest the $k$ bits must alternate except for one doubled bit.

Compare two adjacent rows, shortening the removed interval by two to get the upper row. The two endpoint implications are precisely the following adjacent rule: each 01 in the lower row forces 10 in the same two positions of the upper row. Indeed, on deleting both even-gap endpoints the longer interval keeps the same center; deleting the two leftmost or two rightmost adjacent exterior marks gives the longer interval with center shifted by one. A lower 01 forces the upper bit above the zero to be one and the bit above the one to be zero. Every other single-site update is permitted by those implications. This yields a cyclic array description of the coupling. Choices for one interval must still be shared by every pure completion of its surviving marks. Checking individual circles separately cannot establish that agreement.
