"""Revisión independiente del certificado del Teorema 11 (proyecto 06). No reutiliza el código del autor
salvo en C3, donde se importa comun/genera a propósito para medir su redondeo contra un valor exacto.

Uso: python experimentos/revision.py [certificado/cert_p4993_F1280.npz]

C1. Definición: N(2^R) desde P(x) = prod_j V(x^{2^j}) (serie, racionales exactos) contra la fórmula
    (5.7) del paper (perfiles l_j, suma directa sobre todos los perfiles) contra mi suma de acarreos
    de arriba hacia abajo (bloque final e_0 = 1, e_i <= 2 e_{i-1}, largo L <= R).
C2. Modelo matricial del autor, recalculado por mí con Fractions SIN redondeo: estados (f', f), entradas
    C(n,k) 2^-n (4t)^f', fuente C(n,2f') 2^-n t^f', cota t + t^2 (1 + 8 D(1,1) + 16 D(2,1)); con F y
    banda grandes debe dar EXACTAMENTE N(2^{r+1}); con banda/F chicos, <= N(2^{r+1}).
C3. Redondeo: la iteración entera del autor (comun/genera) a parámetros chicos contra el valor exacto
    con la MISMA banda y F: debe ser <= y muy cercana. Más: control de la tabla binomial completa.
C4. Casos predecibles: p = 0,45 (g ~ 0,585 < 1: el certificado debe FALLAR) y p = 0,495, F = 160
    (0,8409 según la tabla de INTENTOS).
C5. El npz del certificado: y final, márgenes de overflow, y la cota final recalculada con Fraction.
"""
import sys
import os
import itertools
from fractions import Fraction
from math import comb, isqrt
from functools import lru_cache


def P(*z):
    print(*z, flush=True)


