"""Finite certificate for the exact odd powerful core 5^4 * 11^2.

Run beside the companion study modules, or set PYTHONPATH to their directory.
The large-exponent proof and the separate exclusion when 3 is absent are in
proof_75625.md. All bounds affecting the verdict use exact rational arithmetic.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import prod

from certify_3025 import could_be_prime as probably_prime, path_bound as path_cap
from certify_cores import factor
from finite_exponents import completion


def divisors(cap,limit):
    items=[(1,())]
    for p,e in sorted(Counter(cap).items()):
        for d,used in items[:]:
            for i in range(1,e+1):
                n=d*p**i
                if n>limit: break
                items.append((n,used+(p,)*i))
    return items


@cache
def mersennes(H):
    # 2^k-1 must be prime, and k itself prime; every actual candidate passes.
    out=[]
    for k in range(2,H.bit_length()+1):
        p=2**k-1
        if p<=H and probably_prime(k) and probably_prime(p) and p not in (3,31):
            out.append((p,()))
    return tuple(out)


@cache
def roots(cap,H):
    out=list(mersennes(H))
    for d,used in divisors(cap,(H+1)//2):
        if d==1: continue
        n=2*d
        while n<=H+1:
            p=n-1
            if p%3!=0 and p not in (3,5,11,31,61,79,157,313) and probably_prime(p):
                out.append((p,used))
            n*=2
    out.sort()
    return tuple(out)


def excluded(cutoff, lower=32, seeds=(), three_free=False, exceptional_modulus=0, banned=(), preselect=()):
    cap=[5,5,5,11,11]+([3] if three_free else [])
    forced={3,31,61,79,157,313}
    passed=[3,31,61,79,157,313]
    def consume(q):
        if q==2: return
        if q not in forced and q not in (5,11):
            forced.add(q); passed.append(q); cap.append(q)
            for p,e in factor(q+1):
                for _ in range(e): consume(p)
        cap.remove(q)
    try:
        for s in seeds: consume(s)
    except ValueError:
        return True, 0, None
    for q in preselect:
        if q not in forced:
            forced.add(q); passed.append(q); cap.append(q)
            try:
                for v,k in factor(q+1):
                    for _ in range(k): consume(v)
            except ValueError:
                return True, 0, None
    odd=F(626*122,75625)*prod(F(p+1,p) for p in passed)
    binary=F(2**lower+1,2**lower)
    horizon=cutoff*32
    tail_start=(horizon+1).bit_length()
    sum_tail=F(4,2**tail_start-2)
    mersenne_tail=1/(1-sum_tail)
    unknown_tail=F(horizon+2,horizon)
    count=0; witness=None
    def small_enough(scanned, cap, options, ratio):
        mx=Counter(cap)
        best={q:[] for q in mx if q!=3}
        U=mersenne_tail
        exception=[]
        least=horizon+1
        for p,used in options:
            if p<=scanned or p in forced or p in banned: continue
            if ratio*(p+1)>=2*p: continue
            if exceptional_modulus and p%3==2 and p%exceptional_modulus!=1: continue
            least=min(least,p)
            if p%3==2:
                if 3 not in cap: continue
                exception.append(F(p+1,p) if exceptional_modulus else path_cap(p,False))
                continue
            bound=path_cap(p,False)
            if not used: U*=bound
            else:
                q=used[0];best[q].append(bound)
        for q in best:
            costs=sorted(best[q]+[unknown_tail]*mx[q],reverse=True)
            U*=prod(costs[:mx[q]])
        if 3 in cap:
            # Remove x and its entire increasing supplier path. The other
            # vertices all equal 1 mod 3 and retain the graph decomposition.
            # Either x is a root, or an unselected odd q divides (x+1)/6.
            lb=min(horizon+1,6*least-1)
            if exceptional_modulus:
                lb=((lb-1+exceptional_modulus-1)//exceptional_modulus)*exceptional_modulus+1
                exception.append(F(lb+1,lb))
            else:
                exception.append(F(lb+1,lb-1))
            U*=max(exception)
        return ratio*binary*U<2
    def walk(scanned,cap,ratio):
        nonlocal count,witness
        count+=1
        if ratio>=2: return True
        scanned=max(scanned,int(ratio/(2-ratio)))
        options=roots(cap,horizon)
        if small_enough(scanned,cap,options,ratio): return True
        if not small_enough(cutoff,cap,options,ratio):
            witness=(scanned,cap,float(ratio),float(2/ratio-1));return False
        candidates=[(p,u) for p,u in options if scanned<p<=cutoff and p not in forced and p not in banned and (not exceptional_modulus or p%3!=2 or p%exceptional_modulus==1)]
        lo,hi=0,len(candidates)
        while lo<hi:
            mid=(lo+hi)//2
            if small_enough(candidates[mid][0],cap,options,ratio):hi=mid
            else:lo=mid+1
        for p,used in candidates[:lo+1]:
            nc=list(cap)
            for q in used: nc.remove(q)
            if not exceptional_modulus or p%3!=2: nc.append(p)
            if not walk(p,tuple(sorted(nc)),ratio*F(p+1,p)):return False
        return True
    answer=walk(2,tuple(sorted(cap)),odd)
    roots.cache_clear()
    return answer,count,witness

def checked(label, cutoff, seeds, free_three, special_modulus, **extra):
    answer, nodes, witness = excluded(
        cutoff, 96, seeds, three_free=free_three,
        exceptional_modulus=special_modulus, **extra
    )
    print(label, nodes, answer, flush=True)
    assert answer, (label, witness)


def main():
    assert all(completion(75625, a) is None for a in range(1, 96))
    missing_three = (F(33,32) * F(16384,15125) * F(4,3) * F(63,61)
                     * prod(F(p+1,p-1) for p in (19,109,139,43,109)))
    assert missing_three == F(17346560,9205083) < 2
    print("a=1..95 excluded; bound with 3 absent", missing_three, flush=True)

    for label, seeds, free_three, modulus in (
            ("odd", (), False, 0),
            ("twice an odd integer", (5,), True, 0),
            ("multiple of four", (), True, 8)):
        required = (7,13,19,43) if not free_three else (7,13,19)
        for q in required:
            checked(f"{label}, lacking {q}", 3*10**8, seeds, free_three,
                    modulus, banned=(q,))
        horizon_cut = 10**20 if seeds else 10**15
        checked(f"{label}, required primes present", horizon_cut, seeds,
                free_three, modulus, preselect=required)


if __name__ == "__main__":
    main()
