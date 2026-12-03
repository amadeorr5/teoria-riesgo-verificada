"""exp17: ¿toda F n-completamente mixable (n = 4, soporte vals, suma c) admite una JM intercambiable NA?
Se muestrean F al azar en el politopo {F >= 0, ΣF = 1, media c/4}; si la fibra intercambiable es no vacía
(F es 4-CM con JM de soporte en vals), se calcula e(F) = mín de la peor covarianza en la fibra
(Nelder–Mead en coordenadas de la fibra, oráculo exacto por PL; coma flotante).
e(F) > 0 ⇒ F ∉ E (candidata para buscarle una JM NA no intercambiable).
uso: exp17_cm_vs_E.py vals c muestras arranques semilla"""
import sys, numpy as np
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
import exp13_soporte_lib as L
M = int(sys.argv[3]); TF = int(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
k = len(L.vals); Am = np.vstack([np.ones(k), np.array(L.vals, float)]); bm = np.array([1.0, L.c / 4])
def peor(p): return max([v for *_, v in L.oraculo(p, -1)] + [-1])
def e_fibra(F):
    Aeq = np.vstack([np.ones((1, len(L.multis))), L.M1 @ L.O]); beq = np.concatenate([[1.0], F])
    if linprog(np.zeros(len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis)).status: return None, None
    N0 = null_space(Aeq); best = (np.inf, None)
    for t in range(TF):
        r1 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        r2 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        lam = rng.random(); w0 = lam * r1.x + (1 - lam) * r2.x
        def f(z):
            w = w0 + N0 @ z
            if w.min() < -1e-12: return 1 + 10 * (-w.min())
            return peor(L.O @ np.clip(w, 0, None))
        if N0.shape[1] == 0: return f(np.zeros(0)), w0
        res = minimize(f, np.zeros(N0.shape[1]), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 800})
        if res.fun < best[0]: best = (res.fun, w0 + N0 @ res.x)
        if best[0] <= 1e-12: break
    return best
cnt = [0, 0, 0]
for m in range(M):
    r = [linprog(rng.normal(size=k), A_eq=Am, b_eq=bm, bounds=[(0, 1)] * k).x for _ in range(3)]
    lam = rng.dirichlet(np.ones(3) * 0.7); F = sum(l * x for l, x in zip(lam, r))
    e, w = e_fibra(F)
    if e is None: cnt[0] += 1; print(f"muestra {m}: F={np.round(F, 4)} no es CM en este soporte", flush=True); continue
    marca = "  <-- F fuera de E" if e > 1e-9 else ""
    cnt[1 if e <= 1e-9 else 2] += 1
    print(f"muestra {m}: F={np.round(F, 5)}  e(F)={e:.3e}{marca}", flush=True)
    if e > 1e-9: np.save(f"exp17_F_{'-'.join(map(str, L.vals))}_c{L.c}_m{m}.npy", F)
print("no CM:", cnt[0], " en E:", cnt[1], " fuera de E:", cnt[2])
