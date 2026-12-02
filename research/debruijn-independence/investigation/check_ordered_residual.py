"""Compare the residual component formulas to physical word shifts."""
import argparse


def verify(n):
    size = 1 << n
    odd_starts = 2*(size-1)//3
    h = n//2

    def next_words(w):
        return ((2*w)%size, (2*w+1)%size)

    def previous_words(w):
        return (w//2, w//2 + size//2)

    def walk(starts, allowed, neighbors):
        seen = set(starts)
        stack = list(seen)
        while stack:
            w = stack.pop()
            for v in neighbors(w):
                if v in allowed and v not in seen:
                    seen.add(v)
                    stack.append(v)
        return seen

    exc = {(1 << j)-1 for j in range(1, n, 2)}
    ordered = set()
    remaining = set()
    right_good = set()
    left_good = set()
    for w in range(size):
        descents = w & ~(2*w) & (size-2)
        odd = descents & odd_starts
        even = descents & ~odd_starts
        if not odd and w not in exc:
            ordered.add(w)
        if odd and even:
            remaining.add(w)
            if odd != size//2 and (even != size//4 or w%2):
                right_good.add(w)
            if odd != 2 and (even != 4 or w < size//2):
                left_good.add(w)
    blocked = ordered.copy()
    for w in ordered:
        blocked.update(previous_words(w))
        blocked.update(next_words(w))
    assert remaining == set(range(size))-blocked
    assert len(remaining) == size-7*3**(h-1)+n+1
    squares = []
    for a in range(1,n-3):
        v = int('1'+'0'*a+'1'*(n-3-a)+'0',2)
        square = set(previous_words(2*v)) | set(next_words(v))
        # The incoming words are 0v and 1v, the outgoing words v0 and v1.
        assert square == {v,v+size//2,2*v,2*v+1}
        assert all((set(next_words(w))|set(previous_words(w))) & remaining <= square for w in square)
        assert square <= remaining
        squares.append(square)
    isolated = set().union(*squares)
    assert len(isolated) == 4*(n-4)
    if n == 6:
        assert remaining == isolated
        return
    cycle = int(('100'*n)[:n],2)
    assert walk([cycle],remaining,next_words) == left_good
    assert walk([cycle],remaining,previous_words) == right_good
    core = right_good & left_good
    assert len(core) == size-31*3**(h-2)+7*n-13
    assert remaining - isolated == left_good | right_good
    fringe = remaining - core
    histogram = {}
    while fringe:
        component = walk([next(iter(fringe))],fringe,lambda z:next_words(z)+previous_words(z))
        fringe.difference_update(component)
        histogram[len(component)] = histogram.get(len(component),0)+1
    assert set(histogram) <= {1,4,16} and histogram.get(16,0) == n-6
    print(f'n={n} residual={len(remaining)} recurrent={len(core)} fringe={histogram}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders', type=int, nargs='*', default=list(range(6,19,2)))
    for order in parser.parse_args().orders:
        verify(order)
