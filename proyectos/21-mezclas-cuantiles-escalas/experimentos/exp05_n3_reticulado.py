"""R4 (iii), n = 3 (exploratorio, aproximación reticular): masa atómica máxima P(X1+..+Xn = c)
con X_i en la grilla h(j + 1/2) y masas por celda de la ley continua. LP de 'mezcla conjunta parcial'.
Compara D_n(F^{n λ_1},...,F^{n λ_n}) con D_n(F,...,F)."""
import numpy as np, itertools, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

def cellmass_fn(Fcdf, scale, M, h):
    edges = np.arange(M + 1) * h
    if scale == 0:
        out = np.zeros(M); out[0] = 1.0; return out
    return np.diff(np.array([Fcdf(e / scale) for e in edges]))

def maxatom(ms, s):
    # ms: lista de vectores de masa por celda; s: índice suma (j1+...+jn = s)
    n = len(ms); M = len(ms[0])
    sup = [np.nonzero(m > 1e-15)[0] for m in ms]
    var = [t for t in itertools.product(*sup[:-1]) if 0 <= s - sum(t) < M and ms[-1][s - sum(t)] > 1e-15]
    if not var: return 0.0
    A = lil_matrix((n * M, len(var)))
    for k, t in enumerate(var):
        full = list(t) + [s - sum(t)]
        for i, j in enumerate(full): A[i * M + j, k] += 1
    r = linprog(-np.ones(len(var)), A_ub=A.tocsr(), b_ub=np.concatenate(ms), bounds=(0, None), method='highs')
    return -r.fun

def run(nombre, Fcdf, lam, K, sums=None):
    n = len(lam); h = 1.0 / K; M = int(round(n * max(1.0, n * max(lam)) * K)) + 1
    mR = [cellmass_fn(Fcdf, 1.0, M, h)] * n
    mL = [cellmass_fn(Fcdf, n * l, M, h) for l in lam]
    best = None
    for s in (sums if sums is not None else range(0, n * K)):
        L = maxatom(mL, s); R = maxatom(mR, s)
        if best is None or L - R > best[0]: best = (L - R, (s + n / 2) * h, L, R)
    print(nombre, 'lam =', lam, 'K =', K, 'mejor: dif = %.4f en c = %.4f (izq %.4f, der %.4f)' % best, flush=True)

if __name__ == '__main__':
    U2 = lambda x: np.sqrt(min(max(x, 0.0), 1.0))
    step = lambda x: (2 * min(max(x, 0), 0.25) + (2/3) * max(min(x, 1) - 0.25, 0))
    # control n = 2
    run('U2 n=2', U2, (0.25, 0.75), 24)
    run('step n=2', step, (0.25, 0.75), 24)
    for lam in [(1/6, 1/3, 1/2), (0.1, 0.3, 0.6), (1/6, 1/6, 2/3), (0.5, 0.5, 0.0), (1/3, 2/3, 0.0), (0.2, 0.2, 0.6)]:
        run('U2 n=3', U2, lam, 12)
        run('step n=3', step, lam, 12)
