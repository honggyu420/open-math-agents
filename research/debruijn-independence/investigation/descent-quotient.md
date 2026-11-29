# Descent positions and the even-order independence conjecture

There is an independent set of **33,431,096,791** binary words of length 36. This is Lichiardopol's necklace upper bound and proves the exact simple-graph value at this order. The [universal straight transfer](universal-straight-transfer.md) gives **33,431,096,790** with constant loops retained. At order 32 the same representation certifies **2,082,402,101**, exactly **6,254** below the upper bound. That shortfall is the smallest possible in the representation. At order 34 it gives **8,344,501,030**, a deficit of **6,855**. The unrestricted values at these two composite circle lengths remain undetermined by these certificates.

## Omitting a site hides at most one descent

Put \(n=2h\), \(m=n+1\). A descent is the bond from a one to the following zero. On an \(m\)-bit circle their positions form a set \(D\subset\mathbb Z/m\) with no consecutive positions. Conversely every nonempty such set is realized: in each gap of length \(g\ge2\) between successive descents, choose one of the \(g-1\) intermediate bonds for the ascent. These choices determine all the bits.

The window obtained by omitting site \(i\) and starting immediately after it sees exactly the bonds \(i+1,\ldots,i+m-2\). Only \(i-1,i\) are hidden. Our construction assigns a membership bit to each **nonempty linear descent mask** of length \(m-2\). For words without a descent, which are precisely \(0^{n-t}1^t\), it selects the even-weight words. Both constants are included. For a word with one visible descent its bit is one when the descent starts in an even one-based position. On a circle with just one descent, the two omissions at its ends give monotone words of opposite weight parity. The other \(m-2\) omissions alternate, with both ends unselected. The cycle therefore contributes exactly \(h\). Toggling all monotone words gives a loop-retained construction of size one less, even for a rule below the unrestricted bound. The two exposed ends on each one-descent circle are still surrounded by unselected windows and still contribute one selection together; all circles with two or more descents are unaffected.

Consider a circular mask with at least two marks and primitive period \(p\). Every window sees at least one mark. The memberships have period dividing \(p\) even when the binary circle has a longer period. Test for no consecutive selections, including the wrap, and for exactly \((p-1)/2\) selections over a period. The first test handles every shift since any shift occurs between consecutive windows of a completed circle. The two constant loops are handled separately in the simple convention. The second test attains the maximum possible in this representation on that mask.

There are \(F_m\) linear masks including the empty one, with \(F_1=F_2=1\). If the marked positions are \(0\le j_1<\cdots<j_k\le m-3\), the rank is \(\sum F_{j_i+2}\). This is a bijection to \(0,\ldots,F_m-1\): masks of length \(a\) excluding their last position come first, followed by masks using their last position and skipping the one before it. The bitmap's bit at this rank gives the rule. The verifier also counts the selected binary words independently. In length \(n\) the multiplicity at a nonempty mask is
\[
(j_1+1)(n-1-j_k)\prod_{i=1}^{k-1}(j_{i+1}-j_i-1).
\]
The factors count an initial choice of zero run, a final choice of one run, and the intervening ascents.

## Exactly what is lost by ignoring ascent positions

For a nonempty circular mask of primitive period \(p<m\), put \(q=m/p\). Let \(L=\prod(g-1)\) over the cyclic gaps of one primitive block, including the closing gap. A whole block has \(L\) possible ascent decorations. Binary necklaces lifting this mask are in bijection with the necklaces of length \(q\) over those \(L\) decorations: the only rotations retaining the mask are the shifts by multiples of \(p\). Write \(N_L(q)=q^{-1}\sum_{i=0}^{q-1}L^{\gcd(i,q)}\).

A lift whose decoration necklace has primitive period \(e\) has true binary period \(ep\). An independent membership pattern of period \(p\) can supply at most \(e(p-1)/2\) selections against the unrestricted cycle bound \((ep-1)/2\). Its loss is at least \((e-1)/2\). The primitive periods of the decoration necklaces sum to \(L^q\). Summing over masks and dividing by two, because each binary word has two completions, proves that **every** independent rule determined by nonempty descent masks, with arbitrary choices on monotone words, is short of the simple necklace bound by at least
\[
\Delta(m)=\tfrac14\sum_{\substack{D\ne\varnothing\ \mathrm{up\ to\ rotation}\\p(D)<m}}
   \big(L(D)^{m/p(D)}-N_{L(D)}(m/p(D))\big).
\]
Every rule passing the preceding saturation tests attains equality in this upper bound for its class. When \(m\) is prime the sum is empty. When \(m\) is composite, choose a proper divisor \(p\ge3\) and the mask with one mark per \(p\) bonds. There are at least two decorations, and some length-\(q\) decoration words are nonconstant, so the sum is strictly positive. Thus at every composite \(m\) an unrestricted sharp rule must distinguish some words with the **same** nonempty descent positions.

