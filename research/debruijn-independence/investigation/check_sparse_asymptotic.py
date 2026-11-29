"""Replay the glued cut, both shifts, the top-pair optimum and the loss bound."""
import argparse
from math import comb, gcd

from check_induced import get_colors, graph_check, words


def necklaces(m, k):
    # A shift by i fixes words repeating a block of gcd(i,m) letters.
    fixed = 0
    for i in range(m):
        block = gcd(i, m)
        repeats = m // block
        if k % repeats == 0:
            fixed += comb(block, k // repeats)
    return fixed // m


def check(n, k_max):
    if n % 2 or not 5 <= k_max <= n // 2:
        raise ValueError("need n even and 5 <= K <= n/2")
    colors = {}
    changes = 0
    upper = 0
    for k in range(1 if k_max % 2 else 2, k_max + 1, 2):
        new, orbit_count = get_colors(n, k)
        assert orbit_count == necklaces(n + 1, k)
        contribution = (comb(n + 1, k) - orbit_count) // 2
        common = colors.keys() & new.keys()
        assert all(sum(u) == k - 2 for u in common)
        changes += sum(colors[u] != new[u] for u in common)
        colors.update(new)
        upper += contribution

    chosen = set()
    top_count = 0
    for weight in range(k_max + 1):
        for word in words(n, weight):
            if colors[word[:-1]] == 0 and colors[word[1:]] == 1:
                chosen.add(int("".join(map(str, word)), 2))
                top_count += weight >= k_max - 1
    assert top_count == contribution
    graph_check(chosen, n, simple=False)
    assert 0 <= upper - len(chosen) <= changes
    print(f"n={n} K={k_max} selected={len(chosen)} looped_bound={upper} "
          f"gap={upper-len(chosen)} changes={changes} top_pair={top_count}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("K", type=int, nargs="+")
    args = parser.parse_args()
    for value in args.K:
        check(args.n, value)
