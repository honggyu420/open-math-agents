# A universal seven-layer choice with no individual nine-circle obstruction

For every odd circumference \(m\) coprime to 105, there is one compatible choice of lower endpoint bits with all three of the following properties.

1. It attains the necklace bound throughout the [seven-odd-gap graph](seven-odd-gap-waves.md).
2. With no births above radius two it also attains the bound throughout the [full long-gap union](seven-wave-all-long.md).
3. For every pure nine-circle there exists a one-defect upper row which obeys every transition forced by these lower bits.

The third assertion moves the remaining nine-layer problem to *agreement between circles*. Two pure circles can yield the same eight-mark ordinary window, and the row choices give no reason on their own for the two values on that window to agree. The [original table](nine-wave-density.md) failed even the individual transition test at a nine-circle on circumference 41. This construction changes that table while preserving its exact seven-layer and full long-gap conclusions.

Keep the same radius-zero and closed radius-one formula, and use the [alternative compressed table](nine-locally-extendible.bin.gz) at radius two with the same exceptional seven-affine projection. Its 759,375 raw bytes have SHA-256 `f6d3e2c55d3b92a666eec45a0e9401ef17b4227c171615c53aeb5dcb3ef0613f`. The seven-layer and long-gap checkers both replay without change on this table. All 3,125 small-total addresses remain one.

## What each nine-circle requires

Write \(x\) for the nine radius-two outputs repeated around its circle and \(y\) for a prospective radius-three output row. Every lower rise \(x_i x_{i+1}=01\) requires an upper fall \(y_i y_{i+1}=10\). The pure circle requires exactly one equal adjacent pair in \(y\). On nine positions such a row has exactly four nonadjacent falls, and their cyclic gap lengths are \(2,2,2,3\). Conversely every independent four-set on the nine-cycle is the fall set of a one-defect row: alternate each pair of neighboring bits and place the sole equal pair in the length-three interval. Therefore a prospective row exists exactly when the prescribed lower rises fit inside an independent four-set.

The sole unextendible rise pattern consists of three equally spaced rises. Indeed, a maximal independent set of fewer than four on the nine-cycle must have size three and every cyclic spacing at most three, hence three spacings of length three. A pair not contained in such a triple therefore extends to four. A pair in such a triple is a rotation or reflection of \(\{0,3\}\), which extends to \(\{0,3,5,7\}\); singletons and the empty set extend as well. This is why the repair search forbids the cyclic partial word \((01*)^3\). The [independent checker](check_nine_local_extension.cpp) directly enumerates the 18 possible one-defect upper rows and their falls, without assuming the forbidden-pattern characterization.

Enumerate all \(15^8=2,562,890,625\) rooted seven-layer input chambers on nine marks, as in the [previous density computation](nine-wave-density.md). Treat any exceptional radius-two comparison as independently either zero or one; this proves admissibility even when several such choices are treated more freely than actual geometry allows. Independently of the search program, the checker uses clockwise fractional orders and nondecreasing integer bins. At a descent of the fractional order the next bin must strictly increase. Enumerating all remaining weak bin increments, weighting each residue-order orbit by its rotation multiplicity, counts every rooted chamber exactly once. For every resulting lower pattern and every possible filling of its exceptional slots, some one-defect upper row contains every prescribed fall. Because the conditions only depend on these bits, this proves the third assertion for the actual fine geometry as well.

The table was obtained by adding forbidden-pattern clauses to the seven-chamber system, together with the small-total units and all opposite-pair restrictions from the long-gap proof. The initial table contributed 88,635 distinct violated clauses; the first repair contributed 1,156 more, and an exhaustive rescan of the second repair found none. The following solver-independent replays suffice to verify the claims.

```sh
c++ -O3 -std=c++17 investigation/check_seven_wave_chambers.cpp -o /tmp/check-seven-wave-chambers
c++ -O3 -std=c++17 investigation/check_seven_wave_all_long.cpp -o /tmp/check-seven-wave-all-long
c++ -O3 -std=c++17 investigation/check_nine_local_extension.cpp -o /tmp/check-nine-local-extension
gzip -dc investigation/nine-locally-extendible.bin.gz | /tmp/check-seven-wave-chambers
gzip -dc investigation/nine-locally-extendible.bin.gz | /tmp/check-seven-wave-all-long
gzip -dc investigation/nine-locally-extendible.bin.gz | /tmp/check-nine-local-extension
```
