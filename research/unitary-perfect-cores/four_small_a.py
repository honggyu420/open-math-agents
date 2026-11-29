"""Certified finite relaxation for 4|a, finite a, and four specified simple primes."""
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from math import isqrt, prod
import sys
S={3,5,7,13}
LIMIT=30000

@lru_cache(None)
def factors(n):
    r=Counter()
    while n%2==0:r[2]+=1;n//=2
    d=3
    while d*d<=n:
        while n%d==0:r[d]+=1;n//=d
        d+=2
    if n>1:r[n]+=1
    return r

def trial(a):
    target=F(65*2**a,64*(2**a+1))
    seed=Counter(factors(2**a+1));seed.update({3:1,7:1})
    def bad(req,selected):
        return any(req[p]>1 for p in S) or any(req[q]>e for q,e in selected.items())
    if bad(seed,{}):return 0,[]
    qs=[q for q in range(11,isqrt(LIMIT)+1,2) if q not in S and len(factors(q))==1 and factors(q)[q]==1]
    ns=[]
    for q in qs:
        n=q*q;e=2
        while n<=LIMIT:
            ns.append((n,q,e,factors(n+1)))
            e+=1;n*=q
    ns.sort()
    nodes=0;unresolved=[]
    def finish(last,ratio,sel,req,budget):
        nonlocal nodes
        nodes+=1
        forced={q for q in req if q>2 and q not in S and q not in sel}
        if budget<len(forced) or ratio>target:return
        if ratio==target:
            if not forced and budget==0:unresolved.append((sel,req,budget))
            return
        if budget==0:return
        r=target/ratio
        cap=int(budget*r/(r-1))
        if cap<=last:return
        def nextpower(q):
            e=max(req[q],2)
            while q**e<=last:e+=1
            return q**e
        extra=budget-len(forced)
        upper=ratio*prod(1+F(1,nextpower(q)) for q in forced)*(1+F(1,last+1))**extra
        if upper<target:return
        if (extra and cap>1000000000) or cap>10**16:
            unresolved.append((sel,req,budget));return
        if extra:
            m=isqrt(cap)
            sieve=bytearray([1])*(m+1)
            for d in range(2,isqrt(m)+1):
                if sieve[d]:sieve[d*d::d]=bytes(1+(m-d*d)//d)
            choices=[q for q in range(11,m+1,2) if q!=13 and q not in sel and sieve[q]]
        else:
            choices=forced
        for q in choices:
            e=max(req[q],2);n=q**e
            while n<=last:e+=1;n*=q
            while n<=cap:
                new=ratio*(1+F(1,n))
                if new<=target:
                    shift=factors(n+1)
                    rr=req+shift;ss=sel|{q:e}
                    if shift[2]<=budget and not bad(rr,ss):
                        finish(n,new,ss,rr,budget-shift[2])
                        if len(unresolved)>1:return
                e+=1;n*=q
    def visit(i,ratio,sel,req,budget):
        nonlocal nodes
        nodes+=1
        forced={q for q in req if q>2 and q not in S and q not in sel}
        if budget<len(forced) or ratio>=target:
            if ratio==target and not forced and budget==0:unresolved.append(dict(sel))
            return
        if budget==len(forced):
            # No room for any support outside the forced set. An odd-exponent
            # donor q brings its entire shift q+1 and must cost exactly one two.
            full=set(forced)|set(sel)|S|{2}
            odd={}
            for q in forced:
                shift=factors(q+1)
                odd[q]=(set(shift)<=full and shift[2]==1 and not bad(req+shift,sel))
            missing=[p for p,e in (sel|{v:1 for v in S}).items() if req[p]<e]
            for p in missing:
                def possible(q):
                    if q==p:return False
                    # An exponent can hit -1 only when the multiplicative
                    # order is even; odd exponents work iff v2(order)=1.
                    h=p-1
                    for r in factors(p-1):
                        while h%r==0 and pow(q,h//r,p)==1:
                            h//=r
                    return h%4==0 or (h%4==2 and odd[q])
                if not any(possible(q) for q in forced):return
        # For every currently forced q the branch must spend one core slot.
        # Pick the largest of all allowed abundancies for that q and the largest
        # available contributions for the unforced slots. Flat relaxations
        # beyond LIMIT make this a rigorous bound independently of their size.
        best={q:F(1,minval) for q in forced if (minval:=max(q**max(2,req[q]),LIMIT+1))}
        other={}
        for n,q,e,shift in ns[i:]:
            if q in sel or e<req[q] or any(req[r]+v>1 for r,v in shift.items() if r in S):continue
            if any(req[r]+shift[r]>v for r,v in sel.items()):continue
            if q in forced:best[q]=max(best[q],F(1,n))
            elif q not in other:other[q]=F(1,n)
        if len(best)>budget:return
        tail=F(1,LIMIT+1)
        remaining=budget-len(best)
        top=sorted(list(other.values())+[tail]*remaining,reverse=True)[:remaining]
        if ratio*prod(1+x for x in list(best.values())+top)<target:return
        if i==len(ns):
            finish(LIMIT,ratio,sel,req,budget);return
        n,q,e,shift=ns[i]
        visit(i+1,ratio,sel,req,budget)
        if len(unresolved)>1:return
        if q in sel or e<req[q] or shift[2]>budget:return
        ss=sel|{q:e}
        rr=req+shift
        if not bad(rr,ss):
            visit(i+1,ratio*(1+F(1,n)),ss,rr,budget-shift[2])
    visit(0,F(1),{},seed,a-6)
    return nodes,unresolved
if __name__=='__main__':
    for arg in sys.argv[1:]:
        a=int(arg)
        print(a,trial(a),flush=True)
