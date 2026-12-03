# exp10 (2026-12-03): DFRA con media 1 y E X^2 <= m2 (exploratorio, SLSQP sobre rayos k_c(y) = y 1{y > c}).
#  E k_c = (1+c) e^{-c};  E k_c k_d = (m^2 + 2m + 2) e^{-m}, m = max(c,d);  RVaR(k_c) = S(c).
import numpy as np
from scipy.optimize import minimize
def yq(u): return -np.log1p(-u)
def kappa(a, b): return ((1 - a) * (1 + yq(a)) - (1 - b) * (1 + yq(b))) / (b - a)
def S(c, a, b):
    ya, yb = yq(a), yq(b)
    lo = max(c, ya)
    if lo >= yb: return 0.0
    return ((1 + lo) * np.exp(-lo) - (1 - b) * (1 + yb)) / (b - a)

def resolver(a, b, m2, sentido, C=10.0, N=201):
    c = np.linspace(0, C, N)
    m = (1 + c) * np.exp(-c)
    M = np.maximum.outer(c, c); G = (M**2 + 2 * M + 2) * np.exp(-M)
    s = np.array([S(ck, a, b) for ck in c]) * (1 if sentido == 'sup' else -1)
    best = None
    for k0 in [0, int(np.argmin(abs(c - yq(a))))]:
        th = np.zeros(N); th[k0] = 1 / m[k0]
        if th @ G @ th > m2: th = np.zeros(N); th[0] = 1.0
        res = minimize(lambda t: -(s @ t), th, jac=lambda t: -s, method='SLSQP', bounds=[(0, None)] * N,
                       constraints=[{'type': 'eq', 'fun': lambda t: m @ t - 1, 'jac': lambda t: m},
                                    {'type': 'ineq', 'fun': lambda t: m2 - t @ G @ t, 'jac': lambda t: -2 * G @ t}],
                       options={'maxiter': 2000, 'ftol': 1e-13})
        if best is None or res.fun < best.fun: best = res
    th = best.x
    sop = [(round(float(c[i]), 2), round(float(th[i] * m[i]), 4)) for i in range(N) if th[i] * m[i] > 1e-4]
    return -best.fun * (1 if sentido == 'sup' else -1), sop, th @ G @ th

if __name__ == '__main__':
    for a, b in [(0.5, 0.9), (0.9, 0.99)]:
        ya = yq(a); k = kappa(a, b)
        print(f"== RVaR({a},{b}): y_a={ya:.3f}, y_b={yq(b):.3f}, kappa={k:.4f}; solo media sup={k/((1-a)*(1+ya)):.4f}; "
              f"E X^2 del extremo = {(ya**2+2*ya+2)*np.exp(-ya)/((1+ya)*np.exp(-ya))**2:.3f}", flush=True)
        for m2 in [2.5, 4.0, 8.0]:
            for sen in ['sup', 'inf']:
                v, sop, q = resolver(a, b, m2, sen)
                print(f"   m2={m2:4.1f} {sen}: {v:.5f}  E X^2={q:.3f}  soporte (c, peso pi)={sop}", flush=True)
