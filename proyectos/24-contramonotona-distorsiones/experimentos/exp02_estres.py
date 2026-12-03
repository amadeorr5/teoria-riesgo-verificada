"""exp02: pruebas de estrés de la Conjetura L.
(a) Formas jackpot (m = x_1) y scapegoat (m = x_K) en vértices (átomos enteros), más m fuera de [x_1, x_K]:
    ¿alguna vez scapegoat < jackpot? h_i al azar y h_i casi lineales (h(t) = t + ε·g(t)).
(b) Particiones finas: cada átomo se reparte en "cuentas" (12 celdas en total) entre los agentes, en ambas
    formas; se compara con el mínimo en vértices.
(c) n = 2, todas las contramonótonas con 12 celdas: búsqueda local sobre órdenes de celdas (PL por orden,
    intercambios de vecinos), comparada con la fórmula de capas.
uso: exp02_estres.py parte casos semilla"""
import numpy as np, itertools, sys
from scipy.optimize import linprog
parte = sys.argv[1]; C = int(sys.argv[2]); rng = np.random.default_rng(int(sys.argv[3]))

def h_azar(eps=None):
    k = rng.integers(1, 4); cortes = np.sort(rng.random(k)); xs = np.concatenate([[0], cortes, [1]])
    seg = np.diff(xs); pend = np.sort(rng.random(k + 1) * 3)[::-1] + 0.05
    if eps is not None: pend = 1 + eps * (pend - pend.mean())
    pend = np.sort(pend)[::-1]; pend /= (pend * seg).sum()
    ys = np.concatenate([[0], np.cumsum(pend * seg)])
    return lambda t: np.interp(t, xs, ys)

def rho_ley(h, vals, probs):  # ρ_h de una ley discreta
    o = np.argsort(vals); v = np.asarray(vals, float)[o]; p = np.asarray(probs, float)[o]
    S = np.cumsum(p[::-1])[::-1]  # P(V >= v_j)
    Snext = np.concatenate([S[1:], [0]])
    return sum(v[j] * (h(S[j]) - h(Snext[j])) for j in range(len(v)))

def costo(hs, xv, pv, partes, m):
    """partes[i][k] = masa del átomo k asignada al agente i; X_i = (X − m) en su parte, 0 fuera; + m total."""
    tot = m
    for i, h in enumerate(hs):
        vals = list(xv - m) + [0.0]; probs = list(partes[i]) + [1 - sum(partes[i])]
        tot += rho_ley(h, vals, probs)
    return tot

def vertices(hs, xv, pv, m):
    n = len(hs); K = len(xv); best = np.inf
    for sig in itertools.product(range(n), repeat=K):
        partes = [[pv[k] if sig[k] == i else 0 for k in range(K)] for i in range(n)]
        best = min(best, costo(hs, xv, pv, partes, m))
    return best

def caso_azar(n, eps):
    while True:
        hs = [h_azar(eps) for _ in range(n)]; T = np.linspace(0, 1, 401)
        H = np.array([h(T) for h in hs]); hmin = H.min(0)
        if all(np.any(H[i] > hmin + 1e-9) for i in range(n)): return hs

if parte == 'a':
    peor = np.inf
    for c in range(C):
        n = int(rng.integers(2, 4)); K = int(rng.integers(3, 7)); eps = [None, 0.3, 0.05][c % 3]
        hs = caso_azar(n, eps); xv = np.sort(rng.choice(np.arange(0, 20), K, replace=False)).astype(float)
        pv = rng.dirichlet(np.ones(K))
        J = vertices(hs, xv, pv, xv[0]); S = vertices(hs, xv, pv, xv[-1])
        extra = min(vertices(hs, xv, pv, xv[0] - d) for d in (0.5, 2)) ; extra2 = min(vertices(hs, xv, pv, xv[-1] + d) for d in (0.5, 2))
        dif = S - J; peor = min(peor, dif)
        marca = "  <-- SCAPEGOAT GANA" if dif < -1e-9 else ""
        print(f"caso {c}: n={n} K={K} eps={eps}: J={J:.6f} S={S:.6f} S−J={dif:.3e}; m<x1: {extra - J:.2e}; m>xK: {extra2 - S:.2e}{marca}", flush=True)
    print("mín(S − J) =", peor)

