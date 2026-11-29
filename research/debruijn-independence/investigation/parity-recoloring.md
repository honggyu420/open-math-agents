# A strict improvement to the complemented-rotation Fourier cut

For even n ≥ 6 put δ = π/n, ζ = exp(i(π−δ)), and let K(n) count signed words w of length n for which

    |Z(w)| < 2 sin δ,     Z(w) = Σ_{j=0}^{n−1} w_j ζ^j.

The independence number of the binary de Bruijn graph, even with its loops retained, is at least

    ((n−1) 2^n + K(n)) / (2n).

In fact the construction below produces exactly this cardinality with either global parity offset. The original Fourier construction uses the same formula with E(n), the count of words with Z(w)=0. For every even n ≥ 8 the new bound improves that construction by at least ceil(2^{floor(n/4)−1}/(2n)). At n=28 it gives 129,432,505 and at n=30 it gives 519,000,214. These are lower bounds on the independence numbers.

## Recoloring the small-amplitude cycles

Regard each length-n word as an arc from its prefix to its suffix of length n−1. An independent set is obtained by selecting the arcs going from color 0 to color 1. Since every context has equal indegree and outdegree, the number selected equals half the total number of bichromatic arcs, counting arcs in each direction with their multiplicity.

Use the original Fourier coloring from even-lower.md. Its score on the suffix of w is Im Z(w). The complemented rotation τ drops the first letter and appends its negative, so Z(τw)=ζ^{-1} Z(w), and τ flips the parity of the number of positive letters. The original construction selects n−1 arcs on each nonzero orbit of length 2n. Its zero-amplitude orbits are already perfectly alternating. These facts hold with either original color on a context of zero score outside the zero-amplitude orbits.

Call a word low if |Z(w)| < 2 sin δ. Each low suffix context x determines its unique incoming low word w=(a,x). The other incoming word has amplitude z−2a, with z=Z(w). These two amplitudes differ by 2, and the strict radius is at most 1 since n ≥ 6. The same uniqueness holds for outgoing words, and the designated outgoing word is τw. Thus the designated low arcs form disjoint context cycles, and their context set L has K(n) members.

On L, replace the color at x by the parity of its incoming low word, optionally adding a fixed bit to *all* colors on L. Every arc whose endpoints both belong to L now crosses the cut. For a designated low arc this follows from τ flipping parity. For any other arc e from x to y in L, e differs from τw at its last bit, and the incoming low word at y differs from e at its first bit. These two flips cancel in parity.

At x, the other incoming and outgoing arcs follow the complemented-rotation orbit of the other incoming word, which has amplitude z−2a. The Fourier scores at their far endpoints are Im(ζ(z−2a)) and Im(ζ^{-1}(z−2a)). They have opposite, strictly nonzero signs, since each perturbation from the terms ∓2a sin δ has absolute value at most |z| < 2 sin δ. Consequently in the original coloring exactly one of those two incidences is bichromatic, regardless of the color at x.

For the nondesignated arcs incident to L, let B count arcs with just one endpoint in L and I count arcs with both endpoints in L. Write B₀ and I₀ for the numbers that were originally bichromatic. Counting incidences of such arcs at each x ∈ L gives

    B + 2I = 2|L|,       B₀ + 2I₀ = |L|.

With a uniformly chosen global parity offset, the expected number of these arcs that become bichromatic is B/2+I = |L|, at least their old number B₀+I₀ = |L|−I₀. Thus one of the two offsets preserves or increases their contribution. On each designated nonzero low orbit, recoloring increases the number of bichromatic arcs from 2n−2 to 2n. The zero orbits remain fully bichromatic. There are (K(n)−E(n))/(2n) nonzero low orbits. Halving the total cut size proves the bound.

## Both offsets give the exact stated size

A stronger count removes the need to choose an offset. Complementing all letters pairs the B boundary arcs. At the outside endpoint the original score is strictly nonzero by the preceding far-endpoint computation, so its color reverses. At the low endpoint, the associated word is complemented. Its weight parity stays fixed because n is even. Thus exactly B/2 boundary arcs cross for either new coloring.

