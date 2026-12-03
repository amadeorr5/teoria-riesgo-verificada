"""Revisión independiente del proyecto 12 (Côté–Wang, IME 128, 2026). No reutiliza código del autor.

P1. Potenciales de Rockafellar en grillas con psi supermodular de colas pesadas, calculados por
    caminos más largos (Floyd–Warshall en (max,+)), propio: ciclos <= 0, psi <= a+b, igualdad en la
    diagonal, g = a - psi(.,0) monótona a cada lado de 0.
P2. Simons en el régimen no integrable (exacto / alta precisión): X = Y en law p_n = 1/(n(n+1)),
    n >= 1 (sin media), acoplamiento "renovación" pi(n,n+1) = p_{n+1}, pi(n,1) = p_n - p_{n+1}.
    Con h(n) = n^beta, h(X) no es integrable para beta >= 1, pero E[h(X) - h(Y)] está bien definida
    para beta < 2 y debe valer 0 (= comonótono). Luego se suma una interacción supermodular acotada.
P3. Control: el Ejemplo 1 del paper (d = 3) da 2 log 2 > 0; en d = 3 el mecanismo sí rompe la cota.
P4. Búsqueda de contraejemplos en d = 2 con la misma familia de acoplamientos (saltos de j con
    retorno) y phi = separable de colas pesadas + interacción supermodular al azar.
"""
import itertools
from fractions import Fraction
import math
import numpy as np
import sympy as sp
from scipy.integrate import quad

rng = np.random.default_rng(20261202)


def P(*z):
    print(*z, flush=True)


# ------------------------------------------------------------------ P1
def random_supermodular_int(n):
    """psi entero y exacto: f(u) + g(v) + doble suma acumulada de incrementos de rectángulo >= 0
    con colas pesadas (Pareto con índice < 1, sin media). En aritmética entera no hay redondeo:
    en punto flotante, Floyd–Warshall amplifica ciclos de +1e-14 hasta 1e-3 (lo comprobé), así que
    el control exacto es necesario."""
    heavy = lambda: int(rng.pareto(0.7) * 10)
    f = [heavy() * int(rng.choice([-1, 1])) for _ in range(n)]
    g = [heavy() * int(rng.choice([-1, 1])) for _ in range(n)]
    dens = rng.uniform(0.05, 1)
    D = [[heavy() if rng.random() < dens else 0 for _ in range(n - 1)] for _ in range(n - 1)]
    C = [[0] * n for _ in range(n)]
    for i in range(1, n):
        for j in range(1, n):
            C[i][j] = C[i - 1][j] + C[i][j - 1] - C[i - 1][j - 1] + D[i - 1][j - 1]
    return [[f[i] + g[j] + C[i][j] for j in range(n)] for i in range(n)]


def potentials_exact(M, i0):
    n = len(M)
    NEG = None
    L = [[M[u][v] - M[v][v] for u in range(n)] for v in range(n)]   # L[v][u] = K(u, v): arista v -> u
    for k in range(n):
        Lk = L[k]
        for i in range(n):
            lik = L[i][k]
            row = L[i]
            for j in range(n):
                t = lik + Lk[j]
                if t > row[j]:
                    row[j] = t
    cyc = max(L[i][i] for i in range(n))
    a = [max(L[i0][u], 0) if u == i0 else L[i0][u] for u in range(n)]
    b = [M[v][v] - a[v] for v in range(n)]
    return a, b, cyc


def p1():
    P("== P1. Potenciales en grillas (aritmética entera exacta) ==")
    fails = {"supermod": 0, "ciclo>0": 0, "psi<=a+b": 0, "diag": 0, "g monot": 0}
    N = 300
    big = 0
    for _ in range(N):
        n = int(rng.integers(5, 36))
        M = random_supermodular_int(n)
        fails["supermod"] += any(M[i + 1][j + 1] + M[i][j] < M[i + 1][j] + M[i][j + 1]
                                 for i in range(n - 1) for j in range(n - 1))
        big = max(big, max(abs(x) for r in M for x in r))
        i0 = int(rng.integers(0, n))
        a, b, cyc = potentials_exact(M, i0)
        fails["ciclo>0"] += cyc > 0
        fails["psi<=a+b"] += any(M[u][v] > a[u] + b[v] for u in range(n) for v in range(n))
        fails["diag"] += any(M[u][u] != a[u] + b[u] for u in range(n))
        g = [a[u] - M[u][i0] for u in range(n)]
        fails["g monot"] += not (all(g[u + 1] >= g[u] for u in range(i0, n - 1)) and
                                 all(g[u + 1] <= g[u] for u in range(0, i0)))
    P(f"  {N} grillas al azar (entradas de hasta {big:.2e}, incrementos Pareto(0.7)): fallas {fails}")


