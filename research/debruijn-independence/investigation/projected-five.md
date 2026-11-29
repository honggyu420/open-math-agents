# A uniform obstruction on the next weight layer

For every even $n\ge10$, the sharp induced-graph construction on weights zero through four obtained using the specified three-one split and the **first-slot choice on every required fourth run** cannot be contained in a sharp independent set on the full simple binary de Bruijn graph. The same obstruction applies to the loop-retained version. It is witnessed on a single primitive necklace of weight five.

**A general necessary condition.** On any nonconstant necklace of odd primitive period $d$, a sharp full set has a circular membership pattern with one unselected-unselected edge and alternation everywhere else. Take any cyclically ordered marked windows with membership bits $b_i$, and let $a_i$ be the distances to the next mark within the primitive circle. Exactly one marked arc must have

$$b_i\mathbin{\oplus} b_{i+1}\ne a_i\bmod 2.$$

That arc contains the unique equal edge. In particular, when five marked odd arcs partition the circle, exactly one adjacent pair of marked bits is equal. This test applies to every sharp solution and does not depend on its construction. It is also sufficient for the partially prescribed cycle in isolation, provided the unique inconsistent arc is not a length-one arc with both endpoints selected: on a longer inconsistent arc insert a single 00 at one of two consecutive possible positions and alternate elsewhere.

**The five windows.** Set $m=n+1$ and put ones at positions $0,1,2,5,8$ on the circle of length $m$. The distances are $(1,1,3,3,n-7)$, all odd. The word is primitive because a nontrivial repetition with five ones would be fivefold and all five distances would coincide. Omitting each marked one gives an $n$-window of weight four. The specified construction chooses none of the five windows for $n=10,12$; for even $n\ge14$ it selects only the window omitting position 1. This requires at least three of the odd arcs to contain the unique equal edge.

Here are the membership calculations. Write $C(i,j,k)$ for the construction's color of a three-one context at its one-based positions. Its fourth-run first-slot choice has the consequence

$$ C_4(i,j,k,l)=i+C(j-i,k-i,l-i)\pmod2.$$

Indeed the path from this interior context to the lower endpoint goes through $i$ further arcs, all after the possible first-slot match, so every color alternates until the endpoint. Introduce

$$
A=C(1,4,7),\quad B=C(3,6,n-1),\quad C'=C(3,n-4,n-3),\quad
D=C(n-7,n-6,n-5),\quad E=C(1,2,5).
$$

In omission order $0,1,2,5,8$ the five upward-cut membership conditions are, respectively, $A=1$, $(A,B)=(0,1)$, $(B,C')=(0,1)$, $D=1$, and $E=1$. In the four evaluations $A,C',D,E$, the starting two-one endpoint is colored one, the distance traveled is odd, and no chosen third-layer insertion is crossed. More explicitly, their triples of cyclic distances and respective travel lengths are $(n-5,3,3),n-7$; $(7,n-7,1),3$; $(n-1,1,1),5$; and $(n-3,1,3),n-5$. The first and fourth have no demand, while on the second and third the chosen positions are $5$ and $n-3$, respectively. Therefore all four colors are zero. For $B$ the distances are $(5,3,n-7)$ and the travel is one. The starting endpoint is colored one for $n=10,12$ and zero for $n\ge14$; no insertion is crossed. This gives the claimed values.

The [unbounded symbolic check](check_projected_five.py) verifies each of these five membership assertions and the resulting contradiction. Since the constructed set already has the maximum possible size on its induced subgraph, any independent superset must preserve those four absences. This argument does not exclude alternate fourth-slot positions with the same lower choices, and it does not establish that the order-ten two-word contradiction persists at all larger orders.
