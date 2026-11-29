# Recovering a periodic block boundary after two symbols are erased

Put $m=pq$ with odd $p,q\ge3$, and $n=m-1$. Consider the $m$-bit circles, with a descent at bond $i$ if the adjacent symbols are $1,0$. On a residue modulo $p$, let $k_r$ count the descents among its $q$ bonds. Call the column full if $k_r=q$, and put
\[
 L=\{r:k_r\ge q-1\},\qquad V=\{r:k_r=q-1\}.
\]
Two consecutive columns cannot both belong to $L$, since each of their descent sets occupies at least $q-1$ copies and neighboring descents are impossible.

Choose a rotation-equivariant marked position $f(L)\in L$ on each nonempty primitive $p$-column mask. Such choices exist since those masks have no rotational stabilizer. Leave $f$ undefined on all other masks. Admit a circle when $f(L)$ is full and the following masks all have the same defined choice as $L$:

* $L\setminus\{r\}$ for every $r\in V$.
* $L\setminus\{r,r+2\}$ whenever $r,r+2\in V$, with indices modulo $p$.

**Theorem.** One independent set of binary $n$-words attains the cycle bound on every admitted necklace simultaneously. It selects exactly $(d-1)/2$ of the distinct windows of every admitted necklace of primitive binary period $d$.

To recover the position of its block boundary, an overlap of $m-2$ bits suffices. The two missing neighboring bits erase the statuses of three consecutive bonds. Each column loses at most one observed descent because $p\ge3$. Full columns still supply at least $q-1$ observed descents. Other columns enter the observed high-count mask only when they already belong to $L$. The members of $V$ that disappear must be one column or a pair separated by two. The defining tests therefore give the same marked column before and after the erasure. Conversely, each vulnerable singleton can disappear alone by centering the three erased bonds there. For two vulnerable columns at separation two, each has $q-1$ occupied copies, so some two actual descents occur two bonds apart, also across a block boundary. Erasing the three intervening bonds then removes both from the observed mask.

Cut the circle at each occurrence of the chosen $10$ bond. The $q$ resulting $p$-bit blocks start in 0 and end in 1. Use **one common alphabet of all such blocks** regardless of the high-count mask. Apply the [odd-order coloring](../odd-proof.md) to the $q-1$ complete blocks following each omitted block. Write $c_j$ for its result when block $j$ is omitted. The block position is recoverable from a two-symbol erasure, so every binary period preserves the distinguished column. Thus a primitive period $e$ of the block sequence gives primitive binary period $pe$. Around the $e$ blocks there is exactly one neighboring equality among their colors.

Assign the $p$ omission sites in block $j$ the provisional bits $c_j,1-c_j,\ldots,c_j$. At a $11$ block-color boundary, change the last bit in the earlier block from 1 to 0. This gives one $00$ pair and no consecutive selections per primitive binary period. Two completions of the same word have the same recovered frame. An interior omission ignores the whole affected block. At the last site, where the correction can depend on that block, its omitted symbol is fixed to 1. The first site likewise has its symbol fixed to 0. The rule consequently assigns an unambiguous value to every window of an admitted circle.

For a shift edge between two such windows, their common $m-2$ symbols determine the same frame. If their two missing sites belong to one block, its other blocks agree, the provisional bits are opposite, and a correction can only remove a selection. Across a block boundary the missing symbols are both fixed. The two completed circles therefore agree and their adjacent windows satisfy the within-circle check. This proves global independence, including when the two windows have different high-count masks.

**Semiprime orders.** If $p,q$ are primes, all binary necklaces above a repeated nonempty descent mask can be included in the same construction. An underlying mask of primitive period $p$ is already admitted, since every column is full or empty. If $p=q$ these are all the possibilities. For distinct primes, a mask of period $q$ has at most $(q-1)/2$ marked bonds on *every* column modulo $p$, since the column samples every residue modulo $q$. An $m-2$ overlap of an admitted circle exhibits at least $q-1$ marked bonds in its chosen column. The two families thus have neither a common window nor a shift edge, and one can add the [simultaneously sharp repeated-mask construction](repeated-descent-fibers.md) on the remaining fibers.

