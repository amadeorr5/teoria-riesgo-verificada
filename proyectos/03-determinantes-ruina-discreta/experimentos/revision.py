"""Revisión independiente R14 (2026-12-02) del proyecto 03.

Escrito sin mirar exp01-exp04. Todo en racionales exactos (fractions.Fraction).

1. Grigutis-Jankauskas (arXiv:2102.06987, ecs. (5), (6), (8)): construye x_n, y_n,
   D_n = x_n y_{n+1} - x_{n+1} y_n tal cual el paper y testea la Conjetura 1 y
   la fórmula D_{j+1} = -D_j (1 - sigma_j)/h0 con sigma_j de PRUEBA.md §7.
2. Prima kappa general (PRUEBA.md §8): W_n = det[v_n; ...; v_{n+kappa-1}].
3. Teorema G (PRUEBA.md §9.1): núcleos P(u,k) que dependen de u.
4. Bi-estacional (arXiv:2104.14771v1, p. 5-7): alpha..gamma (s0 > 0) y
   alpha-bar, beta-bar (s0 = 0 < s1) con las recurrencias impresas, D_n como
   determinante de la matriz de (8) y (9). Testea las Conjeturas 1 y 2 impresas.
"""
import random
from fractions import Fraction as F

random.seed(20261202)


def det(M):
    """Determinante exacto por eliminación gaussiana."""
    M = [row[:] for row in M]
    n = len(M)
    s = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            s = -s
        s *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return s


def rand_law(support, total=1, h0min=None, odd_bias=False):
    w = [random.randint(0, 20) for _ in range(support)]
    if odd_bias:
        w = [wi * (8 if k % 2 else 1) for k, wi in enumerate(w)]
    w[0] = max(w[0], 1)
    if h0min is not None:
        w[0] = h0min
    S = sum(w)
    return [F(wi, S) * total for wi in w]


def hk(h, k):
    return h[k] if 0 <= k < len(h) else F(0)


# ---------------------------------------------------------------- 1. GJ
def gj_xy(h, N):
    x = [F(1), F(0)]
    y = [F(0), F(1)]
    for n in range(2, N + 1):
        for f in (x, y):
            f.append((f[n - 2] - sum(hk(h, n - i) * f[i] for i in range(1, n))) / h[0])
    return x, y


def gj_D(h, N):
    x, y = gj_xy(h, N + 1)
    return [x[n] * y[n + 1] - x[n + 1] * y[n] for n in range(N + 1)], x, y


def conj1(D):
    """1 <= D_2n <= D_2n+2 y D_2n+3 <= D_2n+1 <= -1 (Conj. 1 de GJ)."""
    for n in range(len(D)):
        if n % 2 == 0:
            if D[n] < 1 or (n + 2 < len(D) and D[n + 2] < D[n]):
                return False
        else:
            if D[n] > -1 or (n + 2 < len(D) and D[n + 2] > D[n]):
                return False
    return True


def check_sigma_formula(h, D, x, y, N):
    """D_{j+1} = -D_j (1 - sigma_j)/h0 con c_{i,j} de PRUEBA.md §7, y 1 - sigma_j >= h0."""
    for j in range(N):
        c = lambda i: (x[i] * y[j + 1] - y[i] * x[j + 1]) / D[j]
        sig = sum(hk(h, j + 2 - i) * c(i) for i in range(1, j + 1))
        if D[j + 1] != -D[j] * (1 - sig) / h[0] or 1 - sig < h[0]:
            return False
    return True


def section1():
    N = 18
    fails = fails_formula = total = 0
    cases = []
    for _ in range(250):
        cases.append(rand_law(random.randint(2, 8)))
    for _ in range(150):
        cases.append(rand_law(random.randint(3, 8), h0min=1, odd_bias=True))  # h0 chico, impares
    for _ in range(100):
        cases.append(rand_law(random.randint(2, 7), total=F(random.randint(1, 9), 10)))  # defectivas
    # adversariales a mano
    cases += [
        [F(1, 100), F(0), F(0), F(99, 100)],          # E Z ~ 3, mucha masa en 3
        [F(1, 1000), F(999, 1000)],                    # Bernoulli casi degenerada en 1
        [F(1, 2), F(0), F(1, 2)],                      # sin masa impar (caso trivial del paper)
        [F(1, 3), F(1, 3), F(1, 3)],
        [F(1, 10)] + [F(0)] * 6 + [F(9, 10)],          # salto grande
        [F(1, 50), F(0), F(0), F(0), F(0), F(49, 50)],
        [F(1)],                                        # Z = 0
        [F(1, 2), F(0), F(0), F(0), F(0), F(0), F(0), F(0), F(0), F(1, 2)],
    ]
    # geométrica truncada
    p = F(1, 4)
    cases.append([p * (1 - p) ** k for k in range(30)])
    for h in cases:
        total += 1
        D, x, y = gj_D(h, N)
        if not conj1(D):
            fails += 1
            print("FALLA Conj.1", h)
        if not check_sigma_formula(h, D, x, y, N):
            fails_formula += 1
            print("FALLA fórmula", h)
    # control: sin la hipótesis sum h <= 1 la conclusión puede fallar (no es vacía)
    bad = [F(1, 2), F(0), F(2)]
    Dbad, _, _ = gj_D(bad, 6)
    print(f"[1] GJ: {total} leyes, N<={N}: fallas Conj.1 = {fails}, fallas fórmula sigma = {fails_formula}")
    print(f"    D_0..D_4 = {[str(d) for d in gj_D([F(1,3)]*3, 4)[0]]}  (h=(1/3,1/3,1/3))")
    print(f"    control h=(1/2,0,2) (sum>1): Conj.1 vale? {conj1(Dbad)}; D = {[str(d) for d in Dbad[:5]]}")
    # Observación 2: D_2 = (1-h2)/h0^2
    h = rand_law(5)
    print(f"    D_2 == (1-h2)/h0^2 ? {gj_D(h, 3)[0][2] == (1 - h[2]) / h[0] ** 2}")


