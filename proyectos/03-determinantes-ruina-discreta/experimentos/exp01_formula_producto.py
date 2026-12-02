"""exp01: verificación exacta (racionales) de la conjetura de Grigutis–Jankauskas
y de la fórmula de producto

    D_N = (-1)^N / prod_{j=0}^{N-1} beta_j,

donde beta_j = P_j(la caminata W, matada en W <= 0, entra por primera vez a
[j+1, oo) en el punto j+2).  beta_j se calcula resolviendo un sistema lineal
finito sobre los estados {1, ..., j} (la caminata sube a lo sumo 2 por paso).

Uso: python exp01_formula_producto.py [Nmax] [n_leyes_azar] [semilla]
"""
import sys
import random
from fractions import Fraction as F


def xs(h, nmax):
    """x_0..x_nmax con la recurrencia (5) de Grigutis–Jankauskas."""
    hk = lambda k: h[k] if k < len(h) else F(0)
    x = [F(1), F(0)]
    for n in range(2, nmax + 1):
        s = x[n - 2] - sum(hk(n - i) * x[i] for i in range(1, n))
        x.append(s / h[0])
    return x


def ys(h, nmax):
    hk = lambda k: h[k] if k < len(h) else F(0)
    y = [F(0), F(1)]
    for n in range(2, nmax + 1):
        s = y[n - 2] - sum(hk(n - i) * y[i] for i in range(1, n))
        y.append(s / h[0])
    return y


def D(h, nmax):
    x = xs(h, nmax + 1)
    y = ys(h, nmax + 1)
    return [x[n] * y[n + 1] - x[n + 1] * y[n] for n in range(nmax + 1)]


def solve(A, b):
    """Gauss exacto con Fractions."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [v / piv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]


def beta(h, j):
    """P_j(primera entrada a [j+1,oo) en j+2, sin ruina)."""
    hk = lambda k: h[k] if 0 <= k < len(h) else F(0)
    if j == 0:
        return hk(0)
    # estados 1..j ; v(u) = sum_k h_k v(u+2-k) con v(j+1)=0, v(j+2)=1, v(<=0)=0
    n = j
    A = [[F(0)] * n for _ in range(n)]
    b = [F(0)] * n
    for u in range(1, j + 1):
        A[u - 1][u - 1] += 1
        for v in range(1, j + 1):
            k = u + 2 - v
            if k >= 0:
                A[u - 1][v - 1] -= hk(k)
        if u == j:
            b[u - 1] = hk(0)
    return solve(A, b)[j - 1]


def chequeo(h, nmax):
    d = D(h, nmax)
    ok_conj = True
    for n in range(0, nmax // 2 + 1):
        if 2 * n + 2 <= nmax and not (1 <= d[2 * n] <= d[2 * n + 2]):
            ok_conj = False
        if 2 * n + 3 <= nmax and not (d[2 * n + 3] <= d[2 * n + 1] <= -1):
            ok_conj = False
    prod = F(1)
    ok_prod = True
    for N in range(nmax + 1):
        if d[N] * prod != (-1) ** N:
            ok_prod = False
            break
        prod *= beta(h, N)
    return ok_conj, ok_prod


def ley_azar(rng, L):
    w = [rng.randint(1, 20) for _ in range(L + 1)]
    # a veces masa chica en 0 y masa grande en impares
    if rng.random() < 0.5:
        w[0] = 1
        for k in range(1, L + 1, 2):
            w[k] *= rng.randint(1, 5)
    if rng.random() < 0.3:
        for k in range(1, L + 1):
            if rng.random() < 0.4:
                w[k] = 0
    s = sum(w)
    return [F(v, s) for v in w]


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    m = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    rng = random.Random(seed)
    # ejemplo simbólico chico
    h = [F(1, 3), F(1, 3), F(1, 3)]
    print("D_n (1/3,1/3,1/3):", [str(v) for v in D(h, 6)])
    print("beta_j:", [str(beta(h, j)) for j in range(6)])
    malos_c = malos_p = 0
    for t in range(m):
        L = rng.randint(1, 7)
        h = ley_azar(rng, L)
        if h[0] == 0:
            continue
        oc, op = chequeo(h, nmax)
        malos_c += not oc
        malos_p += not op
        if not (oc and op):
            print("FALLA", [str(v) for v in h], oc, op)
    print(f"Nmax={nmax}, leyes={m}: fallas conjetura={malos_c}, fallas formula producto={malos_p}")
