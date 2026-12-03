"""exp07: n = 2. (a) DP exacta sobre subconjuntos para min_π C(π) (Teorema 3): el costo del paso a→b depende
sólo de (a, b) y de la masa del prefijo, así que g(S, b) = min costo de ordenar S terminando en b, O(2^K K^2).
Se valida contra fuerza bruta (K ≤ 7). (b) Para cada caso: número de cruces de h_1 − h_2, si min_π C = min(J, S),
y la "forma" del óptimo (número de extremos interiores). uso: exp07_dp_cruces.py casos semilla Kmin Kmax"""
import numpy as np, itertools, sys
if __name__ == "__main__":
    C = int(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); KMIN = int(sys.argv[3]); KMAX = int(sys.argv[4])

def h_azar(eps):
    k = rng.integers(1, 5); xs = np.concatenate([[0], np.sort(rng.random(k)), [1]]); seg = np.diff(xs)
    pend = np.sort(rng.random(k + 1) * 3)[::-1] + 0.05
    if eps is not None: pend = 1 + eps * (pend - pend.mean())
    pend = np.sort(pend)[::-1]; pend /= (pend * seg).sum(); ys = np.concatenate([[0], np.cumsum(pend * seg)])
    return xs, ys

def paso(h1, h2, d, T):
    return d * np.interp(T, *h1) if d > 0 else d * (1 - np.interp(1 - T, *h2))

def dp(h1, h2, x, p):
    K = len(x); N = 1 << K; INF = np.inf
    g = np.full((N, K), INF); arg = np.full((N, K), -1, dtype=int)
    masa = np.array([sum(p[k] for k in range(K) if S >> k & 1) for S in range(N)])
    for b in range(K): g[1 << b, b] = x[b]
    for S in range(1, N):
        T = 1 - masa[S]
        for a in range(K):
            if g[S, a] == INF: continue
            for b in range(K):
                if S >> b & 1: continue
                v = g[S, a] + paso(h1, h2, x[b] - x[a], T)
                if v < g[S | 1 << b, b]: g[S | 1 << b, b] = v; arg[S | 1 << b, b] = a
    b = int(np.argmin(g[N - 1])); val = g[N - 1, b]; S = N - 1; orden = []
    while b >= 0: orden.append(b); a = arg[S, b]; S ^= 1 << b; b = a
    return val, orden[::-1]

def bruta(h1, h2, x, p):
    best = (np.inf, None)
    for q in itertools.permutations(range(len(x))):
        T = 1; c = x[q[0]]
        for j in range(len(q) - 1): T -= p[q[j]]; c += paso(h1, h2, x[q[j + 1]] - x[q[j]], T)
        best = min(best, (c, q))
    return best

def JS(h1, h2, x, p):
    K = len(x); hs = (h1, h2); J = S = np.inf
    for s in itertools.product(range(2), repeat=K):
        s = np.array(s)
        J = min(J, x[0] + sum((x[k] - x[k - 1]) * sum(np.interp(p[k:][s[k:] == i].sum(), *hs[i]) for i in range(2)) for k in range(1, K)))
        S = min(S, x[-1] - sum((x[k] - x[k - 1]) * sum(1 - np.interp(1 - p[:k][s[:k] == i].sum(), *hs[i]) for i in range(2)) for k in range(1, K)))
    return J, S

def cruces(h1, h2):
    t = np.linspace(0, 1, 4001)[1:-1]; d = np.interp(t, *h1) - np.interp(t, *h2); d = d[np.abs(d) > 1e-9]
    return int(np.sum(np.diff(np.sign(d)) != 0))

def extremos(vals):
    return sum(1 for j in range(1, len(vals) - 1) if (vals[j] - vals[j - 1]) * (vals[j + 1] - vals[j]) < 0)

if __name__ == "__main__":
    # (a) validación
    md = 0
    for t in range(40):
        K = int(rng.integers(3, 8)); h1, h2 = h_azar(0.3), h_azar(0.3); x = np.sort(rng.choice(30, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
        md = max(md, abs(dp(h1, h2, x, p)[0] - bruta(h1, h2, x, p)[0]))
    print(f"(a) DP vs fuerza bruta, 40 casos K = 3..7: máx |dif| = {md:.2e}", flush=True)
    # (b)
    from collections import Counter
    tabla = Counter(); formas = Counter()
    for c in range(C):
        K = int(rng.integers(KMIN, KMAX + 1)); eps = [None, 0.3, 0.1][c % 3]
        h1, h2 = h_azar(eps), h_azar(eps); x = np.sort(rng.choice(40, K, replace=False)).astype(float); p = rng.dirichlet(np.ones(K))
        v, orden = dp(h1, h2, x, p); J, S = JS(h1, h2, x, p); F = min(J, S); nc = cruces(h1, h2)
        falla = v < F - 1e-9; tabla[(min(nc, 3), falla)] += 1
        e = extremos([x[k] for k in orden]); formas[(e, falla)] += 1
        if falla: print(f"caso {c}: K={K} cruces={nc} DP={v:.6f} min(J,S)={F:.6f} dif={F - v:.2e} orden={[int(x[k]) for k in orden]} extremos interiores={e}", flush=True)
    print("cruces (3 = 3 o más), falla -> casos:", sorted(tabla.items()))
    print("extremos interiores del óptimo, falla -> casos:", sorted(formas.items()))
