"""exp03 — Obs. 6.2 de Vincent, primera pregunta: ¿X̄_k <=_st X̄_ℓ con ℓ/k no potencia de 2?

Teorema 3 (TEOREMA.md): X̄_k <=_st X̄_ℓ  <=>  ℓ/k ∈ {1, 2, 4, ...}.
Testigo: y = 2^N / k (un átomo de la red de X_i/k), con N grande; se compara
  P(X̄_k >= y) = P(sum_k X >= 2^N)   contra   P(X̄_ℓ >= y) = P(sum_ℓ X >= ℓ 2^N / k)
(tomando x = el mayor átomo de X̄_ℓ menor que y, P(X̄_ℓ > x) = P(X̄_ℓ >= y) <= P(X̄_k >= y)... ).
Violación del orden  <=>  P(sum_k X >= 2^N) > P(sum_ℓ X >= ℓ 2^N/k).
Exacto: sumas de enteros con DP en fracciones.
"""
from fractions import Fraction as F
import math


def cdf_suma(n, cmax):
    """vector p[s] = P(X_1+...+X_n = s), s < cmax (exacto)."""
    p = [F(0)] * cmax; p[0] = F(1)
    for _ in range(n):
        q = [F(0)] * cmax
        for s, ps in enumerate(p):
            if ps == 0: continue
            j = 1
            while s + 2 ** j < cmax:
                q[s + 2 ** j] += ps / 2 ** j
                j += 1
        p = q
    return p


def P_ge(n, c, cache={}):
    """P(sum_n X >= c), c racional."""
    cint = math.ceil(c)
    key = (n, cint)
    if key not in cache:
        p = cdf_suma(n, cint)
        cache[key] = 1 - sum(p)
    return cache[key]


def es_pot2(q):
    return q.denominator == 1 and (q.numerator & (q.numerator - 1)) == 0

if __name__ == "__main__":
    for k in range(1, 6):
        for l in range(1, 7):
            if k == l: continue
            r = F(l, k)
            viol = []
            for N in range(1, 12):
                a = P_ge(k, 2 ** N)
                b = P_ge(l, F(l * 2 ** N, k))
                if a > b:
                    viol.append(N)
            print(f"k={k} l={l} l/k={r} pot2={es_pot2(r)}  N con violación (N<=11): {viol}")
