import itertools, json, sys, time
from pysat.solvers import Cadical195
n=int(sys.argv[1]); k=int(sys.argv[2]); out=sys.argv[3]
edges=[(i,j) for i in range(n) for j in range(i+1,n)]
eidx={e:i for i,e in enumerate(edges)}
def var(e,c): return eidx[e]*k+c+1
clauses=[]
for e in edges:
    clauses.append([var(e,c) for c in range(k)])
    for c1,c2 in itertools.combinations(range(k),2):
        clauses.append([-var(e,c1),-var(e,c2)])
# symmetry: fix colours of edges from 0 in nondecreasing blocks? just fix 0-1 colour0
clauses.append([var((0,1),0)])
cycles=set()
for S in itertools.combinations(range(n),6):
    for perm in itertools.permutations(S[1:]):
        cyc=(S[0],)+perm
        if cyc[1]>cyc[-1]: continue
        es=tuple(sorted(tuple(sorted((cyc[i],cyc[(i+1)%6]))) for i in range(6)))
        cycles.add(es)
print("cycles",len(cycles),flush=True)
for es in cycles:
    for c in range(k):
        clauses.append([-var(e,c) for e in es])
print("clauses",len(clauses),"vars",len(edges)*k,flush=True)
t0=time.time()
with Cadical195(bootstrap_with=clauses) as s:
    sat=s.solve()
    print("SAT" if sat else "UNSAT","time",time.time()-t0,flush=True)
    if sat:
        model=set(s.get_model())
        col={}
        for e in edges:
            for c in range(k):
                if var(e,c) in model: col[f"{e[0]},{e[1]}"]=c
        json.dump(col,open(out,'w'))
