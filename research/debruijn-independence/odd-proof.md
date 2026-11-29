# Independence numbers of de Bruijn graphs of odd order

Let the alphabet be the integers from 0 through q − 1, with q ≥ 2. A vertex of the de Bruijn digraph B(n,q) is a word of length n. An arc joins each word to each word obtained by deleting its first letter and appending one letter. Let α be the independence number of the underlying simple graph, with self-loops deleted. Let α₀ be the largest independent set when a self-loop forbids its vertex. Denote by Nq(n) the number of length-n necklaces, or cyclic-rotation orbits, on the alphabet.

Ragnar Groot Koerkamp’s [October 2026 public construction](https://curiouscoding.nl/posts/optimal-sampling/) gives the odd-order loop-retained result using the same Fourier coloring and its exceptional cycles. The argument below supplies explicit details, the simple-graph consequence, and an exact certificate generator. Priority for the loop-retained result belongs to that earlier work.

**Theorem.** For every odd n ≥ 1,

$$
\alpha_0(B(n,q))=\frac{q^n-N_q(n)}2,\qquad
\alpha(B(n,q))=1+\frac{q^n-N_q(n)}2.
$$

In particular, at every odd prime n this gives α = 1 + (n − 1)(qⁿ − q)/(2n). This is the formula conjectured by Lichiardopol for odd prime lengths, obtained here as a corollary of the earlier construction. For binary words it proves Pontus von Brömssen's odd-order conjecture in A006946. The even-order part of that entry is a separate question.

## The coloring

The case n = 1 follows directly, so assume n ≥ 3. Write h = (n − 1)/2, θ = 2πh/n, and ζ = exp(iθ). The integer h is coprime to n. Each n-word can be viewed as an arc from its length-(n − 1) prefix to its length-(n − 1) suffix. For any binary coloring of these shorter words, the arcs from color 0 to color 1 form an independent set in B(n,q), including when loops are retained. Consecutive selected arcs would require their common endpoint to have both colors.

For an n-word w = w₀ … wₙ₋₁ set

$$
Z(w)=\sum_{j=0}^{n-1}w_j\zeta^j.
$$

Writing ρ for left rotation, we have Z(ρw) = ζ⁻¹ Z(w). For a shorter word u = u₁ … uₙ₋₁ define

$$
F(u)=\operatorname{Im}\sum_{j=1}^{n-1}u_j\zeta^j.
$$

Thus F(u) is the imaginary part of Z(au) for *every* possible missing first letter a. Set the color of u to 1 when F(u) > 0, and to 0 when F(u) < 0.

**Nonzero orbits.** If Z(w) ≠ 0, its rotation orbit has full length n because ζ is primitive. The colors of the consecutive suffixes along the rotation orbit are signs of the n values Im(ζ⁻ʲZ(w)). Put the n phase points in circular angular order. The positive half-circle contains h or h + 1 consecutive points if none is on a boundary. At most one point can lie on the horizontal axis because n is odd. In that case either assignment of its color again gives a consecutive block of h or h + 1 positive points. The smaller color class therefore has h consecutive angular positions. The step along the rotation orbit has angular index h or −h modulo n. Two positions within the smaller interval have distance at most h − 1, hence cannot be consecutive along this orbit. The h positions of the smaller color class are consequently isolated. There are exactly h transitions from 0 to 1, regardless of which class is smaller. Arbitrary decisions at zero scores do not affect this count.

**Zero orbits.** Consider the arcs w satisfying Z(w) = 0 in the graph on shorter words. At any suffix u there is at most one incoming such arc, since Z(au) − Z(bu) = a − b. At any prefix v there is at most one outgoing such arc, since Z(va) − Z(vb) = (a − b)ζⁿ⁻¹. Rotation preserves the zero set, so these arcs are vertex-disjoint directed cycles of shorter words, including possible one-vertex cycles. Every shorter word on these cycles has F = 0. Color each cycle alternately 0,1 from an arbitrary start and assign any remaining zero-score vertices arbitrarily. Each cycle has odd length d dividing n and gives exactly (d − 1)/2 transitions from 0 to 1. The choice of starting position does not affect the nonzero-orbit calculation.

Thus every d-element necklace contributes exactly (d − 1)/2 chosen words, including d = 1. Summing gives (qⁿ − Nq(n))/2. The same number is an upper bound for α₀: every rotation orbit of size d > 1 contains a cyclic sequence of d adjacencies with d odd, while every orbit of size one is forbidden by its loop.

## Restoring a loop vertex

The only nonconstant n-words adjacent to 0ⁿ are b0ⁿ⁻¹ and 0ⁿ⁻¹b, where b > 0. The former has prefix score b sin θ > 0, so its source has color 1. The latter has suffix score b sin((n − 1)θ) = −b sin θ < 0, so its target has color 0. Neither is in the directed cut. Adding 0ⁿ therefore gives an independent set with (qⁿ − Nq(n))/2 + 1 vertices.

For the upper bound, use Lichiardopol's binary upper bound, Proposition 4.3(b) of the cited paper: the simple graph on any two-letter alphabet has independence number at most 1 + (2ⁿ − N₂(n))/2. For an arbitrary independent set on q letters, suppose t constant words are selected. Each nonconstant necklace of length d contributes at most (d − 1)/2. For each pair of selected constant letters, the binary bound charges at least one missing word relative to these maxima over the nonconstant necklaces that use precisely that pair: both binary constant vertices are already present. Distinct alphabet pairs charge disjoint families of necklaces. The total size is at most

$$
(q^n-N_q(n))/2 + t-\binom{t}{2}\ \le\ (q^n-N_q(n))/2+1.
$$

## Prescribing exactly which constant words occur

Let n ≥ 3 be odd and let L be any prescribed subset of t letters. In the simple graph, among independent sets containing exactly the constant words indexed by L, the maximum size is

$$
(q^n-N_q(n))/2+t-\binom{t}{2}.
$$

The pairwise deficit argument above gives the upper bound. Relabel the alphabet so the t selected letters are its smallest letters and use the same color-0 to color-1 cut. At the constant word indexed by a, the possible nonconstant neighbors obtained with a letter b are the incoming word with prefix score (b−a) sin θ and the outgoing word with suffix score −(b−a) sin θ. For b greater than a neither neighbor is in the cut. For b less than a exactly one is in the cut, according to the color of the constant context. Delete it. As n ≥ 3 a word with n−1 copies of a and one b cannot also contain n−1 copies of a different letter, so these deletions are distinct. Exactly one deletion is charged to each unordered pair of selected letters. Add the t prescribed constants. This establishes the formula for every choice of L.

## Exact certificates

The companion program debruijn_odd.py uses standard-library Python. Its verification path reads the selected-word bitmap and checks every one-letter shift and the target size without recourse to analytic computations. For n = 19 over the binary alphabet, there are 27,596 necklaces and the constructed independent set has 248,347 elements.

The generator also makes its trigonometric decisions using rational and integer arithmetic. With x = 2 cos θ, the normalized coefficients are Pⱼ(x) = sin(jθ)/sin θ, where P₀ = 0, P₁ = 1, and Pⱼ₊₁(x) = xPⱼ(x) − Pⱼ₋₁(x). The number x is an algebraic integer of degree at most n. All its conjugates have the form 2 cos(kθ), so |Pⱼ| ≤ j at every conjugate, by the sum of the j unit complex exponentials defining the sine quotient. Consequently the normalized score of any shorter word is an algebraic integer with conjugates bounded by B = (q − 1)n(n − 1)/2. A nonzero score thus has absolute value at least B⁻⁽ⁿ⁻¹⁾ by taking its algebraic norm.

The minimal root of Pₙ is x = −2 cos(π/n). The interval [−2, −2 + 16/n²] contains only this root: its distance from −2 is 4 sin²(π/2n) < π²/n², and the second root's distance is 4 sin²(π/n) > 16/n² for n ≥ 3. (The first distance is positive.) Rational bisection isolates x because Pₙ(−2) = n and the first root is simple. Let D = 16qnBⁿ. Refine to a rational approximation y with |x − y| < 1/(D·4ⁿ). On [−2,2], the Chebyshev recurrence gives |Pⱼ(x) − Pⱼ(y)| ≤ 4ʲ|x − y| by induction, using |Pⱼ(y)| ≤ j. Therefore each integer floor(DPⱼ(y)) differs from DPⱼ(x) by less than 2. A word's approximate scaled score differs from its true value by at most 2(q − 1)(n − 1). The norm bound separates true zero from all nonzero values, so comparing with this threshold determines the sign exactly. Checking two consecutive suffix scores detects Z = 0 because the rotation angle is not a multiple of π.

## References

- Nicolas Lichiardopol, *Independence number of de Bruijn graphs*, Discrete Mathematics 306 (2006), 1145–1160. [DOI](https://doi.org/10.1016/j.disc.2005.10.032).
- D. A. Cartwright, M. A. Cueto, and E. A. Tobis, *The maximum independent sets of de Bruijn graphs of diameter 3*, Electronic Journal of Combinatorics 18 (2011), Paper P194. Its introduction identifies the odd-prime conjecture. [arXiv](https://arxiv.org/abs/0905.3820).
- Pietro Majer and Matteo Novaga, *On the independence number of de Bruijn graphs*, June 2026 revision of the April preprint. Section 4 establishes the lengths 11, 13 and 17. [arXiv v2](https://arxiv.org/abs/2604.14671v2).
- Pontus von Brömssen, conjecture added to [OEIS A006946](https://oeis.org/A006946) on 29 February 2020.
