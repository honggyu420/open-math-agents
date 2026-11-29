# Extending the five-block construction to seven-point circles

Let \(n=2h\ge2\) and \(m=n+1\), with \(\gcd(m,105)=1\). The induced binary de Bruijn graph on words with **at most seven descents** has exactly
\[
V=\sum_{j=0}^7\binom m{2j+1}
\]
vertices and independence number
\[
\boxed{\displaystyle \delta+\frac{h\sum_{j=1}^7\binom m{2j}+8\binom m{16}}{m}},
\]
where \(\delta=1\) with the two constant loops removed and \(\delta=0\) with the loops retained. The underlying selector simultaneously handles every mask with at most five odd descent gaps, with an unrestricted number of descents. It covers **every pure seven circle**, meaning seven marks with all seven cyclic gaps odd.

The [35,651-byte universal endpoint table](universal-seven-switches.bin.gz) works at every such circumference. An exact finite [chamber verifier](check_seven_chambers.cpp) covers all \(105^6=1,340,095,640,625\) normalized geometric cells. The theorem proves the full even-order conjecture only at orders for which these mask families already exhaust the graph. Seven odd gaps with an arbitrary number of additional even gaps and the unrestricted conjecture remain outside this theorem.

## Free six-point switches preserve the full five-block family

In a six-point, five-block circle write \(p,q\) for the two endpoints of its sole even gap, in that clockwise order. The old rule chooses one of the five rightmost representatives. Introduce a switch precisely if the following hold.

1. The old choice is \(q\).
2. On replacing \(q\) by \(p\) among the five representatives, either \(p\) wins, or a block at odd clockwise index from \(q\) wins.

Either endpoint can then lead the six-point circle. On deleting \(q\) this follows from condition 2, since the return trip to \(p\) from \(q\) has odd length. On deleting any singleton the two endpoints give the same distance parity. Deleting \(p\) constrains only the original choice. Assign each eligible six-point rotation class any Boolean permission for moving from \(q\) to \(p\).

To lift *arbitrary* such permissions to arbitrary five-block masks, fix their five right ends and let \(r\) be the old winning endpoint. Scan the earlier marks of its block in clockwise order, beginning at that block's left end. Choose the first \(x\) for which the six-point circle consisting of \(x\) and the five right ends has permission to switch. If none qualifies, retain \(r\).

