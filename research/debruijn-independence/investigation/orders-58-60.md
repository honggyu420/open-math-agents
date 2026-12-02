# Exact maxima at orders 58 and 60

The maximum numbers of independent binary words at these two orders are as follows. Adjacent words are a one-place shift apart with one new final bit.

| Order | Words in the graph | Simple maximum | Maximum retaining both constant loops |
| ---: | ---: | ---: | ---: |
| 58 | 288,230,376,151,711,744 | 141,672,557,769,485,434 | 141,672,557,769,485,433 |
| 60 | 1,152,921,504,606,846,976 | 567,010,576,036,154,251 | 567,010,576,036,154,250 |

The circle lengths $m=n+1$ are 59 and 61, both prime. The [lifting theorem](skeleton-lifting.md) constructs the independent set from compatible choices on just the circle masks of descent positions with zero or one even gap. On each nonconstant binary necklace the construction selects exactly $(m-1)/2$ omissions. The two constant necklaces and double counting give the simple maximum $1+(m-1)(2^m-2)/(4m)$, one larger than the loop-retained maximum. The same method gives the [order-52 result](order-52.md).

| Order | Compressed witness | Pure ranks | Endpoint bits | Required deletion incidences |
| ---: | --- | ---: | ---: | ---: |
| 58 | [271,984 bytes](../certificates/prime-skeleton-58.ranks.gz) | 271,913 | 3,761,840 | 6,329,656 |
| 60 | [461,822 bytes](../certificates/prime-skeleton-60.ranks.gz) | 461,529 | 6,601,569 | 11,123,417 |

## Verification

One checker reconstructs the physical sites from bitmasks and compares clockwise deletion parities. A separate checker interprets the same certificate through [tilings of weight two and three](skeleton-tilings.md), ranks linear compositions directly, and checks the [binary endpoint identities](skeleton-endpoint-bits.md). It independently decodes the pure ranks from the unique equal pair on every pure cycle and checks the endpoint implications on every larger almost-pure mask. The two programs agree at circle lengths 53, 59 and 61. Their checks cover every certificate constraint. The mathematical proof supplies the extension to all words.

From the companion directory run

```sh
c++ -O3 -std=c++17 investigation/prime_skeleton_sat.cpp -o /tmp/check-physical
c++ -O3 -std=c++17 investigation/check_skeleton_tilings.cpp -o /tmp/check-tilings
gzip -dc certificates/prime-skeleton-58.ranks.gz > /tmp/58.ranks
gzip -dc certificates/prime-skeleton-60.ranks.gz > /tmp/60.ranks
/tmp/check-physical check 59 /tmp/58.ranks
/tmp/check-tilings 59 /tmp/58.ranks
/tmp/check-physical check 61 /tmp/60.ranks
/tmp/check-tilings 61 /tmp/60.ranks
```

The raw SHA-256 hashes are `e0454a774a2afb97df70c58e37fe225bbe425913f3251cef39159bd1fd88cc36` at order 58 and `7633a5f02d660a3f00c09afbde17c80c308c5d0d11bc56d65364e9264d0823d4` at order 60. The SAT search used 3,535,810 variables at circumference 59 and 6,204,914 at circumference 61. Certificate verification uses integer arithmetic and requires no SAT solver.

An assignment at every prime circumference, and a construction that handles all composite circumferences, remain open. These are finite research results for the full graphs at the displayed orders.
