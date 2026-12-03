"""Chequeo: la Conjetura 1 de Gervė–Grigutis (MSTA 11(3) (2024) 323–357) es el caso
m_j = -kappa del Teorema R3 (Conjetura 1 de Grigutis–Petkelis, R3_PRUEBA.md).

Modelo GG: X_1..X_N >= 0 enteros, independientes, N-periódicos, prima kappa,
x0^(j) = P(X_j = 0) > 0 (equivale a s0^(N) = P(S_N = 0) > 0), E S_N < N kappa.
Matriz (16) de GG: filas = (13) en cada raíz alpha != 1 de s^{N kappa} = G_{S_N}(s),
|alpha| <= 1, y la fila (11). Columnas: m^(1)_0..m^(1)_{k-1}, m^(2)_0, ..., m^(N)_{k-1}.

Mapa a R3: X_j^GP = X_j - kappa, m_j = -kappa, pi^(j) = m^(j) (pmf de M_j).
Fila R3: (1 - alpha) R(pi; alpha); última fila R(pi; 1).

(A) Exacto (Fraction): para cada columna, la entrada de GG como función de s es
    s^kappa * (entrada de R3 sin el factor (1 - s)) como identidad de funciones
    racionales en s (se compara en 7 valores racionales de s, más que el grado).
    La última fila coincide exactamente.
(B) mpmath, 50 dígitos: raíces, cuenta = N kappa - 1, GG = diag * R3 entrada a
    entrada, valor singular mínimo de GG, y la solución verdadera (iteración de
    valores) resuelve (16) (confirma la transcripción de (16)).
"""
import random
from fractions import Fraction as Fr

import mpmath as mp
import numpy as np

mp.mp.dps = 50


def ley_rand(rng, top):
    w = [rng.randint(1, 9) for _ in range(top + 1)]
    if rng.random() < 0.3:  # huecos en el soporte (pero x0 > 0)
        for t in range(1, top + 1):
            if rng.random() < 0.4:
                w[t] = 0
    S = sum(w)
    return [Fr(a, S) for a in w]