The loss attributable to repeated masks admits a uniform exponential bound. Let \(x\) be the root in \((0,1)\) of \(1-4x+5x^2-8x^3=0\), and set \(\lambda=x^{-1/3}<1.48\). Indeed \(\sum_{g\ge2}(g-1)^3 x^g=1\). For \(q\ge3\), the sum of \(((g-1)\lambda^{-g})^q\) over \(g\ge2\) is at most one. By recurrence on total gap length, the sum of \(\prod(g-1)^q\) over all ordered gap compositions of \(p\) is at most \(\lambda^{pq}\): condition on the first gap and use the preceding inequality. Each cyclic mask can be represented by at least one such composition. Summing over the proper divisors of odd \(m\) yields \(\Delta(m)\le m\lambda^m/4\). This estimates the unavoidable periodic loss. Existence of a mask assignment satisfying all the tests for arbitrary \(m\) remains open.

An equivariant rule for choosing a single descent on every nonempty marker configuration, compatible with deletion of each other mark, would settle all the prime circle lengths. [Exact selector condition](descent-selector.md)

There is also a construction that makes **all** the binary circles over repeated nonempty masks sharp simultaneously by inspecting the ascent decorations. The resulting assignments agree on shared words and allow an individual sharp completion on each neighboring primitive circle. Coordinating the primitive circles remains open. [Repeated-mask construction](repeated-descent-fibers.md) · [Coordinating the first neighboring circles](first-ring-extension.md) · [Necessary size of a repair](periodic-repair.md) · [An exact family of recognizable block codes](framed-blocks.md)

## Reproducing the certificates

The search pinned descent masks with a large signed sine sum and used exact Boolean constraints on the remaining memberships. The [reference SAT generator](descent_search.py) emits the unrestricted descent-mask equations, with an option to impose translation phases. Neither type of search assumption is needed by the verifier. The verifier uses only integer arithmetic. At order 36 it checked 1,459,959 circular masks with at least two marks and accounted for all 3,714,566,312 binary necklaces, including the constants and one-descent cases. The uncompressed membership rule occupies 3,019,728 bytes for a graph with 68,719,476,736 vertices. At order 32 the verifier finds 19 shorter-period masks. Their losses sum to 6,254.

From the research directory run:

```sh
c++ -O3 -std=c++20 investigation/verify_descent_certificate.cpp -o /tmp/verify-descent
gzip -dc certificates/descent-36.bits.gz > /tmp/descent-36.bits
/tmp/verify-descent 36 /tmp/descent-36.bits
gzip -dc certificates/descent-32.bits.gz > /tmp/descent-32.bits
/tmp/verify-descent 32 /tmp/descent-32.bits
```

[Order 36 bitmap](../certificates/descent-36.bits.gz) · [Order 34 bitmap](../certificates/descent-34.bits.gz) · [Order 32 bitmap](../certificates/descent-32.bits.gz) · [Independent verifier](verify_descent_certificate.cpp)

## Counting the obstruction without enumerating masks

There is a polynomial-time arithmetic formula for the upper bound on this whole class of independent sets. For each divisor \(d\mid m\), put \(t=m/d\) and
\[
 F_t(z)=\sum_{g\ge2}(g-1)^t z^g,\qquad
 T_t(z)=\frac{zF'_t(z)}{1-F_t(z)}.
\]
Then
\[
 4m\Delta(m)=\sum_{d\mid m}\varphi(m/d)\left(2+[z^d]T_{m/d}(z)-2^d\right).
\]
The summand at \(d=m\) vanishes. Here is a direct double count. On binary words of length \(m\), the rotations fixing the descent mask include all the rotations fixing the word itself. For masks of period \(p\) the first stabilizer has order \(m/p\). Summing its size over all binary words above one nonempty mask orbit, and dividing by \(m\), gives \(L^{m/p}\). Using the word stabilizer instead gives the number of binary necklaces above the mask, by Burnside. Constant words cancel. Thus the average difference of the two stabilizer sizes gives precisely \(4\Delta(m)\).

For a rotation with \(d=\gcd(r,m)\), there are \(2^d\) fixed binary words. A mask fixed by it is determined on \(d\) labeled sites. If that block has \(k\) marks, distinguish a first mark and read the \(k\) gaps in order. The weighted count of such masks with their binary lifts is \((d/k)[z^d]F_t(z)^k\). Summing over \(k\) gives \([z^d]T_t(z)\), and the empty mask has two constant lifts. There are \(\varphi(m/d)\) rotations with this gcd. [Integer recurrence](descent_deficit.py)

In particular the exponential rate \(\lambda\) in the previous bound cannot be lowered uniformly. For \(m=3p\) with \(p>3\) prime tending to infinity,
\[
 \Delta(3p)\sim\frac{\lambda^{3p}}{6p}.
\]
The two rotations with gcd \(p\) dominate. In \(T_3\) the first positive zero \(x\) of \(1-F_3\) is simple, and its polar part is \(1/(1-z/x)\). There are no other zeros on that circle: equality in the triangle inequality for the positive series would align both the second and third powers of the phase with one. Since \(F_3\) is rational, its coefficient here is \(x^{-p}(1+o(1))\). The terms subtracted at gcd \(p\) and contributed by gcd 3 are \(O(p2^p)\) in the numerator. This is smaller than \(x^{-p}\). The gcd-one terms vanish.
