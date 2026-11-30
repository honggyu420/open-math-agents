# Two nested scales of Dyck bridges

Let $n=2h\ge22$ and $m=n+1$. One directed cut preserves the contribution of every necklace from the [nine-bit bridge](forest-dyck-bridges.md), gains a further $30C_{h-6}$ selected words, and turns that many additional primitive necklaces per sign sharp when the gains are summed over surpluses three and five.

At positive surplus three it is sharp on exactly
$$
 C_h-C_{h-1}+3C_{h-5}+19C_{h-6}
$$
primitive necklaces, an asymptotic fraction $3103/4096$. At positive surplus five it makes $11C_{h-6}$ additional primitive necklaces sharp over the [odd-cluster construction](forest-odd-clusters.md), increasing its asymptotic fraction from $1/2$ to $1/2+11/4096$. Both negative surpluses have identical counts. All other surplus layers keep their odd-cluster contributions. These are partial results for the full graph in both loop conventions.

## Which core is used

Take the following eligible primitive Dyck excursions:

* All excursions $P$ of length $m-11$.
* Excursions $Q$ of length $m-9$ whose interior consists of two or more nonempty primitive Dyck excursions.

Both lengths exceed $m/2$. Two eligible cores cannot occur in the same circle: two distinct complete Dyck excursions are disjoint or nested, and disjointness here is impossible. At different lengths the only possible strict nesting would be $Q=1P0$. This is precisely the excluded case. The same uniqueness holds for a visible context.

Start at the odd-cluster colors. A context containing an eligible $Q$ uses the published [nine-bit table](forest-bridge-nine.txt). A context containing an eligible $P=1E0$ uses an eleven-bit exterior table. Write it as $aPb$, with $|a|+|b|=9$, and flip when $a*b$ appears in the table. Use the [even table](forest-bridge-eleven-even.txt) when the number of permissible unwrappings of $E$ is even and the [odd table](forest-bridge-eleven-odd.txt) otherwise. All other contexts keep their old colors.

As in the nine-bit transfer theorem, every context adjacent to a flipped one retains the whole $E$. Substituting $10$ or $1100$, according to the wrapping parity, preserves the old color on every endpoint where an agreement can change. The finite test ranges over all $2^{11}$ exteriors at each of these two representatives. It preserves every agreement count, except for exactly $22$ exteriors of each of surpluses $\pm3$ and $11$ exteriors of each of surpluses $\pm5$, where an agreement count of three falls to one. Both tables improve the same set of exteriors. Replacing one nonempty excursion by another preserves the old full-circle odd-run count because all its letters are internally matched and it continues to separate any neighboring unmatched letters. Thus every positive finite gain gives a truly sharp primitive circle at the actual length. [Direct verifier](forest-nested-check.py)

## Why every previous gain survives

Consider a length-$(m-9)$ core excluded by the new hierarchy. It is exactly $Q=1P0$. Its six formerly improved circles have eleven-bit exterior $0z1$ when read from $P$, where $z$ is one of the six nine-bit targets. Both new tables improve all six of these exteriors, a condition checked individually. Hence the new construction is nondecreasing on every circle even relative to the nine-bit repair.

There are $C_{h-6}$ smaller cores $P$. Of the $C_{h-5}$ larger cores, exactly $C_{h-6}$ have the excluded form $1P0$. Subtracting the three old surplus-three gains per sign for each excluded core and adding the 22 new ones gives $19C_{h-6}$ extra sharp circles per sign at that surplus. The additional 11 surplus-five circles per sign give the rest. A global selected word occurs in the two possible completed necklaces, so the global cut gains $30C_{h-6}$ words. The asymptotic fractions use $C_{h-j}/C_h\to4^{-j}$ and the fact that the number of primitive length-$(2h+1)$ necklaces of any fixed signed odd surplus is asymptotic to $C_h$.