# ------------------------------------------------------------------ C1
def v_coeffs(t, n):
    """v_a, a <= n, de V = 1/(1 - t x V(x^2)), exacto."""
    v = [Fraction(0)] * (n + 1)
    v[0] = Fraction(1)
    # V = 1 + t x V(x^2) V(x): v_a = t * sum_{2i + j = a - 1} v_i v_j
    for a in range(1, n + 1):
        s = Fraction(0)
        for i in range(0, (a - 1) // 2 + 1):
            s += v[i] * v[a - 1 - 2 * i]
        v[a] = t * s
    return v


def N_series(t, n):
    """N(z), z <= n, de prod_j V(x^{2^j})."""
    v = v_coeffs(t, n)
    Pz = [Fraction(0)] * (n + 1); Pz[0] = Fraction(1)
    j = 0
    while (1 << j) <= n:
        step = 1 << j
        new = [Fraction(0)] * (n + 1)
        for z in range(n + 1):
            if Pz[z] == 0:
                continue
            for a in range(0, (n - z) // step + 1):
                new[z + a * step] += Pz[z] * v[a]
        Pz = new
        j += 1
    return Pz


def N_profiles(t, m):
    """(5.7): suma sobre perfiles l_j >= 0 con sum l_j 2^j = m de t^{sum l} prod_j C(l_j + l_{j+1}, l_j)."""
    K = m.bit_length()
    tot = Fraction(0)

    def rec(j, rest, prof):
        nonlocal tot
        if j < 0:
            if rest == 0:
                w = t ** sum(prof)
                for a, b in zip(prof, prof[1:]):
                    w *= comb(a + b, a)
                tot += w
            return
        for l in range(rest // (1 << j) + 1):
            rec(j - 1, rest - l * (1 << j), prof + [l])

    rec(K - 1, m, [])   # prof está de j alto a j bajo; el producto de binomiales es simétrico
    return tot


def N_carries(t, R):
    """Mi lectura de arriba hacia abajo: N(2^R) = t + sum_{L=1..R} sum_e t^{1+sum e} prod_{i=1}^{L-1} C(a_i + a_{i+1}, a_i),
    a_i = 2 e_{i-1} - e_i (e_L = 0), e_0 = 1, 1 <= e_i <= 2 e_{i-1}."""
    tot = t

    def rec(e, L):
        nonlocal tot
        # cerrar aquí: L = len(e)
        if L <= R:
            a = [2 * e[i - 1] - (e[i] if i < len(e) else 0) for i in range(1, len(e) + 1)]
            w = t ** (1 + sum(e))
            for i in range(len(a) - 1):
                w *= comb(a[i] + a[i + 1], a[i])
            tot += w
        if L + 1 <= R:
            for nxt in range(1, 2 * e[-1] + 1):
                rec(e + [nxt], L + 1)

    rec([1], 1)
    return tot


# ------------------------------------------------------------------ C2
def band(f, F, Bfun):
    b = Bfun(f)
    return range(max(1, f - b), min(2 * f, f + b, F) + 1)


def exact_matrix_bound(t, F, r, Bfun):
    """Iteración exacta (Fractions) D_{k+1} = s + T D_k, D_0 = 0, k = r, y la cota final."""
    states = [(fp, f) for f in range(1, F + 1) for fp in band(f, F, Bfun)]
    sset = set(states)
    src = {}
    rows = {}
    for (fp, f) in states:
        n0 = 2 * f + fp
        src[(fp, f)] = Fraction(comb(n0, 2 * fp), 2 ** n0) * t ** fp
        rows[(fp, f)] = [((fpp, fp), Fraction(comb(2 * f + fp - fpp, 2 * fp - fpp), 2 ** (2 * f + fp - fpp)) * (4 * t) ** fp)
                         for fpp in band(fp, F, Bfun) if (fpp, fp) in sset]
    D = {s: Fraction(0) for s in states}
    for _ in range(r):
        D = {s: src[s] + sum(w * D[c] for c, w in rows[s]) for s in states}
    return t + t * t * (1 + 8 * D[(1, 1)] + 16 * D[(2, 1)])


def main():
    # ---------------- C1
    P("== C1. Definición: serie vs (5.7) vs acarreos ==")
    for t in (Fraction(6, 25), Fraction(1, 4), Fraction(1, 7)):
        Ns = N_series(t, 2 ** 7)
        for R in range(0, 8):
            a, b = Ns[2 ** R], N_profiles(t, 2 ** R) if R <= 6 else None
            c = N_carries(t, R) if R >= 1 else None
            ok = (b is None or a == b) and (c is None or a == c)
            if not ok:
                P("   DISTINTO", t, R, a, b, c)
        # también algunos z no potencia de 2, contra (5.7)
        okz = all(Ns[z] == N_profiles(t, z) for z in (3, 5, 6, 7, 11, 13, 21, 37, 45))
        P(f"  t = {t}: N(2^R), R <= 7: serie = acarreos (y = (5.7) para R <= 6): OK; z no diádicos vs (5.7): {okz}; "
          f"N(2^7) = {float(Ns[128]):.10f}")

    # ---------------- C2
    P("\n== C2. Modelo matricial sin redondeo ==")
    wide = lambda f: 10 ** 6
    for t in (Fraction(6, 25), Fraction(1, 4)):
        Ns = N_series(t, 2 ** 8)
        for r in range(1, 7):
            exact = exact_matrix_bound(t, 2 ** r, r, wide)   # e_i <= 2^i, i <= r: F = 2^r no trunca
            assert exact == Ns[2 ** (r + 1)], (t, r, float(exact), float(Ns[2 ** (r + 1)]))
        P(f"  t = {t}: cota matricial con F, banda grandes = N(2^(r+1)) EXACTO para r = 1..6: OK")
        Bauth = lambda f: isqrt(81 * f // 4) + 1
        r = 7
        for F in (2, 4, 8, 16):
            val = exact_matrix_bound(t, F, r, Bauth)
            P(f"    r = {r}, F = {F}, banda del autor: {float(val):.12f} <= N(2^8) = {float(Ns[256]):.12f}: {val <= Ns[256]}")

    # ---------------- C3 / C4 (usa el código del autor, a propósito)
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "certificado")
    sys.path.insert(0, here)
    import numpy as np
    import scipy.sparse as sps
    from comun import tabla_binomial, cota_final, estados, B as Bc
    from genera import construir, paso
    P("\n== C3. Redondeo del autor contra el valor exacto con la misma banda y F ==")
    Bl = tabla_binomial(3 * 64 + 2)
    bad = 0
    for n in range(Bl.shape[0]):
        for k in range(n + 1):
            if int(Bl[n, k]) * (1 << n) > comb(n, k) << 62:
                bad += 1
    P(f"  tabla binomial completa n <= 194: entradas que NO son cota inferior: {bad}")
    Bauth = lambda f: isqrt(81 * f // 4) + 1
    for (pn, pd, F, r) in ((49, 100, 24, 60), (4993, 10000, 20, 40), (1, 2, 16, 50)):
        p = Fraction(pn, pd); t = p * (1 - p)
        idx, indptr, indices, data, src = construir(t, F)
        n = len(idx)
        A1 = sps.csr_matrix((data >> 24, indices, indptr), shape=(n, n))
        A0 = sps.csr_matrix((data & ((1 << 24) - 1), indices, indptr), shape=(n, n))
        y = np.zeros(n, dtype=np.int64)
        for _ in range(r):
            y = paso(A1, A0, src, y)
        g_int = cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))
        g_ex = exact_matrix_bound(t, F, r, Bauth)
        P(f"  p = {p}, F = {F}, r = {r}: entera {float(g_int):.15f} <= exacta {float(g_ex):.15f}: {g_int <= g_ex}; "
          f"diferencia {float(g_ex - g_int):.2e}")

    P("\n== C4. Casos predecibles (iteración entera del autor) ==")
    for (pn, pd, F, r, esperado) in ((45, 100, 80, 400, "0,5849 (falla, < 1)"), (495, 1000, 160, 3000, "0,8409")):
        p = Fraction(pn, pd); t = p * (1 - p)
        idx, indptr, indices, data, src = construir(t, F)
        n = len(idx)
        A1 = sps.csr_matrix((data >> 24, indices, indptr), shape=(n, n))
        A0 = sps.csr_matrix((data & ((1 << 24) - 1), indices, indptr), shape=(n, n))
        y = np.zeros(n, dtype=np.int64)
        for _ in range(r):
            y = paso(A1, A0, src, y)
        g = cota_final(t, int(y[idx[(1, 1)]]), int(y[idx[(2, 1)]]))
        P(f"  p = {p}, F = {F}, r = {r}: g_r = {float(g):.6f} (esperado {esperado}); > 1: {g > 1}")

    # ---------------- C5
    if len(sys.argv) > 1:
        P("\n== C5. El npz del certificado ==")
        cert = np.load(sys.argv[1])
        pn, pd = (int(x) for x in cert["p"]); F, r = int(cert["F"]), int(cert["r"])
        p = Fraction(pn, pd); t = p * (1 - p)
        pos = {}
        for f in range(1, F + 1):
            b = isqrt(81 * f // 4) + 1
            for fp in range(max(1, f - b), min(2 * f, f + b, F) + 1):
                pos[(fp, f)] = len(pos)
        yr = cert[f"y{r}"]
        keys = sorted((int(k[1:]) for k in cert.files if k.startswith("y")))
        mono = all(bool(np.all(cert[f"y{b}"] >= cert[f"y{a}"])) for a, b in zip(keys, keys[1:]))
        g = t + t * t * (1 + Fraction(8 * int(yr[pos[(1, 1)]]) + 16 * int(yr[pos[(2, 1)]]), 2 ** 48))
        P(f"  p = {p}, F = {F}, r = {r}, estados {len(pos)} (npz: {len(yr)}); max y_r = {int(yr.max())} = 2^{np.log2(float(yr.max())):.2f}; "
          f"y_k monótona en los puntos de control: {mono}")
        P(f"  cota recalculada: {g.numerator}/{g.denominator} = {float(g):.12f} > 1: {g > 1}")
        P(f"  margen de overflow int64 en A1@y1: fila <= 330 términos, A1 < 2^24, y1 < 2^{np.log2(float(yr.max())) - 24:.1f} "
          f"-> < 2^{24 + np.log2(float(yr.max())) - 24 + np.log2(330):.1f} (< 2^63)")
        # monotonía en t: N(2^R) polinomio de coeficientes >= 0 => vale para todo p en [0,4993; 1/2)
        P(f"  t(0,4993) = {t} = {float(t):.8f} <= 1/4")


if __name__ == "__main__":
    main()
