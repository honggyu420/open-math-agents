# A single pivot repair across every descendant size

Fix odd $A>B\ge3$ with $A\ne3B$ and put $m=20A+3B$. Take the [fourteen seventeen-mark necklaces](adaptive-pivot-repairs.md), together with **every** translation of **every** nonempty subset of their sites. On this hereditary domain there is a rotation-equivariant, deletion-compatible selector with the following stronger properties.

* On the first seventeen-mark word, replace pin 2 by pin 5. The other thirteen words keep their lexicographically smallest maximizing pin.
* Every pure descendant, of every size, has phase zero at some maximizer of the alternating gap score.
* Each almost-pure descendant chooses an endpoint of its even gap.

These conditions cover incidences shared between different parent patterns and different sizes. A single top pin repairs the original implication obstruction even when all descendants must be solved simultaneously. Every prime circumference of the form in question is covered since $A=3B$ gives $m=63B$.

## The finite reduction

An arc has signature $(u,v)$ when it contains $u$ copies of $A$ and $v$ copies of $B$. Every arc has $0\le u\le20$, $0\le v\le3$. If two signatures give the same length and differ, then writing $A/B$ in lowest terms its numerator is at most three. Since both parameters are odd and $A>B$, the only possible physical collision is $A=3B$. Thus each physical gap identifies its signature throughout the claimed domain. The constituent site configurations have no stabilizer since a repetition count in the signature gap tuple would divide both 20 and 3.

For every pure word the alternating score at any root equals $m$ minus twice the length of a union of disjoint gaps. Hence a tie between two sites with distinct coefficient pairs can occur only where $A/B$ is a ratio of positive integers with numerator at most three. The only walls strictly above one are $3/2$, $2$, and $3$. The first two require an even parameter after reduction and the third is excluded by hypothesis. The four open chambers admit the representatives below. Within each, every phase, comparison, physical identification, and checked parity remains constant, since the residue of every gap length modulo two is $u+v\bmod2$. This transfers the four finite verifications to the entire parameter range.

| Range of $A/B$ | Representative $(A,B)$ | Pure masks | Almost-pure masks | Direct distance checks |
| --- | ---: | ---: | ---: | ---: |
| $(1,3/2)$ | $(7,5)$ | 14,704 | 76,358 | 194,094 |
| $(3/2,2)$ | $(5,3)$ | 14,704 | 76,358 | 194,094 |
| $(2,3)$ | $(7,3)$ | 14,704 | 76,358 | 194,094 |
| $(3,\infty)$ | $(11,3)$ | 14,704 | 76,358 | 194,094 |

The [direct verifier](check_adaptive_pivot_cone.py) builds all pure and almost-pure descendants by deleting physical sites. From a pure tuple it deletes one site and then either endpoint of the resulting even gap. This visits exactly the required shapes: between successive survivors of a pure descendant lie an even number of omitted sites and they can be removed in adjacent pairs. For an almost-pure descendant, restore a site inside its unique even gap so that both gaps become odd and apply the pure case. The odd length of every gap in the original seventeen-mark circle ensures such a site exists.

The rank file lists, in succession, the chosen clockwise mark rank on each pure necklace and the chosen even-gap endpoint (zero for first, one for second) on each almost-pure necklace. The canonical keys encode $(u,v)$ as $4u+v$. Pure keys begin at their lexicographically least rotation and are ordered by size and then key. Almost-pure keys start with their even gap and are ordered by key. The verifier reconstructs all physical site coordinates, verifies the promised maximizing and pinned sites, and checks both families of nonwinner deletion parities directly. The [skeleton lifting theorem](skeleton-lifting.md) applies inside the hereditary domain because its recursive queries and parity checks only use subsets.

The four rank files are in the repository's certificates directory, named by the representative parameters. Run the verifier with **python3 investigation/check_adaptive_pivot_cone.py**.

