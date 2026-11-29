# Exact even-order independence numbers of binary de Bruijn graphs

A vertex is a binary word of length n. Two distinct words are adjacent when deleting the first bit of one and appending a bit produces the other. The problem is to select as many mutually nonadjacent words as possible. The simple-graph convention permits the two constant words.

| Order | Binary words | Simple-graph maximum | Maximum with both loops retained |
| ---: | ---: | ---: | ---: |
| 14 | 16,384 | [7,645](certificates/binary-14.bits) | [7,644](certificates/looped-14.bits) |
| 16 | 65,536 | [30,841](certificates/binary-16.bits) | [30,840](certificates/looped-16.bits) |
| 18 | 262,144 | [124,174](certificates/binary-18.bits) | [124,173](certificates/looped-18.bits) |
| 20 | 1,048,576 | [499,319](certificates/binary-20.bits) | [499,318](certificates/looped-20.bits.gz) |
| 22 | 4,194,304 | [2,005,972](certificates/binary-22.bits) | [2,005,971](certificates/looped-22.bits.gz) |
| 24 | 16,777,216 | [8,053,063](certificates/binary-24.bits.gz) | [8,053,062](certificates/looped-24.bits.gz) |
| 26 | 67,108,864 | [32,311,666](certificates/binary-26.bits.gz) | [32,311,665](certificates/looped-26.bits.gz) |
| 28 | 268,435,456 | [129,589,531](certificates/binary-28.bits.gz) | [129,589,530](certificates/looped-28.bits.gz) |
| 30 | 1,073,741,824 | [519,552,496](certificates/binary-30.bits.gz) | [519,552,495](certificates/looped-30.bits.gz) |

At **order 36**, a separate descent-mask certificate proves the simple maximum is **33,431,096,791**. Its unique straight transfer gives the loop-retained maximum **33,431,096,790**. A Fibonacci-indexed table stores the membership rule in 3,019,728 uncompressed bytes. The same construction gives verified simple lower bounds of 2,082,402,101 at order 32 and 8,344,501,030 at order 34. Those two bounds are best possible among rules that use only nonempty descent positions. [Certificates, proof and reproduction](investigation/descent-quotient.md)

An explicit rule now attains the exact induced maximum at **every even order with n+1 coprime to 15** for words whose 10 positions change parity at most five times. The number of descents is unrestricted. At order 22 this family contains 4,192,448 of the 4,194,304 binary words. [Five-block theorem and exhaustive table check](investigation/prime-selector-five-table.md)

At orders 32 and 34, explicit binary-word corrections now exceed the maximum possible using only descent positions and weight. [Current unrestricted lower bounds, corrections and verifier](investigation/descent-repairs.md) · [Limits of descent positions, weight and substring counts](investigation/descent-observations.md). A separate construction is sharp on every repeated fiber at order 32 and isolates its remaining losses to two adjacent necklace-distance layers. [Construction with a localized deficit](investigation/frontier-local-patch.md) · [Periodic block construction](investigation/frontier-frames.md)

At every even order the best independent set obtained after any noninjective affine transformation of the binary coordinates has size exactly \(2^{n-1}-N(n-1)+2\). Taking adjacent bit differences attains it. Another exactly solved family comes from matching 10 pairs in a ballot walk. [Linear quotients](investigation/linear-quotients.md) · [Ballot construction](investigation/ballot-words.md)

Each number in the table links to an explicit set of that size. The [verifier](verification/even_certificates.py) counts its members, tests both successors of every selected word, and compares the answer with the upper bound below. Python 3.9 or later can check the whole table using only its standard library.

```sh
python3 verification/even_certificates.py 26 certificates/binary-26.bits.gz
python3 verification/even_certificates.py 24 certificates/looped-24.bits.gz --loops-retained
```

[Lean proof for order 14](verification/DeBruijn14.lean) · [Lean verification of the two order-16 bounds](verification/README.md) · [Lean proof and replay instructions for order 18](verification/order18/README.md)

The order-28 simple witness has SHA-256 `56f26529bdd6550c4166a8e467621e216788b504c13362956bc152e5c4b9aacf` before compression. Toggling the 29 words $1^t0^{28-t}$ gives the loop-retained witness, whose uncompressed SHA-256 is `d93add09aab8d8da8ceda554b0a91eeeaed3685207c8e4d8f663b5294c1424c1`. Two integer verifiers checked cardinality and every shift. [C++ checker](investigation/verify_packed.cpp) · [Memory-reduced search](investigation/guided_large.cpp)

