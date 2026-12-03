"""exp08 — Búsqueda numérica (HiGHS) de contraejemplos a la Conj. 5.1 para n general.
Uso: python exp08_general_n.py n seed N K TR [modo]
  X pmf al azar en {0..N}; Y vértice del poliedro {Y: momentos 1..n-2 iguales, Bernstein de grado n-1 de
  d(t)=E(Y-t)_+^{n-1}-E(X-t)_+^{n-1} >= 0 en cada [j,j+1], E Y^{n-1} >= E X^{n-1} + gap}.
  LP de Z en la grilla {-L..N} paso 1/K: momentos 0..n-1 de Y, E(Z-t)_+^{n-2} >= E(X-t)_+^{n-2},
  E(Z-t)_+^{n-1} <= E(Y-t)_+^{n-1} en la misma grilla de t.
  modo 'hull': X soportada en {1..N-1}, Y con masa >= 1e-3 en 0 y en N (supp X dentro de [min Y, max Y])."""
import numpy as np, sys
from math import comb
from scipy.optimize import linprog
n, seed, N, K, TR = [int(a) for a in sys.argv[1:6]]
modo = sys.argv[6] if len(sys.argv) > 6 else ""
ALPHA = float(sys.argv[7]) if len(sys.argv) > 7 else 0.5
L = N if n % 2 == 1 else 0
rng = np.random.default_rng(seed)
xs = np.arange(N + 1.0); d = n - 1
def sl(p, t, k): return np.maximum(p[None, :] - t[:, None], 0) ** k
def bern_rows():
    rows = []
    for j in range(N):
        for kk in range(d + 1):
            r = np.zeros(N + 1)
            for x in range(j + 1, N + 1):
                a = x - j
                c = [comb(d, i) * a ** (d - i) * (-1) ** i for i in range(d + 1)]
                r[x] = sum(comb(kk, i) / comb(d, i) * c[i] for i in range(kk + 1))
            rows.append(r)
    return np.array(rows)
BR = bern_rows()
def elegir_Y(p):
    A_eq = np.vstack([xs ** k for k in range(n - 1)]); b_eq = A_eq @ p
    A_ub = np.vstack([-BR, -(xs ** d)[None, :]]); b_ub = np.concatenate([-(BR @ p), [-(p @ xs ** d) - 1e-2]])
    lb = np.zeros(N + 1)
    if modo == "hull": lb[0] = lb[N] = 1e-3
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                bounds=list(zip(lb, [None] * (N + 1))), method="highs")
    return r.x if r.status == 0 else None
def existe_Z(p, q, K):
    zs = np.arange(-L * K, N * K + 1) / K; tg = zs
    A_eq = np.vstack([zs ** k for k in range(n)]); b_eq = np.array([q @ xs ** k for k in range(n)])
    A_ub = np.vstack([-sl(zs, tg, d - 1), sl(zs, tg, d)])
    b_ub = np.concatenate([-(sl(xs, tg, d - 1) @ p), sl(xs, tg, d) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + 1e-9, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status
nv = cand = 0
for it in range(TR):
    w = rng.dirichlet(np.ones(N + 1) * ALPHA)
    if modo == "hull": w[0] = w[N] = 0; w /= w.sum()
    q = elegir_Y(w)
    if q is None: continue
    nv += 1
    if existe_Z(w, q, K) != 0 and existe_Z(w, q, 2 * K) != 0:
        cand += 1
        print("CANDIDATO it=%d X=%s Y=%s" % (it, np.round(w, 4).tolist(), np.round(q, 4).tolist()))
print("n=%d N=%d modo=%s validos=%d candidatos=%d" % (n, N, modo, nv, cand))
