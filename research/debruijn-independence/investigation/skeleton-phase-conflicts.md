# Independent sets on the pure necklaces

At odd prime circumference, the hypotheses of the [skeleton lifting theorem](skeleton-lifting.md) admit a second finite formulation. Each pure necklace contributes an odd cycle. Each one-even-gap necklace contributes a complete bipartite family of conflicts between specified positions on those cycles. The skeleton is feasible exactly when the resulting graph has an independent set that attains the maximum size on every pure cycle simultaneously. The graph may have loops or repeated edges. A loop forbids its vertex.

For a pure necklace of size $k$, index marks clockwise by $j$ modulo $k$. If its chosen mark has index $t$, set $E_j=[t-j]_k\bmod 2$. On a nontrivial pure cycle this selects $(k-1)/2$ pairwise nonadjacent positions. Its unique consecutive pair of zeros starts at $t$. Conversely every maximum stable set of an odd cycle has exactly this form. Set the singleton phase to zero.

Consider a one-even-gap mask $A$ with even gap $p$ to $q$, and let $s$ be the next mark after $q$, taking (s=p) for a two-mark mask. A phase of one can *demand* an endpoint as follows.

| Pure mask and phase position | Demanded winner on $A$ |
| --- | --- |
| $A$ with $p$ removed, phase at $q$ | $p$ |
| $A$ with $q$ removed, phase at $s$ | $q$ |
| $A$ with $j$ inserted in the even gap, phase at $j$ | $q$ |
| The same completed pure mask, phase at $q$ | $p$ |

Include all insertions that split the even gap into two odd gaps of length at least three. Each row refers to its rotation-canonical pure cycle. Join every phase demanding $p$ to every phase demanding $q$.

To verify the first two rows, suppose $q$ wins. After erasing $p$ the smaller winner must be at even clockwise distance from $p$. The distance from $p$ to $q$ is even, so the required phase at $q$ is zero. If $p$ wins and $q$ is erased, the distances from $q$ to $p$ and from $q$ to $s$ are both odd, so the phase at $s$ must be zero. On an upper pure completion obtained by inserting $j$, a phase of one at $j$ forces the later endpoint $q$. A phase of one at its successor $q$ forces the earlier endpoint $p$. If both phases are zero then $j$ itself won and its deletion is exempt. These are all the skeleton requirements. Hence a simultaneous maximum stable choice is feasible exactly when its active phases give compatible endpoint demands. An endpoint with no demands may be chosen arbitrarily.

## Two small decision formulations

Given the one-even endpoint choices, each of their opposite demands forbids a phase $E_j$. Let $Z$ be the positions forbidden on a particular pure cycle. An admissible pure choice exists exactly when $Z$ contains **no three distinct positions whose three circular index gaps are all odd**. To see this, list the nonempty $Z$ in cyclic order. A phase sequence has one defect $00$ and otherwise alternates. Between consecutive prescribed zeros, an odd index gap requires an odd number of defects and an even gap requires an even number. Exactly one of the gaps must therefore be odd. Conversely this suffices: alternate on every even gap and use a single $00$ on the odd gap. The empty $Z$ allows every pure choice. The number of odd gaps sums to an odd number modulo two. If at least three of them are odd, start at the beginnings of three successive odd gaps. The three arcs between these marks contain respectively one, one, and an odd number of odd gaps. This provides the required triple. Conversely such a triple necessarily encloses at least three odd gaps. Thus forbidden triples give a 3-SAT formulation in endpoint bits alone. One forbidden phase can have several different witnesses; use all triples of witnessing endpoint literals.

There is also a 2-SAT formulation **after prescribing a single phase bit per pure necklace**. Choose the pivot at index zero by relabeling. Write $k=2h+1$. Forbid two adjacent ones by binary clauses. If $E_0=0$, require a one in each of the pairs $(1,2),(3,4),\ldots,(2h-1,2h)$. If $E_0=1$, its two neighbors are already zero, so require a one in $(2,3),(4,5),\ldots,(2h-2,2h-1)$. In each case the requirements are exactly attainment of $h$ ones on the cycle. For a fixed pivot value these are ordinary binary clauses. Before fixing the pivot they are $k-2$ ternary clauses. All conflicts outside the cycle are binary, either directly or through one endpoint variable for the entire biclique. Fixing one phase per pure necklace therefore gives a polynomial-time extension test by implication-graph reachability.

## Certificates and reproduction

The [compact DIMACS generator](compact_skeleton_cnf.cpp) uses the pivot clauses and the two demand lists above. On even gaps of length two, four or six it emits the conflict edges directly. On longer even gaps it introduces one Boolean endpoint to factor the biclique. Its gap-tuple enumeration is independent of the [bitmask certificate verifier](prime_skeleton_sat.cpp).

| Circumference $m$ | Compact SAT variables | Clauses | Physical skeleton deletions checked |
| ---: | ---: | ---: | ---: |
| 53 | 654,257 | 2,911,914 | 1,165,527 |
| 59 | 3,535,810 | 15,798,466 | 6,329,656 |
| 61 | 6,204,914 | 27,755,666 | 11,123,417 |

For example, build the two programs in this directory and run the following commands with CaDiCaL available. Its normal SAT exit code is 10. The compact generator can pipe the instance straight to the solver.

```sh
c++ -O3 -std=c++17 compact_skeleton_cnf.cpp -o compact
c++ -O3 -std=c++17 prime_skeleton_sat.cpp -o verify
./compact emit 59 | cadical --sat -q > model.txt
./compact pack 59 model.txt ranks.bin
./verify check 59 ranks.bin
```

The search used initial candidate ranks formed by shortening long gaps of the preceding prime witness, then adjusting individual pure winners to reduce incompatible demands. This only changes the preferred variable polarities for SAT search. An optional raw seed rank file can be passed as the final argument to both `emit` and `pack`. The final physical parity check needs only the rank stream. The [lifting theorem](skeleton-lifting.md) turns the verified finite skeleton result into a full graph result at the specified circumference.
