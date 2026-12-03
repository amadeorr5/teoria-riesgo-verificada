"""Proyecto 13, exp01: búsqueda numérica de min ||p*q - u||_1 (Metya–Mukherjee, Conj. 4.7).
LP alternados (p fijo -> LP en q; q fijo -> LP en p) con perturbaciones (basin hopping) y
arranques estructurados (soportes ralos de p). Compara con 1/(2n-1)."""
import numpy as np, sys
from scipy.optimize import linprog

def lp_q(p, n):
    # min sum e  s.t. -e <= Pq - u <= e, q in simplex. vars: q (n), e (2n-1)
    m = 2*n-1; u = np.full(m, 1/m)
    P = np.zeros((m, n))
    for j in range(n):
        P[j:j+n, j] = p
    c = np.r_[np.zeros(n), np.ones(m)]
    A = np.block([[P, -np.eye(m)], [-P, -np.eye(m)]])
    b = np.r_[u, -u]
    Aeq = np.r_[np.ones(n), np.zeros(m)][None, :]
    r = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1], bounds=[(0, None)]*(n+m), method='highs')
    return r.fun, r.x[:n]

def alterna(p, n, it=40):
    best = None
    for _ in range(it):
        v, q = lp_q(p, n)
        v2, p2 = lp_q(q, n)   # simétrico: p*q = q*p
        if best is not None and v2 > best - 1e-13:
            break
        best, p = v2, p2
    return best, p

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
for n in range(3, N+1):
    obj = 1/(2*n-1); mejor = np.inf; pbest = None
    for k in range(150):
        if k % 3 == 0:
            p = rng.dirichlet(np.full(n, 0.3))
        elif k % 3 == 1:
            s = rng.choice(n, size=int(rng.integers(2, min(n, 4)+1)), replace=False)
            p = np.zeros(n); p[s] = rng.dirichlet(np.ones(len(s)))
        else:
            p = rng.dirichlet(np.ones(n))
        v, p = alterna(p, n)
        for _ in range(8):   # basin hopping
            pp = np.abs(p + rng.normal(0, 0.05, n)); pp /= pp.sum()
            v2, pp = alterna(pp, n)
            if v2 < v: v, p = v2, pp
        if v < mejor: mejor, pbest = v, p
    print(f"n={n:2d}  min hallado={mejor:.10f}  1/(2n-1)={obj:.10f}  cociente={mejor/obj:.6f}  p*={np.round(pbest,4)}", flush=True)
