"""NOTA (03/12/2026): los "infactible" del PL primal son ruido numérico; el chequeo válido es el dual de exp06.
exp03: ¿domina estocásticamente la medida del lado izquierdo a la del derecho?
Descomposición: P_T = Σ_{S⊂T,|S|=b} u^S·A(S)·Π(T∖S), con A(S) = perm(β_1..β_b sobre S), β = α − 1 >= 0 (β_b = 0),
Π(V) = perm(α_{b+1..m} sobre V). Entonces L = Σ ν_L(S,V) A(S)Π(V) y R = Σ ν_R(S,V) A(S)Π(V) sobre pares disjuntos
(|S| = b, |V| = m−b), con
  ν_R(S,V) = u^S/e_b(C),   ν_L(S,V) = u^S/e_b(S∪V) si S∪V ⊇ B, y 0 si no.   (masas totales iguales: C(c−b, m−b))
A·Π es creciente bajo "mejoras": cambiar un elemento de S (o de V) por uno de fuera de S∪V con u mayor.
Si ν_L domina a ν_R en ese orden (transporte sólo hacia arriba, Strassen), la desigualdad clave vale para todo α.
Se testea la factibilidad del transporte con un PL, para u al azar."""
import itertools, math, sys
import numpy as np
from scipy.optimize import linprog

def nodos(c, b, m):
    out = []
    for S in itertools.combinations(range(c), b):
        resto = [i for i in range(c) if i not in S]
        for V in itertools.combinations(resto, m - b):
            out.append((S, V))
    return out

def medidas(u, c, b, m, N):
    B = set(range(b)); eC = sum(math.prod(u[i] for i in s) for s in itertools.combinations(range(c), b))
    nuR = np.array([math.prod(u[i] for i in S) / eC for S, V in N])
    nuL = np.zeros(len(N))
    for t, (S, V) in enumerate(N):
        T = set(S) | set(V)
        if B <= T:
            eT = sum(math.prod(u[i] for i in s) for s in itertools.combinations(sorted(T), b))
            nuL[t] = math.prod(u[i] for i in S) / eT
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

def factible(u, c, b, m):
    N = nodos(c, b, m); nuL, nuR = medidas(u, c, b, m, N); E = aristas(c, N)
    n, e = len(N), len(E)
    Aeq = np.zeros((n, e))
    for j, (p, q) in enumerate(E): Aeq[p, j] -= 1; Aeq[q, j] += 1
    # nuR + entrada − salida = nuL
    res = linprog(np.zeros(e), A_eq=Aeq, b_eq=nuL - nuR, bounds=(0, None), method="highs")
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
