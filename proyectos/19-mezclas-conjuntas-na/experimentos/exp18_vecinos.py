"""exp18: vecinos de la F de la Prop. 6 (n = 4, {0..4}, c = 8). Para F' = F6 + ε·d (d al azar con
Σd = 0 y Σ v d_v = 0), se calcula e(F') (fibra intercambiable, como exp17). Si e(F') > 0, se busca una JM
NA con marginal F' partiendo de la X de la Prop. 6 (SLSQP con planos de corte; minimiza la peor covarianza).
uso: exp18_vecinos.py muestras eps semilla"""
import sys, numpy as np
sys.argv = [sys.argv[0], '0,1,2,3,4', '8'] + sys.argv[1:]
import exp13_soporte_lib as L
from scipy.optimize import minimize, linprog
from scipy.linalg import null_space
M = int(sys.argv[3]); eps = float(sys.argv[4]); rng = np.random.default_rng(int(sys.argv[5]))
X6 = np.load('exp08_mejor_n4_0-1-2-3-4_c8_a2.npy'); F6 = L.M1 @ X6
def peor(p): return max([v for *_, v in L.oraculo(p, -1)] + [-1])
def e_fibra(F, TF=3):
    Aeq = np.vstack([np.ones((1, len(L.multis))), L.M1 @ L.O]); beq = np.concatenate([[1.0], F])
    if linprog(np.zeros(len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis)).status: return None
    N0 = null_space(Aeq); best = np.inf
    for t in range(TF):
        r1 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        r2 = linprog(rng.normal(size=len(L.multis)), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * len(L.multis))
        lam = rng.random(); w0 = lam * r1.x + (1 - lam) * r2.x
        def f(z):
            w = w0 + N0 @ z
            if w.min() < -1e-12: return 1 + 10 * (-w.min())
            return peor(L.O @ np.clip(w, 0, None))
        res = minimize(f, np.zeros(N0.shape[1]), method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 800})
        best = min(best, res.fun)
        if best <= 1e-12: break
    return best
B = null_space(np.vstack([np.ones(5), np.arange(5.0)]))
for m in range(M):
    d = B @ rng.normal(size=B.shape[1]); d /= np.abs(d).max()
    F = F6 + eps * d
    if F.min() < 0: continue
    e = e_fibra(F)
    print(f"vecino {m}: F={np.round(F, 5)}  e(F)={e if e is None else f'{e:.3e}'}" + ("  <-- fuera de E" if (e is not None and e > 1e-9) else ""), flush=True)
    if e is not None and e > 1e-9: np.save(f"exp18_F_m{m}_eps{eps}.npy", F)