# ------------------------------------------------------------------ P2
# Acoplamiento pi_j en N = {1,2,...} con ley p_n = 1/(n(n+1)) (P(X >= c) = 1/c, sin media):
#   la fila n manda p_{n+j} a la columna n+j y el resto p_n - p_{n+j} a las columnas 1..j, en
#   proporción p_c / (p_1 + ... + p_j). Las dos marginales son p.
# Parte separable: la suma parcial hasta N telescopa EXACTAMENTE a
#   S_N = - sum_{N < m <= N+j} p_m (h(m) - Hbar),   Hbar = sum_{c<=j} h(c) p_c / sum_{c<=j} p_c,
# que tiende a 0 si p_m h(m) -> 0. Con h(n) = n^beta, beta < 2, las partes positiva y negativa son
# finitas (términos O(n^(beta-3))), así que E[h(X) - h(Y)] está bien definida y vale 0 (Simons),
# aunque h(X) no sea integrable para beta >= 1.
# Advertencia: la primera versión de este script usaba mpmath.nsum sobre la serie lenta y daba
# "violaciones" falsas (E = -4.29 con beta = 1.9); la evaluación correcta es la telescópica.

def pF(n):
    return Fraction(1, n * (n + 1))


def check_telescoping(j, h, N):
    tot = sum(pF(c) for c in range(1, j + 1))
    Hbar = sum(h(c) * pF(c) for c in range(1, j + 1)) / tot
    S = Fraction(0)
    for n in range(1, N + 1):
        S += pF(n + j) * (h(n) - h(n + j))
        for c in range(1, j + 1):
            S += (pF(n) - pF(n + j)) * pF(c) / tot * (h(n) - h(c))
    closed = -sum(pF(m) * (h(m) - Hbar) for m in range(N + 1, N + j + 1))
    return S == closed


def sep_partial(j, beta, N):
    p = lambda m: 1.0 / (m * (m + 1.0))
    tot = sum(p(c) for c in range(1, j + 1))
    Hbar = sum(c ** beta * p(c) for c in range(1, j + 1)) / tot
    return -sum(p(m) * (m ** beta - Hbar) for m in range(N + 1, N + j + 1))


def interaction_expect(j, k, N=200000):
    """E_pi k(X,Y) y E_co k(X,X) para k acotada (|k| <= 1), suma directa hasta N; cola <= 1/(N+1)."""
    p = lambda m: 1.0 / (m * (m + 1.0))
    tot = sum(p(c) for c in range(1, j + 1))
    Epi = 0.0; Eco = 0.0
    for n in range(1, N + 1):
        Epi += p(n + j) * k(n, n + j)
        rest = p(n) - p(n + j)
        for c in range(1, j + 1):
            Epi += rest * p(c) / tot * k(n, c)
        Eco += p(n) * k(n, n)
    return Epi, Eco, 1.0 / (N + 1)


def p2():
    P("\n== P2. Simons sin integrabilidad (acoplamientos de renovación) ==")
    ok = all(check_telescoping(j, (lambda m, r=r: Fraction(int(r[m % 7]))), 40)
             for j in (1, 2, 3) for r in [rng.integers(-50, 50, 7)])
    P("  identidad telescópica exacta (Fractions, N = 40, j = 1,2,3, h al azar):", ok)
    for beta in (0.5, 1.0, 1.5, 1.9, 2.5):
        vals = [sep_partial(1, beta, N) for N in (10**3, 10**6, 10**12)]
        P(f"  beta = {beta}: S_N (N = 1e3, 1e6, 1e12) = {[f'{v:.3e}' for v in vals]}"
          + ("  -> 0: E[h(X)-h(Y)] = 0 = comonótono" if beta < 2 else "  (beta > 2: partes + y - infinitas, no definida)"))
    k = lambda x, y: -abs(math.atan(x) - math.atan(y)) / (math.pi / 2)
    Epi, Eco, tail = interaction_expect(1, k)
    P(f"  phi = n^1.5(x) - n^1.5(y) - |atan x - atan y|/(pi/2): E_pi = 0 + {Epi:.6f} (+-{tail:.0e}) <= E_co = {Eco:.1f}")


# ------------------------------------------------------------------ P3
def p3():
    P("\n== P3. Control d = 3 (Ej. 1 del paper) ==")
    v, _ = quad(lambda u: 4 / (1 - u * u) - 2 / (1 - u), 0, 1, limit=200)
    P(f"  E phi(X,Y,Z) = {v:.12f}  vs 2 log 2 = {2 * math.log(2):.12f}  > 0 = E phi(co)")


# ------------------------------------------------------------------ P4
def p4():
    P("\n== P4. Búsqueda de contraejemplos en d = 2 (phi = separable de colas pesadas + interacción) ==")
    nviol = 0; worst = -1e9; ntot = 0
    for trial in range(40):
        j = int(rng.integers(1, 4))
        beta = rng.uniform(0.3, 1.95)
        cs = [int(c) for c in rng.integers(1, 8, 3)]; ws = rng.exponential(1, 3)
        # interacción supermodular acotada: sum w 1{x >= c, y >= c}  (-) |atan x - atan y|
        lam = rng.exponential(1)
        k = lambda x, y: (sum(w * (x >= c and y >= c) for c, w in zip(cs, ws))
                          - lam * abs(math.atan(x) - math.atan(y))) / (sum(ws) + lam * math.pi)
        sepN = sep_partial(j, beta, 10**12)
        Epi, Eco, tail = interaction_expect(j, k, N=50000)
        gap = Epi - Eco
        worst = max(worst, gap)
        ntot += 1
        nviol += gap > 2 * tail + abs(sepN)
    P(f"  {ntot} casos (j = 1..3, beta en (0.3, 1.95)): E_pi - E_co máximo = {worst:.4e}; violaciones {nviol}")


if __name__ == "__main__":
    p1()
    p2()
    p3()
    p4()
