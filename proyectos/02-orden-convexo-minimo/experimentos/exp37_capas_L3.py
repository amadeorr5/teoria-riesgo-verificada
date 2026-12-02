"""Experimento 37 (intento 15): ¿se extiende la construcción por capas a L = 3?
pmf decrecientes en {0..L_i}, L_i <= 3. Se fija {X_i = L_i... } no: se fija la capa de ARRIBA, beta3 = {X_i = 3}
(sólo para los i con L_i = 3), como arcos consecutivos en un orden al azar. Pregunta: ¿sigue siendo factible
S in {c, c+1} (c = floor mu) cuando era factible sin la restricción? LP por átomos del círculo."""
import itertools, random, math, sys
import numpy as np
from scipy import optimize
from exp33_B_arcos_P_flujo import arcos
import exp22_mezcla_discreta as E
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
def factible_con_arriba(ms, c, top, orden):
    n = len(ms); q3 = [ms[i][top] if len(ms[i]) - 1 == top else 0.0 for i in range(n)]
    B = arcos(q3, orden)
    cortes = sorted(set([0.0, 1.0] + [x for i in B for s in B[i] for x in s]))
    atomos = []
    for a, b in zip(cortes, cortes[1:]):
        if b - a < 1e-13: continue
        st = frozenset(i for i in range(n) if any(s0 <= a + 1e-12 and b <= s1 + 1e-12 for s0, s1 in B[i]))
        atomos.append((st, b - a))
    pats = [x for x in itertools.product(*[range(len(m)) for m in ms]) if sum(x) in (c, c + 1)]
    var = []
    for k, (st, l) in enumerate(atomos):
        for x in pats:
            if all((x[i] == top) == (i in st) for i in range(n) if len(ms[i]) - 1 == top): var.append((k, x))
    if not var: return False
    Aeq, beq = [], []
    for i, m in enumerate(ms):
        for v in range(len(m)):
            Aeq.append([1.0 if x[i] == v else 0 for k, x in var]); beq.append(m[v])
    for k, (st, l) in enumerate(atomos):
        Aeq.append([1.0 if kk == k else 0 for kk, x in var]); beq.append(l)
    r = optimize.linprog(np.zeros(len(var)), A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    return r.status == 0
tab = {}
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
    n = rng.randint(2, 4); ms = [dec(3) for _ in range(n)]
    mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
    f0 = E.alcanzable(ms, c)
    if not f0: tab["no factible"] = tab.get("no factible", 0) + 1; continue
    o = list(range(n)); rng.shuffle(o)
    f1 = factible_con_arriba(ms, c, 3, o)
    tab[f1] = tab.get(f1, 0) + 1
print("L=3, factible con la capa de arriba en arcos:", tab)
