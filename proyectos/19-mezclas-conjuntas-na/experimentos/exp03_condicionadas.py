"""exp03: JM NA por condicionamiento (Joag-Dev–Proschan 1983, Thm 2.6): Y_1..Y_4 independientes
en {0,..,K} con pmf log-cóncavas, X = Y | ΣY = c es NA. Se buscan parámetros NO idénticos
con marginales de X iguales (mínimos cuadrados) y se mide el NA del simetrizado X^Π."""
import sys, numpy as np
from itertools import product
from scipy.optimize import least_squares
from na import ChequeoNA, simetrizar

K = int(sys.argv[1]); c = int(sys.argv[2]); T = int(sys.argv[3])
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 0)
vals = tuple(range(K + 1)); n = 4
pts = [x for x in product(vals, repeat=n) if sum(x) == c]
ch = ChequeoNA(n, vals)

def pmf(th):  # log-cóncava: log r_k = sum_{j<k} d_j con d decreciente: d_j = th0 - sum softplus
    d = [th[0]]
    for j in range(1, K):
        d.append(d[-1] - np.log1p(np.exp(th[j])))
    lr = np.concatenate([[0], np.cumsum(d)])
    return np.exp(lr)

def ley(TH):
    R = [pmf(TH[i * K:(i + 1) * K]) for i in range(n)]
    w = np.array([np.prod([R[i][x[i]] for i in range(n)]) for x in pts]); return w / w.sum()

def marg(p):
    return np.array([[sum(p[k] for k, x in enumerate(pts) if x[i] == v) for v in vals[:-1]] for i in range(n)])

def res(TH):
    m = marg(ley(TH)); return (m[1:] - m[0]).ravel()

peor = -1
for t in range(T):
    TH0 = rng.normal(0, 1.5, n * K)
    s = least_squares(res, TH0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if np.abs(s.fun).max() > 1e-11: continue
    p = ley(s.x)
    dif = max(np.abs(pmf(s.x[i*K:(i+1)*K]) / pmf(s.x[i*K:(i+1)*K]).sum() - pmf(s.x[:K]) / pmf(s.x[:K]).sum()).max() for i in range(n))
    if dif < 1e-6: continue  # Y idénticas: trivial
    lx = {x: w for x, w in zip(pts, p)}
    cx = ch.max_cov(p_vec := ch.vector(lx)); cs = ch.max_cov(ch.vector(simetrizar(lx)))
    peor = max(peor, cs)
    print(f"t={t}: Y no idénticas (dif {dif:.2g}); maxcov X = {cx:.2e}; maxcov X^Π = {cs:.3e}", flush=True)
print("max maxcov(X^Π) =", peor)
