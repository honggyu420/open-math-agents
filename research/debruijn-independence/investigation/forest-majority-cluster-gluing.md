# A sharp simultaneous construction on a positive fraction of the three-block obstruction

Let $m=3p$ with $p\ge3$ odd. A necklace admitting a forbidden physical hole for the locally ranked three-block rule has a $p$-periodic majority backbone $M$ and a nonempty set $S$ of deviations from that backbone contained in an interval of at most $p-1$ sites. Conversely every such pair gives an affected primitive necklace. Its forbidden holes lie opposite $S$. [Exact classification and enumeration](forest-three-block-forbidden-holes.md)

**Theorem.** There is one independent set which saturates at least $(1-O(p^{-1/2}))/6$ of the $2^{2p-2}$ affected necklaces and avoids all their forbidden holes. It includes every affected necklace whose majority backbone lies in a selected rotation-invariant class, with no restrictions on the number, positions or values of its clustered deviations. The conclusion applies to either loop convention.

## A recursive sharp phase in a compact deviation set

First fix a rotation-invariant code of backbones $\mathcal C\subseteq\{0,1\}^p$ with no two members differing in one position or in two cyclically adjacent positions. This includes the choice of both constant backbones. For each rotation class in $\mathcal C$, choose a sharp phase on the periodic binary backbone alone, transported under physical rotation. A nonconstant backbone has odd primitive period and admits such a phase by choosing a root of its primitive rotation. Use the required constant choice on a constant backbone.

For every nonempty $S$ contained in an interval of at most $p$ physical sites, let $f$ be the first deviation after the unique longest empty gap. Define a sharp phase $P_S$ on its circle. At positions outside $\{f-1,f\}$ give it value
$$ P_S(i)=[i-(f-1)]_m\bmod2.$$
The two outside neighbors $f-2,f+1$ both have value zero. Give the free pair complementary values, determined by
$$ P_S(f)=P_{S\setminus\{f\}}(f),\qquad P_S(f-1)=1-P_S(f).$$
For the empty set use the chosen backbone phase. Thus the one equal edge of a nonempty phase is $00$ at index either $f-2$ or $f$. Both indices are allowable holes because their opposite length-$(p-1)$ interval fails to contain $f\in S$.

For every $j\in S$, deletion of $j$ preserves the value at $j$. At $j=f$ this is the recurrence. If $j\ne f$, deleting it preserves the first deviation, and $j$ is neither $f$ nor $f-1$. The two evaluations then use the identical outside formula. All steps commute with physical rotation.

## A word assignment and all shift edges

A binary circle is admitted if its majority is in $\mathcal C$ and its deviations fit in at most $p-1$ sites, including the empty backbone circles. Assign each word having an admitted completion the prescribed phase of that completion. Its two possible completions differ at one position, so their inferred majority backbones coincide by the code condition. Their deviations then differ only at the omitted site and the deletion identity makes the value well-defined.

For two consecutive omissions $i,i+1$ exhibiting a de Bruijn shift, their two admitted completions differ only within those sites. Their majority backbones differ in at most the corresponding cyclically adjacent coordinates and hence are identical, say $M$. Let $T$ be the set of physical deviations of the common circle from $M$. At each residue at least one of the two completions supplies the common circle's entire triple in that residue, so there is at most one deviation per residue. If the common circle differs from the completion at a site not in $T$, then $T$ is contained in that completion's deviation set. If it differs at both sites and both belong to $T$, removing $i$ leaves a compact set containing $i+1$; restoring its adjacent site extends its span by at most one. If it is already an admitted completion there is nothing to show. Hence $T$ is empty or fits in at most $p$ sites. The extended recursion applies and its deletion identity gives the two values of $P_T$ itself. That pattern is independent on the circle. The only potential exception is the permitted simple constant loop when the circle itself is constant and the two windows are identical. Assign zero outside the admitted words. This proves global independence.

## A rotation-invariant code of density approaching one sixth

For a $p$-bit word $M$, let $\operatorname{inv}(M)$ count pairs of positions $i<j$ with bits 1 and 0 respectively. Define
$$ J(M)=\sum_{j=0}^{p-1}(-1)^{\operatorname{inv}(\operatorname{rot}_j M)}.$$
For a swap of two cyclically adjacent unequal bits, all but one of the $p$ rotations negate their inversion sign. In the remaining rotation the swapped sites are the two ends, and their inversion counts differ by $p-1$, an even integer. Thus the new $J$ is $-J\pm2$.

Use any one of the six classes determined by Hamming weight modulo three and the sign of $J$, retaining only words with $|J|\ge3$. The classes are rotation-invariant. Single flips and two equal-direction flips change weight modulo three. An adjacent swap cannot preserve the sign among words with $|J|\ge3$. Each class is therefore an allowable backbone code.

For uniform $M$, the absolute value of $J(M)$ has the distribution of $|1+\sum_{j=1}^{p-1}\epsilon_j|$ for independent fair signs $\epsilon_j$. Indeed moving the first bit to the end changes the inversion parity exactly at a 1 if the total weight is even, and exactly at a 0 if the weight is odd. These switch indicators form a uniform even-weight $p$-bit string because every even-weight string has precisely the two preimages given by itself and its complement. Their successive cumulative signs after fixing the initial sign to one are independent fair signs at the other $p-1$ sites. Only $O(p^{-1/2})$ of the words can have $|J|=1$ by the central binomial estimate. A largest class therefore contains at least $(1-O(p^{-1/2}))2^p/6$ backbones. The enumeration rooted at the beginning of the shortest deviation interval gives the same number of possible deviation patterns per backbone, proving the stated fraction for necklaces.

## Independent orientation of all exterior frames

There is also a local extension fact for the unrestricted even-frame pins of the [forbidden-hole theorem](forest-three-block-forbidden-holes.md). Whatever alternating orientation is chosen on each of those frame cycles, every individual affected necklace can be saturated while respecting all its even-frame pins. Simultaneously combining these individual completions imposes additional conditions.

Indeed write $w$ for the span of $S$. The positions $t$ satisfying $x_t\ne x_{t+p}$ form $S\cup(S-p)$. A length-$(3p-1)$ word obtained at omission $i$ has equal first and last $p-1$ bits precisely when this mismatch set avoids the $p-1$ sites immediately preceding $i$. Two congruent copies of $S$ thus bound two gaps with $2p-w$ and $p-w$ consecutive agreement sites. Other gaps, internal to a copy, have length smaller than $p-1$. The long gap gives $p-w+2$ consecutive bordered windows all in the same even frame cycle, since they include the forbidden path. The shorter gap only yields a bordered window when $w=1$, and then it is the single omission of the minority bit, giving a purely $p$-periodic frame of odd period. Thus the even-frame pins are one alternating segment, extendible to a sharp phase on the odd necklace.

The [checker](check_majority_cluster_gluing.py) enumerates all six proposed codes at $p=3,5,7$, verifies the inversion-sum distribution, and directly checks every eligible necklace, every duplicate word and each outgoing shift in both loop conventions. It also checks the separate code containing the two constant backbones. At $p=7$ a largest signed class gives 480 jointly sharp affected necklaces.
