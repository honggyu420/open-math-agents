"""Independently enumerate pair orientations and verify the three-mark classification."""
from itertools import combinations, product
from math import comb

from check_contextual_seven import candidates, children
from check_prime_selector_five_runs import blocks


def nae_colorings(t):
    """List both colors on 1..t-2, forbidding monochromatic a+b+c=t."""
    clauses = [tuple(sorted({a - 1, b - 1, t - a - b - 1}))
               for a in range(1, t) for b in range(a, (t - a)//2 + 1)]
    results = []

    def visit(values):
        changed = True
        while changed:
            changed = False
            for row in clauses:
                missing = [j for j in row if values[j] < 0]
                known = {values[j] for j in row if values[j] >= 0}
                if len(known) == 2:
                    continue
                if not missing:
                    return
                if len(missing) == 1 and known:
                    values[missing[0]] = 1 - next(iter(known))
                    changed = True
        if -1 not in values:
            results.append(tuple(values))
            return
        j = values.index(-1)
        for bit in range(2):
            revised = values.copy()
            revised[j] = bit
            visit(revised)

    visit([-1] * (t - 2))
    return results


def audit(m):
    t = (m - 3)//2
    result = set(nae_colorings(t))
    standard = tuple(int(3*p > t) for p in range(1, t - 1))
    expected = set() if t % 3 == 0 else {standard, tuple(1 - x for x in standard)}
    assert result == expected
    if not result:
        return
    for core in result:
        for tail in product(range(2), repeat=2):
            colors = core + tail

            def leader(pair):
                a, b = pair
                if not (b - a) % 2:
                    a, b = b, a
                gap = (b - a) % m
                return (a, b)[colors[(gap - 3)//2]]

            one = 0
            for b, c in combinations(range(2, m - 1), 2):
                if c - b < 2:
                    continue
                s = (0, b, c)
                domain = set(candidates(m, s, [leader(x) for x in children(s)]))
                groups = blocks(m, s)
                if len(groups) == 1:
                    x, y, z = (value % m for value in groups[0])
                    assert domain == {y, leader(tuple(sorted((x, z))))}
                    one += 1
                else:
                    assert len(domain) == 1
            assert one == 3 * comb(t, 2)


if __name__ == "__main__":
    for m in range(11, 102, 2):
        audit(m)
    print("Every odd circumference from 11 through 101 passed direct NAE and triple-domain checks.")
