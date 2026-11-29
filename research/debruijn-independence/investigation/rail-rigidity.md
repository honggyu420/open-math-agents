# Every minimum-distance transfer is a straight path

Fix an even word length n≥2 and put m=n+1. Suppose S is a simple-graph independent set attaining the necklace upper bound, and T attains the loop-retained bound. The constants belong to S and are forbidden in T. Both sets select exactly (d−1)/2 of the successive n-windows on every nonconstant length-m necklace of primitive period d. Let X be their symmetric difference.

**Theorem.** X contains a simple path of shift-neighbors from 0ⁿ to 1ⁿ. In particular |X|≥n+1. Equality holds precisely when X is one of the two chains

    {1ᵗ0ⁿ⁻ᵗ : 0≤t≤n},        {0ⁿ⁻ᵗ1ᵗ : 0≤t≤n}.

If neither straight flip works for S, every sharp loop-retained set has distance at least n+3 from S.

**Proof.** On a nonconstant necklace, a maximum independent pattern alternates except for a unique adjacent pair of zeros. For two such patterns their disagreement set, if nonempty, is one contiguous even arc in the cycle. Indeed, whether the bits agree changes exactly at the two distinct zero-pair edges. If the zero-pair edges coincide the patterns coincide. On the disagreement arc the old and new membership alternate, and its length is even because the patterns have equal cardinality. Pair its vertices successively from its beginning. These pairs are edges between adjacent n-windows, and each changed vertex on this necklace appears in exactly one pair.

Collect these pairs from all nonconstant necklaces. Every nonconstant word x has two completions x0 and x1, in different necklaces since their weights differ. Within the primitive period of a completion, x occurs just once because its n-window and weight determine the omitted bit and hence the full rotation. Thus every nonconstant vertex of X has degree two in the resulting multigraph. Each changed constant has degree one, since just one of its two completions is nonconstant. There is a path component joining the two constants, while any other components are cycles. All its edges join shift-neighbors whose memberships in S are opposite.

A shift changes Hamming weight by at most one, so the path has at least n edges. If |X|=n+1, it uses every vertex of X and gains one 1 at every step. Once the first shift appends a 1 on the right, a shift back the other way would drop that rightmost 1 and cannot gain weight. Inductively the only possible words are 0ⁿ⁻ᵗ1ᵗ. A first insertion on the left forces 1ᵗ0ⁿ⁻ᵗ instead. Each of these chains has n+1 words. Since |S|−|T|=1, |X| is odd, giving the n+3 conclusion.

## Reading the two flip tests from two-block necklaces

This gives a test for a fixed sharp S using only the necklaces 1ˢ0ᵐ⁻ˢ, 1≤s≤m−1. Number positions in each of the two runs in their forward reading direction. Read an n-window by omitting a position and starting at the position just after it.

The descending flip 1ᵗ0ⁿ⁻ᵗ works if and only if the following two statements hold:

- In each even one-run, the unique consecutive-zero membership pair occurs at omissions 1 and 2.
- In each even zero-run of length L, it occurs at omissions L−1 and L.

The other flip interchanges first and last in both tests. Runs of length two satisfy either test automatically.

**Proof.** The paired-word theorem selects every word formed by duplicating each letter of a half-word. A nonconstant word whose interior is paired in the shifted alignment is absent because it has a distinct paired neighbor. In the odd-length run of a two-block necklace, omitting an odd-numbered position leaves even lengths on both sides of the omitted symbol, hence gives a paired window. The resulting membership sequence is alternating on the odd run, with both its endpoints selected. In particular the neighboring first and last omissions in the even run are both absent. The cycle's unique consecutive-zero pair must occur at (1,2), (3,4), … or (L−1,L) within this even run.

The descending chain already alternates in S. Its even-weight words are paired, and its odd-weight words have shifted paired interiors. At odd t the new member 1ᵗ0ⁿ⁻ᵗ has two off-chain neighbors to exclude. The off-chain successor 1ᵗ⁻¹0ⁿ⁻ᵗ1 is obtained by omitting the second 1 in the one-run of 1ᵗ⁺¹0ⁿ⁻ᵗ. The off-chain predecessor 01ᵗ0ⁿ⁻ᵗ⁻¹ is obtained by omitting the penultimate zero in the zero-run of 1ᵗ0ᵐ⁻ᵗ. Both words are outside the descending chain, including at t=1 and t=n−1; they may coincide when n=2. The second position in an even run is absent exactly when the zero pair is the first pair, and the penultimate position is absent exactly when it is the last pair. Varying odd t from 1 to n−1 tests every even one-run and every even zero-run once. Reversing words proves the other orientation. The resulting transfer removes both constant words and reduces size by one, hence attains the loop-retained bound whenever its independence test passes.

The [four-run theorem](universal-straight-transfer.md) supplies one of these orientations for every sharp simple set.

**Uniqueness.** For $n\ge4$ at most one straight flip works for a sharp simple set. The even zero-run of the one-hot necklace has length $n$, and its first and last pairs are distinct. Conversely a sharp loop-retained set cannot have two straight simple partners. It would have to select both $10^{n-1}$ and $0^{n-1}1$, which are distinct shift-neighbors. Hence links of distance $n+1$ form a matching between the two families of sharp sets at every even order at least four. Every sharp simple set has such a partner. Some sharp loop-retained sets have none. [Order-16 example](../loop-transfer.md#the-map-need-not-be-onto)

## Exchange of components

For a fixed sharp input pair $S,T$, consider the sets that agree with them wherever the inputs have the same membership. Call these sets hybrids. All sharp hybrids in either convention can be found from a directed graph on the pairing components just constructed. This closure argument is related to the [classical partial-order description of minimum cuts](https://doi.org/10.1007/BFb0120902).

Each paired edge joins one $S$-only word to one $T$-only word. A sharp hybrid contains exactly one endpoint. Indeed the pair is an adjacent pair of vertices, and on each nonconstant necklace a sharp hybrid needs the same cardinality as the two inputs. Its common vertices are fixed, and each pair contributes at most one. Following these equations along each pairing component forces one choice for the whole component, either its $S$ membership or its $T$ membership.

For any two shift-neighbors $u\in S\setminus T$ and $v\in T\setminus S$, place a directed edge from the component of $v$ to the component of $u$. A collection of components may use their $T$ phase precisely when it is closed under forward edges: the $T$ choice at $v$ prevents choosing the $S$ phase at $u$. These implications account for every non-loop conflict. The common selected vertices already coexist with either input. Every cycle component has equal counts in both phases. The path component $P$ has one extra vertex in its $S$ phase: its memberships alternate and both constant endpoints are $S$-only. Thus closed choices give exactly the required optimum, in the simple convention when $P$ is in its $S$ phase, and in the loop-retained convention when $P$ is in its $T$ phase.

It follows that the **minimum distance between a sharp simple hybrid and a sharp loop-retained hybrid** is the total number of words in the strongly connected component of $P$ in this directed graph. Any two such hybrids must differ there. To attain this lower bound put every strict descendant of that strongly connected component into its $T$ phase, leave all other components in their $S$ phase, and switch just the strongly connected component of $P$ to get the second hybrid. Both choices are forward closed. If the simple endpoint is instead held fixed to the original $S$, the exact minimum distance to a loop-retained hybrid is the total size of all components reachable from $P$.

The [component exchange checker](check_exchange.py) computes the two closest hybrids and verifies their cardinalities and both outgoing shifts. The publicly listed input pairs at orders 14, 16, 18 have distances 10,385, 22,761, 62,503, respectively. The minimum distances inside their three envelopes are 15, 17, 19. The reduction works without an input that specifies a straight path.
