"""exp14: para marginales F en una grilla (n = 4, vals, suma c, media c/4), compara
  e(F) = mín de la peor covarianza sobre la fibra INTERCAMBIABLE (≤ 0 ⇔ F ∈ E), y
  a(F) = mín de la peor covarianza sobre TODAS las JM con marginal F (≤ 0 ⇔ F ∈ N),
ambos en coma flotante con arranques múltiples (SLSQP sobre s con cov_j ≤ s, planos de corte).
Un F con a(F) ≤ 0 < e(F) sería candidato a contraejemplo de la pregunta de Koike–Lin–Wang.
uso: exp14_regiones.py vals c puntos_grilla inicios semilla"""
import sys, numpy as np, itertools
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
import exp13_soporte_lib as L
vals, c = L.vals, L.c
rng = np.random.default_rng(int(sys.argv[5]) if len(sys.argv) > 5 else 0)
k = len(vals)
# grilla de marginales con media c/4: muestreo al azar de F en el politopo {F ≥ 0, ΣF = 1, Σ v F_v = c/4}
Am = np.vstack([np.ones(k), np.array(vals, float)]); bm = np.array([1.0, c / 4])
def F_azar():
    r = [linprog(rng.normal(size=k), A_eq=Am, b_eq=bm, bounds=[(0, 1)] * k).x for _ in range(3)]
    lam = rng.dirichlet(np.ones(3)); return sum(l * x for l, x in zip(lam, r))
def minmax(P, Aeq, beq, T):
    nv = P.shape[1]; best = np.inf
    for t in range(T):
        y0 = linprog(rng.normal(size=nv), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv)
        if y0.status != 0: return np.nan
        y = np.concatenate([y0.x, [0.5]]); act = []
        for ronda in range(60):
            cons = [{'type': 'eq', 'fun': lambda z: Aeq @ z[:-1] - beq, 'jac': lambda z: np.hstack([Aeq, np.zeros((Aeq.shape[0], 1))])}]
            for f, df in act:
                cons.append({'type': 'ineq', 'fun': (lambda z, f=f: z[-1] + f(z[:-1])),
                             'jac': (lambda z, df=df: np.concatenate([df(z[:-1]), [1.0]]))})
            r = minimize(lambda z: (z[-1], np.eye(nv + 1)[-1]), y, jac=True, method='SLSQP',
                         bounds=[(0, None)] * nv + [(-1, 1)], constraints=cons, options={'maxiter': 300, 'ftol': 1e-14})
            y = r.x.copy(); y[:-1] = np.clip(y[:-1], 0, None)
            p = P @ y[:-1]
            nuevas = L.oraculo(p, y[-1] + 1e-12)
            if not nuevas: break
            act += [L.restr(u, v, P) for u, v, _ in nuevas]
        p = P @ y[:-1]
        if np.abs(Aeq @ y[:-1] - beq).max() < 1e-9:
            best = min(best, max([v for *_, v in L.oraculo(p, -1)] + [-1]))
    return best
def principal():
  G = int(sys.argv[3]); T = int(sys.argv[4])
  for g in range(G):
    F = F_azar()
    AeqN = np.vstack([L.AeqN, L.M1]); beqN = np.concatenate([L.beqN, F])
    AeqE = np.vstack([np.ones((1, len(L.multis))), L.M1 @ L.O]); beqE = np.concatenate([[1.0], F])
    e = minmax(L.O, AeqE, beqE, T); a = minmax(np.eye(L.N), AeqN, beqN, T)
    marca = "  <-- CANDIDATO" if a <= 1e-12 and e > 1e-9 else ""
    print(f"F={np.round(F, 4)}  a(F)={a:.3e}  e(F)={e:.3e}{marca}", flush=True)
if __name__ == '__main__':
    principal()
