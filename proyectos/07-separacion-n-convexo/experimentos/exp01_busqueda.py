"""exp01 — Búsqueda de contraejemplos a la Conjetura 5.1 (Su–Guan–Zou–Hu, arXiv:2610.37025) con n = 4, numérica.

X <=_{4-wcx} Y : E X = E Y, E X^2 = E Y^2, E(X-t)_+^3 <= E(Y-t)_+^3 para todo t.
Buscamos Z con X <=_{3-cx} Z <=_{4-cx} Y :
   E Z^k = E Y^k (k=1,2,3),  E(Z-t)_+^2 >= E(X-t)_+^2,  E(Z-t)_+^3 <= E(Y-t)_+^3  para todo t.
X, Y: soporte en {0,...,N}. Y se elige como vértice (objetivo al azar) del poliedro de las Y que dominan a X.
Z: soporte en la grilla fina {0, 1/K, ..., N}; restricciones en t sobre la misma grilla fina.
Un LP infactible es un CANDIDATO (Z real podría tener átomos fuera de la grilla). Numérico (HiGHS).
"""
import numpy as np
from scipy.optimize import linprog
import sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
K = int(sys.argv[3]) if len(sys.argv) > 3 else 8
TR = int(sys.argv[4]) if len(sys.argv) > 4 else 200

xs = np.arange(N + 1.0)
tg = np.arange(0, N * K + 1) / K                 # grilla de t
zs = tg.copy()                                    # grilla de Z
def sl(pts, t, k): return np.maximum(pts[None, :] - t[:, None], 0) ** k

def elegir_Y(p):
    # Y en {0..N}: momentos 1,2 iguales a X, E(Y-t)^3_+ >= E(X-t)^3_+ en tg; objetivo al azar; exigimos EY^3 > EX^3 + 1e-3
    A_eq = np.vstack([np.ones(N + 1), xs, xs ** 2])
    b_eq = np.array([1, p @ xs, p @ xs ** 2])
    S = sl(xs, tg, 3)
    A_ub = np.vstack([-S, -(xs ** 3)[None, :]])
    b_ub = np.concatenate([-(S @ p), [-(p @ xs ** 3) - 1e-3]])
    c = rng.normal(size=N + 1)
    r = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.x if r.status == 0 else None

def existe_Z(p, q):
    A_eq = np.vstack([np.ones(len(zs)), zs, zs ** 2, zs ** 3])
    b_eq = np.array([1, q @ xs, q @ xs ** 2, q @ xs ** 3])
    S2 = sl(zs, tg, 2); S3 = sl(zs, tg, 3)
    A_ub = np.vstack([-S2, S3])
    b_ub = np.concatenate([-(sl(xs, tg, 2) @ p), sl(xs, tg, 3) @ q])
    r = linprog(np.zeros(len(zs)), A_ub=A_ub, b_ub=b_ub + 1e-10, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    return r.status

cand = 0
for it in range(TR):
    p = rng.dirichlet(np.ones(N + 1) * 0.5)
    q = elegir_Y(p)
    if q is None: continue
    st = existe_Z(p, q)
    if st != 0:
        cand += 1
        print("CANDIDATO it=%d status=%d" % (it, st), "X=", np.round(p, 4).tolist(), "Y=", np.round(q, 4).tolist())
print("pruebas:", TR, " candidatos:", cand)
