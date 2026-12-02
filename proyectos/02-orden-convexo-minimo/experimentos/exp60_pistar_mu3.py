"""Experimento 60 (intento 40): con mu >= 3, L <= 3 y pmf decrecientes, ¿todo minimizante lexicográfico pi*_c
(E f_c, luego E S^2, con c = floor(mu)) está soportado en {c, c+1}?  Si vale, el caso mu >= 3 se reduce a GAP(3,c)
más una cota inferior. Se mide max P(S notin {c,c+1}) sobre el conjunto (convexo) de los pi*_c."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from exp58_afirmacion_Z import dec, rng
def prueba(ms):
    n = len(ms); P = list(itertools.product(*[range(len(m)) for m in ms])); S = np.array([sum(p) for p in P])
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(np.floor(mu + 1e-12))
    A = []; b = []
    for i in range(n):
        for v in range(len(ms[i])):
            A.append([1.0 if p[i] == v else 0.0 for p in P]); b.append(ms[i][v])
    A = np.array(A); b = np.array(b); fk = np.maximum(S - c, 0).astype(float); s2 = (S ** 2).astype(float)
    m = linprog(fk, A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    q = linprog(s2, A_ub=[fk], b_ub=[m + 1e-9], A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    fuera = ((S < c) | (S > c + 1)).astype(float)
    r = linprog(-fuera, A_ub=[fk, s2], b_ub=[m + 1e-9, q + 1e-7], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return -r.fun, c
if __name__ == "__main__":
    tab = {}; malos = []
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
        n = rng.randint(3, 6); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m))
        if mu < 3: continue
        f, c = prueba(ms); ok = f < 1e-7
        tab[ok] = tab.get(ok, 0) + 1
        if not ok and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], c, f))
    print("pi*_c en {c,c+1}:", tab, malos)
