"""Experimento 25: facetas de conv{ (1{x_i >= t})_{i,t} : x en prod{0..L_i}, sum x in {c,c+1} } para L_i > 2.
Generaliza exp14. Coordenadas tau_{i,t} = P(X_i >= t), t = 1..L_i. Lista las facetas no triviales
(las triviales: 0 <= tau_{i,t+1} <= tau_{i,t} <= 1). Uso: python exp25_facetas_L.py L1,L2,L3 c"""
import itertools, sys
import numpy as np
from scipy.spatial import ConvexHull
Ls = [int(v) for v in sys.argv[1].split(",")]; c = int(sys.argv[2])
coords = [(i, t) for i, L in enumerate(Ls) for t in range(1, L + 1)]
pts = [[1 if x[i] >= t else 0 for (i, t) in coords] for x in itertools.product(*[range(L + 1) for L in Ls]) if sum(x) in (c, c + 1)]
P = np.array(pts, float)
H = ConvexHull(P)
fac = set()
for eq in H.equations:
    a = eq[:-1]; b = -eq[-1]
    m = max(abs(a).max(), 1e-12)
    for den in range(1, 25):
        v = np.concatenate([a, [b]]) / m * den
        if np.allclose(v, np.round(v), atol=1e-6):
            fac.add(tuple(int(round(t)) for t in v)); break
def trivial(f):
    a = np.array(f[:-1]); nz = np.nonzero(a)[0]
    return len(nz) <= 2
nt = sorted(f for f in fac if not trivial(f))
print(f"L={Ls} c={c}: {len(fac)} facetas, {len(nt)} no triviales")
vals = set()
for f in nt:
    a = f[:-1]
    s = "  " + " ".join(f"{a[k]:+d}·t{coords[k][0]+1}{coords[k][1]}" for k in range(len(a)) if a[k]) + f" <= {f[-1]}"
    vals.add(tuple(sorted(set(abs(x) for x in a if x))))
    print(s)
print("coeficientes distintos usados:", vals)
