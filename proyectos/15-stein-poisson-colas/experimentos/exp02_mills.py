"""exp02: margen de (⋆) r > λ x s/(λ^2 + c s), con r = P(Y>=x+1)/P(Y=x), s = P(Y<=x)/P(Y=x), c = x(x+1)-λ^2,
x = k-1 >= λ.  Se reporta min r/cota sobre la región, y la región crítica en escala z = (x-λ)/sqrt(λ)."""
import numpy as np
from mpmath import mp, mpf, gammainc, exp, log, loggamma
mp.dps = 30

def rs(l, x):
    l = mpf(l)
    pm = exp(-l + x * log(l) - loggamma(x + 1))
    a = gammainc(x + 1, l, mp.inf, regularized=True)
    b = gammainc(x + 1, 0, l, regularized=True)
    return b / pm, a / pm

peor = []
for l in [0.05, 0.3, 0.7, 1, 1.5, 2, 3, 5, 8, 13, 20, 50, 100, 300, 1000, 3000]:
    best = (mp.inf, None)
    x0 = int(np.ceil(l)) if l >= 1 else 1
    for x in range(max(x0, 1), int(l + 12 * np.sqrt(l) + 15)):
        if x < l: continue
        r, s = rs(l, x)
        c = x * (x + 1) - mpf(l) ** 2
        cota = l * x * s / (mpf(l) ** 2 + c * s)
        q = r / cota
        if q < best[0]: best = (q, x, r - cota)
    z = (best[1] - l) / np.sqrt(l)
    print(f"λ={l}: min r/cota = {float(best[0]):.5f} en x={best[1]}  (z={z:.2f}); ahí r - cota = {float(best[2]):.4f}", flush=True)
