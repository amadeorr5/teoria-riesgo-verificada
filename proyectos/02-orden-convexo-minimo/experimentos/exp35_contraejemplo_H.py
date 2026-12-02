"""Experimento 35 (intento 13): la conjetura H es FALSA para L = (5,4,3), c = 5.
qhull (exp31b) da facetas con coeficiente 2. Se arma una ley explícita (racional) que:
  (a) cumple TODAS las desigualdades de conteo (subconjuntos arbitrarios de niveles, ambas cotas),
  (b) viola la faceta a·tau <= b, que es válida en todos los patrones con suma en {c, c+1} (Farkas),
así que no existe acoplamiento con S en {c, c+1}. Todo en aritmética exacta."""
import itertools
from fractions import Fraction as Fr
from exp31_facetas_grandes import facetas
Ls, c = (5, 4, 3), 5
coords, fac = facetas(Ls, c)
pats = [x for x in itertools.product(*[range(L + 1) for L in Ls]) if sum(x) in (c, c + 1)]
Y = [[1 if x[i] >= t else 0 for (i, t) in coords] for x in pats]
malas = sorted(f for f in fac if f[0] != "raro" and max(abs(v) for v in f[:-1]) > 1)
print(len(malas), "facetas no 0/±1; primera:", malas[0])
a, b = malas[0][:-1], malas[0][-1]
# validez exacta de la faceta en todos los patrones
assert all(sum(ai * yi for ai, yi in zip(a, y)) <= b for y in Y)
V = [y for y in Y if sum(ai * yi for ai, yi in zip(a, y)) == b]
y0 = [Fr(sum(y[k] for y in V), len(V)) for k in range(len(coords))]
def cumple_conteo(tau):
    subs = [[S for r in range(L + 1) for S in itertools.combinations(range(1, L + 1), r)] for L in Ls]
    idx = {ct: k for k, ct in enumerate(coords)}
    peor = None
    for I in itertools.product(*subs):
        ks = [idx[(i, t)] for i in range(len(Ls)) for t in I[i]]
        if not ks: continue
        vals = [sum(y[k] for k in ks) for y in Y]
        e = sum(tau[k] for k in ks)
        h = min(max(vals) - e, e - min(vals))
        if peor is None or h < peor[0]: peor = (h, I)
    return peor
for eps in [Fr(1, 10**k) for k in range(2, 7)]:
    tau = [y0[k] + eps * a[k] for k in range(len(a))]
    ok_rango = all(0 <= v <= 1 for v in tau)
    ok_cadena = all(tau[k] >= tau[k + 1] for k in range(len(tau) - 1) if coords[k][0] == coords[k + 1][0])
    viol = sum(ai * v for ai, v in zip(a, tau)) - b
    pe = cumple_conteo(tau)
    print("eps", eps, "rango", ok_rango, "cadena", ok_cadena, "exceso faceta", viol, "holgura min conteo", pe[0])
    if ok_rango and ok_cadena and viol > 0 and pe[0] >= 0:
        margs = []
        for i, L in enumerate(Ls):
            T = [Fr(1)] + [tau[coords.index((i, t))] for t in range(1, L + 1)] + [Fr(0)]
            margs.append([T[t] - T[t + 1] for t in range(L + 1)])
        print("CONTRAEJEMPLO a H:")
        for m in margs: print("  ", [str(v) for v in m])
        mu = sum(j * v for m in margs for j, v in enumerate(m)); print("  mu =", mu, "c =", c)
        break
