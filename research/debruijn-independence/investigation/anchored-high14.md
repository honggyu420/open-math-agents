# Extending a global eight-descent selector to a fourteen-descent chamber

For every sufficiently large prime circumference $m$, one rotation-equivariant parity selector covers all the following masks **simultaneously**.

* Every mask with at most eight descents, and every mask with at most three odd gaps, regardless of its size.
* Every mask whose marks lie in an arc of length less than $m/15$, regardless of its size or its number of odd gaps.
* An open chamber of fourteen-mark masks with thirteen odd gaps and no gap as long as $m/5$, together with all their nonempty subsets.

The first family retains all prescribed contextual choices through seven marks and throughout the three-odd-gap family of the [eight-descent theorem](universal-eight.md). Its eight-mark ties can be re-elected. The fourteen-mark chamber supplies $\Omega(m^{27})$ binary necklaces at each sufficiently large prime circumference, a positive fraction of all necklaces with fourteen descents. The [word rule](skeleton-lifting.md) attains the odd-cycle maximum on each admitted binary necklace. The resulting selected words give an independent set and attain the necklace bound in the induced graph, by the shared-submask [boundary argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph); an excluded circle here has at least nine descents.

A second certificate gives a compatible extension of the *unchanged* [seven-descent and unlimited five-odd-gap selector](seven-point-switches.md) to the same fourteen-mark chamber. The two statements give separate global selectors.

## The finite template and its verification

Let $p=4721$ and use the fourteen clockwise slots
$$
S=(0,470,705,940,1733,1880,2211,2820,3183,3466,3697,4422,4679,4700).
$$
This is one of the [minimum exact-winner obstructions](high-block-lev-repair.md), with thirteen odd gaps. For every nonempty subset, take its clockwise gap tuple, rotate to its lexicographically least tuple, and sort distinct keys by size and then tuple. The prime circumference ensures uniqueness of the least-root index for nonsingletons. This gives 16,353 rotation classes.

The compressed file [anchored-high14.ranks.gz](../certificates/anchored-high14.ranks.gz) contains one byte per key for each of two elections, in the stated key order. The byte is the zero-based clockwise index of the winner starting at the chosen root. First comes the election with 12,978 ranks fixed by the original seven-descent or five-block domain. Second comes the election with 10,332 ranks fixed by the contextual through-seven or three-block domain. For this second election 251 eight-mark classes receive a different legal winner from the published default. At cardinality eight all children have at most seven marks, so any legal winner can be used independently of other eight-mark masks. Every eight-mask outside the added families keeps the original legal winner.

The [direct checker](check_anchored_high14.py) enumerates the subsets as physical coordinates, verifies each pinned winner against the corresponding global evaluator and checks the actual clockwise parity after all 98,305 nonwinner deletions for each election. It repeats both checks at a different prime, $8{,}000{,}009$, on two nearby tops sharing thirteen marks. The simultaneous theorem rests on the following gluing argument.

## One selector across the whole chamber

Put $\epsilon=1/(128p)$. Admit any mask $U$ for which an injective map $\phi$ into the slots of $S$ preserves circular order and satisfies, for every ordered pair of distinct marks $x,y$,
$$
\left|d_m(x,y)/m-d_p(\phi x,\phi y)/p\right|<\epsilon,\qquad
d_m(x,y)\equiv d_p(\phi x,\phi y)\pmod2.
$$
Here $d$ denotes clockwise distance. The image can equivalently lie in any translate of $S$. Any nonempty subset of an admitted mask inherits such a map.

Each observed normalized pair distance determines a **unique** slot distance, since distinct slot distances differ by at least $1/p>2\epsilon$. For two valid maps $\phi,\psi$, choose a reference $x$. For every $y$, the equality of slot distances from $x$ gives $\psi y-\phi y=\psi x-\phi x$ modulo $p$. Thus their images differ by one common translation, including on singleton masks. The certificate is defined on rotation classes. Both maps pull its winner back to precisely the same physical mark. This resolves shared subsets from any number of different physical top masks. After deleting a nonwinner use the restricted map and the certified slot deletion; the physical parity condition transfers both distances.

It remains to check overlap with the prescribed global choices at *other* orders. On this chamber the number and order of blocks, and every clockwise parity used by the lower selectors, agree with the slot template. Their real-valued comparisons depend only on integer bins and fraction orders on a 15-grid and affine comparisons with multipliers three and seven. For example the order of the fractional parts at $u$ and $v$ relative to a common root can change only where $15d(u,v)/m$ is an integer. The same pair-distance statement with multiplier three or seven applies to comparing the associated affine scores. This follows directly from the [seven-layer evaluator](seven_selector.py) and the [contextual evaluator](universal_eight.py), including its five-point context checks. Integer lookups and the candidate tests then use only the preserved discrete data. At the prime $p$ every nontrivial such comparison is at least $1/p$ away from its integer wall, and its change is at most $15\epsilon<1/p$. Thus each global lower winner pulls back unchanged throughout the chamber. This proves the two global gluings, rather than a separate existence result for each top.

For the density statement, vary the first thirteen full-slot gap lengths independently by less than $\epsilon m/32$ around their prescribed proportions, keeping their individual parities. The fourteenth gap is determined and has the required parity because both circumferences are odd. Every partial sum, and therefore every clockwise distance, stays within the tolerance. All fourteen gaps are bounded below by a positive constant times $m$; the largest template gap is 793. There are $\Omega(m^{13})$ full gap lists even after quotienting by the fourteen possible roots. Each gap of length $g$ allows $g-1$ positions for the ascent between its successive descents. This gives $\Omega(m^{14})$ binary decorations per gap list and the claimed $\Omega(m^{27})$ necklaces. The total number of fourteen-descent necklaces is $O(m^{27})$ by the same composition-and-decoration count.

## Unbounded cardinality on the short arc

On a short-arc mask use the first mark in its unique unwrapping of span less than $m/15$. This is intrinsic, equivariant, and retains its winner after every nonwinner deletion. Within such an arc the outcomes of all lower comparisons through seven marks depend only on the order of marks and the parities of the consecutive gaps. Indeed relative 15-grid coordinates lie in the first or last bin, their fraction orders are determined by which side of the chosen root they occupy and their linear order, and the affine comparisons at three and seven cannot cross a nontrivial wall. The [direct checker](check_anchored_high14.py) tests every one of the $1+2+\cdots+2^6=127$ possible signatures at sizes one through seven. Every contextual winner is the first mark. At size eight the old rule selects the other end on 16 of the 128 signatures; choosing the first instead remains legal by exact retention.

For the prescribed three-block choices at larger sizes, the contextual veto requires 15-grid bins absent in a short arc. The ordinary three-block scan compares its three right endpoints and tests each candidate separately against those endpoints. If it chose a mark different from the first mark of the short arc, keep the three endpoints, the chosen mark and that first mark. The blocks, endpoints, and outcome would persist on a subset of at most five sites, contradicting the tested cases. The one-block quantile has the same restriction argument using just its right endpoint and the two marks. Thus the short-arc rule preserves the entire prescribed unlimited three-block family.

Finally, every auxiliary interval of length at most $p/15+1/128$ in $S$ contains at most four slots, as verified by the checker. If a slot-mapped mask is also short-arc its slot image therefore has at most four marks. The two added constructions agree there by their common contextual choices through seven. Both added families are hereditary. Together with the choice of the remaining eight-mark ties this completes the simultaneous extension.
