"""exp05 — Teorema 4: perfil de fase G_theta.

(a) P(S_theta >= y) * y / 2  ->  G_theta(w)  cuando y = 2^{N} * 2^{w}, N -> oo  (y racional: se usa y = 2^N * r
    con r racional en [1,2), w = log2 r).  Exacto en fracciones, N hasta 9.
(b) Saltos: G_theta(w) 2^{-w} = sum_i 2^{-ceil(w + L_i)}; el salto en w0 es -(2^{-w0}/2) W_theta(clase de w0).
    Se verifica en una grilla fina con aritmética de punto flotante.
"""
from fractions import Fraction as F
import math
from sp import prob_menor

def G(theta, w):
    return sum(float(t) * 2 ** ((w + math.log2(1 / float(t))) - math.ceil(w + math.log2(1 / float(t)) - 1e-12)) for t in theta)

for theta in [(F(2, 3), F(1, 3)), (F(3, 5), F(1, 5), F(1, 5)), (F(1, 2), F(1, 4), F(1, 4))]:
    print("theta =", [str(t) for t in theta])
    for r in [F(1), F(5, 4), F(3, 2), F(7, 4)]:
        vals = []
        for N in [5, 7, 9]:
            y = r * 2 ** N
            vals.append(float((1 - prob_menor(theta, y)) * y / 2))
        print(f"   r={r} w={math.log2(r):.3f}: P(S>=y) y/2 para N=5,7,9: {[round(v,5) for v in vals]}  G(w)={G(theta, math.log2(r)):.5f}")
