"""Experimento 61 (intento 40): verificación por MILP (n = 4, marginales LIBRES, sin monotonía) de cada inclusión
usada en las pruebas a mano (Lema 6 y Lema 7). Se fuerzan x e y en el soporte de un minimizante lexicográfico
(E f_2, luego E S^2) y se maximiza la masa de los puntos que violan la inclusión: debe dar 0."""
import sys
from exp57_hueco_general import resolver
m, l, i, j = 0, 1, 2, 3
def e(*pares):
    v = [0, 0, 0, 0]
    for c, a in pares: v[c] += a
    return tuple(v)
def otros(c): return [k for k in range(4) if k != c]
casos = []
# Lema 6: x = e_m, y = e_m + 3e_i, S >= 1
x6, y6 = e((m, 1)), e((m, 1), (i, 3))
casos.append(("L6 (a) X_m=0 -> 3e_k", x6, y6, 1, lambda p: p[m] == 0 and p not in [e((k, 3)) for k in otros(m)]))
casos.append(("L6 (b) X_j=1 -> e_j+e_m", x6, y6, 1, lambda p: any(p[k] == 1 and p != e((k, 1), (m, 1)) for k in otros(m))))
casos.append(("L6 (b) X_j=2 -> 2e_j+e_m", x6, y6, 1, lambda p: any(p[k] == 2 and p != e((k, 2), (m, 1)) for k in otros(m))))
# Lema 7, caso C2: x = e_m + e_l, y = x + 2e_i, S >= 2
x7, y7 = e((m, 1), (l, 1)), e((m, 1), (l, 1), (i, 2))
def alfa(a, b):  # {X_a = 0} subset {3e_k (k != a), e_b + 2e_k, e_b + 3e_k (k not in {a,b})}
    ok = [e((k, 3)) for k in otros(a)] + [e((b, 1), (k, t)) for k in range(4) if k not in (a, b) for t in (2, 3)]
    return lambda p: p[a] == 0 and p not in ok
casos.append(("C2 (alfa) X_m=0", x7, y7, 2, alfa(m, l)))
casos.append(("C2 (alfa') X_l=0", x7, y7, 2, alfa(l, m)))
casos.append(("C2 (beta) X_m=2 -> 2e_m+e_l", x7, y7, 2, lambda p: p[m] == 2 and p != e((m, 2), (l, 1))))
casos.append(("C2 (gamma) X_m=3 -> 3e_m, 3e_m+e_l", x7, y7, 2, lambda p: p[m] == 3 and p not in (e((m, 3)), e((m, 3), (l, 1)))))
casos.append(("C2 X_k=1 -> e_k+e_m+e_l", x7, y7, 2, lambda p: any(p[k] == 1 and p != e((k, 1), (m, 1), (l, 1)) for k in (i, j))))
# Lema 7, caso C7: x = e_m + e_l, y = x + 3e_i
y77 = e((m, 1), (l, 1), (i, 3))
casos.append(("C7 X_m=0 -> e_l+3e_k", x7, y77, 2, lambda p: p[m] == 0 and p not in [e((l, 1), (k, 3)) for k in (i, j)]))
casos.append(("C7 X_l=0 -> e_m+3e_k", x7, y77, 2, lambda p: p[l] == 0 and p not in [e((m, 1), (k, 3)) for k in (i, j)]))
if __name__ == "__main__":
    for nom, x, y, smin, viol in casos:
        st, msg, sop, margs = resolver(4, forzar=[x, y], objetivo=viol, alto=False, decrec=False, mu_max=99, usarT=False, smin=smin)
        if sop is None: print(nom, ": x,y no pueden estar juntos en un pi* (", msg, ")"); continue
        masa = sum(w for p, w in sop if viol(p))
        print(nom, ": masa máxima violando =", round(masa, 6), [(p, round(w, 4)) for p, w in sop if viol(p)])
