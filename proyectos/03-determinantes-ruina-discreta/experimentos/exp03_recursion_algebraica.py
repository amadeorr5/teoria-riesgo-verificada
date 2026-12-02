"""exp03: implementa literalmente la construcción algebraica de PRUEBA.md
(alpha_j, beta_j vía sigma_j, tau_j y productos P_{i,j} de matrices S_l) y
verifica en racionales exactos:
  - Lema 1 (cotas), Lema 2(d) (las filas r(u) resuelven la recurrencia),
  - M_N A_N = I y D_N = (-1)^N / prod beta_j,
  - que beta_j coincide con el de exp01 (sistema lineal de la cadena matada),
incluyendo leyes defectivas (sum h < 1).
"""
import random
from fractions import Fraction as F
from exp01_formula_producto import D, xs, ys, beta as beta_lineal

I2 = ((F(1), F(0)), (F(0), F(1)))


def mul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def construir(h, J):
    hk = lambda k: h[k] if k < len(h) else F(0)
    S = []
    for j in range(J):
        # P_{i,j} para i <= j
        P = {j: I2}
        for i in range(j - 1, -1, -1):
            P[i] = mul(S[i], P[i + 1])
        sig = sum(hk(k) * P[j + 2 - k][0][0] for k in range(2, j + 2))
        tau = sum(hk(k) * P[j + 2 - k][0][1] for k in range(2, j + 2))
        a = (hk(1) + tau) / (1 - sig)
        b = hk(0) / (1 - sig)
        assert a >= 0 and h[0] <= b <= 1 and a + b <= 1, "Lema 1"
        for i in range(j + 1):
            c, d = P[i][0]
            assert c >= 0 and d >= 0 and c + d <= 1, "Lema 1 (P)"
        S.append(((a, b), (F(1), F(0))))
    return S


def chequear(h, N):
    S = construir(h, N + 1)
    hk = lambda k: h[k] if k < len(h) else F(0)
    # filas r(u)
    P = {N: I2}
    for i in range(N - 1, -1, -1):
        P[i] = mul(S[i], P[i + 1])
    r = [P[u][0] for u in range(N + 1)] + [(F(0), F(1))]
    for u in range(N):
        lhs = r[u]
        rhs = tuple(sum(hk(k) * r[u + 2 - k][c] for k in range(0, u + 2)) for c in range(2))
        assert lhs == rhs, "Lema 2(d)"
    x, y = xs(h, N + 1), ys(h, N + 1)
    M = ((x[N], y[N]), (x[N + 1], y[N + 1]))
    A = (r[0], r[1])
    assert mul(M, A) == I2, "M_N A_N = I"
    prod = F(1)
    for j in range(N):
        prod *= S[j][0][1]
    dN = x[N] * y[N + 1] - x[N + 1] * y[N]
    assert dN * prod == (-1) ** N, "formula producto"
    return [S[j][0][1] for j in range(N)]


if __name__ == "__main__":
    rng = random.Random(11)
    n = 0
    for t in range(300):
        L = rng.randint(1, 7)
        w = [rng.randint(0, 12) for _ in range(L + 1)]
        w[0] = rng.randint(1, 12)
        s = sum(w) + (rng.randint(0, 10) if rng.random() < 0.3 else 0)  # a veces defectiva
        h = [F(v, s) for v in w]
        N = rng.randint(1, 18)
        bs = chequear(h, N)
        if t < 60 and sum(h) == 1:
            for j in range(min(N, 8)):
                assert bs[j] == beta_lineal(h, j), "beta algebraico = beta probabilistico"
        n += 1
    print(f"exp03: {n} leyes (algunas defectivas), N<=18: Lema 1, Lema 2(d), M_N A_N = I y D_N = (-1)^N/prod beta OK")
