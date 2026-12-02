"""Experimento 24: paso (3) del plan DJM. Toda pmf decreciente f es mezcla de uniformes U{0..m} con
pesos w_m = (m+1)(f(m)-f(m+1)). ¿Se pueden acoplar los índices M_i (con leyes w_i) de modo que CADA
combinación (m_1..m_n) cumpla DJM para uniformes con el mismo c?  Si sí, DJM para decrecientes se
reduce a DJM para uniformes."""
import random, itertools, sys
import numpy as np
from scipy import optimize
import exp22_mezcla_discreta as E
from exp23_DJM_explicita import cond
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
def unif(m): return [1 / (m + 1)] * (m + 1)
tab = {}; malos = []
for it in range(300):
    n = rng.choice([2, 3, 4])
    ms = [(lambda w: [x / sum(w) for x in w])(sorted((rng.randint(1, 30) for _ in range(rng.randint(1, 4) + 1)), reverse=True)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    if not cond(ms, c): continue
    W = [[(m + 1) * (f[m] - (f[m + 1] if m + 1 < len(f) else 0)) for m in range(len(f))] for f in ms]
    tuplas = [t for t in itertools.product(*[range(len(f)) for f in ms]) if all(W[i][t[i]] > 1e-12 for i in range(n)) and cond([unif(m) for m in t], c)]
    ok = False
    if tuplas:
        A = [[1.0 if t[i] == v else 0 for t in tuplas] for i in range(n) for v in range(len(ms[i]))]
        b = [W[i][v] for i in range(n) for v in range(len(ms[i]))]
        r = optimize.linprog(np.zeros(len(tuplas)), A_eq=A, b_eq=b, bounds=(0, None), method="highs"); ok = r.status == 0
    tab[ok] = tab.get(ok, 0) + 1
    if not ok and len(malos) < 4: malos.append(([[round(v, 3) for v in m] for m in ms], c))
print("DJM vale; ¿se reduce a uniformes?", tab); print(malos)
