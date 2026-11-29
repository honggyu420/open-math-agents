# Tilted ballot walks and exact induced subgraphs

Fix an even word length $n\ge 2$. Give the letters 0 and 1 integer increments $-A$ and $B$, with $A,B$ positive and odd. Write $H_0=0,H_1,\ldots,H_n$ for the partial sums and let $I_{A,B}$ consist of words whose minimum height is odd. Equivalently, the time of every minimum is odd. Equal heights always occur at times of the same parity.

Delete a word in either of these two cases.

* The initial height is the strict minimum, and its distance to the lowest of the other heights is odd.
* The final height is the strict minimum, and its distance to the lowest of the other heights is odd.

Call the deletion set $R_{A,B}$. The two cases are disjoint.

**Theorem.** In either loop convention, $I_{A,B}$ is independent on the full graph. The graph induced outside $R_{A,B}$ is bipartite and has a perfect matching of rotation edges. Its independence number is
\[
      |I_{A,B}|=(2^n-|R_{A,B}|)/2.
\]
Among all positive odd $A,B$, the greatest possible value is
\[
         2^{n-1}-\tfrac12\binom n{n/2}.
\]
Write $\tau=A/(A+B)$ and let $J$ be the largest odd integer at most $n/2$. Equality holds precisely when $ |\tau-1/2|<1/(2J)$. Changing the slope can thus preserve the optimal size and change which individual necklaces are sharp. A three-block test below identifies the slopes sharp on any entire coprime-weight layer of the odd circles.

## Independence and matching

For two consecutive windows, lay out their heights in a common coordinate system. Their intervals intersect in all sites except the left endpoint of the first and the right endpoint of the second. If both windows were selected, each minimum would occur strictly inside its own interval, since both endpoints have even time. Thus both minima would equal the minimum on the intersection. They cannot be at odd times measured from both origins. This proves independence. More generally, on a shift between retained words, deleting the leftmost height of the first window and the rightmost height of the second preserves each minimum's absolute parity by the definition of $R_{A,B}$. Relative to their own origins the minimum parities are opposite. This gives a bipartition. All deleted words have even minimum.

For a rotation circle of length-$n$ words, let $d\mid n$ be its primitive period and extend its heights to a bi-infinite walk, so $H_{i+d}=H_i+T$. If $T>0$, the future minimum
\[
               g_i=\min_{j\ge i} H_j
\]
is attained between $i$ and $i+d-1$. It is nondecreasing. The final site of a length-$n$ window exceeds its first site. The minima on the two intervals $i,\ldots,i+n$ and $i+1,\ldots,i+n$ are exactly $g_i$ and $g_{i+1}$. Consequently the deleted windows are indexed precisely by odd jumps $g_{i+1}-g_i$. At every positive jump $H_i=g_i$. If $i,j$ are consecutive odd jumps then $H_j-H_i=g_j-g_i$ is odd, hence $j-i$ is odd. The retained runs between consecutive deleted sites have even length. If there is no odd jump, $T$ is even and so is $d$. In both cases the remaining sites have a perfect matching along the circle. Negative drift follows by reading backward and negating all increments. At zero drift no endpoint is a strict minimum and $d\equiv T=0\pmod2$. Rotation orbits partition the vertices, proving the claim.

## Counting the deletion set

Let $P_j,Q_j$ be the numbers of length-$j$ walks with final height nonnegative and negative, respectively. For odd $j$ put $q_j=P_j-Q_j$. The exact generating function is
\[
   \sum_{h\ge0}|R_{A,B}(2h)| z^{2h}
       ={1\over\sqrt{1-4z^2}}\,
        \cosh\!\left(\sum_{j\text{ odd}}q_j{z^j\over j}\right).
\]
The constant coefficient on the left is taken to be one.

