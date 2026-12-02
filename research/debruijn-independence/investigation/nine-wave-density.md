# Exact nine-mark coverage of the seven-odd-gap wave

On odd circumferences \(m\) coprime to 105, retain the [seven-odd-gap wave](seven-odd-gap-waves.md) and allow no new births above radius two. As \(m\) tends to infinity through these circumferences, the proportion of **uniformly counted pure nine-mark gap shapes** whose top row has one defect is exactly

\[
\frac{1,485,959,754,031,231}{1,641,617,159,765,625}
=0.905180446726923\ldots.
\]

Every passing pure nine is in the domain of a single deletion-hereditary selector which already admits all seven-odd-gap masks and all [long-gap masks](seven-wave-all-long.md). This is a density of unweighted shapes. Counting decorated binary necklaces instead would weight a gap list by the product of its nine gap weights \(g_i-1\); the displayed fraction makes no claim about that distribution or about the fraction at an individual circumference.

## The hereditary domain

Use the specified bit on every one-even-gap endpoint word. Admit a mask precisely when every pure subset of cardinality at least three has exactly one defect in its cyclic deletion row. This condition is hereditary by definition. Every admitted nonempty mask is primitive even at a composite circumference. Indeed, if it repeats \(d>1\) times, take a fixed mark and its copies separated by \(m/d\). These form a pure \(d\)-mark subset with constant gap, since \(m\) and \(d\) are odd and nonadjacency rules out unit spacing. Its \(d\) deletion words are identical up to rotation, so its row has \(d\) defects. The [skeleton lift](skeleton-lifting.md) applies to the admitted domain: every pure subset passes its own test, and all one-even endpoint implications hold by propagation. Singleton choices are predetermined. All nine-point pure circles passing the top test are admitted, since their proper pure subsets have at most seven marks. All their nonempty submasks are admitted by the same selector.

For a direct failure at \(m=41\), take the nine gaps \((3,5,5,3,5,5,3,7,5)\). The adjacent radius-two window bits, starting at successive ordinary gaps, are \(110110110\). They have three rises at distance three apart. The upper row must have falls at all three positions. A nine-row with one defect has four nonadjacent falls, and none of the three intervening intervals of length three has room for a fourth fall nonadjacent to both its ends. Thus even an arbitrary upper row obeying the original lower implications cannot fix this example while keeping these exact lower decisions.

## Equal-volume chambers and exact verification

The eight positive cumulative positions of a rooted nine-circle, normalized by \(m\), lie in the ordered open unit simplex. The integral parts of their fifteenfold multiples, listed by increasing fractional part, specify one of \(15^8\) equal-volume cells. The fractional ranks cannot tie at an actual allowed circumference. Using representatives on circumference 135, the positive marks have distinct residues 1 through 8 modulo 9 and reside in their assigned integer bins. Every five-gap lower window has a fifteen-grid address invariant on the cell. Its state is waiting, reached zero, or reached one, except that the special address \((2,4,6,8,10)\) may be waiting or reached zero according to its seven-affine comparison. Enumerate both possibilities independently at every special occurrence. On the radius-three top row, an active middle flips; if only a neighbor was active the output is zero; all other centers stay at one. Count equal adjacent bits.

| All possible fillings on the fifteen-grid cell | Rooted cells |
|---|---:|
| Exactly one defect for every filling | 2,319,878,475 |
| More than one defect for every filling | 243,012,132 |
| Depends on the filling | 18 |

To enumerate the coarse cells efficiently, fix the clockwise residue order modulo 9. Its cyclic increments \(r_i\in\{1,\ldots,8\}\) specify the normalized positions up to rotation of the root. Put \(D=\sum r_i/9\). Physical gaps on circumference 135 have the form \(9x_i+r_i\), where the nonnegative quotients have sum \(15-D\). The checker runs through the 4,492 rotation classes of residue orders and all such weak compositions, weighting each by the orbit size of the residue order to recover rooted counts. A five-gap address uses only affine integer expressions in the quotients once the residue order is fixed.

The 18 unresolved cells form two rotation classes whose circumference-135 representatives have gap lists

\[
(1,19,19,19,19,19,11,17,11),\quad
(10,19,19,19,19,19,11,17,2).
\]

These are representatives of geometric chambers rather than constraints on the parities of their individual lengths. Refine the eight ranked fractions inside each cell into seven equal subintervals. Each of the \(7^8\) fine cells has equal volume. Their normalized representatives have circumference 945 and distinct fractional parts on the 105-grid, which decides the seventh-affine comparison as well as all previous tests. Direct physical evaluation gives exactly 1,873,478 passing fine cells in each of the two coarse classes. The full numerator is therefore \(2,319,878,475\cdot7^8+18\cdot1,873,478=13,373,637,786,281,079\) out of \(105^8=14,774,554,437,890,625\).

For the asymptotic interpretation, writing \(g_i=3+2z_i\) turns the uniformly counted rooted shapes into uniform weak compositions of \((m-27)/2\) into nine parts. Their normalized shape measures converge to uniform volume in the simplex. The finite rational chamber boundaries have measure zero. Counting rotation classes gives the same fraction because every nine-mark orbit has nine elements when \(3\nmid m\). Run the [standalone checker](check_nine_wave_density.cpp) with assertions enabled:

```sh
c++ -O3 -std=c++17 investigation/check_nine_wave_density.cpp -o /tmp/check-nine-wave-density
gzip -dc investigation/seven-wave-chambers.bin.gz | /tmp/check-nine-wave-density
```
