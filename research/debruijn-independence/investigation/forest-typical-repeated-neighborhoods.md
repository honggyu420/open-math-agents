# Sharpness throughout binary neighborhoods of typical repeated-mask lifts

Let $m=pq$, with $p,q\ge3$ odd. Consider every nonempty circular descent mask of primitive period $p$. Choose a marked bond in one primitive rotation, equivariantly, and start a block at the 0 after that bond. Its $q$ copies give a block lattice. If the marked gaps in one block have lengths $g_1,\ldots,g_r$, then a regular block has the form $0^{k_1}1^{g_1-k_1}\cdots 0^{k_r}1^{g_r-k_r}$, with $1\le k_i<g_i$. It starts at 0 and ends at 1. Its $a=\prod_i(g_i-1)$ possible decorations are distinct on their $p-2$ interior bits. Here $a\ge2$ since the gaps sum to an odd number and are all at least two.

**Simultaneous extension.** Fix $p$ and suppose $q\ge9$. There is one binary independent set sharp on every necklace of every such descent mask. For each individual mask center, a fraction at least

$$
 1-2^{\,1-(2/3-H_2(1/8))q}
$$

of its $a^q$ rooted decoration strings have a stronger property. Every binary circle within $\lfloor q/8\rfloor$ arbitrary bit changes of such a lift is sharp for that same independent set. Here $H_2$ is binary entropy and $2/3-H_2(1/8)>0.12$. The construction works with either loop convention.

**All periods together.** If the least prime factor $s$ of the odd composite $m$ is at least 11, the same conclusion holds simultaneously for *every* nonempty imprimitive descent mask at $m$, including masks of different periods. The common binary radius is then $\lfloor s/8\rfloor$, and the exceptional fraction bound at a center of primitive period $p$ uses its own $q=m/p$. In particular at an odd prime square $m=s^2$ the radius is $\lfloor\sqrt m/8\rfloor$.

## Forgetting the two block endpoints

On a physical circle whose descent mask is within $2h$ bond changes of a proposed center $D$, use the block lattice prescribed by $D$. Here $h=\lfloor q/8\rfloor$ in the fixed-period theorem and $h=\lfloor s/8\rfloor$ in the all-periods theorem. The next section shows that any two eligible completions at distance at most two bits have the very same physical center. In particular the lattice is unambiguous.

Project each block onto its $p-2$ interior binary letters, ignoring its first and last sites. Use the odd-order context coloring on this projected alphabet. Specifically $c_j$ uses the ordered projected decorations of the $q-1$ blocks after block $j$. These colors alternate on every primitive projected period, except for one equal neighboring pair. At site $u$ of block $j$, numbered from zero, take the provisional bit $c_j\mathbin{\rm xor}(u\bmod 2)$. Change its last-site 1 to 0 when $c_j=c_{j+1}=1$. On a primitive projected period $d$ in blocks the resulting pattern has exactly one equal edge in $pd$ physical sites, a $00$. [Odd-order coloring](../odd-proof.md) · [Block extension](forest-synchronized-block-extension.md)

This defines an independent set on the union of all windows with an eligible completion. Every membership decision ignores the bit at the omitted site. At an interior site it depends only on the other blocks. At either block endpoint the entire projected decoration string is already known. Two consecutive omissions with different eligible completions share the same center. Within a block their other blocks agree and the two provisional values are opposite. Across a boundary their projected strings agree, since only the two omitted endpoint bits could differ. The last-site correction then prevents a selected pair. Unassigned windows receive zero. Constant circles and their one-bit changes cannot be eligible: synchronization with their own shifts would give the same physical nonconstant center at two different phases.

If the primitive period of the full blocks is $e$ and that of their projections is $d$, there are $e/d$ equal edges in the genuine period. The binary period really is $pe$, since uniqueness of the center makes every binary rotational symmetry preserve the lattice. The pattern is therefore sharp whenever $e=d$. All regular lifts satisfy this equality by injectivity of the interior projection. This includes lifts of shorter primitive binary periods.

## Separating competing centers

For a fixed period $p$, any distinct physical $p$-periodic masks are at Hamming distance at least $q$. Each bit change on a circle alters at most two descent indicators. If two eligible binary circles at distance at most two bits had different centers, the centers would be at distance at most $4h+4$. For odd $q\ge9$, we have $4\lfloor q/8\rfloor+4<q$, proving fixed-period synchronization.