To see this, split a walk at its first time of minimum. Reversing the prefix gives a walk with all partial sums strictly negative, and the suffix has all partial sums nonnegative. This is a bijection. Weight the prefix by its parity sign. The strict-negative and weak-nonnegative path generating functions are $\exp(\sum Q_j z^j/j)$ and $\exp(\sum P_j z^j/j)$, respectively, by the [Sparre Andersen fluctuation identity](https://doi.org/10.7146/math.scand.a-10385) applied to fair binary letters and with the variable multiplied by two. Substituting $-z$ in the first factor counts words by the sign of their first minimum time. At even $n$ this signed count equals $2^n-2|I_{A,B}|=|R_{A,B}|$. Since $P_j+Q_j=2^j$, the even exponents give $(1-4z^2)^{-1/2}$. Extracting the even part of the remaining exponential gives the displayed hyperbolic cosine.

For $A=B$ every $q_j=0$ by bit complementation. More generally the $q_j$ are all nonnegative for $\tau<1/2$ and all nonpositive for $\tau>1/2$, by comparing the threshold on the binomial count of ones to $j/2$. Thus the higher even powers in the hyperbolic cosine give nonnegative corrections in every coefficient. The first strictly positive correction has degree $2j_0$, where $j_0$ is the least odd $j$ with $q_j\ne0$. All later even coefficients also have a strict correction because the square-root factor has positive coefficients in every even degree. On odd $j$, $q_j=0$ precisely when $ |\tau-1/2|<1/(2j)$. The endpoints cannot occur since $\tau$ has even reduced denominator. This gives the stated equality range and maximum. The earlier [ordinary ballot theorem](ballot-words.md) treats $A=B=1$ and the distinct restriction to rules that see only the unweighted cancellation signature.

## Which odd circles are sharp

Let $m=n+1$. Consider a binary $m$-circle whose primitive block has odd length $d$, weight $s$, and total $T=(A+B)s-Ad$. This total is odd. For $T>0$ use $g_i$ as above and put
\[
                     e=\#\{i\bmod d: g_{i+1}-g_i\text{ is odd}\}.
\]
Every window from site $i$ sees the absolute minimum $g_i$, since its last height is at $i+m-1\ge i+d-1$. The selected bit is $g_i-H_i\bmod2$. Consecutive selected bits alternate except exactly at odd jumps of $g$. Both bits there are zero by independence. There are therefore $(d-e)/2$ selections. In particular, $|T|=1$ guarantees sharpness because the nonnegative jumps sum to one after reversing and negating if needed.

More generally, if $\gcd(m,k)=1$, a single $I_{A,B}$ is sharp on every $m$-necklace of weight $k$ exactly under the following finite arithmetic test. For $k/m>\tau$, there must be **no** triple of positive odd lengths $d_1+d_2+d_3=m$ and integers $0\le k_i\le d_i$ summing to $k$ such that all $k_i/d_i>\tau$. For $k/m<\tau$ use the opposite strict inequality. Without the coprimality hypothesis, passing this test still suffices.

Indeed, if a primitive positive-drift period has at least three odd jumps, their number is odd because their sum has the parity of $T$. Partition the circle at three odd jumps into three intervals each containing an odd number of odd jumps. Their endpoints satisfy $H_i=g_i$, so each interval has odd positive height rise and odd length. In a repeated circle one may traverse the full length $m$ with the same partition argument. Conversely, realize each of three prescribed odd positive-rise blocks by any word of the specified length and weight. Rotate each at the last minimum of its heights before the endpoint. All its nonempty partial sums become strictly positive. On concatenating the three rotated blocks, the absolute height at the start of each is a future minimum and the rise to the next block is odd. Each block thus contains an odd jump. When $\gcd(m,k)=1$ this circle is primitive and has at least three defects. For negative drift apply reversal and negation.

## A local winding obstruction for arbitrary height estimators

Return to ordinary increments $-1,+1$. An odd-length context has $n$ prefix heights including the two endpoints. Let $f$ be **any integer-valued estimator** on these integer height profiles and their translates. Suppose $f(H+t)=f(H)+t$ under a common integer translation, and $|f(H)-f(K)|\le\max_j|H_j-K_j|$. Color the context of origin zero by $f(H)\bmod2$ and take a directed cut. On each odd necklace of primitive period $d$ and absolute primitive imbalance $r$, the cut selects **at most** $(d-r)/2$. Thus the ordinary ballot rule simultaneously maximizes every necklace contribution in this class.

Indeed let $H$ be the bi-infinite height walk for the necklace and let $f_i=f(H_i,\ldots,H_{i+n-1})$. Adjacent profiles differ by one in absolute value in every coordinate. Each $f_{i+1}-f_i$ is therefore $0,+1$ or $-1$. The estimator's context color at site $i$ is $f_i-H_i$ modulo two. As $H_{i+1}-H_i$ is odd, equal consecutive colors occur precisely at nonzero estimator jumps. The sum of the jumps over the primitive period is the signed imbalance by translation equivariance. At least $r$ jumps are necessary.

Every order statistic of the profile actually attains the ballot score separately on every necklace. To pass to the next profile one replaces $H_i$ by $H_{i+n}$. If the full length $m=n+1$ circle has signed rise $T>0$, then $H_{i+n}=H_{i-1}+T\ge H_i$. The inequality reverses for $T<0$. Hence the sorted profiles are coordinatewise monotone in the corresponding direction, and all jumps of every order statistic have the same weak sign. More generally the same equality holds for every symmetric coordinatewise monotone integer estimator commuting with translations. Coordinatewise monotonicity and translation equivariance imply its unit Lipschitz bound. This covers integer-rounded averages as well.

The Lipschitz threshold is exact. Integer jumps on adjacent profiles are still bounded by one when the Lipschitz constant is strictly less than two. At two, any binary context coloring $c$ can be represented: take $f(H)=H_0+c(H-H_0)$, where the normalized profile encodes its increment word. Two distinct integer profiles at sup distance $\delta\ge1$ have values at distance at most $\delta+1\le2\delta$. The [paired Dyck flips](forest-three-surplus.md) strictly improve individual necklaces and therefore have smallest possible Lipschitz constant exactly two among such representations.

The finite verification enumerates all windows, both possible shifts, rotation matchings, and the coprime layers. [Verification program](forest-check.py)
