"""exp10 — n impar: pares con D(t0) = 0 en un t0 tal que X tiene UN solo átomo en (-inf, t0].
Idea [D, ver TEOREMA §6]: si D(t0)=0, toda Z admisible coincide con X en (t0, inf); la diferencia sigma = P_Z - P_X vive en
(-inf, t0], con parte negativa <= P_X ahí, momentos 0..n-2 nulos y momento n-1 = Delta > 0. Si X tiene un solo átomo x1 ahí
(y ninguno en t0), sigma^+ tendría masa y momentos 1,2 iguales a los de alpha*delta_{x1}: imposible. => no existe Z.
Uso: python exp10_toque.py n seed N TR   (X sin masa en 1; se impone D(1) = 0)."""
import numpy as np, sys
from math import comb
from scipy.optimize import linprog
n, seed, N, TR = [int(a) for a in sys.argv[1:5]]
d = n - 1; rng = np.random.default_rng(seed); xs = np.arange(N + 1.0)
def sl(p, t, k): return np.maximum(p[None, :] - t[:, None], 0) ** k
def bern_rows():
    rows = []
    for j in range(N):
        for kk in range(d + 1):
            r = np.zeros(N + 1)
            for x in range(j + 1, N + 1):
                a = x - j; c = [comb(d, i) * a ** (d - i) * (-1) ** i for i in range(d + 1)]
                r[x] = sum(comb(kk, i) / comb(d, i) * c[i] for i in range(kk + 1))
            rows.append(r)
    return np.array(rows)
BR = bern_rows()
T0 = int(sys.argv[5]) if len(sys.argv) > 5 else 1
t0row = sl(xs, np.array([float(T0)]), d)[0]
def existe_Z(p, q, K, L):
    zs = np.arange(-L * K, N * K + 1) / K; tg = zs
    A_eq = np.vstack([zs ** k for k in range(n)]); b_eq = np.array([q @ xs ** k for k in range(n)])
    A_ub = np.vstack([-sl(zs, tg, d - 1), sl(zs, tg, d)]); b_ub = np.concatenate([-(sl(xs, tg, d - 1) @ p), sl(xs, tg, d) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + 1e-9, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status
nv = c = 0
for it in range(TR):
    w = rng.dirichlet(np.ones(N + 1) * 0.5); w[1:T0 + 2] = 0; w[1::2] = 0 if len(sys.argv) > 6 else w[1::2]; w[0] = max(w[0], 0.05); w /= w.sum()
    A_eq = np.vstack([xs ** k for k in range(n - 1)] + [t0row]); b_eq = np.concatenate([A_eq[:-1] @ w, [t0row @ w]])
    A_ub = np.vstack([-BR, -(xs ** d)[None, :]]); b_ub = np.concatenate([-(BR @ w), [-(w @ xs ** d) - 1e-2]])
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    if r.status != 0: continue
    q = r.x; nv += 1
    st = [existe_Z(w, q, 8, L) for L in (N, 3 * N)]
    if all(s != 0 for s in st):
        c += 1
        if c <= 3: print("CANDIDATO", np.round(w, 4).tolist(), np.round(q, 4).tolist())
print("n=%d N=%d pares=%d infactibles=%d" % (n, N, nv, c))
