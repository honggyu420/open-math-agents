"""Third-layer distance rules for the fourth-balanced binary construction.

The same formulas accept ordinary integers or Z3 integer expressions. The
concrete version needs only Python's standard library.
"""


def order14_distance(a, b, c):
    """Earlier fourth-balanced rule with full completions through order 14."""
    if all(isinstance(value, int) for value in (a, b, c)):
        from check_five_boundary import split_three
        if c == 1 and a % 2 and b % 2 and a > b > 1:
            return max(3, min(b + 2, a - 4))
        if a % 2 == 0 and b == 1 and a == c + 2:
            return a // 2
        return split_three(a, b, c, cover_triples=True)

    from certify_gap_rule import refined_placement
    from z3 import And, If
    odd_tail = And(c == 1, a % 2 == 1, b % 2 == 1, a > b, b > 1)
    smaller = If(b + 2 <= a - 4, b + 2, a - 4)
    return If(odd_tail, If(smaller >= 3, smaller, 3),
              If(And(a % 2 == 0, b == 1, a == c + 2), a / 2,
                 refined_placement(a, b, c, cover_triples=True)))


def split_distance(a, b, c, *, even_gap='threshold', unit_gap='middle'):
    """Place the split in the first gap of an oriented three-one necklace.

    The default rule has full completions at even orders six through sixteen.
    The additional settings are used to prove the two independent switch
    theorems in sparse-switches.md.
    """
    if all(isinstance(value, int) for value in (a, b, c)):
        def choose(condition, yes, no):
            return yes if condition else no

        def both(*conditions):
            return all(conditions)

        def half(x):
            return x // 2
    else:
        from z3 import And as both, If as choose

        def half(x):
            return x // 2 if isinstance(x, int) else x / 2

    def smaller(x, y):
        return choose(x <= y, x, y)

    def larger(x, y):
        return choose(x >= y, x, y)

    if even_gap == 'threshold':
        keep = both(b < c, c < a, a < 3 * c)
    elif even_gap == 'consecutive':
        keep = both(b + 1 == c, c + 1 == a)
    elif even_gap == 'initial':
        keep = both(b < c, c < a)
    elif even_gap == 'all-switched':
        keep = False
    else:
        raise ValueError(f'unknown even-gap rule {even_gap!r}')

    even_b = choose(keep, a - 1, a - 2)
    if unit_gap == 'middle':
        middle = half(half(a + c + 2))
        unit_b = choose(both(c <= a, a <= c + 4), middle, 2)
    elif unit_gap == 'second':
        unit_b = 2
    else:
        raise ValueError(f'unknown unit-gap rule {unit_gap!r}')
    odd_b = choose(b == 1, unit_b, choose(b > a, a - half(b + c), 2))
    even_a = choose(b % 2 == 0, even_b, odd_b)

    nearest_odd = 2 * half(half(a - 1)) + 1
    odd_tail = both(a > b, b > 1, b % 2 == 1)
    unit_c = choose(odd_tail, larger(b - 2, nearest_odd), a - 2)
    tie = choose(both(c > 1, c < a, c % 2 == 1), a - c + 1, a - c - 1)
    odd_a = choose(c == 1, unit_c, choose(a == b, tie, choose(a < b, a - c + 1, b + 1)))
    return larger(1, smaller(a - 1, choose(a % 2 == 0, even_a, odd_a)))


def symmetric_distance(a, b, c):
    """Fourth-balanced seed with reverse-complement-invariant completions through order 12."""
    base = split_distance(a, b, c, even_gap='consecutive')
    if all(isinstance(value, int) for value in (a, b, c)):
        if a % 2 == 0 and b == 1 and c == 2:
            return a - 2 if a >= 8 else 1 if a == 4 else min(2, a - 1)
        if a == 5 and b >= 5 and b % 2 and c == 1:
            return 1 if b == 5 else 2
        return base

    from z3 import And, If
    unit = If(a >= 8, a - 2, If(a == 4, 1, If(a - 1 < 2, a - 1, 2)))
    return If(And(a % 2 == 0, b == 1, c == 2), unit,
              If(And(a == 5, b >= 5, b % 2 == 1, c == 1), If(b == 5, 1, 2), base))
