"""exp15: genera JM NA "extremas" (n = 4, vals, suma c) maximizando funcionales lineales al azar de la ley
sujeto a NA + marginales iguales (planos de corte), y para la marginal F de cada una calcula
e(F) = mín de la peor covarianza en la fibra intercambiable. e(F) > 0 ⇒ candidato a contraejemplo de la
pregunta de Koike–Lin–Wang (F soporta una JM NA pero ninguna intercambiable NA). Coma flotante.
uso: exp15_extremos.py vals c muestras inicios_fibra semilla"""
import sys, numpy as np
from scipy.optimize import minimize, linprog
import exp13_soporte_lib as L
from exp14_regiones import minmax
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
peor = (-np.inf, None)
for m in range(M):
    y = na_extrema(rng.normal(size=nv))
    if y is None: print(f"muestra {m}: no convergió", flush=True); continue
    F = L.M1 @ y
    AeqE = np.vstack([np.ones((1, len(L.multis))), L.M1 @ L.O]); beqE = np.concatenate([[1.0], F])
    e = minmax(L.O, AeqE, beqE, TF)
    print(f"muestra {m}: F={np.round(F, 5)}  e(F)={e:.3e}" + ("  <-- CANDIDATO" if e > 1e-9 else ""), flush=True)
    if e > peor[0]: peor = (e, y)
    if e > 1e-9: np.save(f"exp15_cand_{'-'.join(map(str, L.vals))}_c{L.c}_m{m}.npy", y)
print("máximo e(F) sobre las muestras:", peor[0])
