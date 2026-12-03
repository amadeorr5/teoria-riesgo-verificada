"""NOTA (03/12/2026): los "infactible" del PL primal son ruido numérico; el chequeo válido es el dual de exp06.
exp05: caso α_1 = … = α_b = 1 (A constante). Entonces L − R = b!·Σ_V [ν_L(V) − ν_R(V)] Π(V), |V| = m − b, con
  ν_R(V) = e_b(C∖V)/e_b(C),   ν_L(V) = Σ_{S ⊂ C∖V, |S|=b, S∪V ⊇ B} u^S/e_b(S∪V).
(1) Para b = 1 se verifica la fórmula explícita del transporte V → V − x + {1} (PRUEBA §3) y que reproduce ν_L exactamente.
(2) Para b >= 2 se testea con PL si ν_L domina a ν_R en el orden de Gale de los (m−b)-subconjuntos."""
import itertools, math, sys
import numpy as np
from scipy.optimize import linprog

def eb(u, T, b):
    return sum(math.prod(u[i] for i in s) for s in itertools.combinations(sorted(T), b))

def medidas(u, c, b, m):
    N = list(itertools.combinations(range(c), m - b)); B = set(range(b)); eC = eb(u, range(c), b)
    nuR = np.array([eb(u, [i for i in range(c) if i not in V], b) / eC for V in N])
    nuL = np.zeros(len(N))
    for t, V in enumerate(N):
        resto = [i for i in range(c) if i not in V]
        for S in itertools.combinations(resto, b):
            T = set(S) | set(V)
            if B <= T: nuL[t] += math.prod(u[i] for i in S) / eb(u, T, b)
    return N, nuL, nuR

def factible(u, c, b, m):
    N, nuL, nuR = medidas(u, c, b, m); idx = {V: t for t, V in enumerate(N)}; E = []
    for t, V in enumerate(N):
        for x in V:
            for y in range(c):
                if y < x and y not in V: E.append((t, idx[tuple(sorted(set(V) - {x} | {y}))]))
    Aeq = np.zeros((len(N), len(E)))
    for j, (p, q) in enumerate(E): Aeq[p, j] -= 1; Aeq[q, j] += 1
    res = linprog(np.zeros(len(E)), A_eq=Aeq, b_eq=nuL - nuR, bounds=(0, None), method="highs")
    return res.status == 0

def transporte_b1(u, c, m):
    """Flujo explícito b = 1: desde V ∌ 1 hacia V − x + {1}, monto u_x Σ_{s∉V∪{1}} u_s/(U(u(V)+u_1))."""
    N, nuL, nuR = medidas(u, c, 1, m); idx = {V: t for t, V in enumerate(N)}; U = sum(u)
    bal = nuR.copy()
    for V in N:
        if 0 in V: continue
        uV = sum(u[i] for i in V); fuera = sum(u[s] for s in range(1, c) if s not in V)
        for x in V:
            f = u[x] * fuera / (U * (uV + u[0]))
            bal[idx[V]] -= f; bal[idx[tuple(sorted(set(V) - {x} | {0}))]] += f
    return np.max(np.abs(bal - nuL))

if __name__ == "__main__":
    rng = np.random.default_rng(0); cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    err = 0
    for c in range(3, cmax + 1):
        for m in range(2, c):
            for t in range(20):
                u = sorted(np.exp(rng.exponential(rng.choice([0.3, 1, 3]), c)), reverse=True)
                err = max(err, transporte_b1(u, c, m))
    print(f"(1) b = 1: error máx. del transporte explícito = {err:.2e}")
    for c in range(3, cmax + 1):
        for b in range(2, c):
            for m in range(b + 1, c):
                malos = 0; n = 30
                for t in range(n):
                    u = sorted(np.exp(rng.exponential(rng.choice([0.3, 1, 3]), c)), reverse=True)
                    if not factible(u, c, b, m): malos += 1
                print(f"(2) c={c} b={b} k={c-m}: infactible en {malos}/{n}", flush=True)
