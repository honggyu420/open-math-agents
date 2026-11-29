# The weight-one defect is forced to an endpoint

Let $n=2h\ge4$ and suppose an independent set reaches the binary simple-graph necklace bound. Write $E_j=0^{j-1}10^{n-j}$ for the word whose one is in position $j$. **Exactly one of $E_2,E_{n-1}$ is selected.** In fact the weight-one necklace has only two possible sharp patterns, interchanged by reversal. The threshold in the [alternating-orientation theorem](alternating-orientation.md) is consequently $k_0=1$ at every even order. Its orientation determines one selected and one excluded word at every weight from 1 to $n-1$, using complementation above the middle.

In a sharp nonconstant necklace of length $m=n+1$, the membership bits on successive omissions alternate except for one edge joining two unselected positions. On any proper arc of length $t$, if the two endpoint memberships differ by $t\bmod2$, that arc alternates throughout. Otherwise it contains the unique defect and its complementary arc alternates throughout. We also use that every word made by doubling individual bits is selected. A nonconstant word with its interior made of doubled bits is excluded, because appending a duplicate of its last bit after a shift gives a distinct paired successor. [Necklace bound](../README.md#why-the-upper-bound-certifies-optimality) · [Paired-word theorem](../paired-words.md)

Index the positions of $10^n$ from $0$ through $n$, with the one at zero. Omitting position zero gives the selected constant $0^n$. Omitting $j>0$ gives $E_{n-j+1}$. Let $p,p+1$ be the two consecutive unselected omissions. Then $1\le p\le n-1$ is odd. The selected omissions occur at even indices through $p$ and at odd indices after $p$. Reversal exchanges $p$ with $n-p$, so it suffices to exclude odd $3\le p\le n/2$.

## The central case

If $n=2p$, consider the circle $1\,0^{p-1}\,1\,0^p$. The omissions at its two ones give $E_p,E_{p+1}$, both unselected. The arc between them through the $p$ zeros has even length $p+1$, so it alternates. Omitting the first and last zero of that run therefore gives two selected words, $(0^{p-1}1)^2$ and $(10^{p-1})^2$. They are distinct shift-neighbors, which is impossible.

## The two rows of circles

Now take $3\le p<n/2$ and put $e=p-1$, $o=p$. For $b=e$ or $o$ consider
$$
C(b,c)=1\,0^b\,1^c\,0^d,\qquad d=n-b-c,\quad c,d\ge1.
$$
Each has full period. A proper repetition would repeat its two one-runs twice, impossible at odd length. Denote five omission memberships as follows.

| Bit omitted | Membership |
| --- | --- |
| Initial singleton one | $F(b,c)$ |
| Last zero before the $c$ ones | $P(b,c)$ |
| First and last of the $c$ ones | $U(b,c),V(b,c)$ |
| First zero after the $c$ ones | $Q(b,c)$ |

Omitting the last two named boundary bits in different circles gives the same linear word whenever the indices exist. In particular,
$$
Q(b,c)=V(b,c+1),\qquad P(o,c)=U(e,c+1).
$$
The first word is $0^{d-1}1\,0^b1^c$ on row $b$. The second is $1^c0^d1\,0^{o-1}$ on row $o$.

**Initialization.** At $c=1$ the two omissions $F,V$ are from the weight-one necklace, at its indices $n-b$ and $b+1$, respectively. They have memberships $(0,0)$ on row $e$ and $(1,0)$ on row $o$. The forward arc $F$ to $V$ has length $b+1$, odd on row $e$ and even on row $o$. On each row it contains the unique defect. The next position $Q$ therefore has membership 1. The first overlap identity gives $V(e,2)=V(o,2)=1$.

**Even $c$.** The $F$ window is $0^b1^c0^d$. On row $e$ all runs are even, so $F=1$. On row $o$ the outer runs are odd and the interior is paired, so $F=0$. When $V=1$ on either row, the arc $F$ to $V$ of length $b+c$ alternates throughout. On row $e$ its endpoints are both 1 at even distance; on row $o$ they are 0 and 1 at odd distance. Hence $P=1$ and $U=0$ on either row. Also $Q=0$ because it neighbors the selected $V$.

**Odd $c$ and the induction.** Suppose the even step holds on both rows at $c-1$, with $c\ge3$ odd. On row $e$ the two overlap identities give $U(e,c)=1$ and $V(e,c)=0$. They are $c-1$ edges apart, so the defect is between them inside the run of ones. Thus $Q(e,c)=1$.

If $c<n-p$, this supplies $V(e,c+1)=1$, and the even step on row $e$ gives $U(e,c+1)=0$. Therefore $P(o,c)=0$ by the diagonal overlap. We also have $V(o,c)=0$ from the even step at $c-1$. The arc $P$ to $V$ has odd length $c$ and equal endpoints, so it contains the defect. Thus $Q(o,c)=1$, providing $V(o,c+1)=1$ as well. This proves the even step on both rows at $c+1$.

At the last odd index $c=n-p$, row $e$ has $d=1$. The induction still gives $Q(e,c)=1$. But this omission gives $1\,0^e1^c$, whose interior $0^e1^{c-1}$ is paired. The word is nonconstant and therefore excluded. This contradiction disposes of every interior $p$.

## The first matching position

The two remaining indices are $p=1$ and $p=n-1$. For $p=1$, the consecutive unselected weight-one windows are $E_n,E_{n-1}$, and $E_2$ is selected. The reverse pattern has $E_1,E_2$ as its unselected pair. In each case other unselected weight-one windows occur singly between selected windows around the circle.

In the simple matching formulation the weight-one necklace uses exactly one equal-color arc. An isolated unselected interior window between two selected windows must run from color 1 to color 0, so cannot give that matching label. Neither $E_1$ nor $E_n$ can supply the match because its other endpoint is the unmatched adjacent-two-ones necklace; the constant word also goes to an unmatched necklace. Thus the first matching label has its single bit in position $n-1$ for $p=1$ and in position 2 for $p=n-1$. This strengthens the constraint obtained from the first two matching layers alone. [Matching criterion](necklace-matchings.md) · [Two-layer first-placement analysis](first-placement.md)

The [finite checker](check_first_endpoint.py) enumerates the legal defect positions on each circle used at each step, verifies the overlap words directly, and checks the final paired exclusion or shift conflict. For example, run `python3 investigation/check_first_endpoint.py 4 6 8 10 12 20 30 50` from the repository root.

## What the same argument forces at other weights

For odd $1\le t\le n-3$ and even $2\le c\le n-2$ put
$$
L_t=0\,1^t0^{n-t-1},\qquad R_t=\operatorname{rev}(L_t),\qquad
W_c=0^{n-c-1}10\,1^{c-1}.
$$
If $L_1$ is selected, **every $L_t$ is selected**. If $R_1$ is selected, every $R_t$ is selected. Moreover **each $W_c$ has exactly the membership of $L_1$**.

Use the same induction with $e=0,o=1$. At $b=0$ the initial singleton coalesces with the long one-run. Its index still specifies $F$, the next position specifies $U$, and the overlap identities stay valid. The proof uses $P$ only on row $o$. Every even row-$e$ value $V(0,c)=0^{n-c}1^c$ is a selected paired word. Thus, if any $V(1,c)=W_c$ is selected at an even $c$, the induction advances both rows to every larger even $c$ up to $n-2$. In each intervening odd row $b=1$, $P=V=0$ forces the defect on the arc from $P$ to $V$. The preceding singleton omission $F$ is just one step before $P$, outside that arc, hence has membership 1. This is $L_t$ for that odd index $t$.

When $L_1$ is selected, $F(1,1)=1$ and $V(1,1)=R_1=0$. The distance between them is two, so the defect lies between them. Thus $Q(1,1)=V(1,2)=1$, which starts the induction. Reversal gives the statement for $R_t$. When $L_1$ is absent, the bitwise-complemented set has the opposite alternating orientation and selects $(01)^20^{n-4}$ by the [nested orientation theorem](alternating-orientation.md). A successor of that selected word is $1010^{n-3}$, the complement of $W_{n-2}$. Consequently $W_{n-2}$ is absent in the original set. The upward implication for the even indices excludes all the $W_c$ in this case.

There is a further restriction on failures of the [straight transfer](rail-rigidity.md). Normalize to $L_1$ selected, let $J$ denote reverse complementation, and fix an odd $1\le b\le n-3$. At $c=1$ we have $F(b,1)=1,V(b,1)=0$ by the weight-one pattern. Their distance $b+1$ is even, so $V(b,2)=Q(b,1)=1$. At any subsequent odd $c$ with $V(b,c-1)=1$, adjacency gives $V(b,c)=0$. If $F(b,c)=0^b1^c0^{n-b-c}$ is selected, then the arc $F$ to $V$ has even length $b+c$ and opposite endpoints. Its complement alternates and gives $V(b,c+1)=Q(b,c)=1$.

The set $J(S)$ also has positive $L_1$ orientation, since $J$ fixes the two alternating words individually. If the above induction reaches $V(b,n-b-1)$ in $J(S)$, its reverse complement $0^{n-b-2}1^b01$ is selected in $S$. It neighbors $R_b$, forcing $R_b$ to be absent. In particular $R_{n-3}$ is absent since only initialization is needed. More generally, if $R_b$ is selected in $S$, some odd $3\le c\le n-b-2$ must have $0^b1^c0^{n-b-c}$ absent in $J(S)$. The [four-run induction](universal-straight-transfer.md) rules out a second selected near-boundary word at every interior weight.
