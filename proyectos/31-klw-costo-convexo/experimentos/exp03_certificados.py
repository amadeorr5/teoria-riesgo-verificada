"""exp03: certificados exactos (racionales) para la pregunta 4 de KLW.
Reducción: con M = {probabilidades sobre los K con |K| = k} (simétrico), min_X max_{|K|=k} E f(S_K) = min_X E c_k(X), con
c_k(x) = promedio sobre |K| = k de f(sum_K x_i). Esto vale tanto sobre todos los acoplamientos como sobre las JM, porque el máximo es
>= el promedio y la simetrización (que preserva JM) iguala ambos.
Para cada caso:
  (P) acoplamiento intercambiable explícito (pesos por órbita) y su valor v, calculado exacto;
  (D) potencial phi en {0..m-1} con sum_i phi(x_i) <= c_k(x) en toda la grilla, y n E phi(X) = v: así v es el mínimo sobre TODOS;
  (J) potencial psi con sum_i psi(x_i) <= c_k(x) en los x con sum x = c: n E psi(X) = vJ es cota inferior para TODA JM, y una JM
      intercambiable explícita la alcanza.
Si v < vJ, ninguna JM (intercambiable o no) resuelve el problema.
"""
import itertools, sys
from fractions import Fraction as Fr
from math import comb
import numpy as np
from scipy.optimize import linprog
from exp01_vertices import orbitas, vertices, ley_mezcla

def ck(x, k, f):
    return sum(Fr(f(sum(x[i] for i in K))) for K in itertools.combinations(range(len(x)), k)) / comb(len(x), k)

def potencial(n, m, k, f, solo_jm):
    pts = [x for x in itertools.product(range(m), repeat=n) if (not solo_jm) or 2 * sum(x) == n * (m - 1)]
    A = np.zeros((len(pts), m)); b = np.zeros(len(pts))
    for r, x in enumerate(pts):
        for a in x: A[r, a] += 1
        b[r] = float(ck(x, k, f))
    res = linprog(-np.ones(m) * n / m, A_ub=A, b_ub=b, bounds=[(None, None)] * m, method='highs')
    phi = [Fr(v).limit_denominator(10000) for v in res.x]
    # en el caso JM, phi está definida módulo afines: fijar la redundancia no cambia nada
    holg = min(ck(x, k, f) - sum(phi[a] for a in x) for x in pts)
    return phi, holg, n * sum(phi) / m

def mejor_vertice(n, m, k, f, solo_jm):
    orbs = orbitas(n, m)
    if solo_jm: orbs = [o for o in orbs if 2 * sum(o) == n * (m - 1)]
    best = None
    for v in vertices(orbs, m):
        L = ley_mezcla(v, orbs, k); val = sum(p * Fr(f(s)) for s, p in L.items())
        if best is None or val < best[0]: best = (val, {orbs[j]: w for j, w in v.items()})
    return best

CASOS = [
    (3, 3, 2, "(x-2)_+", lambda x: max(0, x - 2)),
    (3, 3, 2, "(x-2)_+ + x^2/4", lambda x: max(0, x - 2) + Fr(x * x, 4)),
    (3, 3, 2, "x^2", lambda x: x * x),
    (4, 4, 2, "(x-2)_+", lambda x: max(0, x - 2)),
    (4, 4, 2, "(x-4)_+", lambda x: max(0, x - 4)),
    (4, 4, 3, "(x-4)_+", lambda x: max(0, x - 4)),
    (4, 4, 3, "(x-5)_+", lambda x: max(0, x - 5)),
    (4, 4, 2, "x^2", lambda x: x * x),
    (4, 4, 3, "x^2", lambda x: x * x),
]
if __name__ == "__main__":
    for n, m, k, name, f in CASOS:
        v, X = mejor_vertice(n, m, k, f, False)
        vJ, XJ = mejor_vertice(n, m, k, f, True)
        phi, h, vd = potencial(n, m, k, f, False)
        psi, hJ, vdJ = potencial(n, m, k, f, True)
        okD = h >= 0 and vd == v
        okJ = hJ >= 0 and vdJ == vJ
        print(f"n={n} m={m} k={k} f={name}")
        print(f"  (P) min sobre todos = {v}, alcanzado por pesos por orbita {{{', '.join(f'{o}:{w}' for o, w in X.items())}}}")
        print(f"  (D) phi = {[str(t) for t in phi]}, holgura minima {h}, n E phi = {vd}  -> {'CERTIFICADO' if okD else 'FALLA'}")
        print(f"  (J) min sobre JM = {vJ}, JM {{{', '.join(f'{o}:{w}' for o, w in XJ.items())}}}; psi = {[str(t) for t in psi]}, holgura {hJ}, n E psi = {vdJ} -> {'CERTIFICADO' if okJ else 'FALLA'}")
        print(f"  {'BRECHA: ninguna JM es optima' if v < vJ else 'sin brecha: una JM es optima'} (diferencia {vJ - v})", flush=True)
