"""Definiciones del certificado N(2^{r+1}) > 1 (aritmética entera exacta, todo determinista).

Escala S = 48: un entero x representa x / 2^48.
Estados: pares (fp, f), 1 <= f <= F, fp en banda(f) = [max(1, f-B), min(2f, f+B, F)], B(f) = isqrt(81 f // 4) + 1.
Tabla binomial: Bl[n][k] por la recursión Bl[0][0] = 2^62, Bl[n][k] = (Bl[n-1][k-1] + Bl[n-1][k]) >> 1.
  Por inducción, Bl[n][k] <= 2^62 C(n,k) 2^{-n}: el piso del promedio de cotas inferiores es una cota inferior.
tau(fp) = floor(2^62 (4t)^fp), exacto.
Entrada (fila (fp,f), columna (fpp,fp), fpp en banda(fp)), con n = 2f+fp-fpp y k = 2fp-fpp:
    entera = (Bl[n][k] * tau(fp)) >> 76  <=  2^48 * C(n,k) 2^{-n} (4t)^fp      (valor exacto de la entrada)
Fuente (fila (fp,f)), con n = 2f+fp:
    entera = (Bl[n][2fp] * tau(fp)) >> (76 + 2fp)  <=  2^48 * C(n,2fp) 2^{-n} t^fp
Iteración: y_0 = 0, y_{k+1} = s + floor(T y_k / 2^48). Por monotonía, y_k <= 2^48 * D_k, donde D_k es la suma
exacta (escalada) de los caminos de largo <= k.
Cota: g_r = t + t^2 (1 + (8 y_r(1,1) + 16 y_r(2,1)) / 2^48) <= N(2^{r+1}).
"""
from math import isqrt
from fractions import Fraction
import numpy as np

S = 48

def B(f):
    return isqrt(81 * f // 4) + 1

def banda(f, F):
    b = B(f)
    return range(max(1, f - b), min(2 * f, f + b, F) + 1)

def estados(F):
    idx = {}
    for f in range(1, F + 1):
        for fp in banda(f, F):
            idx[(fp, f)] = len(idx)
    return idx

def tabla_binomial(nmax):
    T = np.zeros((nmax + 1, nmax + 2), dtype=np.uint64)
    T[0, 0] = np.uint64(1 << 62)
    for n in range(1, nmax + 1):
        T[n, 0] = T[n - 1, 0] >> np.uint64(1)
        T[n, 1:n + 1] = (T[n - 1, 0:n] + T[n - 1, 1:n + 1]) >> np.uint64(1)
    return T

def taus(t, F):
    q = 4 * t
    return [(q.numerator ** k << 62) // q.denominator ** k for k in range(F + 1)]

def cota_final(t, y11, y21):
    return t + t * t * (1 + Fraction(8 * y11 + 16 * y21, 2 ** S))