For a nondesignated internal arc let the associated low word at its tail be w=(a,b,…), and write z=Z(w). The arc itself is τw with its last letter flipped. Its head has a different incoming low word whose first letter flips b as well, with amplitude z′. Hence

    z′ = ζ⁻¹(z−2a)−2b,       z−ζz′ = 2(a+bζ).

The strict bounds on |z| and |z′| give |a+bζ| < 2 sin δ. If b=−a this would give 2 cos(δ/2)<2 sin δ, impossible for δ ≤ π/6. Thus a=b. The old scores at the two ends are Im z and Im z′. The identities

    Im z  = Im(ζz′) + 2b sin δ,
    Im z′ = Im(ζ⁻¹z) + 2a sin δ

show that both have the sign of a=b. Therefore I₀=0. The old contribution from nondesignated arcs was B₀+I₀=|L|, and the new contribution equals B/2+I=|L| for either offset. This proves the exact size of the constructed set.

## Why the gain is positive for all even n ≥ 8

Let t=−ζ, of argument −δ. Evaluating signed polynomials at t instead of ζ just negates alternate coefficients. Write m=floor(n/4). Take m four-letter blocks, each the coefficient vector of P(t)=(1−t)(1−t²) with an independent overall sign. Their shifted sum X satisfies

    |X| / (2 sin δ) ≤ m · 2 sin(δ/2) < π/4.

If n=4m all these polynomials are low. Flipping the first block changes the sum by the nonzero number 2P(t), so at least 2^{m−1} of them are nonzero.

If n=4m+2 append a two-letter block ±Y, with Y=t^{4m}(1−t). Since |Y|/(2 sin δ)=1/(2 cos(δ/2)), averaging the squared amplitudes of X+Y and X−Y gives

    min(|X+Y|², |X−Y|²)/(2 sin δ)²
    ≤ (π/4)² + 1/(4 cos²(δ/2)) < 1.

The last inequality follows already from δ ≤ π/8. At least one tail sign therefore gives a low word. In each pair of block choices differing only at the first sign, at most one can have X ∈ {Y,−Y}. Otherwise their difference has magnitude both 2|P(t)| and 2|Y|, whereas |P(t)|/|Y|=2 sin δ < 1 for n ≥ 8. At least 2^{m−1} block choices therefore give a nonzero low word.

## Finite checks

The meet-in-the-middle count uses two lists of 2^{n/2} partial sums and a two-dimensional grid, with certified integer bounds. For both n=28 and n=30, precisions of 36 and 48 bits give the same counts and leave no comparison unresolved.

| n | K(n) | Original E(n) | Extra selected words | New lower bound |
| ---: | ---: | ---: | ---: | ---: |
| 28 | 462,968 | 16 | 8,267 | 129,432,505 |
| 30 | 1,499,944 | 1,444 | 24,975 | 519,000,214 |

At n=28 the odd radical is 7 and E(28)=2^4. At n=30 it is 15 and E(30)=38².

Run the scripts in this directory:

    python3 low_amplitude.py 28 30
    python3 low_amplitude.py --precision 48 28 30
    python3 check_graph.py 6 8 10 12 14 16 18

The last command independently builds both sets for each order, counts their members, and checks both successors of every selected word. At every listed order both offsets attain the claimed count exactly.

For the numerical error bound, put R_k(x)=U_k(x/2). The least root of R_{n−1} is −2cos(π/n) and lies between −2 and −2+16/n². The second root is larger than that upper endpoint since 4sin²(π/n)>16/n². Integer Chebyshev evaluations bisect this isolating interval. The generating function 1/(1−xt+t²) gives R'_k=Σ_{j=0}^{k−1}R_j R_{k−1−j}, bounded in absolute value on [−2,2] by k(k+1)(k+2)/6 < 4^n. Thus the per-coordinate integer weights are within two units of the scaled true values, and each entire word has Euclidean error below 3n units. The grid counts only words lying strictly inside the threshold after that allowance. No transcendental floating-point comparisons enter either count.
