# exp05 (2026-12-03): mejor caso (inf) de RVaR_{a,b} bajo DFR con media 1 y E X^2 <= m2 (exploratorio, SLSQP sobre rayos).
# Para beta < 1, inf con "= m2" = inf con "<= m2" (agregar varianza en la cola lejana sin subir RVaR).
import os, sys
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exp01_media_dfr import R_gc, yq, kappa

def resolver_inf(a, b, m2, C=8.0, N=161):
    c = np.linspace(0, C, N)
    m = np.exp(-c)
    G = np.exp(-np.maximum.outer(c, c)) * (2 + np.abs(np.subtract.outer(c, c)))
    r = np.array([R_gc(ck, a, b) for ck in c])
    th0 = np.zeros(N); th0[0] = 1.0
    res = minimize(lambda t: r @ t, th0, jac=lambda t: r, method='SLSQP', bounds=[(0, None)] * N,
                   constraints=[{'type': 'eq', 'fun': lambda t: m @ t - 1, 'jac': lambda t: m},
                                {'type': 'ineq', 'fun': lambda t: m2 - t @ G @ t, 'jac': lambda t: -2 * G @ t}],
                   options={'maxiter': 3000, 'ftol': 1e-14})
    th = res.x
    sop = [(round(c[i], 3), round(th[i], 4)) for i in range(N) if th[i] > 1e-5 * th.max()]
    return res.fun, sop, th @ G @ th

if __name__ == '__main__':
    for (a, b) in [(0.5, 0.9), (0.8, 0.95)]:
        print(f"== RVaR({a},{b}); kappa={kappa(a,b):.5f}; y_a={yq(a):.4f}, y_b={yq(b):.4f}; 2/(1-b)={2/(1-b):.2f}", flush=True)
        for m2 in [2.2, 3.0, 5.0, 10.0]:
            v, sop, s2 = resolver_inf(a, b, m2)
            print(f"   m2={m2:5.2f}: inf~{v:.5f}  E g^2={s2:.4f}  nodos={sop}", flush=True)
