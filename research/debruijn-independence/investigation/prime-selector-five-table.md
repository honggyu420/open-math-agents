# Every circle with at most five odd descent gaps

For even \(n=2h\), put \(m=n+1\), and assume \(\gcd(m,15)=1\). On an \(n\)-word, list the start positions of its linear occurrences of \(10\). Let \(H_5(n)\) be the induced binary de Bruijn graph on all words whose list of parities changes at most **five** times. The number of descents is unrestricted. Write \(\delta=1\) with the two constant loops removed and \(\delta=0\) with them retained. Then
\[
\boxed{\displaystyle\alpha(H_5(n))=\delta+\frac12[z^m]\left\{h\left(K+\frac{K^3}{3}+\frac{K^5}{5}\right)+OK^6\right\}},
\qquad
K=\frac{2z^3}{1-3z^2},\quad O=\frac{2z^3}{(1-z^2)^2}.
\]

The construction achieves the bound on every binary circle with one, three, or five odd descent gaps, including arbitrarily long runs of even gaps. A single [cutoff table](prime-selector-five-table.json) of 75 rows suffices at all orders. Its correctness reduces to two exact, finite checks on five and six points, independently replayable with the [standard-library verifier](check_prime_selector_five_table.py). The seven-odd-gap case remains open for this construction.

## The one- and three-block rules

Divide each nonempty circular descent mask into maximal blocks in which consecutive marks have even separation. The number of blocks equals the number of odd gaps. Keep the [one-block rule](prime-selector-three-runs.md): in its unwrapped run \(x_1<\cdots<x_\ell\), select the first mark strictly above \(x_\ell-2m/3\).

For three blocks, indexed \(i=0,1,2\) in clockwise unwrapped order, the winning block maximizes \(x-im/3\) at its rightmost mark \(x\). Rebase the coordinates at the right endpoint of the winning block. Its points now satisfy \(x\le0\), with right endpoint \(0\). Write \(0<b<c<m\) for the right endpoints of the following two blocks. For a value \(t\), set
\[
I(t)=\lfloor 15t/m\rfloor,\qquad R(t)=15t-mI(t).
\]
Retrieve the cutoff pair from the table using the key \((I(b),I(c),[R(b)<R(c)])\), with default \((16,0)\). Each row in the JSON file is a key followed by its cutoff. Test the points \(x<0\) of the winning block in increasing order. The first one satisfying both tests wins:
* If \(c-2m/3>b-m/3\), require \(x>c-2m/3\).
* With \(y=m+x\), require
\[
(I(y),[R(b)<R(y)]+[R(c)<R(y)])\ \ge_{\mathrm{lex}}\ \text{cutoff}.
\]
If none qualifies the right endpoint wins. For fixed \(b,c\), both tests are monotone in \(x\) throughout the winning block: within each interval of constant \(I(y)\) the remainder \(R(y)\) increases. All comparisons use integers.

