# exp03 (2026-12-03): reduccion 1-D del peor caso de RVaR bajo DFR con media 1 y E X^2 <= m2 (Teorema 2).
# Familia X = (1-u) Y + u e^c (Y-c)_+, c in [0, y_a], u in [0,1].
#   objetivo = kappa + u (e^c (kappa - c) - kappa)
#   E X^2    = 2(1-u)^2 + 2u(1-u)(c+2) + 2u^2 e^c   (creciente en u)
# sup = max_c [kappa + u*(c) D(c)^+], u*(c) = min(1, raiz de E X^2 = m2).
import os, sys
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exp01_media_dfr import yq, kappa, formula

def ustar(c, m2):
    a = np.exp(c) - c - 1.0
    if a < 1e-14:
        return 1.0 if c == 0 else min(1.0, (m2 - 2) / (2 * c))
    u = (-c + np.sqrt(c * c + 2 * a * (m2 - 2))) / (2 * a)
    return min(1.0, u)

def valor(c, a_, b_, m2):
    k = kappa(a_, b_)
    D = np.exp(c) * (k - c) - k
    return k + ustar(c, m2) * max(D, 0.0)

def sup_mv(a_, b_, m2, n=20001):
    ya = yq(a_)
    cs = np.linspace(0, ya, n)
    vals = [valor(c, a_, b_, m2) for c in cs]
    i = int(np.argmax(vals))
    lo, hi = cs[max(i - 1, 0)], cs[min(i + 1, n - 1)]
    r = minimize_scalar(lambda c: -valor(c, a_, b_, m2), bounds=(lo, hi), method='bounded',
                        options={'xatol': 1e-12})
    return -r.fun, r.x, ustar(r.x, m2)

if __name__ == '__main__':
    slsqp = {(0.5, 0.9): [1.29079, 1.33419, 1.33742, 1.33742, 1.33742],
             (0.9, 0.99): [3.04674, 3.59815, 4.03592, 5.33346, 7.18597],
             (0.8, 0.95): [2.14734, 2.40521, 2.61276, 3.07709, 3.14979]}
    for (a_, b_), vs in slsqp.items():
        print(f"== RVaR({a_},{b_}); kappa={kappa(a_,b_):.5f}; solo media {formula(a_,b_)[0]:.5f}")
        for m2, v in zip([2.0, 2.5, 3.0, 5.0, 10.0], vs):
            s, c, u = sup_mv(a_, b_, m2)
            th0, th1 = 1 - u, u * np.exp(c)
            print(f"   m2={m2:5.2f}: 1-D={s:.5f}  SLSQP={v:.5f}  dif={s - v:+.1e}  c*={c:.4f} u*={u:.4f} (theta0={th0:.4f}, theta1={th1:.4f})")
