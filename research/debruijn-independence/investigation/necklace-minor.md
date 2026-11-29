# Pairing the necklaces at every even order

Let the binary de Bruijn graph have even order $n\ge4$, and put $m=n+1$. Make a bipartite multigraph on length-$m$ rotation necklaces. The two classes are the even and odd weights. For every word $x$ of length $n$, put an edge between the necklaces of $x0$ and $x1$. This is the rotation quotient of the $m$-cube with edge orbits retained. The [cut criterion](necklace-matchings.md) identifies four exceptional vertices for the simple-graph problem.

**Theorem.** At every odd $m\ge5$ this necklace graph has a matching covering every vertex except
$[0^m]$, $[1^m]$, $[0^{m-2}11]$, and $[1^{m-2}00]$. It also has a perfect matching if all four vertices are retained.

**Prior construction and both straight paths.** This existence result also follows from Patricia Hersh and Anne Schilling's symmetric chain decomposition of binary necklaces. Their Theorem 2.12 and Corollary 3.3 give the following more specific matching that avoids every nonconstant label of the forms $0^a1^b$ and $1^b0^a$. [Primary paper](https://plhersh.math.ncsu.edu/SCD.pdf)

Write $C_t=[1^t0^{m-t}]$ for the longest chain. A second chain has members $D_t=[1^{t-1}0^{m-t-1}10]$, $2\le t\le m-2$. At its top the Lyndon representative is $1^{m-3}010$, using the paper's order $1\prec0$. Its two zeros are cyclically paired with its isolated one and the first one of the initial run. It cannot have a parent at rank $m-1$, since that rank lies on the longest chain. Turning its remaining unmatched ones off from right to left, as in Corollary 3.3, gives exactly the displayed chain. The vertex $D_t$ neighbors both $C_{t-1}$ and $C_{t+1}$, by removing its isolated one or filling its isolated zero.

Pair $C_1$ with $D_2$, and $C_{m-1}$ with $D_{m-2}$. For odd $i=3,5,\ldots,m-4$, pair $C_i$ with $D_{i+1}$ and $D_i$ with $C_{i+1}$. On each other symmetric chain pair successive vertices, possible since $m$ is odd. This covers precisely the prescribed vertices; at $m=5$ just the two endpoint pairs are needed. Every monotone word label has both endpoints in the long chain, whereas none of the constructed pairs does. This enforces both straight-path tests. The other cycle tests still matter. Already at $m=7$ this particular chain matching permits none of the labels 011011, 110110, 101101. Those three words form a directed odd context cycle with no constant context and hence must contain an odd number of matching labels in any solution.

**Independent determinant proof.** On real functions on the binary cube, let $A$ sum over the $m$ neighbors. The Walsh characters of degree $t$ have eigenvalue $m-2t$. Since $m$ is odd, $A$ is invertible. Both $A$ and its inverse preserve rotation-invariant functions. Use the unnormalized characteristic functions of individual rotation orbits as a basis for this subspace. The row for a necklace records the sum over neighbors of any one of its representatives. Multiple flips can give the same necklace. These multiplicities are positive precisely on the support of the necklace graph. Bitwise complementation gives equal part sizes. With the two parities ordered consecutively, the restricted $A$ is block off-diagonal with two invertible square blocks. The determinant expansion of either gives a perfect matching.

For the four prescribed deletions, call the block with odd rows and even columns $C$. The even-row, odd-column block of the restricted inverse is $C^{-1}$. The full cube inverse has an entry $k_d$ depending only on Hamming distance $d$, since translations and coordinate permutations commute with $A$. The equation $AA^{-1}=I$ gives $mk_1=1$ and
$$
d k_{d-1}+(m-d)k_{d+1}=0 \qquad (2\le d\le m-1,\ d\text{ even}).
$$
In particular $k_m\ne0$, $k_{m-2}=-k_m/(m-1)$, and $k_{m-4}=3k_m/((m-1)(m-3))$.

The two indicated even rows and odd columns cut out a $2\times2$ submatrix in $C^{-1}$. The first coordinate on each side is the constant necklace. The second has two adjacent minority bits and has $m$ distinct rotations. Of the $m$ pairs of adjacent positions in a cyclic $m$-set, one coincides with a specified adjacent pair, two share exactly one position and $m-3$ are disjoint. Therefore the submatrix is
$$
\begin{pmatrix}
 k_m & m k_{m-2} \\
 k_{m-2} & k_m+2 k_{m-2}+(m-3)k_{m-4}
\end{pmatrix}.
$$
Its determinant is $k_m^2 m(m-2)/(m-1)^2>0$. Jacobi's complementary minor identity now gives a nonzero determinant after the four exceptional rows and columns are deleted from $C$. A nonzero term in this determinant supplies the required matching. Parallel edges with the indicated endpoints can be distinguished by their word labels.

**One parity condition can also be prescribed.** In the simple-graph criterion the labeling of the two constant contexts must agree. On the path from $0^{n-1}$ to $1^{n-1}$ obtained by appending ones, this requires an even number of matching edges. In fact one may choose a matching containing none of that path's labels. Its labels have the form $0^{n-j}1^j$ with $1\le j\le n-1$. Reversing any such label preserves each of its two necklace endpoints, and gives a label outside the forward path. Replace every matched label on the forward path by its reverse. The map from forward to reverse labels is injective and each replacement has the same two endpoints. The new matching satisfies the required path parity. This does not establish the remaining cycle parities.

**Geometric interpretation.** Each context $s$ of length $m-2$ gives a square with boundary labels $0s,1s,s0,s1$, counted with multiplicity modulo two. These are the squares obtained by varying two consecutive cube coordinates and then taking the rotation quotient. The cube surface and its cyclic quotient are studied in Shouman Das's [2019 paper](https://arxiv.org/abs/1806.10220). Here one can count the residual parity conditions without surface topology. There are $2^n$ edge labels and $N(m)$ necklace vertices. The necklace graph is connected as a quotient of the connected cube, so its incidence matrix has rank $N(m)-1$ over the binary field. The space of differences satisfying all necklace parity equations has dimension $2^n-N(m)+1$. Each context labeling gives a vector of changes $c(\mathrm{prefix})+c(\mathrm{suffix})$ with even sum around every necklace. These vectors have dimension $2^{n-1}-1$ because the context graph is connected and the kernel consists of the constant labelings. Within the space satisfying the necklace parity equations, the cycle tests thus impose $2^{n-1}-N(m)+2$ independent additional linear conditions. Pinning both constant contexts adds one further condition. This is a rank calculation for binary edge assignments. The requirement that the selected edges form a matching is an additional integer condition.

The missing step in the conjecture is a matching satisfying the cycle and endpoint tests simultaneously. At order four, even a matching with the desired omissions can violate a six-edge cycle test. [Example and exhaustive verification](matching.py)
