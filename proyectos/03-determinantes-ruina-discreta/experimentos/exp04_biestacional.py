"""exp04: modelo bi-estacional con prima 2 (Alencenovič–Grigutis, arXiv:2104.14771v1).

Cadena a tiempos pares: u -> u + 4 - X - Y, con ruina si u + 2 - X <= 0 o si
u + 4 - X - Y <= 0.  Núcleo P(u,k), k >= 1:
    P(u,k) = s_{u+4-k} - [k=1](x_{u+3} y0 + x_{u+2} y1) - [k=2] x_{u+2} y0.
Esa es la ecuación (2) del paper.

Caso A (s0 > 0, Thm 2 / Conjetura 1).  D_n = det[alpha_{n+k}-alpha_n, beta.., gamma..]_{k=1..3}.
  Predicción (PRUEBA.md §9): D_n = (-1)^{n+1} L(R_n) / (s0 prod_{j<n} p_j), con
  L(f) = f0 + a f1 + b f2 + s0 f3, a = S(2) + Xb(2) y0 + Xb(1) y1, b = S(1) + Xb(1) y0
  (S = cdf de X+Y, Xb = 1 - cdf de X), R_n(u) = P_u(llegar a [n,oo) sin ruina) y
  p_j = P_j(primera entrada a [j+1,oo) en j+4).
Caso B (s0 = 0 < s1, Thm 3 / Conjetura 2).  Dbar_n = det 2x2.
  Predicción: Dbar_n = L'(R_n) / (c prod_{j<n} p_j), con c = s1 + Xb(1) y0,
  L'(f) = f0 + a f1 + c f2 y p_j = P_j(primera entrada a [j+1,oo) en j+3).
R_n y p_j se calculan aparte, resolviendo sistemas lineales de la cadena matada
(no a partir de las sucesiones del paper).
"""
import random
import sys
from fractions import Fraction as F


def conv(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def get(v, k):
    return v[k] if 0 <= k < len(v) else F(0)


def cdf(v, k):
    return sum((get(v, i) for i in range(0, k + 1)), F(0))


def nucleo(xp, yp):
    s = conv(xp, yp)
    y0, y1 = get(yp, 0), get(yp, 1)

    def P(u, k):
        if k < 1 or k > u + 4:
            return F(0)
        v = get(s, u + 4 - k)
        if k == 1:
            v -= get(xp, u + 3) * y0 + get(xp, u + 2) * y1
        if k == 2:
            v -= get(xp, u + 2) * y0
        return v
    return P, s


def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[col])]
    return [M[i][n] for i in range(n)]


def absorcion(P, start, nivel, objetivo, kap):
    """Probabilidad de, desde 'start', entrar a [nivel, oo) sin ruina; si objetivo
    no es None, sólo cuenta la entrada exacta en 'objetivo'.  Estados transitorios
    {1..nivel-1}; el arranque puede ser 0."""
    if start >= nivel:
        return F(1) if objetivo is None or objetivo == start else F(0)
    trans = list(range(1, nivel))
    idx = {u: i for i, u in enumerate(trans)}

    def r_one(u):
        tot = F(0)
        for k in range(nivel, u + kap + 1):
            if objetivo is None or k == objetivo:
                tot += P(u, k)
        return tot
    if trans:
        A = [[F(0)] * len(trans) for _ in trans]
        b = [F(0)] * len(trans)
        for u in trans:
            A[idx[u]][idx[u]] += 1
            for v in trans:
                A[idx[u]][idx[v]] -= P(u, v)
            b[idx[u]] = r_one(u)
        val = solve(A, b)
    else:
        val = []
    if start == 0:
        return r_one(0) + sum((P(0, v) * val[idx[v]] for v in trans), F(0))
    return val[idx[start]]


