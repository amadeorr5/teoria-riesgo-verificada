"""exp05: R3 (Grigutis–Petkelis, arXiv:2607.11275, Conj. 1), versión reformulada.

X_1..X_N independientes, X_j >= m_j (m_j <= 0, P(X_j = m_j) > 0), D = sum m_j < 0,
E S_N < 0.  g_j(x) = P(M_j <= x), M_j = max{0, X_j, X_j + X_{j+1}, ...}.
Relaciones: g_j(x) = sum_{k <= x} p_k(j) g_{j+1}(x - k) para x >= 0 (g_{N+1} = g_1).
Incógnitas: g_{j+1}(y), 0 <= y < -m_j (kappa = -D en total).
Identidad: Ghat_1(s) (G_S(s) - 1) = R(g; s) := sum_j G_{X_1+..+X_{j-1}}(s) T_j(s), donde
T_j(s) = sum_{y} g_{j+1}(y) sum_{x = m_j + y}^{-1} s^x p_{x-y}(j)  (con g = cdf; con pmf de M sale F_{X_j}, como en el paper).
Sistema: R(g; alpha) = 0 en las raíces alpha != 1 de G_S = 1 en |s| <= 1, y R(g; 1) = -E S_N.
Con g en forma de cdf, es el sistema (2.7) del paper salvo un cambio de variables
triangular unipotente (cdf <-> pmf) y factores (1 - alpha) != 0 en las filas.

Chequeos: (1) la solución verdadera (iteración de valores en una grilla grande)
cumple el sistema; (2) el sistema es no singular (valor singular mínimo); y
(3) la raíz múltiple no aparece (genérico).
"""
import random
import sys
import numpy as np


def ley(rng, m, M):
    w = np.array([rng.randint(1, 9) for _ in range(M - m + 1)], float)
    return m, w / w.sum()


def pgf_coef(leyes):
    """Coeficientes de la suma (lista de (m, p)): devuelve (mmin, p)."""
    m, p = 0, np.array([1.0])
    for (mj, pj) in leyes:
        m, p = m + mj, np.convolve(p, pj)
    return m, p


def evalL(m, p, s):
    k = np.arange(len(p)) + m
    return np.sum(p * s ** k)


def verdad(leyes, L=4000, it=20000):
    N = len(leyes)
    g = [np.ones(L) for _ in range(N)]
    for _ in range(it):
        old = [x.copy() for x in g]
        for j in reversed(range(N)):
            mj, pj = leyes[j]
            nxt = g[(j + 1) % N]
            ext = np.concatenate([nxt, np.ones(len(pj) + 5)])
            new = np.zeros(L)
            for t, pk in enumerate(pj):
                k = mj + t
                xs = np.arange(L)
                idx = xs - k
                ok = idx >= 0
                new[ok] += pk * ext[idx[ok]]
            g[j] = new
        if max(np.abs(a - b).max() for a, b in zip(g, old)) < 1e-15:
            break
    return g


def sistema(leyes):
    N = len(leyes)
    kap = -sum(m for m, _ in leyes)
    # incógnitas: (j+1, y) para j = 0..N-1, y < -m_j
    var = [((j + 1) % N, y) for j in range(N) for y in range(-leyes[j][0])]
    mS, pS = pgf_coef(leyes)
    # P(s) = s^kap (G_S(s) - 1), polinomio con coeficientes en grados 0..
    poly = np.zeros(len(pS) + kap + 1)
    poly[:len(pS)] += pS  # grados mS+kap = 0 ...
    poly[kap] -= 1.0
    roots = np.roots(poly[::-1])
    dentro = [r for r in roots if abs(r) <= 1 + 1e-9 and abs(r - 1) > 1e-7]
    ES = sum(np.sum(p * (np.arange(len(p)) + m)) for m, p in leyes)

    def fila(s):
        row = np.zeros(len(var), complex)
        for j in range(N):
            mj, pj = leyes[j]
            pre = pgf_coef(leyes[:j]) if j > 0 else (0, np.array([1.0]))
            G = evalL(pre[0], pre[1], s)
            F = np.cumsum(pj)  # F(m_j + t)
            for y in range(-mj):
                tot = 0
                for x in range(mj + y, 0):
                    tot += s ** x * pj[x - y - mj]
                row[var.index(((j + 1) % N, y))] += G * tot
        return row
    A = np.array([fila(a) for a in dentro] + [fila(1.0)])
    b = np.zeros(len(A), complex)
    b[-1] = -ES
    return A, b, var, dentro, ES, kap


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    casos = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    peor = 1e9
    malos = 0
    hechos = 0
    while hechos < casos:
        N = rng.randint(2, 3)
        leyes = [ley(rng, -rng.randint(0, 3), rng.randint(0, 3)) for _ in range(N)]
        if sum(m for m, _ in leyes) >= 0:
            continue
        A, b, var, dentro, ES, kap = sistema(leyes)
        if ES >= -0.05:
            continue
        hechos += 1
        sv = np.linalg.svd(A, compute_uv=False)
        rel = sv[-1] / sv[0]
        peor = min(peor, rel)
        ok_cuenta = A.shape[0] == kap
        sol = np.linalg.solve(A, b) if ok_cuenta else None
        g = verdad(leyes, L=1500, it=40000)
        tv = np.array([g[j][y] for j, y in var])
        err = np.abs(sol - tv).max() if sol is not None else np.inf
        if not ok_cuenta or err > 1e-6 or rel < 1e-12:
            malos += 1
            print("ATENCION", [(m, list(np.round(p, 3))) for m, p in leyes], "filas", A.shape, "kappa", kap,
                  "err", err, "sv_rel", rel)
    print(f"{casos} casos (N=2,3, m_j en -3..0): problemas={malos}; min sv_rel={peor:.3e}")
