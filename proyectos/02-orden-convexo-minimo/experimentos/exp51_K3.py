"""Experimento 51 (intento 30): conjetura K3. pmf decrecientes con L_i <= 3, T > 1, mu < 3.
K3: existe un acoplamiento con S in {1,2,3} que además minimiza E(S-2)_+ entre TODOS los acoplamientos.
(Eso equivale a que exista la mínima, con soporte en {1,2,3}.) Incluye perturbaciones adversariales."""
import itertools, random, sys
import numpy as np
from scipy import optimize
from lp_comun import armar, mk_todos
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 51)
def dec(L):
    t = rng.random()
    if t < .5: w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True)
    elif t < .7: w = [1] * (L + 1)
    elif t < .85: a = rng.randint(2, 10); w = [a] + [1] * L
    else: w = sorted([rng.randint(1, 4) for _ in range(L + 1)], reverse=True)
    return [x / sum(w) for x in w]
def K3(ms):
    pts, S, A, b = armar(ms)
    mk = mk_todos(ms, A, b, S)
    ok = (S >= 1) & (S <= 3)
    c = np.maximum(S[ok] - 2, 0).astype(float)
    r = optimize.linprog(c, A_eq=A[:, ok], b_eq=b, bounds=(0, None), method="highs")
    if r.status != 0: return "S en {1,2,3} infactible"
    return abs(r.fun - mk[2]) < 1e-8
tab = {}; malos = []
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
    if rng.random() < 0.3: ms.append([1 - (e := rng.choice([.01, .05, .2])), e])
    mu = sum(j * v for m in ms for j, v in enumerate(m))
    if sum(1 - m[0] for m in ms) <= 1 or mu >= 3: continue
    k = K3(ms); tab[k] = tab.get(k, 0) + 1
    if k is not True and len(malos) < 3: malos.append([[round(v, 3) for v in m] for m in ms])
print("K3:", tab, malos)
