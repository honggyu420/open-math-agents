"""Lift compatible pure/almost-pure choices to all admissible masks on an odd circle."""
from functools import lru_cache

from check_prime_selector_five_runs import blocks


def coordinates(gaps):
    points = [0]
    for d in gaps[:-1]:
        points.append(points[-1]+d)
    return tuple(points)


def skeleton_key(m, sites):
    """Return a canonical gap list and the original site's index at its root."""
    gaps = tuple((b-a) % m or m for a, b in zip(sites, sites[1:]+sites[:1]))
    even = [i for i, g in enumerate(gaps) if g%2 == 0]
    if len(even) == 1:
        start = even[0]
    elif not even:
        start = min(range(len(gaps)), key=lambda i: gaps[i:]+gaps[:i])
    else:
        raise ValueError("mask outside the pure/almost-pure skeleton")
    return gaps[start:]+gaps[:start], start


def chooser(m, skeleton):
    """skeleton(key) is a clockwise rank from its rotation-canonical root."""
    def favorite(groups):
        largest = max(map(len, groups))
        reps = tuple(sorted(r[-1] % m for r in groups if len(r) == largest))
        return get(reps)

    @lru_cache(maxsize=None)
    def get(s):
        runs = blocks(m, s)
        if len(s)-len(runs) <= 1:
            key, start = skeleton_key(m, s)
            return s[(start+skeleton(key)) % len(s)]
        leader = favorite(runs)
        win = next(i for i, row in enumerate(runs) if row[-1] % m == leader)
        row = runs[win]
        if len(row) == 1:
            return row[0] % m
        other = runs[:win]+runs[win+1:]
        for i in range(1, len(row)):
            # A formal observer at the prefix endpoint is sufficient:
            # every other point of the prefix is on its earlier side,
            # but the prefix's own representative counts as prefix also.
            p = row[i-1] % m
            selected = favorite(other+[row[:i],row[i:]])
            if selected == p or (selected-p) % m % 2 == 1:
                return p
        return row[-1] % m

    return get
