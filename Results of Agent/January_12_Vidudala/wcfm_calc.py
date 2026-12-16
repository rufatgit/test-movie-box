# WCFM v0.3 equal-weight check for January 12 Vidudala (provisional scores, pending reviewer approval)
# dims: genre, cast, director, timing (k=4)
comps = {
 "Sankranthiki Vasthunam (2025)":        (27.14,[75,75,100,100]),
 "Sarileru Neekevvaru (2020)":           (53.00,[75,0,100,75]),
 "Mana Shankara Vara Prasad Garu (2026)":(38.38,[75,50,100,75]),
 "Ala Vaikunthapurramuloo (2020)":       (43.00,[50,0,0,75]),
}
def wcfm(w,c=comps):
    s={k:sum(a*b for a,b in zip(v[1],w))/sum(w) for k,v in c.items()}
    return s,sum(s[k]*c[k][0] for k in c)/sum(s.values())
s,e=wcfm([1,1,1,1]); g=[v[0] for v in comps.values()]
print("similarity:",s); print("Expected: %.2f"%e)
print("Min/Max: %.2f / %.2f"%(min(g),max(g))); print("Unweighted mean: %.2f"%(sum(g)/len(g)))
s2,e2=wcfm([30,25,15,10]); print("Legacy-weight expected: %.2f"%e2)
for d in comps:
    sub={k:v for k,v in comps.items() if k!=d}; print("Leave out %s -> %.2f"%(d,wcfm([1,1,1,1],sub)[1]))
