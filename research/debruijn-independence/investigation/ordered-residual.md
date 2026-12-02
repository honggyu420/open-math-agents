# Removing the compulsory ordered pairs leaves one recurrent component

Let \(n=2h\ge6\) and consider binary words of length \(n\) with the simple de Bruijn adjacency. Number bits from 1 on the left. Call position \(i\) a descent if its two bits are 10. The [ordered-word theorem](universal-straight-transfer.md) says that every set attaining the conjectured upper bound can be oriented by reversal to contain
\[
 O=\{00,01,11\}^h\setminus\{0^a1^b:a,b\text{ odd},\ a+b=n\}.
\]
Exactly one of the two alternating words is selected, so the two orientations give equally many sharp sets.

**Reduction.** After taking \(O\), the words still available are exactly those with a descent at an odd position and a descent at an even position. Their induced graph splits into \(n-4\) isolated copies of \(K_{2,2}\) and, for \(n\ge8\), a single further weakly connected component \(G_n\) on
\[
 2^n-7\cdot3^{h-1}-3n+17
\]
words. Its unique nontrivial strongly connected component has
\[
 2^n-31\cdot3^{h-2}+7n-13
\]
words. The other strongly connected components are single vertices. At \(n=6\) only the two isolated squares occur.

Write \(U_n=(2^{n+1}-N_{n+1})/4+1\) for the simple necklace bound. For \(n\ge8\) the full conjecture at this order is equivalent to
\[
 \alpha(G_n)=U_n-(3^h-h)-2(n-4).
\]
This reduction preserves the entire extremal counting problem. When sharp sets exist, their number is **exactly \(2^{n-3}\) times the number of maximum independent sets of \(G_n\)**. In particular every normalized sharp simple set admits the same \(n-4\) disjoint two-for-two exchanges, without a special choice of witness.

## Which words remain

An ordered word has no odd-position descent. A monotone exception has a selected neighbor obtained by deleting its first zero and appending one. If a word has an odd-position descent and no even-position descent, shift in the direction retaining that descent, which becomes even, and choose the new outside bit to make the word ordered. This gives a nonmonotone member of \(O\). Conversely an odd-position descent excludes membership in \(O\), while an even-position descent is internal and survives either shift as an odd-position descent, excluding all neighbors from \(O\). The number of remaining words is
\[
 |R|=2^n-3^h-4\cdot3^{h-1}+(n+1),
\]
by inclusion-exclusion on the two descent parities. Omitting the even-position descents leaves the two exterior bits free.

## Directed paths in the residual graph

The three rotations of the periodic word \(100100\ldots\) give a directed cycle. Call a word right-accessible if it can reach this cycle by forward shifts staying in \(R\). Let \(j_o,j_e\) be the last odd and last even descent positions in the original word. Precisely the following words fail to be right-accessible:

1. \(j_o=1\). No forward shift stays in \(R\).
2. \(j_e=2\) and the last bit is zero. No path of two forward shifts stays in \(R\).

For the second assertion a new even descent would have to start at position \(n\) to replace the one at position 2 in time; the terminal zero prevents it. For the converse, extend the word to make new descents at positions \(n+s,n+s+3,n+s+6,\ldots\), eventually by repeating 100. Any \(s\ge1\) is possible by filling up to the first new descent with ones, and \(s=0\) is possible if the last bit is one. For even \(s\) it suffices to have \(j_e\ge s+1, j_o\ge s+4\). For odd \(s\) exchange the two subscripts. These bounds keep the last existing descent of each parity in view until its replacement enters. Subsequent descents of the same parity are only six sites apart, less than or equal to \(n-1\) for \(n\ge8\).

Outside the two exceptional cases, if \(j_e\ge6\), take \(s=1\) since \(j_o\ge3\). If \(j_e=2\), the last bit is one and \(j_o\ge5\) since descents cannot be adjacent, so take \(s=0\). If \(j_e=4\) and the last bit is one, again take \(s=0\): here \(j_o\ge7\) by nonadjacency and exclusion of 1. If \(j_e=4\) and the last bit is zero, take \(s=2\). This exhausts the possibilities.

Reversing and complementing the word gives the analogous test for left-accessibility, i.e. for a directed path *from* the periodic cycle to the word. The image periodic cycle is the period-three cycle with two ones. The two cycles communicate: in a succession of blocks \(10b\), choose the third bit freely. Descents stay exactly three sites apart, so switching those bits from constant zero to constant one or back joins both cycles. Thus all words accessible in both directions lie in a single strongly connected component. Every word failing one test has bounded path length in that direction and lies on no directed cycle.

