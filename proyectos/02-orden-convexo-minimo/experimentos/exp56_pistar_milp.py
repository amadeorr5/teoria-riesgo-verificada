"""Experimento 56 (intento 37): ¿puede pi* (mínimo de E S^2 entre los acoplamientos que alcanzan m_2) poner masa en S >= 4,
con pmf decrecientes en {0..3}, T > 1, mu < 3?  MILP sobre marginales LIBRES (sólo decrecientes):
  pi_x <= z_x;   holgura complementaria de las dos etapas (big-M):
  etapa 1:  sum_i u_i(x_i) <= f2(S(x)) para todo x;   >= f2(S(x)) - M(1 - z_x)
  etapa 2:  sum_i w_i(x_i) - lam f2(S(x)) <= S(x)^2;  >= S(x)^2 - M(1 - z_x),   lam >= 0
(dualidad LP: pi es óptimo lexicográfico (f2, luego S^2) sii existen u, w, lam así).
Toda solución encontrada se valida después con LP directo sobre esas marginales."""
import itertools, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
from scipy.sparse import lil_matrix

def resolver(n, eps=1e-3, B=60.0, LAM=20.0, M=None, tlim=900, mu_max=None, decrec=True, usarT=True, bajo=None):
    P = list(itertools.product(range(4), repeat=n)); N = len(P)
    S = np.array([sum(p) for p in P]); f2 = np.maximum(S - 2, 0).astype(float); s2 = (S ** 2).astype(float)
    if M is None: M = 2 * n * B + LAM * f2.max() + s2.max() + 10
    # variables: pi(N) z(N) u(4n) w(4n) lam(1)
    iu = 2 * N; iw = iu + 4 * n; il = iw + 4 * n; nv = il + 1
    nfil = N + 4 * N + 4 + 6 * n + 6
    A = lil_matrix((nfil, nv)); lo = []; hi = []; r = 0
    def fila(): nonlocal r; r += 1; return r - 1
    for a in range(N):
        k = fila(); A[k, a] = 1; A[k, N + a] = -1; lo.append(-np.inf); hi.append(0)
        k = fila()
        for i, v in enumerate(P[a]): A[k, iu + 4 * i + v] += 1
        lo.append(-np.inf); hi.append(f2[a])
        k = fila()
        for i, v in enumerate(P[a]): A[k, iu + 4 * i + v] += 1
        A[k, N + a] = -M; lo.append(f2[a] - M); hi.append(np.inf)
        k = fila()
        for i, v in enumerate(P[a]): A[k, iw + 4 * i + v] += 1
        A[k, il] = -f2[a]; lo.append(-np.inf); hi.append(s2[a])
        k = fila()
        for i, v in enumerate(P[a]): A[k, iw + 4 * i + v] += 1
        A[k, il] = -f2[a]; A[k, N + a] = -M; lo.append(s2[a] - M); hi.append(np.inf)
    k = fila()
    for a in range(N): A[k, a] = 1
    lo.append(1); hi.append(1)
    k = fila()
    for a in range(N): A[k, a] = S[a]
    lo.append(-np.inf); hi.append(3 - eps if mu_max is None else mu_max)
    if bajo is not None:  # exige P(S <= bajo) >= eps (en lugar de, o además de, mu < 3)
        k = fila()
        for a in range(N):
            if S[a] <= bajo: A[k, a] = 1
        lo.append(eps); hi.append(np.inf)
    k = fila()
    for a in range(N): A[k, a] = sum(1 for v in P[a] if v >= 1)
    lo.append(1 + eps if usarT else -np.inf); hi.append(np.inf)
    k = fila()
    for a in range(N):
        if S[a] >= 4: A[k, a] = 1
    lo.append(eps); hi.append(np.inf)
    pares = [(0, 1), (1, 2), (2, 3)] if decrec is True else ([] if decrec is False else decrec)  # decrec puede ser lista de (v, w): p(v) >= p(w)
    for i in range(n):
        for v, w in pares:
            k = fila()
            for a in range(N):
                if P[a][i] == v: A[k, a] += 1
                if P[a][i] == w: A[k, a] -= 1
            lo.append(0); hi.append(np.inf)
    A = A[:r].tocsr()
    c = np.zeros(nv); c[:N] = -(S >= 4).astype(float)
    integ = np.zeros(nv); integ[N:2 * N] = 1
    lb = np.r_[np.zeros(2 * N), -B * np.ones(8 * n), 0.0]; ub = np.r_[np.ones(2 * N), B * np.ones(8 * n), LAM]
    res = milp(c, constraints=LinearConstraint(A, lo, hi), integrality=integ, bounds=Bounds(lb, ub),
               options={"time_limit": tlim, "disp": False})
    if res.x is None: return res.status, res.message, None, None
    pi = res.x[:N]
    margs = [[sum(pi[a] for a in range(N) if P[a][i] == v) for v in range(4)] for i in range(n)]
    return res.status, res.message, [(P[a], pi[a]) for a in range(N) if pi[a] > 1e-7], margs

def validar(margs):
    """LP directo: m2, min E S^2 en Pi_2, y max P(S>=4) en el conjunto de pi*."""
    n = len(margs); P = list(itertools.product(range(4), repeat=n)); N = len(P)
    S = np.array([sum(p) for p in P]); f2 = np.maximum(S - 2, 0).astype(float)
    Aeq = []; beq = []
    for i in range(n):
        for v in range(4):
            Aeq.append([1.0 if p[i] == v else 0.0 for p in P]); beq.append(margs[i][v])
    Aeq = np.array(Aeq); beq = np.array(beq)
    r1 = linprog(f2, A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs"); m2 = r1.fun
    r2 = linprog((S ** 2).astype(float), A_ub=[f2], b_ub=[m2 + 1e-9], A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    r3 = linprog(-(S >= 4).astype(float), A_ub=[f2, (S ** 2).astype(float)], b_ub=[m2 + 1e-9, r2.fun + 1e-8],
                 A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    ok = (S >= 1) & (S <= 3)
    r4 = linprog(f2[ok], A_eq=Aeq[:, ok], b_eq=beq, bounds=(0, None), method="highs")
    k3 = r4.status == 0 and abs(r4.fun - m2) < 1e-8
    return m2, r2.fun, -r3.fun, k3

if __name__ == "__main__":
    for n in map(int, sys.argv[1:]):
        st, msg, sop, margs = resolver(n)
        print("n =", n, "status", st, msg)
        if sop:
            for p, w in sop: print("   ", p, sum(p), round(w, 5))
            print("   marginales:", [[round(v, 4) for v in m] for m in margs])
            print("   validación (m2, min ES2, max P(S>=4) en pi*, K3):", validar(margs))
