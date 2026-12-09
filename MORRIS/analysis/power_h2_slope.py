"""Power of the H2 slope-transfer test vs test-set size. Flags: --pred --bench --sims --seed --delta"""
import argparse, numpy as np, pandas as pd
from scipy import stats
p=argparse.ArgumentParser();p.add_argument('--pred',required=True);p.add_argument('--bench',required=True)
p.add_argument('--sims',type=int,default=4000);p.add_argument('--seed',type=int,default=7)
p.add_argument('--delta',type=float,default=None,help='slope difference to detect; default = observed Fulco-minus-Gasperini (-0.786, V8)')
a=p.parse_args();rng=np.random.default_rng(a.seed)
d=pd.read_csv(a.pred);d=d[(d.y_delta>0)&(d.pred_delta>0)&(d.enh_dist>0)]
ld=np.log10(d.enh_dist.values);lr=np.log(d.pred_delta.values/d.y_delta.values)
fit=stats.linregress(ld,lr);res=lr-(fit.intercept+fit.slope*ld);sig=res.std(ddof=2)
print(f"fit set n={len(d)} slope={fit.slope:.3f} se={fit.stderr:.3f} resid_sd={sig:.3f}")
delta=-0.786 if a.delta is None else a.delta
b=pd.read_csv(a.bench,sep='\t');b=b[(b.CellType=='K562')&(b.Regulated==True)&(b.EffectSize<0)]
b['dist']=b.distanceToTSS.abs();b=b[(b.dist>990)&(b.dist<=262144)]
sets={'Morris (32)':b[b.Dataset=='Morris'].dist.values,
      'All held-out K562 (Morris+Xie+Klann+DC_TAP+Reilly)':b.dist.values}
for name,dist in sets.items():
  x=np.log10(dist);n=len(x);hit=0;ses=[]
  for _ in range(a.sims):
    y=fit.intercept+(fit.slope+delta)*x+rng.normal(0,sig,n)
    t=stats.linregress(x,y);se=np.hypot(t.stderr,fit.stderr);ses.append(t.stderr)
    hit+=abs((t.slope-fit.slope)/se)>1.96
  print(f"{name}: n={n}, far>70kb={int((dist>70000).sum())}, test-slope SE~{np.mean(ses):.2f}, power to detect slope diff {delta:+.2f} = {hit/a.sims:.0%}")
# n needed (Morris-like distance mix) for 80% power
x0=np.log10(sets['Morris (32)'])
for n in (32,60,100,150,250):
  x=rng.choice(x0,n);hit=0
  for _ in range(1500):
    y=fit.intercept+(fit.slope+delta)*x+rng.normal(0,sig,n);t=stats.linregress(x,y)
    hit+=abs((t.slope-fit.slope)/np.hypot(t.stderr,fit.stderr))>1.96
  print(f"  Morris-like mix, n={n}: power {hit/1500:.0%}")
