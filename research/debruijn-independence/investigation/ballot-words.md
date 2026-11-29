# An exactly solvable induced graph from the cyclic ballot decomposition

Give 1 height increment +1 and 0 increment −1. Let R contain the even-length words with every nonempty prefix strictly positive, together with those having every nonempty suffix strictly negative. The two families are disjoint. For n=2h≥4 the graph left after deleting R has exactly
\[
  2^n-\binom{n}{h}
\]
vertices. It is bipartite with a perfect matching. Its independence number under either loop convention is half this number. The construction also attains the necklace bound simultaneously on both middle layers of the length-(n+1) circles, and more generally on every circle with primitive imbalance one.

One consequence concerns a natural candidate for the full conjecture. Erase adjacent occurrences of 10 until none remain. The result is uniquely of the form \(0^a1^b\). Among all independent sets whose membership depends only on this pair, the exact maximum at every even n≥4 is
\[
       2^{n-1}-\tfrac12\binom n{n/2}
\]
in both loop conventions. The same formula holds if membership can instead depend on the whole word outside the strict ballot family, provided membership on each cancellation class is constant for those classes meeting R. The ballot deficit is of larger order than the deficit of the known Fourier constructions. Its merit here is the exact identification of which words a repair must use.

## The cut and the matching

An elementary stack pairs every zero with the last available preceding one. Its number of unmatched zeros is
\[
 a(x)=-\min_{0\le j\le |x|} H_j(x),
\]
where the initial height is zero. The final height is \(b(x)-a(x)\), so both counts are independent of the cancellation order. Choose x exactly when a(x) is odd. On a context u of odd length, a(u) and b(u) have opposite parities. If both are positive, prepending either letter changes the parity of a, and appending either letter preserves it. If a(u)=0, then b(u)>0 and neither outgoing word has odd a. If b(u)=0, then a(u) is odd and neither incoming word has odd a. This proves independence globally. Neither constant is chosen.

Every shift whose two endpoints have even a touches R. In the case a(u)=0 its incoming word must be 1u, a strictly positive prefix walk. In the case b(u)=0 its outgoing word must be u0, with every suffix strictly negative. Thus parity of a gives a proper bipartition outside R. The number of nonnegative walks of length n−1 is \(\binom{n-1}{h-1}\): for final height j≥0, reflecting through the first visit to −1 gives the usual difference of two neighboring binomial coefficients, and summing telescopes. Prepending 1 gives exactly the strict positive words. Reverse-complement gives the equal count on the negative side, so \(|R|=\binom nh\).

Partition the n-words by ordinary cyclic rotation. A circle of nonzero positive total has a canonical cyclic matching of all zeros with preceding ones. Erasing circular 10 pairs leaves only surplus ones. The erased pairs are canonical because distinct available 10 bonds are disjoint and deleting one cannot stop deletion of the other. Between consecutive unmatched ones is a balanced parentheses word with no negative prefix, using 1 for an opening parenthesis. The strictly positive rotations start precisely at those unmatched ones: starting at such a one stays positive; a matched opening returns to the initial height by its partner, and starting at a zero fails immediately. Successive marks are an odd distance apart because the intervening word has even length. Deleting these marks leaves paths of even length in vertices, each covered by alternate edges. This works over the primitive period, including one-letter periods. For a circle of negative total, reverse-complement gives the same matching. A circle of zero total contains no marked position and has even primitive period, so it also has a perfect matching. All these edges are de Bruijn shifts. No word in R has odd a, so the odd-a color attains the matching upper bound.

## Exact contribution on each odd circle

Color an odd-length context u by the parity of a(u). An even word x outside R goes from context color a(x) modulo two to its opposite. Indeed appending a bit preserves the parity of a except when a final zero follows a context with b=0, exactly the strictly negative suffix case. Removing the first bit changes the parity of a except when the initial one is followed by a context with a=0, exactly the strictly positive prefix case. The two exceptional families are disjoint, so precisely the words in R have equal endpoint colors.

Take an odd circle with primitive period d, with r more ones than zeros per primitive period. Its even windows have nonnegative total height. A window is strictly positive on all its prefixes precisely when the full rotation starting at the same site has that property: the one additional prefix has positive total. The circular matching above puts this condition at exactly r positions in the primitive period. Thus there are r equal-color arcs and the remaining arcs split equally between the two directions, contributing \((d-r)/2\) selections. Reverse-complement gives the same formula when zeros are in the majority and r denotes the absolute imbalance. In particular all circles of primitive imbalance one are sharp. The two middle layers have absolute total imbalance one and are therefore primitive.

## Why the cancellation class cannot do better

A signature class with a=0 and even b between 2 and n−2 contains two distinct adjacent words. Put \(u=1^{b-1}(10)^{(n-b)/2}\). Both 1u and u1 have signature (0,b), and cyclically moving their initial bit gives a shift. They differ because u has a zero. Reverse-complement handles (a,0) with a positive even number below n. A signature rule must therefore reject all the words in R except possibly the constants. In the loop-retained convention the perfect matching above now suffices.

If the zero constant is selected in the simple graph, the word \(0^{n-1}1\) is excluded by adjacency, and \(0^{n-2}10\) is excluded by its signature (n−2,0). These are the only two remaining vertices of the weight-one rotation circle after R is removed; its matching edge is lost. The one constant similarly costs an edge of the distinct weight-(n−1) circle. This absorbs either or both extra constants, giving the claimed upper bound.

Without any restriction on the rule, a set of size equal to the simple necklace bound has to select at least
\[
    \tfrac12\binom{n}{h}-\tfrac14 N_2(n+1)+1
\]
members of R. For order 32 this is 235,464,902 words (out of 601,080,390 in R). This is a condition on a full solution, not a disproof. [Finite checker](check_ballot_words.py)
