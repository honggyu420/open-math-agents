"""Check generic site-mass selectors at all block counts and the uniform three-block rule."""
from functools import lru_cache
from math import gcd
from random import Random

from check_contextual_seven import children
from check_four_rigidity import pair_win
from check_prime_selector_five_runs import blocks
from synthesize_prime_selector import small_necklaces


def weighted(m, s, weights):
    runs = blocks(m, s)
    masses = [sum(weights[v % m] for v in r) for r in runs]
    priority = sorted(range(len(runs)), key=masses.__getitem__, reverse=True)
    winner = priority[0]
    mass = masses[winner]
    doubled = mass
    if len(runs) > 1:
        other = priority[1]
        runner = masses[other]
        clockwise = (other-winner) % len(runs)
        if clockwise % 2:
            doubled = min(mass, 2*(mass-runner))
        else:
            doubled = max(mass, 2*runner)
    partial = 0
    for v in runs[winner]:
        partial += weights[v % m]
        if 2*partial > doubled:
            return v % m
    raise AssertionError("missing weighted quantile")


@lru_cache(maxsize=200000)
def uniform_three(m, s, clipped=True):
    runs = blocks(m, s)
    if len(runs) == 1:
        row = runs[0]
        k = len(row)//2
        if len(row) % 2:
            return row[k] % m
        left, right = row[k-1] % m, row[-1] % m
        return left if pair_win(m, left, right) == left else row[k] % m
    if len(runs) != 3:
        raise ValueError("the uniform rule is proved for one and three blocks")
    priority = sorted(range(3), key=lambda i: (len(runs[i]), 3*runs[i][-1]-i*m), reverse=True)
    a, b = priority[:2]
    left = (b-a) % 3 == 1
    if not clipped:
        return runs[a][0 if left else -1] % m
    size, runner = len(runs[a]), len(runs[b])
    if left:
        rank = max(1, min((size+1)//2, size-runner))
    else:
        rank = min(size, max(size//2, runner) + 1)
    return runs[a][rank-1] % m


def audit(m):
    random = Random(m)
    ranks = list(range(m))
    random.shuffle(ranks)
    # Cardinality dominates the perturbation; all subset sums are distinct.
    weights = [2**(m+1)+2**i for i in ranks]

    @lru_cache(maxsize=None)
    def choose(s):
        return weighted(m, s, weights)

    all_masks = uniform_masks = 0
    for raw in small_necklaces(m, m//2):
        d = tuple(i for i in range(m) if raw>>i & 1)
        if len(d) <= 1:
            continue
        # For generic weights each physical rotation has to be checked.
        rotations = {tuple(sorted((i+h)%m for i in d)) for h in range(m)}
        for s in rotations:
            winner = choose(s)
            for j, f in zip(s, children(s)):
                if j != winner:
                    assert (winner-j)%m%2 == (choose(f)-j)%m%2
            all_masks += 1
        if gcd(m, 3) == 1 and len(blocks(m, d)) <= 3:
            for clipped in (False, True):
                a = uniform_three(m, d, clipped)
                if clipped:
                    assert a in tied_mass_domain(m, d)
                for j, f in zip(d, children(d)):
                    if a != j:
                        assert (a-j)%m%2 == (uniform_three(m, f, clipped)-j)%m%2
                for shift in range(m):
                    shifted = tuple(sorted((i+shift)%m for i in d))
                    assert uniform_three(m, shifted, clipped) == (a+shift)%m
            uniform_masks += 1
    return all_masks, uniform_masks


def tied_mass_domain(m, s):
    """All pointwise limits under generic perturbations of equal site masses."""
    runs = blocks(m, s)
    lengths = [len(r) for r in runs]
    size = max(lengths)
    result = set()
    if len(runs) == 1:
        return {runs[0][(size-1)//2] % m, runs[0][size//2] % m}
    for i, row in enumerate(runs):
        if len(row) != size:
            continue
        runner = max(lengths[:i]+lengths[i+1:])
        for j, count in enumerate(lengths):
            if i == j or count != runner:
                continue
            left = (j-i) % len(runs) % 2 == 1
            if size == runner:
                result.add(row[0 if left else -1] % m)
            elif size >= 2*runner:
                result.update((row[(size-1)//2] % m, row[size//2] % m))
            else:
                threshold = size-runner if left else runner
                result.update((row[threshold-1] % m, row[threshold] % m))
    return result


if __name__ == "__main__":
    for m in (11, 13, 15, 17, 19, 21, 23):
        physical, equivariant = audit(m)
        print(f"m={m}: {physical} physical weighted masks, {equivariant} uniform one/three-block necklaces")
