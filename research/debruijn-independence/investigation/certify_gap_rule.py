"""Search all even orders for incidence failures of the published sparse gap rule.

Requires z3-solver and Python 3. The formulas are quantifier-free linear integer
arithmetic with division and congruences only by fixed positive constants.
"""
from z3 import And, If, Ints, Not, Or, Solver, Sum, Xor, sat, unsat


def odd(x):
    return x % 2 == 1


def demand(a, b, c):
    """Required upward insertion on the oriented first gap, after the tie repair."""
    original = Xor(Xor(odd(b), And(odd(b), b >= 3, a <= c)),
                   And(odd(c), c >= 3, b <= a - 2))
    old_tie = And(a == c, odd(a), 3 <= b, b < a)
    new_target = And(a == b + 2, Not(odd(a)), odd(c), 3 <= c, c < a - 1)
    return And(a >= 2, Xor(Xor(original, old_tie), new_target))


def receives_from_two(a, b, c):
    """Omitting the one separating gaps a and b recovers a weight-two match."""
    total = a + b
    half = total / 2
    q = half + If(And(odd(half), half > c), 1, 0)
    return And(Not(odd(total)), total >= 4, odd(c), c >= 3, a == q)


def placement(a, b, c):
    return If(And(b == 1, c == 1), 3, 1)


def refined_placement(a, b, c, cover_triples=False):
    """Split the demanded first gap so that every fourth-layer balance is one."""
    even_b = If(And(b < c, c < a), a - 1, a - 2)
    unit_slot = 2 if cover_triples else If(a <= c, 2, 1)
    odd_b = If(b == 1, unit_slot, If(b > a, a - (b + c) / 2, 2))
    even_a = If(odd(b), odd_b, even_b)
    odd_a = If(c == 1, a - 2, If(a == b, a - c - 1, If(a < b, a - c + 1, b + 1)))
    if cover_triples:
        odd_a = If(And(c == 1, a > b, b > 1, odd(b)), If(a - 4 > 3, a - 4, 3),
                   If(And(a == b, c > 1, c < a, odd(c)), a - c + 1, odd_a))
    raw = If(odd(a), odd_a, even_a)
    return If(raw < 1, 1, If(raw > a - 1, a - 1, raw))


def rotations(items):
    return [items[i:] + items[:i] for i in range(len(items))]


def count(conditions):
    return Sum([If(condition, 1, 0) for condition in conditions])


def report(gaps, bad, expected):
    solver = Solver()
    solver.add(*(x >= 1 for x in gaps), Sum(gaps) >= 7, odd(Sum(gaps)), bad)
    result = solver.check()
    if result == sat:
        print('counterexample gaps', [solver.model().eval(x) for x in gaps])
    print(result)
    if result != expected:
        raise RuntimeError('unexpected solver result')


def color_two(m, i, j):
    other = j - i
    outer = m - other
    start = outer - 1
    travel = start - i
    one_hot_color = Xor(odd(start), start >= 2)
    half = outer / 2
    q = half + If(And(odd(half), half > other), 1, 0)
    crossed = And(Not(odd(outer)), outer >= 4, odd(other), other >= 3, q <= travel)
    return Xor(Xor(one_hot_color, odd(travel)), crossed)


def color_three(m, i, j, k, rule):
    b, c = j - i, k - j
    a = m - b - c
    travel = a - 1 - i
    crossed = And(demand(a, b, c), rule(a, b, c) <= travel)
    return Xor(Xor(color_two(m, a - 1, a + b - 1), odd(travel)), crossed)


def fourth_balance(gaps, rule):
    """Number of matches from below and required insertion runs, with no search limit."""
    m = Sum(gaps)
    obligations = []
    for a, b, c, d in rotations(gaps):
        obligations.append(And(demand(a + b, c, d), rule(a + b, c, d) == a))
        left = color_three(m, a - 1, a + b - 1, a + b + c - 1, rule)
        right = color_three(m, b, b + c, b + c + d, rule)
        obligations.append(And(a >= 2, Xor(odd(a - 1), Xor(left, right))))
    return count(obligations)


def fourth_query(cover_triples=False):
    gaps = Ints('a b c d')
    m = Sum(gaps)
    solver = Solver()
    # No condition on the relative sizes or order of the four gaps.
    def rule(a, b, c):
        return refined_placement(a, b, c, cover_triples)
    solver.add(*(g >= 1 for g in gaps), m >= 7, odd(m),
               fourth_balance(gaps, rule) != 1)
    return solver


def verify_incidence():
    a, b, c, d = Ints('a b c d')
    triples = rotations([a, b, c])
    lower = [receives_from_two(*g) for g in triples]
    upward = [demand(*g) for g in triples]
    # The equilateral necklace repeats three identical descriptions per true match.
    period_factor = If(And(a == b, b == c), 3, 1)
    print('wrong total incidence at weight three:')
    report([a, b, c], count(lower + upward) != period_factor, unsat)
    print('demand without a legal insertion position:')
    report([a, b, c], And(demand(a, b, c), Or(placement(a, b, c) < 1,
                                               placement(a, b, c) >= a)), unsat)
    arrivals = [And(demand(p + q, r, s), placement(p + q, r, s) == p)
                for p, q, r, s in rotations([a, b, c, d])]
    # Four ones in odd length imply full period.
    print('two lower matches at weight four:')
    report([a, b, c, d], count(arrivals) > 1, unsat)
    print('fourth-layer imbalance for the published first-three-layer choices:')
    gaps = [a, b, c, d]
    balance = fourth_balance(gaps, placement)
    # Check the concrete order-eight failures before the unbounded query.
    from z3 import IntVal, simplify, substitute
    for values in ([1, 1, 4, 3], [1, 2, 3, 3]):
        value = simplify(substitute(balance, *zip(gaps, map(IntVal, values))))
        if value.as_long() != 3:
            raise RuntimeError('failed to reproduce the direct necklace check')
    report(gaps, balance != 1, sat)
    print('fourth-layer imbalance for the refined placement:')
    result = fourth_query().check()
    print(result)
    if result != unsat:
        raise RuntimeError('refined placement did not pass the unbounded check')
    print('fourth-layer imbalance after satisfying the projected triples:')
    repaired = fourth_query(cover_triples=True).check()
    print(repaired)
    if repaired != unsat:
        raise RuntimeError('second-slot repair did not pass the unbounded check')


if __name__ == '__main__':
    import argparse
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--smt2', type=Path, help='export the refined rule counterexample query')
    parser.add_argument('--cover-triples', action='store_true', help='export the second-slot repair')
    options = parser.parse_args()
    if options.smt2:
        options.smt2.write_text('(set-logic QF_LIA)\n' + fourth_query(options.cover_triples).to_smt2())
    else:
        verify_incidence()
