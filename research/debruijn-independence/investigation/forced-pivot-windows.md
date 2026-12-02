# Lower levels force a true zero pivot on every long-gap upper mask

Suppose the pure skeleton choices below odd size $k\ge5$ are mutually compatible at prime circumference $m$. For any pure $k$-mask $P$ with a gap greater than $m/3$, some adjacent-pair contraction has an active lower phase. It therefore forces a particular upper phase to zero. The resulting pivot comes from the actual lower choices and cannot remove a valid extension of those choices. This differs from fixing an upper pivot by a geometric rule independently of the lower assignments.

Write the marks of $P$ in clockwise order. A window of odd length $\ell<k$ consists of $\ell$ consecutive sites in that order. It is pure because its closing gap merges an odd number $k-\ell+1$ of the original odd gaps. Root the window at its first site. There are $k$ physical windows of each size. Use the same equivariant lower choices as on the full physical circle.

**Sliding-window lemma.** If the winner of every length-$\ell$ window, $\ell\ge3$ odd, has even rank, then all the winners are their windows' first sites, or all are their windows' last sites.

Indeed the windows starting at $i$ and $i+1$ share $\ell-1$ sites. In their common part the gap from $i+\ell-1$ to $i+1$ is even. The two windows insert either $i$ or $i+\ell$ within this common gap. All four split pieces are odd and at least three. If the first window's winner has even nonzero rank, its phase at its second site $i+1$ is one. The transfer conflict excludes the phase at the second window's inserted site $i+\ell$, its last site. For an even winner rank $u$ this phase is $[u-(\ell-1)]_\ell\bmod2$ and vanishes only if $u=\ell-1$. Thus the occurrence of any nonzero even rank propagates last ranks around the circle. Otherwise all ranks were zero.

Now assume that no contraction from $P$ forces a zero. Its $(k-2)$-windows then all have even winner ranks. By the lemma they make one of the two unanimous end choices. More generally, assume the $\ell$-windows with $\ell\ge5$ have the same end choice. In the first-end case erase the last two sites of each window: the phase at its last site is one, so the first phase of the surviving $(\ell-2)$-window must be zero. In the last-end case erase the first two sites: the upper phase at rank 1 is one, and the result is the same lower constraint. These contractions cover all $(\ell-2)$-windows. Consequently their winning ranks are all even, and the lemma again gives a unanimous end choice. Iterating proves that **all** sliding odd sizes $3,5,\ldots,k-2$ elect ends unanimously within each size.

The [triple rigidity theorem](affine-quintuple-density.md) gives one global affine orientation on all pure triples. Take the minimum orientation; reflection gives the other. Unanimous first ends on the consecutive triples would require $3g_i-m>0$ for every physical upper gap, by comparing the first and second affine scores. This is impossible for $k\ge5$ and total gap sum $m$. Unanimous last ends require $3g_{i+1}-m<0$ on every triple by comparing its second and third scores. Therefore every gap of $P$ is below $m/3$. This proves the assertion by contraposition.

The argument also explains why same-size transfers between pivot-free classes preserve their unanimous end orientation. After moving a site within its neighbors, erase that site and its clockwise successor in both classes. The resulting $(k-2)$-window has the same first and last sites on both circles. Its chosen end cannot change.

In particular, after fixing compatible lower choices, one may specify any proposed leaders on the short-gap upper family (every gap below $m/3$). Extending those leaders to all remaining pure $k$-masks at that layer is then exactly a binary satisfiability problem. Use a forced zero as the pivot in each remaining upper class; the other forced zeros and the same-size gap transfers are binary as well. This does not assert that every proposed short-gap assignment extends.

## Interlacing of the forced sites

For each odd window length $\ell$, let $X_\ell$ be the set of indices at which the winning rank of that window is odd, measured from the window's first site. Its members cannot be adjacent: for successive windows, the phase at the first site's insertion in the earlier window conflicts with the phase at the first common site in the later window. Thus two successive odd ranks would violate a same-size transfer.

For $5\le\ell<k$, let $a,b$ be consecutive members of $X_{\ell-2}$, unwrapped in clockwise order. If there are at least two such members, there must be an element of $X_\ell$ in $[a,b-2]$. In particular
$$
|X_3|\le |X_5|\le\cdots\le |X_{k-2}|.
$$

To prove the interval statement, consider any ordinary interval $[A,B]$ containing no member of $X_\ell$. Its winning ranks are even. By the transfer argument above their list consists of zero or more first ranks, at most one intermediate even rank, then zero or more last ranks. For a window starting at $i$, if its winner is even and is not last, its phase at the last site is one: deleting the last two sites forces $i\notin X_{\ell-2}$. If its winner is even and is not first, its phase at the second site is one: deleting the first two forces $i+2\notin X_{\ell-2}$.

These restrictions leave at most two **adjacent** possible members of $X_{\ell-2}$ in the expanded interval $[A,B+2]$. For example, if the last first-rank window is at $t$ and the next window already elects the last rank, only $t+1,t+2$ can remain. An intermediate even rank eliminates one more position. If all ranks on the interval are first, only the final two positions can remain; if all are last, only the initial two can remain. Since the lower flags are nonadjacent, at most one is present. Applied to $[a,b-2]$ this proves the claim. The intervals attached to successive lower flags are disjoint, establishing the cardinality bound. If there is only one lower flag the earlier all-even descent proves there is at least one upper flag.

With affine-minimum triples, $X_3$ records precisely the clockwise transitions from a gap below $m/3$ to one above $m/3$. In particular two nonconsecutive long gaps supply two distinct forced sites at every higher sliding level. The [direct replay](check_forced_pivot_windows.py) checks the interval statement on actual three-, five-, and seven-site window leaders using a compatible, previously verified selector.

## The end-deletion strip has no further obstruction

Fix the physical circle of $k$ labeled sites and consecutive window sizes $\ell-2,\ell$, with $5\le\ell<k$. Keep only transfers between successive $\ell$-windows and contractions which erase the first pair or the last pair of one such window. For this strip the interlacing test is exact. Write $L=X_{\ell-2}$ for the given lower flags and $H$ for the desired upper flags. The lower winners are already fixed. Then upper winner ranks exist if and only if:

* $H$ is independent in the cyclic index order.
* If $H$ is empty, $L$ is empty as well.
* Otherwise, for every maximal zero run $[A,B]$ of $H$, the interval $[A,B+2]$ contains at most one lower flag. Read the indices in cyclic order, retaining multiplicity if an expanded interval repeats an index.

Necessity is the preceding argument. For sufficiency, use any odd winner rank at each flag of $H$. At an upper nonflag assign only the first or last window site. On a zero run whose expanded interval contains the single lower flag $c$, assign the first rank at indices below $c$ and the last rank from $c$ onward. If $c$ occurs just after the run this gives only first ranks. If no lower flag occurs choose all first ranks. If $H=L=\varnothing$ use first ranks throughout.

The two possible transfer conflicts between successive upper windows are exactly simultaneous odd ranks, or an even nonfirst rank followed by an even nonlast rank. The construction prevents both. The lower flag $c$ can forbid choosing first at $c$ by last-pair deletion, and can forbid choosing last at $c-2$ by first-pair deletion. The construction meets both requirements. These are the only two end-deletion cross constraints. In particular taking $H=L$ always extends this strip: one may choose rank 1 at the lower flag indices and rank 0 elsewhere. Gluing the strips for different ambient circles, and satisfying interior erasures, are further requirements of the actual skeleton.
