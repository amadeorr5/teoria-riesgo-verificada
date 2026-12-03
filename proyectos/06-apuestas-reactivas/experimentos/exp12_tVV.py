"""exp12: ¿t (v*v)_a <= v_a para todo a?  (coeficiente a coeficiente, t fijo). Si vale, M <= N y por lo tanto
N(2y+1) <= N(2y) (Conjetura B con j = 0). Cálculo directo (sumas positivas, sin FFT)."""
import numpy as np
from exp05_supersolucion import vcoef

n = 2 ** 14
for t in [0.05, 0.1, 0.2, 0.24, 0.249, 0.25]:
    v = vcoef(t, n)
    w = t * np.convolve(v, v)[:n]
    r = w / v
    print(f"t={t}: max_a t(v*v)_a/v_a = {r.max():.6f} en a={int(r.argmax())}; en a cerca de n: {r[-4:].round(4)}")
