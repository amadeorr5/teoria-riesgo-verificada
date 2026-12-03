"""NOTA (03/12/2026): los "infactible" del PL primal son ruido numérico; el chequeo válido es el dual de exp06.
exp04: como exp03, pero con la descomposición más fina que usa α_b = 1 exactamente:
P_T = Σ_{(S', s0, V) partición de T} u^{S'} u_{s0} A'(S') Π(V),  |S'| = b−1,  A'(S') = perm(β_1..β_{b−1} sobre S'),
β = α − 1 >= 0, Π(V) = perm(α_{b+1..m} sobre V), |V| = m − b. El elemento s0 (exponente exactamente 1) no entra en f.
Nodos (S', V) disjuntos; f = A'(S')Π(V) crece bajo mejoras dentro de S' o dentro de V.
  ν_R(S',V) = u^{S'}(U − u(S') − u(V))/e_b(C),
  ν_L(S',V) = Σ_{s0 ∉ S'∪V, S'∪V∪{s0} ⊇ B} u^{S'} u_{s0}/e_b(S'∪V∪{s0}).
Se testea la factibilidad del transporte hacia arriba (PL)."""
import itertools, math, sys
import numpy as np
from scipy.optimize import linprog

def eb(u, T, b):
    return sum(math.prod(u[i] for i in s) for s in itertools.combinations(sorted(T), b))

def nodos(c, b, m):
    out = []
    for S in itertools.combinations(range(c), b - 1):
        resto = [i for i in range(c) if i not in S]
        for V in itertools.combinations(resto, m - b):
            out.append((S, V))
    return out

def medidas(u, c, b, m, N):
    B = set(range(b)); eC = eb(u, range(c), b); U = sum(u)
    nuR = np.zeros(len(N)); nuL = np.zeros(len(N))
    for t, (S, V) in enumerate(N):
        uS = math.prod(u[i] for i in S)
        nuR[t] = uS * (U - sum(u[i] for i in S) - sum(u[i] for i in V)) / eC
        for s0 in range(c):
            if s0 in S or s0 in V: continue
            T = set(S) | set(V) | {s0}
            if B <= T: nuL[t] += uS * u[s0] / eb(u, T, b)
    return nuL, nuR

def aristas(c, N):
    idx = {p: t for t, p in enumerate(N)}; E = []
    for t, (S, V) in enumerate(N):
        usados = set(S) | set(V)
        for y in range(c):
            if y in usados: continue
            for x in S:
                if y < x: E.append((t, idx[(tuple(sorted(set(S) - {x} | {y})), V)]))
            for x in V:
                if y < x: E.append((t, idx[(S, tuple(sorted(set(V) - {x} | {y})))]))
    return E

def factible(u, c, b, m, devolver=False):
    N = nodos(c, b, m); nuL, nuR = medidas(u, c, b, m, N); E = aristas(c, N)
    n, e = len(N), len(E)
    Aeq = np.zeros((n, e))
    for j, (p, q) in enumerate(E): Aeq[p, j] -= 1; Aeq[q, j] += 1
    res = linprog(np.zeros(e), A_eq=Aeq, b_eq=nuL - nuR, bounds=(0, None), method="highs")
    if devolver: return res.status == 0, N, nuL, nuR
    return res.status == 0

if __name__ == "__main__":
    rng = np.random.default_rng(0); cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for c in range(3, cmax + 1):
        for b in range(1, c):
            for m in range(b + 1, c):
                malos = 0; n = 40
                for t in range(n):
                    esc = rng.choice([0.3, 1, 3, 10])
                    u = sorted(np.exp(rng.exponential(esc, c)), reverse=True)
                    if not factible(u, c, b, m): malos += 1
                print(f"c={c} b={b} k={c-m}: transporte infactible en {malos}/{n}", flush=True)
