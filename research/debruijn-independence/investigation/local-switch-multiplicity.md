# How many sharp cuts can coexist?

Put \(m=n+1\) with even \(n\ge6\), and define
\[
 L_m=\varphi(m)+4\,\mathbf1_{3\mid m}\varphi(m/3).
\]
The second summand is understood to be zero when \(3\nmid m\). If the necklace bound is attained in the loop-retained graph, it is attained by at least
\[
 2^{\lceil(L_m-4)/12\rceil}
\]
different independent sets of labeled binary words. At circumference \(m=3g\) the stronger lower bound \(2^{\lceil(2^g-4)/(2(g+3))\rceil}\) holds for odd \(g\ge3\). At prime circumference this gives at least \(2^{\lceil(m-5)/12\rceil}\). The result is conditional on existence at that order. For the simple graph the order-20 certificate gives an unconditional family of at least \(2^{12128}\) maximum independent sets. Below, a single switch exchanges two words for two others.

## Local structure of a sharp coloring

An independent set of length-\(n\) words extends to a directed cut on length-\((n-1)\) contexts. Color the starting contexts of selected arcs 0 and their ending contexts 1, then choose either color on unused contexts. Independence makes the requirements consistent. At the bound, all arcs from 0 to 1 are already in the set. Write \(c\) for the coloring and \(F(w)\) for the indicator that the prefix and suffix contexts of \(w\) have equal colors.

On a binary circle of circumference \(m\) and least period \(p\), the cut takes at most \((p-1)/2\) positions per period. Summing this inequality over necklaces gives the necklace bound (each word occurs on its two one-letter completions, counted once each per period). At equality every circle attains its individual bound. Going round the period, the counts of transitions from 0 to 1 and from 1 to 0 agree. Thus precisely one position per period is monochromatic. In particular, if two consecutive monochromatic arcs exist, their common completion must be constant, so they are the very same constant loop.

Let \(d=n-2\). At each length-\(d\) core \(u\) the four entries \(F(iuj)\) compare the two *row* colors \(c(iu)\) with the two *column* colors \(c(uj)\). The table is empty, full, diagonal (either of the two diagonals), or a pair in a single row or column. Call the last case a star. Write \(D(u)\) for the diagonal indicator and \(S,Q\) for the counts of stars and full tables.

**Descent by two bits.** There is a binary function \(H\) on length-\((d-2)\) words, zero on the two constant words, such that
\[
 D_0(ivj)=H(v)+\mathbf1_{ivj=0^d}+\mathbf1_{ivj=1^d},
 \qquad \|D-D_0\|_1\le S.
\]

To see this, set \(a(u)=c(0u)\mathbin\oplus c(1u)\) and \(b(u)=c(u0)\mathbin\oplus c(u1)\). Both are 1 on diagonals. Exactly one is 1 on a star, and neither is 1 elsewhere. At each length-\((d-1)\) word \(z\), the XOR of \(a(z0),a(z1)\) equals that of \(b(0z),b(1z)\): both give the XOR of the four colors \(c(izj)\). Regard the marked \(D\) words as arcs from prefix to suffix on length-\((d-1)\) contexts. The number of vertices of odd incidence degree is at most \(S\), since each star perturbs just one of the parity equations.

Two consecutive diagonals would supply consecutive monochromatic arcs: take the marked entry of the first ending at the shared length-\((d+1)\) context and that of the second starting there. Only a constant loop can repeat. Also the two constant cores are diagonal: their constant-loop entry is marked, its two adjacent table entries must be unmarked, and the equality table forces the opposite entry to be marked. The constant loops in the \(D\)-graph are therefore isolated. At every other nonempty vertex all marked arcs are incoming or all are outgoing.

Group the \(D\)-arcs by their middle word \(v\) of length \(d-2\). Arcs in different groups cannot share a nonempty vertex: at a source the suffix of the vertex fixes the group, and at a sink its prefix does. For nonconstant \(v\) the four potential arcs form a bipartite square with four distinct vertices. Rounding the chosen subset to empty or full costs at most the number of its odd-degree vertices, as is checked on subsets with 0, 1, 2, 3, or 4 edges. At a constant \(v\), only its isolated loop and possibly the opposite edge can occur; removing that opposite edge costs one and its endpoints have odd degree. Summing the costs proves the descent.

## A Fourier constraint forces switches

Mark every position in the physical \(m\)-circle except three consecutive sites; let \(A\) denote this marked support. The sum of \(F\) over all omissions of a circle \(X\) equals its stabilizer size \(s(X)\). Taking the normalized Walsh coefficient at \(A\), then multiplying by \(2^n\), gives a sum of three unnormalized coefficients of \(F\), one for each unmarked omission. These three coefficients sum to \(L_m\). Indeed a rotation with \(g=\gcd(r,m)\) contributes \(2^{g-1}\) if all its residue classes contain an even number of marked positions and contributes zero otherwise. Since each class has odd size, each needs an odd number of the three consecutive unmarked positions. Exactly \(g=1\), and also \(g=3\) when it divides \(m\), qualify. The number of rotations for a given \(g\) is \(\varphi(m/g)\). This is the [necklace trace identity](necklace-walsh-trace.md) specialized to a three-site gap.

