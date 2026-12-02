"""Utilidades exactas para S = sum theta_i X_i con X_i i.i.d. San Petersburgo, P(X = 2^j) = 2^{-j}, j >= 1.

Todo en fracciones exactas. P(S < c) se calcula enumerando las tuplas (j_1..j_n) con
theta_i 2^{j_i} < c (son finitas), así que es exacto.
Criterio (TEOREMA.md, Lema 1): X <=_st S  <=>  P(S >= 2^{m+1}) >= 2^{-m} para todo m >= 1.
"""
from fractions import Fraction as F
from functools import lru_cache


def prob_menor(theta, c):
    """P(sum theta_i X_i < c), exacto. theta: tupla de Fraction > 0; c: Fraction."""
    theta = tuple(theta)

    @lru_cache(maxsize=None)
    def rec(i, resto):
        # probabilidad de que sum_{k>=i} theta_k X_k < resto
        if i == len(theta):
            return F(1) if resto > 0 else F(0)
        tot = F(0)
        j = 1
        while theta[i] * 2 ** j < resto:
            tot += F(1, 2 ** j) * rec(i + 1, resto - theta[i] * 2 ** j)
            j += 1
        return tot

    return rec(0, F(c))


def cola(theta, m):
    """P(S >= 2^{m+1})."""
    return 1 - prob_menor(theta, F(2) ** (m + 1))


def primer_m_falla(theta, mmax):
    for m in range(1, mmax + 1):
        if cola(theta, m) < F(1, 2 ** m):
            return m
    return None


def es_kraft(theta):
    for t in theta:
        if t == 0:
            continue
        x = F(1) / t
        if x.denominator != 1 or (x.numerator & (x.numerator - 1)) != 0:
            return False
    return True
