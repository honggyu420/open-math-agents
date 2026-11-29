# Pairing every run of unmatched majority symbols

Let $n\ge6$ be even and $m=n+1$. In a positive-total binary $m$-circle, cancel every matched opening 1 and closing 0 by circular parenthesis matching. Group the surviving ones into maximal runs **consecutive in the original, uncompressed circle**. For a negative-total circle apply the same definition after reverse complementation. In one primitive period write $d$ for the length, $r$ for the number of unmatched majority letters, and $o$ for the number of runs of odd length. Every nonconstant circle has some matched letters, so its runs are delimited. Both $r$ and $o$ are odd.

**Theorem.** A single independent set in the full even-order graph selects exactly $(d-o)/2$ windows from every nonconstant odd necklace. It excludes the constants. Thus it attains the necklace bound simultaneously on every necklace with only one odd run of unmatched majority letters, at every imbalance. The ordinary ballot set selects $(d-r)/2$. The gain on an individual circle is the sum of the integer parts of half its run lengths. The construction works with either loop convention; the simple-graph constants are not attained. Multiple odd runs are an outstanding obstruction for this rule.

## The context rule

Start with the [ballot context colors](ballot-words.md). A positive candidate $u$ is a strictly positive prefix walk of length $n-1$ and final height $s$. Its canonical factorization into unmatched ones and Dyck words is
$$
 u=1D_1\,1D_2\cdots1D_s.
$$
Here $s$ is odd. Disregard the all-ones context. Let $t$ be the first index with $D_t$ nonempty.

* If $t<s$, flip the context color exactly when $t$ is odd.
* If $t=s$, write $u=1^sD$. Repeatedly unwrap $D=1E0$ when $D$ is a single primitive Dyck excursion and $E$ is nonempty. Stop at $10$ or at a concatenation of two or more nonempty excursions. Flip exactly when the number of unwrappings is even. Denote this bit by $f(D)$.

Also flip the reverse complements of all chosen positive contexts. Use the resulting directed cut. A Dyck word and its reverse complement have the same number of unwrappings.

## Why these local changes are compatible

A shift between positive candidates of heights at least one departs with 1. When $D_1$ is nonempty its succeeding Dyck block returns the shifted context to its origin, preventing strict positivity. Otherwise dropping the first 1 removes the first empty block. Appending 1 adds a new unmatched symbol. Appending 0, whenever a positive context results, absorbs the final unmatched one and its block into the preceding Dyck block. If the first nonempty block occurs before the last unmatched one, its index drops by one under either continuation; it still occurs before the last unmatched one except when appending 0 makes that block the final block.

In this last exception, the original first nonempty block had index $s-1$ or $s-2$. More explicitly, for $s\ge3$ appending zero after the first symbol is removed gives
$$
 1D_2\cdots 1D_{s-2}\,1\big(D_{s-1}\,1D_s0\big).
$$
If $t=s-2$, its new index $s-3$ remains before the last. If $t=s-1$, the original index is even, so the source is unflipped. For $t=s$ the positive source and this successor are $1^sD$ and $1^{s-2}(1D0)$. Their wrapping bits are opposite. Appending 1 to a pure source gives first nonempty index $s-1$, which is even. Thus no two flipped positive contexts are adjacent. The same holds for the negative contexts. The all-ones and all-zeros contexts are never flipped.

The only positive/negative adjacency between flipped contexts is the paired move $p=1D\longrightarrow D0=q$ at heights $1,-1$. These two flips always occur together, because the wrap bit is invariant under reverse complementation. The other direction would need a negative candidate beginning in 0 and a positive candidate ending in 1; the height-one candidates here have a nonempty Dyck block and neither condition holds.

At any flipped positive $u$ with $s\ge3$, the old monochromatic incidences are exactly $1u,u0,u1$. Thus a circle gains one selection at this occurrence precisely on a completion $1ub$, and every other occurrence preserves its count. For a paired move the old monochromatic incidences are $1p,p1$ and $0q,q0$. The common arc $p0=1q$ was bichromatic. Individually flipping $p$ and $q$ might lose one selection on $0p0$ and $1q1$, respectively. These are exactly the two completions of the common arc, which stays bichromatic when both endpoints are flipped, restoring both losses. The only net gains are one on $1p1$ and one on $0q0$. The same accounting applies per occurrence in a primitive period. [Paired-move proof](forest-three-surplus.md)

