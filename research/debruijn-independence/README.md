# Exact even-order independence numbers of binary de Bruijn graphs

A vertex is a binary word of length n. Two distinct words are adjacent when deleting the first bit of one and appending a bit produces the other. The problem is to select as many mutually nonadjacent words as possible. The simple-graph convention permits the two constant words.

| Order n | Vertices in the graph | Maximum independent set | Packed certificate |
| ---: | ---: | ---: | --- |
| 14 | 16,384 | 7,645 | [binary-14.bits](certificates/binary-14.bits) |
| 16 | 65,536 | 30,841 | [binary-16.bits](certificates/binary-16.bits) |
| 18 | 262,144 | 124,174 | [binary-18.bits](certificates/binary-18.bits) |
| 20 | 1,048,576 | 499,319 | [binary-20.bits](certificates/binary-20.bits) |
| 22 | 4,194,304 | 2,005,972 | [binary-22.bits](certificates/binary-22.bits) |

Each bitmap selects a concrete set attaining the upper bound. The [verifier](verification/even_certificates.py) counts its members and tests both successors of every selected word with exact integer arithmetic. Checking a certificate needs only Python 3.9 or later. The [Lean proof for order 14](verification/DeBruijn14.lean) verifies the lower and upper bounds against the exact definition used by the formalization project.

```sh
python3 verification/even_certificates.py 22 certificates/binary-22.bits
```

## Why the upper bound certifies optimality

Write N(m) for the number of binary necklaces of length m, counting cyclic rotations as the same necklace. For even n, append a parity bit to each n-word to make its weight even. This identifies n-words with even-weight words of length n+1. Rotation of the extended word induces a shift of the original word, so its rotation orbits partition all vertices into cycles of odd length. The singleton is the all-zero word. Complementation bijects even-weight and odd-weight necklaces because n+1 is odd, so this partition has N(n+1)/2 cycles.

A nonsingleton cycle of length d contributes at most (d−1)/2 vertices to an independent set. The singleton contributes at most one. Summing gives the upper bound

$$
1+2^{n-1}-N(n+1)/4.
$$

Burnside's formula computes N(m) as the sum of 2 raised to gcd(i,m), for i from 0 through m−1, divided by m. Completing to odd weight instead gives a second cycle partition whose singleton is the all-one word. Equality requires both singleton words to be selected. It also requires precisely one pair of consecutive unselected vertices in every nonsingleton cycle of both partitions. Conversely, these local requirements, including alternating selections elsewhere on each cycle, imply independence: the two feedback shifts are exactly the two outgoing arcs of every word.

The [basic SAT encoding](verification/even_search.py) uses these two partitions. At larger orders the [guided encoding](verification/even_guided.cpp) restricts candidate alternating patterns using a sine score and propagates forced choices. Search guidance affects discovery time only. The exact verifier does not use the search, trigonometry or a SAT solver.

## What remains open

Pontus von Brömssen conjectured that this upper bound is attained at every even order. The certificates establish the orders listed above. A [Lean-verified reduction](https://github.com/lefttosolve2/open-math-agents/pull/62722) gives a different way to approach all even orders through maximum independent sets at odd orders.

Under Lempel's difference map, successive XORs of an (n+1)-word give an n-word with exactly two complementary lifts. Only the all-one fiber can contain distinct adjacent lifts. Thus any size-s independent set downstairs lifts to an independent set of size at least 2s−1 upstairs. Conversely, if an odd-order maximum set contains exactly one alternating word and is closed under complement on all other words, its projection is independent. At most one endpoint of a projected edge can be the exceptional word, so a potential edge can be lifted while prescribing its endpoint in that fiber. The projection has size one half of the original size plus one half. Finding such a symmetric maximizer at every odd order n+1 would settle the even conjecture. [Lempel's original homomorphism](https://doi.org/10.1109/T-C.1970.222859)

## Prior work

- Nicolas Lichiardopol proved the upper bounds in 2006. Pontus von Brömssen stated the binary equality conjecture and predicted the values at orders 14 and 16 in 2020. The OEIS entry supplies earlier certificates through order 13. [Lichiardopol](https://doi.org/10.1016/j.disc.2005.10.032) · [OEIS A006946](https://oeis.org/A006946)
- Majer and Novaga's June 2026 revision establishes odd prime orders 11, 13 and 17 for every alphabet. In October 2026, Ragnar Groot Koerkamp posted an all-odd result with loops retained and credits Bryce Kille for the Fourier construction. The [companion note](odd-proof.md) gives the simple-graph consequence and a refinement prescribing which constant words are selected. [Majer and Novaga, v2](https://arxiv.org/abs/2604.14671v2) · [Groot Koerkamp, §§3–4](https://curiouscoding.nl/posts/optimal-sampling/)
- The upstream repository's [PR #15036](https://github.com/lefttosolve2/open-math-agents/pull/15036) introduced the statement. [PR #39165](https://github.com/lefttosolve2/open-math-agents/pull/39165) split the odd and even clauses and was closed. The public submissions and sources checked before this work contained no earlier certificate for the even orders listed here.
