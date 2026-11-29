# Simultaneous sharp patterns on every repeated descent mask

Let $m=n+1$ be odd. The circular descent mask of a cyclic binary word marks every bond with symbols $1,0$ in forward order. Let $W$ consist of the $n$-words having at least one binary completion with a nonempty circular descent mask of period strictly less than $m$. An $n$-word $x$ has two completion necklaces, represented by $x0$ and $x1$.

**Theorem.** There is an independent subset of $W$ that selects exactly $(d-1)/2$ windows on every binary completion necklace of primitive period $d$ with nonempty imprimitive descent mask. The construction works simultaneously across all such masks and in both loop conventions.

The bound $(d-1)/2$ is the independence number of the odd cycle of windows on each such binary necklace. The theorem attains all these per-necklace bounds within a single binary independent set. Every primitive necklace separately admits a sharp completion of these decisions, as proved below. Choosing those completions consistently remains open.

## Coloring the decoration sequence

Fix a rotation class of nonempty circular masks with primitive period $p<m$. Write $q=m/p$. Both $p$ and $q$ are odd and at least three. Choose a distinguished marked bond in the primitive mask, for instance the first mark in its least rotation. Cut a block *between* the 1 and 0 at this bond and between the corresponding symbols one period later. Each block starts with 0 and ends with 1. The choice is unique modulo $p$, so rotating a binary completion transports its blocks consistently.

If the cyclic gaps between marks in a block are $g_1,\ldots,g_r$, the bits from the 0 after one mark through the 1 at the next mark have the form $0^k1^{g_i-k}$ with $1\le k<g_i$. A block therefore carries one of $L=\prod_i(g_i-1)$ decorations. A binary lift is a circle of $q$ decorations. If the primitive decoration period is $e$, the primitive binary period is $pe$: a period of the binary word must preserve the marks, hence move by an integral number of blocks.

Use the odd-order coloring lemma on the alphabet of $L$ decorations. It gives a two-coloring of strings of length $q-1$ such that on each cyclic string of primitive period $e\mid q$ exactly one pair of consecutive omission colors is equal per primitive period. This follows directly from the odd-order Fourier construction: its directed cut has $(e-1)/2$ upward transitions and equally many downward transitions on that orbit. For $L=1$ use constant color 0. [Odd-order proof and attribution](../odd-proof.md)

On decoration circle $(a_j)_{j\bmod q}$, let $c_j$ be the color of the $q-1$ decorations following the omitted decoration $a_j$, read in cyclic order. Give the $p$ omission sites in block $j$ the provisional values

$$c_j,\quad1-c_j,\quad c_j,\quad\ldots,\quad c_j.$$

The last value is $c_j$ since $p$ is odd. Within a primitive binary period every edge alternates except the unique boundary where $c_j=c_{j+1}$. If that boundary is $00$, keep the pattern. If it is $11$, change the final site of block $j$ from 1 to 0. Its preceding site was 0, so the unique equality moves one site backward and becomes $00$. The resulting circular pattern has $(pe-1)/2$ selected sites and no consecutive selected sites. When $e=1$, the boundary is the one from the sole block back to itself in the primitive period, and the same change works.

## Reconciling binary words and checking shifts

Two periodic masks of periods $p,p'\le m/3$ that agree on three fewer than $m$ consecutive bonds agree everywhere. Indeed, the first possible $m$ is nine, so $m-3\ge p+p'$. Place $p+p'$ sites of agreement first. On the first $p$ indices the first mask agrees with its translate by $p'$ because the second mask has period $p'$. Its period $p$ propagates that agreement everywhere. The masks now have a common period $p'$ and agree on a full such period.

Consider the two completions of a single word, drawn with the omitted site at the same position $i$. If both have imprimitive masks, the masks agree outside the two bonds incident to $i$, hence agree everywhere by the preceding observation. Toggling a binary site preserves both neighboring descent indicators exactly when its preceding bit is 0 and its following bit is 1. In particular $i$ is internal to a mark gap, so it cannot be the changed endpoint of an $11$ boundary. Both completions give the same mask position and the same decorations outside its current block. Their colors $c_j$ and their membership values at $i$ therefore agree. This makes the rule a function on $W$.

Finally, a shift between two words is realized by consecutive omissions $i,i+1$ on a binary $m$-circle $G$. If $G$ has nonempty imprimitive mask, the rule already forbids both words from being selected. Otherwise suppose both words belong to $W$. Toggling site $i$ or site $i+1$ separately produces two completions with nonempty imprimitive masks. Those masks coincide outside the three bonds from $i-1$ through $i+1$, so they must be the same mask $D$. The difference between $D$ and the mask of $G$ is supported on both pairs of affected bonds, hence just on their shared bond $i$. It has to be nonempty, as $G$ itself has a different mask. It is impossible to create a $10$ bond by either of the two endpoint toggles from the same initial pair: its two one-bit predecessors are respectively $00$ and $11$. Thus $G$ has the descent and both toggles remove it. To leave the other bonds unchanged the four surrounding symbols in $G$ must be $0,1,0,1$. In particular $G$ cannot be constant in this case.

In $D$, neither $i$ nor $i+1$ is incident to a marked bond: $G$'s descent at $i$ has disappeared and its two adjacent bonds were unmarked. The two sites are inside the same gap, in the same block. The two toggled lifts have identical decorations outside this block. Their rule at the two sites therefore uses the same $c_j$ and opposite position parity. Neither site can undergo the correction at a marked boundary. The two words have opposite membership, proving global independence. Constant words have no completion with a nonempty imprimitive mask, so the proof applies in either convention.

## The interface on every primitive necklace

**Corollary.** On each binary circle $G$ with primitive descent mask $B$, the partial assignment on $W$ pins at most two omission sites. If two are pinned, they are adjacent, have opposite membership, and have sharp extensions around $G$. Therefore every primitive circle considered individually has a sharp extension of the entire simultaneous repeated-fiber assignment.

If omission $i$ has its word in $W$, toggling the omitted bit gives an imprimitive mask $D$ differing from $B$ only on the pair of bonds $\{i-1,i\}$. Every such $D$ is the same: two different imprimitive masks linked through $B$ could be transformed into each other by two local bond changes, contrary to the [separation theorem](periodic-repair.md#separating-the-repeated-mask-fibers). That theorem applies to the masks even if the two alternative binary decorations differ elsewhere, since its proof uses only the supports of the bond changes. The nonempty difference $B\mathbin{\triangle}D$ must therefore lie inside every candidate pair $\{i-1,i\}$. Choose any bond $j$ in the difference. The only possible sites are $j$ and $j+1$. If both occur, the four-symbol bridge proved above gives them opposite membership. Any single value or adjacent pair $01$ or $10$ occurs in a maximum independent pattern on an odd cycle of length at least three. Rotating that pattern realizes the specified positions. This argument concerns each primitive necklace separately; windows shared by different primitive necklaces still require one common value.

## Finite check

The companion enumerates primitive mask blocks, enumerates binary decorations modulo rotation, checks every assigned necklace and verifies every binary shift between selected words. It also checks that the two possible completions of a word always assign the same value. Run `python3 investigation/check_repeated_fibers.py 9 15 33` from the repository root. [Checker](check_repeated_fibers.py)

| Circular length $m$ | Repeated mask classes | Binary necklaces saturated | Selected incidences | Distinct selected words | Distinct words in $W$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 9 | 1 | 4 | 10 | 7 | 20 |
| 15 | 3 | 36 | 210 | 171 | 388 |
| 33 | 19 | 11,952 | 189,156 | 161,567 | 335,908 |
