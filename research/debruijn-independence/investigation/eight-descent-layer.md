# The eight-descent layer and a finite obstruction to the old five-mark choices

The [universal eight-descent theorem](universal-eight.md) now gives the same formula for every odd circumference coprime to 105. The constructions below retain the stronger unlimited five-block property in the stated finite range and identify which earlier choices must change to reach all orders.

Write \(n=2h\) and \(m=n+1\). On the induced binary de Bruijn graph of words with at most eight descents, the exact independence number is
\[
\delta+\frac{h\sum_{j=1}^8\binom m{2j}+9\binom m{18}}m,
\quad \delta=1 \text{ for the simple graph and }0\text{ with loops.}
\]
This holds for **every odd circumference \(23\le m\le101\) coprime to 105**. These circumferences are all prime in this range. The vertex count is \(\sum_{j=0}^8\binom m{2j+1}\). The construction covers every mask with at most five odd gaps at the same time, without a bound on its mark count. For order 100 the induced graph has 8,301,842,925,275,026,026 vertices. Its simple maximum is **4,142,744,690,101,187,151** and the looped maximum is one smaller. This result concerns the eight-descent induced graph.

For an unbounded-order eight theorem, the prior [universal five-mark choices](prime-selector-five-table.md) pose a fundamental obstruction. At prime \(m=149\), only nine coordinate positions suffice to rule out *every* descent-selector extension that preserves those choices. The contradiction does not assume rotation invariance, a geometric grid, an affine rule, or a particular choice on six- and seven-mark masks. It persists for all sufficiently large odd \(m\) coprime to 15. A local repair changes a single five-mark choice. This describes an obstruction within the descent-selector framework; it does not bound other full-graph independent sets.

## A nine-position obstruction

On the circle of length 149 consider
\[
\begin{aligned}
D&=(0,4,57,64,67,98,103,116),\\
W&=(0,59,64,67,98,103,116),\\
Q&=(0,64,67,98,103,116).
\end{aligned}
\]
Fix only the original leaders of five-mark subsets of \(D\) and \(W\). For a larger set \(S\), suppose we have a list \(B_j\) of potential leaders on \(S\setminus\{j\}\) for each \(j\in S\). Retain \(a\in S\) if every \(j\ne a\) has at least one \(b\in B_j\) whose clockwise-distance parity from \(j\) matches that of \(a\). This is a necessary condition even if other uses of a shared child would select different leaders.

On \(Q\) only 0 and 64 are possible. On deleting the successive marks of \(W\), the six-mark domains in order are \(\{59,116\},\{0,64\},\{103\},\{103\},\{67,103\},\{116\},\{59\}\). The only potential leaders of \(W\) are 67 and 103. Both force \(Q\) to choose 0 on deleting 59. Indeed their distances from 59 are even, as is the return distance to 0, while the distance to 64 is odd.

With \(Q\) fixed to 0, independently allow every remaining six-mark choice consistent with its five-mark deletions. On the eight deletions of \(D\) this leaves the domains
\[
\{98,116\},\quad \{0\},\quad \{0,4\},\quad
\{57,67\},\quad\{57\},\quad\{57,67\},\quad\{98,116\},\quad\{98\}.
\]
No \(a\in D\) passes the parity test. If \(Q\) were instead 64, the seven-circle \(W\) would have no possible leader. Thus even these relaxed domains cannot meet the two obligations simultaneously. The [short arithmetic checker](check_eight_obstruction.py) recomputes all domains using actual integer coordinates and the old five-mark rule.

For the persistence claim, normalize the original nine positions by 149. The older five-mark rule depends on the 15-grid chamber and the designated gap parities. The configuration is interior to the chamber arrangement, since 149 is coprime to 15. Approximate each normalized point times \(m\) by the nearest integer of its original parity, holding 0 fixed. For all sufficiently large odd \(m\) coprime to 15, the normalized orders, the fractional comparisons for every involved subset, and the clockwise parity comparisons agree. The same finite proof applies. In fact the witness has \(\Omega(m^9)\) labeled embeddings if rotations are included. Each must change the old leader on at least one of its five-mark subsets. A fixed labeled five-set has only \(O(m^4)\) possible completions by the four remaining sites, including the bounded number of role assignments. Hence a selector extending through eight needs to change \(\Omega(m^5)\) of the old labeled five-mark choices. This is a positive fraction of the five-mark layer.

