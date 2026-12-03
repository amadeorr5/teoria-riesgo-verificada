"""Exp04 (R5): certificados phi con pocas bisagras.  phi(s) = a + b s + sum_i c_i (s - t_i)^+,
c_i >= 0.  Margen del certificado = B - [1/2 int phi + 2 int (N - phi)^+]  (Lema densitydual, c = 2).
Para cada escalera se minimiza sobre los parametros (Nelder-Mead con varios arranques)."""
import sys, numpy as np
from scipy.optimize import minimize
from exp01_escaleras import xis
S = np.linspace(0, 2, 8001); h = S[1] - S[0]
def integ(y): return h * (y.sum() - 0.5 * (y[0] + y[-1]))
def margen_cert(p, N, B, k):
    a, b = p[0], p[1]; t = p[2:2 + k]; c = np.abs(p[2 + k:])
    phi = a + b * S + sum(ci * np.maximum(S - ti, 0) for ci, ti in zip(c, t))
    return B - (0.5 * integ(phi) + 2 * integ(np.maximum(N - phi, 0)))
def mejor(eta, k, rng, arr=12):
    N = sum((S >= x - 1e-12).astype(float) for x in xis(eta)); B = 2 * sum(1 - e for e in eta)
    best = -9
    for _ in range(arr):
        p0 = np.r_[rng.uniform(-1, 0), rng.uniform(0, 2), np.sort(rng.uniform(0, 2, k)), rng.uniform(0, 4, k)]
        r = minimize(lambda p: -margen_cert(p, N, B, k), p0, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-6, fatol=1e-9))
        best = max(best, -r.fun)
    return best
if __name__ == '__main__':
    m = int(sys.argv[1]); k = int(sys.argv[2]); rng = np.random.default_rng(0)
    malos = 0; tot = 0
    for mask in range(1, 2 ** (m - 1)):
        eta = [j / m for j in range(1, m) if mask >> (j - 1) & 1]
        if len(eta) < 2: continue
        v = mejor(eta, k, rng); tot += 1
        if v < -1e-4:
            malos += 1; print("sin certificado con", k, "bisagras:", [round(e * m) for e in eta], round(v, 5), flush=True)
    print(f"m={m} bisagras={k}: {tot - malos}/{tot} escaleras (r>=2) certificadas")
