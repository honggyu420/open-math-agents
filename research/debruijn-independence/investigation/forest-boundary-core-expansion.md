# Disjoint boundary obstructions for repairing one necklace

Starting from the archived 2,082,402,558-word independent set of the simple binary de Bruijn graph of order 32, consider the 33-bit circle represented by the integer **122153213** in reading order. Its 33 windows contain 15 selected words. Require a new independent set to attain 16 on this circle and at least its original count on every other circle. Every such repair changes **at least 117** word memberships. An explicit repair meets those conditions with **187** changes and gains one word in the full graph. An [integer-price certificate and a smaller repair](forest-exact-repair-size.md) further determine the minimum to be exactly 127. The disjoint obstructions give a separate elementary bound. [Archived starting set](descent-repairs.md)

## Boundary expansion at arbitrary even order

Start with an independent set, a target circle to sharpen, and an adjustable set containing the target windows. Impose independence and nondecreasing circle count on both circles completed by every adjustable word. On the target impose its maximum count. Temporarily pin every word occurring in these constraints outside the adjustable set to its original membership.

A satisfying assignment extends to the whole graph by leaving all other words unchanged. Every circle containing a change has been checked. Because each word occurs on exactly one even-weight and one odd-weight completion, both sums of all counts on either completion parity equal the cardinality of the independent set. A strict increase on the target and weak increases elsewhere therefore give a strict increase in the full set.

If the boundary-pinned system is inconsistent, take any subset of the temporary boundary pins already inconsistent with these same circle conditions. Every valid global repair must change at least one word from that subset. Release all its pins, add those words to the adjustable set, and impose the two circle conditions for each. The sets released in different rounds are disjoint. After any number of unsuccessful rounds their number lower-bounds the required changes outside the original adjustable set. An empty inconsistent subset proves the target cannot be reached under the global nondecrease requirement. At finite order, with exact consistency checks and no search budget, the procedure terminates with a repair or such an obstruction.

## Checking the order-32 bounds

For each of the 33 possible sharp phases, compare the phase directly with the starting trace on the target. Their minimum Hamming distance is 11. Outside these 33 words the [certificate](forest-order32-boundary-cores.json.gz) lists 106 pairwise disjoint sets of boundary words. Pinning any one of these sets to its old values contradicts the conditions on a family of 1,333 explicit circles. Thus at least 106 further words must change.

The [standalone checker](check_forest_boundary_cores.py) tests all 106 contradictions by elementary propagation. It enumerates the allowed independent traces of each circle at or above its required count, discards traces inconsistent with a pinned word, and propagates memberships on which the remaining traces agree. Each trial reaches a contradiction. The same certificate gives all 187 membership flips in the upper witness. The checker tests independence using the four shifts of every new word, then verifies the before and after counts on every circle touched by a change.

```sh
python3 investigation/check_forest_boundary_cores.py
```

A search using boundary assumptions supplied an initial collection of 57 disjoint obstructions. Shrinking those sets and extracting additional conflicts by trace propagation produced the certificate above. Its verification uses only Python's standard library.
