# Any number of descents with at most one parity change

For an $n$-letter binary word, list the one-based positions where 10 begins. Let $H_n$ be the induced de Bruijn graph on the words for which the parities in this list change at most once. The empty list is allowed. Setting $n=2h\ge4$, the vertex count and independence numbers are

$$
|V(H_n)|=2h+1+(8h-5)3^{h-2},\qquad
\alpha_{\rm simple}=h+1+4(h-1)3^{h-2},\qquad
\alpha_{\rm loop}=h+4(h-1)3^{h-2}.
$$

In particular, the deficit from half of the vertex count in the simple graph is $(3^{h-1}-1)/2$. There is no bound on the number of descents other than the word length. For example, every word whose descents all start at even positions belongs to the induced graph. The formula also covers the distinct orders of even and odd parities in the list.

**Construction.** On a word with a descent, select it when its first descent starts at an even position. For nondecreasing words select an even number of leading zeros in the simple graph and an odd number when loops are retained. On the full graph these choices already give an independent set: a shift from a selected word with a descent moves its first descent to an odd position, and a shift from a nondecreasing word either changes the leading-zero parity, gives a descent at position $n-1$, or is a constant self-loop.

**Upper bound.** Every word lies on its two completed $(n+1)$-circles, counted once per distinct rooted completion. Any shift-neighbors are consecutive on such a circle. It suffices to check that the construction selects a maximum allowable set on every circle in its primitive period. Both constant circles and circles with one descent have already been checked by [the bounded-descent formula](descent-layers.md#two-descents).

For a circle with at least two descent starts, write $s$ for the number of odd cyclic gaps between consecutive descent starts on the full circle of length $n+1$. It is odd. Omitting a bit outside the endpoints of the descents leaves all marks and removes the enclosing gap from the list of spacings. The number of changes of position parity in the linear list is $s$ less the parity of that gap. Omitting either endpoint of a descent removes that mark, and both gaps incident to it become part of the enclosing gap. In that case the number of changes is $s$ less the sum of the two incident gap parities.

If $s=1$, all omissions are admitted. For a gap of length $d$ the first descent positions run through $d,d-1,\ldots,1$ on the omissions starting at one descent and ending just before the next. The construction selects $\lfloor d/2\rfloor$ of these, totaling $h$ on the circle. The circle is primitive since a repetition factor would divide $s=1$.

If $s=3$, only omissions of a descent endpoint with odd gaps on both sides are admitted. These endpoints form disjoint edges even as an induced subgraph of the circular adjacency graph: two eligible consecutive descents are separated by an odd gap of length at least three. The first-descent positions of the two omissions are consecutive, so exactly one endpoint is selected on every edge. The permitted pairs and their memberships repeat with the underlying word; counting in the primitive period gives the same sharpness. In the special case of a triple repetition of a one-descent primitive word, an eligible pair descends to two distinct adjacent positions because the primitive period is odd and at least three. For $s\ge5$ no omission gives an admitted word. This proves the upper bound in both loop conventions.

**Failure to extend this particular optimum.** At every even $n\ge8$, no full sharp set can keep all memberships of this first-descent rule on $H_n$. For $m>9$ make a circle with three descents at successive distances $3,3,m-6$; their spacings make the circle primitive. For $m=9$, use all three distances equal to three but choose unequal locations for the ascents in the three gaps. The circle is again primitive. Omitting the first site of any descent leaves a word of $H_n$ whose first descent position is the following odd gap length, so these three marked omissions are all unselected. Each of the three odd-length arcs between marks then needs an equal-membership edge. A sharp full set has exactly one such edge on that circle. This proves the failure for these memberships, without excluding other maximum independent sets of $H_n$ as starting points.

The same argument forces a distinct additional selected word from each primitive circle with three odd inter-descent gaps. The word obtained by omitting a descent start starts with zero; appending the omitted one recovers its rooted completion, so it belongs to only one such circle in this role. Write the three odd gaps as $2x+1,2y+1,2z+1$ with $x+y+z=h-1$ and all three variables positive. There are $8xyz$ choices of the three ascents. Summing over ordered triples gives $8\binom{h+1}{5}$, using the cube of $t/(1-t)^2$. A nonprimitive decorated triple has all gaps equal and all three ascent locations equal. This removes $2(h-1)/3$ ordered triples when $3\mid h-1$ and none otherwise. Each remaining necklace is counted from its three descents. Consequently any sharp full set must add at least
$$
\frac{8\binom{h+1}{5}-[3\mid h-1]\cdot 2(h-1)/3}{3}
$$
distinct previously unselected words of $H_n$. All these words have exactly two linear descents. The bound is conditional on a sharp full set existing.

**Count.** For nonempty descent list $p_1<\cdots<p_t$, put $p=p_1$, $r=n-p_t$, $d_j=p_{j+1}-p_j$. There are precisely $pr\prod_j(d_j-1)$ lifts to binary words: there are $p$ choices for the nondecreasing prefix ending in one, $r$ choices for the nondecreasing suffix starting in zero, and $d_j-1$ possible ascent locations in each internal gap. At most one internal gap is odd. With $z$ marking word length write
$$
E=\frac{z^2(1+z^2)}{(1-z^2)^2},\qquad
O=\frac{2z^3}{(1-z^2)^2},\qquad
K=\frac1{1-E}+\frac O{(1-E)^2}.
$$
Here $E,O$ count one weighted even or odd gap, and $K$ counts the allowed lists of gaps. Each boundary contributes $P=z/(1-z)^2$, or $P_e=2z^2/(1-z^2)^2$ when its length must be even. Keeping even powers in $P^2K$ gives $w(1+5w)/(1-3w)^2$ for the nondecreasing-excluded vertex count, where $w=z^2$. Keeping even powers in $P_e P K$ gives $4w^2/(1-3w)^2$ for the selected words with a descent. Add the $2h+1$ nondecreasing words and their $h+1$ or $h$ selections to get the displayed formulas.

[Direct graph and count verifier](check_descent_parity_runs.py)
