# A primitive descent mask must distinguish distant one-bit decorations

Let $m=n+1$ be odd and composite. Complete a binary $n$-word to a circle of length $m$ by inserting one omitted bit. Root the completed circle at that bit, read the window immediately after it, and mark every circular bond $10$. Two words have the same rooted primitive mask in the sense used here when one can choose a completion of each whose full rooted masks coincide and have rotation period $m$.

Call a set *sharp on a necklace* when its membership on the omissions of that necklace attains the independent-set bound for the odd cycle of distinct rotations. An independent set attaining the full necklace upper bound must be sharp on every nonconstant necklace. The repeated-mask circles used below have at least three descents in length $m$, so their local bounds agree in both loop conventions.

**Theorem.** If an independent set attains the necklace upper bound at odd composite $m$, some primitive rooted descent mask admits two length-$n$ windows with opposite membership differing in exactly one binary letter. Let $p$ be the least prime factor of $m$. The two windows can be chosen to agree on their first and last $n/2-p-1$ letters. In particular all the available rooted descent information, together with these two end segments, still fails to determine the decision. The undetermined middle segment has length $2p+2\le 2\sqrt m+2$.

For $m\ge15$ the proof identifies a single rooted mask on which disagreement is compulsory. It also gives two words of equal weight and opposite membership differing in exactly two positions, with the same mask and end segments. The special proof at $m=9$ identifies two candidate rooted masks, at least one of which has a one-letter disagreement.

## Sampling equal-gap necklaces

Factor $m=pq$, with $p,q\ge3$ odd. Use $q$ blocks $0^{k_j}1^{p-k_j}$ in a circle, $1\le k_j\le p-1$. Its full descent mask $D$ marks exactly the bonds $jp-1$, indexed by their initial site. If the decoration sequence $k$ has least rotation period $e\mid q$, the binary necklace has least period $pe$. Any binary period preserves $D$, hence moves by a multiple of $p$, and returning after that many blocks is equivalent to preserving the decorations.

A sharp independent pattern on the $pe$-cycle alternates except for one $00$ edge. Sample the membership at the $e$ distinct starts $jp$. The forward arcs between successive samples have odd length $p$ and partition all edges in a primitive period. Thus the sample values alternate except for one equal neighboring pair, on the arc containing the defect. If $e\ge3$, no three consecutive samples can be equal.

Whenever $k_j\ge2$, flip the omitted bit at site $jp$ from 0 to 1. The word read after this omission stays unchanged and its new completed mask moves the bond $jp-1$ to $jp$. In coordinates rooted at the omitted site this is one fixed mask $B$, independent of the decorations and of $j$. Its gaps include exactly one each of $p-1$ and $p+1$, with all others $p$, so $B$ is primitive.

## How far from the omission the decision can change

Write $p=2\ell+1$ and $q=2s+1$. Let the baseline circle have $k_j=\ell+1$ in every block. Form the perturbed circle by replacing $k_0$ with $\ell$. The circles differ at exactly one site, physical index $\ell$ in block zero. The perturbed decoration has full period $q$, so its three consecutive sampled values at indices $s,s+1,s+2\bmod q$ cannot all agree.

If $p\ge5$, every block on both circles has at least two initial zeros. If $p=3$ and $q\ge5$, the three chosen starts all avoid block zero. Thus every chosen omission has a sibling with rooted mask $B$ in both circles except for the case $p=q=3$, treated separately below. All three baseline windows are the same word by periodicity. The three perturbed windows differ from that word in exactly one position each. These positions are distinct because the starts are distinct modulo $m$. In particular a perturbed window has the opposite membership to the baseline. Two perturbed windows also have opposite membership and have Hamming distance two. Their weights agree because in each case the same $0$ was changed to $1$.

The circular distances of the altered site from the three omitted sites are, in order,

$$
\frac{m-2p+1}{2},\qquad \frac{m-1}{2},\qquad \frac{m-2p-1}{2}.
$$

These formulas also hold for $q=3$ when the third index wraps to zero. In a word starting immediately after the omitted site, its first and last $r$ letters comprise exactly the other sites at circular distance at most $r$ from that site. Hence all four words agree on those segments for $r=(m-2p-3)/2=n/2-p-1$. Taking $p$ to be the least prime factor yields the claimed universal bound.

## The nine-site exception to the three-start construction

