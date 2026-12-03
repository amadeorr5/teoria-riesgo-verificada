"""exp10: colas de v_a (V = 1 + t x V(x^2) V(x)). Predicción: v_a ~ a^{-1-s}, cola tau(A) = sum_{a>=A} v_a ~ A^{-s},
s = log2(q/p). Cota probada (PRUEBA §5): tau(A) <= C' A^{-s}, C' = C/(1-1/e),
C = 2^s [ (p/q) / (q (2p/q - 1)) + p/q ]  (para p > 1/3)."""
import numpy as np
from math import log2, e

def vcoef(t, n):
    # O(n^2/2) con numpy
    v = np.zeros(n); v[0] = 1.0
    for a in range(1, n):
        m = a - 1
        i = np.arange(0, m // 2 + 1)
        v[a] = t * np.dot(v[i], v[m - 2 * i])
    return v

for p in [0.4, 0.45, 0.49]:
    q = 1 - p; t = p * q; s = log2(q / p)
    n = 40000
    v = vcoef(t, n)
    V1 = 1 / q
    tau = V1 - np.cumsum(v)  # tau[A] = sum_{a > A}
    C = 2 ** s * ((p / q) / (q * (2 * p / q - 1)) + p / q); Cp = C / (1 - 1 / e)
    A = np.array([100, 1000, 10000, 39000])
    print(f"p={p} s={s:.4f}: tau(A)*A^s = {np.round(tau[A] * A ** s, 4)}  cota C'={Cp:.3f}; "
          f"v_a a^(1+s) (promedio de pares/impares cerca de A) = {np.round([(v[a] + v[a + 1]) / 2 * a ** (1 + s) for a in A], 4)}")