At order 30 the simple witness has uncompressed SHA-256 `f9c48dab52fd176021028d127140fd6e7d75f6b109ed5d784a4214cb15a0f307`. Toggling the 31 words $1^t0^{30-t}$ gives the loop-retained witness with SHA-256 `2f1ddb27367521a7a339580990af2f2a2df61acbb023eb5e8386dcabdd74b197`. The integer checker counted 519,552,496 selected words in the first witness and 519,552,495 in the second, and tested both outgoing shifts of every selected word. There are 69,273,668 binary necklaces of length 31.

## Why the upper bound certifies optimality

Write N(m) for the number of binary necklaces of length m, counting cyclic rotations as the same necklace. For even n, append a parity bit to each n-word to make its weight even. This identifies n-words with even-weight words of length n+1. Rotation of the extended word induces a shift of the original word, so its rotation orbits partition all vertices into cycles of odd length. The singleton is the all-zero word. Complementation bijects even-weight and odd-weight necklaces because n+1 is odd, so this partition has N(n+1)/2 cycles.

A nonsingleton cycle of length d contributes at most (d−1)/2 vertices to an independent set. The singleton contributes at most one. Summing gives the upper bound

$$
1+2^{n-1}-N(n+1)/4.
$$

Burnside's formula computes N(m) as the sum of 2 raised to gcd(i,m), for i from 0 through m−1, divided by m. Completing to odd weight instead gives a second cycle partition whose singleton is the all-one word. Equality requires both singleton words to be selected. It also requires precisely one pair of consecutive unselected vertices in every nonsingleton cycle of both partitions. Conversely, these local requirements, including alternating selections elsewhere on each cycle, imply independence: the two feedback shifts are exactly the two outgoing arcs of every word.

The [basic SAT encoding](verification/even_search.py) uses these two partitions. At larger orders the [guided encoding](verification/even_guided.cpp) restricts candidate alternating patterns using a sine score and propagates forced choices. Search guidance affects discovery time only. The exact verifier does not use the search, trigonometry or a SAT solver.

[Search method and reproduction commands](search-method.md)

## Constant words and the sampling problem

Write U = 2ⁿ⁻¹ − N(n+1)/4. Prescribing both constants gives optimum U+1 at each listed simple-graph order. Prescribing either one alone gives U. The partition with the missing constant as its singleton gives that upper bound, and deleting the other constant from a simple-graph witness attains it. When both constants are forbidden, U remains an upper bound. The last column supplies witnesses attaining it. At all nine orders the minimum number of membership changes between the two sorts of optima is exactly n+1. A count in each weight layer gives the lower bound, and toggling an explicit list of words attains it. [Proof and conversion program](loop-transfer.md)

For binary window-two sampling with word parameter k = n−2, a choice at each (n−1)-word is a two-coloring. An n-word is free when its prefix has color 1 and its suffix has color 0. The free words are independent with loops retained. Conversely, any such independent set can prescribe these colors without conflict, because a context cannot be both the end and the beginning of selected arrows. Thus the minimum number of charged words is 2ⁿ minus the loop-retained maximum. At k = 12 the exact cost is 16,384 − 7,644 = **8,740**. Kille and colleagues' August 2024 solver log ended at 8,763 after twelve hours. [Their run log](https://github.com/treangenlab/sampling-scheme-analysis/blob/main/fwd/logs/w2-k12-s2.log) · [Sampling and cuts, §3.4](https://curiouscoding.nl/posts/optimal-sampling/)

## What remains open

