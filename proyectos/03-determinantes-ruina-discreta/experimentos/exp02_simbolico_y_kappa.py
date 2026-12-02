"""exp02: tres chequeos independientes de la fórmula de producto.

(a) Simbólico (sympy): h = (h0, h1, h2, h3) genéricos (sin imponer suma 1, sólo
    que h es un vector de pesos), N <= 5: D_N * prod_{j<N} beta_j == (-1)^N
    como identidad de funciones racionales.  Nota: la prueba no usa sum h = 1,
    sólo que beta_j se define con el mismo sistema lineal.
(b) Prima kappa general (kappa = 3, 4): el determinante k x k de la tesis de
    Coffman (VU, dir. Grigutis), Conjetura 2, cumple
    D_N = ((-1)^(kappa-1))^N / prod_{j<N} beta_j, con beta_j = P_j(entrar a
    [j+1, oo) en j+kappa).  Racionales exactos.
(c) beta_j -> theta, con -theta la raíz negativa de H(s) = s^2 (prima 2, E Z < 2).
"""
import random
from fractions import Fraction as F
import sympy as sp
import numpy as np


def xs_kappa(h, kappa, nmax):
    """Las kappa sucesiones x^{(0)},...,x^{(kappa-1)} (filas: n)."""
    hk = lambda k: h[k] if k < len(h) else 0
    X = []
    for n in range(nmax + 1):
        if n < kappa:
            X.append([1 if c == n else 0 for c in range(kappa)])
        else:
            row = []
            for c in range(kappa):
                s = X[n - kappa][c] - sum(hk(n - i) * X[i][c] for i in range(1, n))
                row.append(s / h[0])
            X.append(row)
    return X


def beta_kappa(h, kappa, j):
    """P_j(primera entrada a [j+1,oo) en j+kappa, sin ruina); estados 1..j
    (y el estado inicial 0 si j = 0)."""
    hk = lambda k: h[k] if 0 <= k < len(h) else 0
    if j == 0:
        return hk(0)
    n = j
    A = sp.zeros(n, n)
    b = sp.zeros(n, 1)
    for u in range(1, j + 1):
        A[u - 1, u - 1] += 1
        for v in range(1, j + 1):
            k = u + kappa - v
            if k >= 0:
                A[u - 1, v - 1] -= hk(k)
        if u == j:
            b[u - 1] = hk(0)
    return sp.simplify(A.LUsolve(b)[j - 1])


def det_kappa(h, kappa, N):
    X = xs_kappa(h, kappa, N + kappa)
    M = sp.Matrix([X[N + r] for r in range(kappa)])
    return M.det()


def parte_a():
    h = sp.symbols("h0:4", positive=True)
    for N in range(0, 6):
        d = sp.together(det_kappa(list(h), 2, N))
        p = 1
        for j in range(N):
            p *= beta_kappa(list(h), 2, j)
        r = sp.simplify(d * p - (-1) ** N)
        print(f"(a) N={N}: D_N*prod beta - (-1)^N = {r}")


def parte_b(rng):
    for kappa in (3, 4):
        fallas = 0
        for t in range(40):
            L = rng.randint(1, 8)
            w = [rng.randint(1, 9) for _ in range(L + 1)]
            s = sum(w)
            h = [sp.Rational(v, s) for v in w]
            p = sp.Integer(1)
            for N in range(0, 10):
                d = det_kappa(h, kappa, N)
                if d * p != ((-1) ** (kappa - 1)) ** N:
                    fallas += 1
                    print("FALLA", kappa, h, N, d, p)
                    break
                p *= beta_kappa(h, kappa, N)
        print(f"(b) kappa={kappa}: 40 leyes, N<=9, fallas={fallas}")


def parte_c():
    h = [sp.Rational(2, 5), sp.Rational(3, 10), sp.Rational(1, 5), sp.Rational(1, 10)]
    s = sp.symbols("s")
    H = sum(c * s**k for k, c in enumerate(h))
    raices = [complex(r) for r in sp.Poly(H - s**2, s).nroots()]
    neg = [r.real for r in raices if abs(r.imag) < 1e-12 and -1 < r.real < 0]
    bs = [float(beta_kappa(h, 2, j)) for j in range(0, 30, 5)]
    print("(c) E Z =", float(sum(k * c for k, c in enumerate(h))), " raiz negativa:", neg,
          " beta_j (j=0,5,..,25):", [round(b, 10) for b in bs])


if __name__ == "__main__":
    parte_a()
    parte_b(random.Random(7))
    parte_c()
