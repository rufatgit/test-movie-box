# WCFM v0.3 equal-weight calculator for Kaaka (provisional scores, pending reviewer approval)
# dims: genre, cast, director, timing (k=4). Missing = unavailable, not zero.
comps = {
 "Waltair Veerayya (2023)":        (34.33,[100,100,100,75]),
 "Mana Shankara Vara Prasad Garu (2026)":(38.38,[75,100,0,75]),
 "Sye Raa Narasimha Reddy (2019)": (71.00,[50,100,0,50]),
 "Veera Simha Reddy (2023)":       (39.30,[75,25,0,75]),
}
def wcfm(w):
    s={k:sum(a*b for a,b in zip(v[1],w))/sum(w) for k,v in comps.items()}
    exp=sum(s[k]*comps[k][0] for k in comps)/sum(s.values())
    return s,exp
s,e=wcfm([1,1,1,1])
g=[v[0] for v in comps.values()]
print("similarity (equal weights):",s)
print("Expected gross (INR cr): %.2f"%e)
print("Observed min/max: %.2f / %.2f"%(min(g),max(g)))
print("Unweighted mean: %.2f"%(sum(g)/len(g)))
s2,e2=wcfm([30,25,15,10])
print("Legacy-weight sensitivity (renormalised 30/25/15/10):",{k:round(v,3) for k,v in s2.items()})
print("Legacy expected: %.2f"%e2)
for drop in comps:
    sub={k:v for k,v in comps.items() if k!=drop}
    ss={k:sum(v[1])/4 for k,v in sub.items()}
    print("Leave out %s -> %.2f"%(drop,sum(ss[k]*sub[k][0] for k in sub)/sum(ss.values())))
