"""exp07: F(a) > 0 al azar para c = 7 y 8 (forma reducida de exp01, en logaritmos con exp02.logLR).
Se mide log(L/R); la conjetura dice > 0. Escalas variadas de log w y de a/r, incluyendo casos cerca de a*."""
import sys
import numpy as np
from exp02_busqueda import logLR

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400
peor = (np.inf, None); neg = 0
for t in range(N):
    c = int(rng.choice([7, 8])); b = int(rng.integers(1, c)); m = int(rng.integers(b, c))
    if m == b and b == 1: continue
    x = np.sort(rng.exponential(rng.choice([0.05, 0.5, 2, 8]), c))[::-1]
    top = np.sort(1 + rng.exponential(rng.choice([0.01, 0.5, 3]), b - 1))[::-1]
    low = np.sort(rng.uniform(0, 1, m - b) ** rng.choice([0.2, 1, 5]))[::-1]
    al = np.concatenate([top, [1.0], np.maximum(low, 1e-6)])
    if m == b and np.all(al == 1): continue
    v = logLR(x, al, b, c, m)
    neg += v <= 0
    if v < peor[0]: peor = (v, (c, b, c - m, np.round(x, 3).tolist(), np.round(al, 4).tolist()))
print(f"{N} casos (c = 7, 8): log(L/R) <= 0 en {neg}; mínimo {peor[0]:.3e} en {peor[1]}")
