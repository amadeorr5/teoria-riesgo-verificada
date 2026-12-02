"""Experimento 14: facetas de conv{(1{x_i>=1}, 1{x_i=2})_i : x in {0,1,2}^n, sum x in {c, c+1}} (coordenadas a_i, q_i).
Se listan las facetas no triviales (no de la forma 0<=q_i<=a_i<=1 ni c <= sum(a+q) <= c+1) en enteros."""
import itertools, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.spatial import ConvexHull

def facetas(n, c):
    pts = []
    for x in itertools.product(range(3), repeat=n):
        if sum(x) in (c, c + 1):
            pts.append([int(v >= 1) for v in x] + [int(v == 2) for v in x])
    P = np.array(pts, float)
    H = ConvexHull(P, qhull_options="QJ") if False else ConvexHull(P)
    out = set()
    for eq in H.equations:
        a = eq[:-1]; b = -eq[-1]   # a.x <= b
        m = max(abs(a).max(), 1e-12)
        k = None
        for den in range(1, 13):
            v = np.concatenate([a, [b]]) / m * den
            if np.allclose(v, np.round(v), atol=1e-6):
                k = tuple(int(round(t)) for t in v); break
        out.add(k)
    return out

def trivial(f, n):
    a, b = np.array(f[:-1]), f[-1]
    nz = np.nonzero(a)[0]
    if len(nz) <= 2: return True
    if np.all(a[:n] == a[n:]) and len(set(a[:n])) == 1: return True
    return False

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for c in range(1, 2 * n):
        fs = [f for f in facetas(n, c) if f and not trivial(f, n)]
        print(f"n={n} c={c}: {len(fs)} facetas no triviales")
        for f in sorted(fs)[:12]:
            print("   a·", f[:n], " q·", f[n:-1], " <=", f[-1])

def cuenta_max_min(n, c, I, J):
    vals = []
    for x in itertools.product(range(3), repeat=n):
        if sum(x) in (c, c + 1):
            vals.append(sum(x[i] >= 1 for i in I) + sum(x[j] == 2 for j in J))
    return max(vals), min(vals)

def familia(n, c):
    """desigualdades de conteo para todos los (I, J) disjuntos, en el mismo formato a·x <= b."""
    out = set()
    for asg in itertools.product(range(3), repeat=n):  # 0: fuera, 1: en I, 2: en J
        I = [i for i in range(n) if asg[i] == 1]; J = [i for i in range(n) if asg[i] == 2]
        if not I and not J: continue
        M, m = cuenta_max_min(n, c, I, J)
        v = [int(i in I) for i in range(n)] + [int(j in J) for j in range(n)]
        out.add(tuple(v + [M])); out.add(tuple([-t for t in v] + [-m]))
    return out

def chequear(n):
    for c in range(1, 2 * n - 1):
        try:
            fs = facetas(n, c)
        except Exception:
            continue
        fam = familia(n, c)
        raras = [f for f in fs if not trivial(f, n) and f not in fam]
        print(f"n={n} c={c}: {len(fs)} facetas; no triviales fuera de la familia de conteo: {len(raras)}", raras[:3], flush=True)
