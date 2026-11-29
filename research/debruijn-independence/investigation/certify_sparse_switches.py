"""Prove the fourth-balance and local switch assertions in sparse-switches.md.

Run `python3 investigation/certify_sparse_switches.py` with z3-solver installed.
All searches use quantifier-free integer arithmetic and unbounded gap lengths.
"""
from functools import partial

from z3 import And, If, Ints, Not, Or, Solver, sat, unsat

from certify_gap_rule import fourth_balance
from sparse_placement import order14_distance, split_distance, symmetric_distance


def exclude(name, variables, *conditions):
    solver = Solver()
    solver.add(*conditions)
    result = solver.check()
    if result != unsat:
        detail = [solver.model().eval(x) for x in variables] if result == sat else solver.reason_unknown()
        raise RuntimeError(f'{name}: {result}, {detail}')
    print(f'{name}: unsat', flush=True)


def main():
    a, b, c, d = Ints('a b c d')
    gaps = (a, b, c, d)
    scope = [*(v >= 1 for v in gaps), sum(gaps) >= 7, sum(gaps) % 2 == 1]
    initial = partial(split_distance, even_gap='initial')
    all_switched = partial(split_distance, even_gap='all-switched')
    consecutive = partial(split_distance, even_gap='consecutive')
    second = partial(split_distance, even_gap='consecutive', unit_gap='second')
    for name, rule in [('order-14 rule', order14_distance), ('threshold rule', split_distance),
                       ('symmetric seed', symmetric_distance),
                       ('initial switch positions', initial), ('all valid even-gap switches', consecutive),
                       ('initial unit positions', second)]:
        exclude(name, gaps, *scope, fourth_balance(gaps, rule) != 1)
        m = a + b + c
        exclude(f'{name}, additive coverage', (a, b, c), a >= 3, a <= b, b <= c, a < c,
                a % 2 == 1, b % 2 == 1, c % 2 == 1,
                *(rule(m - v, 1, v - 1) <= 1 for v in (a, b, c)))

    eligible = (a % 2 == 0, b % 2 == 0, c % 2 == 1, b >= 2, b < c, c < a)
    exceptional = And(a == b + 2, c == b + 1)
    for quartet, expected in [((a - 1, 1, b, c), 1), ((a - 2, 2, b, c), If(exceptional, 3, 1))]:
        exclude('even-gap local switch count', (a, b, c), *eligible,
                fourth_balance(quartet, all_switched) != expected)

    r, t = Ints('r t')
    unit_scope = (a >= 4, c >= 2, a % 2 == 0, c % 2 == 0, r >= 2, r <= a - 2)
    even = And(r % 2 == 0, r <= If(a - c >= c, a - c, c))
    middle = And(a - c - 1 <= r, r <= c)
    allowed = And(Or(even, middle), Not(And(a == 2 * c + 2, r == c + 2)))

    def unit_switch(x, y, z):
        return If(And(x == a, y == 1, z == c), r, second(x, y, z))

    balance = fourth_balance((t, a - t, 1, c), unit_switch)
    exclude('admissible unit switch fails', (a, c, r, t), *unit_scope, allowed,
            t >= 2, t <= r, balance != 1)
    exclude('inadmissible unit switch passes its witness', (a, c, r, t), *unit_scope,
            Not(allowed), t == If(r % 2 == 1, r, r - 1), balance == 1)


if __name__ == '__main__':
    main()
