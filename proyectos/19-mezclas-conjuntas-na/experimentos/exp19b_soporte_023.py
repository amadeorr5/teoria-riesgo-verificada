"""exp19b: como exp19 pero con soporte {0,2,3}, c = 6: vectores = permutaciones de (3,3,0,0) y (2,2,2,0).
Toda JM con marginales iguales: con prob. 1−w, (2,2,2,0) con el 0 en lugar uniforme; con prob. w,
(3,3,0,0) con los 3 en un bloque de una partición elegida con probabilidades ∝ (x, y, z)."""
import numpy as np
from na import ChequeoNA
ch = ChequeoNA(4, (0, 2, 3)); pts = ch.grid; N = len(pts)
def ley(w, x, y, z):
    p = np.zeros(N); s = x + y + z
    for i in range(4):
        v = [2, 2, 2, 2]; v[i] = 0; p[pts.index(tuple(v))] += (1 - w) / 4
    for (A, B), q in zip([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))], (x, y, z)):
        for blk in (A, B):
            v = [0, 0, 0, 0]
            for i in blk: v[i] = 3
            p[pts.index(tuple(v))] += w * q / s / 2
    return p
G = 60
for w in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]:
    ex = ch.max_cov(ley(w, 1, 1, 1)); best = (np.inf, None)
    for i in range(G + 1):
        for j in range(G + 1 - i):
            kk = G - i - j; v = ch.max_cov(ley(w, i, j, kk))
            if v < best[0]: best = (v, (i, j, kk))
    print(f"w={w:.2f} F(0,2,3)=({w/2 + (1-w)/4:.3f},{3*(1-w)/4:.3f},{w/2:.3f}): intercambiable {ex:.4e}; mín sobre (x,y,z) {best[0]:.4e} en {best[1]}", flush=True)
