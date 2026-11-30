"""Verify monotonicity and all gains of the two-level Dyck bridge."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

here = Path(__file__).resolve().parent
spec = spec_from_file_location('bridge', here / 'forest-bridge-check.py')
bridge = module_from_spec(spec)
spec.loader.exec_module(bridge)


def verify(name, interior):
    tags = set((here / name).read_text().split())
    assert all(len(t) == 10 and t.count('*') == 1 and set(t) <= set('01*') for t in tags)
    core = '1'+interior+'0'
    changed = {}
    for z in bridge.all_words(11):
        circle = core+z
        m = len(circle)
        before, after = [], []
        for i in range(m):
            u = (circle*2)[i:i+m-2]
            k = (-i) % m
            tag = u[:k]+'*'+u[k+len(core):] if k <= 9 else ''
            val = bridge.initial(u)
            before.append(val)
            after.append(val ^ (tag in tags))
        e, f = bridge.errors(before), bridge.errors(after)
        if e != f:
            assert (e, f) == (3, 1)
            changed[z] = 2*z.count('1')-11
    assert Counter(changed.values()) == {-5:11, -3:22, 3:22, 5:11}
    assert all('0'+z+'1' in changed for z in bridge.EXTERIORS)
    print(f'{name}: {len(tags)} context flips, 66 sharp repairs, all six previous gains kept')
    return changed


if __name__ == '__main__':
    even = verify('forest-bridge-eleven-even.txt', '10')
    odd = verify('forest-bridge-eleven-odd.txt', '1100')
    # Replacing the core anywhere in a word by a nonempty Dyck word
    # preserves which exterior marks are separated by a nonempty gap.
    assert set(even) == set(odd)
