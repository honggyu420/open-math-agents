# The all-median triple rule extends through six marks

At every odd circumference coprime to 15, the [all-median triple choice](median-five.md) admits a single equivariant selector on every mask through six marks. All 24,300,000 decorated six-mark chambers satisfy the deletion equations under the explicit choices below.

Keep the normalized pair rule, the affine source on every three-odd-gap triple, and the middle mark on every one-odd-gap triple. On a three-odd-gap four-mask use the [five-layer four-rule](median-five.md), including its five possible three-grid codes sensitive to the affine top index and its one unconditional code.

On a **one-odd-gap four-mask**, unwrap after the odd gap into four increasing marks. Its allowed leaders are the two middle marks \(a,b\) in that order. Normalize the circle to length three, root at \(a\), and read the other three integer bins in ascending order of fractional part. Take \(a\) on codes \((1,1,1),(2,1,1),(2,2,1),(2,2,2)\). Take \(b\) on all other codes.

At **five marks** compute the full allowed domain from the four-mark leaders and take a unique choice immediately. If the two endpoints \(a,b\) of an even gap are allowed, root at \(a\) so \(b\) follows clockwise. Choose \(b\) precisely when the five successive gap parities from \(a\) are \((0,0,1,1,1)\), and choose \(a\) otherwise. At **six marks** either allowed leader works. The earlier endpoint gives a deterministic tie rule.

For the finite proof first compute these actual five decisions on all \(16\cdot15^4\) decorated five-mark chambers. The argument for [complete coverage of the geometry](median-five.md) uses the three- and five-denominator comparisons. For a rooted six-mask there are \(15^5\) ways of assigning the integer bins in ascending order of fractional rank and 32 choices of parities of the nonroot marks. For each deletion, rebase its five remaining marks at their first surviving site. The new bins and fractional ranks follow by subtracting that root's coordinate and sorting the remaining fractions. Relative physical parities subtract the parity of the new root modulo two. The earlier decisions are consequently looked up on the exact induced five-subchambers. For every one of the six proposed upper leaders the verifier tests its five nonwinner deletion parities. Every six chamber has a passing leader. The proof uses no search solver and no external table.

Run `c++ -O3 -std=c++17 investigation/check_median_six.cpp -o /tmp/check-median-six` followed by `/tmp/check-median-six`. The [complete chamber verifier](check_median_six.cpp) and the [physical integer evaluator](median_six.py) are independent implementations of the amended rules.

This particular four- and five-layer prescription requires further changes to reach seven. At \(m=23\), for the seven marks \((0,3,7,11,14,18,21)\), the six-child domains in deletion order are
\[
\{18\},\{0\},\{11\},\{7\},\{7,11\},\{7,11\},\{18\}.
\]
None of the seven possible upper leaders agrees with an available forecast at every required deletion, even if the six ties can be chosen independently. This obstruction concerns the displayed four- and five-mark choices, and leaves the all-median triple rule available for other extensions.
