# Exact independence for three changes of descent parity at every even order

Let $H_3(n)$ be the induced binary de Bruijn graph on the length-$n$ words in which the one-based positions of successive descents $10$ change parity at most three times. A word can have arbitrarily many descents. Write $n=2h\ge2$, $m=n+1$, and let $\delta$ be one in the simple graph and zero when constant loops are retained. Put
$$
 K=\frac{2z^3}{1-3z^2},\qquad O=\frac{2z^3}{(1-z^2)^2}.
$$
If $m=3p$ with $p\ge3$, put $A=2\cdot3^{(p-3)/2}$, and otherwise put $A=0$. Then
$$
\alpha(H_3(n))=\delta+\frac12[z^m]\left\{h(K+K^3/3)+OK^4\right\}-\frac A6.
$$
The construction reaches the odd-cycle bound on every physical circle with one or three odd gaps between descents, including every decoration of every repeated mark pattern. It also reaches the induced boundary bound on every five-odd-gap circle. In particular it is sharp on all circles with at most four descents. The [earlier unique-score proof](prime-selector-three-runs.md) covers $3\nmid m$, and $m=3$ follows directly. We prove the remaining case $m=3p$, $p\ge3$ odd.

| Word length | Vertices in $H_3$ | Simple maximum |
| ---: | ---: | ---: |
| 8 | 256 | 114 |
| 14 | 16,368 | 7,639 |
| 20 | 1,009,200 | 481,148 |
| 32 | 2,845,158,000 | 1,383,163,766 |

## A rule that uses only the visible word

View the word as the clockwise string after a missing site $i$ on an $m$-site binary tape $X$. Index the sites modulo $m$. Write $[d]_m$ for the least nonnegative residue and set $h_a(i)=1-([a-i]_m\bmod 2)$. Mark each visible start of $10$, leaving the two bonds incident to $i$ unmarked. A block is a maximal list of marks separated by even gaps. Its terminal is its last mark before an odd gap. For a nonempty mark set, the number of blocks is odd. If the linear descent parities change $q$ times, the closing gap adds one odd gap precisely for even $q$. Hence the words of interest have either one or three visible blocks, or no visible marks.

Here is the comparison for two or three candidates in the same residue modulo $p$. The packet $I_t$ consists of the $p-1$ sites $t,\ldots,t+p-2$, with binary string $U_t$. Its validity bit is one exactly when there is no $10$ starting at an even offset $2,4,\ldots,p-3$ inside that string. Set $\beta_t=X[t+p-1]$.

* If there is only one candidate, take it. Otherwise discard the candidate, if any, whose packet contains $i$. The candidate packets are disjoint.
* Among those left, maximize the pair (validity bit, packet string), in lexicographic order. For a tie between two candidates, name them $x,y$ so $y=x+p$. Choose $x$ if $\beta_x=0$ and $y$ otherwise.
* If three candidates tie, use the same pair preferences around the three-cycle. When the tags are mixed there is a unique candidate beating both others. With three equal tags and three tied ranks there is no winner. In that case assign membership zero.

For three visible blocks, unwrap their three terminals $t_0,t_1,t_2$ in clockwise order and take as candidates all maximizers of $t_j-jp$. Rotating the start adds a common constant. Ties therefore have the required equal residues. For one visible block with terminal $e$, let $r$ be the first mark strictly farther than $p$ clockwise from $e$, counting $e$ itself at distance $m$. Use $r$, with one exception. If $y=e+p$ is marked and the comparison of $e,y$ chooses $y$, use $y$. With winner $a$, assign membership $h_a(i)$. Give membership zero to words with more than three changes. On words without descents select even weight in the simple convention and odd weight with the constant loops.

These bits are determined by the visible letters. Every packet read is visible. The only tag which could be hidden in a comparison is $\beta_x$ at $i=x+p-1$. Its comparison is between $x$ and $y=i+1$, and $h_x(i)=h_y(i)=0$. Reversing their comparison in a three-way tie leaves a third candidate that beats them both unchanged, or can only select one of these two or the zero fallback. For the one-block test the alternatives are $y$ and $r$; the marks after $y$ through $r$ are separated by even gaps, so $h_r(i)=h_y(i)$ here too. Thus even the value in the fallback is independent of the missing letter.

## The one-block circles

Use the [one-change contraction](one-odd-gap-contraction.md) and its [two-step shift criterion](one-gap-extension.md). To recall their hypotheses, each shared context with first descent odd, last descent even and one parity change has a first group ending at $x$ and a second group ending at $y$. The central decorated gap starts at $x$. An incoming word must have a label $z$, and an outgoing word must have $1-z$. With the same central gap, $z$ must be nonincreasing under forward shifts of two letters that retain that gap. Together with the usual homogeneous and monotone assignments, these conditions ensure independence at this layer and sharpness on every one-odd-gap circle.

