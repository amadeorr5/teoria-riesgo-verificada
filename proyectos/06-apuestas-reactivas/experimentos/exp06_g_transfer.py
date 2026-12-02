"""exp06: g(t) = lim N(2^k) a t fija, con la cadena de acarreos del paper (estados (f, e): acarreo actual f,
anterior e, f <= 2e), truncando acarreos <= F. Iteración de punto fijo desde D = 0 (cotas inferiores crecientes).
D(f,e) = t^f sum_{f'=0}^{2f} C(2e+f-f', 2f-f') D(f',f),  D(0,.) = 1,  g = t + t^2 sum_{f<=2} D(f,1)."""
import sys
import numpy as np
from math import lgamma, log, exp

def lC(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)

def g_transfer(t, F, tol=1e-12, maxit=200000, band=None):
    # X[f] = vector D(f', f) para f' = 0..2f (columna "e = f")
    # Para calcular D(f, e) hace falta para e en [ceil(f/2), F]; sólo se usa D(f, e) con e = f'' cuando f es el f' de f''.
    # Así que guardamos Y[e] = vector (D(f, e))_{f=0..2e}.
    Mats = {}
    for f in range(1, 2 * F + 1):
        es = np.arange((f + 1) // 2, F + 1)
        fps = np.arange(0, min(2 * f, 2 * F) + 1)
        if band is not None:
            pass
        L = np.array([[lC(2 * e + f - fp, 2 * f - fp) + f * log(t) for fp in fps] for e in es])
        Mats[f] = (es, fps, np.exp(L))
    Y = {e: np.zeros(2 * e + 1) for e in range(0, F + 1)}
    for e in Y: Y[e][0] = 1.0
    gold = 0
    for it in range(maxit):
        newY = {e: np.zeros(2 * e + 1) for e in range(0, F + 1)}
        for e in newY: newY[e][0] = 1.0
        for f in range(1, 2 * F + 1):
            es, fps, M = Mats[f]
            if f <= F:
                vec = Y[f][: len(fps)]
            else:
                continue  # acarreo f > F: se trunca (cota inferior)
            vals = M @ vec
            for k, e in enumerate(es):
                newY[e][f] = vals[k]
        Y = newY
        g = t + t * t * Y[1][:3].sum()
        if abs(g - gold) < tol:
            break
        gold = g
    return g, it

if __name__ == "__main__":
    F = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    for p in [0.4, 0.45, 0.48, 0.49, 0.495, 0.498, 0.5]:
        t = p * (1 - p)
        g, it = g_transfer(t, F, maxit=4000)
        print(f"p={p}, t={t:.6f}: g >= {g:.6f}  (F={F}, iter={it})", flush=True)
