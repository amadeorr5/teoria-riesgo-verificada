"""exp01: verificación numérica de la idea de capas (README, Plan) para □⁻ρ_{h_i} con h_i cóncavas.
Modelo finito: Ω = M celdas de probabilidad 1/M; X toma K valores (cada átomo ocupa varias celdas, así
las asignaciones pueden partir átomos). Se calcula por fuerza bruta:
  n = 2: TODAS las asignaciones contramonótonas (X1, X−X1): para cada orden σ de las celdas, X1 crece y
         X−X1 decrece a lo largo de σ; con σ fijo, Σρ es lineal en X1 → PL. Mínimo sobre los M! órdenes.
  n = 3: formas de Lauzier–Lin–Wang (X_i = (X−m)1_{A_i} + m_i, m ≤ min X o m ≥ max X), A_i uniones de
         celdas (3^M particiones), m en una grilla; más las asignaciones con un componente constante
         (= problema de n = 2 para cada par de agentes).
y se compara con la fórmula de capas: x_1 + min_{σ: {2..K} → [n]} Σ_k Δ_k Σ_i h_i(Σ_{j≥k, σ(j)=i} P(X=x_j))
(la parte "jackpot"; la parte "scapegoat" se calcula aparte por fuerza bruta). Coma flotante."""
import numpy as np, itertools, sys
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)

def h_azar():
    k = rng.integers(1, 4); cortes = np.sort(rng.random(k)); seg = np.diff(np.concatenate([[0], cortes, [1]]))
    pend = np.sort(rng.random(k + 1) * 3)[::-1] + 0.05; pend /= (pend * seg).sum()
    xs = np.concatenate([[0], cortes, [1]]); ys = np.concatenate([[0], np.cumsum(pend * seg)])
    return lambda t: np.interp(t, xs, ys)

def rho(h, vals):  # ρ_h de una variable que toma vals en M celdas equiprobables
    v = np.sort(np.asarray(vals, float)); M = len(v)
    pesos = np.array([h((M - k) / M) - h((M - k - 1) / M) for k in range(M)])
    return pesos @ v

def n2_fuerza_bruta(h1, h2, X):
    M = len(X); best = np.inf
    w1 = np.array([h1((M - k) / M) - h1((M - k - 1) / M) for k in range(M)])  # pesos por rango ascendente
    w2 = np.array([h2((M - k) / M) - h2((M - k - 1) / M) for k in range(M)])
    for s in itertools.permutations(range(M)):
        # a lo largo de s: X1 crece (rango ascendente = posición), X2 = X − X1 decrece (rango ascendente = M−1−pos)
        c = np.zeros(M); const = 0.0
        for pos, cel in enumerate(s):
            c[cel] += w1[pos] - w2[M - 1 - pos]; const += w2[M - 1 - pos] * X[cel]
        A = []; b = []
        for a, bb in zip(s, s[1:]):
            r = np.zeros(M); r[a] = 1; r[bb] = -1; A.append(r); b.append(0)                 # X1(a) <= X1(b)
            r = np.zeros(M); r[a] = 1; r[bb] = -1; A.append(r); b.append(X[a] - X[bb])       # X2(a) >= X2(b)
        lp = linprog(c, A_ub=np.array(A), b_ub=np.array(b), bounds=[(None, None)] * M, method='highs')
        if lp.status == 0: best = min(best, lp.fun + const)
        elif lp.status == 3: return -np.inf
    return best

def formas_n(hs, X, ms):
    M = len(X); n = len(hs); best = np.inf
    for asig in itertools.product(range(n), repeat=M):
        for m in ms:
            Y = X - m
            tot = m + sum(rho(hs[i], np.where(np.array(asig) == i, Y, 0.0)) for i in range(n))
            best = min(best, tot)
    return best

def capas(hs, xv, pv):
    n = len(hs); K = len(xv); best = np.inf
    for sig in itertools.product(range(n), repeat=K - 1):
        tot = xv[0]
        for k in range(1, K):
            p = [sum(pv[j] for j in range(k, K) if sig[j - 1] == i) for i in range(n)]
            tot += (xv[k] - xv[k - 1]) * sum(hs[i](p[i]) for i in range(n))
        best = min(best, tot)
    return best

for caso in range(int(sys.argv[2]) if len(sys.argv) > 2 else 5):
    K = int(rng.integers(3, 5)); M = 6
    cuentas = rng.multinomial(M - K, np.ones(K) / K) + 1
    xv = np.sort(rng.choice(np.arange(0, 10), K, replace=False)).astype(float); pv = cuentas / M
    X = np.repeat(xv, cuentas)
    while True:  # se exige que ninguna h_i sea el mínimo (el caso abierto)
        h1, h2, h3 = h_azar(), h_azar(), h_azar()
        T = np.linspace(0, 1, 201)
        if not (np.all(h1(T) <= h2(T) + 1e-12) or np.all(h2(T) <= h1(T) + 1e-12)): break
    hmin = lambda t: min(h1(t), h2(t))
    hmin3 = lambda t: min(h1(t), h2(t), h3(t))
    f2 = n2_fuerza_bruta(h1, h2, X); c2 = capas([h1, h2], xv, pv); j2 = formas_n([h1, h2], X, [xv[0], xv[-1]])
    com2 = rho(hmin, X)  # = inf-convolución sin restricción (h = min cóncava)
    print(f"caso {caso}: x={xv} p={np.round(pv,3)} | n=2: fuerza bruta {f2:.6f}, formas jackpot/scapegoat {j2:.6f}, capas {c2:.6f}, ρ_min(h) {com2:.6f}", flush=True)
    ms = [xv[0], xv[0] - 1, xv[-1], xv[-1] + 1]
    f3 = min(formas_n([h1, h2, h3], X, ms), n2_fuerza_bruta(h1, h2, X), n2_fuerza_bruta(h1, h3, X), n2_fuerza_bruta(h2, h3, X))
    c3 = capas([h1, h2, h3], xv, pv)
    print(f"         n=3: fuerza bruta {f3:.6f}, capas {c3:.6f}, ρ_min(h) {rho(hmin3, X):.6f}", flush=True)
