"""exp13: compara funciones soporte en el espacio de marginales (n = 4, valores vals, suma c).
  N = {F : existe una JM NA con marginal F},  E = {F : existe una JM NA intercambiable con marginal F}.
E ⊆ N. Si para alguna dirección θ, max_{N} θ·F > max_{E} θ·F, el F que realiza el máximo en N no está en
E: candidato a contraejemplo a la pregunta de Koike–Lin–Wang. Ambos máximos con SLSQP + planos de corte
(oráculo NA exacto por bipartición), varios arranques (coma flotante).
uso: exp13_soporte.py vals c direcciones inicios semilla"""
import sys, numpy as np, itertools
from scipy.optimize import minimize, linprog
from na import superiores, orbita
vals = tuple(int(v) for v in sys.argv[1].split(',')); c = int(sys.argv[2]); D = int(sys.argv[3]); T = int(sys.argv[4])
rng = np.random.default_rng(int(sys.argv[5])); k = len(vals); n = 4
pts = [x for x in itertools.product(vals, repeat=n) if sum(x) == c]; N = len(pts); idx = {x: i for i, x in enumerate(pts)}
bips = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
g3 = list(itertools.product(vals, repeat=3)); i3 = {b: j for j, b in enumerate(g3)}
g2 = list(itertools.product(vals, repeat=2)); i2 = {b: j for j, b in enumerate(g2)}
def cubr(g, ig, d):
    cub = [(ig[b], ig[b[:j] + (vals[vals.index(b[j]) + 1],) + b[j + 1:]]) for b in g for j in range(d) if b[j] != vals[-1]]
    A = np.zeros((len(cub), len(g)))
    for r_, (lo, hi) in enumerate(cub): A[r_, lo] = 1; A[r_, hi] = -1
    return A
AC = {3: (g3, i3, cubr(g3, i3, 3)), 2: (g2, i2, cubr(g2, i2, 2))}
U1 = [frozenset((v,) for v in vals if v >= t) for t in vals[1:]]
U2 = [U for U in superiores(vals, 2) if 0 < len(U) < k * k]
pre = []
for A, B in bips:
    Us = U1 if len(A) == 1 else U2
    um = np.array([[1.0 if tuple(x[i] for i in A) in U else 0. for x in pts] for U in Us])
    g, ig, Ac = AC[len(B)]
    bi = np.array([ig[tuple(x[i] for i in B)] for x in pts]); pre.append((um, bi, g, Ac))
def oraculo(p, tol):
    out = []
    for um, bi, g, Ac in pre:
        for u in um:
            PU = u @ p
            if PU < 1e-13 or PU > 1 - 1e-13: continue
            w = np.zeros(len(g)); np.add.at(w, bi, p * (u - PU))
            r = linprog(-w, A_ub=Ac, b_ub=np.zeros(Ac.shape[0]), bounds=[(0, 1)] * len(g), method='highs')
            z = np.round(r.x)
            if w @ z > tol: out.append((u, z[bi], w @ z))
    return out
def restr(u, v, P):  # covarianza como función de las variables y (p = P y)
    L = u * v
    return (lambda y: -(L @ (P @ y) - (u @ (P @ y)) * (v @ (P @ y))),
            lambda y: -((L - (v @ (P @ y)) * u - (u @ (P @ y)) * v) @ P))
multis = sorted({tuple(sorted(x)) for x in pts})
O = np.zeros((N, len(multis)))
for j, m in enumerate(multis):
    for x, w in orbita(m).items(): O[idx[x], j] += float(w)
M1 = np.array([[1.0 if x[0] == v else 0. for x in pts] for v in vals])  # marginal de X_1
eqN = [np.ones(N)] + [np.array([(x[i] == v) - (x[0] == v) for x in pts], float) for i in range(1, n) for v in vals[:-1]]
def maximo(theta, P, Aeq, beq, T):
    best = (-np.inf, None); nv = P.shape[1]
    for t in range(T):
        y = rng.dirichlet(np.ones(nv) * 0.5); act = []
        for ronda in range(60):
            cons = [{'type': 'eq', 'fun': lambda y: Aeq @ y - beq, 'jac': lambda y: Aeq}] + \
                   [{'type': 'ineq', 'fun': f, 'jac': df} for f, df in act]
            r = minimize(lambda y: (-(theta @ (M1 @ (P @ y))), -(theta @ M1 @ P)), y, jac=True, method='SLSQP',
                         bounds=[(0, 1)] * nv, constraints=cons, options={'maxiter': 300, 'ftol': 1e-14})
            y = np.clip(r.x, 0, None); y /= y.sum()
            nuevas = oraculo(P @ y, 1e-12)
            if not nuevas: break
            act += [restr(u, v, P) for u, v, _ in nuevas]
        p = P @ y; viol = max([v for *_, v in oraculo(p, -1)] + [-1]); eq = np.abs(Aeq @ y - beq).max()
        if viol < 1e-10 and eq < 1e-10 and theta @ (M1 @ p) > best[0]: best = (theta @ (M1 @ p), p)
    return best
AeqN = np.array(eqN); beqN = np.zeros(len(eqN)); beqN[0] = 1
AeqE = np.ones((1, len(multis))); beqE = np.array([1.0])
print(f"n=4 vals={vals} c={c}: {N} puntos, {len(multis)} órbitas", flush=True)
for d in range(D):
    theta = rng.normal(size=k); theta -= theta.mean()
    hN, pN = maximo(theta, np.eye(N), AeqN, beqN, T)
    hE, pE = maximo(theta, O, AeqE, beqE, T)
    FN = M1 @ pN
    print(f"dir {d}: θ={np.round(theta, 3)}  h_N={hN:.6f}  h_E={hE:.6f}  dif={hN - hE:.2e}  F_N={np.round(FN, 4)}", flush=True)
    if hN - hE > 1e-6: np.save(f"exp13_cand_{'-'.join(map(str, vals))}_c{c}_d{d}.npy", pN)
