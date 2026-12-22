"""MICRO-0001: reproducible, stdlib-only synthetic diagnostic."""
import json, math, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
P=json.loads((ROOT/'protocol.json').read_text()); f=P['fixed']; n=f['n']; N=n*n; center=2*n+2
edges=[(r*n+c, rr*n+cc) for r in range(n) for c in range(n) for rr,cc in [(r+1,c),(r,c+1)] if rr<n and cc<n]
# H0: exhaustive reachable states for a single vacancy, not random sampling.
seen={center}; frontier=[center]; checked=0
while frontier:
    k=frontier.pop(); occ=[1]*N; occ[k]=0
    for a,b in edges:
        if k not in (a,b): continue
        j=b if k==a else a; trial=occ.copy(); trial[k],trial[j]=trial[j],trial[k]
        assert sum(trial)==N-1 and trial.count(0)==1; checked+=1
        if j not in seen: seen.add(j); frontier.append(j)
assert len(seen)==N
# H1: pairwise conservative flux; independent node-wise neighbor mean implementation.
x=[1.0]*N; x[center]=0.0; y=x.copy(); alpha=f['alpha']; target=(N-1)/N
history=[]; err=masserr=0.0; lo=1.; hi=0.; energy_prev=math.inf
adj=[[] for _ in x]
for a,b in edges: adj[a].append(b); adj[b].append(a)
for step in range(f['steps']+1):
    masserr=max(masserr,abs(math.fsum(x)-(N-1))); lo=min(lo,min(x)); hi=max(hi,max(x)); err=max(err,max(abs(a-b) for a,b in zip(x,y)))
    energy=math.fsum((v-target)**2 for v in x); assert energy<=energy_prev+1e-12; energy_prev=energy
    history.append({'step':step,'center':x[center],'min':min(x),'max':max(x),'total':math.fsum(x),'variance_sum':energy})
    if step==f['steps']: break
    delta=[0.]*N
    for a,b in edges:
        q=alpha*(x[b]-x[a]); delta[a]+=q; delta[b]-=q
    x=[a+b for a,b in zip(x,delta)]
    y=[(1-alpha*len(adj[i]))*y[i]+alpha*math.fsum(y[j] for j in adj[i]) for i in range(N)]
assert masserr<=f['mass_tolerance'] and lo>=-f['bounds_tolerance'] and hi<=1+f['bounds_tolerance'] and err<=1e-12
assert max(abs(v-target) for v in x)<=f['equilibrium_tolerance']
result={'protocol_sha256':hashlib.sha256((ROOT/'protocol.json').read_bytes()).hexdigest(),'H0':{'reachable_states':len(seen),'transitions_checked':checked,'vacancies_remaining':1,'decision':'pure swaps insufficient'},'H1':{'mass_error':masserr,'cross_implementation_max_error':err,'global_min':lo,'global_max':hi,'final_center':x[center],'equilibrium':target,'total_deficit':N-math.fsum(x),'decision':'spreading proxy redistributes deficit; cannot infer closure'},'history':history,'biological_validation':False}
print(json.dumps(result,indent=2,sort_keys=True))
