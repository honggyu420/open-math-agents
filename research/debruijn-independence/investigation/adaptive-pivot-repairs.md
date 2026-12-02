# Repairing the fourteen seventeen-mark pivot constraints

Consider the fourteen pure necklaces in the [smallest-rotation obstruction](smallest-pivot-chamber.md), with circumference $20A+3B$ and odd $A>B\ge3$. Impose all their upper deletion constraints on the shared sixteen-mark children. Initially every pure necklace must have phase zero at its lexicographically smallest maximizing rotation.

**Exactly six of the fourteen necklaces can repair the system by switching a single pin to another maximizing rotation.** Each row below gives *every* replacement that works with the other thirteen pins fixed. Positions start at zero in the displayed clockwise gap word. The gap letters have lengths $a=B$, $b=A$, $c=2A+B$, $d=3A$.

| Pure gap word | Original pin | All successful alternative maximizing pins |
| --- | ---: | --- |
| abbadbbbadbbbbbbd | 2 | 5, 7, 10, 12, 14, 16 |
| abbadbbbbbadbbbbd | 2 | 5, 7, 9, 12, 14, 16 |
| abbadbbbbbbdabbbd | 2 | 5, 7, 9, 11, 14, 16 |
| abbadbbbbdabbbbbd | 2 | 5, 7, 9, 12, 14, 16 |
| abbbbbdabbbdabbbd | 2 | 9, 11, 14, 16 |
| adbbbadbbbadbbbbb | 16 | 2, 4, 7, 9 |

If the new pin may be any site, all fourteen necklaces admit a single-pin repair. Thus the inconsistency uses every original pin. Moving *every* original pin clockwise by one site also gives an inconsistent system on these same fourteen necklaces.

For verification, give each necklace a candidate leader $t$. A pin at $q$ permits $t$ exactly when $[t-q]_{17}$ is even. Deleting site $j\ne t$ then demands the bit $[t-j]_{17}\bmod2$ on its child. The child is identified by the ordered list of fifteen ordinary gap letters, starting immediately after its even gap. These ordinary lengths are pairwise distinct throughout $A>B>0$, and the circumference determines the missing even length. Thus this identification includes *all* physical coincidences throughout the indicated range. The alternating-score maxima are likewise constant on this range by the coefficient comparisons in the original obstruction verifier. The [companion checker](check_adaptive_pivot_repair.py) enumerates the seventeen possible leaders for every word and finds mutually consistent ranks by domain propagation and exhaustive branching.

These repairs apply to the stated fourteen pure necklaces and all their upper deletions. A repair may require another choice when additional necklaces or additional sizes share the same children.

