"""Verify a lower and an upper bound on a specified order-32 necklace repair."""
from collections import defaultdict, deque
from functools import lru_cache
import gzip
import json
from pathlib import Path

from check_forest_order32_delta import N, MASK, prior_membership

HERE = Path(__file__).resolve().parent
CIRCLE_MASK = 2 * MASK + 1


def rotations(z):
    start = z
    while True:
        yield z
        z = ((z << 1) & CIRCLE_MASK) | (z >> N)
        if z == start:
            break


def windows(circle):
    return [z & MASK for z in rotations(circle)]


def incident(words):
    return {min(rotations(w | b)) for w in words for b in (0, 1 << N)}


@lru_cache(None)
def allowed_patterns(period, minimum):
    """All independent traces attaining the requested minimum on one odd circle."""
    patterns = []

    def extend(i, trace, count):
        if count + (period - i + 1) // 2 < minimum:
            return
        if i == period:
            if period == 1 or not (trace & 1 and trace & (1 << (period - 1))):
                patterns.append(trace)
            return
        extend(i + 1, trace, count)
        if i == 0 or not (trace & (1 << (i - 1))):
            extend(i + 1, trace | (1 << i), count + 1)

    extend(0, 0, 0)
    ones = [sum(1 << j for j, trace in enumerate(patterns) if trace & (1 << i))
            for i in range(period)]
    return (1 << len(patterns)) - 1, ones


def contradicts(rows, incidence, pins):
    """Filter possible traces by pins and propagate unanimous word memberships."""
    queue = deque(pins)
    fixed = {}
    remaining = {}
    while queue:
        word, value = queue.popleft()
        if word in fixed:
            if fixed[word] != value:
                return True
            continue
        fixed[word] = value
        for row, i in incidence[word]:
            words, full, ones = rows[row]
            previous = remaining.get(row, full)
            new = previous & (ones[i] if value else full ^ ones[i])
            if not new:
                return True
            if new == previous:
                continue
            remaining[row] = new
            for w, take in zip(words, ones):
                selected = new & take
                if selected == new:
                    queue.append((w, True))
                elif not selected:
                    queue.append((w, False))
    return False


def verify():
    source = json.loads(gzip.decompress((HERE / "forest-order32-boundary-cores.json.gz").read_bytes()))
    target, cores, repair = source["target"], source["cores"], source["repair"]
    before = prior_membership()
    center = windows(target)
    period = len(center)
    seed = set(center)
    assert target == min(rotations(target)) and period == len(seed)
    active = set(seed)
    for core in cores:
        assert core and len(core) == len(set(core)) and active.isdisjoint(core)
        assert all(0 <= w <= MASK for w in core)
        active.update(core)
    circle_ids = set(source["proof_circles"])
    assert target in circle_ids and all(c == min(rotations(c)) for c in circle_ids)
    rows = []
    incidence = defaultdict(list)
    for circle in sorted(circle_ids):
        words = windows(circle)
        minimum = len(words) // 2 if circle == target else sum(before(w, False) for w in words)
        full, ones = allowed_patterns(len(words), minimum)
        assert full
        row = len(rows)
        rows.append((words, full, ones))
        for i, w in enumerate(words):
            incidence[w].append((row, i))
    for core in cores:
        assert contradicts(rows, incidence, ((w, before(w, False)) for w in core))
    center_min = min(sum(before(w, False) != bool((i - h) % period % 2)
                         for i, w in enumerate(center)) for h in range(period))
    print(f'{len(cores)} disjoint contradictory boundary sets on {len(rows)} circles; '
          f'the target requires {center_min} further changes, hence at least {len(cores)+center_min} overall.')

    flips = set(repair)
    assert len(flips) == len(repair) and all(0 <= w <= MASK for w in flips)
    after = lambda w: before(w, False) ^ (w in flips)
    for w in flips:
        if after(w):
            left, right = (2*w) & MASK, w // 2
            for z in (left, left + 1, right, right + (1 << (N-1))):
                assert z == w or not after(z)
    for circle in incident(flips) | {target}:
        words = windows(circle)
        assert sum(map(after, words)) >= sum(before(w, False) for w in words)
    assert sum(map(after, center)) == period // 2
    gain = sum(1 if after(w) else -1 for w in flips)
    print(f'A {len(flips)}-word repair saturates the target, gains {gain} in the full set, '
          'and preserves or increases the count on every circle.')


if __name__ == "__main__":
    verify()
