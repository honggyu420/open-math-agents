# Blending independent sets while keeping prescribed circles sharp

Let $A,B$ be independent sets in a finite graph. Suppose a collection of its subgraphs has known independence bounds and the resulting set must attain each prescribed bound. Inside $A\cup B$, a maximum-weight independent set satisfying those sharpness conditions can be found in polynomial time, or infeasibility can be certified. We assume nonnegative vertex weights.

In particular, two binary de Bruijn constructions always have a blend at least as large as the larger input that preserves every circle on which **both** inputs are sharp. One can also preserve all the sharp circles of the first input; the resulting blend is then at least as large as that input. These conclusions apply in either loop convention.

## Proof

Keep all vertices in $I=A\cap B$. They have no neighbors in the union. On its remaining vertices the graph is bipartite, with parts $L=A\setminus B$ and $R=B\setminus A$. For every such vertex introduce a bit $z$ meaning that the blend takes its membership from $B$. Global independence is exactly the implication $z_r\le z_l$ on every edge $rl$ with $r\in R$ and $l\in L$.

Consider one prescribed subgraph $C$. Find a maximum matching $M_C$ on its disagreement vertices $D_C=(L\cup R)\cap V(C)$ using the edges of $C$. By König's theorem the largest local independent set supported in the union has size

$$|I\cap V(C)|+|D_C|-|M_C|.$$

If this is smaller than the prescribed upper bound, those available vertices cannot attain it. If it equals the bound, a local set attains it exactly when it contains all unmatched vertices and exactly one endpoint of every matched edge. The matched edges give equalities $z_r=z_l$. An unmatched $r\in R$ gives the unit $z_r=1$ and an unmatched $l\in L$ gives $z_l=0$. This argument works with any chosen maximum matching. On an odd binary completion circle, the disagreement vertices make alternating paths, so pairing successive vertices supplies a maximum matching.

Combine all local equalities, units and global implications. A conflict occurs exactly when a forced-one vertex reaches a forced-zero vertex along the implications, counting each equality in both directions. Otherwise the bits set to one form a set closed under the implications. Selecting a left-side bit costs its vertex weight, and selecting a right-side bit earns its weight. The maximum-weight closed set is a minimum-cut problem. Use capacities from the source for positive weights, to the sink for negative weights, and on the implication and forced edges a capacity greater than the sum of the vertex weights. Thus this single optimization gives the best feasible blend. If both inputs were sharp on each required circle, both uniform bit assignments are feasible. If the first input was sharp on all of them, the all-zero assignment is feasible.

## A four-bit obstruction

A circle being sharp in *one* of the inputs need not suffice to retain all such circles at once. Consider the independent four-bit word sets $A=\{3,10,12,15\}$ and $B=\{1,5,6,15\}$, with both loops deleted and words read as binary integers. The five-bit completion circle represented by 7 has windows $7,14,12,9,3$. Its only two available windows are 12 and 3, and $A$ takes both. Circle 11 has windows $11,6,13,10,5$. Its available windows are 6,10,5; the last two are consecutive, so any sharp choice must include 6. The set $B$ takes 6 and 5. Since 3 shifts to 6, no blend in this union can be sharp on both circles.
