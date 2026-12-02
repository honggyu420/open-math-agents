# Simultaneous sharp extensions across many primitive decorations

Let $m=pq$ with $p,q\ge3$ odd. Partition a binary circle into $q$ consecutive blocks of $p$ sites. The alignment records the residue class of the block starts. A family of such aligned circles is *synchronized* here if it is invariant under physical rotation and if any two of its circles, written on the same physical sites and at Hamming distance at most two, have the same alignment. This condition includes two alignments of the very same word.

**Block extension theorem.** Suppose the family is synchronized and every allowed block ends in 1. There is one independent set sharp on every nonconstant binary necklace in the family, in either loop convention, provided the family excludes the all-one circle. It uses only windows with an admissible completion. The proof constructs a common membership rule even when two adjacent windows have different admissible completions.

## The construction

Use the distinct block words as an alphabet. An aligned circle gives a cyclic length-$q$ word in this alphabet. The odd-order coloring gives a bit $c_j$ depending only on the ordered $q-1$ blocks after block $j$, such that the bits on a primitive period $e\mid q$ alternate except for one equal pair. For a single-letter alphabet use the constant coloring. [Odd-order coloring](../odd-proof.md) · [Earlier use on repeated masks](repeated-descent-fibers.md)

Inside block $j$, at its sites $h=0,\ldots,p-1$, give the omissions the provisional values $c_j\mathbin{\rm xor}(h\bmod2)$. If $c_j=c_{j+1}=1$, change the last site's provisional 1 to 0. Since $p$ is odd, a primitive binary period $pe$ then has exactly one equal pair of neighbors, a $00$. The correction moves a provisional $11$ one edge back. Synchronization ensures that every binary rotational symmetry also preserves block alignment, so $pe$ really is the primitive binary period.

A window having an admissible completion inherits its alignment from any such completion. This is well-defined since its two completions differ only at the omitted bit. Away from the last site the value uses only the other blocks. At a last site the missing bit is known to be 1, so the entire admissible completion, including the correction, is determined.

It remains to check all shift edges, including those on circles outside the family. Realize consecutive windows by omissions at $i,i+1$ on a common circle $G$. If both have admissible completions, those differ from $G$ only at the respective omitted sites, so their mutual Hamming distance is at most two and their block lattices coincide. When both omissions are in the same block, the other blocks are identical in both completions and the provisional values are opposite. A downward correction preserves independence. At a block boundary $i$ is the preceding last site. Its bit is 1 in $G$, since the admissible completion at $i+1$ still contains that site. Thus the admissible completion at $i$ equals $G$ itself. Its $c_{j+1}$ agrees with the color computed at $i+1$, as that color ignores block $j+1$. If both provisional values were 1, the correction removes the value at $i$. Set the values of all other windows to zero. The all-zero constant window cannot occur, and any admissible completion of the all-one window would differ from a rotation with a different alignment at at most two bits, contrary to synchronization. Thus self-loops do not change the conclusion.

## Extending the equal-gap descent center beyond its first primitive neighbors

Fix marks at $jp-1$ modulo $m$, giving a repeated equal-gap descent mask $D$. Its aligned regular blocks have the form $0^k1^{p-k}$ for $1\le k<p$. Consider all circles in which each block ends in 1 and whose full physical descent mask differs from this $D$ at at most $q-3$ bonds. Include all rotations with transported alignment. Two different phases of $D$ differ at $2q$ bonds. Toggling up to two physical bits changes at most four descent indicators. Thus if two allowed circles at distance at most two had different phases, their two copies of $D$ would have distance at most $2(q-3)+4=2q-2$, a contradiction. The family is therefore synchronized, excludes constants, and the theorem applies.

In particular take arbitrary regular blocks and change the first 0 to 1 in up to $(q-3)/2$ blocks having $k\ge2$. Each change moves one descent by a single bond. All resulting primitive and repeated necklaces are sharp together in one independent set. At $q\ge5$ this includes the entire set of one-block perturbations of this type, even though their common primitive mask necessarily takes both membership values. [Primitive-mask obstruction](forest-primitive-decoration-obstruction.md)

There are $p-1$ regular block letters and $p-2$ changed letters. The number of rooted decorated arrays in this explicitly counted subfamily is

$$
 \sum_{h=0}^{(q-3)/2}\binom qh(p-2)^h(p-1)^{q-h}.
$$

For fixed $p$ it is $(1-o(1))(2p-3)^q$ as $q$ grows. Indeed under the uniform independent letter distribution the mean changed fraction is $(p-2)/(2p-3)<1/2$. At $p=3$ this gives $(1-o(1))3^q$ aligned arrays, including all $2^q$ unperturbed decorations.

## A larger family synchronized by a single column

Allow arbitrary blocks ending in 1, requiring each of the other $p-1$ residue columns to contain at least three zeros. Any different alignment would require an all-one column in one of these other residues. Two bit changes cannot supply it. The theorem thus gives simultaneous sharpness on exactly

$$
 \left(2^q-1-q-\binom q2\right)^{p-1}
$$

rooted arrays with a specified alignment, and all their physical rotations. For fixed $p$ this count is $(1-o(1))2^{(p-1)q}$. At $p=3$ it is $(1-o(1))4^q$. The union with the preceding equal-gap family is also synchronized. In a comparison involving the column condition, the other circle must have an all-one last column and cannot supply one at any other residue within two changes. Hence a single independent set is sharp across both families simultaneously.

## Exhaustive checks

The [companion checker](check_synchronized_block_extension.py) constructs the odd-order coloring, assigns all affected binary windows, verifies every touched necklace, checks consistency when a word has two completions and tests both outgoing shifts of every selected word. With its option --large, it checks five factorizations. At $p=3,q=9$, the two families give 123,680 and 217,156 aligned arrays, with 234,056 in their union. The common independent set saturates all 26,020 affected necklaces and selects 225,755 of the 477,716 touched words.
