"""exp13 — Toques en la frontera del espacio de momentos, para n impar (d par) y control con n par.
X con átomos en: 0, ..., (KA-1 átomos interiores por debajo de t0) y opcionalmente en t0 (ATT=1); el resto > t0.
Se impone D(t0) = 0 y X <=_{n-wcx} Y (en la grilla de t, Y en grilla de paso 1/S). Cuenta cuántos Y son factibles.
Uso: python exp13_toque_frontera.py n N S TR KA ATT"""
import numpy as np, sys
from scipy.optimize import linprog
n, N, S, TR, KA, ATT = [int(a) for a in sys.argv[1:7]]; d = n - 1
xs = np.arange(N + 1) / S
def sl(p, t, k): return np.maximum(p[None, :] - t[:, None], 0) ** k
rng = np.random.default_rng(1); tg = np.arange(-4 * N, N + 1) / S
tot = ok = 0
for it in range(TR):
    T0 = int(rng.integers(KA + 1, N // 2))
    inter = sorted(rng.choice(np.arange(0, T0), size=KA, replace=False))
    idx = list(inter) + ([T0] if ATT else []) + list(range(T0 + 1, N + 1))
    w = np.zeros(N + 1); w[idx] = rng.dirichlet(np.ones(len(idx)) * 0.5)
    for i in inter + ([T0] if ATT else []): w[i] = max(w[i], 0.03)
    w /= w.sum()
    t0 = np.array([T0 / S])
    A_eq = np.vstack([xs ** k for k in range(d)] + [sl(xs, t0, d)]); b_eq = A_eq @ w
    A_ub = np.vstack([-sl(xs, tg, d), -(xs ** d)[None, :]]); b_ub = np.concatenate([-(sl(xs, tg, d) @ w), [-(w @ xs ** d) - 1e-4]])
    r = linprog(rng.normal(size=N + 1), A_ub=A_ub, b_ub=b_ub + 1e-12, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    tot += 1; ok += r.status == 0
print("n=%d KA=%d ATT=%d intentos=%d Y factibles=%d" % (n, KA, ATT, tot, ok))