There is one local five-mark repair which preserves all four-mark choices and all other five-mark choices in this witness. In the set \((0,4,57,103,116)\), move the selected mark from 57 to 103. Its three blocks are \((57,103),(116),(0,4)\). Both positions pass all four-mark deletion tests. The checker tests each possible single five-mark edit with relaxed higher domains and finds this is the only location that can suffice. It then verifies an explicit assignment to all 44 six-, seven-, and eight-mark subsets of the two upper circles, including shared subsets. This certificate addresses these two circles only.

## A uniform contextual repair through seven marks

The single local five-mark change above can in fact be realized at every scale while retaining a selector on **every** mask through seven total marks. Adjust the old three-block rule as follows. Keep its winning block and right endpoint \(r\), and write \(b,c\) for the right ends of the following blocks. When testing an earlier candidate \(x\), veto it if any nonterminal \(y\) in the block ending at \(c\) makes the rooted five geometrical points \((x,r,b,y,c)\) belong to either chamber \((9,4,9,5)\) or \((4,9,5,8)\). Explicitly, root at \(x\), scale the circle to circumference 15, and read the four nonzero integer parts in order of increasing fractional part. Continue scanning after a veto. At \(m=149\), among all five-mark subsets of \(D,W\), only \((0,4,57,103,116)\) changes. A simpler contextual cutoff \(x>r-m/4\) whenever the block ending at \(c\) is nonsingleton gives the same local change but already makes a six-mask inadmissible at \(m=23\).

The veto leaves the one-block rule untouched and the three-block rule valid with arbitrarily many marks. Internal deletion of a nonwinner from the winning block leaves the other candidates' tests unchanged. On deleting an internal point from a losing block, eligibility may change but all choices inside the winning block have the same parity side from the external observer. Shrinking a losing block's endpoint cannot make it overtake the winning block. On deletion of the winning endpoint, the original geometric guard preventing a losing third block from overtaking the first two still holds for every earlier mark that was actually selected. Deletion of an external singleton uses the old one-block argument. Four-mark choices stay fixed since a veto needs both the winning block and a losing block to be nonsingletons. Pure five winners therefore stay fixed as well.

Keep old choices on six-mark/five-block shapes whenever still permitted. On the others choose the unique remaining admissible mark. To show that this is always possible, root the veto geometry at \(x\). The first veto has representative \((0,22,29,46,48)\) at circumference 75. Its even gaps are \(0\to22\) and \(46\to48\). The second representative is \((0,21,28,44,47)\), with even gaps \(0\to21\) and \(44\to47\) in their designated roles (parities are supplied separately from these geometric surrogates). To become a six-mark/five-block shape a new point must split either designated even gap into two odd ones. Since the five fractional parts are distinct, between consecutive 15-grid walls a new point has a single chamber relative to the old five. This gives 48 insertion cases over the two vetoes. In 43 the only permitted leader changes from index 2 to index 4, counting from the counterclockwise endpoint of the unique even gap. The other domains stay fixed. Such a change preserves the clockwise parity of the forecast from any odd insertion in that gap. Consequently **every pure-seven deletion forecast is unchanged**, and every earlier pure-seven winner remains valid.

For seven-mark masks with five odd gaps, test the seven-point single-gap condition against the revised six choices. A potentially changed mask must contain the original veto five-site geometry, either from a five-block six-mark deletion as above or from a direct veto in a three-block six-mark deletion. Outside this family the original seven-point leader remains permitted. Enumerate its chambers by successively adding two sites to the rooted five geometry, recording binary parity for each new mark. There are 8,849 distinct decorated chambers with five odd gaps. All pass even if each six-mark/five-block deletion independently uses either member of its full permitted domain. Three-block and one-block six-mark children use their prescribed winner. Thus the specialized edit admits the entire seven-total-mark graph at every odd \(m\) coprime to 105.

