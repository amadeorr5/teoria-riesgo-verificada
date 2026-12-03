"""exp16: como exp15, pero e(F) se calcula como en exp11 (Nelder–Mead en coordenadas de la fibra
intercambiable, peor covarianza con oráculo exacto por PL), que es confiable en fibras de dimensión baja.
uso: exp16_extremos_fibra.py vals c muestras arranques_fibra semilla"""
import sys, numpy as np, itertools
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
import exp13_soporte_lib as L
M = int(sys.argv[3]); TF = int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
P = np.eye(L.N); nv = L.N
def na_extrema(theta):
    y = rng.dirichlet(np.ones(nv) * 0.5); act = []
    for ronda in range(80):
        cons = [{'type': 'eq', 'fun': lambda y: L.AeqN @ y - L.beqN, 'jac': lambda y: L.AeqN}] + \
               [{'type': 'ineq', 'fun': f, 'jac': df} for f, df in act]
        r = minimize(lambda y: (-(theta @ y), -theta), y, jac=True, method='SLSQP', bounds=[(0, 1)] * nv,
                     constraints=cons, options={'maxiter': 300, 'ftol': 1e-14})
        y = np.clip(r.x, 0, None); y /= y.sum()
        nuevas = L.oraculo(y, 1e-12)
        if not nuevas: break
        act += [L.restr(u, v, P) for u, v, _ in nuevas]
    viol = max([v for *_, v in L.oraculo(y, -1)] + [-1]); eq = np.abs(L.AeqN @ y - L.beqN).max()
    return y if (viol < 1e-10 and eq < 1e-10) else None
def peor(p): return max([v for *_, v in L.oraculo(p, -1)] + [-1])
def e_fibra(F):
    Aeq = np.vstack([np.ones((1, len(L.multis))), L.M1 @ L.O]); beq = np.concatenate([[1.0], F])
    N0 = null_space(Aeq); best = np.inf
    for t in range(TF):
        r1 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        r2 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        if r1.status or r2.status: return np.nan
        lam = rng.random(); w0 = lam * r1.x + (1 - lam) * r2.x
        def f(z):
            w = w0 + N0 @ z
            if w.min() < -1e-12: return 1 + 10 * (-w.min())
            return peor(L.O @ np.clip(w, 0, None))
        if N0.shape[1] == 0: return f(np.zeros(0))
        res = minimize(f, np.zeros(N0.shape[1]), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 800})
        best = min(best, res.fun)
        if best <= 1e-12: break
    return best
for m in range(M):
    y = na_extrema(rng.normal(size=nv))
    if y is None: print(f"muestra {m}: no convergió", flush=True); continue
    F = L.M1 @ y; e = e_fibra(F)
    print(f"muestra {m}: F={np.round(F, 5)}  e(F)={e:.3e}" + ("  <-- CANDIDATO" if e > 1e-9 else ""), flush=True)
    if e > 1e-9: np.save(f"exp16_cand_{'-'.join(map(str, L.vals))}_c{L.c}_m{m}.npy", y)
