"""R4 (iii), n = 3: cota superior continua (dual afín) de la masa atómica en c:
P(X1+X2+X3 = c) ≤ Σ_i E[(a_i + t X_i)^+ 1{X_i ≤ c}] con Σ a_i + t c = 1.
Se minimiza en (a_1, a_2, t) para la izquierda (escalas 3λ_i) y la derecha (F,F,F)."""
import numpy as np
from scipy.optimize import minimize

def make_step(alpha, s):
    beta = (1 - alpha * s) / (1 - s)
    return [(0.0, s, alpha), (s, 1.0, beta)]

def Ephi(pieces, scale, a, t, c, N=4000):
    tot = 0.0
    for lo, hi, d in pieces:
        lo2, hi2 = lo * scale, min(hi * scale, c)
        if hi2 <= lo2: continue
        x = np.linspace(lo2, hi2, N + 1); xm = (x[1:] + x[:-1]) / 2
        tot += np.sum(np.maximum(a + t * xm, 0)) * (hi2 - lo2) / N * d / scale
    return tot

def dual(pieces, scales, c):
    def obj(z):
        a1, a2, t = z; a3 = 1 - t * c - a1 - a2
        return sum(Ephi(pieces, s, a, t, c) for s, a in zip(scales, (a1, a2, a3)))
    best = 9
    for t0 in np.linspace(-4, 6, 11):
        r = minimize(obj, [(1 - t0 * c) / 3] * 2 + [t0], method='Nelder-Mead', options={'xatol': 1e-7, 'fatol': 1e-9, 'maxiter': 4000})
        best = min(best, r.fun)
    return best

if __name__ == '__main__':
    P = make_step(3, 0.25)
    for lam in [(0.25, 0.25, 0.5), (1/6, 1/3, 1/2)]:
        sc = [3 * l for l in lam]
        for c in [0.4, 0.5, 0.55, 0.6, 0.7, 0.75, 0.8, 0.9, 1.0]:
            L = dual(P, sc, c); R = dual(P, [1, 1, 1], c)
            print(lam, 'c=%.2f  dualIzq=%.4f  dualDer=%.4f  dif=%.4f' % (c, L, R, L - R), flush=True)
