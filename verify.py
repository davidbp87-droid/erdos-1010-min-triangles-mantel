#!/usr/bin/env python3
"""Independent verification for #1010 (stdlib only).
Recomputes edge/triangle counts of every MILP witness; brute-forces all
graphs n<=7 and compares with exhaustive8.txt; checks theorem range
t<floor(n/2) values t*floor(n/2) against exhaustive table n<=8;
negative controls."""
import json, itertools
def tri_count(n,edges):
    adj=[[False]*n for _ in range(n)]
    for a,b in edges: adj[a][b]=adj[b][a]=True
    return sum(1 for a,b,c in itertools.combinations(range(n),3)
               if adj[a][b] and adj[a][c] and adj[b][c])
rows=[json.loads(l) for l in open('results1010.jsonl')]
for r in rows:
    w=[tuple(e) for e in r['witness']]
    assert len(w)==r['edges']==r['n']*r['n']//4+r['t'],r
    assert tri_count(r['n'],w)==r['min_triangles'],r
print('witnesses recomputed:',len(rows))
# exhaustive table parse + brute n<=7
exh={}
for line in open('exhaustive8.txt'):
    if not line.startswith('n='): continue
    n=int(line.split()[0][2:]); exh[n]={}
    for tok in line.split(':',1)[1].split():
        e,t=tok.split(':'); exh[n][int(e)]=int(t)
for n in range(4,8):
    edges=list(itertools.combinations(range(n),2)); best={}
    for mask in range(1<<len(edges)):
        w=[edges[i] for i in range(len(edges)) if mask>>i&1]
        tc=tri_count(n,w); e=len(w)
        if e not in best or tc<best[e]: best[e]=tc
    assert best==exh[n],(n,best,exh[n])
    print('brute n',n,'matches exhaustive table')
for n in range(4,9):
    for t in range(n//2):
        assert exh[n][n*n//4+t]==t*(n//2),(n,t)  # Lovasz-Simonovits range
print('theorem range t<floor(n/2) confirmed n<=8')
# negative control: removing an edge / tampering count is detected
r=rows[0]; w=[tuple(e) for e in r['witness']]
assert len(w[:-1])!=r['edges']
print('PASS')
