"""WCFM v1.1 calculation for Mysaa (2027). Equal weights over common dimensions: genre, cast, franchise/remake.
Inputs: comparables.csv. Prints results; independent check via exact fractions."""
import csv
from fractions import Fraction as F
rows=list(csv.DictReader(open('comparables.csv',encoding='utf-8')))
dims=['Genre','Cast','Franchise_Remake']
g={r['Film']:F(r['Opening_Gross_INR_Cr']) for r in rows}
sc={r['Film']:[F(r[d]) for d in dims] for r in rows}
sim={k:sum(v)/len(v) for k,v in sc.items()}
exp=sum(sim[k]*g[k] for k in g)/sum(sim.values())
print('Similarity:',{k:round(float(v),2) for k,v in sim.items()})
print('Sum(s*g)=',float(sum(sim[k]*g[k] for k in g)),' Sum(s)=',float(sum(sim.values())))
print('Expected (equal weights): %.2f'%float(exp))
print('Conservative (min): %.2f  Optimistic (max): %.2f'%(float(min(g.values())),float(max(g.values()))))
print('Unweighted mean (baseline only): %.2f'%float(sum(g.values())/len(g)))
w=[30,25,15]
sp={k:sum(F(a)*b for a,b in zip(w,v))/sum(w) for k,v in sc.items()}
print('Sensitivity, pilot weights 30/25/15 renormalised: %.2f'%float(sum(sp[k]*g[k] for k in g)/sum(sp.values())))
