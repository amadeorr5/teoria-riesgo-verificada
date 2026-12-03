"""exp19: marginales F con soporte {0,1,3}, n = 4, c = 6 (media 3/2). Los únicos vectores posibles son
las permutaciones de (3,3,0,0) y de (3,1,1,1).
[D, a mano] Toda JM con marginales iguales F es: con prob. 1−w, (3,1,1,1) con el 3 en lugar uniforme
(las cuatro b_i son iguales a F(1)/3); con prob. w, (3,3,0,0) con los 3 en un bloque de la partición
{12|34}, {13|24} o {14|23}, elegida con probabilidades (x, y, z)·(1/(x+y+z)) y el bloque al azar
(un peso en las aristas de K4 con todos los grados iguales tiene pesos iguales en aristas opuestas).
F(0) = w/2, F(3) = w/2 + (1−w)/4, F(1) = 3(1−w)/4. La intercambiable es x = y = z.
Se calcula, para cada w, el mínimo de la peor covarianza sobre (x,y,z) (grilla fina) y el valor en el punto
intercambiable (coma flotante; criterio NA completo en la grilla {0,1,3}^4)."""
import numpy as np
from na import ChequeoNA
ch = ChequeoNA(4, (0, 1, 3))
class _L: pass
L = _L(); L.pts = ch.grid; L.N = len(ch.grid)
def ley(w, x, y, z):
    p = np.zeros(L.N); s = x + y + z
    for i in range(4):
        v = [1, 1, 1, 1]; v[i] = 3; p[L.pts.index(tuple(v))] += (1 - w) / 4
    for (A, B), q in zip([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))], (x, y, z)):
        for blk in (A, B):
            v = [0, 0, 0, 0]
            for i in blk: v[i] = 3
            p[L.pts.index(tuple(v))] += w * q / s / 2
    return p
def peor(p): return ch.max_cov(p)
G = 60
for w in [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]:
    ex = peor(ley(w, 1, 1, 1))
    best = (np.inf, None)
    for i in range(G + 1):
        for j in range(G + 1 - i):
            kk = G - i - j; v = peor(ley(w, i, j, kk)) if (i + j + kk) else np.inf
            if v < best[0]: best = (v, (i, j, kk))
    print(f"w={w:.2f} F=({w/2:.3f},{3*(1-w)/4:.3f},{w/2+(1-w)/4:.3f}): intercambiable {ex:.4e}; mín sobre (x,y,z) {best[0]:.4e} en {best[1]}", flush=True)
