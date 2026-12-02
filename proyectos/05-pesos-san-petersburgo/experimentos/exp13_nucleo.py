"""exp13 — Núcleo (4,1,1,1) <=_st (2,2,2,1) (pesos enteros sin normalizar; S = sum w_i X_i).

(1) Chequeo exacto de dominancia en todos los umbrales enteros u <= UMAX (diad.py, enteros).
(2) Mezclas derivadas que aparecen en los términos de bandera (TEOREMA §5.2): con f_M(t) = P(S_M >= t),
    G1 = 6 f_221 + f_222 - 4 f_111 - 3 f_411
    G2 = 12 f_21 + 6 f_22 - 12 f_11 - 3 f_41
    G3 = 12 f_2 - 4 f_1 - f_4            (forma cerrada: >= 0, ver TEOREMA)
    Se calcula min_t G_k(t) y min_t t^{?} G_k(t) en t <= UMAX.
"""
from fractions import Fraction as F
import sys
from diad import colas_ge

UMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2 ** 16
def cola(ws):
    th = tuple(F(w, 8) for w in ws)           # pesos /8 para usar diad (red 1/8)
    A, E = colas_ge(th, UMAX // 8 + 1, 8)      # A[u] = 2^E P(8 S_th >= u) = 2^E P(S_ws >= u)
    return A, E

def val(c, u): A, E = c; return F(A[u], 2 ** E)

cA = cola((4, 1, 1, 1)); cB = cola((2, 2, 2, 1))
bad = [u for u in range(1, UMAX + 1) if cA[0][u] * 2 ** cB[1] > cB[0][u] * 2 ** cA[1]]
print("nucleo: umbrales u <= %d donde falla la dominancia: %d" % (UMAX, len(bad)))

C = {ws: cola(ws) for ws in [(2,2,1),(2,2,2),(1,1,1),(4,1,1),(2,1),(2,2),(1,1),(4,1),(2,),(1,),(4,)]}
def f(ws, u): return val(C[ws], u)
def G1(u): return 6*f((2,2,1),u) + f((2,2,2),u) - 4*f((1,1,1),u) - 3*f((4,1,1),u)
def G2(u): return 12*f((2,1),u) + 6*f((2,2),u) - 12*f((1,1),u) - 3*f((4,1),u)
def G3(u): return 12*f((2,),u) - 4*f((1,),u) - f((4,),u)
for nombre, G, pot in [("G1", G1, 1), ("G2", G2, 2), ("G3", G3, 1)]:
    vals = [(G(u), u) for u in range(1, UMAX + 1)]
    mn = min(vals)
    escal = min((float(g) * u ** pot, u) for g, u in vals if u >= 64)
    print(nombre, "min =", float(mn[0]), "en u =", mn[1], "; min u^%d*G (u>=64) =" % pot, escal)