def conv(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def pgf(p, s):
    return sum(c * s ** k for k, c in enumerate(p))


def F(p, u):
    return sum(p[: u + 1]) if u >= 0 else 0


# ---------- matriz de GG, transcrita de (13), (11) y (16) ----------
def fila_GG(leyes, k, s):
    """Fila (13) de GG en s (leyes[j-1] = ley de X_j, j = 1..N)."""
    N = len(leyes)
    fila = []
    for b in range(1, N + 1):  # bloque de m^(b)
        Xb = leyes[N - 1] if b == 1 else leyes[b - 2]  # X_N para b=1, X_{b-1} si b>=2
        if b == 1:
            pref = 1
        else:
            suma = leyes[N - 1]
            for t in range(1, b - 1):  # X_N + X_1 + ... + X_{b-2}
                suma = conv(suma, leyes[t - 1])
            pref = pgf(suma, s) / s ** ((b - 1) * k)
        for i in range(k):
            fila.append(pref * sum(s ** j * F(Xb, j - i) for j in range(i, k)))
    return fila


def fila11_GG(leyes, k):
    N = len(leyes)
    fila = []
    for b in range(1, N + 1):
        Xb = leyes[N - 1] if b == 1 else leyes[b - 2]
        for i in range(k):
            fila.append(sum(Xb[j] * (k - i - j) for j in range(0, k - i) if j < len(Xb)))
    return fila


# ---------- fila de R3 (R3_PRUEBA.md §0), en variables corridas ----------
def fila_R3(leyes, k, s):
    """R(pi; s) sin el factor (1-s). Leyes GP: X_j^GP = X_j - k, m_j = -k.
    T_j usa pi^(j+1); prefijo 1 para j = N y G^GP_{X_N+X_1+..+X_{j-1}} para j <= N-1."""
    N = len(leyes)
    m = -k
    cols = {}
    for j in range(1, N + 1):
        if j == N:
            pref = 1
        else:
            suma = leyes[N - 1]
            for t in range(1, j):
                suma = conv(suma, leyes[t - 1])
            pref = pgf(suma, s) * s ** (-j * k)  # G^GP de j variables corridas en -k
        Xj = leyes[j - 1]
        destino = (j % N) + 1  # pi^(j+1), con pi^(N+1) = pi^(1)
        for i in range(-m):
            # F_{X_j^GP}(m + r) = F_{X_j}(r)
            Tij = s ** m * sum(s ** (r + i) * F(Xj, r) for r in range(0, -m - i))
            cols[(destino, i)] = pref * Tij
    return [cols[(b, i)] for b in range(1, N + 1) for i in range(k)]


def chequeo_exacto(leyes, k):
    for s in [Fr(1, 2), Fr(-1, 3), Fr(2, 7), Fr(3, 5), Fr(-5, 9), Fr(7, 11), Fr(13, 4)]:
        a = fila_GG(leyes, k, s)
        b = fila_R3(leyes, k, s)
        if any(x != s ** k * y for x, y in zip(a, b)):
            return False
    ult = fila_R3(leyes, k, Fr(1))
    return fila11_GG(leyes, k) == ult


# ---------- parte numérica ----------
def raices(leyes, k):
    N = len(leyes)
    S = [1]
    for p in leyes:
        S = conv(S, p)
    deg = max(N * k, len(S) - 1)
    c = [mp.mpf(0)] * (deg + 1)  # coeficientes de s^{Nk} - G_S(s), grado ascendente
    c[N * k] += 1
    for t, v in enumerate(S):
        c[t] -= mp.mpf(v.numerator) / v.denominator
    while c and c[-1] == 0:
        c.pop()
    r = mp.polyroots(list(reversed(c)), maxsteps=400, extraprec=400)
    dentro = [z for z in r if abs(z) <= 1 + mp.mpf(10) ** -30 and abs(z - 1) > mp.mpf(10) ** -20]
    return dentro, S


def tomp(leyes):
    return [[mp.mpf(v.numerator) / v.denominator for v in p] for p in leyes]


def verdad(leyes, k, L=600, it=4000):
    """m^(j)_i = P(M_j = i) por iteración de valores (doble precisión)."""
    N = len(leyes)
    P = [np.array([float(v) for v in p]) for p in leyes]
    g = [np.ones(L) for _ in range(N)]  # g_j(x) = P(M_j <= x)
    for _ in range(it):
        for j in reversed(range(N)):
            nxt = g[(j + 1) % N]
            ext = np.concatenate([nxt, np.ones(len(P[j]) + k + 5)])
            new = np.zeros(L)
            for t, pt in enumerate(P[j]):  # M_j = max(0, X_j - k + M_{j+1})
                idx = np.arange(L) + k - t
                v = np.where(idx >= 0, ext[np.clip(idx, 0, None)], 0.0)
                new += pt * v
            g[j] = new
    pm = [np.diff(np.concatenate([[0.0], gj])) for gj in g]
    return [pm[(b - 1) % N][:k] for b in range(1, N + 1)]


def main():
    rng = random.Random(20261203)
    casos = [(N, k) for N in (1, 2, 3, 4) for k in (1, 2, 3) if N * k <= 9]
    n_ex = n_num = 0
    peor_sv = mp.inf
    peor_res = 0.0
    peor_dif = mp.mpf(0)
    for (N, k) in casos:
        for rep in range(6):
            while True:
                leyes = [ley_rand(rng, rng.randint(1, k + 3)) for _ in range(N)]
                ES = sum(sum(t * v for t, v in enumerate(p)) for p in leyes)
                if ES < N * k:
                    break
            assert chequeo_exacto(leyes, k), (N, k, leyes)
            n_ex += 1
            al, S = raices(leyes, k)
            assert len(al) == N * k - 1, ("cuenta", N, k, len(al))
            M = []
            Rm = []
            for a in al:
                M.append(fila_GG(tomp(leyes), k, a))
                Rm.append([a ** k * x for x in fila_R3(tomp(leyes), k, a)])
            M.append([mp.mpf(x.numerator) / x.denominator for x in fila11_GG(leyes, k)])
            Rm.append([mp.mpf(x.numerator) / x.denominator for x in fila_R3(leyes, k, Fr(1))])
            A = mp.matrix(M)
            B = mp.matrix(Rm)
            dif = max(abs(A[i, j] - B[i, j]) for i in range(A.rows) for j in range(A.cols))
            peor_dif = max(peor_dif, dif)
            sv = min(mp.svd_c(A, compute_uv=False))
            peor_sv = min(peor_sv, sv)
            # la solución verdadera resuelve (16)
            mv = verdad(leyes, k)
            x = mp.matrix([mp.mpf(float(v)) for blk in mv for v in blk])
            rhs = [0] * (N * k - 1) + [N * k - ES]
            res = max(abs((A * x)[i] - (mp.mpf(rhs[i].numerator) / rhs[i].denominator if isinstance(rhs[i], Fr) else rhs[i])) for i in range(A.rows))
            peor_res = max(peor_res, float(res))
            n_num += 1
            print(f"N={N} k={k} rep={rep} raices={len(al)} dif GG-diag*R3={mp.nstr(dif, 3)} "
                  f"sv_min={mp.nstr(sv, 5)} residuo_verdad={float(res):.2e}")
    print(f"\nexactos OK: {n_ex}; numericos: {n_num}; max dif GG vs R3: {mp.nstr(peor_dif, 3)}; "
          f"min sv: {mp.nstr(peor_sv, 5)}; max residuo de la solucion verdadera: {peor_res:.2e}")
    # ejemplo de la nota de GG: N=3, k=1, cuenta det A de (26)
    print("OK")


if __name__ == "__main__":
    main()
