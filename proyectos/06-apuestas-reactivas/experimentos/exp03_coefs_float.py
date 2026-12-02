"""exp03: coeficientes c_n de g(t) = sum c_n t^n en punto flotante (todos los términos son positivos,
así que el error es relativo ~1e-13), escalados por 4^{-n}.
Recursión (carry f actual, e anterior): D(f,e) = t^f sum_{f'=0}^{2f} C(2e+f-f', 2f-f') D(f',f), D(0,.) = 1,
g = t + t^2 sum_{f=0}^{2} D(f,1). Grado = 1 + suma de acarreos."""
import sys
import numpy as np
from math import lgamma, exp

M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
E = M + 1

def lC(n, k):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)

# Dn[n] : array [f, e] (f <= 2e), escalado 4^{-n}
D = np.zeros((M + 1, 2 * E + 2, E + 1))
D[0, 0, :] = 1.0
# matrices C_f[e, f'] * 4^{-f}
Cm = {}
for f in range(1, M + 1):
    mat = np.zeros((E + 1, 2 * f + 1))
    for e in range((f + 1) // 2, E + 1):
        for fp in range(0, 2 * f + 1):
            mat[e, fp] = exp(lC(2 * e + f - fp, 2 * f - fp) - f * np.log(4))
    Cm[f] = mat
for n in range(1, M + 1):
    for f in range(1, n + 1):
        vec = D[n - f, : 2 * f + 1, f]
        if not vec.any():
            continue
        D[n, f, :] = Cm[f] @ vec
# g: c_n 4^{-n} = 4^{-2} * sum_f D_{n-2}(f,1)  (n>=2), c_1 = 1
c = np.zeros(M + 3)
c[1] = 0.25
for n in range(0, M + 1):
    c[n + 2] = D[n, :3, 1].sum() / 16
np.save("exp03_c_escalados.npy", c)
for n in [10, 20, 40, 80, 120, 160, 200, 240, 300, 400]:
    if n < len(c):
        print(n, "c_n 4^-n =", c[n], " * n^1.5 =", c[n] * n ** 1.5, " suma parcial =", c[: n + 1].sum())