Let $b=[y-x]_m$. The one-block quantile falls in the second group if $b>p$ and in the first if $b<p$. Thus $z=[b<p]$ off equality: on the incoming word $x$ is at even distance from the omission and the second group is at odd distance. On equality $y=x+p$ it gives $z=1$ exactly when the pair comparison prefers $x$. The successive incoming and outgoing omissions $i,i+1$ are in the arc after $y$ and before $x$, starting at an even distance from $y$. Neither is in $I_x$; both are inside $I_y$ or both are outside it since the packet has even length. Inside, $z=1$. Outside, both packets and the tie-breaking tag at $y-1$ lie in the shared context, so both words give the same $z$ and opposite memberships.

Under the allowed forward shifts $x$ stays fixed and the second group can only extend, so $b$ cannot decrease. While $b=p$ persists, $x,y$ stay fixed. The omissions progress by two from after $y$ towards $x$. Until leaving $I_y$ their label is one. Once outside, the two packets (from $x$ through $y-2$ and from $y$ through $y+p-2$) and the letter at $y-1$ remain in the common overlap of consecutive contexts, as long as $b=p$. Thus $z$ is nonincreasing. All homogeneous words have the required first-descent-even bit since every visible mark is at the same distance parity from the omission. This proves the one-block assertion, including singleton mark circles.

## The trace of a three-block comparison

Temporarily hold a three-block mark set fixed even at a site where a mark would actually be hidden. Evaluate the rule on this fixed set as the observation site runs around the tape. Call this its provisional trace. A unique affine maximum $a$ gives $h_a$ everywhere. This alternates except for $11$ at $a,a+1$, with zeros at $a-1,a+2$.

With two or more affine maximizers, use the ranks and tags on the entire tape to compare them before discarding a packet. Except when three ranks and tags all agree, this orders the candidates transitively: primary ranks order different groups and a mixed three-tag tournament has a source. Let $a$ be the first and $v$ the second. The provisional trace is $h_a$ off $I_a$ and $h_v$ on $I_a$. The latter alternates on that even-length interval. Both outside neighbors $a-1,a+p-1$ have $h_a=0$. Hence there is exactly one $00$ on the circumference. Its first site is $a-1$ if $v=a+p$, or $a+p-2$ if $v=a-p$.

In the remaining case the three terminals are spaced by $p$ and the equal strings $U_t$ together with their equal tags tile the tape, so the physical letters have period $p$. Inside each packet the two other contenders give the same alternating pattern in every block. At the last site of each $p$-block the fallback gives zero. Thus there is exactly one $00$ in each $p$-block, at one of the same two offsets relative to its terminal. On an actual three-odd-gap circle a repetition factor divides three. This is exactly the sharp trace on its primitive period. Conversely a tape repeating three times has three equal ranks and tags.

## Removing a hidden mark

At sites $j,j+1$ for a physical descent starting at $j$, the visible rule removes that mark. We first show that the two provisional values survive wherever $j$ is not the unique affine maximizer of the original mask.

Removing a nonterminal leaves all terminal scores unchanged. If $j$ is the terminal of a nonsingleton block, the new terminal has strictly smaller score. A losing terminal changes no maximum. A tied winning terminal $j$ is already suppressed at both observations since $j,j+1\in I_j$. After deletion the other maximizers constitute the entire new maximum set. Its comparison gives the same result at both sites.

If $j$ is a singleton, the two other blocks merge. In the new block order let the surviving prefix end at $u$ and the suffix end at $v$. Before deletion their order was prefix, $j$, suffix. Comparing the terminal scores of the two survivors favors the prefix exactly when $[u-v]_m>p$; equality gives $u=v+p$. On deleting $j$, the quantile measured from $v$ chooses a prefix mark on the same strict inequality. At equality it chooses the prefix precisely when the pair comparison prefers $u$. Any change between strict and weak quantiles within a fragment is immaterial since all its marks have the same parity as viewed from $j$, and also from $j+1$. If $j$ was tied with another maximizer it was already suppressed at both observations. Thus comparing just the surviving blocks before deletion gives precisely the actual bits there.