# ---------------------------------------------------------------- 2. kappa general
def kappa_W(h, kappa, N):
    L = N + kappa
    X = []
    for r in range(kappa):
        f = [F(int(n == r)) for n in range(kappa)]
        for n in range(kappa, L + 1):
            f.append((f[n - kappa] - sum(hk(h, n - i) * f[i] for i in range(1, n))) / h[0])
        X.append(f)
    v = lambda n: [X[r][n] for r in range(kappa)]
    return [det([v(n + m) for m in range(kappa)]) for n in range(N + 1)]


def check_pattern(W, kappa):
    """W_n de signo ((-1)^(kappa-1))^n, |W_0| = 1 y |W_n| no decreciente."""
    sgn = -1 if kappa % 2 == 0 else 1
    if W[0] != 1:
        return False
    for n in range(len(W)):
        if W[n] == 0 or (W[n] > 0) != (sgn ** n > 0):
            return False
        if n and abs(W[n]) < abs(W[n - 1]):
            return False
    return True


def section2():
    for kappa in (1, 2, 3, 4, 5):
        N = 10 if kappa <= 3 else 7
        fails = 0
        for t in range(40):
            h = rand_law(random.randint(2, kappa + 5), h0min=1 if t % 2 else None, odd_bias=bool(t % 3 == 0))
            if t % 5 == 0:
                h = [hi * F(7, 10) for hi in h]
            if not check_pattern(kappa_W(h, kappa, N), kappa):
                fails += 1
        print(f"[2] kappa={kappa}: 40 leyes, n<={N}: fallas = {fails}")


# ---------------------------------------------------------------- 3. Teorema G
def thmG_W(P, kappa, N):
    """P(u,k) para 1<=k<=u+kappa; e^(r) solución armónica; W_n."""
    L = N + kappa
    E = []
    for r in range(kappa):
        f = [F(int(m == r)) for m in range(kappa)]
        for n in range(kappa, L + 1):
            u = n - kappa
            rest = f[u] - sum(P(u, k) * f[k] for k in range(1, n))
            f.append(rest / P(u, n))
        E.append(f)
    v = lambda n: [E[r][n] for r in range(kappa)]
    return [det([v(n + m) for m in range(kappa)]) for n in range(N + 1)]


def section3():
    for kappa in (1, 2, 3, 4):
        N = 8 if kappa <= 3 else 6
        fails = 0
        for _ in range(30):
            cache = {}

            def P(u, k, cache=cache):
                if u not in cache:
                    w = [random.randint(0, 9) for _ in range(u + kappa)]
                    w[-1] = max(w[-1], 1) if random.random() < .5 else random.randint(1, 2)
                    tot = sum(w) + random.randint(0, 10)  # defecto (ruina) arbitrario
                    cache[u] = [F(wi, tot) for wi in w]
                return cache[u][k - 1]
            if not check_pattern(thmG_W(P, kappa, N), kappa):
                fails += 1
        print(f"[3] Teorema G kappa={kappa}: 30 núcleos dependientes de u, n<={N}: fallas = {fails}")


# ---------------------------------------------------------------- 4. bi-estacional
def conv(x, y, n):
    return sum(hk(x, i) * hk(y, n - i) for i in range(n + 1))


def cdf(p, u):
    return sum(hk(p, i) for i in range(u + 1))


def biseasonal_s0pos(x, y, N):
    """Teorema 2 de Alencenovič-Grigutis (p. 5-6), tal cual: alpha, beta, gamma."""
    s = lambda n: conv(x, y, n) if n >= 0 else F(0)
    s0 = s(0)
    S = lambda u: sum(s(i) for i in range(u + 1))
    Xb = lambda u: 1 - cdf(x, u)
    a = S(2) + Xb(2) * hk(y, 0) + Xb(1) * hk(y, 1)
    b = S(1) + Xb(1) * hk(y, 0)
    al = [F(1), F(0), F(0), -1 / s0]
    be = [F(0), F(1), F(0), -a / s0]
    ga = [F(0), F(0), F(1), -b / s0]
    for n in range(4, N + 4):
        al.append((al[n - 4] - sum(s(n - k) * al[k] for k in range(1, n))) / s0)
        be.append((be[n - 4] - sum(s(n - k) * be[k] for k in range(1, n))
                   + hk(x, n - 1) * hk(y, 0) + hk(x, n - 2) * hk(y, 1)) / s0)
        ga.append((ga[n - 4] - sum(s(n - k) * ga[k] for k in range(1, n))
                   + hk(x, n - 2) * hk(y, 0)) / s0)
    D = []
    for n in range(N + 1):
        M = [[al[n + m] - al[n], be[n + m] - be[n], ga[n + m] - ga[n]] for m in (1, 2, 3)]
        D.append(det(M))
    return D, a, b, s0


