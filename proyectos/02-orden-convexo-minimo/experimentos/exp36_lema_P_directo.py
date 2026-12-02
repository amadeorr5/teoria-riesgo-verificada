"""Experimento 36: control directo del Lema P (LP de transporte por estados, sin pasar por Hall)
con beta = mezcla de varios órdenes de arcos (beta no es de arcos). pmf decrecientes en {0,1,2}, T > 1."""
import itertools, random, math, sys
import numpy as np
from scipy import optimize
from exp33_B_arcos_P_flujo import arcos
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 9)
def dec():
    t = rng.random()
    w = sorted((rng.randint(1, 40) for _ in range(3)), reverse=True) if t < .6 else [5, 5, 5] if t < .7 else sorted([rng.randint(1, 9), rng.randint(1, 9), rng.randint(1, 9)], reverse=True)
    return [x / sum(w) for x in w]
def ley_beta(q, n):
    estados = {}
    pesos = [rng.random() for _ in range(3)]; pesos = [p / sum(pesos) for p in pesos]
    for w in pesos:
        o = list(range(n)); rng.shuffle(o); B = arcos(q, o)
        cortes = sorted(set([0.0, 1.0] + [x for i in B for s in B[i] for x in s]))
        for a, b in zip(cortes, cortes[1:]):
            if b - a < 1e-13: continue
            st = frozenset(i for i in range(n) if any(s0 <= a + 1e-12 and b <= s1 + 1e-12 for s0, s1 in B[i]))
            estados[st] = estados.get(st, 0) + w * (b - a)
    return estados
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 300):
    n = rng.randint(2, 8); ms = [dec() for _ in range(n)]
    if sum(1 - m[0] for m in ms) <= 1: continue
    p = [m[1] for m in ms]; q = [m[2] for m in ms]; c = math.floor(sum(p) + 2 * sum(q))
    est = ley_beta(q, n); var = []; ub = []
    for k, (st, pr) in enumerate(est.items()):
        for i in range(n):
            if i not in st: var.append((i, k)); ub.append(pr)
    Aeq = [[1.0 if v[0] == i else 0 for v in var] for i in range(n)]
    Aub, bub = [], []
    for k, (st, pr) in enumerate(est.items()):
        K = c + 1 - 2 * len(st); fila = [1.0 if v[1] == k else 0 for v in var]
        Aub += [fila, [-x for x in fila]]; bub += [pr * K, -pr * max(K - 1, 0)]
    r = optimize.linprog(np.zeros(len(var)), A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=p, bounds=list(zip([0] * len(var), ub)), method="highs")
    tab[r.status == 0] = tab.get(r.status == 0, 0) + 1
print("factible con beta mezcla de arcos:", tab)
