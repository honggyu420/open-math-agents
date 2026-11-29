# Fourth-balanced gap placements and their independent switches

Let `n≥6` be even and `m=n+1`. A circular binary word of weight three has cyclic gaps `(a,b,c)` between consecutive ones, including the step to the next one. On a demanded zero run of length `a−1`, a placement `q(a,b,c)` chooses its unique equality label at position `1,…,a−1`. Keep the weight-one and weight-two choices of [the five-layer construction](five-boundary.md). Write `B` for the fourth-necklace balance. It counts arrivals from weight three and required upward runs on an oriented four-gap circle. The condition `B=1` on every circle gives an optimal independent set on words of weight at most four by the construction in that note.

## A single rule through order sixteen

The default `split_distance` in [sparse_placement.py](sparse_placement.py) has `B=1` for every even `n≥6`. It covers every projected additive triple of [the sparse projection theorem](sparse-projection.md). Its prescribed phases through weight three extend to a sharp independent set of the full simple graph at every even order from 6 through 16.

In the following formula clip the final result to `[1,a−1]`. For even `a`, use these branches in order.

1. If `b` is even, take `a−1` when `b<c<a<3c`, and `a−2` otherwise.
2. If `b=1`, take `⌊(a+c+2)/4⌋` when `c≤a≤c+4`, and `2` otherwise.
3. For the remaining odd `b`, take `a−⌊(b+c)/2⌋` when `b>a`, and `2` otherwise.

For odd `a`, use the following branches in order.

1. If `c=1`, `b` is odd and `a>b>1`, take `max(b−2, 2⌊(a−1)/4⌋+1)`.
2. For the remaining cases with `c=1`, take `a−2`.
3. If `a=b`, take `a−c+1` when `c` is odd and `1<c<a`, and `a−c−1` otherwise.
4. If `a<b`, take `a−c+1`. In all remaining cases take `b+1`.

For positive odd gaps `L₁,L₂,L₃≥3` of sum `m`, each `q(m−Lᵢ,1,Lᵢ−1)` is at least two. In fact `m−Lᵢ≥6` and `Lᵢ−1≥2`, so even the middle branch returns at least two. This implies the projected coverage condition. For the unrestricted fourth balance, [certify_sparse_switches.py](certify_sparse_switches.py) checks that the negation of `B=1` is unsatisfiable using the endpoint and arrival expressions of [certify_gap_rule.py](certify_gap_rule.py). These are quantifier-free integer formulas with unbounded gap variables. The same checker retains the earlier `order14_distance` variant.

| Even order | Size of full independent set | Prescribed equality labels of weights 1–3 |
| ---: | ---: | ---: |
| 6 | 28 | 6 |
| 8 | 114 | 11 |
| 10 | 466 | 16 |
| 12 | 1,891 | 23 |
| 14 | 7,645 | 32 |
| 16 | 30,841 | 41 |

The bitmaps `certificates/binary-*-sparse16.bits` contain these sets. The standard-library checker tests both directed successors of every selected vertex against the simple-graph adjacency rule and checks cardinality against the necklace upper bound. It then reconstructs all prescribed low-weight context colors from the gap rule, fills a complete binary context coloring consistent with the bitmap, and evaluates the cut at every word. This verifies each prescribed equality and inequality. From the repository root, run

```sh
python3 investigation/check_sparse_witnesses.py
python3 investigation/certify_sparse_switches.py  # requires z3-solver
```

All sixteen unbounded counterexample queries were also replayed in cvc5 using their SMT-LIB formulas in quantifier-free linear integer arithmetic. Both solvers returned unsatisfiable on every query. The finite graph and phase checks above use only Python's standard library.

## Independent switches at even second gaps

Start with the same rule except that all even `a,b` with `b<c<a` use `q=a−1`. On any subset of these triples switch `q` to `a−2`. Fourth balance survives precisely when the selected subset excludes every consecutive triple `b+1=c=a−1`. A simple valid specialization therefore uses `a−2` on the even-`b` branch everywhere except at those consecutive triples. The unit-gap choices determining additive coverage are unchanged.

For the proof, `c` is odd. Moving the split from `a−1` to `a−2` changes the two adjacent equality labels and the one context between them. Its two missing consecutive bits must be `01` or `10` to complete a four-one circle. The only possibly affected fourth-necklace gap lists, up to cyclic rotation, are `(a−1,1,b,c)` and `(a−2,2,b,c)`. The first has a unique even gap `b` and the second a unique odd gap `c`. Each list identifies its ordered source triple, and the two types are disjoint. Different sources cannot affect the same fourth necklace. The initial balance and the following exact values after the switch are checked symbolically for all eligible `a,b,c`.

| Affected cyclic gap list | Balance after the switch |
| --- | --- |
| `(a−1,1,b,c)` | 1 |
| `(a−2,2,b,c)` | 3 if `b+1=c=a−1`, and 1 otherwise |

There are `2^K` resulting third-layer placement profiles. To count `K`, set `s=n/2`, `b=2x`, `c=2y+1`, `a=2z`. The sources satisfy `1≤x≤y<z`, `x+y+z=s`. Replacing `z` by `z−1` gives the unordered partitions of `s−1` into three positive parts. The consecutive exception occurs exactly when `s≡1 (mod 3)` and `s≥4`. Thus `K=P₃(s−1)−1[s≥4 and s≡1 mod 3]=n²/48+O(n)`, where `P₃` counts partitions into exactly three parts. This count concerns distinct placement profiles. Full-graph sharpness imposes further conditions on their extension.

## Independent interior switches at a unit second gap

Now fix the consecutive-exception even-`b` rule from the previous section and initialize all even-`a` unit-second-gap sources at `q=min(2,a−1)`. This initialization has fourth balance one. At each even `a≥4`, even `c≥2` source `(a,1,c)`, choose any interior position `2≤r≤a−2`. The choices preserve fourth balance exactly when every chosen `r` satisfies at least one of

* `r` is even and `r≤max(a−c,c)`.
* `a−c−1≤r≤c`.

There is one further exclusion, `a=2c+2` with `r=c+2`. All admissible choices preserve additive coverage.

Moving the mark from `2` to `r` can change only the fourth necklaces `(t,a−t,1,c)` for `2≤t≤r`. These correspond to the old and new labels and the two possible fourth-circle completions of each context between them. All other gaps are at least two. The unique unit gap identifies `c` as its successor, and the other two gaps recover `a` and `t`. Thus different unit-gap sources have disjoint affected necklaces. The symbolic check verifies that all these balances remain one for an admissible `r`. For an inadmissible `r`, the largest odd `t≤r` always gives a balance different from one. The two free-choice statements use their specified initial rules. The second theorem fixes the nonunit branches before choosing its unit-gap positions.

## A seed with reverse-complement-invariant completions

The function `symmetric_distance` starts from the consecutive-exception rule with its middle unit-gap positions. On `(a,1,2)` with even `a≥8`, use `a−2`. For `a=2,4,6` use `1,1,2`, respectively. On `(5,b,1)` with odd `b≥5`, use `1` for `b=5` and `2` for `b>5`. The unrestricted integer check verifies fourth balance and additive coverage for this rule at every even `n≥6`.

At orders 6, 8, 10, and 12 the same seed extends to sharp full sets invariant under reversing the bit string and complementing every bit. The four `certificates/binary-*-sparse-rc.bits` bitmaps give 28, 114, 466, and 1,891 selected vertices. The following command verifies the symmetry of each bitmap along with its graph edges, cardinality, and prescribed phases.

```sh
python3 investigation/check_sparse_witnesses.py --symmetric
```