def biseasonal_s0zero(x, y, N):
    """Teorema 3 (p. 6-7); se corrige la errata alpha_{n-3} -> alpha-bar_{n-3}."""
    s = lambda n: conv(x, y, n) if n >= 0 else F(0)
    s1 = s(1)
    S = lambda u: sum(s(i) for i in range(u + 1))
    Xb = lambda u: 1 - cdf(x, u)
    a = S(2) + Xb(2) * hk(y, 0) + Xb(1) * hk(y, 1)
    c = s1 + Xb(1) * hk(y, 0)
    al = [F(1), F(0), -1 / c]
    be = [F(0), F(1), -a / c]
    for n in range(3, N + 3):
        al.append((al[n - 3] - sum(s(n + 1 - k) * al[k] for k in range(1, n))
                   + hk(x, n - 1) * hk(y, 0) * al[2]) / s1)
        be.append((be[n - 3] - sum(s(n + 1 - k) * be[k] for k in range(1, n))
                   + hk(x, n) * hk(y, 0) + hk(x, n - 1) * hk(y, 1)
                   + hk(x, n - 1) * hk(y, 0) * be[2]) / s1)
    D = [det([[al[n + m] - al[n], be[n + m] - be[n]] for m in (1, 2)]) for n in range(N + 1)]
    return D, a, c


def rand_pmf(support, zero0=False):
    w = [random.randint(0, 10) for _ in range(support)]
    w[0] = 0 if zero0 else max(w[0], 1)
    if sum(w) == 0:
        w[1] = 1
    t = sum(w)
    return [F(wi, t) for wi in w]


def mean(p):
    return sum(k * pk for k, pk in enumerate(p))


def section4():
    N = 9
    n_cases = printed_fail = b1_fail = formula_fail = 0
    ex = None
    while n_cases < 40:
        x, y = rand_pmf(random.randint(1, 4)), rand_pmf(random.randint(1, 4))
        if mean(x) + mean(y) >= 4:
            continue
        n_cases += 1
        D, a, b, s0 = biseasonal_s0pos(x, y, N)
        if D[0] != -(1 + a + b + s0) / s0:
            formula_fail += 1
        # conjetura impresa: 1 <= D_2n <= D_2n+2, -1 >= D_2n+1 >= D_2n+3
        if not conj1(D):
            printed_fail += 1
        # versión con signos invertidos (Teorema B1 de PRUEBA.md)
        Dm = [-d for d in D]
        ok = all(Dm[n] != 0 and ((Dm[n] > 0) == (n % 2 == 0)) for n in range(N + 1))
        ok = ok and all(abs(D[n + 1]) >= abs(D[n]) for n in range(N)) and abs(D[0]) > 1
        if not ok:
            b1_fail += 1
        if ex is None:
            ex = (x, y, [float(d) for d in D[:5]])
    print(f"[4a] bi-estacional s0>0, ES<4: {n_cases} pares (X,Y), n<={N}")
    print(f"     D_0 == -(1+a+b+s0)/s0: fallas {formula_fail}; Conj.1 impresa falla en {printed_fail}/{n_cases};"
          f" versión con signo invertido (|D_n| creciente, signo (-1)^(n+1)) falla en {b1_fail}")
    print(f"     ejemplo X={[str(t) for t in ex[0]]}, Y={[str(t) for t in ex[1]]}: D_0..D_4 ~ {ex[2]}")

    n_cases = c2_fail = 0
    while n_cases < 40:
        if random.random() < .5:
            x, y = rand_pmf(random.randint(2, 4), zero0=True), rand_pmf(random.randint(1, 4))
        else:
            x, y = rand_pmf(random.randint(1, 4)), rand_pmf(random.randint(2, 4), zero0=True)
        if conv(x, y, 0) != 0 or conv(x, y, 1) == 0 or mean(x) + mean(y) >= 4:
            continue
        n_cases += 1
        D, a, c = biseasonal_s0zero(x, y, N)
        ok = D[0] == (1 + a + c) / c and D[0] >= 1 and all(D[n] <= D[n + 1] for n in range(N))
        if not ok:
            c2_fail += 1
            print("     FALLA Conj.2", x, y, [float(d) for d in D])
    print(f"[4b] bi-estacional s0=0<s1, ES<4: {n_cases} pares, n<={N}: Conj.2 (y D_0=(1+a+c)/c) falla en {c2_fail}")


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
