"""Experimento 70 (intento 49): ¿la solución primal del motor (ley sobre TIPOS, con la monotonía de las genéricas
agregada) se puede realizar como un acoplamiento verdadero, con N coordenadas genéricas, que sea lexicográficamente
óptimo?  Si sí, es un contraejemplo a GAP(3,c); si no, el LP sobre el espacio completo muestra qué falta.
Construcción: la masa de cada tipo se reparte uniformemente entre todas las ubicaciones de sus valores genéricos
en coordenadas genéricas distintas (simétrico en las genéricas)."""
import itertools, sys
import numpy as np
from scipy.optimize import linprog
import exp65_prueba_ciclos as M, exp67_mu_mayor_3 as E

def realizar(K, tipos, pesos, N):
    pi = {}
    for t, w in zip(tipos, pesos):
        if w < 1e-12: continue
        spec, fr = t
        ubic = list(itertools.permutations(range(N), len(fr)))
        for u in ubic:
            v = [0] * N
            for pos, val in zip(u, fr): v[pos] = val
            p = tuple(spec) + tuple(v)
            pi[p] = pi.get(p, 0) + w / len(ubic)
    return pi

def chequear(pi, c):
    n = len(next(iter(pi)))
    marg = [[sum(w for p, w in pi.items() if p[i] == v) for v in range(4)] for i in range(n)]
    dec = all(marg[i][v] >= marg[i][v + 1] - 1e-12 for i in range(n) for v in range(3))
    P = list(itertools.product(range(4), repeat=n)); S = np.array([sum(p) for p in P])
    A = []; b = []
    for i in range(n):
        for v in range(4):
            A.append([1.0 if p[i] == v else 0.0 for p in P]); b.append(marg[i][v])
    A = np.array(A); f = np.maximum(S - c, 0).astype(float)
    m = linprog(f, A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    q = linprog((S ** 2).astype(float), A_ub=[f], b_ub=[m + 1e-9], A_eq=A, b_eq=b, bounds=(0, None), method="highs").fun
    Ef = sum(w * max(sum(p) - c, 0) for p, w in pi.items()); Es2 = sum(w * sum(p) ** 2 for p, w in pi.items())
    return dec, [[round(v, 4) for v in mm] for mm in marg], (round(Ef, 6), round(m, 6)), (round(Es2, 6), round(q, 6))

if __name__ == "__main__":
    c = 3; x, y = (3, 0), (2, 3); N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    M.f2 = E.fk(c); M.SMIN = 3; M.SMAX = 5; M.MEDIA = 3; M.MEDIA_SUP = 4
    est = M.Estado(2, [x, y], []); M.cerrar_presentes(est)
    T = M.permitidos(est); w = M.primal(est, T)
    print("primal:", [(t, round(v, 4)) for t, v in zip(T, w) if v > 1e-9])
    pi = realizar(2, T, w, N)
    print("N =", N, "puntos:", len(pi))
    print("decreciente, marginales, (E f_c, m_c), (E S^2, min):", chequear(pi, c))
