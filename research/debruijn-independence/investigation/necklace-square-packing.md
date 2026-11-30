# Square packing and a universal avoiding matching

Let $m=n+1$ be odd. A packing is a rotation-invariant set $K$ of binary $m$-tuples, with at most two of the four vertices of every cube square on consecutive coordinates. Count its rotation necklaces, giving one unit to each orbit regardless of its size. Write $q=N/2$ for the number of even-weight necklaces, which equals the number of odd ones, and $P_m$ for the maximum packing count. A parity class gives $P_m\ge q$.

**Exact criterion.** The largest deficiency of a maximum necklace matching avoiding a loop-retained independent set, over all such forbidden sets, is $P_m-q$. In particular a perfect avoiding matching exists for every forbidden set if and only if $P_m=q$.

Indeed take a set $A$ of even necklaces, and let $B$ be its surviving odd neighbors after forbidding an independent set $S$. The set $K=A\cup(R\setminus B)$, where $R$ denotes all odd necklaces, is a packing. All its internal edges have forbidden labels. Three of its vertices in a consecutive-coordinate square would give two incident forbidden edges of consecutive directions. Their labels are consecutive de Bruijn words, violating independence. This includes the repeated constant words since loops are retained. The packing count is $q+|A|-|B|$, and maximizing the latter difference gives the matching deficiency.

Conversely take any such packing $K$. Its internal cube edges have rotation-invariant word labels. Those labels form a loop-retained independent set: two consecutive forbidden words would occur as two consecutive-direction incident edges at their common cyclic completion, giving three physical vertices in $K$. If a constant word label occurred internally, rotation invariance would give all the edges incident to the corresponding constant tuple, also impossible. After removing the internal labels, the even necklaces in $K$ have all their surviving odd neighbors outside $K$. This gives deficiency at least $|K|-q$.

**Balanced degree consequence.** For any independent set in either convention an avoiding partial factor with demands $b_C=(p_C-1)/2$ is within $\lfloor(P_m-q)/2\rfloor$ edges of its full target. Temporarily unmark the two constant words in the simple convention. Enlarge the forbidden set to a directed cut by coloring heads of its arcs one and all other contexts zero. If $F$ is a maximum matching avoiding that cut, define
$$y(w)=(1-\mathbf1_F(w)+c(u)-c(v))/2,\qquad w:u\to v.$$
These weights are in $[0,1]$ and zero on the cut. At each matched necklace their sum is $b_C$ by telescoping. At an unmatched necklace it is $b_C+1/2$. There are at most $P_m-q$ unmatched necklaces on each side. In the integer capacitated bipartite flow, the deficiency across any cut $A,B$ is bounded by the excess fractional degree in $B$ minus that in $A$, hence at most $(P_m-q)/2$. Integrality gives the floor. Constant labels have zero endpoint demand. In particular, even a one-necklace packing improvement over a parity class would leave the entire balanced factor intact.

With physical tuple counts, every packing has size at most $2^{m-1}$ by partitioning into squares on any fixed consecutive coordinate pair. Equality forces exactly two packed tuples per square. In that case the parity-adjusted indicator $g$, given by $1_K$ at even tuples and $1-1_K$ at odd tuples, satisfies $g_{00}+g_{11}=g_{01}+g_{10}$ on each square. The [minimum-support polynomial argument](avoiding-necklace-connectivity.md) shows that $g$ is constant, by complementing it if $g(0)=1$. Thus only the two parity classes attain the physical bound. Unweighted necklace counting is different at varying periods.

In fact the local square deficits $d(u)=2-\sum_{a,b\in\{0,1\}}1_K(abu)$, indexed by words of length $m-2$, are a nonnegative integral circulation. For any $(m-3)$-word $t$, sum over the eight choices of three missing bits before $t$. Rotating the last of three bits across the end shows $d(0t)+d(1t)=d(t0)+d(t1)$. Therefore the deficits split into directed cycles whose total length is the physical packing deficit $2^{m-1}-|K_{\rm physical}|$. In particular a defective window can only occur on a periodic binary sequence of period at most that deficit.

**The first nonprime circumference.** At $m=9$ the optimal necklace count is 30, so *every* loop-retained independent set avoids a perfect matching of the whole necklace graph. There are 60 necklaces, two of period one, two of period three, and 56 of period nine. A packing containing 31 necklaces would have physical size at least $9\cdot31-(2\cdot8+2\cdot6)=251$. Omitting any one of the four short necklaces raises the bound above 256. Thus all four are mandatory and the sum of the deficits from two on the 128 squares in one fixed direction pair is at most five.

The [integer checker](check_necklace_square_packing.py) branches on a necklace's membership, enumerates the at most sixteen consistent assignments on each of these squares, propagates their common forced bits, and prunes any branch whose remaining square deficits exceed five. Rotation invariance is built in by using a single variable per necklace. It rejects all branches in 397 nodes, and either parity class supplies the matching lower bound of 30. The prime-circumference case at every prime follows from the [physical-square projection](avoiding-necklace-factors.md). The general composite extremum remains open.

## The universal balanced factor at circumference fifteen

At $m=15$ one has **$P_{15}=1096$**. Thus every loop-retained independent set at word length 14 avoids a perfect matching of the whole necklace graph. In both loop conventions every independent set avoids a full balanced necklace factor. The preceding general missing-edge estimate had allowed one missing edge at this circumference. Two separate refutations establish the result. The smaller bundled certificate already suffices for the balanced factor.

