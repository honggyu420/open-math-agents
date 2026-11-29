# Locality and necessary changes for a periodic descent-mask repair

Let $m=n+1$ be odd. A circular descent is a bond $j$ with bits $1,0$ at $j,j+1$. Suppose a mask-based construction attains the period bound on every nonempty circular descent mask having at least two marks: if its primitive period is $p$, its selected omission pattern has $(p-1)/2$ ones and no consecutive ones. Nondecreasing linear words use their usual parity rule. Consider repairing such an independent set to attain the simple binary necklace bound.

## A repair has to change words shared with primitive masks

Call an omission adjustable inside a repeated mask when both binary completions of its visible $n$-word have imprimitive nonempty circular descent masks. These two masks must be identical, by the separation theorem below. The two bonds around the omitted bit have the same descent status for both inserted bits exactly when the preceding bit is 0 and the following bit is 1. Thus the adjustable omission positions are the sites with these neighbors. Three such sites cannot be consecutive. In the membership string of a period-maximal nonempty mask there are neither adjacent ones nor three consecutive zeros, since its odd primitive period is at least three and it has a unique $00$ edge. A single adjustable site is already optimal against its fixed neighbors. An adjustable pair either already contains one selected site or is bracketed by two selected sites. Each adjustable component therefore already attains its local maximum. Holding all windows shared with primitive masks fixed rules out a cardinality increase on the repeated fibers.

Now fix a primitive nonempty mask of length $p$ repeated $q=m/p>1$ times. Let its successive mark gaps be $g_1,\ldots,g_r$. Each gap admits $g_i-1$ positions for its ascent. Put $L=\prod_i(g_i-1)$, and let $N_L(q)$ count length-$q$ necklaces on an alphabet of size $L$. A binary lift has period $pe$, where $e$ is the primitive period of its decoration necklace, a divisor of $q$. Any sharp binary set must select $(pe-1)/2$ windows on each such lift.

The starting mask profile differs from a sharp lift profile on at least $(e-1)/2$ entire blocks of $p$ consecutive omission sites. Indeed, the repeated pattern has one $00$ edge every $p$ steps. Cut the circle into sites between those edges. Set aside the block containing the sharp lift's unique $00$ edge, taking either adjacent block if that edge is a boundary. The two profiles have a constant disagreement indicator on every remaining block. It alternates between consecutive remaining blocks across their separating old defect. There are $e-1$ remaining blocks, so exactly half disagree throughout.

Each entire changed block contains at least $b$ changed words shared with primitive masks, where one may take

$$ b=\max\left(\left\lfloor p/3\right\rfloor,\ 2r,\ p-\sum_i \min(2,g_i-2)-\max_i \min(2,\max(0,g_i-4))\right). $$

The first bound uses the absence of three consecutive adjustable sites. The two sites incident to any marked bond cannot be adjustable, giving the second. Within the $g_i-2$ other sites of a gap, only the two sites around its ascent can be adjustable. A block of length $p$ contains one copy of every gap, with at most one gap split into a prefix and suffix from different decorated copies. If that gap contains $t=g_i-2$ internal positions, its two pieces can contribute at most $\min(4,t)$ adjustable sites altogether, an excess of at most $\min(2,\max(0,g_i-4))$ over the unsplit bound. This gives the final term.

Each changed word shared with a primitive mask is charged at exactly one imprimitive lift, since its other completion has primitive descent mask. On each individual binary necklace the windows at distinct sites in its primitive period are distinct. The sum of $e$ over all decorated necklaces is $L^q$, so the number of such distinct changes is at least

$$\frac12\sum_D b(D)\bigl(L_D^{q_D}-N_{L_D}(q_D)\bigr).$$

The sum ranges over rotation classes of nonempty imprimitive masks. The [counter](periodic_repair_counts.py) evaluates these bounds by enumerating the proper primitive mask periods. Replacing $b(D)$ by $p(D)$ bounds changed incidences on repeated binary fibers, counted with multiplicity.

| $m$ | Starting deficit | Distinct changed words shared with primitive masks, at least | Changed incidences on repeated fibers, at least |
| --- | ---: | ---: | ---: |
| 9 | 1 | 4 | 6 |
| 15 | 17 | 72 | 146 |
| 33 | 6,254 | 68,102 | 130,148 |

