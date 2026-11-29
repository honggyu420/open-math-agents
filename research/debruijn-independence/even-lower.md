# An explicit independent set at every even binary order

Write α₀(n) for the largest independent set when constant loops are retained. For even n ≥ 2 the following construction gives a set of size

$$
\frac{(n-1)2^n+E_n}{2n},
$$

where Eₙ counts polynomials of degree n−1 with every coefficient in {−1,1} that vanish at a primitive 2n-th root of unity. In particular α₀(n) ≥ 2ⁿ⁻¹(1−1/n). The construction uses the sign coloring in [Groot Koerkamp's odd-order argument](https://curiouscoding.nl/posts/optimal-sampling/), applied to a different permutation of words.

## Construction

Use letters −1 and 1, and put ζ = exp(iπ(n−1)/n). Since n is even, ζ has order 2n and ζⁿ = −1. For a word w with positions numbered 0 through n−1, set Z(w) = Σⱼ wⱼζʲ. The complemented rotation τ drops the first letter and appends its negative. Then Z(τw) = ζ⁻¹ Z(w), and τⁿ negates every letter.

Color each length-(n−1) context by the sign of the imaginary part of Σⱼ uⱼζʲ, with the context positions indexed from 1. The suffix context of w therefore has score Im Z(w). Regard each n-word as an arrow from its prefix context to its suffix context. Select all arrows from color 0 to color 1. Selected arrows cannot be consecutive. This gives an independent set even with both loops retained.

If Z(w) is nonzero, its orbit under τ has length 2n. Consecutive amplitudes move n−1 angular steps on a regular polygon with 2n vertices. A diameter avoiding the vertices divides them into two consecutive blocks of n. Exactly n−1 arrows move from the first block into the second. When two vertices lie on the diameter, the predecessor and successor of each of them lie on opposite sides. Its two incident arrows contribute the same number of 0-to-1 crossings whichever color is assigned at that vertex. The two vertices on the diameter are nonadjacent. Thus every nonzero orbit contributes n−1 selected words for any choices at zero scores.

If Z(w) = 0, the entire orbit has zero amplitude. A given suffix determines the missing first letter uniquely from Z(w) = 0, and a given prefix determines the last letter uniquely. Consequently these arrows form vertex-disjoint cycles of contexts. Each cycle has even length. Its length divides 2n, and an odd divisor would divide n even though τⁿ negates the word. Color each such cycle alternately, and color any remaining zero-score contexts arbitrarily. This selects half the Eₙ zero-amplitude words. Adding the contributions proves the formula.

## Evaluating the correction

If n is a power of two, the minimal polynomial of ζ is xⁿ+1. Its degree exceeds that of every word polynomial, so Eₙ = 0. Whenever an odd prime p divides n, put h = n/p. The factor

$$
1-x^h+x^{2h}-\cdots+x^{(p-1)h}
$$

vanishes at ζ because ζʰ has order 2p. Multiplying this factor by any length-h polynomial with coefficients ±1 gives a distinct admissible word polynomial. Hence Eₙ ≥ 2ʰ. If n has exactly one distinct odd prime divisor, say n = 2ˢpᵃ, the displayed factor has degree h(p−1) = φ(2n), so it is the minimal polynomial. Every admissible polynomial divisible by it has a quotient of degree at most h−1. The first h coefficients of that quotient are the first h coefficients of the word polynomial. This proves the exact count Eₙ = 2ʰ in these cases.

For the simple graph the same set is admissible. Its size falls short of the conjectured simple-graph value by at most 2ⁿ⁻¹/[n(n+1)] + 1, using the necklace bound N(n+1) ≥ 2ⁿ⁺¹/(n+1). Thus at every even n the fraction of words in a maximum set is 1/2 − 1/(2n) + O(1/n²). This asymptotic alone also follows by lifting a maximum set from the preceding odd order. The construction above supplies a particular cut and its exact size. [Lichiardopol's bounds](https://doi.org/10.1016/j.disc.2005.10.032)

The [implementation](even_lower.py) determines signs by integer arithmetic with a certified separation bound. The absolute values of the centered letters are one, so the coefficient and algebraic-norm bounds of the [odd-order implementation](odd-proof.md) apply. An independent final pass checks every shift and the exact cardinality.

```sh
python3 even_lower.py 18
```

At order 18 this constructs 123,792 words, with E₁₈ = 64. The separate extremal search reaches 124,173 in the same loop-retained graph.
