# A coordinated improvement at order 32

The simple binary de Bruijn graph of order 32 has an independent set of **2,082,402,753** words. The necklace upper bound is 2,082,408,355, leaving a gap of 5,602. The previous explicit set had 2,082,402,558 words and a gap of 5,797. With the constant loops retained the new set has **2,082,402,752** words, again 5,602 below its upper bound. [Earlier certificates and bounds](descent-repairs.md)

The [compressed incremental certificate](forest-order32-lazy-delta.bin.gz) specifies 276,197 word memberships to toggle in the previously certified independent set. Interpret an order-32 binary word as an unsigned integer in reading order, with its first symbol most significant. After gzip decompression the file consists of increasing word numbers encoded as positive gaps, using unsigned LEB128 and initial previous word −1. The changes add 138,196 words and remove 138,001 in each loop convention. This gains 195 words over the previous result and 652 over the descent-only construction.

Run the following from the repository root.

```sh
python3 investigation/check_forest_order32_delta.py
```

The [replay](check_forest_order32_delta.py) reconstructs the previous membership from its two archived certificates. For every newly selected word it tests both predecessor and both successor shifts against the complete new set. All unchanged pairs inherit independence from the verified starting construction. The count is exact by direct enumeration of additions and removals.

The search first tried alternative maximum phases on individual deficient 33-site necklaces. It then tried pairs of distinct deficient necklaces sharing a word absent from the current set, requiring both proposed phases to select that word. Each proposed change propagated through the shift exclusions and the pinned monotonicity implications on previously sharp necklaces, as in the [general repair theorem](forest-three-block-repair.md). Trying both near and distant changes allowed a cluster to cross a Hamming ball boundary. The numerical result above follows from the certificate regardless of the choices the search made.
