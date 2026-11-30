# A second compatible band of polygon patches

In the [individual-orbit patch theorem](forest-translated-polygon-patches.md), one may add candidates from the further parameter triangle

$$0<t<1/2,\qquad 2<U<3-2t.$$

This adds at least $(\pi^2/128+o(1))2^n/n^4$ words beyond the first patch family. The resulting total fourth-order gain over the unit disk is at least $(67\pi^2/384+o(1))2^n/n^4$.

The comparisons $D,X+G,-X+G,Y$ in the first patch theorem still apply. Their weak signs at the three new vertices $(0,2),(1/2,2),(0,3)$ again agree and determine strict signs in the interior. Here both letters pass for $|j|>2$. The five required signs are $A_{-2}=A_2=+1$ and $A_{-1}=A_0=A_1=-1$. The [exact verifier](check_translated_polygon_patch.py) checks both triangles. In the representative $Z=(1+u\delta^2)e^{it\delta}$, these are five independent signed-letter prescriptions. Indeed $A_j=(-1)^j a_j$ in the antiperiodic letter extension after choosing the representative or its antipode to make the normalized amplitude equal $Z$. Away from the two axes, the same estimates apply with $|Z|^2-1<6.3\delta^2$ for large $n$. The inequality $|y|>12\delta$ still keeps the external neighbors in one vertical strip and their squared distances lie on opposite sides of the interval $[1,\sec^2(\delta/2)]$.

The separation argument works between the two bands as well as within each one. The single-letter difference still sends $t$ to $-t+o(1)$ modulo 1. A canceling pair of adjacent flips gives $u'-u=2+\lambda(2j+1+2t)+o(1)$, whose distance to $2\mathbb Z$ is at least $1-2t-o(1)$. The new phase satisfies $t'=t+o(1)$. By contrast, modulo 2 the two $U$ parameters both lie in $(0,1-2t+o(1))$, with a uniform positive margin on compact inner triangles. Thus the two-bit change remains impossible. The long-repeat deletion and counting argument carry over. The new triangle has area $1/4$ and its five-bit prescription has probability $1/32$, giving the additional coefficient $\pi^2/(4\cdot32)$.
