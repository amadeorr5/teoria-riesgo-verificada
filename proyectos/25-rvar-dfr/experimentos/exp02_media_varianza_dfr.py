# exp02 (2026-12-03): peor caso de RVaR_{a,b} bajo DFR con media 1 y E X^2 <= m2 (exploratorio).
# g = sum_k th_k (y - c_k)_+, th >= 0.  E g = sum th_k e^{-c_k};
# E g^2 = th' G th, G_jk = e^{-max}(2 + |c_j - c_k|).  Problema convexo (SOCP) resuelto con SLSQP.
import numpy as np, sys
from scipy.optimize import minimize
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from exp01_media_dfr import R_gc, formula, yq

def resolver(a, b, m2, C=12.0, N=241):
    c = np.linspace(0, C, N)
    m = np.exp(-c)
    G = np.exp(-np.maximum.outer(c, c)) * (2 + np.abs(np.subtract.outer(c, c)))
    r = np.array([R_gc(ck, a, b) for ck in c])
    best = None
    for c0 in [0.0, min(formula(a, b)[1], C)]:
        th0 = np.zeros(N); k = np.argmin(abs(c - c0)); th0[k] = 1 / m[k]
        if th0 @ G @ th0 > m2:  # arranque factible: Exp(1) escalada
            th0 = np.zeros(N); th0[0] = 1.0
        res = minimize(lambda t: -(r @ t), th0, jac=lambda t: -r, method='SLSQP',
                       bounds=[(0, None)] * N,
                       constraints=[{'type': 'eq', 'fun': lambda t: m @ t - 1, 'jac': lambda t: m},
                                    {'type': 'ineq', 'fun': lambda t: m2 - t @ G @ t, 'jac': lambda t: -2 * G @ t}],
                       options={'maxiter': 2000, 'ftol': 1e-13})
        if best is None or -res.fun > -best.fun: best = res
    th = best.x
    sop = [(round(c[i], 3), round(th[i], 4)) for i in range(N) if th[i] > 1e-6 * th.max()]
    return -best.fun, sop, th @ G @ th

if __name__ == '__main__':
    for (a, b) in [(0.5, 0.9), (0.9, 0.99), (0.8, 0.95)]:
        f0, c0 = formula(a, b)
        print(f"== RVaR({a},{b}); solo media: sup={f0:.5f} en c*={c0:.3f}, E X^2 de ese extremo = {2*np.exp(c0):.3f}")
        for m2 in [2.0, 2.5, 3.0, 5.0, 10.0]:
            v, sop, s2 = resolver(a, b, m2)
            print(f"   m2={m2:5.2f}: sup~{v:.5f}  E g^2={s2:.4f}  nodos (c, theta)={sop}")
