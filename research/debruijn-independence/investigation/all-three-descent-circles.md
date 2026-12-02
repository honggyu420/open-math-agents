# One independent set for every three-descent circle at every even order

Let a mark denote the first bit of a circular occurrence of `10`. A gap is the clockwise distance between successive marks. At every even word length there is one independent set attaining the primitive-period cycle bound simultaneously on

* every nonconstant binary circle having just one odd gap, with arbitrarily many marks, and
* every binary circle having exactly three marks.

This closes both exceptional orientations left by the [earlier construction](one-gap-extension.md). At circumference \(m=3p\), the same independent set can additionally saturate all circles with three odd gaps whose marks are distinct modulo \(p\). The latter assertion is proved [separately](triangle-nonresonant-extension.md). When \(3\nmid m\), the [existing three-block theorem](prime-selector-three-runs.md) already treats the entire three-odd-gap family. Below take \(m=3p\) with odd \(p\ge5\). The known full maxima cover \(p=1,3\).

## A label which survives a long sequence of shifts

Use the [one-gap factors](one-odd-gap-contraction.md) with their [padding order](one-gap-extension.md). Write each context as \(PDS\), with central marked segment \(D=10^a1^b0\) of gap length \(d=a+b\). Its bit \(z\) is membership on allowed incoming words and its complement is membership on allowed outgoing words. In the padding order a forward shift removes two letters from the left and appends two on the right. Independence requires the label to be nonincreasing along these shifts.

For \(d\ne p\), put \(z=[d>p]\). For \(d=p\) and \(|P|<p-3\), put \(z=0\). Otherwise take the last \(2p-1\) letters of \(PD\), splitting them into \(U,V\) of lengths \(p,p-1\). Writing \(U^-\) for the first \(p-1\) letters, define
\[
 C(U,V)=\begin{cases}[U^->V]&U^-\ne V,\\U_{p}&U^-=V,\end{cases}
 \qquad z=1-C(U,V).
\]
The comparison is lexicographic. As long as the left padding remains long enough, the same suffix of \(PD\) survives every comparison in the order. Then the label falls to zero or stays there. This proves independence of the low words and sharpness on all one-odd-gap circles, using the factor theorem.