In any $m-2$ overlap of an admitted circle there are at least $q-1$ consecutive copies of its distinguished marked column, at odd distances $p$. The overlap's descent positions change parity at least $q-2$ times. There can thus be no common window or shift edge with any word whose descent-position parities change fewer than $q-2$ times. In particular the entire compulsory ascending ordered family from the [straight-transfer theorem](universal-straight-transfer.md) is compatible.

## Order 32

Use $p=11,q=3$. On the lexicographically least rotation of $L$, choose the first mark, except on the five patterns in the [first-neighborhood construction](first-ring-extension.md), where the second mark is used. Order the 11-bit block letters by **decreasing** binary value. For three letters the odd coloring of the two unomitted blocks is 1 precisely when the first has greater alphabet rank, so in this order it is 1 precisely when its binary value is smaller. On repeated masks this reproduces the previous block coloring, since choosing a longer first zero run in a gap increases the old letter rank and decreases the binary block value.

There are **19,343,020** admitted binary necklaces, comprising **638,315,568** labeled circles. Independent accounting is available on the subclass $V=\varnothing$. A column state is a triple of bits and a transition $u\to v$ has $\mathrm{wt}(u\mathbin{\&}\neg v)$ descents. Sum the length-11 walks from each state to its cyclic shift with descents in $\{0,1,3\}$, then subtract walks using only $\{0,1\}$. This gives 313,707,240 labeled circles. The $2^{11}-2$ nonconstant period-11 circles contribute with rotation orbit length 11. All the other counted circles have period 33 because their recovered frame has period 11. This yields 9,506,404 necklaces with $V=\varnothing$.

To preserve **every** necklace in the earlier first neighborhood, start with the corresponding first-ring independent set, also imposing all compulsory ascending ordered choices in its 2-SAT instance. Include all $3^{16}-16=43,046,705$ compulsory words globally. Keep an admitted block necklace exactly when none of its proposed selections is a shift-neighbor of anything selected so far in these two initial families. All retained block necklaces are already compatible with each other by the theorem. Adding their selected windows therefore gives a single independent set. On each retained necklace an allowable maximum is already attained, as it is on every initial first-ring necklace.

| Count | Value |
| --- | ---: |
| Initially sharp first-ring necklaces, including repeated fibers | 265,320 |
| Admitted block necklaces that pass the compatibility test | 18,539,075 |
| Counted in both families | 24,723 |
| Distinct necklaces simultaneously certified sharp | **18,779,672** |
| Distinct selected words in the union, including the compulsory family | **238,041,838** |

The order-32 problem has 260,301,176 binary necklaces of length 33. The [three-center obstruction](frontier-local-patch.md#three-prescribed-centers-already-prevent-a-full-extension) proves that some of the selected phases must change to achieve global sharpness. The [descent certificate](descent-quotient.md) gives a larger global numerical lower bound.

## Reproduction

The [small checker](check_frontier_frames.py) compares every two-symbol erasure against the vulnerable-column criterion at three small factorizations. It also checks agreement on shared words, all selected shifts and every admitted necklace before independently counting the rigid order-32 subclass by transfer matrices.

The [order-32 verifier](check_frontier_join.cpp) enumerates all triples of 11-bit blocks with fixed endpoints, retaining one distinguished alignment and one representative per necklace. It reconstructs every accepted selection in a global binary bitmap and directly checks both shifts from all 238,041,838 selected words. It uses about one GiB of bitmap storage. Run from the research companion root:

```sh
python3 investigation/check_frontier_frames.py
c++ -O3 -std=c++20 investigation/first_ring_2sat.cpp -o /tmp/first-ring
python3 investigation/check_repeated_first_ring.py 33 --native /tmp/first-ring \
  --ordered --write-selected /tmp/first-ring-ordered.u32 \
  --variant 00000010001:1:0:0 --variant 00000100101:1:0:0 \
  --variant 00001001001:1:0:0 --variant 00010010101:1:0:0 \
  --variant 00010100101:1:0:0
c++ -O3 -std=c++20 investigation/check_frontier_join.cpp -o /tmp/frontier-join
/tmp/frontier-join /tmp/first-ring-ordered.u32
```