There are 2192 necklaces. Of these, two have period one, two have period three, and six have period five. For a packing $K$ write $D=2^{m-1}-|K_{\rm physical}|$. This equals the sum of $2-$occupancy over the $2^{m-2}$ squares of the first two directions. Every consecutive direction pair is a rotation of this one. Writing $d_C=m-p_C$ for a short orbit gives
$$m|K|=2^{m-1}-D+\sum_{C\text{ short}}d_C-\sum_{C\text{ short},\ C\notin K}d_C.$$
At circumference 15, requiring 1098 necklaces is equivalent to $D+\sum_{C\text{ short},\ C\notin K}d_C\le26$.

The [DIMACS generator](square_packing_cnf.py) gives each necklace a Boolean variable. It forbids every triple of occupied corners on a square, including repeated necklace variables with their multiplicities. Two auxiliary indicators charge at least one unit for occupancy at most one and a second for occupancy zero. Conversely these charges can always be chosen at exactly the actual deficit. Add $d_C$ copies of each unoccupied short-orbit indicator. A binary totalizer enforces a sum of at most 26: at each node its $j$th output must be true if at least $j$ input literals are true, truncating after $j=27$. Assigning the actual threshold indicators satisfies every totalizer clause whenever the bound holds. The root's 27th indicator is forced false.

The [compressed LRAT refutation](square-packing-15.lrat.gz) contains 32,393 reverse-unit-propagation steps proving the empty clause. The [independent verifier](check_square_packing_lrat.cpp) negates each proposed clause and follows its positive hints to contradiction in earlier clauses. No SAT solver is needed for verification. From the research root run

```sh
python3 investigation/square_packing_cnf.py 15 2 /tmp/square15.cnf
gzip -dc investigation/square-packing-15.lrat.gz > /tmp/square15.lrat
c++ -O2 -std=c++17 investigation/check_square_packing_lrat.cpp -o /tmp/check-square15
/tmp/check-square15 /tmp/square15.cnf /tmp/square15.lrat
```

The input has 112,405 variables and 612,572 clauses. Its SHA-256 is `e0a836d5a0bb70a94d2e04cdb90a6450a54cda9f89051d595c5eacbb995b2b2c`, and the decompressed proof digest is `6e671784e4022fa0a1050ef2d592514224a3c3c9de63e121c20d6772e08810db`.

For the exact packing bound require 1097 necklaces, giving budget 41. The `--flow` option forces each square's two indicators to equal its actual deficit digits and adds the circulation equations proved above. For each $(m-3)$-word there are four unary digits on each side, from the two incoming and the two outgoing deficits. For each $k=1,\dots,4$, a clause for every $k$-subset on the left and every $(5-k)$-subset on the right forces at least $k$ true right digits whenever the chosen left digits are all true. The reverse direction gives equality. The [bundled refutation](square-packing-15-perfect.lrat.gz) can be replayed directly:

```sh
python3 investigation/square_packing_cnf.py 15 1 --flow /tmp/square15-full.cnf
gzip -dc investigation/square-packing-15-perfect.lrat.gz > /tmp/square15-full.lrat
/tmp/check-square15 /tmp/square15-full.cnf /tmp/square15-full.lrat
```

This input has 122,742 variables and 1,418,688 clauses, SHA-256 `06909974c24567b04b9487104c8682c81539df4989dbd2d3d21bb909a7566f19`. The decompressed proof has SHA-256 `29ba201b85acc45dfdcb24b1ad462af69b994dc55f526843b4cf97a709b3811f`. The original solver trace can be regenerated with `cadical -q --lrat --no-binary /tmp/square15-full.cnf /tmp/fresh.lrat`. An independent replay validated its empty clause after 1,377,137 derivations. The bundled dependency core passed the same check with 162,938 derived clauses. Since a parity class contains 1096 necklaces, this proves equality. The nonconstant simple matching problem at this composite circumference imposes a different set of vertices.

### Both constant necklaces deleted

At $m=15$ every simple-independent set also avoids a perfect matching on the nonconstant necklaces, where there are 1095 vertices per side. Apply the same Hall equivalence within the nonconstant graph: the packing $K$ must omit both constant necklaces. A constant word label only joins a constant necklace to the one-minority necklace, so it cannot occur internally in such $K$. Conversely the internal labels of a packing omitting both constants are loop-retained independent and therefore simple-independent. A nonconstant parity class packs 1095 necklaces. To improve on it would require 1096, giving budget 28 after the two forced missing constant orbits have been accounted for. The [certified refutation](square-packing-15-simple.lrat.gz) replays in 53,502 steps:

```sh
python3 investigation/square_packing_cnf.py 15 0 --flow --nonconstant /tmp/square15-simple.cnf
gzip -dc investigation/square-packing-15-simple.lrat.gz > /tmp/square15-simple.lrat
/tmp/check-square15 /tmp/square15-simple.cnf /tmp/square15-simple.lrat
```

The 114,283-variable, 1,195,439-clause input has SHA-256 `c1216617493a3ee82c309bc1d0ff851d09f87145796fb181d4cfe99e25770c1a`; the decompressed proof has SHA-256 `e29083a0c9e9811482a059b5d2e3c859b23b91e41bd214e79a10a8221d24cfbe`.
