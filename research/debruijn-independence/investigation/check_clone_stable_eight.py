"""Global eight-descent selector and its extension to separated even-spaced clusters."""
import argparse
from collections import Counter
from functools import lru_cache
import gzip
from itertools import combinations
import json
from pathlib import Path
import random
import struct
import subprocess
from tempfile import TemporaryDirectory

from check_contextual_seven import BASES, candidates, children, contextual_low, normalized_grid, realize
from check_prime_selector_five_runs import blocks
from check_prime_selector_five_table import choose_mask
from check_seven_switches import write_five_table
from check_universal_eight import build, contextual_geometries, small_physical
from universal_eight import make_selector, table_id, tables

HERE = Path(__file__).resolve().parent
FIXED = (234128, 471233, 234983)


def variant():
    endpoint = bytearray(tables(HERE)[0])
    for key in FIXED:
        shift = 2 * (key % 4)
        assert (endpoint[key // 4] >> shift) & 3 == 2
        endpoint[key // 4] &= ~(3 << shift)
    data = gzip.decompress((HERE.parent / 'certificates' / 'clone-stable-seven-ties.bin.gz').read_bytes())
    keys = tuple(v for v, in struct.iter_unpack('<Q', data))
    assert tuple(sorted(set(keys))) == keys and len(keys) == 357
    return bytes(endpoint), set(keys)


def contextual_sixes():
    for base in BASES:
        for inserted in range(75):
            raw = tuple(sorted([2 * x for x in base] + [2 * inserted + 1]))
            i = raw.index(2 * inserted + 1)
            grid = normalized_grid(150, raw, 6)
            for bit in (0, 1):
                original = iter((0, 0, 1, 0, 0))
                parity = tuple(bit if j == i else next(original) for j in range(6))
                m, s = realize(grid, parity, 6)
                if len(blocks(m, s)) == 5 and any(
                        contextual_low(m, child) != choose_mask(m, child) for child in children(s)):
                    yield m, s


def possible_maxima(m, s, start):
    # Scores from the later endpoint, in units with circumference 105.
    order = [(start + k) % 6 for k in range(6)]
    rank = sorted(range(6), key=lambda i: 15 * s[i] % m)
    coarse = [0] * 6
    for k, i in enumerate(order):
        coarse[i] = 7 * (15 * s[i] // m) + 105 * (i < start) - 15 * k

    def feasible(i):
        edges = [(u, v, 1) for u, v in zip(rank, rank[1:])]
        edges.append((rank[-1], rank[0], 1 - 42))
        edges.extend((j, i, 1 - 6 * (coarse[i] - coarse[j])) for j in range(6) if j != i)
        val = [0] * 6
        for _ in range(6):
            changed = False
            for u, v, lower in edges:
                if val[v] < val[u] + lower:
                    val[v] = val[u] + lower
                    changed = True
            if not changed:
                return True
        return False

    return [k for k, i in enumerate(order) if feasible(i)]


def clone_audit(table, low):
    sizes = Counter()
    rows = {}
    pin_keys = {}
    for m, s in contextual_sixes():
        opts = candidates(m, s, [low(m, child) for child in children(s)])
        sizes[6, len(opts)] += 1
        if len(opts) == 2:
            i = next(i for i, a in enumerate(s) if (s[(i + 1) % 6] - a) % m % 2 == 0)
            key = table_id(m, s[i:] + s[:i])
            ranks = possible_maxima(m, s, (i + 1) % 6)
            code = (table[key // 4] >> (2 * (key % 4))) & 3
            assert all((code >> (k % 2)) & 1 == 0 for k in ranks)
            rows[key] = ranks
        for x in s:
            for offset in (-2, 2):
                xp = (x + offset) % m
                c = tuple(sorted(s + (xp,)))
                forecast = [low(m, q) for q in children(c)]
                opts = candidates(m, c, forecast)
                sizes[7, len(opts)] += 1
                collapse = lambda y: x if y == xp else y
                assert collapse(low(m, c)) == low(m, s)
                for j, actual in zip(c, forecast):
                    lower = s if j in (x, xp) else tuple(y for y in s if y != j)
                    assert collapse(actual) == low(m, lower)
                if len(opts) == 2:
                    a, b = opts
                    if (b - a) % m % 2:
                        a, b = b, a
                    j = c.index(a)
                    order = c[j:] + c[:j]
                    key = table_id(m, order)
                    for u, v in zip(order, order[1:] + order[:1]):
                        key = 2 * key + (v - u) % m % 2
                    for u in order:
                        key = 2 * key + (forecast[c.index(u)] - u) % m % 2
                    allowed = [w for w in (a, b) if collapse(w) == low(m, s)]
                    if len(allowed) == 1:
                        bit = int(allowed[0] == b)
                        assert pin_keys.setdefault(key, bit) == bit
    assert set(rows) == {*FIXED, 487040, 471290}
    assert sizes == {(6, 1): 43, (6, 2): 5, (7, 1): 430, (7, 2): 146}
    assert len(pin_keys) == 25
    print('six affine ranks', sorted(rows.items()), flush=True)
    print('48 contextual six chambers, 576 physical clone tests, 25 consistent endpoint pins', flush=True)


def clusters(m, s, denominator):
    # An arc of span <m/denominator has exactly one cyclic cut on its complement.
    cut = [i for i, x in enumerate(s) if len(s) == 1
           or ((s[(i + 1) % len(s)] - x) % m) * denominator >= m]
    if not 1 <= len(cut) <= 8:
        return None
    groups = []
    for a, b in zip(cut, cut[1:] + cut[:1]):
        size = (b - a) % len(s) or len(s)
        group = tuple(s[(a + i) % len(s)] for i in range(1, size + 1))
        if (group[-1] - group[0]) % m * denominator >= m:
            return None
        if any((y - x) % m % 2 for x, y in zip(group, group[1:])):
            return None
        groups.append(group)
    for one, two in combinations(groups, 2):
        for x in one:
            for y in two:
                r = 105 * (y - x) % m
                if min(r, m - r) * denominator <= 420 * m:
                    return None
    return groups


def make_cluster_selector(denominator=10**7):
    assert denominator > 1000
    low = make_selector(table_data=variant())

    def short_first(m, s):
        if len(s) == 1:
            return s[0]
        return next((y for x, y in zip(s, s[1:] + s[:1]) if 15 * ((y - x) % m) > 14 * m), None)

    @lru_cache(maxsize=100000)
    def elect(m, s):
        if len(s) <= 7 or len(blocks(m, s)) <= 3:
            return low(m, s)
        first = short_first(m, s)
        if first is not None:
            return first
        groups = clusters(m, s, denominator)
        if groups is None:
            return low(m, s) if len(s) == 8 else None
        reps = tuple(sorted(group[0] for group in groups))
        # Separation from the 1/15 wall means representatives of a non-short
        # top with at least two clusters cannot form a short arc themselves.
        assert short_first(m, reps) is None
        w = low(m, reps)
        group = next(g for g in groups if g[0] == w)
        cap = 7 - (len(s) - len(group))
        if cap < 1:
            return group[0]
        reduced = tuple(sorted((set(s) - set(group)) | set(group[:cap])))
        win = low(m, reduced)
        assert win in group
        return win

    return elect


def physical_samples():
    rng = random.Random(832993)
    denom = 10**7
    elect = make_cluster_selector(denom)
    tested = largest = most_blocks = 0
    for m in (10000000019, 10000000033):
        assert all(m % d for d in (2, 3, 5, 7))
        for trial in range(500):
            count = rng.randint(5, 8)
            while True:
                centers = sorted(rng.sample(range(m), count))
                if all(denom * min(105 * (u-v) % m, 105 * (v-u) % m) > 1000 * m
                       for u, v in combinations(centers, 2)):
                    break
            physical = [x + 2 * d for x in centers for d in
                        sorted(rng.sample(range(190), rng.randint(1, 7)))]
            shift = rng.randrange(m) if trial % 2 else -physical[rng.randrange(len(physical))]
            s = tuple(sorted((x + shift) % m for x in physical))
            assert len(clusters(m, s, denom)) == count
            winner = elect(m, s)
            assert winner in s
            for i, x in enumerate(s):
                if x != winner:
                    w = elect(m, s[:i] + s[i + 1:])
                    assert (w - x) % m % 2 == (winner - x) % m % 2
                    tested += 1
            rotated = tuple(sorted((x + 12345) % m for x in s))
            assert elect(m, rotated) == (winner + 12345) % m
            largest = max(largest, len(s))
            most_blocks = max(most_blocks, len(blocks(m, s)))
    print('physical deletion checks', tested, 'maximum sample size/odd gaps', largest, most_blocks, flush=True)


def all_eight(endpoint, keys):
    with TemporaryDirectory() as directory:
        work = Path(directory)
        five, switch, cutoff, ties, records = (work / n for n in ('five', 'switch', 'cutoff', 'ties', 'cells'))
        write_five_table(five)
        switch.write_bytes(endpoint)
        ties.write_bytes(b''.join(struct.pack('<Q', k) for k in sorted(keys)))
        data = bytearray([16, 0] * 450)
        for (a, b, cmp), (cut, frac) in json.loads((HERE / 'prime-selector-five-table.json').read_text()):
            i = 2 * ((15 * a + b) * 2 + cmp)
            data[i:i + 2] = bytes((cut, frac))
        cutoff.write_bytes(data)
        counts = Counter()
        with records.open('wb') as out:
            for row, odd in contextual_geometries():
                counts[odd] += 1
                out.write(row)
        assert counts == {5: 838222, 7: 72469}
        command = [build(work, HERE, 'check_universal_eight'), *map(str, (five, switch, cutoff, ties, records)), 'context']
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        print(result.stdout, end='', flush=True)
        assert '1135402 feasible branch combinations, 142296 inconsistent' in result.stdout


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--full', action='store_true', help='enumerate all contextual eight geometries')
    opts = args.parse_args()
    endpoint, keys = variant()
    low = make_selector(table_data=(endpoint, keys))
    clone_audit(endpoint, low)
    physical_samples()
    for m in (23, 29):
        print(f'm={m}: {small_physical(low, m)} eight-necklaces passed direct tests', flush=True)
    if opts.full:
        all_eight(endpoint, keys)
