# An exact family at composite circle lengths

Let \(p,q\ge3\) be odd and \(n=pq-1\). Form a binary alphabet of \(L\) distinct blocks, each of length \(p\), with the following properties.

* Every block starts in 0 and ends in 1.
* Distinct blocks differ in at least two coordinates.
* In all circular concatenations of \(q\) blocks, a substring of length \(pq-2\) determines the block alignment. More precisely, any two occurrences of an identical substring begin at the same residue relative to the block boundaries.

Take the induced graph on **all** \(n\)-words that occur in those circular concatenations. Its number of vertices and its independence number are
\[
 |V|=pL^q,\qquad \alpha=\frac{pL^q-N_L(q)}2,
 \qquad N_L(q)=\frac1q\sum_{j=0}^{q-1}L^{\gcd(j,q)}.
\]
Both loop conventions agree here. The construction uses the [odd-order coloring](../odd-proof.md), as in the [simultaneous treatment of repeated descent masks](repeated-descent-fibers.md). The internal descents of different blocks may be arbitrarily different.

Indeed the alignment of an \(n\)-word is known. It displays every block completely except for one missing bit, and minimum distance two determines that bit uniquely. Thus the windows from the different block necklaces partition the vertices. A primitive decoration period \(e\mid q\) gives a binary period \(pe\), since alignment is determined by any common substring of length \(pq-2\). Each such circle has at most \((pe-1)/2\) selected windows. Summing \(e\) counts all \(L^q\) linear decoration words and gives the displayed bounds. The code need not have distance three: different circles can have additional shift edges between them.

To attain the bound, write \(c_j\) for the odd-order coloring of the \(q-1\) letters in all blocks except block \(j\), read in order starting at the following block. Around a decoration necklace of primitive period \(e\), the colors alternate except for one equal neighboring pair. This follows from the odd-order construction having exactly \((e-1)/2\) transitions from 0 to 1. For the single-letter alphabet one may simply set every \(c_j=0\).

Start with the \(p\) omissions in block \(j\) alternating \(c_j,1-c_j,\ldots,c_j\). When two consecutive blocks have boundary colors 1 and 1, change the last omission of the first of those blocks to zero. This leaves exactly one consecutive pair of zeros and no consecutive ones per binary period, including when \(e=1\).

It remains to check shifts that may go between different block necklaces. Two adjacent windows overlap in \(pq-2\) bits, so their alignments agree. If the two omitted sites lie in the same block, all other block letters agree, giving the same \(c_j\). The provisional bits are opposite, and a boundary correction only removes a selection. If the two omitted sites are separated by a block boundary, they are the last and first sites of consecutive blocks. Both of those bits are fixed by the alphabet. The common circular completion therefore agrees with both individually reconstructed concatenations. Independence follows from the within-circle check.

## Exponentially large explicit alphabets

For each odd \(p\ge9\) set \(k=\lceil\log_2(2p)\rceil\). Use the blocks starting with \(0^k1\) and ending in 1 that contain no other occurrence of \(0^k\). Within the free middle bits the fraction excluded is at most \(p2^{-k}\le1/2\) by a union bound. Keep the more numerous Hamming-weight parity, giving distance at least two and \(L\ge 2^{p-k-4}>2^p/(64p)\). In any concatenation the delimiter occurs exactly at the start of each block. The overlap length \(pq-2\) contains a whole delimiter, so alignment is determined. For fixed odd \(q\) this gives exactly solved induced graphs of size at least \(p(2^p/(64p))^q\), within a polynomial factor of the full binary vertex count along this family of orders. Completion on the remaining words is open.

The [finite checker](check_framed_blocks.py) tests both shifts in two explicit distance-two block examples.
