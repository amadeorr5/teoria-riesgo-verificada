"""exp16: ¿v_{a+2} <= v_a para todo a (monotonía en cada clase de paridad)? Si vale, el Lema 7 da la cota
puntual v_a <= C'' a^{-1-s}. Coeficientes por recursión directa (sumas positivas)."""
import numpy as np
from exp05_supersolucion import vcoef

n = 2 ** 15
for p in [0.3, 0.4, 0.45, 0.49, 0.499, 0.5]:
    t = p * (1 - p)
    v = vcoef(t, n)
    d = v[2:] - v[:-2]
    malos = np.nonzero(d > 0)[0]
    r = (v[2:] / v[:-2])
    print(f"p={p}: a con v_(a+2) > v_a: {malos[:12].tolist()} (total {len(malos)}); max v_(a+2)/v_a para a>=10: {r[10:].max():.6f}")
