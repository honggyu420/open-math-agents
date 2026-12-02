# The complete three-block construction forces changes at four descents

For even word length $n=m-1$, consider the [complete three-block membership rule](check_complete_three_blocks.py). On every primitive circle having five descents, all five cyclic gaps odd and strictly shorter than $m/3$, its prescribed memberships on four-descent words prevent the full necklace bound. Any independent set attaining that bound on every such circle must change at least
$$
\left(\frac{2171}{131220}-o(1)\right)\binom m9
$$
of the construction's four-descent memberships, **over 1.65% in the limit**. This also applies to a full extremizer whenever the unrestricted necklace bound is attained. The obstruction already occurs at strict affine comparisons, before any packet tie is used.

## Why every indicated circle requires four changes

Erase one descent $j$ of a five-odd-gap circle. The predecessor and successor of $j$ now form one even-spaced block ending at the successor $a$. The other two blocks are singletons. Start the three-terminal score comparison at $a$. The next terminal is less than $m/3$ ahead, and the final one is less than $2m/3$ ahead. Thus $a$ wins strictly. Since its clockwise distance from $j$ is odd and at least three, the two four-descent words omitting $j$ and $j+1$ have bits $0$ and $1$, respectively, independent of the ascent decorations.

If all five start bits stay zero, each intervening odd-length arc needs an equal adjacent pair. These five arcs are edge-disjoint. Independence forces every such equality to be $00$, so at most $(m-5)/2$ omissions can be selected, two below the sharp count. Conversely a sharp pattern has only one $00$, hence at most one of the five arcs can have equal endpoint bits. There must be at least four changes around the cyclic list of five start bits; at least two of them are ones. Each of those two formerly-zero start words changes, and its adjacent formerly-one end word must be unselected.

No changed word counted this way can be reused. A start omission recovers its rooted tape by restoring the omitted **one** just before the first bit of the word. An end omission recovers its rooted tape by restoring a **zero** there; the paired descent is immediately before that site. Within each class this is injective on rooted occurrences of primitive necklaces. Between the classes the original three-block membership bit differs. Every primitive obstructed necklace therefore contributes at least four distinct changed words.

## A tradeoff for any independent set

Let $U$ be the unrestricted necklace upper bound in the chosen loop convention. For any full-graph independent set $S$, let $T$ count its disagreements with this three-block membership rule over all four-descent words. Then
$$
T+4(U-|S|)\ge 4N_m.
$$
Indeed, on one of the primitive obstructed circles let $k$ of the five original start zeros be selected by $S$. Their paired end omissions must be zero, so there are at least $2k$ changed words. At most $2k$ of the five arcs have unequal endpoint bits. Every other arc has odd length and contributes an equal adjacent pair. Thus the local necklace deficit $d$ is at least $2-k$: the number of $00$ bonds on an odd independent cycle is $1+2d$. Consequently the local disagreement count plus $2d$ is at least four. The start/end injections let the disagreements sum without repetition. All local deficits are nonnegative, and their sum over **all** binary necklaces, including the constant-circle capacities of the chosen convention, is $2(U-|S|)$ by the two completions per word.

At order 32, $N_{33}=95{,}808$. A full-graph independent set keeping all the prescribed four-descent bits must therefore fall short of $U$ by at least **95,808**. The [verified full-graph construction with deficit 791](forest-order32-quotient-rephasing.md) must disagree on at least $383{,}232-4\cdot791=380{,}068$ four-descent words.

The [direct order-32 comparison](check_packet_order32_disagreement.py) gives **7,133,978 actual disagreements** on the 38,567,100 four-descent words, or 18.4976%. Among them 3,643,705 are selected only by the three-block rule and 3,490,273 only by the full-graph certificate. Both select 15,400,045 and neither selects 16,033,077. The checker groups words by 20,475 visible descent masks. For 36,731,476 words the packet membership is already determined on the whole mask; it enumerates the other 1,835,624 decorations and applies the archived and rephasing repair toggles on this layer. The two loop conventions agree at four descents. Run with `--direct-decoration-check` to compare every decoration-dependent bit with the reference packet evaluator.

## Finite and asymptotic counts

Let $T_m$ be the coefficient of $z^m$ in
$$
\left(\sum_{\substack{3\le g<m/3\\g\ \mathrm{odd}}}(g-1)z^g\right)^5 .
$$
It counts ordered decorated gap lists: there are $g-1$ possible ascent sites in each gap. A nonprimitive five-descent circle must be a fivefold repetition of a one-descent circle. When $5\mid m$ and $m/5\ge3$, exactly $D_m=m/5-1$ of the ordered lists are such repetitions. Otherwise set $D_m=0$. The primitive count is $N_m=(T_m-D_m)/5$ and the finite change bound is $4N_m$. There are exactly $\binom m9$ four-descent words: append a one and prepend a zero to a length-$(m-1)$ word, and choose the nine bit changes among the $m$ successive pairs. This is a bijection.

| Circumference $m$ | Primitive obstructed necklaces $N_m$ | Required membership changes | All four-descent words |
| ---: | ---: | ---: | ---: |
| 15 | 6 | 24 | 5,005 |
| 21 | 512 | 2,048 | 293,930 |
| 27 | 10,176 | 40,704 | 4,686,825 |
| 33 | 95,808 | 383,232 | 38,567,100 |
| 45 | 2,561,944 | 10,247,776 | 886,163,135 |
| 99 | 6,147,281,600 | 24,589,126,400 | 1,731,030,945,644 |

For the limiting constant, normalize the five gaps by $m$. Their decoration weight is asymptotically $m^5\prod x_i$. With four independent odd spacings the lattice density is $m^4/16$, and the fifth is automatically odd because $m$ is odd. Boundary hyperplanes have zero measure. Thus
$$
N_m\sim\frac{m^9}{80\cdot 9!}\,\Pr\{\max X_i<1/3\},
$$
where $X$ has the Dirichlet$(2,2,2,2,2)$ distribution with density $9!\prod x_i$ on the simplex. The nonprimitive subtraction is $O(m)$.

Put $a=1/3$. Translating $X_1$ down by $a$ leaves a simplex with total mass $r=1-a$; the integrated density is $r^9+9ar^8=2816/19683$. Translating two coordinates down by $a$ gives $r=1-2a$ and probability $r^9+18ar^8+72a^2r^7=91/19683$. These polynomials follow by expanding the translated factors in the Dirichlet density. Three coordinates can exceed $a$ only on a null set. Inclusion-exclusion gives
$$
\Pr\{\max X_i<1/3\}
=1-5\frac{2816}{19683}+10\frac{91}{19683}=\frac{2171}{6561}.
$$
Dividing $4N_m$ by $\binom m9\sim m^9/9!$ yields the stated fraction.

Run `python3 investigation/check_packet_five_boundary.py` to reproduce the finite counts and the exact rational integral. At $m=15,21$ it also checks every primitive decorated tape satisfying the hypothesis, both omission bits at all five descents, both injections and their disjointness, and every possible sharp phase.
