"""Count every vertex and check both independent sets in the one-change graph."""
import argparse


def check(n):
    if n < 4 or n % 2:
        raise ValueError('choose an even order at least four')
    h = n // 2
    vertices = 0
    chosen = [set(), set()]
    for w in range(1 << n):
        bits = format(w, f'0{n}b')
        marks = [i+1 for i in range(n-1) if bits[i:i+2] == '10']
        if sum((a-b) % 2 for a, b in zip(marks, marks[1:])) > 1:
            continue
        vertices += 1
        for simple in (False, True):
            if marks:
                selected = marks[0] % 2 == 0
            else:
                selected = (n-w.bit_length()) % 2 == (0 if simple else 1)
            if selected:
                chosen[simple].add(w)
    assert vertices == 2*h+1+(8*h-5)*3**(h-2)
    for simple in (False, True):
        selection = chosen[simple]
        assert len(selection) == h+simple+4*(h-1)*3**(h-2)
        for w in selection:
            for b in (0, 1):
                z = (2*w+b) % (1 << n)
                assert z not in selection or (simple and z == w)
    print(f'n={n} vertices={vertices} simple={len(chosen[1])} retained={len(chosen[0])}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', nargs='+', type=int)
    for order in parser.parse_args().orders:
        check(order)
