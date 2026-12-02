# The exact independence number at order 52

The largest independent set in the simple binary de Bruijn graph on length-52 words has **2,209,313,024,747,791** vertices. With both constant loops retained the maximum is **2,209,313,024,747,790**. The graph has $2^{52}=4,503,599,627,370,496$ vertices.

The construction stores just 752,091 choices. In a circular binary word of length 53, mark each occurrence of 10. The gaps between marks are all at least two. There are 56,010 rotation classes of nonempty masks whose gaps are all odd and 696,081 with exactly one even gap. The certificate gives an index on each all-odd mask and an endpoint of the even gap on each mask of the second kind. The [lifting theorem](skeleton-lifting.md) proves that consistent choices on these two families extend to every mask. The word is selected according to the parity of the chosen visible position. Nondecreasing words use the explicit weight-parity rule in the theorem.

Since 53 is prime, there are $(2^{53}-2)/53$ nonconstant binary necklaces, each of length 53. Each contributes 26 selected omissions of a bit, the most allowed on an odd cycle. The two constant necklaces each contribute one in the simple graph and zero with loops. Each length-52 word is counted twice across these completions. This gives the stated numbers and proves optimality. The argument uses an integer certificate and a mathematical lifting proof. The general even-order Lean target remains open.

## Replaying the certificate

The [compressed rank stream](../certificates/prime-skeleton-52.ranks.gz) occupies 42,829 bytes. The uncompressed stream has SHA-256 `53bd9e6355b3baa5bd23759b417cf1a72e3cdff2fa2d60f50e15ff2e789c5493`.

```sh
c++ -O3 -std=c++17 investigation/prime_skeleton_sat.cpp -o /tmp/check-prime-skeleton
gzip -dc certificates/prime-skeleton-52.ranks.gz > /tmp/order-52.ranks
/tmp/check-prime-skeleton check 53 /tmp/order-52.ranks
```

The [integer checker](prime_skeleton_sat.cpp) visits every required skeleton deletion and reports

```text
53: 56010 pure, 696081 one-even, 1221537 variables
checked 1165527 required skeleton deletions
```

The same executable can generate the 10,192,880-clause search instance with its `emit` command. Checking the rank stream needs no SAT solver. A [separate implementation](check_skeleton_words.py) enumerates gap compositions, compares physical distances, and evaluates actual words and shifts. Run `python3 investigation/check_skeleton_words.py 53 certificates/prime-skeleton-52.ranks.gz --samples 384` for the complete skeleton replay plus sampled word tests. The bundled order-16 certificate permits an exhaustive physical-word test with `python3 investigation/check_skeleton_words.py 17 certificates/prime-skeleton-16.ranks.gz`. The [split checker](check_skeleton_lift.py) evaluates the recursive lift against every physical split and deletion at smaller orders, including circumference 31 with the bundled order-30 certificate. The [endpoint-bit formulation](skeleton-endpoint-bits.md) gives an additional independent test.