if parte == 'b':
    for c in range(C):
        n = int(rng.integers(2, 4)); K = int(rng.integers(3, 5)); M = 12
        hs = caso_azar(n, [None, 0.3][c % 2]); xv = np.sort(rng.choice(np.arange(0, 20), K, replace=False)).astype(float)
        cnt = rng.multinomial(M - K, np.ones(K) / K) + 1; pv = cnt / M
        res = {}
        for nombre, m in (('jackpot', xv[0]), ('scapegoat', xv[-1])):
            # todas las particiones de las cuentas de cada átomo entre n agentes
            opciones = [[s for s in itertools.product(range(cnt[k] + 1), repeat=n) if sum(s) == cnt[k]] for k in range(K)]
            best = np.inf
            for elec in itertools.product(*opciones):
                partes = [[elec[k][i] / M for k in range(K)] for i in range(n)]
                best = min(best, costo(hs, xv, pv, partes, m))
            res[nombre] = (best, vertices(hs, xv, pv, m))
        print(f"caso {c}: n={n} cuentas={cnt}: jackpot fino {res['jackpot'][0]:.6f} vs vértices {res['jackpot'][1]:.6f}; scapegoat fino {res['scapegoat'][0]:.6f} vs vértices {res['scapegoat'][1]:.6f}", flush=True)

if parte == 'c':
    def lp_orden(h1, h2, X, s):
        M = len(X)
        w1 = np.array([h1((M - k) / M) - h1((M - k - 1) / M) for k in range(M)])
        w2 = np.array([h2((M - k) / M) - h2((M - k - 1) / M) for k in range(M)])
        c = np.zeros(M); const = 0.0
        for pos, cel in enumerate(s):
            c[cel] += w1[pos] - w2[M - 1 - pos]; const += w2[M - 1 - pos] * X[cel]
        A = []; b = []
        for a, bb in zip(s, s[1:]):
            r = np.zeros(M); r[a] = 1; r[bb] = -1; A.append(r); b.append(0)
            r = np.zeros(M); r[a] = 1; r[bb] = -1; A.append(r); b.append(X[a] - X[bb])
        lp = linprog(c, A_ub=np.array(A), b_ub=np.array(b), bounds=[(None, None)] * M, method='highs')
        return lp.fun + const if lp.status == 0 else (-np.inf if lp.status == 3 else np.inf)
    for c in range(C):
        M = 12; K = int(rng.integers(3, 5)); hs = caso_azar(2, [None, 0.3][c % 2])
        xv = np.sort(rng.choice(np.arange(0, 20), K, replace=False)).astype(float)
        cnt = rng.multinomial(M - K, np.ones(K) / K) + 1; pv = cnt / M; X = np.repeat(xv, cnt)
        formula = min(vertices(hs, xv, pv, xv[0]), vertices(hs, xv, pv, xv[-1]))
        best = np.inf
        for r in range(30):
            s = list(rng.permutation(M)); v = lp_orden(hs[0], hs[1], X, s); mejora = True
            while mejora:
                mejora = False
                for i in range(M - 1):
                    t = s[:]; t[i], t[i + 1] = t[i + 1], t[i]; w = lp_orden(hs[0], hs[1], X, t)
                    if w < v - 1e-12: s, v, mejora = t, w, True
            best = min(best, v)
        marca = "  <-- POR DEBAJO DE LA FÓRMULA" if best < formula - 1e-9 else ""
        print(f"caso {c}: K={K} cuentas={cnt}: búsqueda local {best:.6f}, fórmula {formula:.6f}{marca}", flush=True)
