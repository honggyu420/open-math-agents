# A sharp selector on every circle with at most seven odd descent gaps

Let \(n=2h\), \(m=n+1\), and \(\gcd(m,105)=1\). On a word of length \(n\), list the positions of its descents \(10\). Let \(H_7(n)\) be the induced binary de Bruijn graph on words where the parity of these positions changes at most seven times. A word may have arbitrarily many descents. Write \(\delta=1\) for the simple convention and \(\delta=0\) when the two constant loops are retained. Then

\[
\boxed{\alpha(H_7(n))=\delta+\frac12[z^m]\left\{h\left(K+K^3/3+K^5/5+K^7/7\right)+O K^8\right\}},
\quad K=\frac{2z^3}{1-3z^2},\qquad O=\frac{2z^3}{(1-z^2)^2}.
\]

At word length 66 this enlarged graph contains **48,087,265,431,031,515,904 vertices**, 65.17% of all binary words, and its simple independence number is **23,705,541,259,911,241,270**. The five-odd-gap graph at the same order contains 27.31% of the words. Here the vertex count is one plus twice the loop-retained independence number plus half the number of admitted full necklaces.

In particular every word with at most eight descents is covered. Simultaneous sharpness on the induced graph with this cardinality bound gives

\[
\alpha_{\le8}=\delta+\frac{h\sum_{j=1}^8\binom m{2j}+9\binom m{18}}{m},\qquad V_{\le8}=\sum_{j=0}^8\binom m{2j+1}.
\]

For example at word length 148 this eight-descent graph has 9,724,083,663,840,683,873,381 vertices and simple independence number **4,857,879,314,217,650,851,595**. The [earlier universal eight-descent theorem](universal-eight.md) already proved this cardinality-bound formula and the [five-odd-gap theorem](prime-selector-five-table.md) covered arbitrarily many marks with at most five odd gaps. The present extension adds all seven-odd-gap masks, regardless of how many even gaps intervene, with one compatible selection on the entire enlarged graph. The unrestricted conjecture remains open.

## The table and its single nonconstant chamber

