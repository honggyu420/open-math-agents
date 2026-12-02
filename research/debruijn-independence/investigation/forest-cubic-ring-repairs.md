# A cubic number of word changes for one attainable necklace repair

For every sufficiently large odd circumference $m$, there is an independent set of the order-$(m-1)$ binary de Bruijn graph, a circle $C$ short of its maximum by exactly one, and a family of currently sharp circles at Hamming distance one or two from $C$, such that the following minimum is $\Theta(m^3)$. Sharpen $C$ and retain sharpness on the prescribed family, testing independence in the **whole graph**. At least $m^3/384-O(m^2)$ word memberships must change. A global independent set meeting all the demands exists with $O(m^3)$ changes. Exterior counts are free. The starting and repaired witnesses use words from the indicated two rings. [One-ring construction and exact minimum](forest-quadratic-ring-repairs.md)

## Extending two specified one-ring assignments

Use the three-odd-block starting assignment and its explicit repaired assignment from the one-ring construction. Thus the $m$ one-bit neighbors $D_j$ are sharp in both. Choose a physical center $C$ at Hamming distance greater than six from all its nonidentity rotations. The same rotation count as in that construction excludes at most $(m-1)2^{m/3}\sum_{i=0}^6\binom mi$ binary circles with a distinguished origin, which is less than $2^m$ for all sufficiently large odd $m$.

Write $E_{jk}$ for the circle with the two distinct sites $j,k$ flipped. Require $E_{jk}$ to be sharp whenever the circular distance between $j,k$ is at least $\lceil m/8\rceil$, with these exceptions. For each one-bit neighbor $D_j$, take the location $h,h+1$ of its unique $00$ edge in each of the starting and repaired assignments. Exclude the distinct pairs $\{j,h\}$ and $\{j,h+1\}$ whenever defined. There are at most $4m$ excluded unordered pairs beyond the separation condition.

On any prescribed $E_{jk}$, its trace at omission $j$ is fixed by $D_k$ at $j$, and its trace at omission $k$ is fixed by $D_j$ at $k$. Both of these bits can be prescribed arbitrarily. Indeed, the two arcs of potential $00$ edges between the pinned sites give the two possible parities of the pair of bits. Within either arc, moving the $00$ edge one step complements both bits provided the edge stays in that arc. Both arcs have length at least $\lceil m/8\rceil$. In the starting assignment choose the $00$ edge around the middle of the required arc, using the appropriate of two consecutive positions. Both its endpoints are then at distance at least $m/16-O(1)$ from both pins. Reversing either pinned bit on this sharp circle requires at least $m/16-O(1)$ word changes, by the even-arc description of changes between sharp traces.

Do the same two-pin extension for the repaired assignment, where just feasibility is needed. On every unprescribed pair circle use only its already specified memberships at $j,k$ and put zero elsewhere. If $j,k$ are adjacent, the first-ring shift check already prevents two selected pinned neighbors. Leave all exterior words unselected.

## Every physical shift

Index an aligned word by its omitted site $i$ and the subset $B$ of flipped sites visible in that word, so $i\notin B$ and $|B|\le2$. Distinct alignments cannot collide or shift except with the expected offset: a wrong alignment would give a nontrivial rotation of $C$ with at most six discrepancies, including up to four visible flips and the two omitted sites. For a correctly aligned arc with omissions $i,i+1$, the two visible flip sets agree outside these two sites. Denote their common part by $U$. The possible completed flip sets for that arc are $U$, $U\cup\{i\}$, $U\cup\{i+1\}$, and $U\cup\{i,i+1\}$, consistent with the visible choices at its endpoints.

Whenever the completed set has size at most two, independence follows on its specified trace. The only remaining possible arc between two available words has $U=\{j\}$ disjoint from $i,i+1$ and completed set $\{j,i,i+1\}$. Its two endpoints, if selected, would force both memberships of $D_j$ at $i,i+1$ to be zero by independence on the corresponding pair circles $E_{j,i+1}$ and $E_{j,i}$. Thus $i,i+1$ would be the unique $00$ edge of $D_j$. Both pair circles were then excluded from the sharp family, and the endpoint of each arc lies outside its two pinned sites, where its membership is zero. This proves independence for both complete physical sets.

## Counting the forced changes

Write $q$ for the shortest odd block length, so $q=m/3-O(1)$, and $K=2\lfloor(m+1)/4\rfloor$. Every sharpened center trace reverses a complete block, including at least $q-1$ sites other than its exceptional tail. At each such site $j$ the sharp trace on $D_j$ must change in at least $K$ positions. At most $2\lceil m/8\rceil+1$ of those positions $k$ are too close to $j$. Removing the at most $8m$ ordered exceptions from the excluded pairs leaves at least
\[
 (q-1)(K-2\lceil m/8\rceil-1)-8m
             = m^2/12-O(m)
\]
ordered pairs where a pinned bit changes on a prescribed sharp $E_{jk}$. Each unordered pair occurs at most twice. The windows of distinct pair circles are disjoint: all their completions have the same weight parity, which picks a unique completion of a binary word, and the rotation condition keeps the pair circles distinct. Each affected pair circle costs at least $m/16-O(1)$ word changes. Multiplication gives the claimed $m^3/384-O(m^2)$ lower bound. The constructed repair uses at most $m[1+m+\binom m2]$ possible words, proving the upper order of growth.

The [direct checker](check_forest_cubic_ring.py) builds both global independent sets and inspects every selected successor. At finite orders it computes a stronger numerical lower bound by pricing changed pinned sites by half their individual minimum reversal costs on the shared pair circle.
