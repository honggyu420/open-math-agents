# The exact independence number at order 46

Among the 70,368,744,177,664 binary words of length 46, the largest simple-graph independent set has **34,435,768,427,368** words. With the loops at the constant words retained, the largest has **34,435,768,427,367** words.

The upper bound uses the number of binary rotation necklaces of length 47. Since 47 is prime, this count is \((2^{47}+2\cdot46)/47=2{,}994{,}414{,}645{,}860\). Lichiardopol's simple-graph upper bound is one plus \(2^{45}\) minus one quarter of that number. The [certificate](../certificates/descent-46.bits.gz) attains it.

## Reproduction

The compressed file is 12,906,906 bytes. It unpacks to a Fibonacci-indexed membership table with 2,971,215,073 indexed positions, including the unused position zero. From the research directory run

```sh
c++ -O3 -std=c++20 investigation/verify_descent_certificate.cpp -o /tmp/check-descent
gzip -dc certificates/descent-46.bits.gz > /tmp/descent-46.bits
/tmp/check-descent 46 /tmp/descent-46.bits
```

The raw SHA-256 is `e3ef946f336278b75baa3dc47f986ab2a0dbc27e777dadcbb67aa685283fa2c3`. The verifier reports

```text
order 46, verified independent set of 34435768427368, necklace upper bound 34435768427368, deficit 0
141358273 circular masks with at least two descents, 0 with shorter period, 2994414645860 binary necklaces accounted for
```

Each nonempty linear descent mask gives one membership bit. On the 47 words with no descent, precisely the even-weight words are selected. The [integer verifier](verify_descent_certificate.cpp) traverses all circular descent masks and checks the actual consecutive omissions for independence. It counts the selected words separately by their linear descent sets and cross-checks the full coverage against Burnside's formula. Toggling all 47 nondecreasing words produces the loop-retained witness, one word smaller. [Counting and transfer proof](descent-quotient.md)

## How the witness was found

The [angular sector search](sector-selectors.md) fixed all masks with at most five odd cyclic gaps by the five-block table. This left 36,959,426 higher necklaces before pruning. The surviving rank variables gave 51,291,349 signed equivalence classes, 103,895,978 short clauses, and 2,554,542 longer clauses. Eliminating pure literals and extending the satisfying assignment yielded a leader for all 141,358,274 nonempty circular masks. The certificate can be checked without any of these search choices or a SAT solver.
