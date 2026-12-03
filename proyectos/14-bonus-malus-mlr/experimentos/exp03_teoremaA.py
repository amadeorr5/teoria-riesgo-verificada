"""Proyecto 14, exp03: control del Teorema A (un solo siniestro efectivo, regla T(j) monótona
arbitraria). Estacionaria por álgebra lineal en mpmath (60 dígitos; en doble precisión las clases
altas tienen probabilidades ~1e-20 y el ruido da falsos positivos), con a = P(N=0) = e^{-lam}.
Se mide el mínimo de las diferencias relativas del cociente pi_{l2}/pi_{l1}."""
import numpy as np, mpmath as mp
mp.mp.dps = 60
rng = np.random.default_rng(3)
def estacionaria(T, K, a):
    A = mp.zeros(K+2, K+1)
    for j in range(K+1):
        A[max(j-1, 0), j] += a; A[T[j], j] += 1-a
    for i in range(K+1): A[i, i] -= 1; A[K+1, i] = 1
    b = mp.zeros(K+2, 1); b[K+1] = 1
    x = mp.lu_solve(A.T*A, A.T*b)
    return [x[i] for i in range(K+1)]
peor = mp.mpf(1)
for _ in range(1500):
    K = int(rng.integers(2, 13))
    T = np.sort([int(rng.integers(min(j+1, K), K+1)) for j in range(K+1)])
    T = np.maximum(T, np.minimum(np.arange(K+1)+1, K))   # T(j) > j: cadena irreducible
    l1 = mp.mpf(float(np.exp(rng.uniform(-3, 1)))); l2 = l1*mp.mpf(float(rng.uniform(1.05, 3)))
    p1, p2 = estacionaria(list(T), K, mp.e**(-l1)), estacionaria(list(T), K, mp.e**(-l2))
    x = [p2[j]/p1[j] for j in range(K+1)]
    peor = min(peor, min((x[j+1]-x[j])/x[j] for j in range(K)))
print(f"1500 casos (K <= 12, 60 dígitos): mínimo de la variación relativa del cociente = {mp.nstr(peor, 6)}")
