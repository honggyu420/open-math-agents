# Perfect alternation on almost every complemented-rotation orbit can cost too much

Let \(n=2h\) be even and \(\tau(w_0,\ldots,w_{n-1})=(w_1,\ldots,w_{n-1},-w_0)\) on signed words. A perfect orbit contains alternating selected and unselected words. There is an explicit cut perfect on at least
\[
2^n-4\binom n{h-1}
\]
words, a fraction tending to one. But **every** independent set perfect on these particular orbits falls short of the necklace bound by at least a constant times \(2^n/\sqrt n\) for large even orders. The best cut subject to their simultaneous perfection has deficit of exactly this order. In comparison, the [disk construction](forest-translated-disks.md) comes within order \(2^n/n^3\) of the bound. Thus even prescribing perfect alternation on a large compatible family of orbits can prevent near-optimality.

## The two bulk regions

Use the antiperiodic convention \(w_n=-w_0\). Define \(v_j=(-1)^j w_jw_{j+1}\) and \(Q(w)=\sum_{j=0}^{n-1}v_j\). Under \(\tau\), the vector \(v\) rotates to the left and changes sign. Its product is \((-1)^{h+1}\), and conversely every sign vector of that product has two lifts by successively recovering the letters from \(w_0\). Hence \(Q\equiv 2\pmod4\). The shell \(|Q|=2\) contains exactly \(4\binom n{h-1}\) words. The bulk consists of the remaining words with \(|Q|\ge6\).

Color the suffix context of \(w\) by the sign of \(\sum_{j=1}^{n-2}v_j\), breaking ties arbitrarily. This sum uses only that suffix. On the bulk it has the sign of \(Q\), which alternates under \(\tau\). Taking arcs from color zero to one gives an independent set perfect on the entire bulk. Every monochromatic arc belongs to the shell, so the cut loses at most half the shell size relative to \(2^{n-1}\).

## Every bulk-perfect cut has essentially forced bulk colors

Write \(g(w)\) for the color at the suffix of \(w\), and \(Lw\) for the word with its first sign flipped. Always \(g(w)=g(Lw)\). If a cut is perfect on the bulk, \(g(\tau w)=1-g(w)\) there. Consequently \(g\) agrees on every pair of bulk words differing in one position: rotate the differing position to the first, use suffix equality, and undo the same number of color changes on both words.

For \(n\ge12\), the positive bulk \(Q\ge6\) is connected by physical single-letter flips. Indeed flipping a letter flips two adjacent \(v\) coordinates. Move minuses by adjacent swaps and erase adjacent pairs until a fixed representative with zero or one minus is reached. These operations never increase the number of minuses and can always bring a lone minus to a prescribed site. They lift to physical letter flips. The two lifts of the final representative can be joined by flipping all physical letters in circular order. During this path at most two \(v\) coordinates differ from the representative, so the number of minuses is at most three, at most \(h-3\). Connectivity in the negative bulk follows by \(\tau\). Thus \(g\) is constant on each bulk region, with opposite values on the two regions.

## A forced density of monochromatic arcs

There are exactly \(2\binom{n-6}{h-3}\) words with \(Q=2\) and the following six prescribed entries:
\[
 v_{n-1}=v_0=+1,\quad v_1=v_2=-1,\quad v_3=v_4=+1 .
\]
The remaining entries have sum zero and each vector lifts twice. These words have distinct suffixes because \(Q(Lw)=-2\). Normalize the positive bulk color to one. The two words \(w,Lw\) share their initial suffix color. In two steps along the orbit of \(w\), the two prescribed minuses reach the positions \(n-1,0\). Flipping the first letter of \(\tau^2w\) then reaches \(Q=6\) and forces \(g(\tau^2w)=1\). In four steps along the orbit of \(Lw\), the prescribed pluses at positions 3 and 4 reach those positions. The sibling of \(\tau^4Lw\) has \(Q=-6\), forcing \(g(\tau^4Lw)=0\). Both paths have even length. Since their initial colors agree, at least one path contains a monochromatic transition.

