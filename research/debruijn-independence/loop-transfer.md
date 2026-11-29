# The fewest word changes between the two optima

For every even n from 14 through 30, the smallest possible symmetric difference between a maximum simple-graph independent set and a maximum independent set with both loops retained is exactly n+1. The lower bound holds at every even order where both necklace upper bounds are attained.

## Lower bound

Let m = n+1. Use both partitions of the n-words into cycles obtained by adjoining a bit and rotating the resulting m-word. For each 1 ≤ t ≤ n, consider the rotation classes of m-words with exactly t ones. Each such class is a nonsingleton odd cycle, because the only constant words have weights 0 and m. Equality in either necklace upper bound forces every one of these cycles to contribute exactly (d−1)/2 words, where d is its length.

Let Cₜ be the number of selected n-words of weight t, and let N(m,t) be the number of length-m necklaces of weight t. The n-words that participate in these particular cycles have t ones and appended bit 0, or t−1 ones and appended bit 1. Counting selected words gives

$$
C_t+C_{t-1}=\frac{\binom{m}{t}-N(m,t)}{2},\qquad 1\le t\le n.
$$

A simple-graph set attaining its bound contains the all-zero word, while a loop-retained set excludes it. Subtracting the two recurrences shows that the simple set contains exactly (−1)ᵗ more words at weight t. At least one word must therefore change in each of the n+1 weight layers.

## Matching construction

Take the linked simple-graph certificate at the desired order. Toggle membership of each word 1ᵗ0ⁿ⁻ᵗ for t from 0 through n. At order 16, instead use the reversed words 0ⁿ⁻ᵗ1ᵗ. The constant words leave the set. At odd t a word enters, and at even t a word leaves, for a net decrease of one. Exhaustive checks establish independence and attainment of the loop-retained bound for all nine orders. This gives pairs of optima exactly n+1 words apart. The separate loop-retained bitmaps in the table may encode other optimal sets.

```sh
python3 verification/loop_transfer.py 26 certificates/binary-26.bits.gz
```

The [script](verification/loop_transfer.py) checks both endpoints across the whole graph. The recurrence gives the lower bound for every pair of optima at these orders. The construction establishes existence of a pair at minimum distance.

The [rigidity and exchange theorem](investigation/rail-rigidity.md) shows that every transfer at distance $n+1$ is one of these two chains. At most one such partner exists in either direction for $n\ge4$. Given any sharp pair, the same theorem computes the minimum distance between sharp sets that preserve all of its common memberships.

## How often the straight path works

A second test asks for a simple-graph maximizer on which both paths fail. It uses all maximum patterns on both parity-cycle families, with one clause for each orientation requiring at least one necessary and sufficient condition for that flip to fail. The solver reported unsatisfiable at every even order from 2 through 18. This result for every maximizer has a different scope from the explicit pairs above. A [four-run induction](investigation/universal-straight-transfer.md) now proves this for every sharp simple set at every even order. [Encoding and optional proof-trace generation](verification/rail_check.py)

The [paired-word theorem](paired-words.md) simplifies the remaining question for every even n. On the path 1ᵗ0ⁿ⁻ᵗ, even-weight words are paired, and odd-weight words have paired interiors with a single symbol at either end. Consequently every set attaining the simple bound already has the required alternating membership on the path. For each odd t, the only remaining possible conflicts after the flip come from the two words

$$
0\,1^t0^{n-t-1}
\qquad\text{and}\qquad
1^{t-1}0^{n-t}\,1 .
$$

They are the off-path predecessor and successor of the newly added word. Some coincide with path vertices, in which case their membership after the flip is already known. Reversing the words gives the tests for the other orientation. The four-run induction determines the defect locations and rules out both external conflicts in the orientation selected by the alternating word.

A [sufficient condition using words with one mixed pair](paired-words.md#a-sufficient-condition-for-changing-the-loop-convention) forces all the external conflicts of one orientation to vanish. The unrestricted SAT tests establish this stronger condition at even orders from 4 through 18.


## The map need not be onto

For even $n\ge4$ the universal transfer sends each sharp simple set to a different sharp loop-retained set, since the [straight-path uniqueness theorem](investigation/rail-rigidity.md) also gives at most one partner in the reverse direction. At order 16 there are **strictly more** sharp sets in the loop-retained convention. The [loop-retained certificate](certificates/looped-16.bits) has no straight simple partner. On the ascending flip the newly selected word of integer value 3 conflicts with its unchanged successor 6; the descending flip would put the all-zero word next to the unchanged word of value 1. Here integers denote 16-bit words with leading zeros. Neither flip gives an independent set. Every sharp simple set is consequently at distance at least 19 from this particular certificate.