This preserves the deletion property of the [three-block construction](prime-selector-five-runs.md#why-the-rule-extends). Removing a nonwinner internal to the winning block preserves its chosen quantile. If the right endpoint of the winning block is removed, all its surviving points lie on the same parity side from that endpoint. Should a different block take over, only the following block can do so: if the third had beaten the second, the first test required a surviving member to beat both. The following block lies on the same parity side as the earlier winning-block marks. Shrinking any other nonsingleton block never changes which block wins, so its deleted member still sees the same parity side. Removing an external singleton uses the one-block quantile proof, since all points of the winning block look alike to an external mark. All definitions commute with rotation.

## How a five-point choice lifts to whole blocks

For five points with all cyclic gaps odd, order them as \(u_0,\ldots,u_4\). On deleting \(u_j\), the other four marks form three blocks, with \(u_{j-1}\) and \(u_{j+1}\) in the same block. The table gives a lower winner \(u_{b_j}\) on these four. Choose \(u_a\) by requiring for every \(j\ne a\)
\[
[a-j]_5\bmod2=[b_j-j]_5\bmod2.
\]
Index parity gives the actual clockwise-distance parity because all interpoint gaps are odd. The first finite check proves there is exactly one such \(a\).

On five **arbitrary** blocks, take the rightmost representative of each, apply this five-point choice, and select the winning representative. Removing any nonterminal mark leaves the representatives unchanged. If the removed nonwinner \(j\) was an entire singleton block, the remaining graph has three blocks. In the lower construction the parity side from \(j\) is determined by the four surviving representatives alone. In fact if the merged block wins, its chosen mark is in the prefix before \(j\) exactly when that prefix's rightmost mark qualifies, by monotonicity. The right endpoint is always in the suffix. If a different block wins, any of its marks gives the same parity side. Hence the five-point deletion test already proves agreement.

It remains to shrink a nonsingleton block by removing its terminal nonwinner \(q\). Let \(p\) be its new terminal mark, with an even gap from \(p\) to \(q\), and let the other representatives follow \(q\) in clockwise order. Compare the five-point choices with \(q\) and with \(p\), giving their index zero to the changing representative. Call the two winning indices \(a\) and \(b\), respectively. The four other indices are the same in the two lists. Since \(q\) was not chosen, \(a\ne0\). Looking from \(q\), the old winner has clockwise parity \(a\bmod2\). The new winner has parity \(b\bmod2\) if \(b\ne0\), and parity 1 if it is \(p\), since the return trip from \(q\) to \(p\) has odd length. The second finite check proves
\[
a\ne0\quad\Longrightarrow\quad a\bmod2=
\begin{cases}1& b=0,\\b\bmod2& b\ne0.\end{cases}
\]
Thus the same table proves deletion compatibility for any number of marks in each of the five blocks.

## Finite proof covering every admissible circumference

Write all geometric coordinates in units in which the circumference is 15. After setting the first site to zero, the nonzero fractional parts of the other sites are all distinct. Equality of two fractional parts would imply \(m\mid 15(u-v)\), hence \(m\mid u-v\), by coprimality. Keep each integer part and the ordering of these fractions. All predicates used above depend only on this information. In particular when changing the root, fractional parts are subtracted modulo one, which preserves their cyclic order, and the carries in integer parts are determined by that same order. The threshold \(m/3\) corresponds to 5 in these units.

For \(k\) sites, replace the ordered nonzero fractional parts by \(1/k,\ldots,(k-1)/k\). Assign each fractional rank an integer part from 0 through 14 and sort the resulting points. The \(15^{k-1}\) assignments exhaust the possibilities. Only the order and gap parities used in the deletion test matter; those parities are taken from their designated roles, never from the surrogate coordinates.

The verifier directly tests all \(15^4=50{,}625\) five-point chambers for unique choice. It then independently checks all \(15^5=759{,}375\) six-point chambers for the displayed substitution identity, in clockwise order \(p,q,u_1,u_2,u_3,u_4\). It reduces each constituent five-point configuration to its own canonical five-point chamber and checks the actual winners. The table was found by Boolean search; verification needs no solver.

## From the selector to the exact graph formula

Give each admitted circle the [single-defect alternating pattern](prime-selector-three-runs.md#selecting-the-words) determined by its leader and by the leader after deleting it. The deletion property ensures the bit assigned to an omitted-site word depends only on its visible marks. The monotone words use even weight in the simple graph and odd weight with loops retained. A word with \(q\) odd internal gaps has \(q+[q\text{ is even}]\) odd gaps in its circular mask completed with no hidden descents. Thus the admitted words are exactly \(H_5(n)\).

Every circle with one, three or five odd gaps is primitive, since any repetition divides both the odd-gap count and \(m\). It contributes \(h\) selections. On a seven-odd-gap circle only omissions hiding a mark between two odd gaps are admitted. There is one selection per such pair of omissions. Distinct eligible pairs are separated by at least one site since the incident gaps are odd and at least three, including when the necklace has a smaller primitive period. Circles with at least nine odd gaps have no admitted omissions. This proves sharpness on every circle.

As in the [three-change count](prime-selector-three-runs.md#counting-the-necklace-bounds), \(O\) counts a decorated odd gap and \(K\) counts such a gap followed by any number of decorated even gaps. Cyclic lists with \(s=1,3,5\) odd gaps give \([z^m]K^s/s\) full necklaces. Seven-odd-gap circles pointed at a mark between consecutive odd gaps have series \(OK^6\), counting positions in their primitive periods even if repeated. Add \(2\delta\) for the constants and divide by two for the two completions of each word. The stated formula follows. The vertex count exceeds twice the loop-retained maximum by \(1+[z^m](K+K^3/3+K^5/5)/2\).

Run the complete finite proof and direct graph checks with

~~~sh
python3 investigation/check_prime_selector_five_table.py --audit --graphs 16 18 22 28
~~~
