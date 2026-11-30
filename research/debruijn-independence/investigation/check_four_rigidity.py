"""Compare the ordered fourth-layer implications with all literal deletion domains."""
from itertools import product
from math import comb

from check_contextual_seven import candidates, children
from check_prime_selector_five_runs import blocks


def pair_win(m, x, y):
    if not (y - x) % m % 2:
        x, y = y, x
    return x if 3*((y - x) % m) < m else y


def triple(m, s):
    groups = blocks(m, s)
    if len(groups) == 3:
        winner = max(range(3), key=lambda j: 3*s[j] - j*m)
        return (s[winner],)
    x, y, z = (p % m for p in groups[0])
    return y, pair_win(m, x, z)


def transitive_closure(edges):
    reach = {}
    for node, other in edges:
        reach.setdefault(node, set()).add(other)
    for node in sorted(reach, key=repr):
        todo = list(reach[node])
        while todo:
            child = todo.pop()
            for other in reach.get(child, ()):
                if other not in reach[node]:
                    reach[node].add(other)
                    todo.append(other)
    return {(node, end) for node, ends in reach.items() for end in ends}


def audit_poset(m, G, forced, arcs):
    t = (m+1)//6
    J = t - (1 if m == 6*t+1 else 2)
    effective = {(i, j) for i, j in arcs
                 if not (i[0] == 0 and (i[1], i[2]) in forced)}
    skeleton = set()
    nonisolated = set()
    for r in range(1, J+1):
        e = 2*r
        a = J-r+1
        chain = []
        for i in range(a):
            w = m-e-4*t-2*i
            chain.append((0, e, w))
            if i+1 < a:
                chain.append((1, e, G+2+2*i))
        tail = [(1, e, G+2+2*(a-1+k)) for k in range(t-1)]
        skeleton.update(zip(chain, chain[1:]))
        skeleton.update((chain[-1], y) for y in tail)
        nonisolated.update(chain + tail)
    assert transitive_closure(effective) == transitive_closure(skeleton)
    assert len(nonisolated) == J*(J+t-1)
    N = comb((m-3)//2, 2)
    count = 1 << (N - len(forced) - len(nonisolated))
    for a in range(1, J+1):
        count *= 2**(t-1) + 2*a - 1
    return count


def audit(m):
    G = max(x for x in range(3, m, 2) if 3*x < m)
    forced = set()
    arcs = set()
    shapes = 0
    for e in range(2, m-8, 2):
        for u in range(3, m-e-5, 2):
            for v in range(3, m-e-u-2, 2):
                w = m-e-u-v
                assert w >= 3 and w % 2
                s = (0, e, e+u, e+u+v)
                below = [triple(m, face) for face in children(s)]
                assert [len(d) for d in below] == [1, 1, 2, 2]
                for A, B in product(range(2), repeat=2):
                    leaders = [below[0][0], below[1][0], below[2][A], below[3][B]]
                    valid = bool(candidates(m, s, leaders))
                    prediction = True
                    if max(u, v, w) <= G:
                        prediction = not A
                        forced.add((e, w))
                    elif w <= G < u:
                        left = (0, e, w)
                        right = (1, e, u)
                        if v <= G:
                            prediction = A <= B
                            arcs.add((left, right))
                        else:
                            prediction = B <= A
                            arcs.add((right, left))
                    assert valid == prediction, (m, e, u, v, w, A, B)
                shapes += 1
    def ordering(node):
        side, e, s = node
        return 3*s if side else 2*m - 3*(e+s)
    assert all(ordering(i) < ordering(j) for i, j in arcs)
    assert all(side == 1 or (e, w) not in forced for i, (side, e, w) in arcs)
    expected = {(m-w-L, w) for w in range(3, G+1, 2) for L in range(6, 2*G+1, 2)}
    assert forced == expected and len(forced) == (G-1)*(G-2)//2
    count = audit_poset(m, G, forced, arcs)
    return shapes, len(forced), len(arcs), count


if __name__ == "__main__":
    for m in range(11, 86, 2):
        if m % 3:
            counts = audit(m)
            if m in (11, 23, 43, 83):
                print(f"m={m}: {counts[0]} four shapes, {counts[1]} forced median triples, "
                      f"{counts[2]} distinct directed implications, {counts[3]} extendible triple systems")
