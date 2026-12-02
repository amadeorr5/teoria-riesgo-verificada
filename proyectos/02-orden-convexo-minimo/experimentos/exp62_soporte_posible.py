"""Experimento 62 (intento 41): para cada clase (x, y) del Lema 5 con S(x) = 2, calcula por MILP (n = 4, marginales libres,
S >= 2) el conjunto Poss(x, y) de puntos que pueden estar en el soporte de un pi* lexicográfico que contenga a x e y.
Después resuelve un LP: ¿existe una ley soportada en Poss con pmf DECRECIENTES y pi(x), pi(y) >= eps?
Si es infactible, el certificado de Farkas es una prueba por conteo (como en los Lemas 6 y 7) para n = 4."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
from exp57_hueco_general import resolver
n = 4; m, l, i, j = 0, 1, 2, 3
def e(*pares):
    v = [0] * n
    for c, a in pares: v[c] += a
    return tuple(v)
clases = {"C1": (e((m, 1), (l, 1)), e((m, 1), (i, 3))), "C2": (e((m, 1), (l, 1)), e((m, 1), (l, 1), (i, 2))),
          "C3": (e((m, 1), (l, 1)), e((m, 3), (l, 1))), "C7": (e((m, 1), (l, 1)), e((m, 1), (l, 1), (i, 3))),
          "C4": (e((m, 2)), e((i, 2), (j, 2))), "C5": (e((m, 2)), e((m, 1), (i, 3))),
          "C6": (e((m, 2)), e((m, 2), (i, 2))), "C8": (e((m, 2)), e((m, 2), (i, 3)))}
def poss(x, y, smin=2):
    conocidos = {x, y}
    while True:
        st, msg, sop, _ = resolver(n, forzar=[x, y], objetivo=lambda p: p not in conocidos, alto=False, decrec=False,
                                   mu_max=99, usarT=False, smin=smin, tlim=1200)
        if sop is None: return None
        nuevos = {p for p, w in sop if p not in conocidos and w > 1e-6}
        if not nuevos: return conocidos
        conocidos |= {p for p, w in sop if w > 1e-7}
def lp_decreciente(P, x, y, eps=1e-3):
    P = sorted(P); N = len(P); Aeq = [np.ones(N)]; beq = [1.0]; Aub = []; bub = []
    for c in range(n):
        for v in range(3):  # p_c(v+1) - p_c(v) <= 0
            Aub.append([(1.0 if p[c] == v + 1 else 0.0) - (1.0 if p[c] == v else 0.0) for p in P]); bub.append(0.0)
    for z in (x, y):
        Aub.append([-1.0 if p == z else 0.0 for p in P]); bub.append(-eps)
    r = linprog(np.zeros(N), A_ub=np.array(Aub), b_ub=bub, A_eq=np.array(Aeq), b_eq=beq, bounds=(0, None), method="highs")
    return r
if __name__ == "__main__":
    for nom in (sys.argv[1:] or clases):
        x, y = clases[nom]; Ps = poss(x, y)
        if Ps is None: print(nom, ": x e y no coexisten en un pi*"); continue
        r = lp_decreciente(Ps, x, y)
        print(nom, "x =", x, "y =", y, "|Poss| =", len(Ps), "LP decreciente:", "FACTIBLE" if r.status == 0 else "infactible")
        print("   Poss:", sorted(Ps, key=lambda p: (sum(p), p)))
        if r.status == 0:
            print("   ley:", [(p, round(w, 4)) for p, w in zip(sorted(Ps), r.x) if w > 1e-9])
        sys.stdout.flush()
