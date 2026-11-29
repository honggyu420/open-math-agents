# When a sharp set must contain the whole coordinatewise order

Let $n=2h\ge4$. Interleave $h$-bit words $u,v$ as $I(u,v)=u_1v_1\cdots u_hv_h$. Denote the pairs $00,01,11$ by $A,B,C$, respectively. Thus words over $A,B,C$ are exactly the $I(u,v)$ with $u\le v$ coordinatewise. The $h$ words $A^i B C^{h-i-1}$ are called exceptions here: they have the form $0^{2i+1}1^{n-2i-1}$ and are excluded from every sharp simple-graph set by their paired neighbors. All other coordinatewise ordered words together form an independent set of size $3^h-h$. [Construction](parity-position-subcubes.md)

**Unconditional forcing.** Normalize a sharp simple-graph set $S$ by reversal so that it contains $(01)^h$. It contains every nonexceptional word over $A,B,C$ in which all occurrences of $C$ precede all occurrences of $B$, ignoring $A$. This explicitly prescribes $(h+2)2^{h-1}-1$ selected words. Reversing and complementing gives another family with the same orientation. These assertions use the [endpoint theorem](first-endpoint.md).

**Exact characterization.** For any sharp simple-graph set $S$, the following three conditions are equivalent, with orientation as written:

1. Toggling the $n+1$ words $0^{n-t}1^t$, $0\le t\le n$, yields an independent set with constant loops retained.
2. $S$ contains every nonexceptional word having exactly one $B$ and all other pairs $A$ or $C$.
3. $S$ contains every nonexceptional word over $A,B,C$, including words with arbitrarily many $B$'s.

The reversed orientation has the corresponding statement with the opposite comparisons. The implication from condition 2 to 1 is the [one-mixed-pair transfer theorem](../paired-words.md#a-sufficient-condition-for-changing-the-loop-convention); condition 3 implies 2 immediately. Below we prove the converse from 1 all the way to 3. The [four-run induction](universal-straight-transfer.md) proves that condition 1 holds for every normalized sharp simple set. The equivalence therefore gives the full coordinatewise inclusion at every even order.

## Removing a pair when the first nonzero pair is 11

For a word containing $B$ or $C$, write $w=A^p z A^q$ with $z$ beginning and ending in a nonzero pair. Suppose first that $z$ begins with $C$. Regard $z$ itself as a binary string $s$ and use the circle $s0^L$ with $L=2p+2q+1$. Omitting the first 1 of $s$ gives a window whose successor, after removing the other initial 1 and appending zero, is the word obtained by deleting the first pair of $z$ and attaching $A^{p+q+1}$ at the end. Omitting the last 1 gives a window with predecessor $A^{p+q+1}$ followed by $z$ without its final pair. Both new words are coordinatewise ordered and have fewer ones. The first ends in $A$; the second begins with zero pairs followed by $C$, unless it is all zero. Neither is exceptional. Both are distinct shift-neighbors of the respective windows; the latter still contain at least one 1 and at least one 0.

Whenever these two new words are selected, the omissions at the first and last ones of $s$ are both unselected. The arc between them across the zeros has even length $L+1$, so it alternates throughout. An arc across one zero run has length at most the primitive period, and in this even-length case it cannot equal an odd primitive period. Omitting zero $2q+1$ gives $w$, hence $w$ is selected.

This proves unconditional forcing by induction on the number of ones. When all $C$'s precede all $B$'s, both smaller words preserve that order. If the first nonzero pair is $B$, there are no $C$'s, and the [same-position-parity theorem](parity-position-subcubes.md) selects the word unless it is $A^{h-1}B$. The all-zero word is selected. To count the family, choose the $j$ non-$A$ positions and the number of initial $C$'s in their induced order. Summing $(j+1)\binom hj$ gives $(h+2)2^{h-1}$, and exactly one exception lies in this family.

## Removing a pair when the first nonzero pair is 01

Assume condition 1. The [straight-path criterion](rail-rigidity.md#reading-the-two-flip-tests-from-two-block-necklaces) puts the unique equal-membership edge at the **first two** positions of every even zero run of a two-block circle, with zero positions numbered in reading order. Thus, in a word $0^a1^t0^b$ with $t$ odd and $a$ odd, $b$ even, the word is selected whenever $b\ge2$: it omits zero $b+1$, an odd index at least three, in that even run. For $b=0$ the word is exceptional. In a two-block window with trailing exactly one zero and the same odd $t$, the omitted zero has index two and the word is absent.

Proceed by induction on the total number of ones in a nonexceptional ordered word. All-$A$ and all-paired words are already selected. The previous section handles $z$ beginning with $C$. Otherwise $z=Bz'$. Write $w=0^{2p+1}s0^{2q}$ where $s=1z'$ and $L=2p+2q+2$ is the length of the closing zero run in $s0^L$. If $z'$ is empty, $w$ is a two-block window already treated.

Write $z'=ND$ with $D\in\{B,C\}$ the final nonzero pair. Omitting the first one of $s$ gives $z'0^L$, a nonexceptional ordered word with fewer ones, hence selected. Omitting the last one gives $0^L$ followed by $s$ with its last bit removed. A predecessor of this latter window is $A^{L/2} B N$, formed by prepending zero and dropping its last bit. This predecessor has fewer ones and is nonexceptional unless $N=C^j$ for some $j\ge0$. In the nonexceptional case it is a distinct selected neighbor, so the last-one omission is unselected.

There are two remaining cases. When $N=C^j$ and $D=C$, $w$ itself is a two-block window as above. When $N=C^j$ and $D=B$, the last-one omission is $0^L1^{2j+1}0$, known to be absent by the index-two test. Thus in every unfinished case the arc from the last one through $L$ zeros to the first one has memberships $0,1$ at odd distance $L+1$. It alternates. Omitting zero $2q+1$ again gives the selected word $w$. This proves condition 3 and completes the equivalence.

[Finite checks for both inclusions, all ordered words and the direction of the transfer](check_subcubes.py)

## Checking all sharp sets of a given order

One can test whether every sharp set has the straight transfer without enumerating sharp sets or finding a single full certificate. It suffices to derive that
$$
R_t=0^{n-t-1}1^t0
$$
is absent for each odd $1\le t\le n-3$. These are the index-two tests on the even zero runs. The test at $t=n-1$ has a zero run of length two and holds automatically. Applying the same result to the reverse-complemented set covers the even one runs, since reverse complementation preserves the normalized orientation. The straight-path criterion then gives condition 1.

The [finite checker](check_two_run_transfer.py) begins with the two unconditional ordered families above, the [one-mixed-pair theorem](one-mixed.md), and all their shift exclusions. It uses every $(n+1)$-circle with one or two runs of ones. They are primitive since a repetition factor would divide both the odd length and the number of one-runs. For each circle, retain the $n+1$ possible maximum patterns. Each previously forced membership removes incompatible patterns. Whenever all surviving patterns agree at a position, propagate that membership to the other circles. Each deduction is necessary for every sharp set, regardless of existence. A run only reports success after deducing all the required absences.

This establishes the inclusion of all $3^{n/2}-n/2$ ordered words in every normalized sharp simple set at **every even order from 4 through 64**. At order 64 the deduction used 20,896 circles and fixed 659,746 individual memberships. It also gives a sharp loop-retained partner at distance $n+1$ for every such set there. The implication remains meaningful at orders with no known extremizer: it restricts what a certificate could look like without proving its existence.