Number the omission sites on a circle. At a marked site \(t\) in a triangle with three odd gaps, write \(r\) for the gap after \(t\), \(d\) for the following gap and \(a=m-r-d\) for the gap preceding \(t\). The two low omissions \(t,t+1\) have bits \(1-z,z'\), with the first descent of the central gap respectively at one-based positions \(r,r-2\) in their contexts. These are all the low omissions of an odd triangle.

## Triangles with three equal gaps

Align blocks of length \(p\) starting **three sites after** each mark. In block \(j\) use the bit \(c_j=C(B_{j+1},B_{j+2}^-)\) at even offsets and its complement at odd offsets. At the last site replace a provisional one by zero if \(c_j=c_{j+1}=1\). The [synchronized three-block proof](forest-prime-block-color-lift.md) gives independence and one double zero per primitive period. Its alignment hypothesis holds since two changed binary bits can destroy at most two of three old descents, whereas different equilateral offsets have disjoint mark sets.

Each mark \(t\) has even block offset \(p-3\), and \(t+1\) has odd offset \(p-2\). Neither is the corrected last site. The two external inputs for \(c_j\) occupy \([t+3,t+2p+1]\), starting three sites after \(t\) and ending at the zero of the opposite descent. They are exactly \(U,V\) for both low omissions. Thus their prescribed bits \(1-z,z'\) agree with the block assignment. Placing the comparison on this particular side of the omitted site also makes it usable on triangles with unequal gaps.

## Triangles with unequal gaps

Where no gap equals \(p\), the three first bits \(s_t=1-[d>p]\) are not all equal. Alternate between successive marked sites except on the sole arc whose endpoints agree. If that arc starts at \(t\), place a double zero at \(t+1,t+2\) for \(s_t=1\), or at \(t+2,t+3\) for \(s_t=0\). The gaps are odd and at least three. This gives one defect, preserves the complementary low pairs, and uses only the mark positions.

If exactly one gap is \(p\), choose \(t\) so this is its opposite gap \(d\), and put \(T=t+r\). All variable comparison data, when used, are on \([T-p+3,T+p+1]\). Let \(F=1-C(U,V)\) on those data.

* If \(r>p\), both low contexts have enough left padding, so their prescribed pair is \((1-F,F)\). The previous and next mark start with bits zero and one respectively. Alternate from the previous mark through \(t-1\) and backwards from the next mark through \(t+2\). Both adjacent sites \(t-1,t+2\) have bit zero. Either prescribed pair between them leaves exactly one double zero. All higher-change words have the same bit whichever value \(F\) takes.
* If \(r<p\), the second context is too short and gives zero. The first gives \(Z=F\) when \(r=p-2\), and zero otherwise. The previous and next marks start with one and zero respectively. Alternate from the previous mark through \(t-2\), and backwards from the next mark through \(t+2\). The five bits from \(t-2\) through \(t+2\) are \((0,Z,1-Z,0,1)\). This places the unique double zero at \(t-2,t-1\) or \(t,t+1\). Only one higher-change site, \(t-1\), depends on \(Z\). When that dependence is active, the external comparison starts at \(t+1\), so its entire input is visible at omission \(t-1\).

The remaining arc in either case joins two opposite prescribed first bits at odd distance and alternates. Every unequal triangle is primitive. A higher-change word sees all three marks, so their shape and the omission offset determine its membership except for the explicitly visible comparison above or the equilateral block rule.

## Edges between different circles

Select the indicated higher-change words and leave other higher-change words out. On a shift between two such words, if the common context sees all three marks then the shape is common. The length-defined bits obey independence. The sole variable higher site of an unequal shape has an identically zero higher neighbor at \(t-2\) and a low neighbor at \(t\). Equilateral shifts are covered by the synchronized construction.

If a higher word loses a descent on shifting into a low word, the common context is exactly the one-change factor between the two remaining marks. Every low successor has the same bit as the low successor along that circle. The reversed argument covers a low predecessor. If two higher words use different masks across a shift, the first loses a descent and the second gains one. Selection of the first forces the common factor's outgoing membership \(1-z\) to be zero, and selection of the second forces its incoming membership \(z\) to be zero. Both selections together are impossible. This checks all shifts. The usual toggle of nondecreasing words supplies the loop-retained construction. [Monotone-word transfer](universal-straight-transfer.md)

## An exact induced maximum

Fix either parity of the Hamming weight of the circular completion. Each linear word has exactly one completion of that parity. Retain the words whose matching completion is constant, has one odd gap, or has three marks. The retained necklaces partition these vertices into disjoint cycles, each of which the construction saturates. Therefore its restriction realizes the independence number of this induced graph even in the presence of the other shift edges.

For odd \(m\ge3\) set \(A=2\cdot3^{(m-3)/2}\), \(Q=8\binom{(m+1)/2}{5}\), and let \(f=m/3-1\) if \(3\mid m\), zero otherwise. In either parity graph the vertex count and independence number are
\[
  |V|=1+\frac{mA}{2}+\frac{mQ}{6},\qquad
  \alpha=\delta+\frac{(m-1)A}{4}+\frac{(m-1)Q-2f}{12},
\]
where \(\delta=1\) for the simple graph and zero with loops. Indeed \(A\) counts the primitive one-odd-gap necklaces by the [odd-gap series](prime-selector-three-runs.md). For three marked odd gaps the ordered decoration count is \(Q=[z^m](2z^3/(1-z^2)^2)^3\). Rooting at a physical site gives \(mQ/3\) circles. Rotating the three decorated gaps gives \((Q+2f)/3\) necklaces by Burnside's lemma. Reverse-complement preserves the family and interchanges weight parities, giving half the roots and necklaces in each domain. Each nonconstant necklace of period \(e\) contributes \(e\) vertices and \((e-1)/2\) selections. At order 20 this yields 202,990 selections on 426,280 vertices in each simple parity domain. The ordinary induced graph on all words with at most three linear descents also has contributions from four-descent circles and has a different maximum.

The [exhaustive checker](check_all_triangles.py) evaluates membership from the word alone, tests both actual shift successors and checks all target circles in primitive period at word lengths 14 and 20. These include 96 and 384 necklaces respectively of the two shapes formerly left open.
