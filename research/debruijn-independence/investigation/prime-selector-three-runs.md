# Exact independence with up to three changes of descent parity

On each binary \(n\)-word, list from left to right the one-based start positions of its occurrences of \(10\). Let \(H_3(n)\) be the induced de Bruijn graph on words whose list of position parities changes at most three times. There is no bound on the number of descents. Write \(n=2h\), \(m=n+1\), and assume \(3\nmid m\). With \(\delta=1\) for the simple graph and \(\delta=0\) when constant loops are retained,
\[
\alpha(H_3(n))=\delta+\frac12[z^m]\left\{h\left(K(z)+\frac{K(z)^3}{3}\right)+O(z)K(z)^4\right\},
\qquad
K(z)=\frac{2z^3}{1-3z^2},\quad O(z)=\frac{2z^3}{(1-z^2)^2}.
\]
For example the simple maxima at \(n=16,18\) are 30,681 and 122,158. The [one-change subgraph](descent-parity-runs.md) had a different extremizer whose memberships provably conflict with some three-odd-gap circles. The construction here reaches the individual necklace bounds throughout the larger graph.

## Choosing a mark with one or three odd circular gaps

On an \(m\)-site circle, mark the starts of the descents. The nonempty sets of possible marks have no adjacent sites. There are an odd number \(s\) of odd-length gaps between consecutive marks. The family with \(s\le3\) is closed under deleting a mark as long as another remains. Deletion merges its two incident gaps, decreasing \(s\) by two if both are odd, and preserving \(s\) otherwise.

A block is a maximal consecutive sequence of marks joined by even gaps. There are \(s\) blocks. When \(s=3\), start immediately after any odd gap and unwrap the marks' coordinates \(x\) in increasing order. Number the blocks \(b=0,1,2\). Choose the mark maximizing
\[
x-bm/3.
\]
Changing the starting block shifts every score by a common constant, using \(3(m/3)=m\). Rotation likewise preserves the choice. Scores do not tie across blocks since \(3\nmid m\), and increase strictly within a block.

When \(s=1\), start after the unique odd gap. Unwrap the only block as \(x_1<\cdots<x_\ell\). Choose the first mark strictly above \(x_\ell-2m/3\). This also gives the only mark on a singleton. Again the construction commutes with rotation.

**Deletion property.** If \(a(D)\) is the chosen mark and \(j\ne a(D)\) is removed, the old and new chosen marks have clockwise distances of the same parity from \(j\).

In the one-block case, deletion of a nonwinner other than the last mark leaves the quantile unchanged. If the last mark is removed, all remaining marks lie at even differences from one another on the same side of that last mark in the unwrapped list. All have the same clockwise-distance parity from the removed mark. In the three-block case, deleting a nonwinner from a block of size at least two preserves the scores of all surviving marks up to a common translation and hence preserves the winner.

It remains to delete a singleton block \(j\) from a three-block circle. After deletion, start the merged single block immediately after its surviving odd gap. The marks of the previous two surviving blocks are a prefix through \(x_t\) and a suffix ending at \(x_\ell\). Before deletion the upper blocks in this order were the prefix, then \(j\), then the suffix. Since \(j\) was not the winner, the winner lay in the prefix precisely when
\[
x_t>x_\ell-2m/3.
\]
This is exactly when the lower rule chooses a prefix mark. Within either side every mark has the same parity of clockwise distance from \(j\). This proves deletion compatibility for every size and all \(m\) in the theorem.

## Selecting the words

For a circle of marks \(D\) with at least two marks choose a defect bond \(r=a(D)-1\) or \(a(D)+1\). On omission sites \(i\), use the cyclic pattern
\[
H_r(i)=[i-r-1]_m\bmod2,
\]
where brackets mean least nonnegative residue. This pattern has \((m-1)/2\) ones and a unique consecutive \(00\) at \(r,r+1\). Choose the side of the defect so that at \(j=a(D)\) its value is \(1-([a(D\setminus\{j\})-j]_m\bmod2)\). The two choices give opposite values there. At all other \(j\in D\), either choice gives \(1-([a(D)-j]_m\bmod2)\). By the deletion property, the omission values at both endpoints \(j,j+1\) of a hidden mark agree with those obtained by using \(D\setminus\{j\}\). On a singleton either side of the mark gives the same bits except at its own endpoints. There one uses the separate monotone-word rule below. This is the [descent-selector construction](descent-selector.md) on a deletion-closed family.

For a linear word with nonempty visible marks, complete its mark circle by leaving the two hidden bonds empty and use the bit for the omitted site. If the number of internal odd gaps between visible descents is \(q\), the closing gap is odd exactly when \(q\) is even. Thus the completed visible circle has at most three odd gaps exactly when \(q\le3\), which is the stated vertex family. For words with no descent, select the even-weight monotone words in the simple graph and odd-weight ones with loops retained. Every one-mark circle attains \(h\) with this rule. The two monotone endpoint omissions have opposite weight parity; all other omissions alternate between the endpoint-adjacent zeros.

All omissions on a binary circle with \(s=1,3\) are in \(H_3(n)\), and the constructed membership is sharp on it. Such circles are primitive: an odd repetition factor must divide both \(s\) and \(m\). For \(s=5\), an omission is admitted precisely if it hides a mark whose two incident gaps are both odd. Both endpoint omissions of such a mark have opposite selection bits. Distinct eligible pairs are separated by at least one site: the gap adjacent to an eligible mark is odd and hence at least three. These observations also hold in the primitive period of a repeated five-gap circle. There are no admitted omissions for \(s\ge7\). Therefore the construction is independent on all shifts and attains the maximum on each necklace separately.

## Counting the necklace bounds

Between consecutive descents separated by \(d\) sites there are \(d-1\) possible ascent positions. The series for a decorated even gap is \(E(z)=z^2(1+z^2)/(1-z^2)^2\); the one for an odd gap is \(O(z)\) above. An odd gap followed by any number of even gaps has series \(K=O/(1-E)\). Because the full \(s=1,3\) circles are primitive, their numbers are \([z^m]K\) and \([z^m]K^3/3\). Distinguishing a first odd gap gives this count directly. Each contributes \(h\) selected omissions.

On a boundary circle with five odd gaps, distinguish an eligible mark in its primitive period. Starting immediately after that mark in the gap list, the first and last gap are odd. The four other intervening runs of even gaps are unrestricted, giving \([z^m]O^5/(1-E)^4=[z^m]OK^4\) pointed circles. This counts each eligible mark once per primitive period, also for repeated circles. The two constant circles contribute \(2\delta\). Each linear word has two binary completions; dividing the sum by two proves the formula. The number of vertices also follows: it exceeds twice the loop-retained maximum by \(1+[z^m](K+K^3/3)/2\).

[Standard-library verifier for the selectors, all shifts, both loop conventions, and the formula](check_prime_selector_three_runs.py)
