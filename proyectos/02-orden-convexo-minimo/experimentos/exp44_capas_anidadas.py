"""Experimento 44 (intento 23): L = 3 decrecientes, factibles. Construcción por capas anidadas A3 ⊂ A2 ⊂ A1
(A_t = {X_i >= t}). Etapa 1: A3 = arcos consecutivos (orden al azar). Etapa 2: D = A2 \ A3 por LP con
|A2| en {floor, ceil}(E N2), D_i fuera de A3_i; se toma una solución ARBITRARIA (objetivo al azar).
Etapa 3: E = A1 \ A2 por flujo con |E| en {c - N2 - N3, c + 1 - N2 - N3}.  ¿La etapa 3 es factible siempre?
También se registra si R3 y RN2 juntos son factibles (LP de patrones)."""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
from exp33_B_arcos_P_flujo import arcos
from exp43_restricciones_L3 import fact, dosv
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 44)
MUMIN = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
def atomos_de(B, n):
    cortes = sorted(set([0.0, 1.0] + [x for i in B for s in B[i] for x in s])); out = []
    for a, b in zip(cortes, cortes[1:]):
        if b - a < 1e-13: continue
        out.append((frozenset(i for i in range(n) if any(s0 <= a + 1e-12 and b <= s1 + 1e-12 for s0, s1 in B[i])), b - a))
    return out
def flujo(estados, oferta, disponible, ventana, objetivo_azar):
    """estados: lista (etiqueta, prob); oferta[i]; disponible(i, et) bool; ventana(et) -> (lo, hi) para la suma.
    Devuelve dict (i,k) -> flujo o None."""
    var = [(i, k) for k, (et, pr) in enumerate(estados) for i in range(len(oferta)) if disponible(i, et)]
    if not var: return None
    ub = [estados[k][1] for i, k in var]
    Aeq = [[1.0 if v[0] == i else 0 for v in var] for i in range(len(oferta))]
    Aub, bub = [], []
    for k, (et, pr) in enumerate(estados):
        lo, hi = ventana(et); fila = [1.0 if v[1] == k else 0 for v in var]
        Aub += [fila, [-x for x in fila]]; bub += [pr * hi, -pr * max(lo, 0)]
    obj = [rng.random() for _ in var] if objetivo_azar else np.zeros(len(var))
    r = optimize.linprog(obj, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=oferta, bounds=list(zip([0] * len(var), ub)), method="highs")
    return None if r.status else dict(zip(var, r.x))
def separar(estados, sol, n):
    """De flujos fraccionarios por estado a estados finos: en cada estado, la mezcla de subconjuntos (hiperssimplex)
    se obtiene con 'arcos' dentro del estado: ventana de 2 valores consecutivos -> arcos consecutivos."""
    finos = []
    for k, (et, pr) in enumerate(estados):
        if pr < 1e-14: continue
        ys = [sol.get((i, k), 0.0) / pr for i in range(n)]
        B = arcos([min(max(y, 0), 1) for y in ys], list(range(n)))
        for st, l in atomos_de(B, n): finos.append(((et, st), pr * l))
    return finos
if __name__ == "__main__":
    tab = {}
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 120):
        n = rng.randint(2, 6); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
        if mu < MUMIN: continue
        if not fact(ms, lambda x: sum(x) in (c, c + 1)): continue
        f = lambda i, t: ms[i][t] if len(ms[i]) > t else 0.0
        q3 = [f(i, 3) for i in range(n)]; q2 = [f(i, 2) for i in range(n)]; p1 = [f(i, 1) for i in range(n)]
        EN2 = sum(q2) + sum(q3); g2 = math.floor(EN2 + 1e-12)
        o = list(range(n)); rng.shuffle(o)
        est1 = atomos_de(arcos(q3, o), n)
        sol2 = flujo(est1, q2, lambda i, A3: i not in A3, lambda A3: (g2 - len(A3), g2 + 1 - len(A3)), True)
        if sol2 is None: tab["etapa2 falla"] = tab.get("etapa2 falla", 0) + 1; continue
        est2 = separar(est1, sol2, n)  # etiqueta (A3, D)
        sol3 = flujo(est2, p1, lambda i, et: i not in et[0] and i not in et[1],
                     lambda et: (c - 2 * len(et[0]) - len(et[0]) - len(et[1]) * 2 + 0 if False else c - (3 * len(et[0]) + 2 * len(et[1])), c + 1 - (3 * len(et[0]) + 2 * len(et[1]))), False)
        k = "etapa3 ok" if sol3 is not None else "etapa3 falla"
        tab[k] = tab.get(k, 0) + 1
    print(tab)
