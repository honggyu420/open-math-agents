# Synchronized block extensions with parity checks

Let $m=pq$, $p,q\ge3$ odd. In an aligned cyclic list of $q$ length-$p$ blocks define the binary *syndrome* to be the $q$ block parities. Let $C\subseteq\{0,1\}^q$ be a rotation-invariant code of minimum Hamming distance at least three. For each alignment require its syndrome to lie in $C$, and the syndrome at each of the other $p-1$ alignments to lie at distance greater than two from $C$. Include all physical rotations. The resulting family permits binary blocks with either last bit.

**Theorem.** A single independent set is sharp on every circle of this family in both loop conventions. When $p$ is the least prime divisor of any sufficiently large odd composite $m$, one can choose $C$ so that the family contains at least

$$
 \frac{2^m}{32(1+\binom q2)}
$$

rooted binary circles. The set can simultaneously saturate the two previously constructed equal-gap and all-one-column families by imposing one additional condition in this count. [Fixed-column extension](forest-synchronized-block-extension.md)

## Decoding at a block boundary

Any two admissible circles agreeing outside two bit positions must have the same alignment. Indeed on a given alignment at most two block parities can change, so a second alignment would violate the required distance from $C$. In particular every rotational symmetry of a binary circle preserves its alignment. The all-one and all-zero circles are excluded since all their alignments have identical syndromes.

Use the odd-order decoration coloring on the alphabet of $p$-bit blocks and the alternating within-block pattern with the last-site correction in the [block extension theorem](forest-synchronized-block-extension.md). It yields a sharp circular pattern. Every touched word has a unique admissible completion because the two candidates on their common alignment would have syndromes differing in one coordinate. Thus its membership is well-defined.

For consecutive omissions $i,i+1$ on a physical circle $G$, two admissible completions can disagree only at those sites. Within one block their outside decorations are the same and the provisional membership values are opposite. If the two sites straddle a block boundary, the completions differ in at most one bit in each of two distinct blocks. Their syndromes are in $C$, so they must agree in both blocks. Both completions therefore coincide with $G$, on which the sharp pattern already excludes two successive ones. The set is independent. Neither constant window can have an admissible completion since any such completion differs from each of its shifts at at most two bits and some shifts change block alignment.

## Choosing many syndromes

Take $p$ to be the least prime divisor of $m$, so $p\le q$ and $q$ tends to infinity with $m$. Put $V=1+\binom q2$, the size of the distance-two ball in the even parity sector. We construct a code from unions of cyclic orbits of even words. First discard all words within Hamming distance two of a nontrivial rotation of themselves. For a shift by $s\ne0\bmod q$, the binary linear map $x\mapsto x\mathbin{\rm xor}\operatorname{rot}_s(x)$ has a kernel of size $2^{\gcd(s,q)}\le2^{q/3}$. The result always has even weight. Consequently at most $qV2^{q/3}$ words are discarded. All remaining rotation orbits have length $q$ and internal distance at least four.

Pick one orbit at a time, discarding every remaining orbit within distance two of it. Each step adds $q$ codewords and removes at most $qV$ eligible rooted words, including the chosen orbit. Continuing to exhaustion supplies at least $(2^{q-1}-qV2^{q/3})/V$ codewords at mutual distance at least four. Stop earlier, after exactly $\lfloor 2^{q-1}/(4pVq)\rfloor$ orbits. Since $p\le q$, for all sufficiently large $q$ this produces a code with size $M$ satisfying

$$
 \frac{2^{q-1}}{8pV}\ \le\ M\ \le\ \frac{2^{q-1}}{4pV}.
$$

## Counting surviving alignments

For a fixed syndrome $\sigma\in C$, choose each block independently and uniformly subject to its prescribed parity. For a different alignment offset $s\in\{1,\ldots,p-1\}$, the first-$s$ prefix parity $u_j$ of each block is an independent fair bit. The shifted syndrome has entries $\sigma_j\mathbin{\rm xor}u_j\mathbin{\rm xor}u_{j+1}$. It is uniform on the even parity sector of length $q$, since cyclic successive differences of fair bits are uniform on that sector and $\sigma$ is even. Thus the probability that any competing alignment lies within two of $C$ is at most $(p-1)MV/2^{q-1}<1/4$.

For compatibility with the fixed-column families, also require at least three zeros in every residue column, including the last one. Conditional on $\sigma$, each individual column is a uniform $q$-bit string. By a union bound this extra test discards at most $p(1+q+\binom q2)/2^q=o(1)$. The remaining circles are at Hamming distance greater than two from every physical circle having any all-one column. As a result they cannot share a touched word or induce a shift conflict with either fixed-column family. Their sharp independent sets can be united.

For large $q$ at least half of the $M2^{(p-1)q}$ rooted strings at any fixed alignment survive both tests. The $p$ choices of alignment give disjoint sets. The lower bound in the theorem follows by inserting the estimate on $M$. This count describes a particular jointly sharp subsystem and gives no assertion of sharpness on arbitrary binary circles outside it.

The [exact checker](check_syndrome_block_extension.py) verifies uniform shifted syndromes conditional on every sampled starting syndrome, checks all phases and word incidences, and tests both shifted successors of every selected word. At $p=3,q=7$ the code containing just zero gives 1,008 jointly sharp necklaces. The rotation orbit of syndrome 0010111 supplies a separate seven-codeword example, with four admissible necklaces all sharp.