## Reading off the repairs

Consider a positive circle of full height $R$. A gain from a positive free context with $s\ge3$ uses two consecutive unmatched ones at its start, since the incoming and outgoing arcs there are strictly positive. The negative moves cannot gain there. A height-one paired gain is $111D$ cyclically and has positive total three. Thus all positive gains occur within a run of consecutive unmatched ones. For $R=1$ there are none.

First suppose the full circular forest has at least two nonempty Dyck blocks. In a run of $q$ unmatched ones number its letters $1,\ldots,q$. At a position $l\ge2$, write the full circle as $1ub$ so that $u$ starts at that position. For $l=2$, the hidden bit $b$ preceding the run is zero, so $s=R$. For $l\ge3$ it is one and $s=R-2$. In both cases the first nonempty Dyck block in $u$ occurs after its $q-l+1$ initial unmatched ones: this entire block remains in $u$, as there is another nonempty block before the run. When $b=0$, cutting the closing zero only changes the last block before the run. When $b=1$ both hidden bits are unmatched and removing them leaves all the intervening blocks unchanged. The index is strictly below $s$: for $l=2$ this follows from $q<R$, and for $l\ge3$ from $q-l+1<R-2$. In particular $s\ge3$. Precisely the odd values among $q-l+1$, $2\le l\le q$, yield gains. This gives $\lfloor q/2\rfloor$ per run, including in each true primitive period when there are repeats.

It remains to check a single run in the full word. This is the primitive circle $1^R D$, with $D$ nonempty and $R$ odd. For $R\ge3$, positions $l\ge4$ yield $\lfloor R/2\rfloor-1$ gains by the ordinary odd-index rule, because both hidden bits are unmatched and the index is below $R-2$. Position $l=3$ is the pure context $1^{R-2}D$, giving the bit $f(D)$, including the paired case $R=3$. At $l=2$ the first unmatched one and the final closing zero are hidden. If $D$ is a concatenation of two or more excursions its final excursion loses its closing symbol, but an earlier one survives. The first nonempty block occurs after $R-1$ initial ones, an even index, so there is no gain. If $D=10$, the context is all ones and there is no gain. In both cases $f(D)=1$. If $D=1E0$ with $E$ nonempty, position two is the pure context $1^R E$, so its bit is $f(E)=1-f(D)$. Thus positions two and three supply exactly one further gain. Reverse complementation proves the negative case, and summing over runs proves the theorem.

For example, at primitive imbalance three the condition is exactly the presence of an adjacent unmatched pair. The [Catalan enumeration](forest-three-surplus.md) gives $C_h-C_{h-1}$ newly sharp primitive full-length circles per sign, where $n=2h$. Higher imbalances can have many nonempty gaps and still be sharp if only one run has odd length. The [exhaustive checker](forest-cluster-check.py) verifies the formula on every necklace.

## Exact optimality under boundary recoloring

Even if **every** strictly positive context and **every** context with all nonempty suffixes strictly negative can be recolored arbitrarily and independently, while all other ballot context colors are held fixed, the same $(d-o)/2$ is an upper bound on each necklace. The displayed construction therefore maximizes every necklace separately over this entire class.

For positive full surplus $R\ge3$, each visible context has positive total since it omits two symbols. No strictly negative-suffix context occurs. A strictly positive context can begin only at an unmatched one. Indeed a matched opening returns to its starting level within its Dyck block, whose length is at most $m-R\le m-3$; this return is visible inside the $m-2$-letter context. A zero cannot begin a strictly positive walk. Thus the only possible color changes occur among the marked positions. In a run of $q$ marks the ordinary coloring has exactly $q$ equal edges from those marks to their successors. The edge entering the first mark is bichromatic. The $q+1$ edges from the fixed preceding position to the fixed following one therefore have a number of equal pairs congruent to $q$ modulo two under any allowed changes. The intervals for distinct runs are edge-disjoint because a nonempty Dyck block separates them. This forces at least one equal pair for every odd run. When the primitive imbalance is one the ballot score already attains the odd-cycle bound. Reverse complementation completes the upper bound.

