"""Find triangle-patch candidates and certify their finite gains with integers."""

import argparse
from functools import lru_cache
from importlib.util import module_from_spec, spec_from_file_location
from math import atan2, hypot, pi
from pathlib import Path

from low_amplitude import coefficient_grid, signed_sums

spec = spec_from_file_location('disk_check', Path(__file__).with_name(
    'forest-translated-disks-check.py'))
disk_check = module_from_spec(spec)
spec.loader.exec_module(disk_check)


def run(n):
    if n < 4 or n % 2:
        raise ValueError('choose an even order of at least four')
    M = (2*n + 8)**2 + 1
    scale = 1000 * (n+1)**5 * M**n
    normals = coefficient_grid(n, scale)
    unit = normals[0][0]
    h = n//2
    half_mask = (1<<h)-1
    left, right = (signed_sums(a) for a in (normals[:h],normals[h:]))
    contexts = 1<<(n-1)
    delta = pi/n

    @lru_cache(maxsize=None)
    def color(u):
        w = u<<1
        x0,y0 = left[w & half_mask]
        x1,y1 = right[w>>h]
        k,c = disk_check.classify(x0+x1,y0+y1,unit,n,normals)
        return c if k is None else (bin(w).count('1')+k)%2

    # These loose rational rectangles and floating triangle test only propose
    # candidates. Every reported finite improvement is then independently
    # verified using exact colors on every edge incident to a changed context.
    width, height = 16*unit//(n*n), 4*unit//n
    cells = {}
    for j,(x,y) in enumerate(right):
        cells.setdefault((x//width,y//height),[]).append((j,x,y))
    proposals = []
    for i,(x,y) in enumerate(left):
        if i & 1:
            continue
        for u in range((unit-x-2*n)//width,(unit+width-x+2*n)//width+1):
            for v in range((-y-2*n)//height,(height-y+2*n)//height+1):
                for j,dx,dy in cells.get((u,v),()):
                    xx,yy = (x+dx)/unit,(y+dy)/unit
                    t = atan2(yy,xx)/delta
                    U = (hypot(xx,yy)-1)/(delta*delta)-t*t/2
                    if 0<t<0.5 and 0<U<1-2*t:
                        proposals.append(i+(j<<h))
    # Determine each candidate's exact gain and pack disjoint incident edges.
    used_edges = set()
    used_orbits = set()
    all_changes = set()
    successes = gain = 0
    for w in sorted(proposals):
        if w in used_orbits:
            continue
        orbit = []
        v = w
        while v not in orbit:
            orbit.append(v)
            v = (v>>1) | ((1^(v&1))<<(n-1))
        used_orbits.update(orbit)
        if len(set(q>>1 for q in orbit)) != len(orbit):
            continue
        changes = {q>>1 for q in orbit if color(q>>1)!=bin(q).count('1')%2}
        edges = {e for q in changes for e in (q,q+contexts,2*q,2*q+1)}
        boundary = [e for e in edges if ((e>>1) in changes) ^
                    ((e%contexts) in changes)]
        delta_cut = sum(1 if color(e>>1)==color(e%contexts) else -1
                        for e in boundary)
        assert delta_cut%2 == 0
        if delta_cut<=0:
            continue
        successes += 1
        all_changes.update(changes)
        if used_edges.isdisjoint(edges):
            used_edges.update(edges)
            gain += delta_cut//2
    all_edges = {e for q in all_changes for e in (q,q+contexts,2*q,2*q+1)}
    all_delta = sum(1 if color(e>>1)==color(e%contexts) else -1
                    for e in all_edges if ((e>>1) in all_changes) ^
                    ((e%contexts) in all_changes))
    assert all_delta % 2 == 0
    gain = max(gain,all_delta//2)
    print(f'n={n} proposals={len(proposals)} individually_improving={successes} '
          f'certified_gain_over_polygon={gain}',flush=True)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders',nargs='+',type=int)
    for order in parser.parse_args().orders:
        run(order)
