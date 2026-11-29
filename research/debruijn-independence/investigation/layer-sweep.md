# Constructing the matching one Hamming weight at a time

Let $n=m-1$ be even. Use the matching edges $F$ and the context colors $c$ of the [necklace criterion](necklace-matchings.md), including its function $b$ at the constant contexts. Each nonzero length-$n$ word has a unique core $s$ obtained by removing all leading and trailing zeros. It starts and ends in 1. Put $r=n-|s|$. In their directed order the labels
$$
0^r s,\quad 0^{r-1}s0,\quad\ldots,\quad s0^r
$$
make a path of $r+1$ edges in the context graph. Its initial state is the prefix of the first label and its last state is the suffix of the last label. Both have one fewer 1 than $s$. Every interior state has the same weight as $s$.

All the labels on this path connect to the same lower-weight necklace $[s0^{r+1}]$. A matching can therefore use at most one of them. Suppose the endpoint colors have already been found. Summing the context equations along the path shows that **the need for a matching edge on this path is already determined**. If its initial and final states are $L,R$, this bit is
$$
q_s=c(L)+c(R)+(r+1)+\sum_{u\text{ a tail along the path}} b(u)\pmod2.
$$
When $q_s=0$, omit the whole path from $F$. When $q_s=1$, select exactly one label along it. Its position is the remaining choice. For each necklace in the current weight layer, the number of required paths must be zero if it was matched from the preceding layer or is one of the four exceptions, and one otherwise. The upper endpoints of the chosen labels must be distinct and permitted.

Once those choices have been made, read the context equation along each path to assign its interior colors. Every context of that weight belongs to exactly one such path interior, since trimming its zeros uniquely recovers the core and the number of leading and trailing zeros locates its position. The two constant contexts must satisfy the prescribed boundary colors. Induction on weight thus constructs a sharp set if every layer succeeds. Conversely every sharp set and its context colors give a successful sequence of choices. For retained loops the zero-word loop is the initial matching edge; for the simple convention its necklace is an exception.

The [reference search](layer_search.py) implements the complete recursion with an explicit search budget. It independently constructs sharp sets at orders four, six and eight in each loop convention, and checks size and all successor edges. For the simple graph at order eight, taking the first available placement can lead to a failure in a later layer; backtracking succeeds. At order ten the same traversal with a 1,500-state budget reaches only weight four. The all-order question becomes how to choose placements so that the next layer always remains feasible.
