# Exclusion of the exact core 3025

Let `N = 2^a · 5² · 11² · ∏_{p∈S} p`, where `a ≥ 1` and `S` is a finite set of odd primes disjoint from `{5,11}`. The exact-integer certificate `certify_3025.py` proves `σ*(N) ≠ 2N` for every such `N`.

The numerator of the unitary abundancy is `(2^a+1)·3172·∏_{p∈S}(p+1)`. Equality requires every simple prime on the right to be supplied exactly once on the left. Primes 5 and 11 have capacity two each. The core shift is `3172 = 4·13·61`, so 13 and 61 are compulsory and already supplied. Their shifts force 7 and 31. Those two shifts are powers of two. The product of the core and these four prime abundancies is `4096/3025`.

## Paths in the unprocessed support

Fix any selected set of small simple primes, accounting for their shifts and for known seed contributions. An odd capacity records the number of remaining copies that may occur in the numerator. At a cutoff, regard all unprocessed simple primes as vertices. For each such prime `y`, choose any unprocessed odd prime factor `x` of `y+1`, when one exists, and draw an edge `x → y`. Each vertex has at most one incoming edge by construction. It has at most one outgoing edge because the simple prime `x` can be supplied by at most one shifted prime. All edges increase strictly, as `y+1` is even. The finite graph therefore consists of disjoint paths.

For a path minimum `p`, the odd part of `p+1` consists entirely of unused capacities at the cutoff. Distinct minima consume disjoint copies of these capacities. If the odd part equals one the minimum is Mersenne. On any path, a successor `q` satisfies `q ≥ 2p−1`, so its entire abundancy product is bounded by `(p+1)/(p−1)`. Indeed, this follows by induction from `(1+1/p)·(2p)/(2p−2) = (p+1)/(p−1)` and the decreasing function `(q+1)/(q−1)`.

## Forcing 3

Suppose 3 is absent. There are at most four non-Mersenne minima after removing 7, 13, 31 and 61. They use the four 5/11 capacities. Their increasing lower bounds are 19, 23, 29 and 31, since 17 would itself require 3. Every Mersenne minimum has exponent `k ≥ 7`. The sum of the excesses of their telescope bounds is at most `∑_{k≥7} 2/(2^k−2) ≤ 4/(2^7−2)`. The corresponding product is at most `1/(1−4/126) = 63/61`, by expanding the geometric series. For `a ≥ 5` the total abundancy is at most `(4096/3025)(33/32)(63/61)(20/18)(24/22)(30/28)(32/30) = 73728/36905 < 2`.

## The three exponent classes

The search initializes the simple support to `{3,7,13,31,61}`. Its known odd abundancy includes these five factors and the core. If `a` is odd, the binary seed `2^a+1` already supplies 3. When `a ≡ 2 (mod 4)`, this seed supplies at least one copy of 5. These facts determine the initial remaining capacities for the first two searches.

If `4 | a`, the seed is 2 modulo 3 and has an odd prime factor `x ≡ 2 (mod 3)`. Neither 5 nor 11 divides the seed. For 5 use the period four of 2. For 11 use the period ten, with minus one at exponents five modulo ten. Thus `x` is simple. Every other simple prime congruent to 2 modulo 3 would also supply 3 and exceed its capacity. Consequently any selected prime `x ≡ 2 (mod 3)` must be this binary factor, and receives no further incoming supply. Also `ord_x(2)` divides `2a` and does not divide `a`, so its two-adic valuation is `v₂(a)+1 ≥ 3`. This gives `x ≡ 1 (mod 8)` by Fermat's theorem. These are the only additional restrictions used in the third search.

## Finite upper bounds

The working cutoff is `K = 3,000,000,000` and the enumeration horizon is `H = 32K`. Enumerate all potential path minima up to `H` by writing `p+1 = 2^e d` with `e ≥ 1` and `d` a divisor of the product of unused capacities, with multiplicity. Discard already scanned or unavailable primes. A compositeness witness can discard a candidate. Passing the filter merely retains it. An actual prime cannot fail the trial divisibility and strong probable-prime tests used here.

For each retained minimum the program sharpens its path bound. If 3 is available, the next multiplier `m` is an arbitrary even integer at least two. When 3 is spent, every unprocessed successor is 1 modulo 3. The possibilities for `m` are then 2 modulo 6 for a predecessor `p ≡ 1 (mod 3)`, and 4 modulo 6 for `p ≡ 2 (mod 3)`. Starting with the first multiplier in this progression, discard candidates `mp−1` with a compositeness witness while `m < 30`. With the first remaining `m`, all successors are at least `mp−1`, so the telescope there bounds the remainder. If `m=2`, compare the recursively sharpened bound at `2p−1` with the telescope for the next multiplier in the progression and use their maximum. Multiply the resulting remainder bound by `(p+1)/p`. A path ending immediately also respects this bound. The recursion uses at most five levels.

Each enumerated non-Mersenne minimum is charged to the least prime of `d`. If a prime `q` has remaining capacity `e`, at most `e` distinct minima may be charged to it. Take the `e` largest candidate bounds, also allowing `e` placeholders of size `(H+2)/H` for any unidentified non-Mersenne minima beyond `H`. Multiply these bounds over all `q`, and multiply the bounds for all enumerated Mersenne minima. For the remaining Mersenne minima, put `j = floor(log₂(H+1))+1`. Their product is bounded by `1/(1−4/(2^j−2))` by the same geometric estimate used to force 3. The total upper bound further includes the known odd abundancy and `1+2^(-36)`.

If the known odd abundancy already reaches two, the binary factor makes equality impossible. If the upper bound is below two, equality is again impossible. For a remaining state, the search tries every possible next selected prime up to `K` in increasing order. The smallest unseen prime is necessarily a path minimum, so it appears in the enumeration. Its shift consumes its exact capacities, and its own capacity is one unless it is already supplied by the binary seed. The branch with no more selected primes below `K` uses the same upper bound with the cutoff advanced to `K`. All ratios and strict comparisons use exact fractions.

For `1 ≤ a < 36`, trial division fully factors the binary seed and core shift. Repeatedly adjoining the odd noncore prime factors of each forced prime's shift yields the entire possible simple support. Indeed, if a solution contained further simple primes, take the largest one. Its unique supplier could only be a larger prime outside the computed closure, which is impossible. The script checks the defining equality for each resulting set.

A run of `python3 certify_3025.py` excludes the three infinite classes in 1,603, 1,749 and 3,081 recursive states. The exact finite checks find no solutions.
