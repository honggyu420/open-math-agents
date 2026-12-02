# The exact forbidden holes for three locally aligned blocks

Let $m=3p$ with $p\ge3$ odd. Take a binary circle of primitive period $m$ and prescribe the location of its single $00$ edge in a maximum independent window pattern. The three-block color rule allows any of the $p$ alignments, any order of the $(p-1)$-bit block prefixes, either tie convention on final bits, either inversion of the block colors and either endpoint for correcting $11$. All these choices may vary by necklace. Call the physical $00$ edge the *hole* in this note.

**Theorem.** Cut the circle into three consecutive length-$p$ blocks $A,B,C$ so that the proposed hole lies between the last site of $A$ and the first site of $B$. The prescribed phase is forbidden by the rule exactly if

$$ A=B,\qquad C\ne A,\qquad C_{p-1}=A_{p-1}. $$

For any fixed physical hole there are exactly $2^{2p-1}-2^p$ forbidden rooted circles, all of full primitive period. Consequently at most a $3p\,2^{-p-1}$ fraction of all $3p$-bit words are full-period words with at least one forbidden hole. This follows by a union bound over the $3p$ choices. Words of smaller period require separate handling since the block expansion can have the wrong period. This is a local representability statement. A global independent set still needs the chosen phases to agree on any common window.

## Where the equal block colors can occur

Write $L,R,T$ for three consecutive blocks adjacent to a proposed block boundary, and $P_L,P_R,P_T$ for their prefixes obtained by removing their last bits. The two boundary colors compare $P_R$ to $P_T$ and $P_T$ to $P_L$, in that order. Equal comparisons use the next block's final bit or its complement, with the same tie convention on this necklace. If $P_L\ne P_R$, a rank can put a distinct $P_T$ between them, giving two equal comparison signs. When $P_T$ equals an endpoint, the tie convention can instead match the other comparison. If $P_L=P_R\ne P_T$, the two comparison signs are necessarily opposite. When all prefixes coincide, the two colors agree exactly when the final bits of $R,T$ coincide.

An equal pair of block colors allows a hole on its boundary by arranging both colors to be zero. It also allows a hole one site on either side by making both colors one and applying the chosen endpoint correction. These are the only possibilities, since away from the sole equal boundary the colors alternate within and between blocks.

Let $i$ be the last site of $A$. If all three candidate boundaries $b=i-1,i,i+1$ fail, their left and right prefixes all agree pairwise. For each $b$ this means $x_t=x_{t+p}$ for $b-p+1\le t\le b-1$. The three intervals cover $i-p\le t\le i$. This is exactly $A=B$ and $C_{p-1}=A_{p-1}$. Full period implies $C\ne A$.

Conversely suppose these three conditions hold. At the central boundary all prefixes cannot coincide since the blocks already have equal final bits but $A\ne C$. At $b=i-1$, equality of all prefixes is possible only when $C$ differs from $A$ solely at their penultimate bit. In that event the final bits of $R,T$ are respectively that bit in $A$ and in $C$, so the colors differ. Similarly at $b=i+1$, equality of all prefixes requires the only difference to be at the first bit. The final bits of $R,T$ at this alignment are that bit in $C$ and in $A$, so the colors differ again. In every other case the left and right prefixes agree while the third one differs. This proves impossibility.

There are $2^p$ choices of $A$, then $2^{p-1}-1$ for $C$. All are primitive. Otherwise a proper period $d$ of the odd length $3p$ would satisfy $d\le p$. The $d$-periodic circle agrees with the $p$-periodic repetition of $A$ for $2p\ge d+p$ consecutive sites. The $p$-periodic word therefore agrees with its translate by $d$ on a full $p$ sites, hence everywhere. Agreement on $d$ sites now gives identical full words, contrary to $C\ne A$.

## All forced pairs form paths

For an independent set, avoiding one of these holes requires exactly one of its two incident window words. All induced exclusive-or constraints have a simple graph. Write $A^-$ for $A$ without its last bit and $A^+$ for $A$ without its first. The forbidden edge above yields the directed pair

$$ AC A^-\ \longrightarrow\ A^+ C A. $$

The source identifies $A,C$ from its first $2p$ bits, so has at most one outgoing pair. The target identifies $A$ at its end and $C$ just before it, so has at most one incoming pair. The target also starts a forbidden pair exactly when $A_0=C_0$. Indeed its new first two blocks are $A^+C_0$ and $C^+A_0$, whose last bits must agree. When they do agree these blocks are the left rotations of $A,C$, and the new forbidden pair belongs to the same physical binary necklace. Following a path shifts the two blocks jointly, and within $p$ steps they meet a differing coordinate. Thus all components are finite paths on single primitive necklaces. Their own constraints are simultaneously satisfiable, with two alternating choices per nontrivial path. Other word identifications and shift exclusions remain part of global sharpness.

## One interval per affected necklace

Define a $p$-periodic backbone by taking the majority bit in each triple of physical sites separated by $p$. Let $S$ be the positions at which the word differs from this backbone. Each residue contains at most one such position. In the $A,A,C$ description, the condition for a forbidden hole is exactly that $S$ is nonempty and is contained in the first $p-1$ sites of the third block. If any hole is forbidden, $S$ therefore has a unique shortest containing circular interval of length $w\le p-1$. Uniqueness follows from the complementary gap of length greater than $2p$, and holds for a singleton as well. There are precisely $p-w$ consecutive choices of a length-$(p-1)$ interval covering $S$, giving one contiguous interval of forbidden holes on the necklace.

The number of necklaces with a given positive number $L$ of forbidden holes is $2^p$ for $L=p-1$, and $2^{2p-L-2}$ for $1\le L\le p-2$. Root at the start of the shortest interval. Its two endpoints must belong to $S$, with its $w-2$ interior bits unrestricted when $w\ge2$. The singleton case offers just one choice for $S$. Each backbone is an arbitrary $p$-bit word. Hence the total number of affected necklaces is exactly $2^{2p-2}$.

## An independent set meeting every forbidden pair

Every window in a forbidden pair has identical prefix and suffix of length $p-1$. All words with this border are in bijection with binary frames of length $2p$ by
$$ Z\longmapsto Z\,Z_{[0,p-1)}. $$
A de Bruijn shift that preserves the border has a unique possible appended bit, namely the next bit of the repeated frame. The induced subgraph on bordered words is therefore a union of ordinary frame-rotation cycles. For a forbidden pair the frame is $Z=AC$ with $A\ne C$. Its primitive period is even, since any odd divisor of $2p$ divides $p$ and would force $A=C$.

Select either alternating class on each even frame cycle and assign zero outside them. This is an independent set in the whole graph and includes exactly one endpoint of every forbidden pair, simultaneously. In particular all extra requirements imposed by the three-block rule can be met together with independence before imposing the sharp cardinalities on the rest of the graph. Each even cycle can choose its orientation freely.

The [exact checker](check_three_block_forbidden_holes.py) exhausts all local prefix rankings on each necklace for $p=3,5$. It recovers 24 and 480 forbidden rooted phases, respectively, and 16 and 256 affected necklaces. It also verifies that the order-14 simple certificate uses admissible holes on all full-period necklaces. [Order-14 certificate](../certificates/binary-14.bits)
