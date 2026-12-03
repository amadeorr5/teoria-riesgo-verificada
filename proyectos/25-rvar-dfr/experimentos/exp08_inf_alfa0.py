# exp08 (2026-12-03): Teorema 3(c) para todo alpha >= 0 -- chequeo de la prueba nueva.
#  F(t) := (beta-alpha) Gamma / e^c, t = y_b - c:  F = rho*kappa - 1 + (1-t)e^{-t} + (1-beta) t (2 + y_b - t)  (sympy)
#  alpha = 0:  F = (1-t)(1-beta)(e^c - 1 - c)  =>  c1 = (y_b - 1)_+.
#  Se compara la formula por regimenes con la reduccion 1-D (exp06.inf_1d) en alpha = 0 y alpha > 0.
import os, sys
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exp01_media_dfr import yq, kappa
from exp06_inf_y_tvar import inf_1d, r_fun, rp_fun, ubar, Q

def formula_inf(a, b, m2):
    ya, yb, k = yq(a), yq(b), kappa(a, b)
    if m2 >= 2 / (1 - b): return 0.0, 'cero'
    rho = b - a
    F = lambda t: rho * k - 1 + (1 - t) * np.exp(-t) + (1 - b) * t * (2 + yb - t)
    T = min(1.0, yb - ya)
    if a == 0:
        c1 = max(yb - 1, 0.0)
    else:
        ts = np.linspace(1e-12, T, 200001); Fs = F(ts)
        j = np.argmax(Fs <= 0); t1 = brentq(F, ts[j - 1], ts[j]); c1 = yb - t1
    if m2 >= 2 * np.exp(c1):
        c = np.log(m2 / 2); return r_fun(c, a, b), f'u=1 c={c:.4f} (c1={c1:.4f})'
    Dm = lambda c: k - r_fun(c, a, b); Dpm = lambda c: -rp_fun(c, a, b)
    Nm = lambda c: c * Dpm(c) - Dm(c)
    cs = np.linspace(c1 + 1e-9, yb - 1e-9, 20001); Ns = np.array([Nm(c) for c in cs])
    j = np.argmax(Ns <= 0); c0 = brentq(Nm, cs[j - 1], cs[j])
    ub = lambda c: ubar(c, Dm(c), Dpm(c))
    c = brentq(lambda c: Q(c, ub(c)) - m2, c1 + 1e-9, c0 - 1e-9)
    return k - ub(c) * Dm(c), f'mixto c={c:.4f} u={ub(c):.4f} (c1={c1:.4f})'

if __name__ == '__main__':
    peor = 0.0
    for a, b in [(0.0, 0.5), (0.0, 0.9), (0.0, 0.99), (0.0, 0.6), (0.3, 0.6), (0.5, 0.9), (0.9, 0.99), (0.6, 0.65), (0.98, 0.999)]:
        print(f"== RVaR({a},{b}); y_b-1={yq(b)-1:.4f}; 2/(1-b)={2/(1-b):.2f}")
        for m2 in [2.05, 2.5, 4.0, 8.0, 30.0, 150.0, 1000.0]:
            f, reg = formula_inf(a, b, m2)
            v = inf_1d(a, b, m2)[0]
            peor = max(peor, abs(f - v))
            print(f"   m2={m2:7.2f}: formula={f:.6f} [{reg}]  1-D={v:.6f}  dif={f - v:+.1e}")
    print(f"max |formula - 1-D| = {peor:.1e}")