Each transition belongs to the prescribed paths of at most four distinct initial suffixes: reverse the rotation by zero, one, two or three steps to recover the candidate starting word, whose suffix identifies the pair. The cut therefore has at least \(\frac12\binom{n-6}{h-3}\) monochromatic arcs. The context graph has equal in- and out-degrees, so exactly half of its bichromatic arcs are selected. Any loop-retained independent set perfect on the bulk extends to a cut preserving its selections and therefore satisfies
\[
 |S|\le 2^{n-1}-\tfrac14\binom{n-6}{h-3}.
\]
In the simple convention one may first remove the two constant words, both in the shell. This adds at most two to the bound. The necklace upper bound differs from \(2^{n-1}\) by only \(O(2^n/n)\). Together with the explicit cut above this proves the asserted order of the loss. The [integer check](check_quadratic_orbits.py) tests the physical connectivity, suffix constraints, multiplicity four and bulk alternation.

## Every near-optimum must break many bulk orbits

More quantitatively, suppose a sequence of independent sets has size \(2^{n-1}-o(2^n/\sqrt n)\). At least \(\Omega(2^n/n^{5/2})\) physical words with \(|Q|=6\) lie on imperfect orbits. This statement allows the orientations of all the remaining perfect orbits to vary.

To see this, first take a cut. On \(Q=6\) let \(H=2\binom n{h-3}\) be the number of physical words and let \(\epsilon\) be the fraction on imperfect orbits. Divide this slice according to the first letter \(w_0\), calling each half a gauge. Negating every letter equals \(\tau^n\), preserves \(Q\), exchanges gauges, and preserves the status of a whole orbit. Thus the two gauges have the same bad fraction. On two good words differing in a single physical bit, the suffix colors agree by rotating to sibling words as before.

In one fixed gauge the bond word is uniform on the slice of \(h-3\) minuses. Choose a uniform coordinate permutation independently of the initial word and write it as at most \(n(n-1)/2\) adjacent transpositions on the linear list \(v_0,\ldots,v_{n-1}\). The resulting word is uniform and independent of the starting word in that gauge. Each intermediate transposition, chosen independently of that starting word, preserves its uniform distribution. Swapping unlike neighboring entries flips just their common physical letter. Equal entries require no move. The nonwrapping swaps leave \(w_0\) fixed. Hence by the union bound the probability of different endpoint suffix colors is at most \(A\epsilon\), with \(A=1+n(n-1)/2\). If the minority color has mass \(p\le1/2\) this probability equals \(2p(1-p)\ge p\). Thus each gauge differs from its majority color on at most fraction \(A\epsilon\).

For every good word, \(g(-w)=g(\tau^n w)=g(w)\), since \(n\) is even. Negation pairs the two gauges with the same bonds. If their majorities differed, at least one member of each good pair would be a minority. The gauges therefore have the same majority whenever \(2A\epsilon+\epsilon<1\). On the negative slice the opposite color is forced except on a fraction at most \((A+1)\epsilon\), by transporting through \(\tau\).

Return to the \(2\binom{n-6}{h-3}\) marked starts in the six-entry test. Its positive and negative bulk anchors are obtained by fixed compositions of letter flips and rotations, hence each map from starts to anchors is injective. Discard at most \(2H(A+1)\epsilon\) starts with a wrong anchor. Since \(2\binom{n-6}{h-3}/H\to1/64\), an absolute constant \(c>0\) exists such that \(\epsilon<c/n^2\) leaves at least half the starts. The multiplicity-four argument forces \(\Omega(2^n/\sqrt n)\) monochromatic arcs, contrary to the assumed size. Thus \(\epsilon\ge c/n^2\) eventually, and \(H=\Theta(2^n/\sqrt n)\) proves the claim. For a general independent set remove its possible constants and extend to a cut. An orbit imperfect for the enlarged cut was already imperfect for the original set, since a perfect independent subset of an even rotation cycle fills its independence number there.

The middle-slice KKL theorem improves the lower bound to \(\Omega(2^n\log n/n^{5/2})\). In a fixed gauge, swapping any two specified bond coordinates uses at most \(2n\) deterministic, nonwrapping adjacent transpositions. Its probability of changing the color is at most \((2n+1)\epsilon\), by the same path argument. If the minority color has mass at least a sufficiently small fixed \(\eta>0\), the slice theorem gives some transposition with influence at least \(c_\eta\log n/n\), since \((h-3)/n\to1/2\). Thus for \(\epsilon<c'_\eta\log n/n^2\) both gauges instead have minority mass below \(\eta\). Negation again aligns the majorities. The discarded fraction of the two anchor slices is at most \(2\eta+\epsilon\), leaving a positive fraction of the marked starts when, for example, \(\eta=1/1000\). The same contradiction proves the stronger bound. [O'Donnell and Wimmer, Corollary 2.7 and Theorem 2.9](https://www.cs.cmu.edu/~odonnell/papers/kkl-kk.pdf)
