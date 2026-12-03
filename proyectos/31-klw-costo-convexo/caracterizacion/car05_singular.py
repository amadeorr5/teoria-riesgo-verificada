"""car05: control exacto de la construcción del Teorema E (parte singular), versión discreta.
f(x) = x^2 + M (x)_+ (quiebre en 0; M = 1 y M = 10: con M grande es como h chico). Cúmulo 1 centrado en p con desplazamientos -(k-1)V, cúmulos 2..n en p' con desplazamientos V,
V uniforme en {-1,0,1}; p + (k-1)p' = 0 (el quiebre) y k p' = b lejos de 0. Peso 1/n para el cúmulo 1 y (n-1)/n para el otro.
El acoplamiento 'comonótono' (U_1 = -(k-1)V, U_j = V) anula W_L para todo L que contiene al cúmulo 1. Se compara con el
mínimo sobre JM, ambos por LP exacto con certificado dual racional (exp05)."""
import sys
sys.path.insert(0, '../experimentos')
from fractions import Fraction as Fr
from exp05_certificados_generales import caso

for M in (1, 10):
 def f(x, M=M): return x * x + M * max(Fr(0), x)
 print(f"f(x) = x^2 + {M} x_+")
 for n, k, pp in ((4, 2, 5), (5, 2, 5), (5, 3, 5), (6, 3, 4)):
    p = -(k - 1) * pp
    vals = sorted({p + (k - 1) * d for d in (-1, 0, 1)} | {pp + d for d in (-1, 0, 1)})
    prob = []
    for v in vals:
        q = Fr(0)
        if v in {p + (k - 1) * d for d in (-1, 0, 1)}: q += Fr(1, 3 * n)
        if v in {pp + d for d in (-1, 0, 1)}: q += Fr(n - 1, 3 * n)
        prob.append(q)
    A = caso(n, vals, prob, f, [k], False); J = caso(n, vals, prob, f, [k], True)
    print(f"n={n} k={k} soporte={vals} p={[str(x) for x in prob]}")
    print(f"  todos: {A['vP']} cert={A['ok']}   JM: {J['vP']} cert={J['ok']}   brecha={J['vP'] - A['vP']}", flush=True)
