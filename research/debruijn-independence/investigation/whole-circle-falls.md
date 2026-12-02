# Every single seven-block circle passes the whole-vote feasibility test

Fix an odd number $k\ge5$ and one labeled physical circle with $k$ maximal even-spaced blocks. Assume a compatible selector on every mask through $k-4$ blocks admits an extension to all masks through $k-2$ blocks. The internal ranks of that extension may vary. For the fixed top circle, the possible votes on erasing each entire block have a simple description requiring only $k$ lower winning blocks. At **seven** blocks, these votes can always elect a top block, regardless of the sizes, spacings, or parities inside the seven blocks.

This establishes the first test of the [whole-block criterion](whole-block-criterion.md) on one top at a time. Different tops can prescribe different internal ranks on the same lower mask, and the directional endpoint test compares different tops. These two conditions remain to be established for a simultaneous seven-block extension. The local theorem uses labeled lower choices. If its relevant variable-block fibres are inequivalent under rotation, the lower choices adjusting this one top can also be made equivariantly. For seven singleton blocks the local construction actually adds the top mask itself, since all its proper submasks have at most five blocks.

## Contract the blocks to atoms

Number the $k$ blocks $0,\ldots,k-1$ clockwise, with subscripts read modulo $k$. A mark of atom $j$ sees any mark in atom $a\ne j$ at the parity of $[a-j]_k$. If a compatible physical winner is outside an atom, removing the atom's members starting at the last for external parity zero, or at the first for parity one, preserves its side until the whole atom is gone. This applies to any contiguous even-spaced list, including one inside a larger merged block. A physical selector therefore projects to a compatible selector on subsets of these atoms.

For adjacent atoms $j,j+1$, erase them both. Each of its $k-2$ surviving atoms is now a separate block. Its winning atom $w_j$ is uniquely prescribed by the whole-block votes on the $k-4$ layer. Define
$$
u_j=[w_j-j]_k\bmod2.
$$
For deletion of just atom $j$, let $b_j$ denote the parity from $j$ to the chosen atom among the other $k-1$. Before requiring shared choices between different top configurations, the set of possible values is exactly
$$
\begin{array}{c|cccc}
(u_{j-1},u_j)&(0,0)&(0,1)&(1,0)&(1,1)\\ \hline
b_j&0\text{ or }1&1&0&\text{impossible}.
\end{array}
$$

To prove the table, hold fixed any compatible lower extension and first work on the abstract atoms. After removing $j$, put $p=j-1$, $q=j+1$. Any proposed winner other than $q$ must give $b_j=u_j$ by the deletion check at $q$. Any proposed winner other than $p$ must give $b_j=1-u_{j-1}$ by the check at $p$. The exceptions $p$ and $q$ give $b_j=0$ and $1$, respectively. When the two inputs are zero, these are the only possible winners. At any third surviving atom they give identical parity because $p,q$ border a single even gap. At $p,q$ themselves the two zero inputs permit both choices. At least one abstract choice is feasible by projection of the existing lower selector, proving the complete table including the absence of $11$.

The two abstract choices at $00$ are attainable by compatible physical ranks on the lower block layer. In the child the two adjacent surviving atoms form one merged block $M=PQ$, where $P=p$ and $Q=q$ in clockwise order across the erased atom. The other $k-3$ atoms remain separate blocks. If the physical winning block is external to $M$, it fixes one bit. In fact an abstract candidate must lie in the unique physical winning block: for singleton atoms the ordinary deletion gives their whole vote, and for the doubled atom use consecutive endpoint erasures in the order dictated by an external candidate's parity. Thus $00$ puts the winning block at $M$.

Let $e$ be $M$'s vote when wholly erased. The relevant bit is the cut $z(P,Q)$ in its [rank fibre](whole-block-criterion.md). When $e=0$, taking the last mark of $M$ gives one. Zero is attainable exactly when $P$ alone wins its fibre. Necessity follows by deleting the marks of $Q$ in increasing order: while the old favorite lies in $P$, a mark immediately following $P$ cannot be deleted in favor of a virtual exterior winner at $+\infty$. For sufficiency, use the minimal upward-closed solution of the rank-cut order with only the compulsory pins. A forced exterior one can lie below $(P,Q)$ only if some losing mask begins with $P$; since $P$ wins, the directional endpoint condition forbids any such extension. An interior initial cut can lie below it only when $P$ is empty. So its cut value can be zero. For $e=1$ the mirrored argument permits zero automatically and permits one exactly when $Q$ alone wins.

These two tests are precisely the abstract single-atom deletion checks. For example, to choose $p$ at $e=0$, deleting $q$ requires the five-like child with only $P$ surviving from $M$ to elect $P$; its other blocks would be seen at parity zero from $q$, whereas $p$ is seen at parity one. The right choice at $e=1$ is symmetric. All remaining checks at other atoms are independent of this internal cut. Thus the table gives the actual attainable physical votes. For a fixed labeled top its $k$ cuts are in distinct fibres: they omit different consecutive triples of atoms from their fixed outside sets. The full lower-rank construction can realize the selected cuts independently on these fibres. It does not require keeping other previously chosen ranks at that same block count.

## The cycle criterion

The set $F=\{j:u_j=1\}$ is independent in the cycle $C_k$, and its members force disjoint pairs $b_jb_{j+1}=10$. Every other bit is individually free. An upper block $a$ is legal if and only if $b_j=[a-j]_k\bmod2$ for $j\ne a$, with $b_a$ arbitrary. Such a row alternates with exactly one equal adjacent pair. For $k=2h+1$ its falls $10$ form a maximum independent $h$-set of $C_k$. Conversely any such maximum set gives disjoint $10$ pairs covering all but one site, whose remaining bit can be chosen either way. Its sole equal pair determines an upper block. Therefore the exact local condition is
$$
F\text{ is contained in a maximum independent set of }C_k.
$$

For nonempty $F$, let its cyclic spacings be $d_i\ge2$. Between successive prescribed sites at distance $d_i$ one can add at most $\lfloor(d_i-2)/2\rfloor$ new sites, and these choices are independent between gaps. The largest extension thus has size $\sum_i\lfloor d_i/2\rfloor$. It reaches $h$ exactly when **precisely one of the spacings is odd**. The empty set always extends. At $k=7$ three odd spacings would already require at least nine sites, proving the headline conclusion. At $k=9$ the only obstructions are the three rotations of three sites with spacings $3,3,3$. At arbitrary $k=2h+1$ the number of extendible forced patterns is exactly $1+k2^{h-1}$: for size $t\ge1$ choose the start of the unique odd gap in $k$ ways, assign baseline lengths three there and two elsewhere, and distribute $h-t$ remaining pairs of sites over $t$ gaps in $\binom{h-1}{t-1}$ ways. These counts concern possible forced patterns, not their physical frequencies.

The [checker](check_whole_circle_falls.py) independently enumerates all upper leaders, all independent forced patterns and all maximum completions through cycle length 13. It also tests 1,600 physical seven-block masks under the contextual three-block rule: for each of their 11,200 single-block deletions it compares the actual available rank-cut sides, the candidates obtained by direct abstract deletion comparisons, and the two neighboring double-deletion bits.
