"""exp06: corrige exp03–exp05. Allí la factibilidad del transporte se testeó con el PL primal de HiGHS, que declaró
"infactible" casos que son ruido numérico (masas de orden 1e-12 tras normalizar u de hasta e^30).
Acá se usa el dual: max Σ (ν_R − ν_L)·y sobre y creciente en el orden con 0 <= y <= 1. Hay dominancia
(Strassen, orden finito) ⟺ el máximo es 0. Se reporta el máximo relativo a la masa total.
Modelos: "V" (exp05, α_1..α_b = 1), "SV" (exp03, pares (S,V)) y "S'V" (exp04, pares (S',V) con s0 libre)."""
import sys
import numpy as np
from scipy.optimize import linprog
import exp03_dominancia as M3, exp04_dominancia2 as M4, exp05_modeloV as M5

def dual_generico(N, nuL, nuR, E):
    A = np.zeros((len(E), len(N)))
    for j, (p, q) in enumerate(E): A[j, p] = 1; A[j, q] = -1   # y_p <= y_q (q más arriba)
    res = linprog(-(nuR - nuL), A_ub=A, b_ub=np.zeros(len(E)), bounds=(0, 1), method="highs")
    return -res.fun / nuR.sum()

def aristasV(c, N):
    idx = {V: t for t, V in enumerate(N)}; E = []
    for t, V in enumerate(N):
        for x in V:
            for y in range(c):
                if y < x and y not in V: E.append((t, idx[tuple(sorted(set(V) - {x} | {y}))]))
    return E

def viol(modelo, u, c, b, m):
    if modelo == "V":
        N, nuL, nuR = M5.medidas(u, c, b, m); E = aristasV(c, N)
    else:
        M = M3 if modelo == "SV" else M4
        N = M.nodos(c, b, m); nuL, nuR = M.medidas(u, c, b, m, N); E = M.aristas(c, N)
    return dual_generico(N, nuL, nuR, E)

if __name__ == "__main__":
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6; n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    rng = np.random.default_rng(11)
    for modelo in ("V", "SV", "S'V"):
        peor = 0
        for c in range(3, cmax + 1):
            for b in range(1, c):
                for m in range(b + 1, c):
                    for t in range(n):
                        u = sorted(np.exp(rng.exponential(rng.choice([0.3, 1, 3]), c)), reverse=True)
                        v = viol(modelo, u, c, b, m)
                        if v > peor: peor, ej = v, (c, b, c - m, np.round(np.log(u), 3).tolist())
        print(f"modelo {modelo}: c <= {cmax}, {n} u al azar por (c,b,k): violación dual máx. relativa = {peor:.2e}  {ej if peor > 0 else ''}", flush=True)
