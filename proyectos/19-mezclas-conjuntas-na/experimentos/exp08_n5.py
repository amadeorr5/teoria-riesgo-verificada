"""exp08: n general (pensado para n = 5), valores vals, suma c. Busca X JM NA con marginales iguales
cuyo simetrizado X^Π no sea NA, maximizando (máximo suave) las covarianzas de X^Π del tipo
(a, n−a) indicado (A = {0..a−1}). Restricciones NA de X por planos de corte con oráculo exacto:
para cada bipartición (A, B), |A| <= |B|, se enumeran los superiores U de la grilla de X_A y la mejor
V sale de un PL de clausura (totalmente unimodular) en la grilla de X_B.
uso: exp08_n5.py n vals c a[:b] inicios semilla [rondas masa_min objetivo]  (a:b = test sobre A = {0..a-1}, B = {a..a+b-1})"""
import sys, numpy as np
from itertools import product, permutations, combinations
from scipy.optimize import minimize, linprog
from na import superiores

n = int(sys.argv[1]); vals = tuple(int(v) for v in sys.argv[2].split(',')); c = int(sys.argv[3])
aT, bT = (int(t) for t in sys.argv[4].split(':')) if ':' in sys.argv[4] else (int(sys.argv[4]), None); T = int(sys.argv[5]); rng = np.random.default_rng(int(sys.argv[6]))
RONDAS = int(sys.argv[7]) if len(sys.argv) > 7 else 40
MINMASA = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
OBJETIVO = sys.argv[9] if len(sys.argv) > 9 else 'suave'  # 'suave' (máximo suave) o 'azar' (un par (U,V) al azar por inicio)  # masa mínima de F en cada valor (evita óptimos degenerados)
k = len(vals)
pts = [x for x in product(vals, repeat=n) if c < 0 or sum(x) == c]; N = len(pts)
idx = {x: i for i, x in enumerate(pts)}
bips = []
for r in range(1, n // 2 + 1):
    for A in combinations(range(n), r):
        B = tuple(i for i in range(n) if i not in A)
        if r == n - r and A > B: continue
        bips.append((A, B))
def grilla_cub(d):
    g = list(product(vals, repeat=d)); ig = {b: j for j, b in enumerate(g)}; cub = []
    for b in g:
        for j in range(d):
            if b[j] != vals[-1]:
                b2 = list(b); b2[j] = vals[vals.index(b[j]) + 1]; cub.append((ig[b], ig[tuple(b2)]))
    Ac = np.zeros((len(cub), len(g)))
    for r_, (lo, hi) in enumerate(cub): Ac[r_, lo] = 1; Ac[r_, hi] = -1
    return g, ig, Ac
GC = {d: grilla_cub(d) for d in range(1, n)}
UPS = {d: [U for U in superiores(vals, d) if 0 < len(U) < k ** d] for d in range(1, n // 2 + 1)}
pre = []
for A, B in bips:
    g, ig, Ac = GC[len(B)]
    um = np.array([[1.0 if tuple(x[i] for i in A) in U else 0. for x in pts] for U in UPS[len(A)]])
    bi = np.array([ig[tuple(x[i] for i in B)] for x in pts])
    pre.append((A, B, um, bi, g, Ac))

def oraculo(p, tol):
    out = []
    for A, B, um, bi, g, Ac in pre:
        for iu in range(um.shape[0]):
            u = um[iu]; PU = u @ p
            if PU < 1e-15 or PU > 1 - 1e-15: continue
            w = np.zeros(len(g)); np.add.at(w, bi, p * (u - PU))
            r = linprog(-w, A_ub=Ac, b_ub=np.zeros(Ac.shape[0]), bounds=[(0, 1)] * len(g), method='highs')
            z = np.round(r.x); val = w @ z
            if val > tol:
                out.append((u, z[bi], val))
    return out

def cov_fn(u, v):
    L = u * v
    return (lambda p: -(L @ p - (u @ p) * (v @ p)), lambda p: -(L - (v @ p) * u - (u @ p) * v))

# objetivo: covarianzas de X^Π para A = {0..aT-1}, B = resto, U y V superiores enumerados
S = np.zeros((N, N)); perms = list(permutations(range(n)))
for x in pts:
    for pi in perms:
        S[idx[tuple(x[s] for s in pi)], idx[x]] += 1 / len(perms)
A0 = tuple(range(aT)); B0 = tuple(range(aT, n)) if bT is None else tuple(range(aT, aT + bT))
if OBJETIVO == 'mecanismo':  # sólo ortantes {y >= t} (evita enumerar todos los superiores de grillas grandes)
    UA0 = [frozenset(y for y in product(vals, repeat=len(A0)) if min(y) >= t) for t in vals[1:]]
    UB0 = [frozenset(y for y in product(vals, repeat=len(B0)) if min(y) >= t) for t in vals[1:]]
else:
    UA0 = [U for U in superiores(vals, len(A0)) if 0 < len(U) < k ** len(A0)]
    UB0 = [U for U in superiores(vals, len(B0)) if 0 < len(U) < k ** len(B0)]
Am = np.array([[1.0 if tuple(x[i] for i in A0) in U else 0. for x in pts] for U in UA0])
Bm = np.array([[1.0 if tuple(x[i] for i in B0) in U else 0. for x in pts] for U in UB0])
def covsym(q):
    a, b = Am @ q, Bm @ q
    return (Am * q) @ Bm.T - np.outer(a, b)
tau = 2e-4
TGT = None
def obj(p):
    if TGT is not None:
        i, j = TGT; q = S @ p; u, v = Am[i], Bm[j]; L = u * v
        return -(L @ q - (u @ q) * (v @ q)), -((L - (v @ q) * u - (u @ q) * v) @ S)
    q = S @ p; C = covsym(q); m = C.max(); E = np.exp((C - m) / tau); Z = E.sum(); W = E / Z
    a, b = Am @ q, Bm @ q
    # d/dq de C_ij = Am_i*Bm_j - b_j Am_i - a_i Bm_j
    G = np.einsum('ij,in,jn->n', W, Am, Bm) - (W @ b) @ Am - (W.T @ a) @ Bm
    return -(m + tau * np.log(Z)), -(G @ S)

filas = [np.ones(N)] + [np.array([(x[i] == v) - (x[0] == v) for x in pts], float) for i in range(1, n) for v in vals[:-1]]
Mm = np.array([[1.0 if x[0] == v else 0. for x in pts] for v in vals])
Aeq = np.array(filas); beq = np.zeros(len(filas)); beq[0] = 1
mejor = (-1, None)
for t0 in range(T):
    p = rng.dirichlet(np.ones(N) * 0.3); act = []
    if OBJETIVO == 'azar':
        TGT = (int(rng.integers(len(UA0))), int(rng.integers(len(UB0))))
    elif OBJETIVO == 'mecanismo':  # U = esquina superior {(t,t,..)}, V = ortante {x >= s} (el de la Prop. 5)
        t = vals[int(rng.integers(1, k))]; s_ = vals[int(rng.integers(1, k))]
        Uw = frozenset(y for y in product(vals, repeat=len(A0)) if min(y) >= t)
        Vw = frozenset(y for y in product(vals, repeat=len(B0)) if min(y) >= s_)
        TGT = (UA0.index(Uw), UB0.index(Vw))
    for ronda in range(RONDAS):
        cons = [{'type': 'eq', 'fun': lambda p: Aeq @ p - beq, 'jac': lambda p: Aeq},
                {'type': 'ineq', 'fun': lambda p: Mm @ p - MINMASA, 'jac': lambda p: Mm}]
        cons += [{'type': 'ineq', 'fun': f, 'jac': df} for f, df in act]
        r = minimize(obj, p, jac=True, method='SLSQP', bounds=[(0, 1)] * N, constraints=cons,
                     options={'maxiter': 300, 'ftol': 1e-13})
        p = np.clip(r.x, 0, None); p /= p.sum()
        nuevas = oraculo(p, 1e-11)
        if not nuevas: break
        act += [cov_fn(u, v) for u, v, _ in nuevas]
    viol = max([v for *_, v in oraculo(p, -1)] + [0]); eq = np.abs(Aeq @ p - beq).max()
    s = covsym(S @ p).max()
    print(f"inicio {t0}: rondas {ronda+1}, restr {len(act)}; X: viol NA {viol:.2e}, |eq| {eq:.1e}; X^Π ({len(A0)},{len(B0)}): {s:.4e}", flush=True)
    if viol < 1e-10 and eq < 1e-10 and s > mejor[0]: mejor = (s, p.copy())
print(f"n={n} vals={vals} c={c} tipo ({len(A0)},{len(B0)}) N={N}: mejor max Cov(X^Π) con X NA = {mejor[0]:.4e}")
if mejor[1] is not None: np.save(f"exp08_mejor_n{n}_{'-'.join(map(str,vals))}_c{c}_a{aT}.npy", mejor[1])
