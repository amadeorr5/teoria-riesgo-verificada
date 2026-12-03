"""exp02 — Como exp01, pero la condición X <=_{4-wcx} Y se impone con coeficientes de Bernstein >= 0 de la cúbica
d(t) en cada [j,j+1] (condición suficiente y lineal; KY no se usa), y después se verifica en t continuo (grilla de 20001 puntos; el chequeo exacto viene en exp03).
Z: grilla KZ por unidad, restricciones en t con la misma grilla. Numérico (HiGHS)."""
import numpy as np, sys
from scipy.optimize import linprog
seed, N, KY, KZ, TR = [int(a) for a in sys.argv[1:6]]
rng = np.random.default_rng(seed)
xs = np.arange(N + 1.0)
def sl(pts, t, k): return np.maximum(pts[None, :] - t[:, None], 0) ** k
tY = np.arange(0, N * KY + 1) / KY
tf = np.linspace(0, N, 20001)
from math import comb
def bern_rows():
    # d(t) = sum_{x>=j+1} (q_x - p_x)(x - j - s)^3, s in [0,1]; coeficientes de Bernstein de grado 3 (lineales en q-p)
    rows = []
    for j in range(N):
        # monomios en s de (x-j-s)^3 = sum_i c_i s^i ; Bernstein b_k = sum_{i<=k} C(k,i)/C(3,i) c_i
        for k in range(4):
            r = np.zeros(N + 1)
            for x in range(j + 1, N + 1):
                a = x - j
                c = [a**3, -3*a**2, 3*a, -1]
                r[x] = sum(comb(k, i) / comb(3, i) * c[i] for i in range(k + 1))
            rows.append(r)
    return np.array(rows)
BR = bern_rows()
def elegir_Y(p):
    A_eq = np.vstack([np.ones(N + 1), xs, xs ** 2]); b_eq = np.array([1, p @ xs, p @ xs ** 2])
    A_ub = np.vstack([-BR, -(xs ** 3)[None, :]]); b_ub = np.concatenate([-(BR @ p), [-(p @ xs ** 3) - 1e-3]])
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.x if r.status == 0 else None
def existe_Z(p, q, K):
    tg = np.arange(0, N * K + 1) / K; zs = tg
    A_eq = np.vstack([np.ones(len(zs)), zs, zs ** 2, zs ** 3]); b_eq = np.array([1, q @ xs, q @ xs ** 2, q @ xs ** 3])
    A_ub = np.vstack([-sl(zs, tg, 2), sl(zs, tg, 3)]); b_ub = np.concatenate([-(sl(xs, tg, 2) @ p), sl(xs, tg, 3) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + SLACK, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status
SLACK = float(sys.argv[6]) if len(sys.argv) > 6 else 1e-10
cand = 0; validos = 0
for it in range(TR):
    p = rng.dirichlet(np.ones(N + 1) * 0.5); q = elegir_Y(p)
    if q is None: continue
    if (sl(xs, tf, 3) @ q - sl(xs, tf, 3) @ p).min() < -1e-12: continue
    validos += 1
    if existe_Z(p, q, KZ) != 0:
        cand += 1
        print("CANDIDATO it=%d" % it, "Z-LP K=2KZ:", existe_Z(p, q, 2 * KZ), "X=", p.tolist(), "Y=", q.tolist())
print("pares validos:", validos, " candidatos:", cand)
