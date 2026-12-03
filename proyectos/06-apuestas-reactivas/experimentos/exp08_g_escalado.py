"""exp08: como exp07 (g(t) con acarreos <= F, banda c0*sqrt(f)+1), pero vectorizado y con escala diagonal
(D(f',f) = 2^{f'+2f} Dt: así cada entrada es C(a+b,b) 2^{-(a+b)} (4t)^{f'} <= 1) para evitar overflow con F grande. Iteración de punto fijo monótona."""
import sys
import numpy as np
from scipy.special import gammaln
import scipy.sparse as sp

def lCv(n, k):
    return gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1)

def construir(t, F, c0):
    lt = np.log(t)
    B = lambda f: int(c0 * np.sqrt(f)) + 1
    band = {f: np.arange(max(1, f - B(f)), min(2 * f, f + B(f), F) + 1) for f in range(1, F + 1)}
    # índice de (fp, f): fp en band[f]
    off = {}
    n = 0
    for f in range(1, F + 1):
        off[f] = n
        n += len(band[f])
    # inversa: para cada fp, los f con fp en band[f]
    usado = {fp: [] for fp in range(1, F + 1)}
    for f in range(1, F + 1):
        for k, fp in enumerate(band[f]):
            usado[fp].append((f, off[f] + k))
    ls = np.zeros(n)   # log de la escala 2^{f'+2f}
    src = np.zeros(n)  # fuente escalada
    for f in range(1, F + 1):
        fp = band[f]
        ls[off[f]: off[f] + len(fp)] = (fp + 2 * f) * np.log(2.0)
        src[off[f]: off[f] + len(fp)] = np.exp(lCv(2 * f + fp, 2 * fp) + fp * lt - (fp + 2 * f) * np.log(2.0))
    rows, cols, vals = [], [], []
    for fp in range(1, F + 1):
        if not usado[fp]:
            continue
        fs = np.array([a for a, _ in usado[fp]])
        ii = np.array([b for _, b in usado[fp]])
        fpp = band[fp]
        jj = off[fp] + np.arange(len(fpp))
        Lm = lCv(2 * fs[:, None] + fp - fpp[None, :], 2 * fp - fpp[None, :]) + fp * lt
        Lm = Lm + ls[jj][None, :] - ls[ii][:, None]
        rows.append(np.repeat(ii, len(jj))); cols.append(np.tile(jj, len(ii))); vals.append(np.exp(Lm).ravel())
    T = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n))
    i1 = [off[1] + k for k, fp in enumerate(band[1]) if fp in (1, 2)]
    return T, ls, i1, src

def g_escalado(t, F, c0=5.0, tol=1e-12, maxit=10 ** 6, T=None):
    T, ls, i1, one = construir(t, F, c0)
    Dt = np.zeros(T.shape[0])
    gold = -1
    for it in range(maxit):
        Dt = one + T @ Dt
        g = t + t * t * (1.0 + np.sum(np.exp(ls[i1]) * Dt[i1]))
        if abs(g - gold) < tol:
            break
        gold = g
    return g, it

if __name__ == "__main__":
    F = int(sys.argv[1]); c0 = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
    ps = [float(x) for x in sys.argv[3:]] or [0.495, 0.498, 0.499, 0.5]
    for p in ps:
        g, it = g_escalado(p * (1 - p), F, c0)
        print(f"F={F} c0={c0} p={p}: g >= {g:.6f} (iter {it})", flush=True)
