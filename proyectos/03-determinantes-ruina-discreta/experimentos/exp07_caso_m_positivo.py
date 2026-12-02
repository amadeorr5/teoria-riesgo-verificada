"""exp07: R3 con algún m_j > 0 (sistema reducido del paper, Ejemplo 1) y la reducción por fusión.

Sistema reducido: incógnitas c_{j+1}(y) = P(M_{j+1} <= y), L_{j+1} <= y < -m_j (bloques vacíos si -m_j <= L_{j+1}),
con L_k = max(0, m_k + L_{k+1}). Filas: R_N(c; alpha) en las raíces alpha != 1 de G_{S_N} = 1 en el disco cerrado,
más R_N(c; 1) = -E S_N, con R_N = T_N + sum_{k<N} G_{X_N+X_1+..+X_{k-1}} T_k y T_k = [G_{X_k} C_{k+1}]_{<0}.
Chequeos: (1) cuadrado (#incógnitas = kappa = #filas); (2) solución = cdf verdadera; (3) sigma_min/sigma_max;
(4) fusión X_{j-1}+X_j con m_j > 0: el sistema fusionado (período N-1) tiene núcleo/solución que se corresponde
por c_j = p^{(j)} * c_{j+1} (cambio triangular Phi)."""
import random
import numpy as np
from exp05_grigutis_petkelis import ley, pgf_coef, evalL, verdad


def Ls(ms):
    N = len(ms)
    L = [0] * N
    for _ in range(3 * N + 5):  # punto fijo (D < 0)
        for k in reversed(range(N)):
            L[k] = max(0, ms[k] + L[(k + 1) % N])
    return L


def sistema_red(leyes):
    N = len(leyes)
    ms = [m for m, _ in leyes]
    kap = -sum(ms)
    L = Ls(ms)
    var = [((k + 1) % N, y) for k in range(N) for y in range(L[(k + 1) % N], -ms[k])]
    mS, pS = pgf_coef(leyes)
    poly = np.zeros(len(pS) + kap + 1)
    poly[: len(pS)] += pS
    poly[kap] -= 1.0
    roots = np.roots(poly[::-1])
    dentro = [r for r in roots if abs(r) <= 1 + 1e-9 and abs(r - 1) > 1e-7]
    ES = sum(np.sum(p * (np.arange(len(p)) + m)) for m, p in leyes)

    def fila(s):
        row = np.zeros(len(var), complex)
        for k in range(N):
            mk, pk = leyes[k]
            if k == N - 1:
                G = 1.0
            else:
                G = evalL(*pgf_coef([leyes[N - 1]] + leyes[:k]), s)
            for y in range(L[(k + 1) % N], -mk):
                tot = sum(s ** x * pk[x - y - mk] for x in range(mk + y, 0) if x - y - mk < len(pk))
                row[var.index(((k + 1) % N, y))] += G * tot
        return row
    A = np.array([fila(a) for a in dentro] + [fila(1.0)]) if var or dentro else np.zeros((1, 0))
    b = np.zeros(len(A), complex); b[-1] = -ES
    return A, b, var, kap, ES


def fusionar(leyes, j):
    """fusiona X_{j-1} y X_j (0-based j, j-1 cíclico) en una sola ley; devuelve nuevas leyes y el índice nuevo."""
    N = len(leyes)
    i = (j - 1) % N
    mz, pz = pgf_coef([leyes[i], leyes[j]])
    nuevas = []
    for k in range(N):
        if k == i:
            nuevas.append((mz, pz))
        elif k != j:
            nuevas.append(leyes[k])
    return nuevas


if __name__ == "__main__":
    rng = random.Random(11)
    hechos = malos = 0
    peor = 1e9
    while hechos < 60:
        N = rng.randint(2, 4)
        ms = [rng.randint(-3, 2) for _ in range(N)]
        if sum(ms) >= 0 or max(ms) <= 0:
            continue
        leyes = [ley(rng, m, m + rng.randint(1, 3)) for m in ms]
        A, b, var, kap, ES = sistema_red(leyes)
        if ES >= -0.05:
            continue
        hechos += 1
        cuadrado = A.shape == (kap, kap) and len(var) == kap
        sv = np.linalg.svd(A, compute_uv=False)
        rel = sv[-1] / sv[0]
        peor = min(peor, rel)
        sol = np.linalg.solve(A, b)
        g = verdad(leyes, L=1500, it=40000)
        err = np.abs(sol - np.array([g[k][y] for k, y in var])).max()
        # fusión de todos los pasos con m > 0, uno por uno, y comparación de soluciones
        lf = leyes
        errf = 0.0
        while any(m > 0 for m, _ in lf):
            j = next(k for k, (m, _) in enumerate(lf) if m > 0)
            lf = fusionar(lf, j)
        Af, bf, varf, kapf, ESf = sistema_red(lf)
        solf = np.linalg.solve(Af, bf)
        gf = verdad(lf, L=1500, it=40000)
        errf = np.abs(solf - np.array([gf[k][y] for k, y in varf])).max()
        ok = cuadrado and err < 1e-6 and errf < 1e-6 and rel > 1e-10 and kapf == kap and Af.shape == (kap, kap)
        if not ok:
            malos += 1
            print("ATENCION m =", ms, "forma", A.shape, "kappa", kap, "err", err, "errf", errf, "sv", rel)
    print(f"{hechos} casos con algún m_j > 0 (N = 2..4, m_j en -3..2): problemas = {malos}; min sv_rel = {peor:.2e}")
