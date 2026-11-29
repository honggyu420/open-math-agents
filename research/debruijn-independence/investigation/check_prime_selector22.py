"""Check the ten exceptional marker necklaces giving a full order-22 formula."""
import json
from functools import lru_cache
from pathlib import Path
from check_prime_selector_five_table import all_masks, choose_mask

m = 23
corrections = {}
used = 0
for sites, former, repaired in json.loads(
        Path(__file__).with_name("prime-selector22-repair.json").read_text()):
    used += 1
    assert repaired in sites and former != repaired
    for d in range(m):
        D = tuple(sorted((x+d) % m for x in sites))
        assert D not in corrections
        old = choose_mask(m, D)
        assert old == (None if former is None else (former+d) % m)
        corrections[D] = (repaired+d) % m


@lru_cache(maxsize=None)
def corrected(length, D):
    assert length == m
    if D in corrections:
        return corrections[D]
    return choose_mask(m,D)


if __name__ == "__main__":
    assert used == 10
    all_masks(22, corrected, complete=True)
