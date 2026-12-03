"""exp04 (c < 0: sin la restricción de JM, sólo marginales iguales): como exp02 pero para grillas más grandes (n = 4), con planos de corte.
- Restricciones NA de X: (2,2) por enumeración de superiores de vals^2; (1,3) por oráculo
  exacto (umbral en X_i y clausura de peso máximo en vals^3 vía PL totalmente unimodular).
  Se agregan perezosamente las violadas o casi activas.
- Objetivo: máximo suave (log-sum-exp, τ) de las covarianzas (2,2) del simetrizado X^Π
  (las (1,3) de X^Π son ≤ 0 automáticamente si X es NA: Prop. para n ≤ 3 de la fuente).
uso: exp04_cortes.py vals c inicios semilla"""
import sys, numpy as np
from itertools import product, permutations
from scipy.optimize import minimize, linprog
from na import superiores

vals = tuple(int(v) for v in sys.argv[1].split(',')); c = int(sys.argv[2])
T = int(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]))
DELTA = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0  # margen: se exige cov(X) <= -DELTA
RONDAS = int(sys.argv[6]) if len(sys.argv) > 6 else 25
n = 4; k = len(vals)
pts = [x for x in product(vals, repeat=n) if c < 0 or sum(x) == c]; N = len(pts)
idx = {x: i for i, x in enumerate(pts)}
U2 = [U for U in superiores(vals, 2) if 0 < len(U) < k * k]
# matrices (2,2): para A = (i,j), B = complemento
pares22 = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
def ind(A, Us):
    return np.array([[1.0 if tuple(x[i] for i in A) in U else 0. for x in pts] for U in Us])
M22 = [(ind(A, U2), ind(B, U2)) for A, B in pares22]
# simetrización
S = np.zeros((N, N)); perms = list(permutations(range(n)))
for x in pts:
    for pi in perms:
        S[idx[tuple(x[s] for s in pi)], idx[x]] += 1 / 24
filas = [np.ones(N)] + [np.array([(x[i] == v) - (x[0] == v) for x in pts], float) for i in range(1, n) for v in vals[:-1]]
Aeq = np.array(filas); beq = np.zeros(len(filas)); beq[0] = 1
# grilla vals^3 y sus relaciones de cubrimiento (para el oráculo de clausura)
g3 = list(product(vals, repeat=3)); i3 = {b: j for j, b in enumerate(g3)}
cub = []
for b in g3:
    for j in range(3):
        if b[j] != vals[-1]:
            b2 = list(b); b2[j] = vals[vals.index(b[j]) + 1]; cub.append((i3[b], i3[tuple(b2)]))
Acub = np.zeros((len(cub), len(g3)))
for r, (lo, hi) in enumerate(cub): Acub[r, lo] = 1; Acub[r, hi] = -1   # z_lo - z_hi <= 0

def cov22_all(p):
    out = []
    for Am, Bm in M22:
        a, b = Am @ p, Bm @ p
        out.append(((Am * p) @ Bm.T - np.outer(a, b)).ravel())
    return np.concatenate(out)

def oraculo13(p):
    """lista de (i, t, Vmask, valor) con la peor V para cada umbral."""
    res = []
    for i in range(n):
        B = [j for j in range(n) if j != i]
        for t in vals[1:]:
            u = np.array([1.0 if x[i] >= t else 0. for x in pts])
            PU = u @ p
            w = np.zeros(len(g3))
            for x, px in zip(pts, p):
                b = i3[tuple(x[j] for j in B)]
                w[b] += px * ((x[i] >= t) - PU)
            r = linprog(-w, A_ub=Acub, b_ub=np.zeros(len(cub)), bounds=[(0, 1)] * len(g3), method='highs')
            z = np.round(r.x)
            res.append((i, t, z, w @ z))
    return res

def restr13(i, t, z):
    B = [j for j in range(n) if j != i]
    u = np.array([1.0 if x[i] >= t else 0. for x in pts])
    v = np.array([z[i3[tuple(x[j] for j in B)]] for x in pts])
    L = u * v
    return (lambda p: -(L @ p - (u @ p) * (v @ p)) - DELTA,
            lambda p: -(L - (v @ p) * u - (u @ p) * v))

def jac22(p):
    js = []
    for Am, Bm in M22:
        a, b = Am @ p, Bm @ p
        L = Am[:, None, :] * Bm[None, :, :]
        js.append((L - a[:, None, None] * Bm[None, :, :] - Am[:, None, :] * b[None, :, None]).reshape(-1, N))
    return np.vstack(js)
J22cache = {}
tau = 2e-4
def obj(p):
    q = S @ p; cv = cov22_all(q)
    m = cv.max(); e = np.exp((cv - m) / tau); val = m + tau * np.log(e.sum())
    J = jac22(q) @ S
    return -val, -(e / e.sum()) @ J

mejor = (-1, None)
for t0 in range(T):
    p = rng.dirichlet(np.ones(N) * 0.3)
    activas = []
    for ronda in range(RONDAS):
        cons = [{'type': 'eq', 'fun': lambda p: Aeq @ p - beq, 'jac': lambda p: Aeq},
                {'type': 'ineq', 'fun': lambda p: -cov22_all(p) - DELTA, 'jac': lambda p: -jac22(p)}]
        for f, df in activas:
            cons.append({'type': 'ineq', 'fun': f, 'jac': df})
        r = minimize(obj, p, jac=True, method='SLSQP', bounds=[(0, 1)] * N, constraints=cons,
                     options={'maxiter': 400, 'ftol': 1e-13})
        p = np.clip(r.x, 0, None); p /= p.sum()
        nuevas = [(i, t, z) for i, t, z, v in oraculo13(p) if v > -DELTA + 1e-11]
        if not nuevas: break
        activas += [restr13(i, t, z) for i, t, z in nuevas]
    v22 = cov22_all(p).max(); v13 = max(v for *_, v in oraculo13(p)); eq = np.abs(Aeq @ p - beq).max()
    sym = cov22_all(S @ p).max()
    print(f"inicio {t0}: X: max cov (2,2) {v22:.2e}, (1,3) {v13:.2e}, |eq| {eq:.1e}; X^Π: max cov (2,2) {sym:.4e}", flush=True)
    if max(v22, v13, eq) < 1e-10 and sym > mejor[0]:
        mejor = (sym, p.copy())
print(f"vals={vals} c={c} N={N}: mejor max Cov(X^Π) con X NA = {mejor[0]:.4e}")
if mejor[1] is not None:
    np.save(f"exp04_mejor_{'-'.join(map(str,vals))}_c{c}.npy", mejor[1])