Consequently a fully sharp cut has to change at least $(1/4+o(1))C_h$ context colors **outside both of these boundary classes** relative to the ordinary ballot coloring, using just the two total-imbalance-three layers. Each sign has $(1/4+o(1))C_h$ primitive circles with three odd runs, by the enumeration below. Each such circle needs an interior change. A context belongs to at most two completed circles of a given total height, since only the order of two hidden bits of prescribed sum can vary. Their possible sums are $-2,0,2$, so the positive-three and negative-three demands use disjoint contexts. These failing circles have at least three nonempty Dyck blocks and avoid the constant states, so splitting the constants for the simple convention does not remove the demand.

## Size of the full cut

At $n=2h$ the construction has exactly
$$
 2^{2h-1}-\frac12\left(1+\sum_{j=0}^{h-1}\binom{2j}{j}\right)
$$
words. Its deficit from half of all words is asymptotic to $\binom{2h}{h}/6$, a third of the ordinary ballot deficit.

Indeed each nonconstant positive circle counts once per odd run in its primitive period when read from the first unmatched one of a distinguished odd run. The resulting linear words are precisely ordered nonempty lists of runs, with the first run odd. A run of $q$ consecutive unmatched ones ends in one nonempty Dyck block, so its length generating function is $x^q(C(x^2)-1)$, where $C(z)=1+zC(z)^2$. The generating series for the distinguished words is therefore
$$
 G(x)=\frac{x(C(x^2)-1)}{1-x^2}
       \frac{1}{1-x(C(x^2)-1)/(1-x)}
     =\frac{x(C(x^2)-1)}{(1+x)(1-xC(x^2))}.
$$
Repeated block lists cause no overcount: identical marked rotations yield a single linear word, precisely as when counting the marks in one primitive period. Writing $C=C(x^2)$ and averaging $G(x)$ with $-G(-x)$ gives
$$
 \frac{G(x)-G(-x)}2
 = \frac{x(C-1)(1-x^2 C)}{(1-x^2)(1-x^2 C^2)}
 = \frac{x^3}{(1-x^2)\sqrt{1-4x^2}}.
$$
Here $1-x^2C=1/C$, $x^2C^2=C-1$, and $2-C=C\sqrt{1-4x^2}$. Add the identical negative-circle count and the two constant defects. Every selected word is counted in each of its two completions, so subtracting a quarter of the total number of monochromatic arcs from $2^{n-1}$ gives the claimed size. Finally $\sum_{j<h}\binom{2j}j/\binom{2h}h\to\sum_{k\ge1}4^{-k}=1/3$ by the ratio of successive central binomial coefficients (uniformly dominated by the geometric bound $2^{-k}$).

## How many necklaces are sharp

A full circular list containing exactly one odd run must be primitive; start it at that unique odd run. All subsequent runs are even. If $y$ marks total surplus and $C=C(x^2)$ as above, these positive primitive sharp necklaces have generating series
$$
 \frac{xy(C-1)}{1-x^2 y^2}
 \frac1{1-(C-1)x^2y^2/(1-x^2y^2)}
  =\frac{xy(C-1)}{1-x^2y^2 C}.
$$
At $y=1$ this is $x(C^2-C)$, giving $C_{h+1}-C_h$ positive primitive sharp necklaces at length $m=2h+1$. To count sharp necklaces including repeats, sum the primitive count over the divisors of $m$, double for the negative sign, and add two constants.

At a specified positive odd surplus $r=2k+1$, put $H=(m-r)/2$. The number of sharp primitive circles of this length and surplus is
$$
 [z^H]\big(C(z)-1\big)C(z)^k.
$$
At each fixed $r$ their fraction among all primitive circles of the same surplus tends to $(k+2)/2^{k+1}$. Indeed, a positive forest of $r$ Dyck blocks with marked first unmatched one has enumerator $C(z)^r$. Dividing by $r$ counts primitive circles exactly up to the contribution of repetitions, which is exponentially smaller at fixed $r$ (a proper period of odd $m$ is at most $m/3$). For fixed $a\ge1$, $[z^H]C(z)^a=a\binom{2H+a}{H}/(2H+a)\sim a2^{a-1}C_H$, by Lagrange inversion or the ballot count. Substitution in the numerator and denominator gives the fraction. The two signs give the same result.
