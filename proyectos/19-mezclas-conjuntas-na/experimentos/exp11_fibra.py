"""exp11: fibra intercambiable de una marginal F (n = 4, suma c): mezclas w de las leyes uniformes en las
órbitas de los multiconjuntos de suma c, con marginal F. ¿Hay algún punto NA?
Para una ley intercambiable basta mirar A = {1} (umbral) contra B = {2,3,4} (oráculo de clausura exacto
por PL) y A = {1,2} contra B = {3,4} (enumeración). Se minimiza la peor covarianza en coordenadas de la
fibra con Nelder–Mead desde muchos arranques (coma flotante).
uso: exp11_fibra.py vals c 'm0,m1,...' inicios semilla"""
import sys, numpy as np, itertools
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
from na import orbita, superiores
vals = tuple(int(v) for v in sys.argv[1].split(',')); c = int(sys.argv[2]); k = len(vals)
F = np.array([float(eval(m)) for m in sys.argv[3].split(',')]); T = int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
multis = sorted({tuple(sorted(x)) for x in itertools.product(vals, repeat=4) if sum(x) == c})
pts = [x for x in itertools.product(vals, repeat=4) if sum(x) == c]; idx = {x: i for i, x in enumerate(pts)}
O = np.zeros((len(multis), len(pts)))
for r_, m in enumerate(multis):
    for x, w in orbita(m).items(): O[r_, idx[x]] += float(w)
E = np.array([[m.count(v) / 4 for m in multis] for v in vals])
Aeq = np.vstack([E, np.ones(len(multis))]); beq = np.concatenate([F, [1]])
U2 = [U for U in superiores(vals, 2) if 0 < len(U) < k * k]
Am = np.array([[1.0 if (x[0], x[1]) in U else 0. for x in pts] for U in U2])
Bm = np.array([[1.0 if (x[2], x[3]) in U else 0. for x in pts] for U in U2])
g3 = list(itertools.product(vals, repeat=3)); i3 = {b: j for j, b in enumerate(g3)}
cub = [(i3[b], i3[b[:j] + (vals[vals.index(b[j]) + 1],) + b[j + 1:]]) for b in g3 for j in range(3) if b[j] != vals[-1]]
Ac = np.zeros((len(cub), len(g3)))
for r_, (lo, hi) in enumerate(cub): Ac[r_, lo] = 1; Ac[r_, hi] = -1
bi = np.array([i3[x[1:]] for x in pts])
def max_cov(p):
    C = (Am * p) @ Bm.T - np.outer(Am @ p, Bm @ p); m = C.max()
    for t in vals[1:]:
        u = np.array([1.0 if x[0] >= t else 0. for x in pts]); PU = u @ p
        w = np.zeros(len(g3)); np.add.at(w, bi, p * (u - PU))
        r = linprog(-w, A_ub=Ac, b_ub=np.zeros(len(cub)), bounds=[(0, 1)] * len(g3), method='highs')
        m = max(m, -r.fun)
    return m
print("órbitas:", len(multis))
r0 = linprog(np.zeros(len(multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(multis))
print("fibra no vacía:", r0.status == 0)
N0 = null_space(Aeq); print("dimensión de la fibra:", N0.shape[1])
def pesos(z, w0): return w0 + N0 @ z
best = (np.inf, None)
for t in range(T):
    r1 = linprog(rng.normal(size=len(multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(multis))
    r2 = linprog(rng.normal(size=len(multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(multis))
    lam = rng.random(); w0 = lam * r1.x + (1 - lam) * r2.x
    def f(z):
        w = pesos(z, w0)
        if w.min() < -1e-12: return 1 + 10 * (-w.min())
        return max_cov(np.clip(w, 0, None) @ O)
    v0 = f(np.zeros(N0.shape[1]))
    res = minimize(f, np.zeros(N0.shape[1]), method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-12, 'maxiter': 600})
    w = pesos(res.x, w0)
    if res.fun < best[0]: best = (res.fun, w)
    print(f"arranque {t}: inicial {v0:.4e} -> {res.fun:.4e}", flush=True)
print("mínimo de la peor covarianza en la fibra:", best[0])
print("pesos:", {str(m): round(float(x), 6) for m, x in zip(multis, best[1])})
