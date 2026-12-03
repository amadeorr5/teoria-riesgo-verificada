"""exp12: certifica exacto un punto NA de la fibra intercambiable de la F de exp10 (n = 4, {0..4}, c = 8).
Pesos de exp11 redondeados y corregidos exactamente para que la marginal sea F."""
from fractions import Fraction as Fr
from itertools import product
from certificar_n4 import certificar
from na import orbita, mezcla
vals = (0, 1, 2, 3, 4)
F = [Fr(170843359, 10**9), Fr(26201339, 125000000), Fr(119545929, 500000000), Fr(26201339, 125000000), Fr(170843359, 10**9)]
w = {(0,0,4,4): 0.10032, (0,1,3,4): 0.185988, (0,2,2,4): 0.014058, (0,2,3,3): 0.282688,
     (1,1,2,4): 0.282688, (1,1,3,3): 0.029091, (1,2,2,3): 0.028896, (2,2,2,2): 0.076271}
W = {m: Fr(x).limit_denominator(10**6) for m, x in w.items()}
# ajuste exacto: resolver las ecuaciones de marginal en 4 pesos libres elegidos (los demás fijos)
libres = [(0,0,4,4), (0,1,3,4), (1,1,2,4), (2,2,2,2)]
import itertools
def marg(W): return [sum(W[m] * Fr(m.count(v), 4) for m in W) for v in vals]
# sistema lineal 5x4 (rango 4: la media es automática): marginales de 0,1,2,3 y masa total
filas = [[Fr(m.count(v), 4) for m in libres] for v in vals[:3]] + [[Fr(1)] * 4]
fijo = {m: W[m] for m in W if m not in libres}
rhs = [F[v] - sum(fijo[m] * Fr(m.count(v), 4) for m in fijo) for v in vals[:3]] + [1 - sum(fijo.values())]
M = [fila + [b] for fila, b in zip(filas, rhs)]
for col in range(4):
    k = next(i for i in range(col, 4) if M[i][col] != 0); M[col], M[k] = M[k], M[col]
    for i in range(4):
        if i != col and M[i][col] != 0:
            f = M[i][col] / M[col][col]; M[i] = [a - f * b for a, b in zip(M[i], M[col])]
for j, m in enumerate(libres): W[m] = M[j][4] / M[j][j]
assert min(W.values()) >= 0 and sum(W.values()) == 1 and marg(W) == F, (W, marg(W))
print("pesos:", {m: str(x) for m, x in W.items()})
ley = mezcla([(W[m], orbita(m)) for m in W])
cX, t = certificar(ley, vals)
print("ley intercambiable con marginal F: máx cov exacto =", cX, "-> NA" if cX <= 0 else "-> NO NA", t[:3] if cX > 0 else "")
