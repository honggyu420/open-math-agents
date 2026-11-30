# A Catalan obstruction to choosing the Dyck-gap cutoff locally

Allow each context separately to use its ordinary ballot color, its odd-cluster color, or the color it would get from the [long-gap rule](forest-long-gaps.md) at any cutoff $K$. A context can inspect the entire word before choosing; no uniformity between two contexts is required. This includes any way of combining the cutoff predictions that returns their common value when they all agree.

**Theorem.** At every even order $n=12+2t$, no such adaptive coloring keeps all primitive-imbalance-one necklaces sharp while also attaining every two-long-gap family. In fact any coloring that does both has to use colors unavailable in this portfolio at at least $C_t$ distinct contexts, where $C_t$ is the $t$th Catalan number.

## Five unanimous pins

Write $D$ for any Dyck word with $2t$ letters. An empty $D$ is allowed when $t=0$. In a context $u$, use the stack matching to find the surviving ones in linear order. Let $b$ be the zero-based position of the first surviving one, and let $(g_1,\ldots,g_s)$ list the numbers of letters after each such one up to the next surviving one or the end. If none survives we use a dash. A suffix is strictly positive precisely when it starts at a surviving one. Thus the long-gap flip can occur on this orientation only if $b\le K$ and the first $g_j>K$ is at an odd index, numbered from one. Test reverse complementation by the same rule. All cutoffs are even in the table; the gaps are even.

| Context | Ballot color | $(b;g_1,\ldots,g_s)$ | Reverse-complement data |
|---|---:|---|---|
| $P=11100D101001$ | 0 | $(10+2t;0)$ | — |
| $Q=00D101001001$ | 0 | $(10+2t;0)$ | $(1;2,4+2t,0,0)$ |
| $A=10111100D101$ | 0 | $(2;0,6+2t,0)$ | — |
| $B=10010100D101$ | 0 | $(10+2t;0)$ | $(3+2t;4,2)$ |
| $C=0001100D1010$ | 1 | — | $(8+2t;0,0,0)$ |

Direct stack cancellation gives the table. Inserting a Dyck word is neutral for the list of unmatched letters and increases just the index or gap that contains it by $2t$. None of the displayed orientations can flip, and none begins at a surviving letter, which also excludes an odd-cluster flip. These five bits are therefore unanimous.

## The conflicting implications

Consider three circular words of length $m=n+1$:
$$
 W_1=00D10100101111,\qquad
 W_2=0010010100D101,\qquad
 W_3=0001100D101001 .
$$
Their signed surpluses are $+1,-3,-3$. The gap multisets of the last two, read after reverse complementation, are $\{4+2t,4,2\}$ and $\{8+2t,2,0\}$. They have exactly two long gaps at $K=2$ and $K=0$, respectively. They are primitive, since a triple repeat at surplus three would give three equal gaps.

A sharp directed-cut coloring on a primitive odd circle has just one pair of equal consecutive colors. If a fixed anchor context has color $c$, the arc whose start is $j$ steps after the anchor **cannot** have both ends of color $1\mathbin\oplus (j\bmod2)\mathbin\oplus c$. Indeed after xoring the color sequence with step parity and $c$, it has to pass monotonically from 0 at the anchor to 1 after one traversal. The forbidden pair would give a downward step.

Put $X=1100D1010010$ and $Y=100D10100100$. The following arcs are read in either order; the distance is measured to the arc's actual starting context.

| Circle | Anchor | Steps to arc | End contexts | Forbidden common color |
|---|---|---:|---|---:|
| $W_1$ | $A$ | 3 | $P,X$ | 0 |
| $W_2$ | $B$ | 5 | $Q,Y$ | 0 |
| $W_3$ | $C$ | 3 | $X,Y$ | 1 |

The distances are unchanged for every $D$, as none of these short walks crosses the inserted block's interior. Since $P=Q=0$, the first two rows force $X=Y=1$. The third forbids this. For this $D$ at least one of the five unanimous pins must be broken. The five templates begin with the distinct prefixes $11100$, $001$, $10111100$, $10010100$, and $000$, respectively, including for the empty block. Each template is injective in $D$. Thus the five-pin sets are disjoint as $D$ varies, proving the Catalan count. These circles avoid constant contexts, so splitting the constants cannot fix the conflict.

The obstruction concerns the stated portfolio. The [Dyck-core bridge](forest-dyck-bridges.md) illustrates how context information beyond one cutoff can make new repairs. [Independent finite checks](forest-adaptive-check.py)

## Independent scan distances and arbitrary gap classifications

A broader hierarchy also fails. Permit either color whenever some nonempty Dyck block follows an odd-indexed unmatched one in the linear context or its reverse complement. Otherwise permit the ballot color and the odd-cluster color. This relaxation includes choosing the scan distance independently of the cutoff, choosing an arbitrary context-dependent set of nonempty Dyck words as the long gaps, and using the parity of the first such gap after the first surviving one. Even a previously rejected identical gap can be passed over in this relaxation.

At order 12 the following five primitive circles have no common sharp coloring in this larger class. Their individual numbers of permitted sharp colorings are shown.

| Circle | Sorted Dyck gap lengths | Permitted sharp patterns |
|---|---|---:|
| 0000101011011 | 12 | 4 |
| 0000101101011 | 12 | 2 |
| 0011101011011 | 6, 4, 0 | 11 |
| 0011101101011 | 8, 2, 0 | 10 |
| 0101101011011 | 4, 4, 2 | 10 |

The first two already belong to the primitive-imbalance-one class; each of the other three belongs to a family with exactly two long gaps. This is a finite combinatorial certificate: for each circle, enumerate its 26 potential sharp patterns by choosing the unique equal edge and its color. Delete patterns violating a context domain or assigning two colors to the same context. Test the $4\cdot2\cdot11\cdot10\cdot10=8{,}800$ remaining tuples for equal assignments on shared contexts. Zero pass. Each choice of four of the five circles does admit a joint assignment. The [verifier](forest-hierarchy-check.py) also includes a four-circle obstruction at order ten to covering the full primitive-surplus-one and three layers. This finite result does not depend on a SAT solver.

## The two-gap families in isolation

Even without requiring imbalance-one sharpness, assigning each necklace its own cutoff that certifies exactly two long gaps cannot glue the resulting *prescribed patterns*. For every $n=12+2t$, the words
$$
       0^{7+2t}101001,\qquad 0^{3+2t}1010010011
$$
give two negative-surplus circles. In the first the nonzero gap lengths after reverse complementation are $4,2$, with $5+2t$ empty gaps. In the second the nonzero lengths are $4,4,2$, with $2t$ empty gaps. The only allowed two-gap cutoffs are zero and two respectively. At the shared context $u=0^{3+2t}10100100$ there are no positive unmatched ones in $u$ itself. Its reversed complement starts at its first unmatched one and has gap list $(2,4,0,\ldots,0)$. Thus the zero-cutoff rule flips this context and the two-cutoff rule leaves it alone. The two individually prescribed patterns disagree.

This last example leaves open the possibility of choosing different sharp phases on those circles. It is the preceding five-pin theorem that rules out *all* choices within the adaptive portfolio when the imbalance-one circles must also stay sharp.
