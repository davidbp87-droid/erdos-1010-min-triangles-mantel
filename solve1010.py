#!/usr/bin/env python3
"""Exact min triangles T(n,t): min #triangles in n-vertex graph with
floor(n^2/4)+t edges, via MILP (SciPy/HiGHS). Optimality solver-trusted
where status=0; status=1 rows are witnesses (upper bounds) only.
Degree-ordering symmetry breaking d0>=d1>=...>=d_{n-1} (relabeling)."""
import itertools, json, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse

def solve(n,t,tlim=180):
    edges=list(itertools.combinations(range(n),2)); ei={e:i for i,e in enumerate(edges)}
    tris=list(itertools.combinations(range(n),3))
    E=len(edges); T=len(tris); N=E+T
    c=np.zeros(N); c[E:]=1
    rows=[];cols=[];vals=[];lo=[];hi=[]
    def add(entries,l,h):
        r=len(lo)
        for col,v in entries: rows.append(r);cols.append(col);vals.append(v)
        lo.append(l);hi.append(h)
    add([(i,1) for i in range(E)], n*n//4+t, n*n//4+t)
    for j,(a,b,cc) in enumerate(tris):
        add([(E+j,1),(ei[(a,b)],-1),(ei[(a,cc)],-1),(ei[(b,cc)],-1)], -2, np.inf)
    for v in range(n-1):  # degree ordering
        ent={}
        for (a,b),i in ei.items():
            if a==v or b==v: ent[i]=ent.get(i,0)+1
            if a==v+1 or b==v+1: ent[i]=ent.get(i,0)-1
        add(list(ent.items()), 0, np.inf)
    A=sparse.csr_array((np.array(vals,dtype=float),
        (np.array(rows,dtype=np.int32),np.array(cols,dtype=np.int32))),shape=(len(lo),N))
    t0=time.time()
    res=milp(c,integrality=np.ones(N),bounds=Bounds(0,1),
             constraints=LinearConstraint(A,lo,hi),
             options={'time_limit':tlim,'mip_rel_gap':0})
    wit=[edges[i] for i in range(E) if res.x is not None and res.x[i]>0.5]
    return dict(n=n,t=t,edges=n*n//4+t,min_triangles=None if res.fun is None else round(float(res.fun)),
                status=int(res.status),seconds=round(time.time()-t0,2),witness=wit)
if __name__=='__main__':
    out=open('results1010.jsonl','a')
    for n in range(4,13):
        for t in range(0, n):  # t < n; theorem covers t<floor(n/2), MILP all
            r=solve(n,t)
            print(json.dumps(r),flush=True); out.write(json.dumps(r)+'\n'); out.flush()