For either end omission exactly one of the two exterior letters of \(iuj\) is marked. Empty, full and diagonal tables contribute zero. Each star contributes at most 2 in absolute value to just one of the two end omissions. Their combined contribution has magnitude at most \(2S\). For the middle omission neither exterior letter is marked and the entire core is marked. The coefficient is
\[
 \sum_u(-1)^{|u|}\bigl(2D(u)+2\mathbf1_{\rm star}(u)+4\mathbf1_{\rm full}(u)\bigr),
\]
where \(|u|\) is Hamming weight. The signed sum of \(D_0\) is 2: the \(H\)-term cancels on each full square, and both constant cores have even weight. Replacing \(D\) by \(D_0\) costs at most \(S\) in its signed sum. Consequently
\[
 L_m-4\le 6S+4Q.
\]
In particular a sharp coloring cannot have exactly two 1s among its four incident context colors at every core. That local balance would allow only empty and diagonal tables. For odd \(m\ge7\), \(L_m>4\) (the only positive odd integers with totient at most 4 are 1, 3 and 5).

## A larger divisor forces exponentially many local choices

For any proper divisor \(g\ge3\) of \(m\), put
\[
 B_{m,g}=\sum_{h\mid g}2^{h-1}\varphi(m/h).
\]
Then every sharp coloring satisfies
\[
 B_{m,g}-4\le (g+3)S+4Q.
\]
In particular at circumference \(m=3g\) it has at least \((2^g-4)/(g+3)\) star or full tables. This is exponential in the order.

To prove the inequality, partition the interval of residues \(0,\ldots,g-1\) into one triple followed by pairs. Lift the first, third, fifth and subsequent odd-numbered chunks to their original positions in the physical circle. Lift the remaining chunks by adding \(g\). Use the lifted sites as holes and take their complement for the Walsh support. There are at least three sectors of size \(g\). The lifted chunks are separated: adjacent chunks use different sectors, the first chunk starts in sector zero, and the last sector is empty. Hence the hole runs have lengths 2 and 3, with exactly one triple. Their number is \(t=(g-1)/2\).

Every residue mod \(g\) contains one hole. For \(h\mid g\), each residue mod \(h\) contains the odd number \(g/h\) of holes. All rotations with gcd \(h\) contribute to the trace, so the sum of the unnormalized coefficients is at least \(B_{m,g}\). All other rotation contributions are nonnegative. At the center of the triple neither exterior bit is marked. The character on the core now has some unmarked interior bits, but both its first and last sites (at distance two from the omission) are marked since the triple is an entire run. The \(H\)-term of \(D_0\) still cancels and its two constant terms add to 2 since the marked support has even size. The center coefficient differs from 4 by at most \(4S+4Q\), as before. At the \(2t\) ends just one exterior letter is marked. A star contributes at most 2 at one end of each run, for an absolute total at most \(2tS\). Adding the bounds proves the inequality.

## Independent switches

The center of a star is a context with both incident arcs on one side monochromatic. A full table gives four such contexts. These are all distinct: a context's two incoming arcs lie in one table, as do its two outgoing arcs, and monochromatic arcs on both sides would have to be the isolated constant loop. In particular a full table has no repeated context. There are exactly \(T=S+4Q\) such contexts. Toggling the color at one interchanges two monochromatic and two bichromatic arcs.

Call a context productive if both predecessors have color 0 and both successors have color 1. At a productive context a toggle exchanges two selected arcs for the other two. Each of the \(T\) contexts is productive in exactly one of \(c\) and \(1-c\). The inverse coloring also attains the bound because the graph is balanced in-degree by out-degree. Choose the orientation with at least half the contexts productive. All productive contexts are pairwise nonadjacent. In fact, an arc between productive contexts would have to go from color 0 to color 1. Flipping both endpoints separately would preserve the number of bichromatic arcs for each individual flip starting from the original coloring. Flipping both together would strictly increase it: each joining arc was bichromatic and is counted as lost twice in the sum of individual gains, yet remains bichromatic after the double flip. This contradicts optimality, since half the bichromatic arcs form the directed cut. Their incident arcs are therefore disjoint. Toggling any subset preserves the cut size and makes distinct selections, proving the stated bound. Using the divisor estimate gives at least
\[
 2^{\left\lceil (B_{m,g}-4)/(2(g+3))\right\rceil}
\]
different sharp loop-retained sets. In particular, whenever a sharp set exists at \(m=3g\), there are at least \(2^{\lceil(2^g-4)/(2(g+3))\rceil}\) such sets. Along these orders the conditional multiplicity is doubly exponential.

## A family in the simple graph

Use the stored [order-20 coloring](../certificates/fixed-axis-20.colors.gz), with the first physical bit in the least significant position. Its directed cut from 0 to 1 has a known [straight transfer](../loop-transfer.md) to a sharp simple independent set by toggling the monotone words \(0^{n-t}1^t\), \(0\le t\le n\). Protect these words and every one of their neighbors against changes. All 12,128 productive contexts have their incident arcs outside the protected set. The four-word exchanges on these contexts can be made in any combination. The resulting loop-retained cut is independent. The same transfer is valid for each combination because all incidences with the transferred words have their original memberships. The choices yield at least \(2^{12128}\) distinct simple maximum sets and as many loop-retained maximum sets at order 20.

The [standalone integer verifier](check_local_multiplicity.py) checks the sharp cardinality, lower-level incidence parity, Fourier coefficients, and all switch supports against the stored colorings. It also checks independence directly at both opposite corners of the simple-set family. Reproduce with `python3 investigation/check_local_multiplicity.py`.

| Order | Stars | Full tables | Rail-preserving independent switches |
| ---: | ---: | ---: | ---: |
| 6 | 2 | 0 | 2 |
| 8 | 8 | 1 | 8 |
| 10 | 34 | 0 | 28 |
| 12 | 120 | 0 | 94 |
| 14 | 440 | 2 | 258 |
| 16 | 1,292 | 184 | 1,174 |
| 18 | 5,888 | 79 | 3,246 |
| 20 | 19,216 | 1,502 | 12,128 |