There are \(3^{h-1}-(n-1)\) failures of the first right test: the first aligned pair is 10, later aligned pairs are ordered, and \(n-1\) words have no even descent. There are \(2\cdot3^{h-2}-2\) failures of the second test: the start bit is free, the pair at 2 is 10, other interior even-position pairs are ordered, and the last bit is zero. Two of these have no odd descent. The two failure classes are disjoint. Left failure has the same count.

A word failing both directions has its only descents at \(1,n-2\) or at \(2,n-1\). Indeed, two first-type failures require the unique odd descent to be at both ends, and two second-type failures would require the unique even descent to be both at 2 and at \(n-2\). The remaining pairings give the stated positions, and each such word passes all the required boundary-bit conditions for failure. They form exactly the four words
\[
 0v,\quad 1v,\quad v0,\quad v1,\qquad
 v=1\,0^a1^b\,0,\qquad a,b\ge1,\quad a+b=n-3.
\]
The first pair can only go forward to the second pair and cannot go backward; the second pair can only go backward to the first and cannot go forward. Different \(a\) yield disjoint squares. Every other word reaches or is reached from the recurrent component. Subtracting the failures gives both component sizes above. The same four-word description at \(n=6\) exhausts its eight residual words by counting.

An independent set of \(R\) can always be adjoined to \(O\), and every normalized sharp set arises this way. Each square contributes two words, chosen from either side, independently of everything else. This proves the reduction and multiplicity claims.

## Eliminating every word outside the recurrent component

After removing the recurrent component, each remaining weak component has at most 16 words. Thus the search for the full conjecture can fix an independent set on the recurrent words and optimize its extension by independent problems on at most 16 vertices each. Formally, after fixing \(B\) there, the optimum extension within \(R\) has size \(|B|+\sum_J\alpha(J-N(B))\), where \(J\) ranges over those small components.

Here are the details. A right failure of type 1 has no successors, and type 2 has only type-1 successors. Every type-2 word is of the form \(iv\), where \(v\) starts with 10, ends in zero, and has a descent of the opposite parity to the first. It lies in the four-word square \(iv,vj\) over both exterior bits. Both successors are type 1. Both type-2 words have no right-failing predecessors, and the type-1 successors have precisely these two predecessors. In the subgraph of right failures this is a whole square. All other type-1 words are isolated there. Reverse complementation gives the corresponding description on the left.

Outside the already isolated squares where both tests fail, any edge between the left and right failures must go from a left failure to a right failure. Write the edge as \(iz\to zj\). A left failure of type 1 followed by a right failure of type 2 would require the only even descent in \(z\) to be at both 2 and \(n-2\). The reversed case similarly requires incompatible odd positions. Two failures of type 1 force the isolated square already described. In the remaining case both are type 2, so \(i=1,j=0\), and \(z\) has descents exactly at 2 and \(n-3\). Hence
\[
 z=e\,1\,0^a1^b\,0\,f,\qquad a,b\ge1,\quad a+b=n-5,\quad e,f\in\{0,1\}.
\]
For fixed \(a,b\), fixing \(e\) and varying \(f\) gives the two outgoing words of one left square, while fixing \(f\) and varying \(e\) gives the two incoming words of one right square. These four cross edges join just two squares on each side. The two inner run lengths are recovered from each participating square, so different \((a,b)\) do not join. This gives exactly \(n-6\) components of size 16. Everything else outside the recurrent component is a square or an isolated vertex.

## Exact small multiplicities

At orders 4, 6, 8, and 10 the numbers of sharp simple sets of labeled words are respectively **2, 8, 4,096, and 157,856,825,344**. These are counts at already solved orders. At order 8 the 60-vertex component has independence number 29 and 128 maximizers. At order 10 it has independence number 216 and 1,233,256,448 maximizers.

The [component verifier](check_ordered_residual.py) builds the directed graph directly, checks both accessibility tests by graph search, and verifies the weak-component sizes. The [exact counter](count_ordered_maxima.py) counts normalized sharp sets by exhaustive Boolean recursion with component products. Its Boolean variables are the original word memberships; it counts each set once. On each nonconstant primitive circle adjacent selections are forbidden, and two distinct adjacent 00 pairs are forbidden. Since the period is odd, this forces precisely the maximum alternating pattern with one 00. It fixes \(O\), propagates unit constraints, equates literals forced by pairs of binary clauses, and branches on both values of a remaining variable. An isolated unassigned Boolean variable contributes a factor of two. Multiplying by two restores the reverse orientation.