Pontus von Brömssen conjectured that this upper bound is attained at every even order. The certificates establish the orders listed above. A [Lean-verified reduction](https://github.com/lefttosolve2/open-math-agents/pull/62722) gives a different way to approach all even orders through maximum independent sets at odd orders.

At every even order $n\ge4$, specifying which **even-weight words** a sharp independent set contains determines its entire membership uniquely. The same is true if only the odd-weight words are specified. A proof using two nested families of words settles the last potential ambiguity, the two alternating words. In the loop-retained graph their orientation forces a selected and an excluded word at every nonconstant weight. [Unique reconstruction and orientation proof](investigation/alternating-orientation.md)

At every even order $n=2h\ge4$, a sharp set has exactly two possible patterns on words containing a single one. Reversal exchanges the patterns. The choice determines membership on $4\cdot 2^h-4$ words, including every word whose ones occupy only even positions. With the constant loops removed, orientation also forces $(h+2)2^{h-1}-1$ selected words in an explicit family. [Endpoint proof](investigation/first-endpoint.md) · [Position parity](investigation/parity-position-subcubes.md) · [Forced families](investigation/coordinatewise-order.md)

Every sharp simple set at even order $n=2h\ge4$ has a **unique** sharp loop-retained partner differing on exactly $n+1$ words. After normalizing by reversal, toggle $0^{n-t}1^t$ for $0\le t\le n$. A four-run induction proves the same orientation works at every weight. Consequently every normalized sharp simple set must contain all $3^h-h$ nonexceptional words formed from pairs $00,01,11$. The constructive implication settles the passage from the simple convention to the loop-retained convention. Finding a sharp simple set at every even order remains open. [Universal transfer proof](investigation/universal-straight-transfer.md) · [Ordered-word theorem](investigation/coordinatewise-order.md) · [Independent finite deduction through order 64](investigation/check_two_run_transfer.py)

A separate all-order construction saturates every binary circle whose nonempty descent pattern repeats after a proper divisor of its length. The assignments agree on shared words. Each neighboring circle with a full-period descent pattern has at most two prescribed adjacent omissions, and these allow an individually sharp completion. The unsolved step is choosing all the remaining phases consistently. [Repeated-mask theorem](investigation/repeated-descent-fibers.md) · [Descent-position search and its exact obstruction](investigation/descent-quotient.md)

There is an exact existence test on the even-weight words alone. Their selected neighbors block positions on the ordinary rotation cycles at odd weights. Alternating along the remaining paths reconstructs the full set if and only if the even-layer counts and explicit per-layer bounds on changes of parity are satisfied. On an optimal input, the reconstructed set is unique. Finding even-weight choices meeting all the bounds at every order is open. [Reduction and arithmetic bounds](investigation/even-weight-reduction.md) · [Integer-only reconstruction](investigation/check_even_weights.py) · [Exact formula for joining two outer weight ranges](investigation/middle-gluing.md)

Sharp sets invariant under reversal followed by complementation have been verified at every even order through 22. The same symmetry is compatible with an explicit all-order construction within $(3/4+o(1))2^n/(n+1)^2$ of the necklace bound. [Symmetry, witnesses and proof](investigation/reverse-complement.md) · [Why flipping odd Fourier colors by Hamming weight cannot complete the projection](investigation/weight-rephasing.md)

Under Lempel's difference map, successive XORs of an (n+1)-word give an n-word with exactly two complementary lifts. Only the all-one fiber can contain distinct adjacent lifts. Thus any size-s independent set downstairs lifts to an independent set of size at least 2s−1 upstairs. Conversely, if an odd-order maximum set contains exactly one alternating word and is closed under complement on all other words, its projection is independent. At most one endpoint of a projected edge can be the exceptional word, so a potential edge can be lifted while prescribing its endpoint in that fiber. The projection has size one half of the original size plus one half. Constructing such a maximizer at each odd order n+1 would settle the even conjecture. [Lempel's original homomorphism](https://doi.org/10.1109/T-C.1970.222859)

There is also a necessary condition at every even order 2h. If a set reaches the upper bound, it contains all 2ʰ words obtained by doubling the bits of an h-word. Its 2ʰ⁺¹−2 nonconstant neighbors with shifted pairs are all excluded. At order 26 this determines 24,574 memberships in every maximizer. [Proof by induction on the number of one-pairs](paired-words.md)

An [explicit construction at every even order](even-lower.md) gives at least 2ⁿ⁻¹(1−1/n) independent words with both loops retained. Its size is computed exactly by a count of polynomials vanishing at a primitive 2n-th root.

The induced problem has an exact solution at **every even order** when the allowed words have either $k-1$ or $k$ ones. Its independence number is $(\binom{n+1}{k}-N(n+1,k))/2$, where $N(m,k)$ counts weight-$k$ rotation necklaces. Two of these constructions fit together to give the exact answer for all words with at most three ones, or at most three zeros, in both loop conventions. [Proof and construction](investigation/induced-layers.md) · [Independent-set checks](investigation/check_induced.py)

For every even order at least four, saturation is equivalent to pairing necklaces whose matching edges meet explicit parity conditions. The pairing with its four prescribed omissions follows from Hersh and Schilling’s symmetric chains of binary necklaces. An independent proof uses an inverse minor on the Boolean cube. The two distinguished necklace chains and their exact matching labels are compulsory. [Forced chains and fixed context counts](investigation/forced-matching-chains.md) The compatibility of the remaining parity conditions is open. [Matching criterion](investigation/necklace-matchings.md) · [All-orders pairing theorem](investigation/necklace-minor.md) · [Finite verification](investigation/verify_minor.py)

For words with **at most four ones**, the exact maximum at every even order $n$ is $1+n^2(n^2-3n+14)/48$ in the simple graph and $n^2(n^2-3n+14)/48$ with loops retained. The construction simultaneously attains the bound on the overlapping weight layers. Its proof includes an unbounded linear integer arithmetic check and a direct construction of the selected words. [Five-layer theorem and proof](investigation/five-boundary.md) · [Executable construction](investigation/check_five_boundary.py) · [Constraints from higher-weight necklaces and a repair](investigation/sparse-projection.md)

For every $5\le K\le n/2$, an explicit set of words with at most $K$ ones comes within a relative $O(K^2/n^3)$ of the induced necklace bound. This gives the first three asymptotic coefficients at every fixed $K\ge5$. In the exact five-layer construction there are at least $2^{n^2/48+O(n)}$ distinct admissible third-layer placement profiles. One explicit placement rule gives full sharp extensions through order 16. [Uniform bound and proof](investigation/sparse-asymptotic.md) · [Independent choices in the exact boundary construction](investigation/sparse-switches.md)

The directed cut must also satisfy constraints invisible to ordinary matching. Every sharp set selects exactly one of the two alternating words. More generally it is sharp on specified periodic cycles for every proper divisor of the order. The constraints can be propagated one Hamming weight at a time. An explicit construction solves the first three weight layers for every even order at least six. Moving the weight-three placements gives the five-layer theorem above. At order ten two selected weight-three words in that construction cannot coexist in any sharp unrestricted set. [Finite obstruction](investigation/five-boundary.md#a-concrete-obstruction-to-extending-these-choices) [Choices for the first insertion](investigation/first-placement.md) · [Three-layer proof and checks](investigation/three-layers.md) · [All-order decision test for sparse rules](investigation/sparse-decision.md) · [Periodic-cycle theorem](investigation/periodic-tests.md) · [Layer recursion](investigation/layer-sweep.md) · [Conservation law and forced insertions](investigation/gap-permutation.md) · [Algebraic degree of the required cut](investigation/algebraic-degree.md)

A second approach gives an explicit cut saturating every necklace with zero Fourier amplitude or amplitude at least one. The remaining necklaces have amplitude strictly between zero and one. Extending this cut can require changing contexts on which the original sign appeared unambiguous. Two contexts forced to have opposite colors both have midpoint score exactly $1/2$ at **every** even order. [Fourier construction and scope](investigation/weight-and-radius.md) · [Obstruction at $1/2$](investigation/midpoint-obstruction.md) · [Asymptotic loss of the midpoint rule](investigation/midpoint-deficit.md) · [Number of forced sign changes](investigation/forced-midpoint-changes.md) · [Reversal asymmetry](investigation/reversal.md)

A different all-even construction recolors cycles of the complemented rotation. For every even order at least eight its certified size strictly improves on the earlier explicit Fourier lower bound. The asymptotic gain over that construction is $(2\pi^2+o(1))2^n/n^4$. [Recoloring proof](investigation/parity-recoloring.md) · [Local limit proof](investigation/small-ball.md) · [Finite improvements](investigation/orbit-extensions.md)

Counting perfect complemented-rotation orbits gives a lower bound on how many Fourier sign choices have to be changed. At a conjectured optimum at least $(1/2-o(1))2^n/n$ word memberships differ from the raw sign rule. Separately, the strict orbit test increases the explicit disk construction by $(13\pi^4/24+o(1))2^n/n^6$ words. A different simultaneous coloring saturates a positive area of the remaining Fourier annulus. [Necessary sign changes](investigation/complemented-orbit-barrier.md) · [Constructive increase](investigation/polygon-recoloring.md) · [Annular coloring](investigation/annular-bands.md)

On words with at most two occurrences of the adjacent pair 10, the induced independence number is now known at every even order. The three- and four-descent formulas also attain the cycle bounds whenever $3\nmid n+1$. Five descents reach the bound whenever $n+1$ is coprime to 15. A separate exact induced result allows arbitrarily many descents whose position parity changes at most once. [Two and three descents](investigation/descent-layers.md) · [Four descents](investigation/four-descent-layers.md) · [Five descents](investigation/five-descent-layers.md) · [At most one parity change](investigation/descent-parity-runs.md)

## Prior work

- Nicolas Lichiardopol proved the upper bounds in 2006. Pontus von Brömssen stated the binary equality conjecture and predicted the values at orders 14 and 16 in 2020. The OEIS entry supplies earlier certificates through order 13. [Lichiardopol](https://doi.org/10.1016/j.disc.2005.10.032) · [OEIS A006946](https://oeis.org/A006946)
- Majer and Novaga's June 2026 revision establishes odd prime orders 11, 13 and 17 for every alphabet. In October 2026, Ragnar Groot Koerkamp posted an all-odd result with loops retained and credits Bryce Kille for the Fourier construction. The [companion note](odd-proof.md) gives the simple-graph consequence and a refinement prescribing which constant words are selected. [Majer and Novaga, v2](https://arxiv.org/abs/2604.14671v2) · [Groot Koerkamp, §§3–4](https://curiouscoding.nl/posts/optimal-sampling/)
- The upstream repository's [PR #15036](https://github.com/lefttosolve2/open-math-agents/pull/15036) introduced the statement. [PR #39165](https://github.com/lefttosolve2/open-math-agents/pull/39165) split the odd and even clauses and was closed. The public submissions and sources checked before this work contained no earlier certificate for the even orders listed here.
