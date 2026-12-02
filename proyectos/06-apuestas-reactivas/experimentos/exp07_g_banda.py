"""exp07: g(t) con acarreos <= F y banda |f' - f| <= c0*sqrt(f) + 1, resolviendo el sistema lineal
D = s + T D por iteración de punto fijo con matriz dispersa. Cota inferior de g (todos los pesos son >= 0) salvo error numérico."""
import sys
import numpy as np
from math import lgamma, log, sqrt
import scipy.sparse as sp
import scipy.sparse.linalg as spl

def lC(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)

def g_banda(t, F, c0=5.0, ret_sol=False, tol=1e-12, maxit=200000):
    lt = log(t)
    def band(f):
        B = int(c0 * sqrt(f)) + 1
        return range(max(1, f - B), min(2 * f, f + B, F) + 1)
    idx = {}
    for f in range(1, F + 1):
        for fp in band(f):
            idx[(fp, f)] = len(idx)
    n = len(idx)
    rows, cols, vals = [], [], []
    s = np.zeros(n)
    for (fp, f), i in idx.items():
        # D(fp, f) = t^fp [ C(2f+fp, 2fp) + sum_{f''} C(2f+fp-f'', 2fp-f'') D(f'', fp) ]
        s[i] = np.exp(lC(2 * f + fp, 2 * fp) + fp * lt)
        for fpp in band(fp):
            j = idx[(fpp, fp)]
            rows.append(i); cols.append(j)
            vals.append(np.exp(lC(2 * f + fp - fpp, 2 * fp - fpp) + fp * lt))
    T = sp.csr_matrix((vals, (rows, cols)), shape=(n, n))
    # iteración de punto fijo desde 0 (monótona creciente, estable: todo es >= 0)
    D = np.zeros(n)
    i1 = [idx[(fp, 1)] for fp in (1, 2) if (fp, 1) in idx]
    gold = -1
    for it in range(maxit):
        D = s + T @ D
        g = t + t * t * (1.0 + D[i1].sum())
        if abs(g - gold) < tol:
            break
        gold = g
    if ret_sol:
        return g, D, idx, T, s
    return g

if __name__ == "__main__":
    PS = [0.45, 0.48, 0.49, 0.495, 0.498, 0.5]
    for F in [int(x) for x in sys.argv[1:]] or [80, 160]:
        out = []
        for p in PS:
            out.append((p, round(g_banda(p * (1 - p), F), 6)))
        print("F =", F, out, flush=True)