def det(m):
    m = [row[:] for row in m]
    n = len(m)
    d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if m[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            m[c], m[p] = m[p], m[c]
            d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            m[r] = [a - f * b for a, b in zip(m[r], m[c])]
    return d


def caso_A(xp, yp, nmax):
    s = conv(xp, yp)
    s0 = s[0]
    y0, y1 = get(yp, 0), get(yp, 1)
    a = cdf(s, 2) + (1 - cdf(xp, 2)) * y0 + (1 - cdf(xp, 1)) * y1
    b = cdf(s, 1) + (1 - cdf(xp, 1)) * y0
    al = [F(1), F(0), F(0), -1 / s0]
    be = [F(0), F(1), F(0), -a / s0]
    ga = [F(0), F(0), F(1), -b / s0]
    for n in range(4, nmax + 4):
        S = lambda v: sum(get(s, n - k) * v[k] for k in range(1, n))
        al.append((al[n - 4] - S(al)) / s0)
        be.append((be[n - 4] - S(be) + get(xp, n - 1) * y0 + get(xp, n - 2) * y1) / s0)
        ga.append((ga[n - 4] - S(ga) + get(xp, n - 2) * y0) / s0)
    D = [det([[al[n + k] - al[n], be[n + k] - be[n], ga[n + k] - ga[n]] for k in (1, 2, 3)])
         for n in range(nmax + 1)]
    P, _ = nucleo(xp, yp)
    ok = True
    prod = F(1)
    for n in range(nmax + 1):
        R = [absorcion(P, u, n, None, 4) for u in range(4)]
        pred = (-1) ** (n + 1) * (R[0] + a * R[1] + b * R[2] + s0 * R[3]) / (s0 * prod)
        if pred != D[n]:
            ok = False
            print("  A: discrepancia n =", n, float(D[n]), float(pred))
            break
        prod *= absorcion(P, n, n + 1, n + 4, 4)
    return D, ok


def caso_B(xp, yp, nmax):
    s = conv(xp, yp)
    assert s[0] == 0 and s[1] > 0
    s1 = s[1]
    y0, y1 = get(yp, 0), get(yp, 1)
    c = s1 + (1 - cdf(xp, 1)) * y0
    a = cdf(s, 2) + (1 - cdf(xp, 2)) * y0 + (1 - cdf(xp, 1)) * y1
    al = [F(1), F(0), -1 / c]
    be = [F(0), F(1), -a / c]
    for n in range(3, nmax + 3):
        S = lambda v: sum(get(s, n + 1 - k) * v[k] for k in range(1, n))
        al.append((al[n - 3] - S(al) + get(xp, n - 1) * y0 * al[2]) / s1)
        be.append((be[n - 3] - S(be) + get(xp, n) * y0 + get(xp, n - 1) * y1
                   + get(xp, n - 1) * y0 * be[2]) / s1)
    D = [det([[al[n + k] - al[n], be[n + k] - be[n]] for k in (1, 2)]) for n in range(nmax + 1)]
    P, _ = nucleo(xp, yp)
    ok = True
    prod = F(1)
    for n in range(nmax + 1):
        R = [absorcion(P, u, n, None, 3) for u in range(3)]
        pred = (R[0] + a * R[1] + c * R[2]) / (c * prod)
        if pred != D[n]:
            ok = False
            print("  B: discrepancia n =", n, float(D[n]), float(pred))
            break
        prod *= absorcion(P, n, n + 1, n + 3, 3)
    return D, ok


def ley(rng, L, cero=True):
    w = [rng.randint(1, 9) for _ in range(L + 1)]
    if not cero:
        w[0] = 0
    t = sum(w)
    return [F(v, t) for v in w]


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    fa = fb = conjA_impresa = conjB = 0
    for t in range(m):
        xp, yp = ley(rng, rng.randint(1, 5)), ley(rng, rng.randint(1, 5))
        D, ok = caso_A(xp, yp, nmax)
        fa += not ok
        if t == 0:
            print("caso A, D_0..D_5:", [str(v) for v in D[:3]], [f"{float(v):.4g}" for v in D[:6]])
        # Conjetura 1 tal como está impresa: 1 <= D_{2n} <= D_{2n+2}, -1 >= D_{2n+1} >= D_{2n+3}
        if not all(1 <= D[2 * k] for k in range(nmax // 2 + 1)):
            conjA_impresa += 1
        # caso B: X sin 0 o Y sin 0, con s1 > 0
        if rng.random() < 0.5:
            xp2, yp2 = ley(rng, rng.randint(1, 5), cero=False), ley(rng, rng.randint(1, 5))
        else:
            xp2, yp2 = ley(rng, rng.randint(1, 5)), ley(rng, rng.randint(1, 5), cero=False)
        D2, ok2 = caso_B(xp2, yp2, nmax)
        fb += not ok2
        if not (1 <= D2[0] and all(D2[k] <= D2[k + 1] for k in range(nmax))):
            conjB += 1
    print(f"{m} pares (X,Y), n <= {nmax}:")
    print(f"  caso A: fallas de la fórmula = {fa};  leyes donde falla '1 <= D_(2n)' (Conj. 1 impresa) = {conjA_impresa}")
    print(f"  caso B: fallas de la fórmula = {fb};  fallas de la Conjetura 2 = {conjB}")
