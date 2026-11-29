# Five linear descents

For the binary de Bruijn graph induced by words of even length $n=2h$ with at most five occurrences of 10, write $m=n+1$ and $\delta=1$ if constant loops are removed, zero otherwise. Put
$$
A_5=\delta+\frac{h\sum_{k=1}^{5}\binom m{2k}+6\binom m{12}}m.
$$
When $3\mid m$ set $c=(m/3-1)/2$ and otherwise put $c=0$. When $5\mid m$ set $a=m/5-1$ and otherwise put $a=0$. The cycle upper bound and the size achieved here are
$$
B_5=A_5-c/3-a/5,\qquad
|S|=B_5-\frac{c^3-c}{3}-\frac{a^5-a}{5}.
$$
In particular, this gives the exact induced independence number for every $\gcd(m,15)=1$, under both loop conventions. For example, the simple-graph values are 29,785 at order 16 and 110,242 at order 18. The formula is within $O(n^5)$ of the upper bound for all even orders, on $\sum_{j=0}^5\binom{n+1}{2j+1}$ vertices.

The [previous count](descent-layers.md#counting-the-circles) gives $A_5$ before correcting for shorter full circles. Repetitions occur at three or five descents. Three accounts for $c/3$. At five, a shorter full circle is a fivefold repetition of a length-$m/5$ one-descent circle. There are $a$ such necklaces; the primitive-period bound differs from $h/5$ by $2/5$, or $1/5$ after division by two. Six-descent boundary circles are counted by the number of marked endpoint pairs in their primitive periods.

## The phase rule

For each word with a descent, express selection as the parity bit that its first descent starts at an even position, XOR a bit depending on the sequence of visible decorated gaps. Retain the [four-descent construction](four-descent-layers.md) for words with at most three descents, including its zero- and one-descent choices. Denote its three-mark phase by $E(x,y)$.

For **four visible marks** with three internal gaps $x,y,z$, set $P=E(x,y)$, $Q=E(y,z)$, $D=p(x)\oplus P\oplus Q$, with $p$ denoting gap parity. The enclosing gap has length $g=m-x-y-z$. Choose the new translation bit $F(x,y,z)$ as follows.

1. If $D=0$, use $P$.
2. If $D=1$ and $g$ is odd, use zero.
3. In the remaining case the two ends of the defective segment are both zero, so either choice is legal. Use one if $x$ is even. Otherwise let $U=[5x>m]$, $V=[5y>m]$, $W=[5z>m]$, and $T=[5(x+y+z)\ge3m]$. Use $(W\land(U\lor\neg V))\lor(U\land T)$.

The [defect placement criterion](four-descent-layers.md#exactly-one-defect-around-four-marks) shows that all four-descent circles retain exactly one defect. The weak comparison in $T$ is part of the construction, including when $5\mid m$.

For five circular marks with gaps $g_0,\ldots,g_4$ indexed cyclically, let $F_j=F(g_j,g_{j+1},g_{j+2})$. Define
$$
b_j=p(g_j)\oplus F_j\oplus F_{j+1}.
$$

**Five-gap identity.** Unless all five gap lengths are equal, exactly one $b_j$ equals one. For that $j$, either $g_{j-1}$ is odd or $F_j=0$. This includes arbitrary choices of the decorated third-threshold bits on odd gaps of length $m/3$.

Here is a finite proof with exact integer arithmetic. Normalize the circumference to 15, so an individual gap is tested against 3 and 5, and a sum of three consecutive gaps is tested against 9. Each test compares a difference of two cumulative gap coordinates to an integer, possibly after adding 15 to wrap around the circle. Keep the integer parts of the four interior cumulative coordinates and replace their distinct nonzero fractional parts, in increasing order, by $1/5,2/5,\dots$. There are at most four such parts. This preserves each coordinate's ordering, all three comparison outcomes (less, equal, greater) for every tested difference, and whether all gaps equal three. Multiplying the new coordinates by five gives positive integer gap lengths summing to 75. Original gap parities are independent Boolean parameters in this reduction and their total is odd.

The [standard-library verifier](check_five_descent_layers.py) exhausts these gap lists, rotating to place a shortest gap first. After excluding the equilateral list there are 474 distinct lists of comparison outcomes. The verifier checks all odd-total parities and all allowed third-threshold tie bits, 10,044 cases in total. In each case it computes the displayed $b_j$'s, checks that exactly one is set, and checks its even-gap condition. The exhaustive loop is in the function `audit_five` and runs using `python3 check_five_descent_layers.py --audit`.

The exceptional equal-gap case has all lengths $m/5$ and all first- and third-threshold bits needed in $F$ are zero. More precisely the three visible gaps are odd, their $m/3$ bits vanish, $U=V=W=0$, and $T=1$. Thus every $F_j=0$ and all five $b_j$ equal one. All defective gaps are odd and still allow the following construction.

## Completing the five-mark windows

The omission at the first site of mark $i$ has value $s_i=[g_i\text{ even}]\oplus F_{i+1}$; the second site has complementary value. The gap $g_i$ needs a single 00 edge exactly when $b_{i+1}=1$. If $g_i$ is odd and needs such an edge, one of the two boundary values $1-s_i,s_{i+1}$ is zero. If $g_i$ is even and needs it, both boundary values are zero by the five-gap identity. Place the defective edge at the left boundary if $1-s_i=0$, otherwise the right boundary. Alternate everywhere else. In particular all full five-mark translations interior to the same enclosing gap alternate and their values are determined by visible gaps, decorations and first position alone.

Six-mark boundary circles admit just the pairs of endpoint omissions. Both windows of a pair have the same internal decorated gaps and their positions differ by one, giving one selection. At a join of touching pairs the cyclic gaps have the form $2,b,c,d,e,f$. One window occurs immediately before a lower endpoint of value $[b\text{ even}]\oplus F(c,d,e)$ and the next immediately after a lower endpoint of value $1-([b+2\text{ even}]\oplus F(c,d,e))$. These are opposite, so both windows cannot be selected. The reasoning respects shorter primitive periods.

Every nonequilateral five-mark circle is now sharp. For an equilateral one, each of its five gaps has $a=m/5-1$ possible ascent offsets. There are $(a^5-a)/5$ primitive decorations up to rotation, after removing the constant five-tuples. Each loses two selections on its full circle since it has five defects. The nonprimitive circles are sharp in their own period. Dividing the total loss by two, then adding the [earlier three-mark contribution](descent-layers.md#three-descents), gives the stated formula. The same executable separately constructs the words at any requested finite orders and checks every graph edge against the count.
