"""Verificación SIMBÓLICA (para todo G >= G0) de las familias paramétricas de certificados del Lema P
(teorema_L2.md, §1.3-1.4). Cantidades = polinomios en G con coeficientes Fraction.
(U): RHS - cota es cóncava en s  -> basta s en los extremos {0, min(m,b)}; min(a,b) >= x  <=>  a >= x y b >= x.
(L): W - cota es convexa en t   -> basta t en los extremos {0, min(m',b)}; max(a,0) <= x <=> a <= x y 0 <= x.
Un polinomio p(G) es >= 0 para todo G >= G0 si p(G0 + y) tiene todos los coeficientes >= 0 (y >= 0)."""
from fractions import Fraction as F
from math import comb
class Pol:
    def __init__(s, c): s.c = [F(x) for x in c] if isinstance(c, (list, tuple)) else [F(c)]
    def __add__(s, o):
        o = o if isinstance(o, Pol) else Pol(o); n = max(len(s.c), len(o.c))
        return Pol([(s.c[i] if i < len(s.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__
    def __neg__(s): return Pol([-x for x in s.c])
    def __sub__(s, o): return s + (-(o if isinstance(o, Pol) else Pol(o)))
    def __rsub__(s, o): return Pol(o) - s
    def __mul__(s, o):
        o = o if isinstance(o, Pol) else Pol(o); r = [F(0)] * (len(s.c) + len(o.c) - 1)
        for i, a in enumerate(s.c):
            for j, b in enumerate(o.c): r[i + j] += a * b
        return Pol(r)
    __rmul__ = __mul__
    def __truediv__(s, k): return Pol([x / F(k) for x in s.c])
    def shift(s, g0):  # p(g0 + y)
        r = [F(0)] * len(s.c)
        for i, a in enumerate(s.c):
            for j in range(i + 1): r[j] += a * comb(i, j) * F(g0) ** (i - j)
        return r
    def nonneg(s, g0): return all(x >= 0 for x in s.shift(g0))
G = Pol([0, 1])
def minpol(a, b, g0):
    if (b - a).nonneg(g0): return a
    if (a - b).nonneg(g0): return b
    raise ValueError("orden indeterminado")
def U_familia(c, m, lam, nu, g0, Phc):
    for h in (0, 1):
        b = G + h
        for s in (Pol(0), minpol(m, b, g0)):
            t = b - s; K = c + 1 - 2 * b
            at = {"A": (m - s) / 2, "A2": F(2, 3) * m - s, "B": K - t}
            cota = sum((l * at[k] for k, l in lam.items()), Pol(0)) + nu * (Phc - h)
            for rhs in (m - s, K):
                assert (rhs - cota).nonneg(g0), ("U", lam, h, s.c)
def L_familia(c, mp, lam, nu, g0, Phc):
    for h in (0, 1):
        b = G + h
        for t in (Pol(0), minpol(mp, b, g0)):
            s = b - t
            at = {"L1": s, "L2": c - 2 * b - (mp - t) / 2, "L3": c - 2 * b - (F(2, 3) * mp - t),
                  "L6": b - (mp - t) / 2, "L7": b - (F(2, 3) * mp - t)}
            cota = sum((l * at[k] for k, l in lam.items()), Pol(0)) - nu * (Phc - h)
            for lhs in (c - 2 * b - (mp - t), Pol(0)):
                assert (cota - lhs).nonneg(g0), ("L", lam, h, t.c)
# Las lambdas que dependen de G se tratan multiplicando: se verifica (den)*(RHS - cota) con lambdas polinomiales.
def U_racional(c, m, numA, numB, den, g0):
    for h in (0, 1):
        b = G + h
        for s in (Pol(0), minpol(m, b, g0)):
            t = b - s; K = c + 1 - 2 * b
            cota_den = numA * (m - s) / 2 + numB * (K - t)
            for rhs in (m - s, K):
                assert (den * rhs - cota_den).nonneg(g0), ("U rac", h, s.c)
def L_racional(c, mp, num1, num2, den, g0):
    for h in (0, 1):
        b = G + h
        for t in (Pol(0), minpol(mp, b, g0)):
            s = b - t
            cota_den = num1 * s + num2 * (c - 2 * b - (mp - t) / 2)
            for lhs in (c - 2 * b - (mp - t), Pol(0)):
                assert (cota_den - den * lhs).nonneg(g0), ("L rac", h, t.c)
# (U) familias
U_racional(3 * G + 1, 2 * G + 1, 2 * G + 2, Pol(1), 2 * G + 3, 0)
U_racional(3 * G, 2 * G, G + 1, Pol(1), G + 2, 1)
U_racional(3 * G, 2 * G - 1, 2 * G + 2, Pol(1), 2 * G + 3, 3)
# (L) familias
L_racional(3 * G + 2, 2 * G + 1, G + 1, Pol(2), G + 3, 0)
L_familia(3 * G + 1, 2 * G, {"L6": 1}, 0, 2, F(2, 3))
L_familia(3 * G + 1, 2 * G - 1, {"L2": 1}, F(3, 2), 3, F(2, 3))
L_familia(3 * G, 2 * G - 1, {"L6": 1}, 0, 2, F(1, 3))  # G = 1: verifica_lema_P.py
L_familia(3 * G, 2 * G - 2, {"L2": 1}, F(3, 2), 3, F(1, 3))
L_familia(3 * G, 2 * G - 3, {"L2": 1}, F(3, 4), 4, F(1, 3))
# familias generales (U1, U2, La, Lb): se reducen al peor estado, verificado a mano; control en la frontera:
print("OK: las 9 familias paramétricas valen para todo G >= G0 (Ph = (c+1-3G)/3 - h)")