Use the [delayed-wave construction](multiscale-waves.md). A mask with one even gap is assigned an endpoint bit from the odd-length word of ordinary gaps starting immediately after its even gap. A reached center flips at each step. An unreached center is reached and outputs zero if an immediate neighbor was reached at the preceding radius. Otherwise it may start a new seed and output zero, or keep waiting and output one. At radius zero the seeds are exactly gaps larger than \(m/3\). At radius one use the closed [quint formula](multiscale-waves.md#closed-formula-at-radius-one). This already solves all pure circles through five marks with every endpoint implication.

At radius two the ordinary word is \(W=(w_1,\ldots,w_5)\). When earlier propagation leaves its bit free, unwrap its six retained marks \(p=(0,w_1,w_1+w_2,\ldots,\sum w_i)\). Sort the five positive marks by increasing fractional part of \(15p_i/m\) and record their five integer parts in that order. The fractions are distinct and nonzero because \(m\) is coprime to 15. Use this tuple as a five-digit base-15 index into the [endpoint bit table](seven-wave-chambers.bin.gz), with its first digit most significant and index zero first. There is one exception. For the tuple \((2,4,6,8,10)\), let \(r\) minimize \(7p_r-rm\) among all six retained marks. Return \(r\bmod2\). This minimizer is unique by coprimality with 7. In either branch, a previously free zero starts a seed and a one continues waiting. At radius three use propagation only. This supplies every needed one-even mask through eight marks. All their cross-size endpoint implications follow immediately from propagation. It remains to verify the unique cyclic defect on every pure seven-circle.

For any seven integer marks, rotate the first mark to 0. The six nonzero fractional parts of \(15p_i/m\) can be replaced by their respective ranks divided by 7. This yields six integers \(7b_j+j\), \(j=1,\ldots,6\), on circumference 105, where \(b_j\in\{0,\ldots,14\}\) is the integer part belonging to fractional rank \(j\). Conversely each of the \(15^6\) choices of bins represents an open chamber. This replacement preserves the integer bins and fractional ordering of every submask when rebased at any of its own marks. Subtraction rotates the order of the fractional parts, and all bin borrows are determined by that order. Therefore every earlier threshold comparison with a third or fifth of the circumference and every five-digit table address stays the same. The seventh-affine min used only on the exceptional address may vary and will be handled analytically.

For every rooted chamber evaluate the seven deletion bits, retaining the positions calling the exceptional address as unspecified. The [independent integer checker](check_seven_wave_chambers.cpp) obtains the following exhaustive results.

| Unspecified bits | Rooted chamber count | Property of the other bits |
|---:|---:|---|
| 0 | 11,390,463 | Already exactly one defect |
| 1 | 154 | Either filling gives exactly one defect |
| 2 | 7 | The positions are consecutive deletions \(j,j+1\); all fillings except 11 give one defect; \(\lfloor15g_j/m\rfloor\le1\) |
| 7 | 1 | The normalized representative is the regular seven-gon |

To settle the two-bit case, let \(a\) be the full seven-mark minimizer of \(7s_i-im\) among marks unwrapped in cyclic order. Rebasing adds a common constant. Upon removing \(j\ne a\), the six-site projection starting at \(j+1\) gives the parity of its rank \([a-j-1]_7\). Since \(g_j<2m/15<m/7\), the score falls between \(j\) and \(j+1\), so \(a\ne j\). If \(a\ne j+1\) as well, the two projected bits differ. If \(a=j+1\), the first deletion projects to rank zero. Thus either actual filling avoids 11. In the all-seven case all deletions except possibly \(a\) agree with that same rank formula and alternate around the circle. Either remaining bit makes exactly one defect. This handles the entire central chamber, including configurations extremely close to the regular polygon. It completes the seven-point verification.

## Lifting and sharpness

The number of clockwise odd gaps in a nonempty mark set is odd. Erasing a mark merges two gaps and never increases the number of odd gaps. Thus the set with at most seven odd gaps is hereditary under every deletion preserving nonemptiness. Every admitted nonempty mask is primitive: a nontrivial repetition would divide both the circumference and its number 1, 3, 5, or 7 of odd gaps. On this hereditary domain all pure masks have at most seven marks and all one-even masks have at most eight. The [skeleton lifting theorem](skeleton-lifting.md) therefore supplies a rotation-equivariant selector with the correct parity after every nonwinner deletion, including masks with any number of even gaps. For a linear word, the circular closing gap increases the number of parity changes by one exactly when that number is even. Hence the visible domain is precisely the one defining \(H_7(n)\).

Within every included binary necklace this selector attains its odd-cycle upper bound. At a boundary necklace, hiding a mark that merges two odd gaps produces the two opposite bits of a boundary pair. Joins of touching pairs are independent by the [common-submask argument](prime-selector-five-runs.md#sharpness-of-the-induced-graph). Every admitted full necklace is primitive by the same argument as its mask. As in the [five-odd-gap count](prime-selector-five-table.md), cyclic lists with \(s\) decorated odd gaps contribute \([z^m]K^s/s\). The nine-odd-gap boundary pointed at a mark between two odd gaps contributes \([z^m]OK^8\) pairs. Dividing the sum over the two possible word completions gives the displayed formula. For the at-most-eight restriction the same selector still attains every constituent upper bound; the [bounded-descent count](descent-layers.md#counting-the-circles) gives the second display.

## Reproduction

The certificate has 759,375 uncompressed bytes, consisting entirely of zeros and ones, with SHA-256 `d0c285ab0b8e47e433fb11a7188342a0b651908ec8b6b0a00db57b9c6e98e071`. The checker reads this stream and verifies all 11,390,625 chambers directly without a solver or an assumption about how the table was generated. Compile it with assertions enabled.

```sh
c++ -O3 -std=c++17 investigation/check_seven_wave_chambers.cpp -o /tmp/check-seven-wave-chambers
gzip -dc investigation/seven-wave-chambers.bin.gz | /tmp/check-seven-wave-chambers
python3 investigation/seven_wave_selector.py
python3 investigation/check_seven_wave_counts.py
```

The [physical evaluator](seven_wave_selector.py) implements the rule and the general lift. Its test checks every single-mark nonwinner deletion and an arbitrary rotation on sampled physical masks at prime and composite circumferences. The sampled masks included 37-mark examples. The proof of universality is the exact chamber verification and the exceptional-cell argument above.

The [count verifier](check_seven_wave_counts.py) reads bits of the linear word or rooted circular word in sequence, tracking the first and last descent parities and their internal changes. It independently counts the admitted graph vertices and primitive full necklaces at every admissible even order through 150, and compares both counts with the displayed series.
