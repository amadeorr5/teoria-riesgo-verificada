"""Experimento 31 (intento 10): ¿la conjetura H (facetas 0/±1) sigue valiendo en instancias más grandes?
Facetas de conv{(1{x_i>=t})_{i,t} : x en prod{0..L_i}, sum x in {c,c+1}} con qhull, para varios (L, c).
Reporta, por instancia, el número de facetas y los valores absolutos de coeficientes que aparecen."""
import itertools, sys
import numpy as np
from scipy.spatial import ConvexHull
def facetas(Ls, c):
    coords = [(i, t) for i, L in enumerate(Ls) for t in range(1, L + 1)]
    pts = [[1 if x[i] >= t else 0 for (i, t) in coords] for x in itertools.product(*[range(L + 1) for L in Ls]) if sum(x) in (c, c + 1)]
    P = np.array(pts, float)
    H = ConvexHull(P)
    fac = set()
    for eq in H.equations:
        a = eq[:-1]; b = -eq[-1]
        m = min(abs(v) for v in a if abs(v) > 1e-9)
        v = np.concatenate([a, [b]]) / m
        for den in range(1, 60):
            w = v * den
            if np.allclose(w, np.round(w), atol=1e-6):
                fac.add(tuple(int(round(t)) for t in w)); break
        else:
            fac.add(("raro",) + tuple(np.round(v, 3)))
    return coords, fac
if __name__ == "__main__":
    casos = [((4, 4, 4), c) for c in range(1, 12)] + [((3, 3, 3, 3), c) for c in range(1, 12)] + \
            [((2, 2, 2, 2, 2), c) for c in range(1, 10)] + [((5, 3, 2), c) for c in range(1, 10)] + [((4, 3, 2, 1), c) for c in range(1, 10)]
    if len(sys.argv) > 1: casos = casos[int(sys.argv[1]):int(sys.argv[2])]
    for Ls, c in casos:
        try:
            coords, fac = facetas(Ls, c)
        except Exception as e:
            print(Ls, c, "error", str(e)[:60]); continue
        coefs = set()
        for f in fac:
            if f[0] == "raro": coefs.add("raro"); continue
            coefs |= set(abs(x) for x in f[:-1] if x)
        malos = [f for f in fac if f[0] == "raro" or max(abs(x) for x in f[:-1]) > 1]
        print(Ls, "c=", c, "facetas:", len(fac), "coefs:", sorted(coefs, key=str), "no 0/±1:", len(malos), malos[:2], flush=True)
