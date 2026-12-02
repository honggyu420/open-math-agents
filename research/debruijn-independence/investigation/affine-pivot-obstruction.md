# The affine zero pivot fails at every prime circumference from 29 onward

On a pure necklace of $k$ marked sites, give site $i$ at clockwise coordinate $x_i$ the affine score $kx_i-im$. Root changes add a common constant, so the maximizer is intrinsic. Its uniqueness follows from coprimality of $k$ and the prime circumference $m$. These maximizers solve the problem on a [single pure size](skeleton-tilings.md). Even the weaker prescription of phase zero at the affine maximizer cannot hold simultaneously on all pure sizes for any prime $m≥29$. A [2-SAT check](alternating_pivot_2sat.cpp) verifies feasibility for each smaller prime from 5 through 23. The obstruction uses only pure triples and quintuples.

Set $d=2$ if $m$ is one modulo three, and $d=4$ otherwise. Put $z=(m+d)/3$ and $y=m-2z=z-d$. Let $t$ be the nearest even integer to $m/5$, and put $u=c=3$, $v=t-u$, $e=y+z-t$, $w=z-t$. The following are clockwise gap words rooted as displayed. Subscripts below are zero-based ranks in these words.

| Name | Gap word | Affine maximizing rank |
| --- | --- | ---: |
| $D$ | $(y,z,z)$ | 0 |
| $C$ | $(c,y+z-c,z)$ | 0 |
| $A$ | $(u,v,z,c,e-c)$ | 0 |
| $B$ | $(u,v,z,y,w)$ | 4 |

All pure gaps are odd and at least three. In particular $t≥6$, $w≥3$, and $y<z$. For $m≥37$, $t≤m/5+1$ and $z>m/3$ imply $w>2m/15-1$. At $m=29,31$ one has $t=6,z=11$. The score comparison in the last two rows uses

$$3z-y<5t<3y+z.$$

The midpoint of this interval is $m$ and its half-width is $(m-5d)/3$. That half-width exceeds five when $m≥37$, and $|5t-m|≤5$. At 29 and 31 direct substitution gives the same strict inequalities. The common first three noninitial scores of $A,B$ are $5u-m$, $5t-2m$, and $5t+5z-3m$, all negative. In $A$ adding $5c-m<0$ gives a negative fourth score. The fourth score of $B$ is $5t+y-3z>0$. The two noninitial scores of $D$ are $2(y-z)$ and $y-z$. Those of $C$ are $3c-m$ and $y-z$. This proves the table.

Write $D_i,C_i,A_i,B_i$ for the phase bits. The following five pairs of active phases are forbidden by the [endpoint demand criterion](skeleton-phase-conflicts.md). An insertion in the even gap is specified by its clockwise distance from its first endpoint $p$. Write $q$ for the other endpoint. A phase demanding $p$ conflicts with one demanding $q$.

| One-even gap word | Phase demanding $p$ | Phase demanding $q$ |
| --- | --- | --- |
| $(y+z,z)$ | $D_1$, phase at $q$ after insertion at $z$ | $D_1$, phase at the inserted mark $y$ |
| $(y+z,z)$ | $D_2$, phase at $q$ after insertion at $y$ | $C_1$, phase at the inserted mark $c$ |
| $(t,z,c,e-c)$ | $C_2$, phase at $q$ after erasing $p$ | $A_1$, phase at the inserted mark $u$ |
| $(e,u,v,z)$ | $B_0$, phase at $q$ after insertion at $y$ | $A_4$, phase at the inserted mark $c$ |
| $(t,z,y,w)$ | $D_2$, phase at $q$ after erasing $p$ | $B_1$, phase at the inserted mark $u$ |

The first row forces $D_1=0$. The prescribed zero $D_0=0$ makes $D_2=1$, since a pure triple has one active phase. The second row now gives $C_1=0$, so $C_0=0$ forces $C_2=1$. The third row gives $A_1=0$. With pivot $A_0=0$, each pair $(A_1,A_2)$ and $(A_3,A_4)$ contains exactly one active phase. Thus $A_2=1$, its neighbor $A_3=0$, and $A_4=1$. The fourth row gives $B_0=0$. With pivot $B_4=0$ its following pair $(B_0,B_1)$ contains an active phase, so $B_1=1$. The last row now requires $D_2=0$, contradicting $D_2=1$.

The four necklaces are sufficient to rule out this fixed affine pivot. Free choices on other necklaces, including all larger pure sizes, cannot remove the contradiction. Both the argument and the small-prime feasibility tests concern a sufficient witness formulation of the full conjecture.
