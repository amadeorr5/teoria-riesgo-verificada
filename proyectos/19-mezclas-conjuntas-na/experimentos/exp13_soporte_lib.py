"""Biblioteca para exp14 (sacada de exp13_soporte.py): oráculo NA exacto por bipartición, órbitas, restricciones."""

import sys, numpy as np, itertools
from scipy.optimize import minimize, linprog
from na import superiores, orbita
vals = tuple(int(v) for v in sys.argv[1].split(',')); c = int(sys.argv[2])
k = len(vals); n = 4
pts = [x for x in itertools.product(vals, repeat=n) if sum(x) == c]; N = len(pts); idx = {x: i for i, x in enumerate(pts)}
bips = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
g3 = list(itertools.product(vals, repeat=3)); i3 = {b: j for j, b in enumerate(g3)}
g2 = list(itertools.product(vals, repeat=2)); i2 = {b: j for j, b in enumerate(g2)}
def cubr(g, ig, d):
    cub = [(ig[b], ig[b[:j] + (vals[vals.index(b[j]) + 1],) + b[j + 1:]]) for b in g for j in range(d) if b[j] != vals[-1]]
    A = np.zeros((len(cub), len(g)))
    for r_, (lo, hi) in enumerate(cub): A[r_, lo] = 1; A[r_, hi] = -1
    return A
AC = {3: (g3, i3, cubr(g3, i3, 3)), 2: (g2, i2, cubr(g2, i2, 2))}
U1 = [frozenset((v,) for v in vals if v >= t) for t in vals[1:]]
U2 = [U for U in superiores(vals, 2) if 0 < len(U) < k * k]
pre = []
for A, B in bips:
    Us = U1 if len(A) == 1 else U2
    um = np.array([[1.0 if tuple(x[i] for i in A) in U else 0. for x in pts] for U in Us])
    g, ig, Ac = AC[len(B)]
    bi = np.array([ig[tuple(x[i] for i in B)] for x in pts]); pre.append((um, bi, g, Ac))
def oraculo(p, tol):
    out = []
    for um, bi, g, Ac in pre:
        for u in um:
            PU = u @ p
            if PU < 1e-13 or PU > 1 - 1e-13: continue
            w = np.zeros(len(g)); np.add.at(w, bi, p * (u - PU))
            r = linprog(-w, A_ub=Ac, b_ub=np.zeros(Ac.shape[0]), bounds=[(0, 1)] * len(g), method='highs')
            z = np.round(r.x)
            if w @ z > tol: out.append((u, z[bi], w @ z))
    return out
def restr(u, v, P):  # covarianza como función de las variables y (p = P y)
    L = u * v
    return (lambda y: -(L @ (P @ y) - (u @ (P @ y)) * (v @ (P @ y))),
            lambda y: -((L - (v @ (P @ y)) * u - (u @ (P @ y)) * v) @ P))
multis = sorted({tuple(sorted(x)) for x in pts})
O = np.zeros((N, len(multis)))
for j, m in enumerate(multis):
    for x, w in orbita(m).items(): O[idx[x], j] += float(w)
M1 = np.array([[1.0 if x[0] == v else 0. for x in pts] for v in vals])  # marginal de X_1
eqN = [np.ones(N)] + [np.array([(x[i] == v) - (x[0] == v) for x in pts], float) for i in range(1, n) for v in vals[:-1]]
AeqN = np.array(eqN); beqN = np.zeros(len(eqN)); beqN[0] = 1
AeqE = np.ones((1, len(multis))); beqE = np.array([1.0])
