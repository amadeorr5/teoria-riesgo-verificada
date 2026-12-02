"""Experimento 55 (intentos 36-37): K3 vía Σ-contramonotonía.
(a) Enumeración exhaustiva de pares (x, y) en {0..3}^n con S(y) >= 4, S(x) <= 2 que cumplen Σ-CM
    ( d_I = S_I(y) - S_I(x) no está en (0, S(y)-S(x)) para todo I ) y la regla d=1 del Lema 4.
    Se listan módulo permutación de coordenadas (sólo importan las coordenadas donde x o y son no nulas).
(b) MILP: ¿existe ALGUNA ley Σ-CM en {0..3}^n con marginales decrecientes, T >= 1+eps, mu <= 3-eps,
    y masa >= eps en {S >= 4}?  Variables: pi_x >= 0, z_x binaria (pi_x <= z_x), z_x + z_y <= 1 si (x,y) no es Σ-CM.
    Las marginales son libres (sólo se exige que sean decrecientes)."""
import itertools, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

def sigma_ok(x, y):
    n = len(x); D = sum(y) - sum(x)
    if D < 0: x, y, D = y, x, -D
    delta = [b - a for a, b in zip(x, y)]
    sums = {0}
    for d in delta: sums |= {s + d for s in sums}
    return all(not (0 < s < D) for s in sums)

def regla_d1(x, y):
    """Lema 4: S(x)=1, S(y)>=3 => ningún d_I = 1. (Ya implicado por Σ-CM; se deja como control.)"""
    if sum(x) > sum(y): x, y = y, x
    if sum(x) != 1 or sum(y) < 3: return True
    delta = [b - a for a, b in zip(x, y)]
    sums = {0}
    for d in delta: sums |= {s + d for s in sums}
    return 1 not in sums

def parte_a(nmax=6):
    clases = set()
    for n in range(1, nmax + 1):
        for y in itertools.product(range(4), repeat=n):
            if sum(y) < 4: continue
            for x in itertools.product(range(4), repeat=n):
                if not 1 <= sum(x) <= 2: continue
                if any(a == 0 and b == 0 for a, b in zip(x, y)): continue  # coordenadas muertas: n mínimo
                if sigma_ok(x, y) and regla_d1(x, y):
                    clases.add((tuple(sorted(zip(x, y), reverse=True))))
    return sorted(clases, key=lambda c: (sum(b for a, b in c), sum(a for a, b in c), c))

def parte_b(n, eps=1e-3, tlim=600):
    P = list(itertools.product(range(4), repeat=n)); N = len(P)
    S = np.array([sum(p) for p in P])
    malos = [(a, b) for a in range(N) for b in range(a + 1, N) if not sigma_ok(P[a], P[b])]
    # variables: pi (N), z (N)
    nv = 2 * N; filas = []; lo = []; hi = []
    A = lil_matrix((N + len(malos) + 3 + 1 + 3 * n, nv)); r = 0
    for a in range(N):  # pi_a - z_a <= 0
        A[r, a] = 1; A[r, N + a] = -1; lo.append(-np.inf); hi.append(0); r += 1
    for a, b in malos:
        A[r, N + a] = 1; A[r, N + b] = 1; lo.append(-np.inf); hi.append(1); r += 1
    for a in range(N): A[r, a] = 1
    lo.append(1); hi.append(1); r += 1                        # masa total 1
    for a in range(N): A[r, a] = S[a]
    lo.append(-np.inf); hi.append(3 - eps); r += 1            # mu <= 3 - eps
    for a in range(N): A[r, a] = sum(1 for v in P[a] if v >= 1)
    lo.append(1 + eps); hi.append(np.inf); r += 1             # T >= 1 + eps
    for a in range(N):
        if S[a] >= 4: A[r, a] = 1
    lo.append(eps); hi.append(np.inf); r += 1                 # P(S >= 4) >= eps
    for i in range(n):
        for v in range(3):                                   # p_i(v) - p_i(v+1) >= 0
            for a in range(N):
                if P[a][i] == v: A[r, a] += 1
                if P[a][i] == v + 1: A[r, a] -= 1
            lo.append(0); hi.append(np.inf); r += 1
    A = A[:r].tocsr()
    c = np.zeros(nv)
    for a in range(N): c[a] = -1.0 if S[a] >= 4 else 0.0     # maximiza P(S>=4)
    integ = np.r_[np.zeros(N), np.ones(N)]
    res = milp(c, constraints=LinearConstraint(A, lo, hi), integrality=integ,
               bounds=Bounds(np.zeros(nv), np.ones(nv)), options={"time_limit": tlim, "disp": False})
    if res.x is None: return res.status, res.message, None
    pi = res.x[:N]
    sop = [(P[a], round(pi[a], 4)) for a in range(N) if pi[a] > 1e-7]
    return res.status, res.message, sop

if __name__ == "__main__":
    if "a" in sys.argv[1:]:
        cl = parte_a(int(sys.argv[2]) if len(sys.argv) > 2 else 6)
        print(len(cl), "clases de pares (x_i, y_i) por coordenada:")
        for c in cl: print("  S(x)=%d S(y)=%d  " % (sum(a for a, b in c), sum(b for a, b in c)), c)
    if "b" in sys.argv[1:]:
        for n in map(int, sys.argv[sys.argv.index("b") + 1:]):
            st, msg, sop = parte_b(n)
            print("n =", n, "status", st, msg)
            if sop:
                for p, w in sop: print("   ", p, sum(p), w)