One choice of equivariant tie rule is to take the clockwise endpoint of the ambiguous seven-mark even gap when its length exceeds \(m/6\), and the other endpoint otherwise. Under this rule the \(m=149\) witness \(D\) admits both \(0\) and \(4\). It also admits both even-gap endpoints on the displayed \(m=83\) and \(89\) analogues rooted at \((0,2)\). The different eight-mark obstruction at \(m=101\) in [the original seven theorem](seven-point-switches.md#the-obstruction-at-eight-marks) still has no leader under this explicit rule. The [contextual verifier](check_contextual_seven.py) exhausts the 48 and 8,849 chamber checks independently of those concrete examples. This construction preserves the full three-block family and the seven-total-mark layer. Extension to arbitrary five-block sizes under the revised rule has not been shown.

## Why eight marks reduce to a one-dimensional insertion sequence

Assume the established [seven-mark construction](seven-point-switches.md) and a five-block selector obtained by scanning the accepted earlier marks of the winning block. Any newly required eight-mark shape has one even gap and seven odd gaps. Write it as \(D=(p,q,a,b,c,d,e,f)\) clockwise with \(p\to q\) even. On removing \(p\) the pure seven set is \(T(q)=(q,a,b,c,d,e,f)\); replacing \(q\) by \(p\) gives \(T(p)\). Fix \(R=(a,b,c,d,e,f)\).

For any admissible insertion \(z\) in the gap \(f\to a\), define its type as follows.

* \(k(z)\) is the winning index on \(T(z)=(z,a,b,c,d,e,f)\), starting at zero.
* \(M(z)\) is 1 if the six-mark mask \((z,b,c,d,e,f)\) moves to \(z\) and 0 otherwise.
* When \(k(z)=2\), let \(H(z)\) be the clockwise parity forecast from \(b\) on deleting \(b\) from \(T(z)\).

For two insertions \(p<q\) in the unwrapped gap, define \(E_q=[k(p)=0]\) and \(E_a=M(p)(1-M(q))\). The following conditions are necessary and sufficient for the eight-point circle to admit a leader.

| Type of the later insertion \(q\) | Condition |
|---|---|
| \(k(q)=0,1,3,5\) | Always |
| \(k(q)=4,6\), or \(k(q)=2\) and \(H(q)=0\) | \(E_q=E_a=0\) |
| \(k(q)=2\) and \(H(q)=1\) | \(E_q=0\) or \(E_a=1\) |

To see this, start with the forecasts of the pure seven \(T(q)\). When an external singleton is removed, the five right ends are unaffected by the extra internal mark \(p\). If the winning block lies outside the merged block, any choice within it has the same clockwise parity from the observer. If the merged block wins, its chosen mark is in the prefix if and only if at least one prefix mark is accepted. Only deletion of \(a\) adds a mark to the prefix, and this can only change a suffix forecast 1 to a prefix forecast 0, exactly when \(E_a=1\).

If \(q\) itself won \(T(q)\), it passes all eight tests: its pure-seven forecast at \(a\) was already zero. For a different old leader of clockwise index \(k\), compare the seven sets \(T(p),T(q)\) after deleting their respective inserted points. Both leave \(R\), whose leader has the same distance parity from \(p\) and \(q\). Hence the forecast at \(q\) agrees with the old leader except if \(T(p)\) selects \(p\) and the old leader had nonzero even index. The exceptional value then changes from zero to one. The forecast at \(p\) already matches the old leader.

For an old leader \(a\) (index 1) the observer \(a\) is exempt. For old leader \(c\) or \(e\) (index 3 or 5) the pure forecast at \(a\) was already zero. This proves the always-admissible row. For a positive even winning index use the [single exceptional gap criterion](prime-selector-layers.md#a-single-exceptional-gap). Xor each clockwise forecast with the unwrapped parity of the observer, taking \(p,q\) to be even. In the old sequence the values are zero up to the winner, unspecified at the winner, and one afterwards. In the eight sequence the entries at \(p,q,a\) become precisely \(0,E_q,E_a\); other entries remain the old ones. A valid sequence has exactly one change including its twisted closing gap. With zero anchored at \(p\) this says the displayed sequence is nondecreasing. A rise at the even gap \(p\to q\) has the permitted orientation. If the winner is \(d\) or \(f\), the still-zero entry at \(b\) requires both defects to vanish. If it is \(b\), its own entry is \(H(q)\), giving the last two rows. The [direct comparison](check_eight_criterion.py) tests the criterion against all eight deletion parities.

Consequently simultaneous coverage of eight requires forbidding specified ordered pairs of types in the insertion sequence for each \(R\). With the affine-score representation for seven, only two possible score crossings occur as \(z\) traverses this gap, since the six original affine scores are fixed and only \(z\)'s score changes.

## The exact asymptotic density of the original rule at eight

At every odd \(m\) coprime to 105, retain the [original seven rule](seven-point-switches.md) and admit each eight-mark/seven-odd-gap shape that passes the insertion test. Its choices on different admitted eight necklaces are independent once their lower layers are fixed. As \(m\to\infty\) through these circumferences, the fraction of **this one-even-gap eight-mark family** admitted by the single rule tends to
\[
\frac{140709451841833}{140710042265625}
=\frac{20101350263119}{20101434609375}
=0.9999958039683416\ldots .
\]
All eight shapes with fewer odd gaps already belong to the preexisting five-block family. The count concerns equally weighted descent-mask necklaces. It is neither a fraction of de Bruijn vertices nor a full eight-mark theorem.

Root at \(a\) and normalize the circumference to 15. The six anchor marks \(R=(a,b,c,d,e,f)\) have \(15^5\) coarse chambers. In each chamber the possible insertion intervals for \(z\), bounded by 15-grid walls relative to these six marks, come in a fixed order. Conditional on the top and second affine scores among the fixed six, the inserted mark \(z\) crosses only those two scores. Its seven-point top-pair ranking, hence its type, is constant within each insertion interval cut by those two thresholds. The [counter](check_eight_density.cpp) initially allows every top pair and every threshold placement consistent with the individual strict-comparison bounds on the ordered fractional parts. It discards an anchor only when no forbidden pair occurs under this overestimate. Only 250 of the 759,375 anchor chambers survive. Exact refinement confirms that every one of the 250 permits at least one failure.

Refine each surviving anchor's five ordered fractional parts on a grid of seven. There are \(7^5\) equal-volume possibilities. In coordinates of circumference 630, a representative then has a distinct residue modulo six for each of its six points. The original insertion walls and both affine thresholds are integers in this representation: an affine crossing for anchor index \(i=0,\ldots,5\) is at \(R_i+90(6-i)\). Open unit intervals classify single insertions relative to the complete 105 grid. For a forbidden earlier/later pair of disjoint type intervals, let \(P,Q\) count the unit intervals they contain, and \(P_s,Q_s\) the counts whose left ends have residue \(s\bmod6\). Their contribution is
\[
PQ+\sum_{s=0}^{5}P_sQ_s.
\]
There is one joint cell for each unit-interval pair with distinct residues. Equal residues allow both relative orders of the two new fractional parts. No pair in the same type interval can be forbidden, by the insertion criterion. Counting earlier insertions by their two Boolean properties \([k(p)=0],M(p)\) accumulates these products without listing all eight cells.

The rejected total is 590,423,792 of \(105^7=140,710,042,265,625\) equal-volume eight-point chambers. Actual admissible geometric coordinates lie off the 105-grid walls by coprimality. The eight gaps rooted at their unique even gap are \(2+2t_0,3+2t_1,\ldots,3+2t_7\). Uniformly choosing a necklace gives a uniform weak composition of \((m-23)/2\). Its normalized gap vector becomes equidistributed in the simplex; cyclic re-rooting at \(a\) permutes its gap coordinates and preserves volume. The exact chamber fraction is therefore the stated limiting density.

Run `python3 investigation/check_eight_density.py` to reconstruct both public tables, execute the count, and independently check four nontrivial fixed-anchor fibers. The [second check](check_eight_density.py) inserts \(p\), re-normalizes all seven fractional ranks, inserts \(q\), realizes every resulting joint chamber at actual odd circumference 1,000,003, and tests **all eight physical deletions** against the original selector. It does not use the insertion criterion or the interval-product formula.

## A second table leaves six exceptional anchor chambers

An alternative [40,525-byte six-point endpoint table](eight-density-switches.bin.gz) uses the same five-mark rule, eligibility test and two-bit encoding as the original universal seven certificate. Of its 759,375 six-point chambers, 592,099 always retain the original leader, 92,386 always move, 71,787 follow the affine bit and 3,103 reverse it. The seven verifier checks that every move is legal and that **all** \(105^6\) pure-seven cells still pass. The five-block lifting argument consequently retains all masks on the original unlimited five-block family.

For this table the eight-mark rule covers a limiting fraction
\[
\frac{140710015088706}{140710042265625}
=\frac{56953114}{56953125}
=0.9999998068587106\ldots
\]
of the eight-mark necklaces with one even gap. In other words the failed fraction is exactly \(11/56,953,125\). The conservative screen retains 242 coarse six-anchor chambers, and only **six** actually generate forbidden insertion pairs. Their total excluded volume is 27,176,919 fine cells. This volume equals 33 whole 15-grid eight chambers, irrespective of whether an individual chamber passes uniformly.

Run `python3 investigation/check_eight_density.py --improved` for both tables. In addition to the complete seven proof and eight count on the new table, the independent integer checker visits all eight completions in four sample fibers and obtains discrepancy counts \(47/100950,92/100465,47/100465,47/100465\), matching the weighted count fiber by fiber. The SHA-256 of the compressed table is `e0ce38b6641163e37a3acb66dbd67914db914bd2a3ca68ec261c8655ddb9f3c8`. The distinct contextual change discussed above affects the lower five-mark rule and is not used for this density calculation.

## Finite construction through circumference 101

Begin with the [universal seven table](seven-point-switches.md). A newly exposed eight-mark necklace has uniquely determined even gap, so rooting at its counterclockwise endpoint lists it once. Its gaps are \(2+2t_0,3+2t_1,\ldots,3+2t_7\), with \(\sum t_i=(m-23)/2\). This gives \(\binom{(m-9)/2}{7}\) cases when \(m\ge23\). Test all eight possible leaders against every upper deletion, using the actual seven-mark selector throughout.

The old table covers every eight necklace for \(m=23,29,31,37,41,43,47,53,59,61,67,71,73,79,97\), including all 38,320,568 at circumference 97. At 83 and 89 it misses two each. At 101 it misses 44 of 53,524,680. For each missing circle \(D=(p,q,a,b,c,d,e,f)\) in those three cases, flip the earlier-endpoint permission on the distinct six-mark rotation class \((p,b,c,d,e,f)\). All 48 flips over the three circumferences are eligible by the five-point lower substitution test. Apply all flips for a given circumference simultaneously.

The checker revisits every pure seven circle and every seven-odd-gap eight circle containing a changed six-point shape, enumerating all possible one- and two-point supersets. No other seven- or eight-point decision can be affected: every six-mark consultation is a subset of the caller's marks. This independent recheck finds a leader on every such circle. The [five-block lifting lemma](seven-point-switches.md#free-six-point-switches-preserve-the-full-five-block-family) keeps the rest of the domain valid. The [bounded-descent count](descent-layers.md#counting-the-circles) gives the stated vertex count and independence number, since every nonconstant circle with at most nine descents is primitive at these circumferences.

Run `python3 investigation/check_eight_concrete.py 83 89 97 101` to rebuild both lower tables and audit the larger cases. The [C++ checker](check_eight_concrete.cpp) uses the direct deletion equations independently of the insertion criterion.
