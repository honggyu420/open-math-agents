# Moving every order-32 deficit into the second and third neighborhoods

A necklace here is a binary circle of length 33, up to rotation. Call it a center if its nonempty circular descent mask has period 3 or 11. The distance of a necklace to the centers is the fewest binary sites one must toggle to obtain a center, allowing the usual rotation equivalence. The centers and the necklaces at distance one make up the [first-neighborhood problem](first-ring-extension.md).

**A local extension theorem.** Let $S$ be an independent set that attains every necklace bound except possibly at some centers. Suppose an independent assignment $P$ on the centers and their first neighbors attains every bound there. Put $A=P\setminus S$ and remove from $S$ all members that are shift-neighbors of $A$. Adjoin $A$ to the result. The new independent set contains $P$. All its deficient necklaces lie at distance two or three from a center.

Independence holds because $P$ was independent and all old neighbors of new selections were removed. The old members of $P$ therefore survive. Each word in $P$ occurs on a necklace at distance at most one. Its other binary completion differs by one site, so both its completion necklaces have distance at most two. Two shift-neighbors occur together on a completion circle as adjacent omissions. Thus every word removed from $S$ has one completion necklace at distance at most two and the other at distance at most three. Necklaces farther away retain all their original choices. The centers and their first neighbors are already sharp by inclusion of $P$. This argument is valid at arbitrary even order whenever its hypotheses hold.

## Forced changes outside the first neighborhood

Use the [verified order-32 descent bitmap](descent-quotient.md) for $S$ and the five marked-boundary choices of the [first-neighborhood construction](first-ring-extension.md). Work in the ascending orientation of the [straight-transfer theorem](universal-straight-transfer.md). Impose the stated repeated-mask memberships, every compulsory ordered-word membership in the first neighborhood, and the exclusions from neighboring a compulsory selection. From those prescribed literals alone, propagate every implication in the exact first-neighborhood 2-SAT instance. The resulting 2,497,200 true literals imply **975,186 changes** to the bitmap inside the first-neighborhood word domain, including 463,791 additions. Every consequence holds in any global sharp assignment obeying those repeated-mask choices in this orientation.

The 463,791 forced additions collectively have 901,189 distinct neighbors selected in $S$. Of these, 389,794 lie outside the entire first-neighborhood word domain. They too must be changed. Consequently any such global sharp assignment differs from $S$ in at least **1,364,980 distinct word memberships**. Even allowing every first-neighborhood phase to vary cannot give a repair confined to that neighborhood. This obstruction is conditional on these repeated-mask choices and this published seed.

## Explicit assignment and exact remaining deficit

After propagating the hard choices, process undecided first-neighborhood words in increasing binary order, first those selected in $S$, then the others. Prefer their old membership. Propagate a trial along every implication it entails and roll it back on contradiction, taking the opposite value in that case. The result directly passes every first-neighborhood shift, pin and sharp-necklace test. It selects 3,439,891 words in that domain.

Applying the local extension theorem adds 562,239 words and removes 1,015,117 words from the original 2,082,402,101-word seed. The resulting globally independent set has **2,081,949,223** words. Among all **260,301,176** necklaces, **259,445,535 are sharp**. There are **547,820** deficient necklaces at distance two and **307,821** at distance three.

| Selections missing on a deficient necklace | Number of necklaces |
| ---: | ---: |
| 1 | 794,224 |
| 2 | 60,223 |
| 3 | 1,182 |
| 4 | 12 |

Every window has two binary necklace completions. Counting each added or removed word once against each completion gives the exact change on each touched necklace. On a circle of binary period $d$ whose descent pattern has period $t$, the original deficit is $(d/t-1)/2$ for any nonempty repeated mask. Every other original necklace is already sharp. The total new shortfall is **459,132** words, or 918,264 necklace incidences. The published descent seed, whose deficits instead occur at repeated masks, still gives the larger numerical lower bound. The [separate block-frame theorem](frontier-frames.md) explains how alternate phases can be synchronized on a large part of the primitive region.

## Reproduction

First run the integer verifier for the original seed as described in [the descent proof](descent-quotient.md). Then, from the research companion root:

~~~sh
gzip -dc certificates/descent-32.bits.gz > /tmp/descent-32.bits
c++ -O3 -std=c++20 investigation/first_ring_2sat.cpp -o /tmp/first-ring
python3 investigation/check_repeated_first_ring.py 33 --native /tmp/first-ring \
  --ordered --prefer-descent /tmp/descent-32.bits --write-selected /tmp/frontier-patch.u32 \
  --variant 00000010001:1:0:0 --variant 00000100101:1:0:0 \
  --variant 00001001001:1:0:0 --variant 00010010101:1:0:0 \
  --variant 00010100101:1:0:0
c++ -O3 -std=c++20 investigation/check_frontier_patch.cpp -o /tmp/frontier-patch
/tmp/frontier-patch /tmp/descent-32.bits /tmp/frontier-patch.u32
~~~

The selected first-neighborhood export has SHA-256 **a993ffedc9151de291af1e4cfae7ea8a69547665b8affefa50bf2948aea9b504**. The [propagation routine](frontier_preference.hpp) counts necessary changes before making any free choice. The [patch verifier](check_frontier_patch.cpp) verifies that all additions are mutually independent, removes all their old selected neighbors, checks every compulsory ordered word, and calculates the complete deficit histogram. It tests all one- and two-site flips on each remaining deficient necklace. The distance-three conclusion follows from the local extension theorem.

## A radius-four obstruction without fixing the center choices

Take the 11-bit blocks $a=01010101011$ and $b=01010101001$. The necklaces of $aab$ and $abb$ both have length 33 and have a descent mask of period 11. Each misses one selection in the descent seed. Let $B$ consist of the 65,624 necklaces obtainable from either target by at most four binary site flips, modulo rotation.

There is no membership assignment that does all three of the following:

1. Leaves every word having a completion necklace outside $B$ at its seed value.
2. Makes even one of the two target necklaces sharp.
3. Keeps every originally sharp necklace sharp.

For each choice of target, this conclusion leaves the other target and all other originally deficient necklaces within $B$ unconstrained. Neither target phase is prescribed. The radius is measured from these **two binary necklaces**, independently of the earlier distances to the set of all centers.

A direct [phase-elimination verifier](check_frontier_radius.cpp) initially lists all $d$ maximum independent patterns on each required necklace of primitive period $d$. It removes any pattern contradicting a fixed word. Whenever all surviving patterns agree on a word, it propagates that membership to the word's other necklace. An originally deficient necklace, other than the single target under test, adds no constraints. Requiring $aab$ to be sharp empties the candidate list for the necklace represented by the decimal integer 1,432,005,461. Requiring $abb$ instead empties the list at 1,430,956,885. Thus the necessary local conditions are already inconsistent. Reproduce the check with:

~~~sh
c++ -std=c++20 -O3 investigation/check_frontier_radius.cpp -o /tmp/frontier-radius
/tmp/frontier-radius /tmp/descent-32.bits aab
/tmp/frontier-radius /tmp/descent-32.bits abb
~~~
