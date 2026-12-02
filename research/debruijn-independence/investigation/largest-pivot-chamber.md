# A uniform obstruction to the largest-rotation alternating pivot

Let $A>B\ge3$ be odd and $m=11A+6B$. No assignment of sharp pure phases respecting all endpoint incidences can put phase zero at the **lexicographically largest maximizing rotation** of every pure necklace. The failed prescription first occurred computationally at prime circumference 59. The obstruction here uses only nine- and eleven-mark pure masks and works throughout the two-parameter family; it does not apply to the lexicographically smallest rotation or disprove the original graph conjecture.

Use four gap lengths $a=A$, $b=B$, $c=A+2B$, $d=2A+B$. For each rooted word $w$ in the [short certificate](check_largest_pivot_chamber.py), let $E(w)$ be its root phase. Every row sums to $11A+6B$. In a pure mask with pivot zero, pair the following sites consecutively clockwise. Since the cycle requires $(k-1)/2$ selected phases, each pair has exactly one. Write $\bar w$ for the rotation rooted at the mate of the root of $w$; its phase is the complement of $E(w)$. The certificate gives two paths:
\[
 E(\texttt{abddbaaaabd})\ \Longrightarrow\ E(\texttt{dabddbaaaab}),
 \qquad
 E(\texttt{dabddbaaaab})\ \Longrightarrow\ E(\texttt{abddbaaaabd}).
\]
These roots are mates, so their bits must be opposite. The paths force each bit to imply the other, a contradiction.

The paths contain 20 and 12 implications. The checker validates each $E(x)\Rightarrow E(y)$ directly: it finds a common one-even-gap mask on which an active $E(x)$ and an active $E(\bar y)$ demand opposite endpoints. For an upper pure phase at a root, erasing the root demands the clockwise second endpoint and erasing its predecessor demands the first. For a lower pure phase at the root, inserting a point in its preceding gap demands the first endpoint if the portion immediately before the inserted point is odd and the second if that portion is even. These are the [physical endpoint demands](skeleton-phase-conflicts.md). In the checker each gap is a pair of nonnegative integer coefficients of $(A,B)$. Splits and all identifications are exact vector identities. Every inserted split shown lies physically inside its gap and has the required parities when $A,B$ are odd and at least three. Extra coincidences elsewhere do not eliminate a witnessed conflict.

To check the entire open chamber, compute every clockwise alternating-score vector in each word. At the sample ratio $7/6$ choose the largest rotation among score maximizers. Every winning score comparison, or first unequal lexicographic gap in a tied comparison, imposes one strict linear inequality in $A,B$. The checker intersects them exactly as rational intervals. Their intersection with positive weights is $1<A/B<\infty$. Consequently the same mate identities and implications work for every $A>B$. The sample is used only to identify comparisons.

Writing $B=3+2j$, $A=B+2+2i$ shows that the covered circumferences are precisely
\[
 m=73+22i+34j,\qquad i,j\ge0.
\]
In particular every odd $m\ge393$ is covered. To see this directly, choose the unique $B$ in $3,5,\ldots,23$ with $6B\equiv m\pmod{11}$; then $A=(m-6B)/11$ is odd, and $m>17B$ guarantees $A>B$. These bounds also give many smaller examples, such as $m=73$. On composite circumferences the claim concerns the specific primitive masks in the certificate.

Run `python3 investigation/check_largest_pivot_chamber.py` to verify the two contradictory paths and the rational chamber using only the standard library.
