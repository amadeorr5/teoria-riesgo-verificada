"""Definiciones compartidas (y deliberadamente mínimas) del certificado N(2^{r+1}) > 1.

Todo es aritmética entera exacta. Escala de punto fijo S = 48 bits: un entero x representa x / 2^48.
Estados: pares (fp, f) con 1 <= f <= F y fp en banda(f) = [max(1, f-B), min(2f, f+B, F)],
B(f) = isqrt(81 f // 4) + 1 (= floor(4.5 sqrt f) + 1).
Entrada de la matriz (fila (fp,f), columna (fpp,fp), fpp en banda(fp)):
    exacta  = C(n, k) 2^{-n} (4t)^{fp},  n = 2f + fp - fpp,  k = 2fp - fpp,
    entera  = (C(n,k) * tau(fp)) >> (n + W - S),  tau(fp) = floor(2^W (4t)^fp),  W = 160,
que es <= 2^S * exacta (cota inferior). Fuente: exacta = C(2f+fp, 2fp) 2^{-(2f+fp)} t^fp, entera = (C(2f+fp,2fp) tau(fp)) >> (2f + 3fp + W - S).
Iteración: y_0 = 0, y_{k+1} = s + floor(T y_k / 2^S) (entero). y_k <= 2^S * (suma exacta de caminos de largo <= k).
Cota: g_r = t + t^2 (1 + sum_{fp in {1,2}} 2^{fp+2} y_r(fp,1) / 2^S) <= N(2^{r+1}).
"""
from math import isqrt, comb
from fractions import Fraction

S = 48
W = 160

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

def taus(t, F):
    """tau(fp) = floor(2^W (4t)^fp) exacto, para fp = 0..F."""
    q = 4 * t
    out = []
    num, den = 1, 1
    for fp in range(F + 1):
        out.append((num << W) // den)
        num *= q.numerator
        den *= q.denominator
    return out

def cota_final(t, y_fp1_f1, y_fp2_f1):
    """g_r exacto (Fraction) a partir de y(1,1), y(2,1) (enteros en escala 2^S)."""
    return t + t * t * (1 + Fraction(2 ** 3 * y_fp1_f1 + 2 ** 4 * y_fp2_f1, 2 ** S))
