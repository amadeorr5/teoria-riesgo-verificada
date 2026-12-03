"""exp04 — Pares EXACTOS (X racional, Y = vértice racional exacto del LP de Bernstein) y prueba del LP de Z.

X: pmf racional en {0..N} (denominador DEN). Y: vértice del poliedro
  {Y pmf: E Y = E X, E Y^2 = E X^2, Bernstein(d) >= 0 en cada [j,j+1], E Y^3 >= E X^3 + gap}
con objetivo al azar; el vértice se reconstruye EXACTO resolviendo el sistema de restricciones activas.
Luego LP (float) de existencia de Z en grillas KZ = KT = 8, 32, 64. Imprime los pares con LP infactible en todas.
"""
import numpy as np, sys, json
from fractions import Fraction as F
from math import comb
import sympy as sp
from scipy.optimize import linprog
seed, N, DEN, TR = [int(a) for a in sys.argv[1:5]]
GAP = F(1, 100)
rng = np.random.default_rng(seed)
xs = np.arange(N + 1.0)
def sl(pts, t, k): return np.maximum(pts[None, :] - t[:, None], 0) ** k
def bern_rows_exact():
    rows = []
    for j in range(N):
        for k in range(4):
            r = [F(0)] * (N + 1)
            for x in range(j + 1, N + 1):
                a = x - j; c = [F(a ** 3), F(-3 * a ** 2), F(3 * a), F(-1)]
                r[x] = sum(F(comb(k, i), comb(3, i)) * c[i] for i in range(k + 1))
            rows.append(r)
    return rows
BRx = bern_rows_exact(); BR = np.array([[float(v) for v in r] for r in BRx])
def vertice(P):
    p = np.array([float(v) for v in P])
    A_eq = np.vstack([np.ones(N + 1), xs, xs ** 2]); b_eq = np.array([1, p @ xs, p @ xs ** 2])
    A_ub = np.vstack([-BR, -(xs ** 3)[None, :]]); b_ub = np.concatenate([-(BR @ p), [-(p @ xs ** 3) - float(GAP)]])
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    if r.status != 0: return None
    q = r.x
    # restricciones activas -> sistema exacto
    filas, lado = [], []
    for k in range(3):
        filas.append([F(i) ** k for i in range(N + 1)]); lado.append(sum(P[i] * F(i) ** k for i in range(N + 1)))
    slack = A_ub @ q - b_ub
    for idx in np.argsort(np.abs(slack)):
        if abs(slack[idx]) > 1e-9: break
        if idx < len(BRx):
            filas.append(BRx[idx]); lado.append(sum(BRx[idx][i] * P[i] for i in range(N + 1)))
        else:
            filas.append([F(i) ** 3 for i in range(N + 1)]); lado.append(sum(P[i] * F(i) ** 3 for i in range(N + 1)) + GAP)
    for i in range(N + 1):
        if q[i] < 1e-10:
            e = [F(0)] * (N + 1); e[i] = F(1); filas.append(e); lado.append(F(0))
    M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in f] for f in filas])
    b = sp.Matrix([sp.Rational(v.numerator, v.denominator) for v in lado])
    if M.rank() < N + 1: return None
    # elegir N+1 filas independientes
    sel = []; cur = sp.zeros(0, N + 1)
    for i in range(M.rows):
        cand = cur.col_join(M[i, :])
        if cand.rank() > cur.rows: cur = cand; sel.append(i)
        if len(sel) == N + 1: break
    sol = M.extract(sel, list(range(N + 1))).LUsolve(b.extract(sel, [0]))
    Q = [F(int(sp.fraction(v)[0]), int(sp.fraction(v)[1])) for v in sol]
    # verificación exacta de todas las restricciones
    if any(v < 0 for v in Q): return None
    for k in range(3):
        if sum(Q[i] * F(i) ** k for i in range(N + 1)) != sum(P[i] * F(i) ** k for i in range(N + 1)): return None
    for r_ in BRx:
        if sum(r_[i] * (Q[i] - P[i]) for i in range(N + 1)) < 0: return None
    if sum((Q[i] - P[i]) * F(i) ** 3 for i in range(N + 1)) < GAP: return None
    return Q
def Z_infactible(P, Q, K):
    p = np.array([float(v) for v in P]); q = np.array([float(v) for v in Q])
    zs = np.arange(0, N * K + 1) / K; tg = zs
    A_eq = np.vstack([zs ** k for k in range(4)]); b_eq = np.array([q @ xs ** k for k in range(4)])
    A_ub = np.vstack([-sl(zs, tg, 2), sl(zs, tg, 3)]); b_ub = np.concatenate([-(sl(xs, tg, 2) @ p), sl(xs, tg, 3) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + 1e-9, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status != 0
out = []
nv = 0
for it in range(TR):
    w = rng.dirichlet(np.ones(N + 1) * 0.5)
    P = [F(int(round(v * DEN)), DEN) for v in w]; P[-1] = 1 - sum(P[:-1])
    if P[-1] < 0: continue
    Q = vertice(P)
    if Q is None: continue
    nv += 1
    if all(Z_infactible(P, Q, K) for K in [8, 32, 64]):
        print("CANDIDATO EXACTO it=%d" % it, "X =", [str(v) for v in P], "Y =", [str(v) for v in Q])
        out.append({"X": [str(v) for v in P], "Y": [str(v) for v in Q]})
print("pares exactos validos:", nv, " candidatos:", len(out))
json.dump(out, open("exp04_candidatos_N%d_s%d.json" % (N, seed), "w"), indent=1)
