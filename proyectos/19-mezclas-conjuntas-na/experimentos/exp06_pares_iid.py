"""exp06: control sin JM con estructura: X = (Y1, Y2, Y3, Y4), (Y1,Y2) y (Y3,Y4) copias iid de una ley
bivariada G NA en vals^2 con marginales iguales. X es NA (unión de familias NA independientes).
Se busca G que maximice la peor covarianza (2,2) de X^Π. Coma flotante (búsqueda)."""
import sys, numpy as np
from itertools import product
from scipy.optimize import minimize
from na import ChequeoNA, simetrizar
vals = tuple(range(int(sys.argv[1]))); T = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3]))
k = len(vals); g2 = list(product(vals, repeat=2))
ch4 = ChequeoNA(4, vals, tipos={(2, 2)})
def X_de(G):
    return {a + b: G[i] * G[j] for i, a in enumerate(g2) for j, b in enumerate(g2)}
def cuadrantes(G):  # NA bivariada <=> P(X>=s, Y>=t) <= P(X>=s)P(Y>=t) para todo s,t
    M = G.reshape(k, k); out = []
    for s in range(1, k):
        for t in range(1, k):
            out.append(M[s:, t:].sum() - M[s:, :].sum() * M[:, t:].sum())
    return np.array(out)
from itertools import permutations
perm = list(permutations(range(4)))
def symvec(G):
    return ch4.vector(simetrizar_f(X_de(G)))
def simetrizar_f(ley):
    out = {}
    for x, p in ley.items():
        for pi in perm:
            y = tuple(x[s] for s in pi); out[y] = out.get(y, 0) + p / 24
    return out
def obj(G): return -ch4.max_cov(symvec(G))
cons = [{'type': 'eq', 'fun': lambda G: G.sum() - 1},
        {'type': 'eq', 'fun': lambda G: G.reshape(k, k).sum(1)[:-1] - G.reshape(k, k).sum(0)[:-1]},
        {'type': 'ineq', 'fun': lambda G: -cuadrantes(G)}]
mejor = (-1, None)
for t in range(T):
    G0 = rng.dirichlet(np.ones(k * k))
    r = minimize(obj, G0, method='SLSQP', bounds=[(0, 1)] * (k * k), constraints=cons, options={'maxiter': 300})
    G = r.x
    if cuadrantes(G).max() < 1e-12 and abs(G.sum() - 1) < 1e-12:
        v = -obj(G)
        print(f"t={t}: max cov(2,2) X^Π = {v:.4e}", flush=True)
        if v > mejor[0]: mejor = (v, G)
print("mejor", mejor[0]); print(np.round(mejor[1].reshape(k, k), 5))
