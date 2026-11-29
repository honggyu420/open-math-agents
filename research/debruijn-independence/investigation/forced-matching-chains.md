# Which matching decisions are fixed by the ordered paired words?

Let the even order be $n=2h\ge4$ and $m=n+1$. Work in the simple graph. Reverse an extremal witness if needed so that $(01)^h$ is selected. The [universal straight-transfer theorem](universal-straight-transfer.md) then supplies the selected words in

$$\mathcal O=\{00,01,11\}^h\setminus\{(00)^i(01)(11)^{h-i-1}:0\le i<h\}.$$

The [simple matching criterion](necklace-matchings.md) gives a context labeling $c$. Every selected nonconstant word has an ordinary tail labeled 0 and ordinary head labeled 1. A constant context has prescribed incoming color 0 and outgoing color 1. An $n$-word belongs to the matching precisely when its outgoing tail color equals its incoming head color.

**Proposition.** The words in $\mathcal O$ and the two split constant contexts specify $4\cdot3^{h-1}-2h$ context states. They directly fix $7\cdot3^{h-1}-2h-1$ matching labels by fixing both endpoint states. Exactly $2h-2$ of these labels belong to the matching.

**Proof.** Let $P$ be the prefixes of the nonconstant words in $\mathcal O$ and $Q$ their suffixes. They are disjoint, since selected nonconstant words cannot be consecutive. Neither contains a constant context. Before the omissions in $\mathcal O$, an order-preserving prefix consists of $h-1$ pairs and one bit, giving $2\cdot3^{h-1}$ possible prefixes. Apart from the constants, we lose precisely the $h-1$ prefixes consisting of a shorter exceptional word followed by 1. Their unique possible last bit is 1. The remaining full-length exception ends in 1 after an all-zero prefix, already accounted for as a constant context. Thus $|P|=2\cdot3^{h-1}-h-1$. Reverse-complement exchanges $P$ and $Q$, giving the context count.

A $P\to Q$ edge has all its aligned pairs ordered, since its prefix and suffix supply these inequalities on the first and last $h-1$ pairs respectively. A monotone exception has either a lost prefix or a constant prefix, while both constant words have split endpoints. All remaining possibilities are precisely the nonconstant words of $\mathcal O$, giving $3^h-h-2$ edges.

For a $Q\to P$ edge write the label as $azb$ with $|z|=n-2$. The aligned pairs of $z$ must all be ordered. Conversely, unless $z$ is constant or one of the $h-1$ shorter exceptions, any $a,b$ work: $az$ can be preceded by $a$ and $zb$ can be followed by $b$ to make ordered nonconstant words outside the exceptions. If $z$ is exceptional, the only viable endpoints are $a=1,b=0$: preceding $a=0$ forces a leading $00$ and leaves an exception, and following $b=1$ forces a final $11$ with the same failure. For $z=0^{n-2}$ only $a=b=1$ works, and for $z=1^{n-2}$ only $a=b=0$ works. This gives $4\cdot3^{h-1}-3h-3$ edges.

On a $P\to P$ edge the first $n-1$ bits are nondecreasing because the prefix/suffix inequalities alternate. The prefix is nonconstant, so it is $0^a1^{n-1-a}$ with $1\le a\le n-2$. As a $P$ context it must accept the suffix bit 1, and $a$ must be even to avoid a monotone exception. If the final bit of the edge were 1 then the head could extend only to a monotone exception, since $a-1$ is odd. If the final bit is 0 then the head can append 0, giving a valid ordered word ending in $00$. Therefore the $P\to P$ labels are exactly

$$0^a1^{n-1-a}0,\qquad a=2,4,\ldots,n-2.$$

Reverse-complement gives the $h-1$ $Q\to Q$ labels. These two families are the only matching edges between ordinary pinned states. Both loops and the four nonloop arrows incident to split constants have pinned endpoint states and lie outside the matching. For instance $0^{n-2}1\in P$ by appending 1, and $10^{n-2}\in Q$ by prepending 1. These observations handle all six by symmetry. Summing the four ordinary counts and six boundary labels gives the stated formula.

**The two compulsory chains.** Write $C_t=[1^t0^{m-t}]$ and $E_s=[1^{s-1}010^{m-s-1}]$ for $2\le s\le m-2$. The latter is the reversed second chain in the [Hersh–Schilling decomposition](necklace-minor.md). For odd $1\le t\le m-4$, completing $0^{m-t-2}1^t0$ with a 0 gives $C_t$ and with a 1 gives $E_{t+1}$. For even $4\le t\le m-1$, completing $1 0^{m-t}1^{t-2}$ with a 1 gives $C_t$ and with a 0 gives $E_{t-1}$. These labels cover every $E_s$ and each of the $C_t$ except the four holes $C_0,C_2,C_{m-2},C_m$. Each $E_s$ has two separated one-runs, so it differs from $C_s$. The $m=5$ endpoints use $C_1E_2$ and $C_4E_3$. The matching search for the remaining necklaces can discard both chains.

Existence of a matching on the remaining necklaces with all required context parities stays open at arbitrary even order.
