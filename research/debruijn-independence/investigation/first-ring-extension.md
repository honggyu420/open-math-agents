# Testing sharpness on the primitive neighbors of repeated descent masks

Fix all word memberships of the [simultaneous repeated-mask construction](repeated-descent-fibers.md). Call a primitive binary necklace a neighbor if one of its windows has fixed membership. The decisions always extend sharply on each such necklace in isolation. Requiring all of them to extend simultaneously, including independence across every shift between words in their union, is an exact 2-SAT problem.

Use one Boolean variable for each distinct word in a repeated necklace or a neighboring primitive necklace. Pin the former to the construction. Add $\lnot x\lor\lnot y$ for every pair of distinct shift-neighbors inside the domain. On each neighboring primitive necklace select a fixed window $x_0$ with membership $a$, and list its circular window indicators $x_0,\ldots,x_{m-1},x_m=x_0$. Put $y_i=x_i\mathbin{\rm xor}(i\bmod2)$. A sharp pattern has a unique pair of successive zeros, so $y_i$ is monotone from $a$ to $1-a$: each alternation in $x$ holds $y$ constant, while the unique equality switches it. Conversely, monotonicity forces a single jump because the two endpoints differ. The shift exclusions ensure this jump corresponds to $00$. When $a=0$, impose $y_i\Rightarrow y_{i+1}$; when $a=1$, reverse the implications. All these are binary clauses on word membership literals. Every satisfying assignment yields an independent set by setting all words outside the domain to zero.

The default decoration phase in the repeated-mask checker uses the uncomplemented odd-order coloring, the first distinguished mark of the least mask rotation, and the correction on the last site before a $11$ boundary. The following results use that specific choice. A feasible partial assignment is checked against each pin, each shift and each touched necklace independently of its implication-graph solution.

| $m$ | Primitive binary neighbors | Distinct words in the domain | Simultaneous sharpness with default phases |
| --- | ---: | ---: | --- |
| 9 | 16 | 122 | Feasible |
| 15 | 288 | 3,620 | Feasible |
| 21 | 2,568 | 45,556 | Feasible |
| 25 | 3,200 | 68,944 | Feasible |
| 27 | 24,056 | 550,796 | Infeasible |
| 33 | 253,368 | 7,109,252 | Infeasible |

At $m=33$ the default shapes conflict already between the two distinct repeated mask centers with primitive blocks `00001001001` and `00010001001`. Two paths of 39 and 38 implications start at prescribed values and end at opposite values of a single word. They use 16 prescribed words and 14 primitive necklaces. A short verifier checks every implication by a shift exclusion, a prescribed value, or direct enumeration of the 33 possible sharp phases on one local necklace. It also reconstructs the implicated centers. [Conflict certificate](first-ring-33.conflict) · [Independent verifier](check_first_ring_conflict.py)

Each of the 19 centers at $m=33$ separately has a simultaneous extension on its entire primitive neighborhood. The two indicated centers together touch 67,552 primitive necklaces and involve 1,874,932 distinct words. Complementing the decoration colors on either one restores feasibility across this pair. Moving the distinguished mark to the next one on either center, or correcting a $11$ boundary at its other endpoint, also suffices for this pair. These changes preserve the proof on the repeated circles and can be selected independently on distinct mask classes.

## A simultaneous first-neighborhood solution at order 32

Move the distinguished boundary to the next marked bond on precisely five period-11 centers: `00000010001`, `00000100101`, `00001001001`, `00010010101`, and `00010100101`. Keep the original decoration colors and the original correction endpoint on all 19 centers. This yields a verified simultaneous sharp extension on **all 253,368 primitive neighbors** and **all 11,952 repeated-fiber binary necklaces**, a total of 265,320 sharp binary necklaces. The returned independent set selects 3,448,530 out of the 7,109,252 distinct words in this partial domain. Extending it to all binary words at order 32 is a separate condition.

From the repository root, reproduce the construction and its direct post-solve verification with

```sh
c++ -std=c++20 -O3 investigation/first_ring_2sat.cpp -o /tmp/first_ring_2sat
python3 investigation/check_repeated_first_ring.py --native /tmp/first_ring_2sat 33 \
  --variant 00000010001:1:0:0 --variant 00000100101:1:0:0 \
  --variant 00001001001:1:0:0 --variant 00010010101:1:0:0 \
  --variant 00010100101:1:0:0
```

**Allowing every center its own color inversion still gives a contradiction.** Keep the default marked boundaries and the default correction endpoint. Denote the period-11 centers `00000001001`, `00001001001` and `00010001001` by $P,A,B$. Write 1 for complementing a center's decoration colors. Five local path certificates exclude the settings

$$ (A,B)=(0,0),\quad (P,A)=(0,1),(1,1),\quad (P,B)=(0,1),(1,1). $$

The two restrictions involving $P,A$ force $A=0$ for either value of $P$; the two involving $P,B$ force $B=0$. The remaining restriction excludes this combination. Each certificate enumerates its local sharp phases using only the pins at the two named centers. All other centers may therefore be rephased independently. Run `python3 investigation/check_first_ring_conflict.py --flip-cover 33 investigation/first-ring-33-flips.json` to audit the five paths and check that together they exclude all eight orientations of the three named centers. [Five local conflicts](first-ring-33-flips.json)

Run the small examples with `python3 investigation/check_repeated_first_ring.py 9 15 21`. For larger examples, compile `investigation/first_ring_2sat.cpp` with `c++ -O3 -std=c++20` and pass the executable path with `--native`. `--only-center` restricts the test to specified repeated centers. `--variant MASK:START:FLIP:RIGHT` sets three choices on one center: the marked boundary index, complementation of the odd-order colors and correction at the right endpoint of a $11$ pair. Both color and correction options are bits. The canonical conflict can be verified directly with `python3 investigation/check_first_ring_conflict.py 33 investigation/first-ring-33.conflict`. [Python solver and driver](check_repeated_first_ring.py) · [Native solver](first_ring_2sat.cpp)
