"""Sharp-pattern obstruction at nine descents with only six-descent words fixed."""
from collections import Counter
from itertools import product

from check_contextual_seven import children
from universal_eight import make_selector

M = 43
S = (0, 3, 6, 13, 18, 21, 28, 31, 36)
PROTECTED = (3, 6, 18, 21, 31, 36)
LEADERS = {
    (3, 6): (36, 18, 13, 36, 13, 36, 0),
    (3, 18): (31, 13, 31, 6, 31, 36, 21),
    (3, 31): (28, 36, 18, 36, 28, 36, 0),
    (6, 21): (28, 36, 18, 36, 13, 36, 0),
    (6, 36): (3, 0, 0, 21, 0, 31, 0),
    (18, 21): (28, 6, 36, 6, 31, 28, 6),
    (31, 36): (3, 0, 0, 0, 21, 6, 21),
}


def sharp(r, x):
    """Omission membership of the odd-cycle maximum with its 00 edge at r."""
    return (x - r - 1) % M % 2


def endpoint_costs():
    choose = make_selector()
    costs = {}
    for pair, recorded in LEADERS.items():
        sites = tuple(x for x in S if x not in pair)
        lower = tuple(choose(M, f) for f in children(sites))
        assert lower == recorded
        prescribed = {}
        for x, a in zip(sites, lower):
            prescribed[x] = 1 - (a - x) % M % 2
            prescribed[(x + 1) % M] = 1 - prescribed[x]
        for r in range(M):
            prediction = tuple(sharp(r, x) for x in pair)
            errors = sum(sharp(r, x) != value for x, value in prescribed.items())
            key = pair + prediction
            costs[key] = min(errors, costs.get(key, 100))
    return costs


def verify_forced_bits(costs, neighbors):
    predicted = {}
    for i in PROTECTED:
        options = set()
        for r in range(M):
            for j in neighbors[i]:
                a, b = sorted((i, j))
                if not any(
                    costs.get((a, b, x, y)) == 0
                    and (x if j == a else y) == sharp(r, j)
                    for x, y in product(range(2), repeat=2)
                ):
                    break
            else:
                options.add(sharp(r, i))
        predicted[i] = options
    assert list(predicted.values()) == [{0}, {1}, {0}, {1}, {0}, {1}]
    assert all(any(sharp(r, i) not in domain for i, domain in predicted.items())
               for r in range(M))
    print("Forced nine-circle values", predicted)


def verify_minimum(costs, neighbors):
    # The seven-circle missing i,j shares the omission j with the eight-circle
    # missing i, and the omission i with the eight-circle missing j.
    incident = [(PROTECTED.index(i), neighbors[i].index(j),
                 PROTECTED.index(j), neighbors[j].index(i)) for i, j in LEADERS]
    signatures = {
        (i, value): {tuple(sharp(r, j) for j in neighbors[i]) for r in range(M)
                     if sharp(r, i) == value}
        for i in PROTECTED for value in range(2)
    }
    minima = Counter()
    parent_signatures = {tuple(sharp(r, i) for i in PROTECTED) for r in range(M)}
    for parent in parent_signatures:
        best = 100
        for rows in product(*(signatures[key] for key in zip(PROTECTED, parent))):
            error = sum(
                costs.get((i, j, rows[v][b], rows[u][a]), 100)
                for (i, j), (u, a, v, b) in zip(LEADERS, incident)
            )
            best = min(best, error)
        minima[best] += 1
    assert minima == {2: 2, 4: 4, 6: 6}
    print("Minimum discrepancies by distinct parent signatures", dict(sorted(minima.items())))


def verify_distinct_words():
    words = set()
    free = (0, 13, 28)
    for lengths in product(range(1, 7), repeat=3):
        run = dict.fromkeys(S, 1)
        run.update(zip(free, lengths))
        parent = sum(1 << ((j - u) % M) for j in S for u in range(run[j]))
        for pair in LEADERS:
            i, j = pair
            sub = parent ^ (1 << i) ^ (1 << j)
            for k in S:
                if k in pair:
                    continue
                for omitted in (k, (k + 1) % M):
                    # First retained bit is the low bit of the linear word.
                    word = ((sub >> (omitted + 1)) | (sub << (M - omitted - 1)))
                    word &= (1 << (M - 1)) - 1
                    descent_mask = word & ~(word >> 1) & ((1 << (M - 2)) - 1)
                    assert bin(descent_mask).count("1") == 6
                    assert word not in words
                    words.add(word)
    print(f"Distinct protected six-descent words across the 216 lifts: {len(words)}")
    assert len(words) == 216 * 7 * 14


if __name__ == "__main__":
    neighbors = {i: tuple(sorted(j for pair in LEADERS if i in pair for j in pair if j != i))
                 for i in PROTECTED}
    penalties = endpoint_costs()
    verify_forced_bits(penalties, neighbors)
    verify_minimum(penalties, neighbors)
    verify_distinct_words()