Let $C=011011011$ and $A=001011011$, written starting at site zero. They differ only at site one. Denote the membership of the window obtained by omitting $i$ from $X$ by $X_i$. Flipping the respective omitted bits gives identical rooted primitive masks on each row below. Masks are written starting at the omitted site and a 1 marks the initial site of a descent.

| Windows | Rooted mask |
| --- | --- |
| $C_0,A_3,A_6$ | $\mathtt{001001000}$ |
| $C_2,A_5,A_8$ | $\mathtt{000100101}$ |

Each $A$-window in a row is one bit from its $C$-window. If none of the four comparisons distinguishes membership, $A_3=A_6$ and $A_5=A_8$. On the sharp 9-cycle the single equal edge then lies both on the three-step arc from 3 to 6 and on the three-step arc from 5 to 8. It must be $5\to6$. It is a $00$, so alternation elsewhere gives $A_1=A_3=A_5=A_6=A_8=0$. The omission at site one reads exactly the same word in $A$ and $C$. The two row equalities would therefore give $C_0=C_1=C_2=0$, impossible on the sharp three-cycle. Here $n/2-p-1=0$.

## Number of necessary disagreements on one mask

For every factorization above and either fixed bit $b$, the number of distinct words admitting rooted mask $B$ whose membership differs from $b$ is at least

$$
\left\lceil\frac{(p-2)^3(p-1)^{q-3}-(p-2)}{3}\right\rceil.
$$

Count rooted $q$-decoration strings with the first three letters at least 2, excluding all constant strings. These are exactly the triples of consecutive qualifying samples, counting each possible rooted start once per *primitive* period of each nonconstant decoration necklace. The total is $(p-2)^3(p-1)^{q-3}-(p-2)$. Each qualifying triple contains a sample with membership different from $b$, since $e\ge3$. Each sample lies in at most three such triples. Distinct rooted samples determine distinct binary windows since adjoining the original omitted 0 recovers the rooted decorated circle and all its block letters. Every charged window has the fixed primitive sibling mask $B$. The bound is positive except when $p=q=3$.

## Quantitative loss away from the necklace bound

The counting argument also applies to independent sets of arbitrary size. Write $\Delta$ for the full necklace incidence upper bound divided by two minus the size of the independent set, using the corresponding loop convention. Let $E$ count words on the fixed rooted profile $B$ whose membership differs from a specified bit $b$. Put $a=p-1$, $L=p-2$, $T=L^3a^{q-3}-L$ and let $N_a(q)$ count length-$q$ necklaces on $a$ letters, including constant ones. Then

$$
 3E+6\Delta\ \ge\ T,\qquad
 2E+4\Delta\ \ge\ L^2a^{q-2}-N_a(q).
$$

Indeed on a primitive-period $pe$ binary circle, write $h$ for the number of $00$ edges of its membership pattern. Its deficit in selected incidences is $(h-1)/2$, since each 1 has two incident mixed edges. Two successive samples both equal to $b$ force at least one $00$ on their odd-length intervening arc. An exceptional word can spoil at most three triples. On a decoration necklace of period $e\ge3$ with at least one unspoiled triple there are at least two separate forced arcs, hence odd $h\ge3$. Moreover the number of unspoiled triples is at most $h$, by assigning to each its distinct first arc. Therefore $(h-1)/2$ is at least one third the number of unspoiled triples on that circle. Summing gives the first inequality because the total binary necklace incidence deficit is $2\Delta$: each length-$n$ word occurs in its two completions.

For the second inequality count all rooted pairs of consecutive qualifying sites, including constant decoration necklaces. There are $L^2a^{q-2}$ of them. Each exception spoils at most two pairs and every unspoiled pair forces its own $00$ edge. Subtracting the one free defect in each necklace and summing over all $N_a(q)$ necklaces proves the bound. For example at the infinite family $m=3q$ the second bound forces $(1/16-o(1))2^q$ missing selected words when $E=0$, as $N_2(q)=O(2^q/q)$. These losses apply even when decisions on every other mask remain unrestricted.

Only equality on the single perturbed necklace is needed for the distance theorem at $m\ge15$. An independent set can still use arbitrary decoration-dependent decisions to seek the full conjecture.

The companion enumerates all sharp phases in the radius examples at 474 ordered factorizations with $pq\le501$, checks all decoration necklaces for eight small factorizations, and tests the tradeoffs on every independent pattern at sampled periods three and five. Run `python3 investigation/check_primitive_decoration_obstruction.py`. [Exact companion checks](check_primitive_decoration_obstruction.py)
