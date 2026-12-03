"""Exp02 (R5): busqueda local de escaleras con r >= 2 umbrales en la grilla 1/m
(m grande, fuera de las grillas 1/8, 1/12, 1/16 del paper) que minimicen
margen / D, con D = 1 - eta_1 (escala natural: Thm. gaps da margen >= c D)."""
import sys, numpy as np
from exp01_escaleras import armar, valor
m = int(sys.argv[1]); fac = int(sys.argv[2]); semilla = int(sys.argv[3])
M = m * fac; LP = armar(M); rng = np.random.default_rng(semilla)
def obj(S):
    eta = [k / m for k in sorted(S)]
    v, _ = valor(eta, M, LP)
    B = 2 * sum(1 - e for e in eta)
    return (B - v), (B - v) / (1 - eta[0])
mejor_global = (9, None)
for intento in range(int(sys.argv[4])):
    r = int(rng.integers(2, 9))
    S = set(rng.choice(np.arange(1, m), size=r, replace=False).tolist())
    f = obj(S)
    for paso in range(60):
        T = set(S); k = int(rng.choice(list(T)))
        mov = rng.integers(0, 3)
        if mov == 0 and len(T) > 2: T.discard(k)
        elif mov == 1: T.add(int(rng.integers(1, m)))
        else:
            T.discard(k); T.add(int(np.clip(k + rng.integers(-3, 4), 1, m - 1)))
        if len(T) < 2: continue
        g = obj(T)
        if g[1] <= f[1]: S, f = T, g
    if f[1] < mejor_global[0]: mejor_global = (f[1], sorted(S), f[0])
    print(f"intento {intento}: margen/D {f[1]:.5f} margen {f[0]:.6f} umbrales {sorted(S)}/{m}", flush=True)
print("MEJOR", mejor_global)
