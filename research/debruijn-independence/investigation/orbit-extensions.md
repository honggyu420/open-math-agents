# Additional orbits beyond the disk and a two-vertex obstruction

The parity recoloring gives larger explicit independent sets at even orders 28 and 30 if some orbits just outside the disk are included. At n=28 the resulting set has 129,432,535 members, and at n=30 it has 519,000,341. Both constructions retain the loops. These values are lower bounds on the respective independence numbers.

## Eligibility test

Use the notation of parity-recoloring.md. Include every disk orbit, and consider additional whole orbits with |z|<1. An orbit can be included if at every one of its contexts x the following condition holds. With w=(a,x) its incoming word and z=Z(w), the predecessor on the other orbit must have old color −a, and the successor on the other orbit must have old color a. Here the Fourier colors are written as −1 and +1. Their respective scores are

    Im(ζz)−2a sin δ,       Im(ζ⁻¹z)+2a sin δ.

At a nonzero score the required color is determined by its sign. A context of zero score outside every zero-amplitude cycle can be assigned either color in the original Fourier argument. When several new orbits require colors at such contexts, their assignments must agree. The algorithm records the requirements of each candidate and accepts a mutually compatible family. The size of that family is certified even without finding the largest feasible family.

All proofs for the disk transfer. The bound |z|<1 gives uniqueness of a designated incoming word. Parity colors every internal arc bichromatically. Each changed context has its two original external neighbor colors opposite by the eligibility test. Consequently the averaging argument for the disk holds verbatim. The exact cardinality also holds when both orientations of each complement pair obey their required colors, as they do here. For an external arc internal to the chosen contexts, |z| and |z′| are both below 1, so |a+bζ|<1 in the algebra of the disk proof. This excludes a=−b. The eligibility test fixes the colors of its endpoints to a and b even when a score vanishes, and these are equal. On boundary arcs the outside required colors reverse under complementation, since the orbit test covers every complemented word.

The search can use a thin annulus. Some rotation zₖ=ζ^{-k}z of the amplitude has argument within δ/2 of the positive imaginary axis. The imaginary parts of ζzₖ and ζ⁻¹zₖ then have the same negative sign and both have magnitude at least |z| cos(3δ/2). If the latter number exceeds 2 sin δ, the two perturbed scores still have the same sign, so the orbit fails. Thus any eligible word has

    |z| ≤ (2 sin δ)/cos(3δ/2) ≤ (2 sin δ)/(1−12/n²) < 1     (n even, n ≥ 8).

The inequalities follow from cos t ≥ 1−t²/2, π² < 10 and n−12/n ≥ 6.5 > 2π. The program enumerates just this annulus around the original certified disk, allowing for rounding error. A threshold comparison uncertain at the initial arithmetic precision is used only if the external score can be proven exactly zero and its color freely assigned. For this test, the normalized imaginary score is an algebraic integer of degree < n whose conjugates have absolute value at most 2n², by its Chebyshev expression. The same bound holds for the real coordinate of either incoming word. Its norm therefore distinguishes exact zero at integer scale 8n(2n²)^n. A context cannot be used for a free color assignment if either incoming word has zero amplitude.

| n | Disk words | Further strictly eligible orbits | Additional orbits using compatible ties | Total extra selected words beyond disk | Constructed set |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 28 | 462,968 | 30 | 0 | 30 | 129,432,535 |
| 30 | 1,499,944 | 10 | 117 | 127 | 519,000,341 |

Run the following in this directory. The 36-bit and 48-bit enumeration give identical results. The graph check constructs both parity offsets and checks the cardinality and both successors of every selected word at each listed order. At n=18 it validates a new orbit requiring an exact tie assignment.

    python3 eligible_orbits.py 28 30
    python3 eligible_orbits.py --precision 48 28 30
    python3 eligible_orbits.py --check-graph 8 10 12 14 16 18

## Why a pair of adjacent neutral flips cannot improve these cuts

Call a context neutral when exactly two of its four arc incidences are bichromatic. Outside the designated orbits, every original nonzero complemented orbit has exactly two monochromatic arcs. Their cyclic edge indices differ by n unless a Fourier score is zero, in which case the two antipodal zero-score vertices can each place their one incident monochromatic arc immediately before or after that vertex. The separations in either cyclic direction are thus at least n−1.

On each orbit left outside the designated family, every vertex whose color is changed originally had opposite colors on its two orbit neighbors. It is therefore incident to an original monochromatic arc. If both endpoints of the same monochromatic arc are designated contexts, the new colors at the endpoints are opposite, so precisely one of them changed. Each original monochromatic arc can only stay in place or move one edge in either direction. After recoloring, the two monochromatic arcs on an outside orbit remain separated by at least n−3 cyclic positions. A designated orbit has no monochromatic arcs at all.

For even n≥6 each orbit traversal through a context consequently contains at most one incident monochromatic arc. A neutral context must have exactly one in each of its two traversals. Suppose a bichromatic arc joined two neutral contexts. On the orbit traversing it, the arc immediately preceding it and the arc immediately following it would both have to be monochromatic. They would be only two positions apart, contradicting n−3≥3. Thus the proposed independent matching of such pairs is empty for these cuts. This does not exclude improvements involving larger sets of vertices or changes to the coloring rule.
