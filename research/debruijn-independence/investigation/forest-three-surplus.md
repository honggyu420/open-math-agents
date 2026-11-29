# A simultaneous repair on three-surplus ballot forests

Let $n=2h\ge6$ and $m=n+1$. Write $C_j=\binom{2j}{j}/(j+1)$ for the Catalan numbers. There is an independent set on the full binary de Bruijn graph with all of the following properties.

* Every odd necklace contributes at least as many selections as in the ordinary ballot construction. Every primitive-imbalance-one necklace stays sharp.
* At total height $+3$ or $-3$, a primitive circle becomes sharp exactly when at least two of its three unmatched majority symbols are consecutive. Their number in each sign is $C_h-C_{h-1}$, an asymptotic fraction $3/4$ of that sign's primitive circles.
* The full independent set has $2^{n-1}-\tfrac12\binom n h+2C_h-3C_{h-1}$ words in either loop convention. The construction leaves a positive proportion of the next layer unresolved.

Height increases by one at a 1 and decreases by one at a 0. Color a length-$(n-1)$ context by its minimum prefix height modulo two, including the empty prefix. Use the directed cut from 0 to 1. Its contribution on an odd necklace of primitive period $d$ and absolute primitive imbalance $r$ is $(d-r)/2$. Its globally monochromatic arcs are exactly the $n$-words with every nonempty prefix strictly positive or every nonempty suffix strictly negative. Thus going from three monochromatic arcs to one is precisely the improvement needed at primitive imbalance three. [Ballot construction](ballot-words.md)

## Two types of flip

For every Dyck word $D$ of length $n-2$ flip both contexts $p=1D$ and $q=D0$. A Dyck word is balanced and has no negative prefix. Here $D$ is nonempty and starts in 1 and ends in 0. At $p$ the monochromatic incidences are $1p,p1$, and at $q$ they are $0q,q0$. The common arc $p0=1q$ is bichromatic. Two distinct positive contexts $p$ cannot be adjacent. A shift preserving their height one would have to be rotation, and each height-one circle has just one strictly positive starting position. The negative case follows by reverse complementation. A shift from a positive to a negative context must be $1D\longrightarrow D0$, and a shift in the other direction would need a negative context beginning in 0, which none does. Thus these pairs have no other shared arc.

At a particular occurrence around a primitive circle, changing one context adds one selection if both adjacent arcs had equal colors, loses one if both were bichromatic, and otherwise preserves the count. A single $p$ gains on the completion $1p1$ and loses on $0p0$. A single $q$ gains on $0q0$ and loses on $1q1$. When both are flipped, their common bichromatic arc stays bichromatic. Relative to adding the individual changes, this restores one selection on each occurrence of that arc. Its only two circular completions are $0p0$ and $1p0$, the second being a rotation of $1q1$. This repairs both potential losses. Counting occurrences in their true periods therefore shows no circle loses. Each pair gains one cut word globally, since the total number of bichromatic arcs increases by two and the directed graph has equal in-degree and out-degree at each context.

For the second type, consider strictly positive contexts $w$ of height three. Write their canonical parenthesis factorization as
$$
                  w=1D_1\,1D_2\,1D_3,
$$
where the three displayed ones are unmatched and the intervening $D_i$ are Dyck words. Indeed, circular cancellation of 10 leaves three unmatched ones. A rotation starting at one stays strictly positive; starting at a matched opening eventually returns to its starting height, and starting at zero fails immediately. Conversely any ordered triple gives precisely such a linear context. Flip every such $w$ with **nonempty $D_1$**, and flip its reverse complement.

Two of these positive contexts cannot be adjacent. At fixed height a possible shift is rotation, and the rotation by one can start at another unmatched one only when $D_1$ is empty. A height-three context can meet a height-one $p$ from the first prescription only along $w\longrightarrow p$ (the reverse direction would have to depart with 0). This would make $w$ begin with two consecutive unmatched ones: writing $p=w[2:]0$ with the initial symbol of $w$ removed, strict positivity of $p$ forces every prefix of $w$ past its first symbol to reach height at least two. Nonempty $D_1$ excludes this. Height differences rule out contact with the other signs, and reverse complementation supplies all negative cases.

At each flipped positive $w$ both outgoing arcs $w0,w1$ and the incoming arc $1w$ are strictly positive. The incoming $0w$ starts with a negative step and ends positive, so it is bichromatic. Each occurrence of $w$ therefore preserves or improves its circle. It gains one precisely for a completion $1wb$ with $b=0$ or 1. The respective total heights are three and five. The negative moves have the reverse-complemented description. Each such flip gains one cut word globally.

## The exact repaired class

At positive total height three, the gain from a pair is precisely on $1p1$, the circle $111D$ read cyclically. These are exactly the circles with three consecutive unmatched ones. A free flip at $w$ gains at this height precisely on $1w0$. Its initial two ones are consecutive unmatched ones: since $w$ is strictly positive and ends at three, the first one remains unmatched, and so do the first two unmatched ones in $w$, since the final zero pairs with the third. The Dyck block following that pair is $D_1$ and is nonempty. The preceding bit is zero. Hence this is an isolated consecutive pair. Conversely start any three-surplus circle with such an isolated pair at its first unmatched one. The last bit is zero since the Dyck block before the pair is nonempty. After the first one and before that final zero the remaining context is strictly positive of height three, and its first Dyck block is nonempty. It is precisely a free flip.

All circles just identified are primitive because a proper repetition at total height three would repeat an identical Dyck block three times. A nonempty block can never give adjacent unmatched ones there. Other primitive height-three circles receive no improvement by the completion analysis. Reflection gives the negative theorem.

Put $C(z)=\sum_{j\ge0} C_jz^j=1+zC(z)^2$. For a circle of length $m$ the triples have total semilength $h-1$. Triples with at least one empty block have three distinct rotations because $h-1>0$. Their number up to rotation is
$$
 [z^{h-1}]\frac{C(z)^3-(C(z)-1)^3}{3}=C_h-C_{h-1}.
$$
The number of primitive circles at positive total height three is
$$
 \frac{1}{m}\left(\binom m{(m+3)/2}
 -\mathbf1_{3\mid m}\binom{m/3}{(m/3+1)/2}\right)\sim C_h.
$$
Each proper repeat must be triple of a height-one primitive period. The limiting fraction follows from $C_{h-1}/C_h\to1/4$.

There are $C_{h-1}$ paired moves. The positive free contexts have three blocks with total semilength $h-2$ and first block nonempty, giving $[z^{h-2}](C(z)-1)C(z)^2=C_h-2C_{h-1}$. The negative side contributes the same number. Adding the cut gains gives the formula in the statement.

The checker constructs the flips, verifies every odd necklace individually and tests the precise adjacent-unmatched criterion in both signs. [Verification program](forest-three-check.py)
