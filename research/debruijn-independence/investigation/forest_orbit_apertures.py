"""Find coordinated orbit-dependent radii, then verify the entire cut exactly.

Use --milp with scipy installed to optimize the finite list of closures.
Floating-point arithmetic only proposes rational radii. The independent final
pass checks every context, radius classification, orbit, and selected word.
"""

import argparse
from array import array
from bisect import bisect_right
from cmath import exp
from collections import defaultdict
from math import pi, sqrt

from low_amplitude import coefficient_grid, signed_sums


RESOLUTION = 10**9
DENOMINATOR = 2 * RESOLUTION


def tau(w, n):
    return (w >> 1) | ((1 ^ (w & 1)) << (n - 1))


def orbit_partition(n):
    owners = array('i', [-1]) * (1 << n)
    representatives = []
    for w in range(1 << n):
        if owners[w] >= 0:
            continue
        oid = len(representatives)
        representatives.append(w)
        v = w
        while owners[v] < 0:
            owners[v] = oid
            v = tau(v, n)
    return owners, representatives


def proposal_graph(n, owners, reps, epsilon):
    zeta = exp(1j * (pi - pi/n))
    amplitudes = [0j]
    for j in range(n):
        q = zeta**j
        amplitudes = [z-q for z in amplitudes] + [z+q for z in amplitudes]
    events = defaultdict(set)
    for w in range(0, 1 << n, 2):
        parity = bin(w).count('1') % 2
        z = amplitudes[w] * (-1)**parity
        upper = z.imag > 1e-8 or (abs(z.imag) <= 1e-8 and parity == 1)
        offset = 0 if upper else 2
        center = 4 * round((z.real-offset)/4) + offset
        d = (abs(z-center)-1) * (1 if upper else -1)
        if not 1e-10 < abs(d) <= epsilon:
            continue
        i = 2*owners[w] + int(d<0)
        j = 2*owners[w+1] + int(d>0)
        height = round(abs(d)*RESOLUTION)
        events[i].add((height,j))
        events[j].add((height,i))
    events = {i: sorted(adjacencies) for i,adjacencies in events.items()}
    targets = {}
    for oid,w in enumerate(reps):
        d = abs(amplitudes[w])-1
        if 0 < abs(d) <= epsilon:
            targets[2*oid+int(d<0)] = round(abs(d)*RESOLUTION)
    return events, targets


def propagate(root, targets, events):
    required = {}
    stack = [(root,targets[root])]
    while stack:
        node,height = stack.pop()
        before = required.get(node,-1)
        if before >= height:
            continue
        if node ^ 1 in required:
            return None
        required[node] = height
        incident = events.get(node,())
        start = bisect_right(incident,(before,float('inf')))
        stop = bisect_right(incident,(height,float('inf')))
        stack.extend((another,crossing) for crossing,another in incident[start:stop])
    return required


def score_delta(required, selected, targets):
    return sum((1 if node%2 == 0 else -1) for node,height in required.items()
               if selected.get(node,-1) < targets.get(node,RESOLUTION+1) <= height)


def merge(selected, required):
    for node,height in required.items():
        selected[node] = max(selected.get(node,-1),height)


def choose_greedily(closures,targets):
    selected = {}
    order = sorted(closures.values(), key=lambda req:
                   score_delta(req,{},targets)/len(req), reverse=True)
    for req in order:
        if any(node ^ 1 in selected for node in req):
            continue
        if score_delta(req,selected,targets) > 0:
            merge(selected,req)
    return selected


