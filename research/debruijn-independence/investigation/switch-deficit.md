# A bound on the deficit without assuming that the conjecture holds

Let \(m=n+1\) be odd with \(n\ge6\). Let \(U=(2^m-N_m)/4\) be the necklace bound for the loop-retained graph, where \(N_m\) is the number of binary rotation necklaces. For any coloring of the length-\((n-1)\) contexts, write \(\delta=U-|C|\) for the deficit of its directed cut. Let \(S\) and \(Q\) count the single-row/single-column and all-four monochromatic tables, respectively, in the [two-by-two classification](local-switch-multiplicity.md).

For any proper divisor \(g\ge3\) of \(m\), write \(B_{m,g}=\sum_{h\mid g}2^{h-1}\varphi(m/h)\). Then
\[
 B_{m,g}-4\ \le\ (g+2)S+4Q+(2m+12)\delta.
\]
There is also a version valid at every circumference,
\[
 \varphi(m)+4\,\mathbf1_{3\mid m}\varphi(m/3)-4
 \ \le\ 5S+4Q+(2m+12)\delta,
\]
with the conditional second term omitted when \(3\nmid m\).

Thus every coloring with exactly two 1s at the four context incidences of each core has deficit at least \((2^g-4)/(6g+12)\) when \(m=3g\). This concerns its deficit from the necklace upper bound whether or not the true independence number reaches that bound.

## Counting the errors in a nonsharp cut

On a necklace of least period \(p\), let its shortfall in selected arcs be \(r\) relative to \((p-1)/2\). It has \(1+2r\) monochromatic positions per period. The sum of \(r\) over necklaces is \(2\delta\), because each word has two one-bit completions. Write \(F\) for the monochromatic arc indicator, and \(P\) for the number of nonconstant physical \(m\)-words whose designated two consecutive arcs are both monochromatic. A nonconstant necklace with \(r=0\) contributes none. For \(r\ge1\) it contributes at most \(1+2r\le3r\), counting once per starting position of its primitive period. Thus \(P\le6\delta\).

Write \(TF\) for the sum of the indicators at all \(m\) omissions and \(s\) for rotation stabilizer size. On any circle \(TF-s=2r s\ge0\), so its total over the physical cube is \(4m\delta\). In the convention of the [trace calculation](necklace-walsh-trace.md), every coefficient \(2^n\widehat{TF}(A)\) differs from \(2^n\widehat s(A)\) by at most \(2m\delta\).

## A cancellation in the diagonal tables

Let \(d=n-2\) and \(D(u)\) indicate a diagonal monochromatic table at core \(u\), considered as a marked arc between its two length-\((d-1)\) contexts. Let \(I_v,O_v\in\{0,1,2\}\) be the incoming and outgoing marked counts at a lower context \(v\). The XOR of the row-color splits of the two outgoing cores equals the XOR of the column-color splits of the two incoming cores. Both are the mixed difference of the context coloring on the four strings \(ivj\). The two indicators of a split equal \(D\) except for one indicator per star. Consequently at most \(S\) lower contexts have \(I_v+O_v\) odd.

If \(I_v=O_v=1\), the corresponding consecutive diagonal cores supply a consecutive pair of monochromatic arcs: use the marked entry in each diagonal table incident to their shared, longer context. Distinct \(v\) supply distinct pairs because \(v\) is recoverable as their middle substring. At most two supplied pairs are constant. Thus \(\#\{v:I_v=O_v=1\}\le P+2\).

For a Walsh character on the core that marks its two exterior letters, group the signed sum of \(D\) by its middle word. On each two-by-two table the sum is, up to sign, its checkerboard sum. Its absolute value is at most half the number of rows and columns having odd occupancy: a table with one or three cells has magnitude 1 and two odd incidences; two opposite cells give magnitude 2 and four odd incidences; all other cases give zero. Count the formal rows and columns separately even at constant middle words. In total the odd incidences number
\[
 \#\{v:I_v+O_v\text{ odd}\}+2\#\{v:I_v=O_v=1\}.
\]
Thus the signed \(D\)-sum has magnitude at most \(S/2+P+2\).

Use the holes consisting of one triple and \((g-3)/2\) pairs in the [divisor construction](local-switch-multiplicity.md#a-larger-divisor-forces-exponentially-many-local-choices). In the omission at the center of the triple both exterior letters of the core are marked. The resulting contribution of the diagonal tables is twice their signed sum. Stars contribute at most \(2S\) and full tables at most \(4Q\). At the other omissions only stars contribute, totaling at most \((g-1)S\). Combine these estimates with the coefficient error \(2m\delta\) and \(P\le6\delta\) to get the divisor inequality. A single triple of holes gives the second inequality in the same way.

## A dichotomy for the true independence number

Let \(M\) count genuine maximum independent sets of the loop-retained graph, and put \(\delta_* = U-\alpha\). Every independent set extends to a context cut, so any coloring representing a maximum set gives a maximum cut. At a nonconstant context a maximum cut can have at most two monochromatic incident arcs; otherwise flipping it increases the cut. Hence every nonconstant context appearing twice on the same side of a star or full table has both arcs on the other side bichromatic. Each such context occurs in exactly one table as a star center or full-table contact. The only possible repetitions of contexts within a full table are constant contexts. A full table there would make both nonloop neighbors of the constant context monochromatic, which a single flip improves. Thus at most two centers, one in each constant core, must be discarded. We obtain at least \(S+4Q-2\) nonconstant contexts which exchange two selected words for two others in one of the two cut orientations. In one orientation at least half are productive, these are pairwise nonadjacent by the double-flip argument for a maximum cut, and every combination is again a maximum cut.

It follows that the *actual*, unrestricted independence number and multiplicity satisfy
\[
 (2m+12)\delta_*+(g+2)(2\log_2 M+2)\ \ge\ B_{m,g}-4.
\]
For example, at \(m=3g\) either the independence number misses the conjecture by at least \((2^g-4)/(2(6g+12))\), or the graph has at least \(2^{(2^g-4)/(4(g+2))-1}\) maximum independent sets. This alternative makes no assumption about which case occurs. In particular it also applies to a hypothetical counterexample missing by just one word.

The [integer verifier](check_switch_deficit.py) counts the odd table incidences, nonconstant bad pairs, and the signed Fourier sums on both optimal and suboptimal colorings. It exhausts colorings at order four as a small algebraic check, and also checks orders 6 through 16 using perturbed optimal colorings and reproducible random colorings.
