"""Experimento 59 (intento 39): propiedad del hueco (GAP) en instancias al azar con n hasta 6.
GAP(L=3, k=2): ningún minimizante lexicográfico (E f_2, luego E S^2) tiene a la vez puntos con S <= 2 y con S >= 4.
El conjunto de minimizantes es convexo, así que GAP equivale a que no valgan a la vez
max P(S<=2) > 0 y max P(S>=4) > 0 sobre ese conjunto. No se pide mu < 3 ni T > 1."""
import itertools, random, sys
import numpy as np
from scipy.optimize import linprog
from exp58_afirmacion_Z import dec, rng
def gap_test(ms, k=2):
    n = len(ms); P = list(itertools.product(*[range(len(m)) for m in ms])); S = np.array([sum(p) for p in P])
    A = []; b = []
    for i in range(n):
        for v in range(len(ms[i])):
            A.append([1.0 if p[i] == v else 0.0 for p in P]); b.append(ms[i][v])
    A = np.array(A); b = np.array(b); fk = np.maximum(S - k, 0).astype(float); s2 = (S ** 2).astype(float)
    m = linprog(fk, A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    q = linprog(s2, A_ub=[fk], b_ub=[m + 1e-9], A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    def mx(mask):
        r = linprog(-mask.astype(float), A_ub=[fk, s2], b_ub=[m + 1e-9, q + 1e-7], A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        return -r.fun
    lo, hi = mx(S <= k), mx(S >= k + 2)
    return not (lo > 1e-6 and hi > 1e-6), lo, hi
if __name__ == "__main__":
    tab = {}; malos = []
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 200):
        n = rng.randint(3, 6); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        ok, lo, hi = gap_test(ms)
        tab[ok] = tab.get(ok, 0) + 1
        if not ok and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], lo, hi))
    print("GAP(3,2):", tab, malos)
