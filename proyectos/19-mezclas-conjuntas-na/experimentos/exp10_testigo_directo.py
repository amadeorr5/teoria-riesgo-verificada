"""Comprobación directa e independiente del testigo de exp10: lee la ley exacta, verifica que es JM
(suma 8) con marginales iguales, y calcula Cov(1{X^Π_1 ≥ 3, X^Π_2 ≥ 3}, 1{X^Π_3 ≥ 1, X^Π_4 ≥ 1})
promediando sobre las 24 permutaciones, en racionales."""
from fractions import Fraction as Fr
from itertools import permutations
ley = {}
for linea in open('exp08_mejor_n4_0-1-2-3-4_c8_a2_ley_exacta.txt', encoding='utf-8'):
    if linea.startswith('#'): continue
    x, p = linea.rsplit(' ', 1); ley[tuple(int(t) for t in x.strip('()').split(','))] = Fr(p)
assert sum(ley.values()) == 1 and all(sum(x) == 8 for x in ley) and min(ley.values()) > 0
m = [{v: sum(p for x, p in ley.items() if x[i] == v) for v in range(5)} for i in range(4)]
assert all(mi == m[0] for mi in m)
PU = PV = PUV = Fr(0)
for pi in permutations(range(4)):
    for x, p in ley.items():
        y = [x[s] for s in pi]; u = y[0] >= 3 and y[1] >= 3; v = y[2] >= 1 and y[3] >= 1
        PU += p * u / 24; PV += p * v / 24; PUV += p * (u and v) / 24
print("JM con suma 8 y marginales iguales: sí")
print("P(U) =", PU, " P(V) =", PV, " P(U∩V) =", PUV)
print("Cov =", PUV - PU * PV, "=", float(PUV - PU * PV))
