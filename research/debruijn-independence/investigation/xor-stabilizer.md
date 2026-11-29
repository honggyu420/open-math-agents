# A sharp simple set has no nonzero XOR period

Let $n=2h\ge4$ and let $S$ be a binary simple de Bruijn independent set attaining the necklace upper bound. For a nonzero mask $d$, let $D(d)$ be the number of $x\in S$ with $x\oplus d\notin S$. A complementary [linear quotient bound](linear-quotients.md) proves the stronger uniform asymptotic bound $(1+o(1))2^n/n^2$ for $D(d)$ with every nonzero mask. The argument here tracks the actual shift conflicts forced by the ordered words. The symmetric difference $|S\mathbin{\triangle}(S\oplus d)|$ is $2D(d)$. With $F_1=F_2=1$, we have the following unconditional implications of sharpness.

* $D(d)\ge h+1$ for **every** nonzero mask, so the XOR stabilizer is trivial.
* $D(d)\ge(i-1)(n-i)$ for **every** internal one of $d$ at position $i$, regardless of the remaining bits.
* If $d$ has Hamming weight $k$ then $D(d)\ge F_{k+2}-n-1$. For bitwise complementation the forced words alone give exactly $F_{n+2}-n-1$ positive-to-negative pairs.
* If $w$ is the larger of the number of ones on the odd positions and the number on the even positions, then $D(d)\ge2^w-2$.

A decoder using only an affine binary sketch of rank $n-r$, $r>0$, must disagree with $S$ on at least $\max(h+1,F_{r+2}-n-1,2^{\lceil r/2\rceil}-2)$ individual words. An independent set computed entirely from a rank-deficient affine sketch is strictly below the target. The quantitative bound counts word memberships that must change to recover a sharp set.

## Ordered words and their neighbors

Reverse all words if necessary to arrange $(01)^h\in S$. Reversal reverses the mask and preserves all the displayed bounds. Let $A$ consist of the words ordered across every aligned pair, meaning $x_{2i-1}\le x_{2i}$. Let $B$ use the other joints $y_{2i}\le y_{2i+1}$. The intersection consists of the $n+1$ monotone words $M_t=0^t1^{n-t}$.

The [universal straight-transfer theorem](universal-straight-transfer.md) places all of $P=A\setminus\{M_t:t\text{ odd}\}$ in $S$. The shift neighbors of $P$, omitting self-loops, are exactly $Q=B\setminus\{M_t:t\text{ even}\}$. Indeed any neighbor lies in $B$ and cannot be an even monotone word, which is selected. Conversely, every nonmonotone word in $B$ has a descent inside an aligned pair. Shift it one step left or right so as to retain that descent, copying the adjacent endpoint into the newly free position. The shifted word is in $A$, remains nonmonotone, and so belongs to $P$. Its descent changes parity of position, making the two words distinct. An odd monotone word has an even monotone shift neighbor. This proves $Q\cap S=\varnothing$.

## The orientation of a path gives a mask-specific bound

Count raw assignments $T(d)=|A\cap(d\oplus B)|$. Each of the $n-1$ consecutive pairs of bits of $x$ has one forbidden configuration: on aligned pairs the forbidden values are $(1,0)$; at every even joint they are $(1\oplus d_i,d_{i+1})$. Remove at most the $h$ exceptional $x$ and the $h+1$ exceptional $y=x\oplus d$ to obtain
$$
 D(d)\ \ge\ |P\cap(d\oplus Q)|\ \ge\ T(d)-(n+1).
$$

Complement individual variables along the path to make the two forbidden values at each edge distinct. Choose the first variable's complementation arbitrarily, then each subsequent choice is determined. The constraints become weak increases along an orientation of the path. The direction changes at an internal vertex exactly when its two incident forbidden values coincide, equivalently when $d_i=1$. A turn is therefore either a source or a sink. This description depends on $d$ only through its internal positions.

At a turn $i$, fix the sink to one or the source to zero. Both incident inequalities are automatic. Each remaining side has at least one more valid binary assignment than its number of vertices: a topological ordering produces this many distinct final segments. The all-zero assignment at a sink or the all-one assignment at a source gives one additional possibility. Thus $T(d)\ge i(n-i+1)+1$, which gives the asserted $(i-1)(n-i)$ lower bound. The same reasoning allows any collection of turns to be fixed simultaneously in their favorable directions. For chosen turns $0<i_1<\cdots<i_s<n+1$ set $i_0=0$ and $i_{s+1}=n+1$; then $T(d)\ge1+\prod_{j=0}^{s}(i_{j+1}-i_j)$ for $s\ge1$.

At an internal turn we get $D(d)\ge n-2\ge h+1$ for $n\ge6$. If $d$ has support only on the two endpoint positions, the raw words $x$ are precisely all the $M_t$, since the tests for $B$ omit both endpoints. Every even $M_t$ contributes a disagreement: the XOR of two distinct even monotone words is an interval of even positive length, whereas a nonzero mask confined to the two endpoints has no such form for $n\ge4$. This proves the uniform bound and shows the count from $P,Q$ is exactly $h+1$ on endpoint-only masks. At $n=4$, listing the counts from $P,Q$ for masks $1,2,\ldots,15$ in binary order gives $3,5,3,5,5,5,5,3,3,5,5,3,5,5,3$.

If there are $s$ internal turns, contract the monotone paths between them, keeping the two endpoints as well. Every satisfying assignment on the resulting fence of $s+2$ vertices extends to the original path. An alternating path on $t$ vertices has $F_{t+2}$ isotone binary labelings: complement its sinks so that the only forbidden pair becomes two adjacent ones, and count strings with no consecutive ones. Thus $T(d)\ge F_{s+4}\ge F_{k+2}$. For the all-ones mask this count is exact. Every odd monotone $x$ has a complement in $B$, and every even monotone $y$ has a complement in $A$. These exclusions are disjoint, giving exactly $F_{n+2}-(n+1)$ forced disagreements.

## Parity of the sites and affine compression

Every nonzero word $y$ supported only on odd positions is in $Q$. Seek this shape of $y$, temporarily allowing zero, with $x=y\oplus d\in A$. At a pair whose even bit of $d$ is zero there is one choice of the odd bit of $y$, and at a pair whose even bit of $d$ is one there are two. Of the options at most one has $y=0$ and at most one is an odd monotone $x$, since the even bits $0^i1^{h-i}$ determine its index. Reverse complementation preserves the normalized orientation and reverses the mask, giving the same bound with the odd and even support counts exchanged.

For an affine sketch, let $K$ be the kernel of its linear part. In a systematic basis of $K$ the sum of the $r$ basis vectors is one on all $r$ pivot coordinates. Taking this $d\in K$ gives $k\ge r$ and $w\ge\lceil r/2\rceil$. A decoder agrees on $x$ and $x\oplus d$ and therefore errs on at least one word of each disagreeing pair.

The [finite check](check_xor_stabilizer.py) computes actual forced disagreement counts by XOR convolution of the forced ordered words with their shift neighbors. It tests every mask at the supplied orders.
