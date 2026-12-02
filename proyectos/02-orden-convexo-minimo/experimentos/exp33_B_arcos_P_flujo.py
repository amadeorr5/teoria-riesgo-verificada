"""Experimento 33 (intento 12): pmf decrecientes en {0,1,2}. B_i = {X_i = 2} como arcos CONSECUTIVOS en el
círculo (orden dado), y P_i = {X_i = 1} elegido por FLUJO, fuera de B_i, con N_P + 2 N_B en {c, c+1}.
Dentro de cada átomo (pedazo del círculo entre extremos de arcos) cualquier vector f con 0<=f_i<=largo y
suma en largo*[k, k+1] es realizable (hiperssimplex), así que es un LP de transporte con cotas.
Se prueba: orden por q decreciente, creciente, por alpha, al azar, y todos los órdenes (n<=5)."""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
def dec():
    w = sorted((rng.randint(1, 40) for _ in range(3)), reverse=True); s = sum(w); return [x / s for x in w]
def arcos(longs, orden, inicio=0.0):
    """arcos consecutivos en [0,1) mod 1: devuelve lista de (i, lista de intervalos)."""
    pos = inicio; out = {}
    for i in orden:
        a, b = pos, pos + longs[i]; segs = []
        while b > 1 + 1e-15:
            if a < 1: segs.append((a, 1.0))
            a, b = max(a - 1, 0.0), b - 1
        if b > a: segs.append((a, b))
        out[i] = segs; pos = pos + longs[i]
        pos = pos - math.floor(pos)
    return out
def prueba(ms, orden):
    n = len(ms); p = [m[1] for m in ms]; q = [m[2] for m in ms]
    mu = sum(p) + 2 * sum(q); c = math.floor(mu)
    B = arcos(q, orden)
    cortes = sorted(set([0.0, 1.0] + [x for i in B for s in B[i] for x in s]))
    atomos = [(a, b) for a, b in zip(cortes, cortes[1:]) if b - a > 1e-12]
    enB = lambda i, a, b: any(s0 <= a + 1e-12 and b <= s1 + 1e-12 for s0, s1 in B[i])
    var = []; ub = []
    for k, (a, b) in enumerate(atomos):
        for i in range(n):
            if not enB(i, a, b): var.append((i, k)); ub.append(b - a)
    Aeq = [[1.0 if v[0] == i else 0 for v in var] for i in range(n)]; beq = p
    Aub = []; bub = []
    for k, (a, b) in enumerate(atomos):
        nb = sum(enB(i, a, b) for i in range(n)); kk = c - 2 * nb
        fila = [1.0 if v[1] == k else 0 for v in var]
        Aub.append(fila); bub.append((b - a) * (kk + 1))
        Aub.append([-x for x in fila]); bub.append(-(b - a) * kk)
    r = optimize.linprog(np.zeros(len(var)), A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=list(zip([0] * len(var), ub)), method="highs")
    return r.status == 0
if __name__ == "__main__":
    tab = {}
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200):
        n = rng.randint(2, 5); ms = [dec() for _ in range(n)]
        if sum(1 - m[0] for m in ms) <= 1: continue
        q = [m[2] for m in ms]; al = [1 - m[0] for m in ms]
        res = (prueba(ms, sorted(range(n), key=lambda i: -q[i])), prueba(ms, sorted(range(n), key=lambda i: q[i])),
               prueba(ms, sorted(range(n), key=lambda i: -al[i])), any(prueba(ms, list(o)) for o in itertools.permutations(range(n))))
        tab[res] = tab.get(res, 0) + 1
    print("(q desc, q asc, alpha desc, algún orden):", tab)
