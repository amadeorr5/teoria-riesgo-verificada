"""exp12: Conjetura 3.2 (el orden óptimo tiene ≤ 2 extremos interiores), búsqueda adversarial.
DP vectorizada con estado (S, último, dirección del último paso, extremos hasta ahora, tope 3):
  M2 = mínimo de C(π) sobre órdenes con ≤ 2 extremos interiores,
  M3 = mínimo sobre órdenes con ≥ 3.
margen = M2 − M3 > 0 es un contraejemplo. Búsqueda: al azar + ascenso local sobre (x, p, quiebres de h_i),
maximizando el margen. h_i cóncavas lineales por tramos con varios quiebres (casi lineales, para que se crucen
muchas veces). uso: exp12_extremos.py reinicios pasos semilla Kmin Kmax"""
import numpy as np, sys, json
R = int(sys.argv[1]); PASOS = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3])); KMIN = int(sys.argv[4]); KMAX = int(sys.argv[5])
INF = np.inf

def dp_extremos(h1, h2, x, p):
    K = len(x); N = 1 << K
    masa = np.zeros(N)
    for k in range(K): masa[np.arange(N) >> k & 1 == 1] += p[k]
    T = np.clip(1 - masa, 0, 1)
    H1 = np.interp(T, *h1); Ht2 = 1 - np.interp(1 - T, *h2)
    dif = x[None, :] - x[:, None]; up = np.maximum(dif, 0); dn = np.maximum(-dif, 0)
    sgn = np.sign(dif).astype(int)  # dirección a->b: 1 sube, -1 baja
    g = np.full((N, K, 3, 4), INF)  # dir índice: 0 ninguna, 1 sube, 2 baja
    for b in range(K): g[1 << b, b, 0, 0] = x[b]
    dsig = np.where(sgn > 0, 1, 2)
    bits = [(np.arange(N) >> k) & 1 for k in range(K)]
    for S in range(1, N):
        gs = g[S]
        if not np.isfinite(gs).any(): continue
        paso = up * H1[S] - dn * Ht2[S]
        for a in range(K):
            if not (S >> a & 1): continue
            ga = gs[a]
            if not np.isfinite(ga).any(): continue
            for b in range(K):
                if S >> b & 1: continue
                nd = dsig[a, b]; c = paso[a, b]; dst = g[S | 1 << b, b, nd]
                for d in range(3):
                    for e in range(4):
                        v = ga[d, e]
                        if v == INF: continue
                        ne = e + (1 if (d != 0 and d != nd) else 0); ne = min(ne, 3)
                        if v + c < dst[ne]: dst[ne] = v + c
    fin = g[N - 1]
    return fin[:, :, :3].min(), fin[:, :, 3].min()

def h_rand(k, eps):
    xs = np.concatenate([[0], np.sort(rng.random(k)), [1]]); seg = np.diff(xs)
    pend = 1 + eps * np.sort(rng.random(k + 1))[::-1]; pend /= (pend * seg).sum()
    return xs, np.concatenate([[0], np.cumsum(pend * seg)])

def valido(h):
    xs, ys = h; s = np.diff(ys) / np.diff(xs)
    return np.all(np.diff(xs) > 1e-4) and np.all(np.diff(s) < 0) and np.all(s > 0)

def perturbar(est, esc):
    h1, h2, x, p = est
    def ph(h):
        xs, ys = h.copy() if False else (h[0].copy(), h[1].copy())
        xs[1:-1] += esc * 0.02 * rng.normal(size=len(xs) - 2); ys[1:-1] += esc * 0.02 * rng.normal(size=len(ys) - 2)
        o = np.argsort(xs); return xs[o], ys[o]
    nh1, nh2 = ph(h1), ph(h2)
    nx = np.sort(x + esc * rng.normal(size=len(x)))
    np_ = np.abs(p * np.exp(esc * 0.3 * rng.normal(size=len(p)))); np_ /= np_.sum()
    return nh1, nh2, nx, np_

mejor_global = -INF
for r in range(R):
    K = int(rng.integers(KMIN, KMAX + 1)); eps = rng.choice([0.2, 0.6, 2.0])
    while True:
        h1, h2 = h_rand(int(rng.integers(3, 7)), eps), h_rand(int(rng.integers(3, 7)), eps)
        if valido(h1) and valido(h2): break
    x = np.sort(rng.choice(60, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
    est = (h1, h2, x, p); M2, M3 = dp_extremos(h1, h2, x, p); m = M2 - M3
    for t in range(PASOS):
        cand = perturbar(est, 1.0 if t < PASOS // 2 else 0.3)
        if not (valido(cand[0]) and valido(cand[1]) and np.all(np.diff(cand[2]) > 0.5) and cand[3].min() > 1e-3): continue
        a2, a3 = dp_extremos(*cand)
        if a2 - a3 > m: est, m, M2, M3 = cand, a2 - a3, a2, a3
    mejor_global = max(mejor_global, m)
    print(f"reinicio {r}: K={K} eps={eps}: margen M2 − M3 = {m:.3e} (M2={M2:.6f}, M3={M3:.6f}){'  <-- CONTRAEJEMPLO' if m > 1e-9 else ''}", flush=True)
    if m > 1e-9:
        h1, h2, x, p = est
        json.dump({'h1': [list(h1[0]), list(h1[1])], 'h2': [list(h2[0]), list(h2[1])], 'x': list(x), 'p': list(p), 'M2': M2, 'M3': M3},
                  open(f'exp12_contraejemplo_s{sys.argv[3]}_r{r}.json', 'w'), indent=0)
print("máximo margen:", mejor_global)
