# An exact matching criterion for even-order de Bruijn independence

Let the even order be $n\ge4$, put $m=n+1$, and write $N$ for the number of binary rotation necklaces of length $m$. Construct a bipartite multigraph whose parts are the even-weight and odd-weight necklaces. An $n$-word $x$ defines one edge, between the necklaces of $x0$ and $x1$. Parallel edges retain their distinct word labels. A necklace of primitive period $d$ has degree $d$. Its incident edge labels are the $d$ successive $n$-windows. From the window and the known weight parity one recovers the omitted bit, which proves these labels distinct.

In the loop-retained problem the target is $2^{n-1}-N/4$. In the simple problem it is one larger. Each target is attained if and only if there is an edge set $F$ with the following properties.

1. In the loop-retained problem $F$ is a perfect matching. In the simple problem $F$ matches every necklace once except the four necklaces represented by $0^m,1^m,0^{m-2}11,1^{m-2}00$, which it leaves unmatched.
2. Write $u=x_1\cdots x_{n-1}$ and $v=x_2\cdots x_n$. There is a binary labeling $c$ of the $(n-1)$-words such that, in arithmetic modulo two,

   $$1_F(x)=1+c(u)+c(v)+b(u).$$

   For retained loops $b=0$. For the simple graph $b(u)=1$ precisely at the two constant states, and both must satisfy $c(u)=0$.

**Proof.** View $x$ as the directed edge $u\to v$ of the order-$(n-1)$ graph. With loops retained, two selected words may never be consecutive edges. Label every source of a selected edge 0 and every target 1. These requirements are compatible. All edges from 0 to 1 then form an independent superset. Thus a maximum set is exactly a directed cut. Conversely every such cut is independent.

In the simple case saturation of the even- and odd-parity necklace bounds requires both constants to be selected. All other arcs touching a constant state are excluded by adjacency. Apply the cut construction to the remaining states. Give the two constant states incoming color 0 and outgoing color 1, so all nonconstant arcs incident with them are automatically ineligible. Include the two constant words explicitly. At every state $u$ the incoming color is $c(u)$ and the outgoing color is $c(u)+b(u)$. Thus $F$ in the display consists exactly of the arcs whose endpoint colors are equal.

Traverse a cyclic word once around its primitive period $d$. Let $e$ be the number of equal-color arcs. For retained loops there are exactly $(d-e)/2$ selected words along this cycle. Since $d$ is odd, saturation means $e=1$ on every necklace, including the two constant necklaces of degree one. Every edge is incident with two necklaces, so this is exactly the perfect matching condition.

In the simple graph let $h$ count occurrences of a constant $(n-1)$-state and $a$ occurrences of a constant $n$-word in that period. Each constant state adds one incoming-to-outgoing color change from 0 to 1. Around the closed walk, the number of downward arc transitions therefore exceeds the number of upward arc transitions by $h$. The number selected is $(d-e-h)/2+a$. Every nonconstant necklace must contribute $(d-1)/2$ to attain the bound. Thus $e=1-h+2a$. A necklace with just one minority symbol has $h=2,a=1$. A necklace with two adjacent minority symbols has $h=1,a=0$. All other nonconstant necklaces have $h=a=0$, since a constant window of length $n-1=m-2$ leaves at most two symbols outside it. The two constant singleton necklaces have $e=0$ and contribute one selected word each. These are exactly the exceptions above. This proves necessity and sufficiency.

**Testing the labeling condition.** Define $g(x)=1+1_F(x)+b(u)$. Fix $c(0^{n-1})=0$. For any state $w$, append its $n-1$ bits successively starting at $0^{n-1}$, and take the sum of $g$ over the traversed edges modulo two. This gives the only candidate $c(w)$ once the initial value is fixed. Test $g(x)=c(u)+c(v)$ on every word and, in the simple convention, check $c(1^{n-1})=0$. This avoids an existential search over colorings when a matching is proposed.

At $n=4$ the simple matching $\{0010,1101\}$ meets the incidence requirement and fails the labeling test. The periodic word 001011 produces the six arcs $0010,0101,1011,0110,1100,1001$. None has a constant tail and exactly one belongs to $F$, so the sum of $g$ around this directed cycle is one. The executable companion enumerates all normalized colorings at $n=4$ and finds two simple-graph matchings and one loop-retained matching that satisfy both requirements.

**A polynomial version of the parity test.** Write the unique multilinear polynomial of the Boolean function $g$ over $\mathbb F_2$ as $\sum_A g_A\prod_{i\in A}x_i$, with $A\subseteq\{1,\ldots,n\}$. The function $g$ is the sum of a common prefix and suffix labeling precisely if $g_\varnothing=0$ and, for every nonempty index set $T$ with minimum 1,

$$\sum_{j=0}^{n-\max T}g_{T+j}=0.$$

To see this, write the corresponding labeling coefficients as $a_B$. Within each group of translates of $T$, the coefficient vector of $g$ is the sum of the vector of coefficients of $c$ padded by a zero at its right end and the same vector padded by a zero at its left end. The resulting image is the whole even-sum subspace. These groups of translates exhaust the nonempty subsets, and the free constant coefficient of $c$ fixes its additive normalization. The extra simple boundary condition is $\sum_{B\ne\varnothing}a_B=0$, equivalently the sum of $g$ over the path obtained by appending $n-1$ ones to $0^{n-1}$ is zero.

This characterization alone does not construct a suitable matching for every even $n$.
