# Explicit independent sets beyond the descent-mask ceiling

These two constructions beat the best rule based on the positions of 10, even when the exact Hamming weight is also provided. The full conjecture at both orders remains open. [Exact observation-class upper bound](descent-observations.md)

<!-- results -->

| Order | Best descent-only size | Gain | New certified lower bound | Gap to upper bound |
| ---: | ---: | ---: | ---: | ---: |
| 32 | 2,082,402,101 | 380 | **2,082,402,481** | 5,874 |
| 34 | 8,344,501,030 | 65 | **8,344,501,095** | 6,790 |

<!-- end results -->

Each certificate toggles the listed binary words in the corresponding [verified descent construction](descent-quotient.md). Each word appears once. Since all unchanged selected words were already independent, it suffices to check the two successors and the two predecessors of each newly added word, ignoring a possible constant self-loop. The [standalone Python checker](check_descent_patch.py) does this directly on binary strings. [Order 32 changes](../certificates/descent-32-repair.txt.gz) · [Order 34 changes](../certificates/descent-34-repair.txt.gz)

## Finding and combining local changes

An individual search makes only a set of candidate words adjustable. The first order-32 repair used all windows with at most seven equal consecutive pairs. Additional searches used the words within a small Hamming distance of any rotation window of a particular deficient binary circle. List every completed circle that meets the adjustable words and leave all other memberships fixed. On a circle where the initial construction is sharp, the proposed memberships must realize one of its maximum phases. On the targeted deficient circle require an increase. On other deficient circles allow independent patterns with at least their original count. These are finite Boolean constraints. The last relaxation matters because an intermediate pattern may change many positions even while retaining its original cardinality. Positive results are always checked by counting actual distinct windows and testing every affected shift.

For example the first order-32 correction adds 489 words and removes 488. It increases the contribution of each of the two most nearly alternating deficient binary necklaces, while retaining sharpness on every circle where the starting set is sharp. Unnecessary changes were eliminated by comparing the old and new phases. Between two sharp patterns on an odd circle the positions that change form one alternating arc. The possible sharp intermediate phases that change only a subset of that arc switch successive pairs outward from the old defect. Propagating these implications from the improved circles gives a smaller valid correction.

Two independently found constructions can be combined without risking a loss. Retain their common selections. On their symmetric difference, every shift edge joins a selection unique to the first to a selection unique to the second. A maximum independent set of this bipartite graph, obtained by ordinary matching, therefore gives a valid combination at least as large as either input.

## Reproducing the counts

First run the [integer verifier](verify_descent_certificate.cpp) on the decompressed starting bitmaps as in the [descent proof](descent-quotient.md). Then run

```sh
python3 investigation/check_descent_patch.py 32 certificates/descent-32.bits.gz certificates/descent-32-repair.txt.gz --base-size 2082402101
python3 investigation/check_descent_patch.py 34 certificates/descent-34.bits.gz certificates/descent-34-repair.txt.gz --base-size 8344501030
```
