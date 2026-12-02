# One fixed angular axis permits sharp cuts in every tested even order

The following uniform condition on the binary context colors is stronger than merely asking for an extremal independent set. Each nonzero complemented-rotation orbit must be perfect or have exactly two defects, and its two possible normalized color changes must respect prescribed angular directions. The condition currently admits exact loop-retained and rail-transferred simple solutions at every even order from 2 to 20. The graph maxima themselves were known. Here the same Fourier-defined local clause system works at all these orders. Existence at every even order remains open.

## One local clause per word

Let $Z=\sum_{j<n}a_j\zeta^j$, $\zeta=e^{i(\pi-\pi/n)}$, as in the [disk construction](forest-translated-disks.md). For $Z\ne0$ calculate the sign $s$ of the real part of $(1-\zeta)Z$. Break a zero-real-part tie by the sign of its imaginary part. On the prefix and suffix context colors $c_u,c_v$ impose

$$s>0:\quad c_u\lor c_v,\qquad s<0:\quad \neg c_u\lor\neg c_v.$$

When $Z=0$ require $c_u\ne c_v$, so these orbits alternate perfectly with either phase. This is a Boolean formula with at most two literals per clause.

Let $z=(-1)^P Z$ where $P$ is the word's weight parity. A complemented shift rotates $z$ by $\delta=\pi/n$ while toggling $P$. Consider the heights $\Im z$ of these successive normalized points, with the real-part tie breaker above equivalent to an infinitesimal common rotation of the axis. From the previous point $e^{-i\delta}z$ to $z$, the height increases precisely when $\Re(e^{-i\delta/2}z)>0$. The displayed clause says the normalized endpoint bit $c+P$ may not decrease on an increasing step, and may not increase on a decreasing step. Indeed the two parities toggle, converting the forbidden normalized pair into one forbidden monochromatic pair of physical colors. The real projection used by the clause is the stated one because $1-\zeta=2\cos(\delta/2)e^{-i\delta/2}$. An infinitesimal common rotation resolves every nonzero tie coherently since at each finite order there are finitely many scores. On a nonzero orbit the heights have one increasing and one decreasing arc. The normalized bits are therefore constant or change exactly twice.

On the positive-sign clause the indicator of a bichromatic arc is $2-c_u-c_v$, whereas on the negative-sign clause it is $c_u+c_v$. Zero-amplitude arcs are always bichromatic. The number of selected words is half the sum of these indicators, making the objective linear on feasible colorings. Another route to optimization fixes perfect phases by unit constraints. For an initially satisfiable 2-CNF, any unsatisfiability produced by a set of unit constraints is already witnessed by at most two of those units, by implication propagation. This gives a conflict graph on individually feasible orbit phases: two options conflict if their required unit assignments cannot coexist. The jointly feasible options are exactly its independent sets. Choosing the most perfect full-length orbits maximizes the size, since all other full-length orbits have the same unit deficit and the shorter orbits here are already perfect.

The ordinary [translated disks](forest-translated-disks.md) and [joint orbit apertures](forest-orbit-apertures.md) satisfy the signed clauses. Their transitions occur only around the real-axis crossings. At each crossing the normalized square wave retains its direction after being made constant across a consecutive block contained strictly within the appropriate rising or falling semicircle.

## Both conventions are checked directly

The packed files in `certificates/fixed-axis-N.colors.gz` give one bit per context, with the first physical input letter represented by the least significant bit of its integer index. Run `python3 investigation/forest_axis_certificate.py N` to verify a row. The [integer verifier and SAT generator](forest_axis_certificate.py) uses rational Fourier coefficient bounds, checks every local clause, independently checks every ordinary necklace's selected count and verifies the simple set obtained by toggling the $n+1$ words $0^{n-t}1^t$. It enumerates all outgoing edges of every selected simple-graph word. No SAT solver is needed for verification.

| $n$ | Loop-retained cut | Simple independent set |
|---:|---:|---:|
| 2 | 1 | 2 |
| 4 | 6 | 7 |
| 6 | 27 | 28 |
| 8 | 113 | 114 |
| 10 | 465 | 466 |
| 12 | 1,890 | 1,891 |
| 14 | 7,644 | 7,645 |
| 16 | 30,840 | 30,841 |
| 18 | 124,173 | 124,174 |
| 20 | 499,318 | 499,319 |

To reproduce the search, emit DIMACS with `python3 investigation/forest_axis_certificate.py N --cnf search.cnf`. Along with the signed clauses it requires at most one monochromatic arc in each ordinary odd necklace. Such a necklace has at least one, so satisfaction attains its upper bound. The rail constraints force the odd-weight rail words into the cut and the even-weight rail words out, and exclude every external neighbor of a newly added even-weight rail word. A SAT assignment from `cadical --quiet -w search.sol search.cnf` can be independently checked and packed with `python3 investigation/forest_axis_certificate.py N --from-solution search.sol`. The generator also supports `--no-rail` when testing the loop convention separately.
