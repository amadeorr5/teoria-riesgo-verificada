"""exp11: forma del orden óptimo (DP exacta de exp07) con K grande: número de extremos interiores de la
sucesión de valores. h_i al azar (exp07, o de dos tramos) que se cruzan al menos una vez.
uso: exp11_formas.py casos semilla Kmin Kmax familia(azar|dos)"""
import numpy as np, sys
from collections import Counter
import exp07_dp_cruces as E
C = int(sys.argv[1]); E.rng = rng = np.random.default_rng(int(sys.argv[2])); KMIN = int(sys.argv[3]); KMAX = int(sys.argv[4]); fam = sys.argv[5]
def h2t():
    while True:
        a, b = rng.random(2)
        if b > a: return np.array([0, a, 1.0]), np.array([0, b, 1.0])
hist = Counter(); maxe = 0
for c in range(C):
    while True:
        h1, h2 = (E.h_azar([None, 0.3, 0.1][c % 3]), E.h_azar([None, 0.3, 0.1][c % 3])) if fam == 'azar' else (h2t(), h2t())
        if E.cruces(h1, h2) >= 1: break
    K = int(rng.integers(KMIN, KMAX + 1)); x = np.sort(rng.choice(60, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
    v, orden = E.dp(h1, h2, x, p); e = E.extremos([x[k] for k in orden]); hist[e] += 1
    if e >= 3: print(f"caso {c}: K={K} extremos={e} orden={[int(x[k]) for k in orden]}", flush=True)
print(f"familia {fam}, K = {KMIN}..{KMAX}, {C} casos: extremos interiores del óptimo -> {sorted(hist.items())}")
