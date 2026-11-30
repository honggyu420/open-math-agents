# A nine-descent circle that forces changes to six-descent words

At word length 42, any independent set attaining the full necklace upper bound must change at least **432 six-descent word memberships** of the [universal eight-descent construction](universal-eight.md). The contradiction holds even when every membership at seven and eight descents can depend arbitrarily on the entire binary word. It also applies to an independent set attaining all the individual necklace bounds in the nine-descent induced graph. The question of attaining the upper bound after changing the six-descent choices remains open.

## Seven smaller circles force three defects

Work on the binary circle of length 43 with descent starts
\[
S=(0,3,6,13,18,21,28,31,36).
\]
The six ones at \(P=(3,6,18,21,31,36)\) are isolated. At each of the remaining descents \(0,13,28\) the one-run may have any length from 1 through 6. When an isolated one at \(i\in P\) is switched to zero the descent set loses precisely \(i\). The omission at \(i\) is the same length-42 word in both binary circles. Switching two designated ones in either order yields a shared seven-descent circle.

Every sharp independent pattern on an odd primitive circle has a unique \(00\) at adjacent omissions \(r,r+1\). Its bit at omission \(x\) is \(H_r(x)=([x-r-1]_{43}\bmod2)\), where the bracket is the least nonnegative residue. We allow all 43 possible \(r\) independently on every circle, subject only to agreement at the shared omissions.

For each of the following pairs \(i,j\), form the seven-descent circle \(T=S\setminus\{i,j\}\) by switching those two isolated ones to zero. Its omissions at \(k,k+1\) for \(k\in T\) have six visible descents and hence their prescribed bits are known. If \(a_k\) is the six-mark leader on \(T\setminus\{k\}\), the bit at \(k\) is \(1-([a_k-k]_{43}\bmod2)\), and the bit at \(k+1\) is its complement. Here are all the required low leaders in increasing order of \(k\).

| Removed pair | Seven successive six-mark leaders |
| --- | --- |
| 3, 6 | 36, 18, 13, 36, 13, 36, 0 |
| 3, 18 | 31, 13, 31, 6, 31, 36, 21 |
| 3, 31 | 28, 36, 18, 36, 28, 36, 0 |
| 6, 21 | 28, 36, 18, 36, 13, 36, 0 |
| 6, 36 | 3, 0, 0, 21, 0, 31, 0 |
| 18, 21 | 28, 6, 36, 6, 31, 28, 6 |
| 31, 36 | 3, 0, 0, 0, 21, 6, 21 |

On each seven-circle keep the \(H_r\) matching all fourteen fixed bits. On the eight-circle with \(i\) removed, allow \(H_r\) whenever its bit at \(j\) is attained by at least one permitted pattern on the seven-circle with \(i,j\) removed, testing all pairs in the table incident to \(i\). Even when each comparison may use a different permitted seven-pattern, the resulting eight-circles force the nine-circle's bits at \(3,6,18,21,31,36\) to be \(0,1,0,1,0,1\), respectively.

The three clockwise intervals from 6 to 18, from 21 to 31, and from 36 around to 3 are disjoint and even in length. Since their endpoint bits differ, each contains an adjacent equality. Independence makes every equality a \(00\). A maximum independent pattern on this 43-cycle has only one.

## Quantitative damage

Allow some of the fourteen protected bits on each seven-circle to differ. For each of its four possible bit pairs at the shared omissions \(i,j\), minimize the number of differences over its 43 sharp phases. For a fixed nine-circle phase, enumerate each eight-circle's possible bit signatures at its shared seven-circle omissions, keeping agreement with the nine-circle at the deleted site. For a joint choice of signatures, the seven separate pair minima add. Of the twelve possible distinct nine-circle signatures on \(P\), two require at least two changed memberships, four require at least four, and six require at least six. Their minimum is two. These minima concern only the displayed diagram.

The three free run lengths give \(6^3=216\) binary lifts. Their \(216\cdot7\cdot14=21{,}168\) protected length-42 words are pairwise distinct by direct enumeration. Consequently any sharp extension changes at least \(2\cdot216=432\) distinct six-descent words. Run `python3 investigation/check_nine_boundary.py` to reproduce the prescribed six-mark leaders, all local phases, the seven-factor minimization, and the word-disjointness test.

## Persistence with increasing circumference

The nine normalized gap lengths are \((3,3,7,5,3,7,3,5,7)/43\). All comparisons prescribing the displayed six leaders lie strictly off their 105-grid walls. There is therefore an open eight-dimensional gap neighborhood on which the same indices win, whenever all nine gaps have the same odd parities and \(m\) is coprime to 105. Shrink the neighborhood so each gap has length bounded below by a fixed positive multiple of \(m\).

The possible phase patterns in the diagram depend only on the cyclic order and parities of the nine marks and their successors when all gaps are at least three. Indeed, with all sites represented in \([0,m)\), one has
\[
H_r(x)=(x\bmod2)\mathbin{\mathrm{xor}}((r+1)\bmod2)
       \mathbin{\mathrm{xor}}[x\le r].
\]
For \(r\) between successive tested sites, inclusive on the left, its restriction to the tested sites therefore depends only on its parity. The consecutive marks of the combined list are either one site apart (a mark and its successor) or at least two sites apart (the rest of that gap). Those intervals supply one fixed parity or both parities, respectively. Thus the same restrictions are possible everywhere in the neighborhood. The six linked one-runs can again be made singletons while the other three lengths vary independently.

As \(m\) grows through odd values coprime to 105 there are \(\Omega(m^8)\) nine-gap lists in this neighborhood, by choosing eight odd lattice gaps in a small interior box and using the sum to determine the last one. Each has \(\Omega(m^3)\) compatible decorations. Forgetting the root costs at most nine. Every one of these \(\Omega(m^{11})\) decorated necklaces requires a protected six-descent word to change. A given word has only two possible binary completions, hence at most two contributing seven-descent circles. To recover a parent nine-circle one chooses two additional isolated ones, with \(O(m^2)\) possible positions. Consequently at least \(\Omega(m^9)\) distinct six-descent word memberships must change.

Each protected six-descent word has at most three nonsingleton runs of ones. There are \(O(m^9)\) length-\((m-1)\) words with six descents and that run restriction: fix the bounded endpoint types and singleton pattern, then only the lengths of at most three one-runs and seven zero-runs are free, with their sum fixed. A positive fraction of this restricted six-descent family must therefore change. The entire six-descent layer has \(\binom m{13}\) words.
