# An alternating-gap pivot and the full graph at order 66

At binary word length 66, the simple de Bruijn graph has independence number **36,342,839,070,591,952,438**. When constant loops are retained, the number is **36,342,839,070,591,952,437**. At the corresponding prime circumference 67, the [skeleton lifting theorem](skeleton-lifting.md) reduces sharpness on all words to a finite set of deletion checks. The following construction supplies the compatible ranks and bits deterministically.

For each pure clockwise gap list $g$ of odd size $k$, define $S_i$ as the alternating sum of its $k$ gaps starting at index $i$, with positive first sign. Choose an index maximizing $S_i$. Break ties by the lexicographically smallest clockwise gap list starting at that index. Force the [phase](skeleton-phase-conflicts.md) at this single index to zero. The remaining phase problem has only binary clauses. It asks for the winner on every pure necklace and compatible endpoint bits between them. A general proof of feasibility at every prime remains open.

Fixing a zero at index $i$ pairs the following $k-1$ marks consecutively. Exactly one phase in each pair must be one. Represent the pair by a Boolean variable and its negation. The two phases in every adjacent pair of marks cannot both be one, so keep these conflicts also across pair boundaries. The one-even-gap conflicts use the two demand lists in [the phase formulation](skeleton-phase-conflicts.md). The [implementation](alternating_pivot_2sat.cpp) finds strongly connected components of the implication graph. Its reverse edges are available by complementing both ends of every forward edge. When no component contains both literals of any variable, component order supplies an assignment.

At circumference 67 this calculation has 37,863,988 literal vertices and 174,716,804 directed implications. The resulting ranks pass the independent [tiling-index checker](check_skeleton_tilings.cpp) on 2,270,882 pure necklaces and 35,676,949 one-even-gap necklaces, covering 60,337,799 deletion incidences. The number of binary necklaces at this prime circumference is 2,202,596,307,308,603,180. Substitution in the necklace upper bound gives the two cardinalities above.

## Two obstructions valid across prime circumferences

**Forcing the maximizer itself to win fails at every prime circumference at least 13.** Requiring zero both at the chosen maximizer and its clockwise successor would force this choice, since consecutive zeros occur only once in a maximum phase pattern. Take a pure triple with gaps $(a,b,b)$ for odd integers $3≤a<b$ and circumference $m=a+2b$. Its scores are $(a,a,2b-a)$, giving a unique maximizer at rank two. In the almost-pure pair with marks $0$ and $a+b$, insert a third mark first at $a$ and then, in a separate completion, at $b$. The two pure completions are rotations of the same gap triple. Its prescribed winner in the first is $a+b$, at odd clockwise distance from the inserted mark $a$, forcing the later endpoint on deletion. In the second its winner is zero, at even clockwise distance from $b$, forcing the earlier endpoint. These requirements are inconsistent. At primes congruent to one modulo four take $a=3$. At primes congruent to three modulo four and at least 19 take $a=5$. The first prime example has circumference 13 and gaps $(3,5,5)$.

**Forcing zero at all maximizers fails at every prime circumference at least 31.** Take a five-mark necklace with gaps $(a,a,b,b,b)$ for odd $3≤a<b$. Its five scores are $(b,2a-b,b,b,b)$. Four mandatory zeros leave room for at most one phase of one, whereas a maximum stable choice on a five-cycle needs two. Shifting all the four mandatory zeros to their successors has the same obstruction. Write $m=2a+3b$. For primes congruent to one modulo three take $a=5$ and for primes congruent to two take $a=7$. The first relevant prime in these two classes is respectively 31 or 41, so $b$ is odd and strictly greater than $a$ throughout. The first obstruction uses gaps $(5,5,7,7,7)$ at circumference 31. The checker verifies the smaller prime circumferences in both minimality claims.

## Effect of breaking ties

For every prime from 5 through 61, zero at a single lexicographically smallest maximizer extends to a full skeleton. The same holds, in a separate run, for zero at its immediate successor. For the lexicographically largest maximizing rotation each of these two prescriptions first fails at circumference 59, then fails again at 61. At circumference 59, restricting the coupled skeleton to pure sizes at most nine still permits either of the two largest-rotation prescriptions. Including the eleven-mark pure layer already yields an obstruction. The certificate for circumference 67 uses zero at the smallest maximizing rotation.

For example, the solver regenerates the raw order-66 witness using the following commands from this directory. The checker accepts a raw stream of endpoint bits and winner ranks.

    c++ -O3 -std=c++17 alternating_pivot_2sat.cpp -o pivots
    c++ -O3 -std=c++17 check_skeleton_tilings.cpp -o tilings
    ./pivots 67 min pivot ranks67.bin
    ./tilings 67 ranks67.bin

The [compressed order-66 rank certificate](../certificates/prime-skeleton-66.ranks.gz) can be checked directly by unpacking it and running the tiling verifier above. The SHA-256 hash of the 37,947,831-byte raw certificate is `31b0d79c7e80bbedb8eea81c9febe2ad1b847ce6c5079951974529f2ee955c11`. Its deterministic gzip archive has hash `f8407b1a7e1336a73a55553a3dad2f63fea2bbd2277b3c0a24e482ccc2ab07f0`. A different valid assignment may have a different hash.

## Strongly connected components in the computed instances

The following measurements concern the particular implication graph generated above, including its endpoint auxiliary variables. A complementary pair consists of two distinct components exchanged by negation. Component sizes count literal vertices. A pair spans multiple pure sizes if it includes phase variables from necklaces with different numbers of marks. Both components in a complementary pair give the same count of represented pure sizes.

| Circumference | Complementary pairs | Pairs with size above one | Pairs spanning multiple pure sizes | Largest single component |
| ---: | ---: | ---: | ---: | ---: |
| 31 | 327 | 206 | 0 | 10 |
| 43 | 10,477 | 5,922 | 0 | 29 |
| 53 | 178,008 | 97,427 | 0 | 44 |
| 59 | 964,604 | 523,157 | 1 | 80 |
| 61 | 1,692,639 | 915,931 | 4 | 153 |
| 67 | 9,127,356 | 4,917,519 | 16 | 954 |

These are feasible instances with zero at the lexicographically smallest maximizing rotation. Cross-size components can occur in a feasible case. Conversely an infeasible prescription can contradict itself within one pure size. At circumference 59, zero at the lexicographically largest maximizing rotation gives two self-complementary components. One has size 600 with pure size 13 alone. The other has size 1,520 and includes pure sizes 11 and 13. At circumference 29, zero at the [affine pivot](affine-pivot-obstruction.md) gives one self-complementary component of 788 literals with pure sizes 3, 5 and 7. These examples allow both outcomes for a component spanning multiple sizes. They leave open the general structure of the implication graph.

    ./pivots 67 min pivot --components
    ./pivots 59 max pivot --components
    ./pivots 29 affine pivot --components
