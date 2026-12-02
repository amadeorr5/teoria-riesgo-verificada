"""Experimento 26 (intento 5): construcción por niveles. B_t = #{i : X_i >= t}, T_t = E B_t = sum_i P(X_i >= t).
¿Con pmf decrecientes que cumplen DJM, se puede pedir ADEMÁS que cada B_t tome sólo los valores
floor(T_t), ceil(T_t)?  Si sí, la prueba se puede hacer nivel por nivel (redondeo de cada nivel +
anidamiento), como en el caso {0,1,2}."""
import itertools, math, random, sys
import numpy as np
from scipy import optimize
from exp23_DJM_explicita import cond
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7); LMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 4
def factible(ms, c, niveles):
    L = [len(m) - 1 for m in ms]
    T = [sum(sum(m[t:]) for m in ms) for t in range(1, max(L) + 1)]
    def ok(x):
        if sum(x) not in (c, c + 1): return False
        if not niveles: return True
        for t in range(1, max(L) + 1):
            b = sum(1 for xi in x if xi >= t); Tt = T[t - 1]
            if not (math.floor(Tt + 1e-12) <= b <= math.ceil(Tt - 1e-12)): return False
        return True
    pts = [x for x in itertools.product(*[range(l + 1) for l in L]) if ok(x)]
    if not pts: return False
    A = [[1.0 if x[i] == v else 0 for x in pts] for i, m in enumerate(ms) for v in range(len(m))]
    b = [v for m in ms for v in m]
    return optimize.linprog(np.zeros(len(pts)), A_eq=A, b_eq=b, bounds=(0, None), method="highs").status == 0
tab = {}; malos = []
for it in range(400):
    n = rng.choice([3, 4])
    ms = [(lambda w: [x / sum(w) for x in w])(sorted((rng.randint(1, 30) for _ in range(rng.randint(1, LMAX) + 1)), reverse=True)) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    if not cond(ms, c): continue
    k = factible(ms, c, True); tab[k] = tab.get(k, 0) + 1
    if not k and len(malos) < 3: malos.append(([[round(v, 3) for v in m] for m in ms], c))
print("DJM vale; ¿alcanza con niveles en dos valores?", tab, malos)
