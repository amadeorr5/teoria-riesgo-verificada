"""exp09: JM NA construidas como sumas de bloques contramonótonos independientes con emparejamientos
distintos (Joag-Dev–Proschan P6 + P7): X = A + B (+ C), A con pares {12|34}, B con pares {13|24},
C con pares {14|23}; cada par (Y, k−Y) con Y ~ F_j simétrica en {0..k}. X es JM y NA, con marginales
iguales F_1 * F_2 (* F_3). Se mide el NA del simetrizado (exacto)."""
from fractions import Fraction as Fr
from itertools import product
from na import peor_cov, simetrizar, marginales, ChequeoNA
import sys

def bloque(F, k, pares):
    ley = {}
    for (y, p), (z, q) in product(F.items(), repeat=2):
        x = [0] * 4
        (i, j), (l, m) = pares
        x[i], x[j], x[l], x[m] = y, k - y, z, k - z
        ley[tuple(x)] = ley.get(tuple(x), 0) + p * q
    return ley

def suma(L1, L2):
    out = {}
    for x, p in L1.items():
        for y, q in L2.items():
            z = tuple(a + b for a, b in zip(x, y)); out[z] = out.get(z, 0) + p * q
    return out

casos = {
  'Bern(1/2)+Bern(1/2) (12|34)+(13|24)': [({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 1), (2, 3))), ({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 2), (1, 3)))],
  '3 bloques Bern(1/2)': [({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 1), (2, 3))), ({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 2), (1, 3))), ({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 3), (1, 2)))],
  '{0,1,2} q=1/5 + Bern(1/2)': [({0: Fr(1, 5), 1: Fr(3, 5), 2: Fr(1, 5)}, 2, ((0, 1), (2, 3))), ({0: Fr(1, 2), 1: Fr(1, 2)}, 1, ((0, 2), (1, 3)))],
  '{0,1,2} q=2/5 + {0,1,2} q=1/10': [({0: Fr(2, 5), 1: Fr(1, 5), 2: Fr(2, 5)}, 2, ((0, 1), (2, 3))), ({0: Fr(1, 10), 1: Fr(4, 5), 2: Fr(1, 10)}, 2, ((0, 2), (1, 3)))],
}
for nombre, bl in casos.items():
    X = bloque(*bl[0])
    for b in bl[1:]: X = suma(X, bloque(*b))
    m = marginales(X); assert all(mi == m[0] for mi in m)
    vals = tuple(sorted({v for x in X for v in x})); ch = ChequeoNA(4, vals)
    cX = ch.max_cov(ch.vector(X)); cS = ch.max_cov(ch.vector(simetrizar(X)))
    print(f"{nombre}: [coma flotante] X máx cov = {cX:.3g}; X^Π máx cov = {cS:.3g}", flush=True)