## Separating the repeated mask fibers

Compare circular masks on labeled sites. Allow a local move to remove at most one marked bond and add at most one, within a pair of consecutive bonds. This includes each single-bit modification of a binary circle, and the reasoning below applies to the abstract moves even when their binary decorations are chosen independently. Two distinct nonempty imprimitive masks require at least three such local changes. If three suffice, $3\mid m$ and both masks are triple repetitions of length-$m/3$ blocks whose differences fit inside a single pair of consecutive bonds.

To prove this, first suppose the two primitive periods $p=ga,p'=gb$ are incomparable with $g=\gcd(p,p')$. The coprime odd integers $a,b$ are at least three. Relabel the masks so that $a\ge5$. On some residue class modulo $g$, the second mask has $k$ marked positions out of $b$ with $1\le k\le b-1$, since otherwise it would have period $g$. If the first mask has $t$ marks among its $a$ positions on this class, the Chinese remainder theorem gives at least $t(b-k)$ marks belonging only to the first and at least $(a-t)k$ only to the second. The maximum of these two integers is at least $ak(b-k)/b\ge a(b-1)/b\ge10/3$. At least four local changes are required.

If the periods are comparable, both masks have period $P=\max(p,p')\ge3$. Each differing bond is repeated $m/P$ times, in positions separated by at least three bonds. This takes at least $m/P\ge3$ local changes. If equality occurs at three, all three changes must cover one copy of a chosen differing bond. Every other differing residue modulo $P$ must be adjacent to the first, since their respective copies must be covered by these same three two-bond changes. Both neighboring residues cannot differ: that would produce nine distinct differing bonds against a total capacity of six. Hence the base difference fits in one pair of consecutive bonds.

Consequently the sets of primitive masks obtainable from different imprimitive masks by one local change are disjoint, also after quotienting by rotations. An interaction across two such first neighborhoods can occur only in the described triple-copy case. At $m=33$, the repeated masks of periods 3 and 11 have disjoint first neighborhoods with no edges between them. This gives a separation for first-neighborhood repair attempts. The [repeated-fiber construction](repeated-descent-fibers.md) simultaneously saturates every imprimitive fiber and checks its primitive interfaces. A sharp simultaneous completion on all primitive fibers remains open.

## A local correction at order eight

At $m=9$ the sole nonempty imprimitive mask necklace is represented by `100100100`. Start with the little-endian Fibonacci-rank bitmap `a4a49c1400` in hexadecimal, which gives 113 words. Delete the seven binary words

```
00010110 01011000 01011001 01011011 11011000 11011001 11011011
```

and insert the eight binary words

```
00101100 00101101 10110000 10110001 10110010 10110011 10110110 10110111
```

The result has 114 words, attaining the binary necklace bound. Both completions of each altered word have descent masks in the first neighborhood of the repeated mask, counting the center itself. Radius zero cannot improve the set by the first result above. First-neighborhood feasibility depends on the initial quotient assignment: enumerating the 14 admissible nonzero-rank assignments at $m=9$ gives six admitting a correction in that neighborhood. The other eight include hexadecimal `e4e01e0c00`. This enumeration uses ordinary binary necklace phases with every word having a completion outside the neighborhood frozen to its seed value.

## Looking along the periodic decoration sequence

A separate obstruction concerns spatial locality along the circle. Suppose the primitive mask block admits at least two decorations. Compare a homogeneous lift, taking one fixed decoration on every block, to the lift that replaces the decoration on just one block. Their primitive binary periods are $p$ and $pq$ respectively. Any sharp set must give the former a profile with a $00$ edge every $p$ sites, while the latter has just one $00$ edge over $pq$ sites. If a membership rule sees only the decoration of the block of the omitted site and the nearest $R$ blocks on either side, its two profiles agree on at least $q-2R-1$ consecutive unchanged blocks. Three entire unchanged blocks would already contain two former $00$ edges. Hence $2R\ge q-3$. Fixed dependence on the omission position within the block, $p$, $q$ and the common mark pattern is allowed. This grows without bound for the mask with one descent every three sites as $q$ runs through the odd integers.
