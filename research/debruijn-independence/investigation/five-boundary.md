# Exact independence for words with at most four ones

**Theorem.** For every positive even word length $n$, let $P(n)=n^2(n^2-3n+14)/48$. The binary de Bruijn graph induced by words having at most four ones has independence number $P(n)+1$ with self-loops deleted and $P(n)$ with loops retained. On words having one to four ones, both maxima are $P(n)$. Interchanging zero and one gives the corresponding statements at the other end of the weight range.

For instance, at order 30 there are 31,931 allowed words with at most four ones. An independent set can contain 15,451 of them in the simple graph, or 15,450 with loops retained. At order 36 the two maxima are 32,455 and 32,454.

**Upper bound.** For $n\ge6$, set $m=n+1$. Complete each word of weight one or two to length $m$ and weight two, and each word of weight three or four to length $m$ and weight four. The resulting necklaces partition these vertices into odd cycles. Each cycle has full period $m$, since a repetition count would divide both $m$ and the number of ones. There are $(\binom m2+\binom m4)/m$ cycles, each contributing at most $(m-1)/2$ selected vertices. Multiplication and simplification give $P(n)$. The only extra vertex at weight zero is the constant word, which can add at most one in the simple graph.

**Construction.** Give each length-$(n-1)$ context a bit color. Select each nonconstant word whose prefix has color zero and whose suffix has color one. Split the all-zero context into incoming color zero and outgoing color one, so that neither nonconstant neighbor of the zero word is selected. Include the zero word itself in the simple graph. This defines an independent set for any consistent choice of colors. Its maximum size follows by ensuring the required alternating pattern on each of the two families of necklaces in the upper bound. [Cut and necklace counting lemma](necklace-matchings.md)

Use the weight-one and repaired weight-two placements from the [three-layer proof](three-layers.md). For three ones write $(a,b,c)$ for the positive cyclic distances beginning with a gap required to contain an insertion. Replace that gap by $(q,a-q)$. Take $q$ from the following list, then clip it to the interval $[1,a-1]$.

| Condition in order of application | Value before clipping |
| --- | --- |
| $a,b$ even and $b<c<a$ | $a-1$ |
| $a,b$ even otherwise | $a-2$ |
| $a$ even and $b=1$ | $2$ if $a\le c$, otherwise $1$ |
| $a$ even, $b\ge3$ odd and $b>a$ | $a-\lfloor(b+c)/2\rfloor$ |
| Remaining even $a$ | $2$ |
| $a$ odd and $c=1$ | $a-2$ |
| Remaining odd $a$ with $a=b$ | $a-c-1$ |
| Remaining odd $a$ with $a<b$ | $a-c+1$ |
| Remaining odd $a$ with $a>b$ | $b+1$ |

Within a run, colors alternate along its path except for a single equal-color edge if the run needs an insertion. Its position is the choice $q$. Thus moving the insertion preserves both endpoint colors and every lower-weight constraint. Different paths of the same weight have disjoint interiors.

**Fourth-layer identity.** On every positive quadruple $(a,b,c,d)$ of odd sum $m\ge7$, the number of matching edges already received from weight three plus the number of upward runs required by the endpoint colors is exactly one. Here is its complete arithmetic test. Denote the repaired third-layer run demand by $D(a,b,c)$, as computed in the [three-layer proof](three-layers.md). A lower edge at the boundary of $a,b$ is present precisely when $D(a+b,c,d)=1$ and $q(a+b,c,d)=a$. For a gap $a\ge2$ its upward requirement is the parity of $a-1$ plus the colors at these two triples of one positions.
$$
(a-1,a+b-1,a+b+c-1),\qquad (b,b+c,b+c+d).
$$
A unit gap has no upward run. Sum the lower indicator and the upward requirement over the four cyclic rotations. Each candidate edge or nonempty run appears once, since every four-ones necklace has full period.

For clarity, the color at positions $i<j<k$ is found along the path starting at the context with its two ones at $(A-1,A+B-1)$, where $B=j-i$, $C=k-j$, $A=m-B-C$. Travel $s=A-1-i$ edges. The resulting color equals the starting color plus $s$ plus the indicator that $D(A,B,C)=1$ and $q(A,B,C)\le s$, all modulo two. The two-one starting color is obtained by the same path integration using the repaired two-one placement. This expresses every summand using linear integer inequalities, parity, and division by two.

The [symbolic checker](certify_gap_rule.py) asserts that four positive integers of odd sum at least seven violate the identity. Z3 and cvc5 independently returned `unsat` on the unbounded query. This is the computer-assisted step of the proof. To replay, run the following commands in this directory with Python, the `z3-solver` package and cvc5 available.

```sh
python certify_gap_rule.py
python certify_gap_rule.py --smt2 fourth.smt2
cvc5 fourth.smt2
```

When a fourth-layer necklace already has a lower edge, all its upward runs are empty. Otherwise it has exactly one required run. Choose its first possible insertion position. Integrating along each path now consistently assigns every weight-four context its color. Consequently every weight-four necklace and every ordinary weight-two necklace has one equal-color edge. The weight-two necklace with adjacent ones has its prescribed zero equal-color edges and one visit to the split zero context. In all cases the cut selects exactly $(m-1)/2$ positions by the counting lemma. The selected words of weights one to four attain $P(n)$; including the zero word gives the simple maximum. No weight-five incidence condition is used.

The order-two and order-four cases can be checked directly. In order two the simple set $\{00,11\}$ and the singleton $\{01\}$ give the claims. At order four the ordinary necklace upper bound is seven with self-loops deleted and six with them retained. In integer word notation, $\{0,2,3,10,11,12,15\}$ attains seven. The set $\{1,4,5,7,12,13\}$ attains six and excludes both constants. The weight-two and weight-four cycle bound is six on the nonzero words at this order.

The [standalone construction](check_five_boundary.py) computes the colors by walking actual word paths, constructs the two sets, and checks both successors of every selected word. It uses only Python's standard library. The full even-order conjecture still requires compatible choices at every weight.

## A concrete obstruction to extending these choices

At order ten this construction selects the weight-three words `0010011000` and `0100100001`. No full simple-graph maximizer attaining the necklace bound can contain both. To check this, also mark the two constant words as selected, as full equality requires. On every nonconstant length-eleven necklace the possible membership vectors are the eleven rotations of `01010101010`. Discard rotations that conflict with a fixed bit and fix every bit on which the surviving rotations agree. Iterating leaves a necklace with no admissible rotation. The [standalone elimination proof](check_extension.py) computes the contradiction with integer words and no solver. Thus even some weight-three memberships in this sharp boundary solution have to change to solve the unrestricted problem. Order ten itself attains the conjectured bound.

The [weight-five obstruction](projected-five.md) shows that the complete boundary construction, including its first-position choice on fourth-layer runs, cannot extend to a sharp full set at any even order $n\ge10$. The proof uses only five length-$n$ windows on a single necklace.

A [projection from higher-weight necklaces](sparse-projection.md) shows that every sharp full simple set must change at least $n/6+O(1)$ weight-three memberships of this boundary construction. A revised placement meets the resulting family of additive constraints at every order, preserves the induced optimum, and admits full completions through weight three at orders ten and twelve. The next verified conflict for this particular placement occurs at order fourteen.