For this scan, call the replacement of \(r\) by an earlier site \(y\) unsafe if the new winning representative belongs to a nonzero even-index block. If \(x<y<r\) are in the same block and \(y\) is unsafe, \(x\) is unsafe too. Apply the [six-point substitution identity](prime-selector-five-table.md#how-a-five-point-choice-lifts-to-whole-blocks) to the two endpoints \(x,y\) and the four unchanged representatives. The winning index with \(y\) is even and nonzero. The identity forces another even nonzero index with \(x\). Consequently a permitted \(x\) makes every potential next terminal \(y\ge x\) safe. When \(r\) is deleted and \(x\) was chosen, this proves the replacement winner lies on the same parity side of \(r\) as \(x\), even if the scan changes the new winner within its block.

Deleting an internal nonwinner leaves the scan's result unchanged. On deletion of an external singleton the lower three-block rule is unchanged, and all possible choices in the old winning block have the same parity as its right end from that observer. On deletion of the terminal of a losing nonsingleton block the original substitution identity gives agreement for the winning right ends, and this remains true for every choice in either winning block. The construction commutes with all rotations and preserves the original pure five-point choices.

## Local seven-point theorem

Write \(d_0,\ldots,d_6\) for a pure seven circle in clockwise order, with cyclical subscripts. After deleting \(d_j\) the even gap runs from \(d_{j-1}\) to \(d_{j+1}\). Let \(u_j\in\{0,1,2,3,4\}\) index the five-point winner on the consecutive representatives \(d_{j+1},\ldots,d_{j+5}\), starting at index zero. The initial clockwise-distance parity forecast from \(d_j\) is \(1+u_j\pmod2\).

The substitution identity applied to \(d_{j-1},d_{j+1}\) and their four common subsequent representatives says
\[
u_j\ne0\ \Longrightarrow\ u_j\not\equiv u_{j+1}\pmod2.
\]
Indeed the winner with the left endpoint substituted has index \(1+u_{j+1}\pmod5\), and when this index wraps to zero the tested parity is 1, which still equals \(1+u_{j+1}\pmod2\). Thus \(X=\{j:u_j\text{ odd}\}\) is an independent set in the cycle \(C_7\). A forecast can be flipped exactly when \(j,j+1\notin X\). In that case \(u_j=0\) by the implication and condition 2 for an endpoint switch is exactly that \(u_{j+1}\) be even.

Temporarily treat these switches as independent. A proposed leader \(d_a\) is possible exactly when its clockwise **index** distance from every \(x\in X\) is even. The observer \(x\) requires even distance, with a zero distance exempt automatically. Its predecessor requires odd distance unless it is itself the proposed leader. This gives the same condition around an odd circumference in index space. Every remaining observer is movable or is the proposed leader. Index parity equals clockwise-distance parity on the pure circle.

If \(X\) is empty all seven leaders are possible. Otherwise every gap of \(X\) is at least two, their sum is seven, and three odd gaps would cost at least nine. There is exactly one odd gap. If it has length \(g\), its initial endpoint and every other site along the gap, excluding the final endpoint, give exactly \((g+1)/2\ge2\) leaders. To see necessity, cut just after the proposed leader and read the members of \(X\) in clockwise order up to that leader. They must all have the same unwrapped parity. The cut therefore lies in the sole odd gap. This argument holds for any odd number of points when the corresponding lower substitution identity is available. At nine points \(X=\{0,3,6\}\) is the first combinatorially possible obstruction.

## Coincidences under rotation

A fair independent coin per six-point rotation class provides the required permissions. On seven circles for which two different deletions never produce rotations of one another, every local switch is independent. Fixed forecasts give the conditions just proved. For any feasible \(a\), its success probability is \(2^{-t+[a\text{ movable}]}\), where \(t\) is the number of movable forecasts. These events are disjoint. The [single exceptional gap lemma](prime-selector-layers.md#a-single-exceptional-gap) allows at most one leader when every gap is odd.

For completeness, coincident deletions can occur only on a seven-term modular arithmetic progression. In fact a nontrivial translation taking one deleted subset to another implies that the full set of seven marks differs from its translate in exactly two membership bits. The order of this translation is at least 11, by the hypothesis on \(m\), excluding any fully occupied translation orbit or periodic seven-set. In the cycles of this translation there is therefore precisely one run of seven consecutive occupied sites. Conversely the two end deletions of a seven-term progression give translated six-sets. There is no other coincident pair. Any second translation overlapping the progression in six places must belong to its cyclic subgroup, where a seven-term interval in a cycle of length at least eleven overlaps in six places only at shifts by one step in either direction.

Write the common difference divided by \(m\) as \(\tau\in(0,1)\). The clockwise order and every five-point chamber for the progression \(\{i\tau\}\), \(0\le i\le6\), stay constant between consecutive numbers \(k/(15s)\), \(1\le s\le6\). Equality would imply that the translation order divides \(15s\), impossible here. For a given interval it is possible for all seven gaps to be odd only if for some parity \(e\) of the integer difference, the site indexed by \(i\) has parity \(ie-\lfloor i\tau\rfloor\pmod2\) equal to its clockwise position index modulo two. Enumerate the resulting 126 intervals with exact rational midpoints. On each, use a single fair switch bit for the two coincident deletions. The minimum success probability is 1/32. The numbers of intervals by probability are

| Probability | 1/32 | 1/16 | 3/32 | 5/32 | 1/4 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| Intervals | 12 | 6 | 14 | 12 | 52 | 30 |

## Fair-switch density

For seven points rooted at the first, normalize the circle to length 15. Record the integer parts of the six other coordinates in order of increasing fractional part. There are \(15^6\) equal-volume chambers, with no ties for actual masks since \(m\) is coprime to 15. The audit uses the surrogate circle of length 105, places each fractional rank \(i=1,\ldots,6\) at \(7b_i+i\), sorts the positions, and evaluates the [existing five-table](prime-selector-five-table.md#finite-proof-covering-every-admissible-circumference) for each of the seven windows. Geometric calculations use these positions and parity calculations use the abstract cyclic indices.

| Frozen leaders | Locally possible leaders | Fair-switch success probability | Chambers |
|---:|---:|---:|---:|
| 0 | 2 | 1/4 | 2,318,869 |
| 0 | 3 | 1/2 | 5,823,181 |
| 0 | 4 | 3/16 | 1,125,824 |
| 0 | 7 | 7/64 | 42,050 |
| 1 | 2 | 1 | 2,080,701 |

Averaging gives \(185206399/364500000\). The frozen rate is \(77063/421875\approx0.18267\). Rooted odd-gap configurations of a given \(m\) become equidistributed in the six-dimensional ordered simplex. Writing their gaps as \(3+2h_i\) gives a uniform weak composition of \((m-21)/2\) into seven parts. The simplex Riemann sums converge for every chamber because every boundary lies in finitely many hyperplanes. Each rotation class contributes the same seven roots, and the progression exceptions contribute only \(O(m)\) rooted shapes out of \(\Theta(m^6)\). Taking expectations gives a simultaneous selector of asymptotic lower density 50.81108…%. The minimum success probability away from progression exceptions is \(7/64\). The finite-length weighted bound follows by linearity of expectation.

## A deterministic rule with density 84.47105…%

On a switchable six-mark circle root the ordering at the clockwise end \(q\) of its even gap. List the six surviving marks as \(y_0=q,y_1,\ldots,y_5\) in clockwise unwrapped order. Let \(k\) maximize \(7y_i-im\) over these six indices. Retain \(q\) if \(1+k\) is odd and move to the other endpoint if it is even. On a nonswitchable shape keep the original choice. The maximizer is unique since \(m\) is coprime to seven.

For a pure seven circle list its seven marks as \(d_0,\ldots,d_6\), and rank them by \(7d_i-im\). On deleting \(d_j\) the six survivor scores above differ from the seven scores of those same six points by a common constant. Thus the mutable forecast equals the parity of the clockwise index distance from \(j\) to the top-ranked surviving mark. It is enough to know the top two of the full list to determine all forecasts and check the seven possible leaders. The six-mark rule is unchanged by reinserting the missing mark anywhere admissible inside the even gap. Consequently it gives a single permission per rotation class, including all progression coincidences.

Within a rooted 15-grid chamber write the normalized coordinates as \(b_i+f_i\). The integer parts \(b_i\) and the ranks of all \(f_i\) are known. Split this ordered fractional simplex by the same construction, now on a grid of seven instead of fifteen. There are \(7^6\) subchambers of equal volume. Each comparison between two scores has the form
\[
(7b_i-15i)-(7b_j-15j)+7(f_i-f_j)>0.
\]
All of these comparisons are constant within each subchamber. To count them, the verifier tabulates a bitset of the \(7^6\) subchambers satisfying each comparison of a fractional rank pair and an integral threshold. For any fixed pair proposed as first and second, intersect the first-over-second comparison with the second-over-each-other-point comparisons. These events are disjoint for distinct ordered pairs. Sum their sizes for the pairs whose forecasts succeed. The implementation also cross-checks the bitset method against direct integer evaluation of all 117,649 cells on each of eight mixed-outcome chambers.

Exactly 1,131,992,885,100 of \(105^6=1,340,095,640,625\) subchambers pass, giving \(2156176924/2552563125=0.8447105197\ldots\). The same simplex Riemann sums prove the asserted asymptotic density for the deterministic rule.

## Propagating forced switches raises the density to 99.70456…%

Classify each six-point shape by a rooted 15-grid chamber, starting at the counterclockwise endpoint of its unique even gap. These \(15^5\) chamber indices are rotation invariant. Assign domain \(\{0,1\}\) to every switchable shape and \(\{0\}\) to the rest. A domain of \(\{1\}\) takes the earlier endpoint.

For each rooted seven chamber, derive the domain at each of its seven deletions. Test each proposed leader \(a\) under these domains, allowing each deletion its own independent choice. If a leader is possible, record the unique bit it requires from deletion \(j\ne a\), and both available bits at the unconstrained deletion \(j=a\). Remove each bit lacking support in at least one chamber where the given six chamber occurs. Apply all removals at once and repeat to stability. This computation restricts where the eventual rule may search. The positive density calculation only needs to verify the performance of the resulting concrete rule, so no necessity assumption about the restrictions is required.

Initially 218,733 six chambers are switchable. The successive numbers of newly fixed bits are 70,452, 47,031, 1,237, 991 and 295. The sixth pass makes no change. All 98,727 unresolved chambers keep both options, and every seven chamber has a local candidate at the fixed point. In particular, no two different insertions into the same six-point shape can initially force opposite endpoints. The remaining choices are settled by the two-bit certificate in the next section.

Use the forced value wherever a domain is a singleton and the original affine prescription wherever it still contains both bits. This construction again acts on six-point rotation classes and lifts to the unrestricted five-block family. For exact counting, the outer chamber pass in the previous section now uses the propagated domains. Fixed bits give constant forecasts, while variable ones use the affine score comparison. The [domain propagation audit](check_seven_propagation.cpp) and the same microchamber counter give exactly
\[
\frac{1336136471999}{1340095640625}
=\frac{190876638857}{191442234375}
=0.997045607413398\ldots .
\]
The missing 3,959,168,626 chambers have positive total volume and witness the limitation of this particular prescription. The universal certificate in the next section resolves all the remaining chambers.

## A universal table completes the seven-mark layer

For each of the \(15^5=759,375\) six-point chambers, the final rule assigns two bits. On a nonswitchable six circle retain the original choice. Otherwise let \(b\) be the affine switch decision (0 retain, 1 move). Use bit \(b\) of the chamber's assignment in its place. Exactly 580,093 chambers always retain, 97,121 follow the affine decision, and 82,161 always move. Each nonzero action in the entire table occurs only on a legally switchable six shape. The earlier lifting lemma puts these decisions on all five-block masks, regardless of mark count.

To index the certificate, root the six-point geometry at the counterclockwise endpoint \(p\) of its single even gap. Write the other five clockwise offsets in units where the circumference is 15 as integer part plus fractional part. Read their integer parts in increasing order of fractional part as five base-15 digits, most significant first. The resulting index \(v\) lies in \(0,\ldots,759374\). After gzip decompression, the two assignment bits occupy bits \(2(v\bmod4)\) and \(2(v\bmod4)+1\) in byte \(\lfloor v/4\rfloor\), least significant bit first. The payload is 189,844 bytes before compression.

The search gave Boolean variables to the permitted alternatives for each affine decision. It began with the propagated assignments, generated violated deletion constraints on concrete chamber and affine-rank pairs, and refit the switch choices. The last satisfiable system involved 46,361 variables and 879,598 clauses. The verification uses only the table and the published pure five winner, with no dependence on the search or the intermediate propagated domains.

To verify, reconstruct the seven six-point indices and the old five forecasts on each rooted 15-grid chamber. For each possible top pair of the seven affine scores apply the table at each deletion, try all seven upper leaders, and require one that passes all six necessary parity comparisons. The bitset intersections above count the affine subchambers for which a top pair is actually possible. This time **all 1,340,095,640,625 cells** have a leader. Coprimality to 105 excludes fractional walls on actual integer mask geometries. The concrete six rule acts on the deleted mask itself, including when two different deletions produce rotations of one another. Thus all seven-point decisions coexist, without a per-circle choice of lower switches.

Every admissible nonempty mask with at most six points has at most five odd gaps, since the number of odd gaps is odd. At seven points the only additional case is a pure seven circle. This proves the deletion selector through the entire seven-mark layer. For the graph count, a binary circle with \(j\) descents corresponds to \(2j\) change sites and a choice of boundary bit. The upper-bound decomposition in the [bounded-descent count](descent-layers.md#counting-the-circles) applies for \(j\le8\). A nontrivial repetition factor would divide both \(m\) and the positive descent count \(j\), impossible here. On boundary circles with eight descents the endpoint omissions contribute one selected word per admissible pair. The [common-subcircle argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph) proves independence between adjacent such pairs. This gives the formula at the beginning.

## The obstruction at eight marks

At \(m=101\) take the eight marks \(D=(0,2,23,26,37,66,95,98)\). Deleting each mark in that order gives the seven-mark leaders
\[
(66,0,0,23,66,23,66,26).
\]
No choice of leader in \(D\) satisfies all required deletion parities. This particular universal table cannot extend unchanged to the full eight-mark layer. Other tables, or different independent-set constructions, can still reach the conjectured bound.

The obstruction also applies to a potential full-graph independent set that depends on the complete word, even one that assigns different values to different ascent patterns. In any binary circle realizing \(D\) the fixed seven-descent word values at omissions \(j\in D\) are \(1-([b_j-j]_{101}\bmod2)\), where \(b_j\) is the displayed deletion leader. The endpoint values at the eight listed marks are therefore \((1,0,1,1,0,1,1,0)\), with the complementary value forced at each \(j+1\). The three disjoint omission intervals \([1,2]\), \([24,26]\), and \([67,95]\) each have endpoints inconsistent with strict alternation. Every interval needs an equal adjacent pair. A sharp independent pattern on a simple odd cycle has exactly one such pair. No choice of the remaining word memberships can make this circle sharp while preserving all the prescribed seven-descent values.

The gap sizes are \(2,21,3,11,29,29,3,3\). Each positive gap \(g\) admits \(g-1\) positions for the unique intervening ascent. The resulting product is 1,254,400 distinct binary necklaces, because their descent mask has full period. A sharp odd-cycle pattern with its zero pair at \(r,r+1\) assigns the omission \(j\) the bit \([j-r-1]_{101}\bmod2\). Comparing all 101 such patterns on the 16 fixed positions yields minimum Hamming discrepancy **four**. The numbers of patterns at discrepancies \(4,5,\ldots,12\) are \(14,1,17,2,32,4,16,1,14\).

In this example the 16 protected words from different decorated necklaces are disjoint, and within each necklace each occurs once. A length-100 word and its missing bit fix a cyclic completion. A repeat within one necklace would require the same missing bit by weight, and would give a nontrivial period. For the same seven-descent word to occur in two different eight-descent completions, its missing bits must differ. Keeping the visible word aligned, its two hidden bonds then place the additional descent at adjacent sites. The two descent masks have symmetric difference exactly two. However every nontrivial translate of this particular \(D\) has symmetric difference at least eight from \(D\), by direct comparison at the 100 possible nonzero shifts. The two completions thus cannot both have masks in this fixed family. Consequently any full-graph independent set attaining the necklace upper bound must change at least **5,017,600 distinct seven-descent word memberships** relative to this prescription.

Keeping all prescribed memberships also has a direct cardinality cost. On each of the 1,254,400 circles the three disjoint intervals force at least three equal adjacent pairs. Independence forces every such pair to be 00. On a cycle of length 101 with no adjacent ones, the number of 00 edges is 101 minus twice the number of selected windows. Each of these circles therefore loses at least one selection against its individual bound. Summing over all binary necklaces counts every length-100 word twice. Thus an independent set that keeps this table's entire seven-descent restriction falls at least **627,200 words** short of the full necklace upper bound.

There is also a uniform lower bound as \(m\) grows. Since \(101\) is coprime to 105, this concrete shape lies off every fractional and affine wall used in its deletion computations. In a sufficiently small open neighborhood of its normalized seven gap parameters (the eighth is determined by the total), the same deletion-leader indices and the same endpoint parity obstruction persist whenever the seven odd gap parities and one even gap parity are kept. The neighborhood can be taken small enough that every gap is a positive constant times \(m\). For all sufficiently large odd \(m\) coprime to 105 this gives \(\Omega(m^7)\) lattice gap lists. The unique even gap fixes their rooting, so they are distinct descent-mask necklaces. Each supports \(\Omega(m^8)\) choices of intervening ascents. Its unique even gap also makes it aperiodic, ensuring distinct decorations give distinct binary necklaces. At most two such necklaces can be accounted for by changing a given seven-descent word. Thus any full-graph independent set attaining the necklace upper bound must change \(\Omega(m^{15})\) of this universal construction's prescribed seven-descent memberships. There are exactly \(\binom m{15}=\Theta(m^{15})\) length-\(n\) words with seven descents. A positive fraction of the entire seven-descent layer must therefore change. The same holds relative to the family with at most seven descents, since the smaller layers have lower order. This concerns the particular table exhibited here. It gives no deficit bound for a solution that is free to choose its lower layers differently.

A separate example shows why testing just the previously used right-end lifting rule can understate what is possible. At \(m=157\) take \(D=(0,8,33,40,55,98,151,154)\). The odd-block right ends beginning at \(q=8\) choose 40. Replacing \(q\) with \(p=0\) changes their choice to 0. Seen from 8, the clockwise distances 32 and 149 have opposite parity. Thus the representative-substitution rule fails. Yet the full deletion leaders are \((40,0,0,55,0,151,98,40)\), and both 0 and 8 satisfy all the upper tests.

The right-end reduction has a further difficulty. For the same five right ends \(4,15,36,39,42\) at \(m=53\), an earlier candidate 0 in the first block is accepted, while a candidate 2 is declined. An earlier interior mark may therefore affect the parity forecast even when the merged prefix's rightmost mark is declined.

Replay all three examples using `python3 investigation/seven_selector.py --boundary`.

## Why a fixed grid cannot solve every pure order

A selector using only integer bins and the relative order of fractional parts on a fixed grid of size \(L\) cannot assign an equivariant pure \(p\)-point winner for every large admissible circumference when \(p\) is an odd prime not dividing \(L\). At the regular \(p\)-gon rooted at any of its points the fractional parts of \(Li/p\), \(0\le i<p\), are distinct. This polygon lies strictly inside a single rooted chamber. Re-rooting at any other vertex gives the identical rooted chamber. Small perturbations preserve this coincidence at all \(p\) choices of root. For every sufficiently large admissible \(m\), choose \(p\) odd gaps within two of \(m/p\) summing to \(m\) by distributing the needed increments of two between neighboring odd sizes. Their normalized polygon lies in such a neighborhood. A rule returning the same relative index at every possible root then chooses different physical marks, violating rotation-equivariant consistency. In particular the 15-grid alone cannot finish seven points, even at primes. The affine seven score introduces exactly the additional denominator relevant to this symmetry.

## An unrestricted number of odd gaps in a short arc

The deterministic selector extends further to **every** admissible nonempty mask whose marks lie in a clockwise arc of length \(<m/7\), whatever its odd-gap count. Unwrap these marks after the unique empty gap of length \(>6m/7\), and call the resulting first mark \(v\). Assign \(v\) on every added shape. Removing any other mark preserves \(v\), and removing \(v\) still leaves a short-arc shape.

It remains to check that previously assigned shapes inside the arc already choose \(v\). On one block, before the long gap any unwanted mark in the unwrapped block trails the terminal by more than \(6m/7\). From \(v\) onward up to that terminal every mark trails it by less than \(m/7\). The one-block cutoff \(2m/3\) therefore selects \(v\).

On three blocks the affine maximizer \(3x-im\) among right endpoints is the first right endpoint in the short arc. In coordinates based at that right endpoint the other two right ends satisfy \(0<b<c<m/7\). The nine realizable cutoff-table rows with integer bins at most two have first cutoff index 4 or 5. For candidates \(x<0\) physically before this endpoint but inside the arc, \(m+x>6m/7\), so the cutoff accepts them. Also \(x>-m/7>c-2m/3\). Candidates from the far side of the long gap have \(m+x<m/7\) and fail the cutoff. The earliest accepted mark or the endpoint itself is \(v\).

The pure five rule on short arcs selects the first physical mark, since every three-block deletion selects its first physical survivor and the admissible five-point winner is unique. On arbitrary five blocks, the winning right endpoint \(r\) is thus the earliest physical right endpoint. An internal candidate \(x\) of this block physically before \(r\) is safe, because replacing \(r\) by \(x\) leaves \(x\) earliest among the five right endpoints. On the six-mark test the affine best survivor is the first physical mark: along the short arc, from one survivor to another the score increases by less than \(m\) from displacement and decreases by at least \(m\) from the index. Hence the best survivor is \(x\) when \(x\) physically precedes \(r\), and \(r\) when the candidate lies beyond the long gap in the unwrapped winning block. The former case takes the switch and the latter case retains \(r\). Scanning permitted candidates therefore chooses \(v\).

Finally every pure seven circle in the arc admits \(v\) since all of its six-mark deletions choose their first physical survivor. Uniqueness of its seven-point leader ensures agreement with the established rule. For examples with arbitrarily many odd gaps, take \(0,3,\ldots,6h\) on sufficiently large admissible circumferences \(m>42h\). All \(2h+1\) gaps are odd.

## A full seven-mark certificate at order 66

At circumference 67, 34,236 switchable six-mark rotation classes occur as deletions of pure seven circles. An [endpoint permission bit vector](seven-switches-66.bin.gz) of 2,182 compressed bytes moves 19,429 of them to the earlier endpoint. Unused switches can be set to zero. The [independent integer verifier](check_seven_certificate.py) computes both lower choices from physical coordinates, decodes the bits in lexicographic order of the gap tuples beginning at the unique even gap, and checks every deletion for a leader on each of the 67,860 pure seven necklaces. The uncompressed vector uses one bit per rotation class with least significant bit first in each byte. The five-block lifting argument proves the other masks continue to satisfy their deletion constraints.

This independent finite certificate reaches the same order-66 conclusion as the universal theorem. On the induced order-66 graph on words with at most seven descents, the [bounded-descent count](descent-layers.md#counting-the-circles) gives 372,481,354,763,140 vertices and exact independence number 185,463,706,514,626 after removal of the two constant loops. Retaining the loops gives 185,463,706,514,625.

Run the [rational progression and table checker](check_seven_switches.py) with `--all` to rebuild the five-point lookup and compile and run the [exhaustive chamber counter](check_seven_chambers.cpp). Run `python3 investigation/check_seven_certificate.py` for the order-66 certificate. The [reference selector](seven_selector.py) implements both the universal and the simpler affine rules. It checks all deletions on 2,785 affine-admitted necklaces at circumference 23, 39,197 at circumference 29, and all 75,025 short-arc masks rooted at the first mark at circumference 173. Reproduce the affine checks with `python3 investigation/seven_selector.py --affine --circles 23 29 --arc 173`. Use `python3 investigation/seven_selector.py --circles 23 29 --pure 67` for the universal rule on actual mask coordinates. Only Python's standard library and a C++17 compiler are needed.
