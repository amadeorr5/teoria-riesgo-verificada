"""Experimento 46 (intento 25): reducción de L = 3 al Teorema A.
Capa de arriba A3 = {X_i = 3}: arcos consecutivos (orden al azar) -> estados a (con prob pi_a), |a| in {H, H+1}.
En cada estado, las i fuera de a reciben una pmf condicional en {0,1,2} DECRECIENTE (masas m_{i,a,v}), con
  sum_a m_{i,a,v} = f_i(v)  (v = 0,1,2),   T_a := sum_i (m_{i,a,1}+m_{i,a,2}) >= pi_a,
  pi_a (c - 3|a|) <= sum_{i,v} v m_{i,a,v} <= pi_a (c + 1 - 3|a|).
Si el LP es factible, el Teorema A (T > 1; o el teorema c = 1 si T = 1) da S in {c, c+1}. ¿Coincide con la factibilidad?"""
import itertools, random, sys, math
import numpy as np
from scipy import optimize
from exp33_B_arcos_P_flujo import arcos
from exp44_capas_anidadas import atomos_de
from exp43_restricciones_L3 import fact
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 46)
def dec(L):
    w = sorted((rng.randint(1, 30) for _ in range(L + 1)), reverse=True); return [x / sum(w) for x in w]
def lp_reduccion(ms, c, orden, eps=1e-9):
    n = len(ms); f = lambda i, v: ms[i][v] if len(ms[i]) > v else 0.0
    est = atomos_de(arcos([f(i, 3) for i in range(n)], orden), n)
    var = [(i, k, v) for k, (a, pr) in enumerate(est) for i in range(n) if i not in a for v in range(3)]
    idx = {x: j for j, x in enumerate(var)}; N = len(var)
    Aeq, beq, Aub, bub = [], [], [], []
    for i in range(n):
        for v in range(3):
            row = [0.0] * N
            for k, (a, pr) in enumerate(est):
                if i not in a: row[idx[(i, k, v)]] = 1
            Aeq.append(row); beq.append(f(i, v))
    for k, (a, pr) in enumerate(est):
        for i in range(n):
            if i in a: continue
            row = [0.0] * N
            for v in range(3): row[idx[(i, k, v)]] = 1
            Aeq.append(row); beq.append(pr)
            for v in (0, 1):  # m_v >= m_{v+1}
                row = [0.0] * N; row[idx[(i, k, v + 1)]] = 1; row[idx[(i, k, v)]] = -1; Aub.append(row); bub.append(0)
        rowT = [0.0] * N; rowM = [0.0] * N
        for i in range(n):
            if i in a: continue
            rowT[idx[(i, k, 1)]] = rowT[idx[(i, k, 2)]] = -1
            rowM[idx[(i, k, 1)]] = 1; rowM[idx[(i, k, 2)]] = 2
        cp = c - 3 * len(a)
        if cp >= 2: Aub.append(rowT); bub.append(-pr * (1 + eps))
        elif cp == 1: Aub.append(rowT); bub.append(-pr)
        elif cp == 0:  # S_resto en {0,1}: sin 2s (excluyente)
            for i in range(n):
                if i not in a: Aub.append([1.0 if j == idx[(i, k, 2)] else 0.0 for j in range(N)]); bub.append(0)
        Aub.append(rowM); bub.append(pr * (c + 1 - 3 * len(a)))
        Aub.append([-x for x in rowM]); bub.append(-pr * (c - 3 * len(a)))
    if N == 0: return False
    r = optimize.linprog(np.zeros(N), A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    return r.status == 0
if __name__ == "__main__":
    tab = {}
    for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 150):
        n = rng.randint(2, 5); ms = [dec(rng.randint(1, 3)) for _ in range(n)]
        mu = sum(j * v for m in ms for j, v in enumerate(m)); c = int(mu)
        f0 = fact(ms, lambda x: sum(x) in (c, c + 1))
        o = list(range(n)); rng.shuffle(o)
        r = (f0, lp_reduccion(ms, c, o))
        tab[r] = tab.get(r, 0) + 1
    print("(factible, reducción a Teorema A con T_a >= 1):", tab)
