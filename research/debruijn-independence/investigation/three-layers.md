# An explicit affine matching through weight three

Let $n\ge6$ be even and $m=n+1$. With the [simple-graph affine matching criterion](necklace-matchings.md), there is an explicit choice of matching labels of weights one, two, and three with all of the following properties. Each necklace of weight at most three has its required degree, namely one except at the constant zero and the adjacent-two-ones deletion. Every necklace of weight four has degree at most one. The affine color equations hold on every word of weight at most three. This is a solution of the first three layers, without a claim that these choices extend to higher layers.

Describe a necklace with $k$ ones by the cyclic list of the $k$ positive distances between successive ones, in a fixed direction; their sum is $m$. Inserting a one at position $q$ of a distance $a$, with $1\le q<a$, replaces $a$ by $q,a-q$. The associated $n$-word matching label is obtained by omitting the inserted position and reading forward. Its lower and upper necklace endpoints are the words before and after insertion.

**The affine path condition.** Write a weight-$k$ label as $0^i s0^j$ where $s$ starts and ends in 1. Varying $i$ downwards by one until $i=0$ gives a directed path with $a-1$ edges, where the outer circular distance in the lower necklace is $a=i+j+2$. All labels in this path belong to one candidate insertion run. Its two endpoint contexts have weight $k-1$, and all interior contexts have weight $k$. Once endpoint colors $c(U),c(V)$ are fixed, the parity of matching labels on the path is forced by the affine edge equation. At $k\ge2$ it is $(a-1)+c(U)+c(V)$ modulo two. If it is zero use no matching label; if one choose exactly one spot. Every weight-$k$ context occurs in the interior of exactly one such path: its first and last ones determine its core. Thus choosing the path bit positions consistently with the prescribed parities extends the labels to all weight-$k$ contexts.

**Weights one and two.** Match the weight-one necklace using the $n$-word whose only 1 is at position 2 from the left (one-based). Write $c_j$ for the color of a context with a single 1 at position $j$. Integrating along the weight-one path from the zero state with its prescribed split gives $c_j=j+[j\ge2]$ modulo two. A weight-two necklace has two distances whose sum is odd. A zero run of length $R$ has endpoint positions $R,n-R$, so its required parity is $R+[R\ge2]+[n-R\ge2]$. Exactly the odd lengths $3\le R\le n-3$ are demanded. This gives one upward run for every weight-two necklace except the deletion and the one already matched at weight one. Write the demanded distance as $2d=R+1$ and the other distance as $t=m-2d$, which is odd and at least 3. Insert at $q=d$ except when $d$ is odd and $d>t$, when the insertion is at $q=d+1$.

**Weight three, before the adjustment.** First compute using the unadjusted midpoint $q=d$ throughout. The weight-three necklaces already matched from below have distances $(d,d,t)$ up to cyclic rotation, with $d\ge2$ and odd $t\ge3$. Different weight-two sources have different targets: the repeated distance identifies $d$, including the equilateral case in which all distances give the same $d$.

For a two-one context with positions $i<j$ the integrated color in this provisional construction is

$$c(i,j)=1+i+[\,j-i\text{ odd},\ j-i\ge3,\ i+j<n\,]\pmod2.$$

Indeed its path has $R=n-(j-i)$ edges and starts at the one-hot color $c_R$. The context is $R-i$ edges along the path. A demanded midpoint edge is among those traversed exactly when $i+j<n$. For an interior two-one context $R\ge2$, so $c_R=R+1$ modulo two.

For a necklace with oriented distances $(a,b,c)$, consider a run $a\ge2$. Its path endpoints have ones at $(a-1,a+b-1)$ and $(b,b+c)$. Substitution gives its forced demand

$$D_a=b\bmod 2\ \mathbin{\oplus}\ [\,b\ge3\text{ odd},\ a\le c\,]\ \mathbin{\oplus}\ [\,c\ge3\text{ odd},\ b\le a-2\,].$$

For $a=1$ put $D_a=0$. The resulting cases are as follows.

- If all three distances are odd and at least three, $D_a=[a>c]\oplus[a>b]$. Three distinct distances demand only the median. Two tied minima or three equal distances demand none and are matched below. Two tied maxima $(d,d,t)$ with $d>t$ are provisionally matched below but demand both $d$ gaps.
- If all distances are at least two and only one, say $a$, is odd, the demands are $D_a=0$, $D_b=[b>c]$, $D_c=[c>b]$. Equal even distances give a match from below.
- If exactly one distance is one, rotate to $(1,b,c)$. For $b,c$ odd, only $b$ is demanded; for $b,c$ even, only $c$ is demanded. With distances $(1,1,m-2)$ only the long distance is demanded. None of these is provisionally matched from below.

**Repair of the tied maxima.** For each odd $d>t\ge3$ the specified lower modification moves the midpoint insertion one slot forward, so the target changes from $(d,d,t)$ to $(d+1,d-1,t)$. Swapping these two adjacent matching-label positions on the lower path flips the color of just their intervening two-one context. Its two weight-three completions, with missing bits 01 and 10, are exactly the old and new targets. A single endpoint demand in each changes. In the old target the position moved forward into the second $d$-gap, so this gap's demand changes from one to zero. In the new target the old position lies in the gap $d+1$, so its sole demand changes from one to zero. Equivalently, in terms of the cyclic formula toggle $D_a$ at the old orientation $(a,b,c)=(d,t,d)$ and the new orientation $(a,b,c)=(d+1,d-1,t)$. Old and new targets of distinct repairs never collide. Each old target has two equal odd maxima; the new targets have two distinct evens specifying $d$ uniquely, and their remaining odd distance is $t$. Thus all weight-three necklaces now have either one required insertion run or one lower match, respectively.

The only weight-three periodic case is an equilateral triple $(d,d,d)$ with $m=3d$, $d$ odd and $d\ge3$. Its primitive period is $d$. Its lower match comes from centering the distance $2d$ of the unique weight-two source $(2d,d)$. The three repeated insertion descriptions in the long word are the same omission label modulo the true period. The upper demands are zero there.

**Distinct weight-four targets.** In each required distance $a$ split it as $(1,a-1)$, except the distance $m-2$ in $(1,1,m-2)$ which is split as $(3,m-5)$.

- If all original distances are at least two the demanded distance is at least three, even after the tie repairs. The output then contains exactly one unit spacing, which identifies the split and recovers the original.
- From $(1,b,c)$ with both $b,c$ odd, the result is $(1,1,b-1,c)$, a consecutive pair of unit spacings followed by an even and then an odd distance.
- From $(1,b,c)$ with $b,c$ even and $c\ge4$, the result is $(1,b,1,c-1)$ with separated unit spacings. The other distances' parities distinguish their roles. For $c=2$ the output has three unit spacings and $b=m-3$.
- From $(1,1,m-2)$ the output is $(1,1,3,m-5)$, a consecutive unit pair followed by an odd and then an even distance.

These descriptions are individually injective and pairwise disjoint. Weight four contains no deleted necklace for the stated orders. The affine path argument therefore completes the construction.

[check_first_layers.py](check_first_layers.py) builds the labels, checks every necklace incidence through weight four, integrates the proposed edge labels from the zero state, and checks every affine equation of weight at most three. [fourth_diagnostics.py](fourth_diagnostics.py) computes what these exact choices demand at the next layer. At $n=6$ every fourth-layer necklace has the correct number of forced runs. At $n=8$ the already matched $(1,1,4,3)$ still demands its last two gaps, while the unmatched $(1,2,3,3)$ demands its last three. Thus a general fourth-layer result would require revised earlier choices or another construction.