def choose_milp(closures,targets):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import coo_matrix

    root_ids = {root:i for i,root in enumerate(closures)}
    loss_ids = {}
    signs = defaultdict(set)
    requirements = set()
    for root,req in closures.items():
        i = root_ids[root]
        for node,height in req.items():
            signs[node].add(i)
            if targets.get(node,RESOLUTION+1) > height:
                continue
            if node%2:
                j = loss_ids.setdefault(node,len(root_ids)+len(loss_ids))
            else:
                # Propagation is transitive: any forced expansion is feasible.
                j = root_ids[node]
            if i != j:
                requirements.add((i,j))
    conflicts = set()
    for node,indices in signs.items():
        if node%2 == 0:
            conflicts.update(tuple(sorted((i,j))) for i in indices
                             for j in signs.get(node^1,()))
    count = len(root_ids)+len(loss_ids)
    if not count:
        return {}
    rows=[]
    cols=[]
    data=[]
    high=[]
    for pairs,minus,limit in ((requirements,-1,0),(conflicts,1,1)):
        for i,j in pairs:
            r = len(high)
            rows.extend((r,r)); cols.extend((i,j)); data.extend((1,minus))
            high.append(limit)
    mat = coo_matrix((data,(rows,cols)),shape=(len(high),count)).tocsr()
    objective = np.array([-1]*len(root_ids)+[1]*len(loss_ids))
    res = milp(objective, integrality=np.ones(count),
               bounds=Bounds(np.zeros(count),np.ones(count)),
               constraints=LinearConstraint(mat,-np.inf,high),
               options={'time_limit':90,'mip_rel_gap':0})
    if res.x is None:
        return choose_greedily(closures,targets)
    selected = {}
    for root,i in root_ids.items():
        if res.x[i] > 0.5:
            assert all(node ^ 1 not in selected for node in closures[root])
            merge(selected,closures[root])
    return selected


def exact_check(n,owners,reps,selected):
    radii = array('i',[0])*len(reps)
    for node,rank in selected.items():
        radii[node//2] = (2*rank+1) * (1 if node%2==0 else -1)
    N = 1<<n
    half = n//2
    mask = (1<<half)-1
    M = (2*n+8)**2+1
    grid = coefficient_grid(n,1000*(n+1)**5*M**n)
    unit = grid[0][0]
    left = signed_sums(grid[:half]); right = signed_sums(grid[half:])
    colors = bytearray([2])*(N//2)
    perfect = bytearray(len(reps)); disk = bytearray(len(reps))
    # All used disk radii are rational, positive, and below 3/2. Uncertain
    # norm comparisons are rejected, never interpreted by rounding.
    error = 20*(n+1)*DENOMINATOR
    for w in range(N):
        oid = owners[w]
        t = radii[oid]
        assert abs(t) <= DENOMINATOR//2
        x0,y0 = left[w&mask]; x1,y1 = right[w>>half]
        x = x0+x1; y = y0+y1
        k0 = (x+unit)//(2*unit)
        parity = bin(w).count('1')%2
        c = int(y>2*n)
        for k in (k0,k0-1,k0+1):
            dx = (x-2*k*unit)*DENOMINATOR
            dy = y*DENOMINATOR
            threshold = unit*(DENOMINATOR + (t if k%2==0 else -t))
            norm = dx*dx+dy*dy
            if norm < (threshold-error)**2:
                c = (parity+k)%2
                if k==0:
                    perfect[oid]=1
                break
            assert norm > (threshold+error)**2
        if w==reps[oid]:
            disk[oid] = x*x+y*y < (unit-4*n)**2
            assert disk[oid] or x*x+y*y > (unit+4*n)**2
        suffix = w>>1
        assert colors[suffix] in (c,2), 'incompatible rational apertures'
        colors[suffix] = c
    base = size = 0
    for oid,w in enumerate(reps):
        v=w;length=equal=0
        while True:
            prefix=v%(N//2); suffix=v>>1
            equal += colors[prefix]==colors[suffix]
            size += colors[prefix]==0 and colors[suffix]==1
            length+=1;v=tau(v,n)
            if v==w:
                break
        assert equal==(0 if perfect[oid] else 2)
        base+=length//2-(not disk[oid])
    return base,size


def run(n,lam,optimize):
    if n<4 or n%2 or not 0<lam/sqrt(n)<0.5:
        raise ValueError('choose even n>=4 and 0<lambda/sqrt(n)<1/2')
    owners,reps = orbit_partition(n)
    events,targets = proposal_graph(n,owners,reps,lam/sqrt(n))
    closures = {}
    for node in targets:
        if node%2==0:
            req=propagate(node,targets,events)
            if req is not None:
                closures[node]=req
    selected = (choose_milp if optimize else choose_greedily)(closures,targets)
    base,size = exact_check(n,owners,reps,selected)
    print(f'n={n} disk={base} coordinated={size} gain={size-base} '
          f'changed_orbit_parameters={len(selected)}',flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('orders',nargs='+',type=int)
    parser.add_argument('--lambda',dest='lam',type=float,default=1)
    parser.add_argument('--milp',action='store_true')
    args=parser.parse_args()
    for order in args.orders:
        run(order,args.lam,args.milp)