It remains to handle a unique affine winner $j$ when $j$ itself is hidden. Outside its two sites the preceding argument gives $h_j$. At its two sites it suffices to obtain complementary bits, because both outer neighbors are zero. If its block survives, the child still has three blocks. For a unique child maximum its stationary pattern alternates at $j,j+1$ since the removed mark is absent. With ties the only possible equal pair starts at $a-1$ or $a+p-2$ for a maximal terminal $a$, by the trace computation. The former would put a surviving mark adjacent to $j$. For the latter, $j$ lies at clockwise distance $p-2$ from $a$. If reinsertion extends $a$'s block, that distance must be even. If it extends a subsequent block, the affine score in that block has already lost at least $p$, more than the forward distance. If it is before $a$ in the same unwrapped block, it cannot replace its terminal. Thus it could not have become the unique maximum. This reasoning also applies to any of the three potential terminals in the repeated trace.

If the child has one block, use the prefix and suffix above. Only $u=v+p$ can make two quantile choices fall in different fragments. In that case unwrap the old endpoints in order $v,u,j$. For $j$ to beat both equally scoring survivors requires $j>v+2p$. Therefore both observation sites are outside the packets of $u,v$ (they also cannot reach $v$ across the wrap since marked sites are nonadjacent). The same pair wins at both sites. The quantile has the same fragment parity on both observations before applying the one-step flip, so the resulting two bits are complementary. This completes the proof of sharpness on every three-odd-gap physical circle.

## Five-gap boundary pairs

On a circle with five odd gaps the only omissions admitted to $H_3$ are $j,j+1$ at a mark $j$ bordered by two odd gaps. Different pairs are separated by at least one site since an odd descent gap has length at least three. Let $E$ be the three-block mask after deleting $j$. Its merged gap is even and both pieces made by $j$ were odd. The actual two values are the provisional trace for $E$ on the physical tape. We show that they alternate.

A near equal pair is impossible since $j$ is absent and not adjacent to any surviving mark. A far equal pair would have $j=a+p-2$ for a maximal terminal $a$. If $a+p$ is a terminal, a mark only two steps beyond $j$ contradicts its odd right gap of length at least three. This covers a three-way affine tie, including the fallback. Otherwise the trace computation forces a tied runner-up $a-p$. These two terminals, separated by $p$, are consecutive in block order: equality of the affine scores gives one change of block per $p$ of separation. The packet at $a-p$ is valid, because the first gap out of that terminal is odd and all other gaps through $a$ are even. All intervening marks have odd offset there; the extra physical mark $j$ is outside this packet.

Let $t$ be the last surviving mark before $j$. It lies strictly after $a$: the even gap being split cannot start at terminal $a$, whose following gap is odd. Since $j-a=p-2$ is odd and $j-t$ is odd and at least three, $t-a$ is even, between $2$ and $p-5$. Thus the actual descent at $t$ makes $I_a$ invalid. The valid runner-up would have beaten $a$, a contradiction. This proves the boundary assertion, also in the primitive period if the tape repeats. The validity bit matters: at $m=33$ the checker exhibits a five-mark tape where comparing the packet strings alone would give $00$ at an eligible pair.

With seven or more odd gaps no omission is admitted. Every shift between two words occurs at consecutive omissions on some binary tape. The preceding cases prove independence and meet each induced necklace upper bound simultaneously.

## Counting and reproduction

There are $d-1$ binary decorations of a gap of length $d$. The series $O$ counts a decorated odd gap, and $K$ counts an odd gap followed by any number of even gaps. One-odd-gap circles are primitive and their number is $[z^m]K$. Writing $Q=[z^m]K^3$, the ordered lists of three decorated blocks include $A=[z^p]K$ triples in which every block is identical. Hence there are $(Q-A)/3$ full-period three-odd-gap circles and $A$ of period $p$. Each full circle contributes $h$ and each short one contributes $(p-1)/2$ in its primitive period. This replaces the formal contribution $hQ/3$ by $hQ/3-A/3$. On the five-gap boundary the pointed count $[z^m]OK^4$ counts each eligible pair once in its primitive period. Finally each word has exactly two binary completions and the constant circles supply $2\delta$. Dividing by two gives the theorem. The same incidence count without the selection condition gives
$$
 |V(H_3(n))|=1+\tfrac12[z^m]\{m(K+K^3/3)+2OK^4\}.
$$

Run the [physical-word verifier](check_complete_three_blocks.py) from this directory:

```sh
python3 check_complete_three_blocks.py
```

It compares the two values obtained by filling each missing binary letter, checks actual shifts, exhausts all words and rotation classes for $m=9,15,21$, and tests targeted decorated tapes at $m=27,33,39,51,69$. The all-order conclusion rests on the construction and deletion argument above. A [five-descent obstruction](packet-five-boundary.md) quantifies how many of these decisions have to change to reach the unrestricted necklace bound.
