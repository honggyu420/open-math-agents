# Two descent rules cannot improve the descent benchmark by blending

Let $m=n+1$ be odd. Suppose $A$ and $B$ are independent binary word sets of order $n$ whose memberships depend only on the visible descent mask whenever it is nonempty. Every independent subset of $A\cup B$, even with unrestricted memberships inside that union, obeys the same necklace upper bound as a single descent rule. In particular, if both rules attain the [period-by-period descent benchmark](descent-quotient.md), then

$$\alpha(G[A\cup B])=|A|=|B|.$$

This holds for either constant-loop convention. The bipartite graph on $A\mathbin\triangle B$ consequently has a perfect matching: its equal parts have size $|A|-|A\cap B|$, its independence number is that same number, and König's theorem gives a matching of that size.

## The repeated-circle bound

Consider a nonconstant circular descent mask with odd primitive period $p<m$. It has at least two marks around the full circle. Omitting one symbol hides at most one mark, so every visible window on any binary lift has a nonempty descent mask. Its memberships under each rule repeat every $p$ sites. Each resulting profile uses at most $(p-1)/2$ residues, by independence on the odd $p$-cycle.

The two profiles together omit at least one residue $j$. For a binary lift of primitive period $pe$, the $e$ forbidden occurrences of $j$ split its circle of windows into $e$ paths of $p-1$ vertices. Each path contributes at most $(p-1)/2$. Thus even a blend assigning different memberships to different copies of the same visible mask contributes at most $e(p-1)/2$. For primitive descent masks, one-mark circles and the constants, the ordinary necklace bounds already agree with the descent benchmark. Summing the bounds over all binary completion necklaces counts each physical word twice and proves the claim.

The same argument works for any number of rules whose profiles omit a common residue on a given mask. At the level of a single odd $p$-cycle, three maximum profiles suffice to cover all residues: one can take the rotations by zero, one and two places of the pattern selecting $1,3,\ldots,p-2$. Global compatibility of such triples is a separate condition.

## How many words must come from outside the union?

Let $R_D$ be the set of residues jointly omitted on a repeated mask $D$. For any independent set $S$, write $g_C=|S\cap C|-e(p-1)/2$ on a lift $C$ of primitive period $pe$. For **every** $j\in R_D$, deleting the selected occurrences of $j$ leaves the same $e$ even paths. Therefore $S$ has at least $\max(0,g_C)$ selected occurrences at $j$. The residue classes are disjoint, and all these words lie outside $A\cup B$.

A fully sharp set has $g_C=(e-1)/2$. For a mask block of period $p$ repeated $q=m/p$ times, let $L$ be its number of ascent decorations and $N_L(q)$ its number of length-$q$ decoration necklaces. The sum of $e-1$ over these necklaces is $L^q-N_L(q)$. Writing $\Delta_D=(L^q-N_L(q))/4$ for this mask's contribution to the global descent deficit, the physical-word bound is

$$|S\setminus(A\cup B)|\ \ge\ \sum_D |R_D|\,\Delta_D.$$

A physical word contributes to at most two of the counted circle incidences. This accounts for the division by two after summing over all lifts. For two maximum profiles on a $p$-cycle, $|R_D|=1+|A_D\cap B_D|$. Thus the number of new words required on a mask increases with the overlap of the two old profiles.

A physical word whose other completion has a primitive descent mask enters this repeated-fiber count only once. For a lift $C$ and a jointly missing residue $j$, let $a_{C,j}$ count its occurrences whose other completion also has a repeated mask. At least $\max(0,g_C-a_{C,j})$ selected occurrences at that residue are singly counted. If the required outside incidence total is $T$ and at least $U$ of them are singly counted, there must be at least $\lceil(T+U)/2\rceil$ distinct outside words.

For the original order-32 rule and its [190-mask alternative](forest-order32-quotient-rephasing.md), a sharp binary set must contain at least **52,464 words outside their union**. The [finite check](check_forest_two_descent_union.py) counts 69,390 required outside incidences, including at least 35,538 with a primitive-mask sibling. Run `python3 investigation/check_forest_two_descent_union.py` from the repository root.
