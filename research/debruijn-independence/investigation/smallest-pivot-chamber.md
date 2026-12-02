# The smallest maximizing rotation fails on fourteen 17-mark necklaces

For **every** pair of odd integers $A>B\ge3$, consider circumference $m=20A+3B$. It is impossible to impose zero at the lexicographically smallest maximizing rotation of the alternating score on every pure necklace while meeting the shared endpoint constraints. Fourteen necklaces suffice. All fourteen have exactly seventeen marks, and only their one-even-gap deletion children are used.

In particular this pivot prescription fails at the prime circumference **109**, corresponding to word length 108. It underlies the [successful order-66 proof](alternating-gap-pivots.md) at circumference 67. The obstruction rules out that specific choice of pivots, not the full de Bruijn conjecture, and not the unrestricted phase or endpoint formulation. In fact even all-17-mark skeleton incidences at a single prime size have a different [affine solution](skeleton-tilings.md#an-unconditional-assignment-for-each-individual-pure-size).

## A symbolic contradiction

Use the gap alphabet
\[
 a=B,\qquad b=A,\qquad c=2A+B,\qquad d=3A .
\]
For a rooted gap word $w$, let $E(w)$ be its root phase. At site $i$ the alternating score is $S_i=g_i-g_{i+1}+\cdots+g_{i+16}$. Pin zero at the site whose clockwise gap rotation is lexicographically smallest among the maximizers. The sixteen following sites form eight consecutive pairs. Every pair has exactly one active phase, since an independent phase pattern needs eight ones on the 17-cycle. Write $\bar w$ for the rotation rooted at the mate of the root; its bit is $1-E(w)$.

The [certificate and verifier](check_smallest_pivot_chamber.py) exhibit implications both ways between the root phases of
\[
 x=\texttt{bbadbbbbbbdabbadb},
 \qquad y=\texttt{bbbadbbbbbbdabbad}.
\]
These are mates on one necklace. The path from $x$ to $y$ has twenty implications and the path back has twenty-three. The two opposite bits would have to agree.

Each implication $E(u)\Rightarrow E(v)$ is checked by direct deletion. If the root of $u$ is active, erasing it demands the clockwise second endpoint of the merged even gap, whereas erasing its predecessor demands the first. Apply the same two deletions to $\bar v$. The two lists have an identical one-even-gap child with opposite demands. Therefore $E(u)$ and $E(\bar v)$ cannot both hold. All gap identifications are equalities of the coefficients of $A,B$, and every displayed gap is odd and at least three. This uses neither a lower pure size nor any approximation of the real geometry.

To verify the pivots uniformly, a score difference and a first unequal lexicographic gap difference both have the form $rA+sB$. For every strict comparison required by the certificate the checker establishes $r\ge0$, $r+s\ge0$, with at least one strict. Then $r(A-B)+(r+s)B>0$ throughout the claimed chamber. Every score tie used for the smaller-rotation comparison is identically zero. The checker separately verifies primitivity for each of the fourteen gap words.

At $A=5,B=3$ the only physical gaps are $3,5,13,15$. A second test independently enumerates the possible leaders of each of the fourteen necklaces from actual integer site coordinates on the 109-circle. Each candidate rank directly prescribes the endpoint on deleting each nonleader. Exhausting all choices compatible on common physical children gives no assignment. This second test does not use the implication paths or their mate calculations.

## Orders covered

Allowing all odd $A>B\ge3$ gives exactly the circumferences
\[
 m=109+40i+46j,\qquad i,j\ge0.
\]
These include **every odd $m\ge945$**. Indeed, among $3,5,\ldots,41$ choose the unique odd $B$ satisfying $3B\equiv m-20\pmod{40}$. Then $A=(m-3B)/20$ is odd, and $m>23B$ makes $A>B$. The argument also applies at the covered composite circumferences because the witness masks themselves are primitive. Run `python3 investigation/check_smallest_pivot_chamber.py` to reproduce both checks.
