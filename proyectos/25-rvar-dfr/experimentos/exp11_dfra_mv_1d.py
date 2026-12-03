# exp11 (2026-12-03): DFRA, media 1, E X^2 <= m2: reduccion 1-D conjetural sobre g = (1-u) y + u k_c/E k_c.
#  Q(c,u) = 2(1-u)^2 + 2u(1-u) A(c) + u^2 B(c),  A = (c^2+2c+2)/(1+c),  B = (c^2+2c+2) e^c/(1+c)^2
#  RVaR = (1-u) kappa + u s(c),  s(c) = e^c S(c)/(1+c).
import numpy as np
def yq(u): return -np.log1p(-u)
def kappa(a, b): return ((1 - a) * (1 + yq(a)) - (1 - b) * (1 + yq(b))) / (b - a)
def s(c, a, b):
    ya, yb = yq(a), yq(b); lo = max(c, ya)
    if lo >= yb: return 0.0
    return np.exp(c) / (1 + c) * ((1 + lo) * np.exp(-lo) - (1 - b) * (1 + yb)) / (b - a)
def umax(c, m2):
    A = (c * c + 2 * c + 2) / (1 + c); B = (c * c + 2 * c + 2) * np.exp(c) / (1 + c) ** 2
    # Q(u) = 2 - 4u + 2u^2 + 2A(u - u^2) + B u^2 = 2 + u(2A - 4) + u^2 (2 - 2A + B)
    p2, p1 = 2 - 2 * A + B, 2 * A - 4
    if p2 < 1e-14: return 1.0 if p1 <= 0 else min(1.0, (m2 - 2) / p1)
    u = (-p1 + np.sqrt(p1 * p1 + 4 * p2 * (m2 - 2))) / (2 * p2)
    return min(1.0, u)
def extremos(a, b, m2, n=40001):
    k = kappa(a, b); ya, yb = yq(a), yq(b)
    cs = np.linspace(0, yb + 2, n)
    vals = np.array([(1 - umax(c, m2)) * k + umax(c, m2) * s(c, a, b) for c in cs])
    # sup: tambien u = 0 (Exp(1)); inf: u en [0, umax]: objetivo lineal en u -> u = umax si s < kappa
    vs = np.maximum(vals, k); i = int(np.argmax(vs))
    wl = np.array([k + umax(c, m2) * min(s(c, a, b) - k, 0) for c in cs]); j = int(np.argmin(wl))
    return vs[i], cs[i], wl[j], cs[j]
if __name__ == '__main__':
    ref = {(0.5, 0.9): {2.5: (1.46368, 1.12711), 4.0: (1.52197, 0.80870), 8.0: (1.52197, 0.28311)},
           (0.9, 0.99): {2.5: (3.83084, 2.91711), 4.0: (5.35617, 2.71208)}}
    for (a, b), d in ref.items():
        print(f"== RVaR({a},{b}): y_a={yq(a):.4f}, y_b={yq(b):.4f}")
        for m2, (vs, vi) in d.items():
            V, cV, W, cW = extremos(a, b, m2)
            print(f"   m2={m2}: sup 1-D={V:.5f} (c={cV:.4f})  SLSQP={vs:.5f}  dif={V-vs:+.1e} | inf 1-D={W:.5f} (c={cW:.4f})  SLSQP={vi:.5f}  dif={W-vi:+.1e}")
