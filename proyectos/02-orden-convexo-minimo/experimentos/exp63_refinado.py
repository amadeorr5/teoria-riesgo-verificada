"""Experimento 63 (intento 41): relajación refinada para las clases C1, C3, C5, C6 (n = 4).
Soporte dentro de Poss(x, y) (exp62), pmf DECRECIENTES, pi(x), pi(y) >= eps, y además:
  (i)  compatibilidad Σ-CM entre todo par de puntos usados (z_p + z_q <= 1 si no son Σ-CM);
  (ii) opcional: prohibir pares (Lo, H) de las clases ya resueltas (C2, C7, C4, C8).
Si es infactible, la contradicción usa sólo pares + monotonía."""
import itertools, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from exp55_configuraciones_K3 import sigma_ok
from exp62_soporte_posible import clases, poss, n
def clase(x, y):
    if sum(x) > sum(y): x, y = y, x
    return tuple(sorted(((a, b) for a, b in zip(x, y) if a or b), reverse=True))
RESUELTAS = {((1, 1), (1, 1), (0, 2)), ((1, 1), (1, 1), (0, 3)), ((2, 0), (0, 2), (0, 2)), ((2, 2), (0, 3))}
def refinado(nom, excluir=True, eps=1e-3):
    x, y = clases[nom]; P = sorted(poss(x, y)); N = len(P)
    filas = []; lo = []; hi = []
    def add(row, a, b): filas.append(row); lo.append(a); hi.append(b)
    for a in range(N):
        r = np.zeros(2 * N); r[a] = 1; r[N + a] = -1; add(r, -np.inf, 0)
    for a in range(N):
        for b in range(a + 1, N):
            p, q = P[a], P[b]; malo = not sigma_ok(p, q)
            if excluir and min(sum(p), sum(q)) == 2 and max(sum(p), sum(q)) >= 4 and clase(p, q) in RESUELTAS: malo = True
            if malo:
                r = np.zeros(2 * N); r[N + a] = 1; r[N + b] = 1; add(r, -np.inf, 1)
    r = np.zeros(2 * N); r[:N] = 1; add(r, 1, 1)
    for c in range(n):
        for v in range(3):
            r = np.zeros(2 * N)
            for a, p in enumerate(P): r[a] = (p[c] == v) - (p[c] == v + 1)
            add(r, 0, np.inf)
    for z in (x, y):
        r = np.zeros(2 * N); r[P.index(z)] = 1; add(r, eps, np.inf)
    res = milp(np.zeros(2 * N), constraints=LinearConstraint(np.array(filas), lo, hi),
               integrality=np.r_[np.zeros(N), np.ones(N)], bounds=Bounds(0, 1))
    if res.x is None: return "infactible"
    return [(P[a], round(res.x[a], 4)) for a in range(N) if res.x[a] > 1e-7]
if __name__ == "__main__":
    for nom in sys.argv[1:] or ["C1", "C3", "C5", "C6"]:
        print(nom, "solo pares:", refinado(nom, excluir=False))
        print(nom, "pares + sin clases resueltas:", refinado(nom, excluir=True)); sys.stdout.flush()
