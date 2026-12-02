# Gluing the seven-odd-gap and full long-gap families

Let the odd circumference \(m\) be coprime to 105. A **single** descent selector simultaneously attains all induced necklace bounds on the union of these two families of nonempty visible descent masks:

* masks with at most seven odd gaps, with arbitrarily many even gaps;
* masks with any gap longer than \(m/3\), with no limit on the number of odd or even gaps.

The separate [seven-odd-gap](seven-odd-gap-waves.md) and [long-gap](long-gap-skeleton.md) constructions give sharp selectors on each constituent family. Independent choices on the two constituents do not by themselves glue along their many shared submasks. Here the seven-odd-gap bit table itself supplies one global solution on their union. This also strengthens the [two-long or two-thirds gluing](seven-wave-long-union.md).

Keep the same radius-zero, one, and two birth rules as in the seven-odd-gap construction and introduce no new births at any later radius. Every birth of positive radius requires its defining window to have total mass at least \(m/3\): the three-gap formula waits below that threshold, and all 3,125 five-gap table addresses of total below that threshold also wait. The [small-total check](check_seven_wave_long_union.py) verifies the latter. The weights here are the actual physical gap lengths on the \(m\)-circle.

Consider a pure circle with a single gap longer than \(m/3\). Its gap index has a birth at radius zero. Every later birth lies on an interval of gap indices **avoiding** this long gap: if it were visible, its wave would already have reached the proposed birth. Cut at the long gap and write the remaining indices in increasing linear order. Their total mass is less than \(2m/3\), so any two positive birth intervals overlap. Otherwise their individual masses, each at least \(m/3\), contradict that strict inequality.

**Pair check.** If positive births of radii \(a,b\in\{1,2\}\) are centered at \(i<j\) in this unwrapped line, their labels \(i+a\) and \(j+b\) have the same parity. Put \(d=j-i\). Overlap gives \(d\le a+b\), and actual birth gives \(d>|a-b|\), since a prior source would otherwise have reached the later one by its proposed birth. An opposite-parity pair must therefore have \((a,b,d)\) among

\[
(1,1,1),\ (1,2,2),\ (2,1,2),\ (2,2,1),\ (2,2,3).
\]

The two windows cover one ordinary word of \(L=a+d+b+1\) gaps, with total below \(2m/3\) and each individual gap below \(m/3\). Locally there are no radius-zero seeds. A radius-one birth is exactly a zero in the closed quint formula. A radius-two birth requires that its three centered radius-one subwords have no birth; its own five-gap table bit must be zero. The exceptional affine address cannot occur, because its largest cumulative bin is 10 and the total here is strictly below 10/15 of the circle. These tests depend only on the 15-grid bins and fractional ordering of the \(L\) nonzero cumulative positions relative to the left endpoint. In increasing fractional order each position may occupy only bins 0 through 9. As in the seven-point chamber proof, replace each fractional part by its rank divided by \(L+1\); all thresholds and all rebasings are preserved. Every true tuple is included because coprimality with 15 prevents a fraction tie between any two distinct endpoints. The [finite checker](check_seven_wave_all_long.cpp) runs through all \(10^L\) ordered-bin combinations in each of these five geometries, keeps the tuples without an additional long gap, and finds no opposite-parity pair of births. In total the checker reads 103,010,000 rooted chamber records.

More generally, suppose births are allowed only up to radius \(R\) and every positive birth uses mass at least \(m/3\). At a fixed circumference it suffices to verify pure long-gap circles of size at most \(4R+1\) to prove sharpness on all pure long-gap circles. An incompatible positive pair above has an even union width \(L=a+d+b+1\). Close its original word of gaps by the single odd gap \(m-\sum W>m/3\). The resulting circle has \(L+1\le4R+1\) marks, because \(a+d+b\) is odd and at most \(4R\). The two original births still occur, as their defining windows are unchanged. The three arcs between these two births and the new long gap have weighted lengths of parities \(2a+1,d+a+b,2b+1\), all odd. Adding more actual sources subdivides any odd arc into arcs of odd total parity, leaving at least one odd piece. Thus this smaller pure circle already has at least three defects. At radius two the width-four and width-six obstructions are excluded by the existing five- and seven-mark proof; only width eight requires additional nine-mark checks.

With the single long gap at index zero, the capped arrival profile never clips an interior peak: at every site the radius-zero source has distance at most \((k-1)/2\), the top ceiling on a pure \(k\)-circle. Between two successive sources the height is the minimum of their two linear cones. By the [wave arc formula](multiscale-waves.md), this arc has exactly one defect if and only if its index length plus the two birth radii is odd. Between consecutive positive sources all those sums are even by the pair check. Of the two outside arcs leading from the long source to the first positive source and from the last positive source back to it, exactly one has an odd sum: the positive labels agree and one wrap adds the odd integer \(k\). If there is no positive source, the single long gap gives one defect directly. If there are two long gaps, their complement has total below \(m/3\) and no further birth is possible; the ordinary two-source wave has one defect. Thus every pure long-gap mask satisfies the required rim condition at every mark count, with exactly the same endpoint bits as the seven-odd-gap selector.

Both constituent families and therefore the union are deletion-hereditary. Every admitted mask is primitive: odd-gap count at most seven excludes stabilizers by coprimality, and any nontrivial repetition would replicate a gap longer than a third at least three times. The uniform wave rule satisfies all endpoint implications. The [hereditary lift](skeleton-lifting.md) and common-submask boundary proof now apply to the whole union. For the finite pair check run

```sh
c++ -O3 -std=c++17 investigation/check_seven_wave_all_long.cpp -o /tmp/check-seven-wave-all-long
gzip -dc investigation/seven-wave-chambers.bin.gz | /tmp/check-seven-wave-all-long
```

## Exact union counts

Write \(F\) for the number of admitted full nonconstant binary necklaces and \(B\) for the boundary marks whose deletion makes an excluded necklace admissible, distinguished in its primitive period. The union has \(V=1+mF/2+B\) vertices and \(\alpha=\delta+(hF+B)/2\). The [count checker](check_seven_wave_union_counts.py) computes both integers for any allowed order.

Set \(L=\lfloor m/3\rfloor\), \(G=\sum_{d\ge2}(d-1)z^d\), and split its truncation through \(L\) into the odd and even terms \(O_L,E_L\). Write \(C=O_L+E_L\), \(K_L=O_L/(1-E_L)\). Long-gap necklaces contribute the logarithm below, and admitted necklaces without a long gap are cyclic lists of one, three, five or seven short odd gaps together with the even gaps following each. Hence
\[
F=[z^m]\left(\log\frac{1-C}{1-G}+K_L+K_L^3/3+K_L^5/5+K_L^7/7\right).
\]
For the boundary count, root the excluded short-gap mask at a mark between gaps \(a,b\). Give each weight \(d-1\) for its internal ascent, and append an arbitrary ordered list of short gaps to these two. Count the resulting list if its total physical length is \(m\) and its odd-gap count is at least nine, subject to one further condition: either \(a+b>L\), or there are exactly nine odd gaps and both \(a,b\) are odd. These are exactly the deletions entering the admitted union. The checker sums these weights using the odd-gap count as an additional index. It independently counts ordinary visible words through order 66 by their successive linear descents.

At word length 66 the union has 48,088,744,473,892,764,416 vertices and simple independence number 23,706,277,129,338,761,782. Compared with the seven-odd-gap family alone, the union adds 1,479,042,861,248,512 vertices and 735,869,427,520,512 to the simple maximum.
