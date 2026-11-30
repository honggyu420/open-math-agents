# Constructing the extremal matching one weight at a time

The [weight-layer construction](layer-sweep.md) can be written without recursively carrying context colors. The formulas below compute every required run parity directly from higher matching edges and give the number of independent parity tests at each weight. At a given weight each unmatched necklace must delete a one from a **single prescribed run**, up to rotations fixing the necklace. The admissible run is determined entirely by the matches at higher weights. The remaining problems are to choose distinct lower neighbors and preserve feasibility at subsequent weights.

## From context colors to consecutive square boundaries

Use the labeled necklace multigraph from the [cut criterion](necklace-matchings.md), with circumference \(m=n+1\) odd, \(n\ge4\). In the physical binary cube an edge in direction \(i\) has the word read cyclically after \(i\) as its label. Mark every edge whose label lies in a proposed matching \(F\). We use the same letter for this rotation-invariant physical lift. A matched necklace of period \(p\) contributes degree \(m/p\) at each physical representative, always odd.

In the loop-retained case take a perfect matching. In the simple case leave out the two constants and the two necklaces with two adjacent minority bits. Put \(b(x)=1\) when the prefix of the word label \(x\) is constant, zero otherwise, for the simple graph. Use \(b=0\) for retained loops. In both cases form the binary edge chain \(E=1+F+b\), where 1 means all physical edges.

An invariant sum of the boundaries of squares on adjacent direction pairs gives exactly the edge-label functions \(c(\operatorname{prefix}x)+c(\operatorname{suffix}x)\). Indeed a square orbit is indexed by the cyclically ordered remaining \(m-2\) bits, and each physical edge is incident with the two squares indexed by its prefix and suffix. Even if their indices coincide their incidences count with multiplicity. Conversely if an arbitrary sum of such boundaries equals an invariant chain \(E\), summing all its rotations gives an invariant square sum with boundary \(mE=E\) in characteristic two. Therefore to apply the cut criterion it suffices to test whether \(E\) is any such boundary. In the simple problem also pin the two constant context colors equal, as below.

## One equation for each run

Work over the binary field. Use the tensor basis of cube chains with vertex basis vectors \(a=[0],v=[0]+[1]\) and edge vector \(e=[01]\), so \(\partial e=v\). Group the basis by the set \(D\) of coordinates using either \(v\) or \(e\). For an edge in direction \(i\in D\), its coefficient in this basis for the chain \(E\) is
\[
t_i(D)=\sum_{W\supseteq D\setminus\{i\},\ i\notin W} E_i(W),
\]
where \(E_i(W)\) is membership of the edge from \(W\) to \(W\cup\{i\}\). This follows by expanding each \([1]=a+v\). At fixed \(D\) a square in consecutive directions \(i,j\in D\) adds the pair of coordinate vectors \(i+j\). Their span is exactly the even-sum vectors on each connected component of the cycle induced by \(D\), by following paths along its edges. Thus the boundary test is precisely
\[
\sum_{i\in B}t_i(D)=0\qquad\text{for every one-run } B\text{ of each nonempty circular support }D.
\]
At full support the one component gives the already satisfied equation: the only downward label there is the all-one word, chosen for loops and omitted for the simple graph, and \(E\) vanishes there in both cases.

At proper support of weight \(k\), the all-edges term contributes \(2^{m-k}=0\pmod2\) at each coordinate. For each run \(B\) separate the unknown edges directly below \(D\) from the known terms. The required parity of these unknown edges in \(B\) is
\[
r_B=\sum_{i\in B}\left(\sum_{W\supsetneq D\setminus\{i\},\ i\notin W} F_i(W)
+\sum_{W\supseteq D\setminus\{i\},\ i\notin W} b_i(W)\right)\pmod2 .
\]
Every matching variable in the right side has its upper endpoint at a strictly higher weight. At a necklace already matched upward, or deliberately omitted, all \(r_B\) must vanish. At a remaining necklace the runs with \(r_B=1\) must form exactly one orbit of the stabilizer of \(D\). In this case flipping any one position in one of those runs toggles the prescribed parities: its translates under the stabilizer supply exactly one flip per run in that orbit. A proper run has a unique first site and so has trivial stabilizer under rotations fixing it setwise. These facts also prove necessity.

Start at the all-one necklace and work downward. At each layer find a bipartite matching of the remaining necklaces into distinct available lower necklaces, with only these prescribed run flips. The zero necklace must end matched for loops and omitted for the simple convention. For the latter also demand an even number of selected labels on the path \(0^{n-j}1^j\), \(1\le j\le n-1\). Indeed the integral of \(E\) along this path is exactly that parity: its odd number of edges and the single term \(b=1\) cancel. This enforces the final constant-context condition. No later decisions can alter an equation already tested. Thus success constructs a sharp independent set, and every sharp matching arises on some branch. Existence of a successful branch at every order remains open.

## How many independent tests occur at each weight?

Restrict to rotation-invariant edge cycles, so the total of the \(t_i(D)\) at fixed \(D\) is already zero (this is its vertex boundary coefficient). At proper weight \(1\le k<m\) the number of further independent tests is
\[
\binom{m-2}{k-1}-N_2(m,k),
\]
where \(N_2(m,k)\) counts weight-\(k\) necklaces. Indeed for each \(D\) orbit let \(h\) be the number of orbits of its runs under its stabilizer. Each run orbit can be given either sum independently by setting a translate class of positions inside it. Every run orbit has odd size since \(m\) is odd, so the cycle condition removes exactly one degree of freedom from these \(h\) parities. This leaves \(h-1\) tests. All basis blocks are independent. Orbits of pairs consisting of a support and a marked run are counted by fixing the start of that run at zero, with its predecessor absent, leaving \(\binom{m-2}{k-1}\) choices. Summing gives the previous total rank \(2^{m-2}-N_2(m)+2\) and locates each obstruction at a specific weight.

## Exhaustive checks

The [independent checker and constructor](check_matching_run_recursion.py) compares against direct integration of endpoint colors for every labeled matching at orders four and six. In the loop-retained graph it accepts respectively 1 of 5 and 8 of 6,285. In the simple graph it accepts 2 of 4 and 8 of 4,928. The descending construction generates exactly these matching sets. It also finds a compatible matching at order eight in both conventions.

```sh
python3 investigation/check_matching_run_recursion.py 4 6
python3 investigation/check_matching_run_recursion.py --simple 4 6
python3 investigation/check_matching_run_recursion.py --first 8
python3 investigation/check_matching_run_recursion.py --first --simple 8
```
