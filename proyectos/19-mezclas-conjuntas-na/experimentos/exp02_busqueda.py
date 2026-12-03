"""exp02: búsqueda de una JM NA X (n = 4, valores en vals, suma c, marginales iguales) cuyo
simetrizado X^Π NO sea NA. Por la Prop. (n ≤ 3) de la fuente, en X^Π sólo pueden fallar las
biparticiones de tipo (2,2); por simetría basta A = {1,2}, B = {3,4}.
Para cada par (U, V) de superiores de vals^2, SLSQP maximiza Cov_{U,V}(X^Π) sujeto a
JM + marginales iguales + todas las desigualdades NA de X (cuadráticas)."""
import sys, numpy as np
from itertools import product, permutations
from scipy.optimize import minimize
from na import superiores, biparticiones

vals = tuple(int(v) for v in sys.argv[1].split(','))
c = int(sys.argv[2]); inicios = int(sys.argv[3]) if len(sys.argv) > 3 else 3
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 0)
n = 4
pts = [x for x in product(vals, repeat=n) if sum(x) == c]
N = len(pts); idx = {x: i for i, x in enumerate(pts)}

def bloques():
    out = []; vistos = set()
    for A, B in biparticiones(n):
        key = tuple(sorted([A, B]))
        if key in vistos: continue
        vistos.add(key)
        UA = [U for U in superiores(vals, len(A)) if 0 < len(U) < len(vals) ** len(A)]
        UB = [U for U in superiores(vals, len(B)) if 0 < len(U) < len(vals) ** len(B)]
        Am = np.array([[1.0 if tuple(x[i] for i in A) in U else 0. for x in pts] for U in UA])
        Bm = np.array([[1.0 if tuple(x[i] for i in B) in V else 0. for x in pts] for V in UB])
        out.append((A, B, UA, UB, Am, Bm))
    return out
BL = bloques()

def g_all(p):
    gs, js = [], []
    for A, B, UA, UB, Am, Bm in BL:
        a, b = Am @ p, Bm @ p
        L = (Am[:, None, :] * Bm[None, :, :])  # nU x nV x N
        g = L @ p - np.outer(a, b)
        J = L - a[:, None, None] * Bm[None, :, :] - Am[:, None, :] * b[None, :, None]
        gs.append(g.ravel()); js.append(J.reshape(-1, N))
    return np.concatenate(gs), np.vstack(js)

# simetrización como matriz lineal
S = np.zeros((N, N))
perms = list(permutations(range(n)))
for x in pts:
    for pi in perms:
        S[idx[tuple(x[s] for s in pi)], idx[x]] += 1 / len(perms)
# restricciones lineales: suma 1, marginales iguales a la de X_1
filas = [np.ones(N)]
for i in range(1, n):
    for v in vals[:-1]:
        filas.append(np.array([(x[i] == v) - (x[0] == v) for x in pts], float))
Aeq = np.array(filas); beq = np.zeros(len(filas)); beq[0] = 1

A0, B0, UA0, UB0, Am0, Bm0 = [b for b in BL if b[0] == (0, 1) and b[1] == (2, 3)][0]
mejor = (-1, None)
for iu in range(len(UA0)):
    for iv in range(len(UB0)):
        au, bv = Am0[iu], Bm0[iv]; L = au * bv
        def f(p):
            q = S @ p; return -(L @ q - (au @ q) * (bv @ q))
        def df(p):
            q = S @ p; return -((L - (bv @ q) * au - (au @ q) * bv) @ S)
        for t in range(inicios):
            p0 = rng.dirichlet(np.ones(N) * 0.5)
            res = minimize(f, p0, jac=df, method='SLSQP', bounds=[(0, 1)] * N,
                           constraints=[{'type': 'eq', 'fun': lambda p: Aeq @ p - beq, 'jac': lambda p: Aeq},
                                        {'type': 'ineq', 'fun': lambda p: -g_all(p)[0], 'jac': lambda p: -g_all(p)[1]}],
                           options={'maxiter': 300, 'ftol': 1e-14})
            p = res.x
            viol = max(g_all(p)[0].max(), np.abs(Aeq @ p - beq).max(), -p.min())
            val = -f(p)
            if viol < 1e-10 and val > mejor[0]:
                mejor = (val, p.copy(), iu, iv)
print(f"vals={vals} c={c} N={N}: max Cov(X^Π) con X NA = {mejor[0]:.3e}")
if mejor[1] is not None and mejor[0] > 1e-9:
    p = mejor[1]
    print("U =", sorted(UA0[mejor[2]]), " V =", sorted(UB0[mejor[3]]))
    for x, w in zip(pts, p):
        if w > 1e-9: print(x, round(w, 6))
    np.save(f"exp02_cand_{'-'.join(map(str,vals))}_c{c}.npy", p)
