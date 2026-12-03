"""exp02: barrido del signo de d f_i^*/d lambda_k (i, k = 1, 2) con la tasa CORRECTA
   g_i = (th_j - k_i th_i)/D^2 * [ -th_i th_j + (1/2) delta_i (th_j - k_i th_i) ],  k_1 = lambda_2, k_2 = lambda_1,
y tambien con la formula (4.1) del paper (que tiene -delta0 th_i th_j en el corchete).
f_i^* = sigma^2 delta_i delta0^2 g_i (T-t): el signo de la derivada es el de dg_i.
Equilibrio: th1 = phi_1(th2) con k=lambda_2 y th2 = phi_2(th1) con k=lambda_1 (paper, (3.5))."""
import numpy as np
from scipy.optimize import brentq
def phi(x, d0, di, k):
    return ((d0 + 2*di)*x**2 + (1 + k)*d0*di*x) / (2*x**2 + ((1 + 2*k)*d0 + 2*k*di)*x + k*(1 + k)*d0*di)
def eq(d0, d1, d2, l1, l2):
    # th1 = phi1(phi2(th1)); buscar raiz positiva de h(t) = phi1(phi2(t)) - t
    h = lambda t: phi(phi(t, d0, d2, l1), d0, d1, l2) - t
    # para t chico h(t) ~ (1/(l1 l2) - 1) t > 0; para t grande h < 0
    hi = 1.0
    while h(hi) > 0: hi *= 2
    lo = hi
    while h(lo) <= 0: lo /= 2
    t1 = brentq(h, lo, hi, xtol=1e-15, rtol=1e-15)
    return t1, phi(t1, d0, d2, l1)
def g(ti, tj, di, k, d0, paper=False):
    D = d0*ti + d0*tj + 2*ti*tj
    a = (d0 if paper else 1.0)
    return (tj - k*ti)/D**2 * (-a*ti*tj + 0.5*di*(tj - k*ti))
def fs(d0, d1, d2, l1, l2, paper=False):
    t1, t2 = eq(d0, d1, d2, l1, l2)
    f1 = d1*d0**2*g(t1, t2, d1, l2, d0, paper); f2 = d2*d0**2*g(t2, t1, d2, l1, d0, paper)
    if paper: f1, f2 = d1*d0*g(t1, t2, d1, l2, d0, True), d2*d0*g(t2, t1, d2, l1, d0, True)
    return np.array([f1, f2])
rng = np.random.default_rng(0)
viol = {(i, kk): [] for i in (1, 2) for kk in (1, 2)}
violp = {(i, kk): 0 for i in (1, 2) for kk in (1, 2)}
M = 20000
for _ in range(M):
    d0, d1, d2 = np.exp(rng.uniform(np.log(0.05), np.log(50), 3))
    l1 = rng.uniform(0.01, 3); l2 = rng.uniform(0.01, min(3, 0.99/l1))
    h = 1e-6
    for kk in (1, 2):
        lp = (l1 + h, l2) if kk == 1 else (l1, l2 + h)
        lm = (l1 - h, l2) if kk == 1 else (l1, l2 - h)
        if lp[0]*lp[1] >= 1: continue
        der = (fs(d0, d1, d2, *lp) - fs(d0, d1, d2, *lm))/(2*h)
        derp = (fs(d0, d1, d2, *lp, paper=True) - fs(d0, d1, d2, *lm, paper=True))/(2*h)
        for i in (1, 2):
            if der[i-1] < 0: viol[(i, kk)].append((d0, d1, d2, l1, l2, der[i-1]))
            if derp[i-1] < 0: violp[(i, kk)] += 1
print('casos al azar:', M, ' (delta en [0.05, 50] log-uniforme, lambda en (0,3) con l1 l2 < 0.99)')
for key in viol:
    v = viol[key]
    print('d f_%d*/d lambda_%d < 0 (formula correcta): %d casos;  con (4.1) del paper: %d' % (key[0], key[1], len(v), violp[key]))
    for row in sorted(v, key=lambda r: r[-1])[:3]:
        print('    ejemplo: d0=%.4g d1=%.4g d2=%.4g l1=%.4g l2=%.4g  derivada=%.3g' % row)
print('default (5,4,6,0.3,0.7): f* correcta =', fs(5, 4, 6, 0.3, 0.7), ' (4.1) =', fs(5, 4, 6, 0.3, 0.7, True))
