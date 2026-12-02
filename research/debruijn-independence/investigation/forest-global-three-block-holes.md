# Full binary optimum while avoiding every forbidden three-block phase

At circumferences 9, 15 and 21, one can attain the unrestricted binary necklace upper bound in both graph conventions while using none of the forbidden three-block phases. In particular at word length 20 the simple certificate includes 499,319 vertices and its loop-retained partner 499,318 vertices. They use exactly one endpoint of every one of the 8,064 prohibited $00$ pairs. The earlier order-20 simple certificate uses 25 of the prohibited phases. The distinction is the additional representation of the chosen hole on *every* full-period necklace through the locally ranked three-block construction. The optimum cardinalities at these orders were already known. [Exact characterization of allowable holes](forest-three-block-forbidden-holes.md)

| Circumference | Simple | Loops retained | Forbidden pairs avoided | Simple membership |
| ---: | ---: | ---: | ---: | --- |
| 9 | 114 | 113 | 24 | [Bitmap](forest-three-block-global-9.bits.gz) |
| 15 | 7,645 | 7,644 | 480 | [Bitmap](forest-three-block-global-15.bits.gz) |
| 21 | 499,319 | 499,318 | 8,064 | [Bitmap](forest-three-block-global-21.bits.gz) |

The first two bitmaps have a stronger property. On every length-$2p$ frame of even primitive period they alternate all the way around, including edges that are not among the prescribed forbidden pairs. The selected frame phase is determined by the sign of $\sum_j(-1)^jZ_j$ whenever this sum is nonzero. On zero-sum even frames the orientation may vary. Here each rooted frame $Z$ represents the binary window formed by appending its first $p-1$ bits. These full-graph witnesses allow different three-block alignments on overlapping necklaces.

The [independent checker](check_global_three_block_holes.py) verifies the unrestricted necklace bound via Burnside's formula, all shifts of the selected words, every forbidden pair, the extra frame property where stated, and the complete loop-retained certificate obtained by a monotone rail toggle. Each bitmap stores word $w$ in bit $w\bmod8$ of byte $\lfloor w/8\rfloor$. The full 21-site bitmap compresses to 28,628 bytes.

For any larger odd $p$, the extra restriction still changes the unrestricted optimum by at most $O(2^{2p})$ vertices. Orient all even $2p$-periodic frames alternately, giving an independent set $K$ of at most $2^{2p-1}$ words containing exactly one end of each forbidden edge. From any independent set keep its members outside $K$ which have no neighbor in $K$, and include $K$. At most $4|K|$ old memberships can be removed since the graph has maximum degree four. This is exponentially smaller than $2^{3p}/p^k$ for every fixed $k$. It leaves exact equality at arbitrary $p$ unresolved.

A second order-20 construction also satisfies the stronger full-frame condition previously verified at circumferences 9 and 15. Its simple and loop-retained sharp solutions alternate on every even-period 14-bit frame, and every nonzero alternating frame sum has its prescribed sign. The high-bit monotone rail transfers between conventions. This distinct bitmap was checked on all 1,048,576 binary words by the same verifier. [Fourier-oriented full-frame order-20 certificate](forest-full-frame-21.bits.gz)
