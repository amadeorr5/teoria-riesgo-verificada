"""Proyecto 14, exp02: (i) contraejemplo mínimo para reglas no uniformes con varios siniestros;
(ii) búsqueda de violaciones de la MLR con reglas uniformes (+h por siniestro, Poisson), K grande.
Recursión de cortes: w_{j+1} = sum_{i<=j} w_i P(T(i,N) > j)/P(N=0)."""
import numpy as np
from math import factorial, exp
rng = np.random.default_rng(7)

def tail_ratio(lam, m):   # e^lam P(N >= m) = sum_{k>=m} lam^k/k!, sumado directo (sin cancelación)
    t = lam**m/factorial(m); s = 0.0; k = m
    while t > 1e-300 and (s == 0 or t > s*1e-18):
        s += t; k += 1; t *= lam/k
    return s

def w_vec(M, K, lam):     # M[i][j] = min{n>=1 : T(i,n) > j} (None si nunca)
    w = [1.0]
    for j in range(K):
        w.append(sum(w[i]*tail_ratio(lam, M[i][j]) for i in range(j+1) if M[i][j] is not None))
    return np.array(w)

def viol(M, K, l1, l2):
    w1, w2 = w_vec(M, K, l1), w_vec(M, K, l2)
    x = w2/w1
    return np.min(np.diff(x)/x[:-1])

def M_from_T(T, K, nmax):
    return [[next((n for n in range(1, nmax+1) if T[i][n] > j), None) for j in range(K)] for i in range(K+1)]

# (i) reglas generales con columnas n=1,2,3(=>=3)
best = {}
for trial in range(60000):
    K = int(rng.integers(2, 7))
    T = [[max(j-1, 0)] + [0]*3 for j in range(K+1)]
    for j in range(K+1):
        a = int(rng.integers(min(j+1, K), K+1)); b = int(rng.integers(a, K+1)); c = int(rng.integers(b, K+1))
        T[j][1:] = [a, b, c]
    for n in (1, 2, 3):
        for j in range(1, K+1): T[j][n] = max(T[j][n], T[j-1][n])
    for j in range(K+1):
        for n in (2, 3): T[j][n] = max(T[j][n], T[j][n-1])
    M = M_from_T(T, K, 3)
    l1 = rng.uniform(0.02, 2); l2 = l1*rng.uniform(1.05, 4)
    v = viol(M, K, l1, l2)
    if v < -1e-9 and (K not in best or v < best[K][0]):
        best[K] = (v, [tuple(r[1:]) for r in T], l1, l2)
for K in sorted(best):
    v, T, l1, l2 = best[K]
    print(f"K={K}: violación relativa {v:.4f}, T(j,1..3)={T}, lam={l1:.3f}->{l2:.3f}")
print("K sin violaciones halladas:", [K for K in range(2, 7) if K not in best])

# (ii) uniforme: T(j,n) = min(j + n h, K), Poisson
peor = 0
for trial in range(20000):
    K = int(rng.integers(2, 41)); h = int(rng.integers(1, 7))
    nmax = K + 1
    M = [[-(-(j+1-i)//h) for j in range(K)] for i in range(K+1)]
    M = [[(M[i][j] if j >= i else None) for j in range(K)] for i in range(K+1)]
    l1 = float(np.exp(rng.uniform(np.log(0.01), np.log(3)))); l2 = l1*rng.uniform(1.01, 3)
    v = viol(M, K, l1, l2)
    peor = min(peor, v)
print(f"uniforme +h (20000 casos, K<=40, h<=6): peor variación relativa = {peor:.3e}")