For general periods $p,p'$ dividing $m$, distinct periodic binary masks have distance at least $\min(m/p,m/p')$. To see this put $g=\gcd(p,p')$. In a fixed residue modulo $g$, a period of length $\mathrm{lcm}(p,p')$ compares every pair of entries of two binary lists of lengths $p/g$ and $p'/g$, because these lengths are coprime. In a residue with a disagreement, the number of such pairs is at least the shorter list length. If one list is constant, a differing entry meets every element of it. If both are nonconstant, each entry of either meets at least one opposite value. Multiplying by $m/\mathrm{lcm}(p,p')$ proves the lower bound. Every imprimitive center at $m$ repeats at least $s$ times, and $4\lfloor s/8\rfloor+4<s$ under the stated hypothesis. Thus the same argument identifies the center across all eligible periods.

## Stability under arbitrary physical bit changes

Take a regular decoration string at block distance greater than $h$ from every imprimitive string on its alphabet. Changing at most $h$ physical bits alters at most $h$ block interiors. Their new projected string still has full period $q$. Indeed if the new projection had a proper period $d\mid q$, one could replace any nonregular projected letter of its shorter template by an arbitrary regular one. This would give an imprimitive regular decoration string at distance at most $h$ from the original, because a nonregular projected letter already disagreed with every original regular letter. The new circle has a full-period projection, so its own full block period is also $q$. Its descent mask moved at most $2h$ bonds from the center, hence it is eligible and sharp.

There are at most $\sum_{d=1}^{\lfloor q/3\rfloor}a^d\le2a^{q/3}$ imprimitive strings on the regular alphabet. A radius-$h$ Hamming ball in $q$ letters of that alphabet has size at most $2^{qH_2(1/8)}(a-1)^{q/8}$. Dividing their product by $a^q$ gives the claimed exceptional fraction: $(a-1)^{1/8}/a^{2/3}$ decreases for real $a\ge2$ and is largest at $a=2$. Thus the same bound applies at every center without dependence on the size of its decoration alphabet.

The construction proves simultaneous sharpness on the specified neighborhoods. The words with degenerate projected periods and the unresolved region away from the centers still matter for the full conjecture.

The [exact checker](check_typical_repeated_neighborhoods.py) enumerates the full two-bond neighborhood at $p=3,q=9$ and checks consistency and all outgoing shifts. It finds 4,312 sharp necklaces among 4,380 touched, including all regular lifts and all 11,664 single-bit modifications of the 432 robust rooted arrays. It also verifies the cross-period distance inequality on five small period pairs.

## A radius approaching one sixth of the circle

At $m=3q$ with $q$ an odd prime tending to infinity, take just the period-three center. The three phases of that center differ at $2q$ bonds, so the proof uses only $4h+4<2q$. The two regular blocks are 001 and 011. The only imprimitive strings of $q$ projected letters are constant, so a regular lift with $b$ occurrences of 001 has distance $\min(b,q-b)$ from them. For uniform regular decorations $b$ is binomial with parameters $q,1/2$. Taking

$$
 h=\left\lfloor q/2-\sqrt{q\log q}-1\right\rfloor
$$

satisfies the separation condition for large $q$. The elementary binomial tail bound $\Pr(|b-q/2|\ge\sqrt{q\log q})\le 2q^{-2}$ shows that a single independent set is sharp throughout every radius-$h$ binary Hamming ball around at least a $1-2q^{-2}$ fraction of the $2^q$ regular lifts. In physical units $h=(1/6-o(1))m$.

For a uniform improvement in the fixed-period theorem, the radius can be any fixed $(1/4-\varepsilon)q$ rounded down for all sufficiently large $q$, with exponentially few exceptional lifts. To verify this, fix a proper divisor $d$ of $q$. In each residue class of $q/d\ge3$ independent letters, the distance to its most frequent letter is at least one third of the class size times the fraction of triples with nonidentical entries. Indeed a uniformly chosen triple has an average of three times the global nonmodal fraction of entries relative to that class's modal choice, and every nonconstant triple contains at least one such entry. The expected nonconstant triple fraction is $1-a^{-2}\ge3/4$. Summing over the $d$ classes gives mean distance at least $q/4$ to the nearest $d$-periodic template. Changing one letter changes this distance by at most one. The bounded-differences inequality gives lower-tail probability at most $\exp(-2\varepsilon^2q)$. Summing over proper divisors contributes at most $q\exp(-2\varepsilon^2q)$. The separation inequality $4h+4<q$ then holds for large $q$. Across all centers one can use $(1/4-\varepsilon)s$ rounded down as $s$ tends to infinity.
