"""exp21: inf de RVaR bajo DMRL con media 1 y E X^2 = m2, fórmula del Teorema 9(d):
  kappa <= 1: W = 1 - sqrt(s/beta)(1-kappa) si s <= beta; kappa si s >= beta   (s = m2 - 1)
  kappa >= 1: W = 1 + min_{0<=t<=min(k, -ln(1-s))} [t + (k-t) sqrt(1 - (1-s) e^t)],  k = kappa - 1.
Control: (i) leyes DMRL al azar (M no creciente en [0,1], constante a trozos, integrales exactas) nunca quedan por debajo;
(ii) SLSQP sobre M en grilla (cota superior del inf) queda por encima y cerca."""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(7)
def datos(al, be):
    a, b = -np.log(1 - al), -np.log(1 - be); cb = np.exp(-b) / (be - al); de = cb * (b - a)
    return a, b, cb, 1 + a - de
def W_dmrl(al, be, m2):
    a, b, cb, ka = datos(al, be); s = m2 - 1
    if ka <= 1: return ka if s >= be else 1 - np.sqrt(s / be) * (1 - ka)
    k = ka - 1; T = min(k, -np.log(1 - s)) if s < 1 else k
    t = np.linspace(0, T, 4001)
    return 1 + (t + (k - t) * np.sqrt(np.maximum(0, 1 - (1 - s) * np.exp(t)))).min()
def evalM(cortes, niveles, a, b, cb):
    """M = niveles[i] en [cortes[i], cortes[i+1]); cortes[0]=0, último tramo hasta infinito. Exacto."""
    R = 1.0; Q = 0.0
    for i, l in enumerate(niveles):
        lo = cortes[i]; hi = cortes[i + 1] if i + 1 < len(cortes) else np.inf
        R += l * (max(0, min(hi, a) - lo) - cb * max(0, min(hi, b) - max(lo, a)))
        Q += l * l * (np.exp(-lo) - (0 if hi == np.inf else np.exp(-hi)))
    return R, 1 + Q
for al, be in ((0.5, 0.9), (0.9, 0.99), (0.7, 0.8), (0.3, 0.7), (0.1, 0.5), (0.95, 0.99)):
    a, b, cb, ka = datos(al, be)
    peor = np.inf
    for _ in range(20000):
        k = rng.integers(1, 5); cortes = np.concatenate([[0], np.sort(rng.uniform(0, b + 2, k))])
        niveles = np.sort(rng.uniform(0, 1, k + 1))[::-1] * (rng.uniform() < 0.5 or 1) ; niveles[rng.uniform(size=k+1) < 0.2] *= 1
        niveles = np.sort(niveles)[::-1]
        R, m2 = evalM(cortes, niveles, a, b, cb)
        if m2 <= 1.0000001: continue
        peor = min(peor, R - W_dmrl(al, be, m2))
    # SLSQP en grilla
    H = 0.05; y = np.arange(0, b + 3, H)
    w = np.clip(np.minimum(y + H, a) - y, 0, None) - cb * np.clip(np.minimum(y + H, b) - np.maximum(y, a), 0, None)
    e = np.exp(-y) - np.exp(-(y + H))
    filas = []
    for m2 in (1.05, 1.3, 1.7):
        Mf = lambda t: np.cumsum(t[::-1])[::-1]
        cons = [{'type': 'ineq', 'fun': lambda t: 1 - t.sum()}, {'type': 'eq', 'fun': lambda t, m2=m2: 1 + (Mf(t) ** 2 * e).sum() - m2}]
        best = np.inf
        for j in range(3):
            x0 = np.zeros(len(y)); x0[rng.integers(0, len(y))] = np.sqrt(m2 - 1); x0 = np.abs(x0 + 0.01 * rng.standard_normal(len(y)) * (j > 0))
            r = minimize(lambda t: 1 + (w * Mf(t)).sum(), x0, method='SLSQP', bounds=[(0, 1)] * len(y), constraints=cons, options={'maxiter': 1000, 'ftol': 1e-12})
            if r.success: best = min(best, r.fun)
        filas.append(f"m2={m2}: fórmula {W_dmrl(al, be, m2):.5f} SLSQP {best:.5f}")
    print(f"alpha={al} beta={be} kappa={ka:.4f}: min(R - W) sobre 20000 leyes al azar = {peor:.2e}; " + "; ".join(filas), flush=True)
