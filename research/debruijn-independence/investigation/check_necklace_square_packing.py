"""Certify the maximum necklace square-packing count at circumference nine."""

from itertools import product


def necklace_ids(m):
    size = 1 << m
    ids = [-1] * size
    periods = []
    for x in range(size):
        if ids[x] >= 0:
            continue
        y, p = x, 0
        while ids[y] < 0:
            ids[y] = len(periods)
            p += 1
            y = (2 * y % size) | (y >> (m - 1))
        periods.append(p)
    return ids, periods


def check():
    m = 9
    ids, periods = necklace_ids(m)
    target = len(periods) // 2 + 1
    short = [i for i, p in enumerate(periods) if p < m]
    required = m * target - sum(m - periods[i] for i in short)
    assert sorted(periods[i] for i in short) == [1, 1, 3, 3]
    assert required == 251 and required + min(m - periods[i] for i in short) > 256
    rows, incident = [], [[] for _ in periods]
    for base in range(0, 1 << m, 4):
        corners = ids[base:base + 4]
        variables = sorted(set(corners))
        domain = sum(1 << i for i in variables)
        allowed = []
        for values in product((0, 1), repeat=len(variables)):
            chosen = sum(1 << i for i, value in zip(variables, values) if value)
            count = sum((chosen >> i) & 1 for i in corners)
            if count <= 2:
                allowed.append((chosen, count))
        for i in variables:
            incident[i].append(len(rows))
        rows.append((domain, allowed))

    nodes = 0
    all_bits = (1 << len(periods)) - 1

    def search(known, chosen):
        nonlocal nodes
        nodes += 1
        while True:
            previous = known
            least_deficit = 0
            possible_by_row = []
            for domain, allowed in rows:
                options = [(x, count) for x, count in allowed if ((x ^ chosen) & known & domain) == 0]
                if not options:
                    return False
                possible_by_row.append(options)
                least_deficit += 2 - max(count for _, count in options)
                if least_deficit > 256 - required:
                    return False
                intersection, union = domain, 0
                for x, _ in options:
                    intersection &= x
                    union |= x
                chosen |= intersection
                known |= intersection | (domain ^ union)
            if known == previous:
                break
        if bin(chosen | (all_bits ^ known)).count('1') < target:
            return False
        if known == all_bits:
            return True

        remaining = 256 - required - least_deficit
        scores = {}
        for i in range(len(periods)):
            if known & (1 << i):
                continue
            losses = [0, 0]
            for j in incident[i]:
                options = possible_by_row[j]
                high = max(count for _, count in options)
                for value in (0, 1):
                    attainable = max(count for x, count in options if ((x >> i) & 1) == value)
                    losses[value] += high - attainable
            if min(losses) > remaining:
                return False
            if max(losses) > remaining:
                value = losses.index(min(losses))
                return search(known | (1 << i), chosen | (value << i))
            scores[i] = min(losses), max(losses), len(incident[i])
        i = max(scores, key=scores.get)
        return any(search(known | (1 << i), chosen | (value << i)) for value in (0, 1))

    pinned = sum(1 << i for i in short)
    assert not search(pinned, pinned)
    even_orbits = {ids[x] for x in range(1 << m) if bin(x).count('1') % 2 == 0}
    assert len(even_orbits) == 30
    for base in range(0, 1 << m, 4):
        assert sum(ids[x] in even_orbits for x in range(base, base + 4)) == 2
    print(f'm=9 optimum=30 proof search visited {nodes} nodes')


if __name__ == '__main__':
    check()
