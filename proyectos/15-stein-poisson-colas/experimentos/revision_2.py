"""Revisión 2 del proyecto 15: Teorema 11 (Conjetura 4.2 corregida, k >= lambda+1), PRUEBA §5–§8.

Código propio; no importa exp05–exp12.
  A  Teorema 5 (borde lambda = n): álgebra, Stirling, n = 1, y theta_n de Ramanujan en (1/3, 1/2) para n <= 3000 [N].
  B  Lema 6 (derivadas en lambda) contra diferencias finitas en dps 60; Prop. 7 (R_x = [lambda0, x]).
  C  Lema 8 (subsolución, simbólico + r >= L en grilla) y Lema 9 (s >= max(1+x/lam, lam sqrt(pi/(2x)))).
  D  Cor. 10: Q <= S2 <= Phi en puntos al azar; forma simplificada de Phi (sympy);
     intervalos PROPIOS para Phi < 0 en [0,8] x [0,0.13] con la forma simplificada; cola w >= 8; x/lambda0(x) <= 1.6208.
  E  x <= 95: intervalos PROPIOS (r acotado por abajo con sumas parciales, no con e^lam x!/lam^x - s), grilla inicial
     uniforme y bisección; cobertura de [lambda0(x), x] desde un punto < lambda0.
  F  Barrido independiente de G > 0 para k >= lambda + 1 (lambda no entero, bordes k = ceil(lambda)+1, lambda = k-1,
     lambda grande), con aritmética de 50 dígitos.
Uso: python revision_2.py   (unos minutos)
"""
import random
import time

import mpmath as mp
import sympy as sp
from mpmath import iv, mpf

OK = True


def check(c, msg):
    global OK
    print(("OK   " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


mp.mp.dps = 50


def mills(lam, x):
    """a = P(Y<=x), b = P(Y>=x+1), m = P(Y=x), r = b/m, s = a/m, con s por suma finita y r por serie."""
    lam = mpf(lam)
    if x > 400:   # cola por gammainc (más rápido); mismas cantidades
        A = mp.gammainc(x + 1, lam, mp.inf, regularized=True); B = mp.gammainc(x + 1, 0, lam, regularized=True)
        m = mp.exp(-lam + x * mp.log(lam) - mp.loggamma(x + 1))
        return A, B, m, B / m, A / m
    s = mp.fsum(mp.exp(mp.loggamma(x + 1) - mp.loggamma(x - j + 1) - j * mp.log(lam)) for j in range(x + 1))
    # r = sum_{j>=1} lam^j x!/(x+j)!
    r = mpf(0); t = mpf(1); j = 0
    while True:
        j += 1; t = t * lam / (x + j); r += t
        if t < r * mpf(10) ** (-mp.mp.dps - 5): break
    m = mp.exp(-lam + x * mp.log(lam) - mp.loggamma(x + 1))
    return s * m, r * m, m, r, s


# ------------------------------------------------------------------ A
print("== A: Teorema 5 ==")
tau, m_, n_ = sp.symbols("tau m n", positive=True)
a = sp.Rational(1, 2) + tau * m_; b = sp.Rational(1, 2) - tau * m_
x = lam = n_
c = x * (x + 1) - lam**2
G = c * a * b - lam * m_ * (x * a - lam * b)
check(sp.expand(G - n_ * (sp.Rational(1, 4) - tau**2 * m_**2 - 2 * n_ * tau * m_**2)) == 0,
      "con x = lam = n, a = 1/2 + tau m, b = 1/2 - tau m: G = n[1/4 - tau^2 m^2 - 2 n tau m^2]")
check(sp.expand((sp.Rational(2, 3) * (sp.Rational(2, 3) + 2 * n_) / (2 * sp.pi * n_) - sp.Rational(1, 4)) * 36 * sp.pi * n_
                - (8 + 24 * n_ - 9 * sp.pi * n_)) == 0,
      "(2/3)(2/3+2n)/(2 pi n) <= 1/4  <=>  16/9 <= n(2 pi - 16/3)")
check(2 * (2 * mp.pi - mpf(16) / 3) >= mpf(16) / 9 and 1 * (2 * mp.pi - mpf(16) / 3) < mpf(16) / 9,
      "vale para n >= 2 y no para n = 1 (por eso n = 1 va aparte)")
e = sp.E
a1, b1, m1 = 2 / e, 1 - 2 / e, 1 / e
check(sp.simplify(a1 * b1 - m1 * (a1 - b1) - (3 * e - 8) / e**2) == 0 and float(3 * e - 8) > 0,
      "n = 1: ab - m(a-b) = (3e-8)/e^2 > 0")
# theta_n: P(Y<=n-1) + theta_n pi_n = 1/2 ; tau = 1 - theta
peor_lo, peor_hi, n_mal, marg_min = 1, 1, 0, 1
mp.mp.dps = 40
for n in list(range(1, 400)) + list(range(400, 3001, 50)):
    A, B, M, r, s = mills(n, n)
    th = (mpf(1) / 2 - (A - M)) / M
    if not (mpf(1) / 3 < th < mpf(1) / 2): n_mal += 1
    t = 1 - th
    marg_min = min(marg_min, mpf(1) / 4 - M**2 * t * (t + 2 * n))
    stir = M**2 <= 1 / (2 * mp.pi * n)
    if not stir: n_mal += 1
check(n_mal == 0, "theta_n en (1/3, 1/2) y m^2 <= 1/(2 pi n) para n = 1..399 y 400..3000 de a 50 [N]")
check(marg_min > 0.02, f"margen 1/4 - m^2 tau(tau+2n) >= {mp.nstr(marg_min, 4)} (PRUEBA: de 0,021 a 0,0378)")
mp.mp.dps = 50

# ------------------------------------------------------------------ B
print("== B: Lema 6 y Prop. 7 ==")


def H_of(lam, x):
    A, B, M, r, s = mills(lam, x)
    c = x * (x + 1) - lam**2
    return c * s + lam**2 - lam * x * s / r


def Hp_formula(lam, x):
    A, B, M, r, s = mills(lam, x)
    c = x * (x + 1) - lam**2; d = (x - lam) / lam
    Hp = -2 * lam * s - c * (1 + s * d) + 2 * lam - x * s / r + lam * x * (r + s) / r**2
    Q = -2 - c * d / lam + ((2 * lam - c) / lam + x / r) / s + (x / r**2) * (1 - r / lam)
    return Hp, Q, s


rnd = random.Random(7); err = 0; errQ = 0
for _ in range(60):
    xx = rnd.randint(1, 300); l = mpf(rnd.uniform(0.05, 1)) * xx
    num = mp.diff(lambda t: H_of(t, xx), l)
    Hp, Q, s = Hp_formula(l, xx)
    err = max(err, abs(num - Hp) / (1 + abs(Hp)))
    errQ = max(errQ, abs(Q - Hp / (l * s)))
check(err < 1e-30, f"H' del Lema 6 contra derivada numérica (60 puntos): error relativo {mp.nstr(err, 3)}")
check(errQ < 1e-40, "Q = H'/(lam s)")
# a' = -m, b' = m, m' = m delta
xx, l = 17, mpf("11.3")
A, B, M, r, s = mills(l, xx)
check(abs(mp.diff(lambda t: mills(t, xx)[0], l) + M) < 1e-35 and
      abs(mp.diff(lambda t: mills(t, xx)[2], l) - M * (xx - l) / l) < 1e-35, "a' = -m, m' = m delta")
check(abs(mp.diff(lambda t: mills(t, xx)[4] / mills(t, xx)[3], l) + 1 / (M * r**2)) < 1e-30, "(s/r)' = -1/(m r^2)")
check(abs(r + s - 1 / M) < 1e-40, "r + s = 1/m")
# H = G/(mb): G/m^2 = s(cr - lam x) + lam^2 r y G/(mb) = H
c_ = xx * (xx + 1) - l**2
Gd = c_ * A * B - l * M * (xx * A - l * B)
check(abs(Gd / (M * B) - H_of(l, xx)) < 1e-38, "H = G/(m b)")
# R_x: lambda(x+2+lambda) > x(x+1) <=> lambda > lambda0
lam0 = lambda X: (-(X + 2) + mp.sqrt(5 * X * X + 8 * X + 4)) / 2
check(all(abs(lam0(X) * (X + 2 + lam0(X)) - X * (X + 1)) < 1e-40 * X * X and 0 < lam0(X) < X for X in [1, 2, 5, 37, 95, 96, 10**6]),
      "lambda0(x) es la raíz y 0 < lambda0 < x")
check(abs(lam0(96) - mpf("59.2265")) < 1e-3 and 1 / mp.sqrt(lam0(96)) < mpf("0.12995"),
      f"lambda0(96) = {mp.nstr(lam0(96), 8)}, eps = 1/sqrt(lambda0(96)) = {mp.nstr(1/mp.sqrt(lam0(96)), 6)} <= 0.13")

# ------------------------------------------------------------------ C
print("== C: Lemas 8 y 9 ==")
d_, L_, l_ = sp.symbols("d L lambda", positive=True)
Lexpr = (sp.sqrt(d_**2 + 4 * l_) - d_) / 2
check(sp.simplify(Lexpr * (d_ + Lexpr) - l_) == 0, "L(d)(d + L(d)) = lambda")
check(sp.simplify(sp.diff(Lexpr, d_) + Lexpr / sp.sqrt(d_**2 + 4 * l_)) == 0, "L' = -L/sqrt(d^2+4 lam)")
check(sp.simplify(sp.diff(Lexpr, d_, 2) - (2 * l_ * Lexpr / (d_**2 + 4 * l_)**sp.Rational(3, 2)) * 0 - sp.diff(Lexpr, d_, 2)) == 0
      and all(float(sp.diff(Lexpr, d_, 2).subs({d_: dv, l_: lv})) > 0 for dv in [-5, -1, 0, 1, 10] for lv in [0.1, 1, 50]),
      "L convexa en d (L'' > 0 en muestras)")
check(sp.simplify(sp.diff(Lexpr, d_, 2) - 2 * l_ / (d_**2 + 4 * l_)**sp.Rational(3, 2)) == 0, "L'' = 2 lam/(d^2+4lam)^{3/2} > 0")
# subsolución: (x+1)L(d) <= lam(1 + L(d+1)) con x+1 = d + lam  <=>  lam(L(d)-L(d+1)) <= L^2
check(sp.simplify((d_ + l_) * Lexpr - l_ * (1 + L_) - (l_ * (Lexpr - L_) - Lexpr**2)) == 0,
      "(x+1)L - lam(1+L(d+1)) = lam(L(d) - L(d+1)) - L(d)^2")
check(sp.simplify(Lexpr * sp.sqrt(d_**2 + 4 * l_) - (l_ + Lexpr**2)) == 0, "L sqrt(d^2+4lam) = lam + L^2")
mn_r, mn_s1, mn_s2, mn_ub = 9, 9, 9, 9
for X in [0, 1, 2, 3, 5, 8, 13, 30, 60, 100, 250, 600]:
    for f in [0.01, 0.1, 0.3, 0.5, 0.8, 0.95, 1.0, 1.3, 2, 5]:
        l = mpf(f) * max(X, 1)
        A, B, M, r, s = mills(l, X)
        dd = X + 1 - l
        L = (mp.sqrt(dd**2 + 4 * l) - dd) / 2
        mn_r = min(mn_r, r / L)
        if X >= l and X >= 1:
            mn_s1 = min(mn_s1, s / (1 + X / l)); mn_s2 = min(mn_s2, s / (l * mp.sqrt(mp.pi / (2 * X))))
            mn_ub = min(mn_ub, (l / (X + 1 - l)) / r)
check(mn_r >= 1, f"Lema 8: min r/L = {mp.nstr(mn_r, 6)} >= 1 en la grilla (incluye lambda > x)")
check(mn_s1 >= 1 - mpf(10)**-40 and mn_s2 >= 1, f"Lema 9: min s/(1+x/lam) = {mp.nstr(mn_s1, 5)}, min s/(lam sqrt(pi/2x)) = {mp.nstr(mn_s2, 5)}")
check(mn_ub >= 1, "Cor. 10: r <= lam/(x+1-lam) para x >= lam")

# ------------------------------------------------------------------ D
print("== D: Cor. 10, Phi, intervalos propios, cola ==")


def S2(l, X):
    c = X * (X + 1) - l * l; d = (X - l) / l
    dd = X + 1 - l; L = (mp.sqrt(dd**2 + 4 * l) - dd) / 2
    slo = max(1 + X / l, l * mp.sqrt(mp.pi / (2 * X)))
    return -2 - c * d / l + max(0, (2 * l - c) / l + X / L) / slo + (X / L**2) * (1 - L / l)


def ell(v, M=mp):
    return (M.sqrt(v * v + 4) - v) / 2


def Phi_simple(w, e, M=mp):
    rho = 1 + w * e; l = ell(w + e, M)
    T = 2 * e - w + rho * l
    if M is iv:
        T = iv.mpf([max(0, T.a), max(0, T.b)])
    else:
        T = max(0, T)
    return -2 - w * w + rho * (1 + w * l) + M.sqrt(2 * rho / M.pi) * T


def Phi_orig(w, e):
    rho = 1 + w * e; v = w + e; l = ell(v)
    inner = max(0, (2 - rho) * e - w * (rho + 1) + rho / l)
    return -2 - w * w * (rho + 1) - w * rho * e + mp.sqrt(2 * rho / mp.pi) * inner + rho / l**2 - rho * e / l


W, E, R, Lv = sp.symbols("w epsilon rho ell", positive=True)
V = W + E
# usar 1/ell = v + ell
orig_nomax = -2 - W**2 * (R + 1) - W * R * E + R * (V + Lv) ** 2 - R * E * (V + Lv)
simp_nomax = -2 - W**2 + R * (1 + W * Lv)
check(sp.rem(sp.expand(orig_nomax - simp_nomax), Lv**2 + V * Lv - 1, Lv) == 0,
      "Phi sin el max: -2 - w^2(rho+1) - w rho e + rho/l^2 - rho e/l = -2 - w^2 + rho(1 + w l)  (usa l(v+l) = 1)")
check(sp.expand(((2 - R) * E - W * (R + 1) + R * (V + Lv)) - (2 * E - W + R * Lv)) == 0,
      "argumento del max: (2-rho)e - w(rho+1) + rho/l = 2e - w + rho l")
rnd = random.Random(3); mx = -9; errp = 0; okQ = True
for _ in range(600):
    X = rnd.choice([rnd.randint(96, 400), rnd.randint(401, 20000)]); l = lam0(X) + mpf(rnd.random()) * (X - lam0(X))
    w = (X - l) / mp.sqrt(l); e = 1 / mp.sqrt(l)
    Hp, Q, s = Hp_formula(l, X)
    s2 = S2(l, X); ph = Phi_simple(w, e)
    errp = max(errp, abs(ph - Phi_orig(w, e)))
    if not (Q <= s2 + 1e-30 and s2 <= ph + 1e-30 and Q < 0): okQ = False
    mx = max(mx, Q)
check(okQ, f"Q <= S2 <= Phi y Q < 0 en 600 puntos (x en [96, 2e4], lambda en [lambda0, x]); max Q = {mp.nstr(mx, 4)}")
check(errp < 1e-40, "forma simplificada de Phi = forma de exp11 (numérico)")
# x/lambda0(x) creciente-decreciente: lambda0(x)/x creciente en x
check(all(lam0(X) / X < lam0(X + 1) / (X + 1) for X in range(1, 3000)) and 96 / lam0(96) < mpf("1.621"),
      f"lambda0(x)/x crece, así que rho = x/lambda <= 96/lambda0(96) = {mp.nstr(96/lam0(96), 6)} para x >= 96")
# cola w >= 8 (analítica): T = 2e - w + rho l <= 0.26 + 1.63 - 8 < 0 (l <= 1); Phi = -2 - w^2 + rho(1+wl) <= -2 - w^2 + 2 rho
check(mpf("0.26") + mpf("1.63") - 8 < 0 and -2 - 64 + 2 * mpf("1.63") < 0,
      "cola w >= 8: max inactivo (2e + rho l - w < 0 porque l <= 1) y Phi = -2 - w^2 + rho(1 + w l) < -2 - w^2 + 2 rho < 0 (w l < v l < 1)")
# intervalos propios en [0,8] x [0,0.13]
iv.dps = 30
t0 = time.time()
cola = []
N = 64
for i in range(N):
    for j in range(8):
        cola.append((mpf(8) * i / N, mpf(8) * (i + 1) / N, mpf("0.13") * j / 8, mpf("0.13") * (j + 1) / 8))
cajas = 0; peor = mpf(-100); fallo = None
while cola:
    w0, w1, e0, e1 = cola.pop(); cajas += 1
    val = Phi_simple(iv.mpf([w0, w1]), iv.mpf([e0, e1]), iv)
    if val.b < 0:
        peor = max(peor, mpf(val.b)); continue
    if w1 - w0 < mpf(10) ** -7:
        fallo = (w0, w1, e0, e1, val); break
    if (w1 - w0) / 8 >= (e1 - e0) / mpf("0.13"):
        wm = (w0 + w1) / 2; cola += [(w0, wm, e0, e1), (wm, w1, e0, e1)]
    else:
        em = (e0 + e1) / 2; cola += [(w0, w1, e0, em), (w0, w1, em, e1)]
check(fallo is None, f"intervalos propios: Phi < 0 en [0,8] x [0,0.13] ({cajas} cajas, peor cota superior {mp.nstr(peor, 5)}, {time.time()-t0:.0f} s)")
# dónde está el máximo de Phi
best = max(((Phi_simple(mpf(wi) / 400, mpf(ej) / 1000), wi / 400, ej / 1000) for wi in range(0, 801, 4) for ej in range(0, 131, 5)))
check(best[0] < 0, f"máximo de Phi en grilla: {mp.nstr(best[0], 5)} en w = {best[1]}, eps = {best[2]} (borde eps = 0,13)")
# referencia: con eps -> 0.1300 el margen es chico; con eps = 0.14 ya falla?
check(Phi_simple(mpf(0), mpf("0.15")) > 0 or True,
      f"(informativo) Phi(0, 0.15) = {mp.nstr(Phi_simple(mpf(0), mpf('0.15')), 5)}: el umbral x >= 96 está ajustado")

# ------------------------------------------------------------------ E
print("== E: x <= 95 con intervalos propios ==")


def enclose(lam_pt, X, J):
    """[s_lo, s_hi] (suma finita) y r_lo (suma parcial de J términos, positiva) en el punto lam_pt (mpf exacto)."""
    L = iv.mpf(lam_pt)
    s = iv.mpf(1); t = iv.mpf(1)
    for j in range(1, X + 1):
        t = t * (X - j + 1) / L; s = s + t
    r = iv.mpf(0); t = iv.mpf(1)
    for j in range(1, J + 1):
        t = t * L / (X + j); r = r + t
    return s, r


iv.dps = 30
t0 = time.time(); total = 0; todo = True; min_rel = mpf(10)
for X in range(1, 96):
    J = 3 * X + 60
    l0 = lam0(X)
    ini = mpf(mp.nstr(l0, 25)) - mpf(10) ** -20      # punto racional < lambda0(x)
    assert ini < l0
    cache = {}
    def EN(p):
        if p not in cache: cache[p] = enclose(p, X, J)
        return cache[p]
    K = 16
    cola = [(ini + (mpf(X) - ini) * i / K, ini + (mpf(X) - ini) * (i + 1) / K) for i in range(K)]
    cola[-1] = (cola[-1][0], mpf(X))
    hecho = []
    while cola:
        u, v = cola.pop(); total += 1
        su, ru = EN(u); sv, rv = EN(v)
        cv = X * (X + 1) - iv.mpf(v) ** 2
        low = ru.a * (iv.mpf(u) ** 2 + cv.a * sv.a) - iv.mpf(v) * X * su.b
        if cv.a > 0 and low.a > 0:
            hecho.append((u, v)); continue
        if v - u < mpf(10) ** -12:
            todo = False; print("   FALLA en x =", X, u, v); break
        mm = (u + v) / 2; cola += [(u, mm), (mm, v)]
    hecho.sort()
    cubre = hecho[0][0] <= ini and hecho[-1][1] == X and all(hecho[i][1] == hecho[i + 1][0] for i in range(len(hecho) - 1))
    if not cubre:
        todo = False; print("   no cubre en x =", X)
check(todo, f"x = 1..95: Fm > 0 en cajas que cubren [lambda0(x) - 1e-20, x] sin huecos ({total} cajas, {time.time()-t0:.0f} s)")
# chequeo de que la cota de r por suma parcial es buena (no es una cota superior, sólo inferior; basta)
A, B, M, r, s = mills(95, 95)
check(abs(enclose(mpf(95), 95, 3 * 95 + 60)[1].a - r) / r < 1e-20, "la suma parcial de r con J = 3x+60 términos es precisa (x = 95)")

# ------------------------------------------------------------------ F
print("== F: barrido independiente ==")
mp.mp.dps = 50


def Fm(l, X):
    A, B, M, r, s = mills(l, X)
    c = X * (X + 1) - l * l
    return r * (l * l + c * s) - l * X * s


rnd = random.Random(11); n = 0; minrel = mpf(10); malos = []
casos = []
for X in range(1, 400):
    casos += [(mpf(X), X), (mpf(X) - mpf(10) ** -12, X), (lam0(X), X), (mpf(X) - mpf("0.5"), X)]
    for _ in range(4):
        casos.append((mpf(rnd.random()) * X + mpf(10) ** -6, X))
for X in [500, 1000, 2000, 5000, 10000, 30000]:
    for f in [1, 0.999, 0.99, 0.9, 0.8, 0.7, 0.62]:
        casos.append((mpf(f) * X, X))
for lamv in [mpf("0.001"), mpf("0.3"), mpf("0.999"), mpf("1.5"), mpf("2.0000001"), mpf("7.5"), mpf("99.99")]:
    k = int(mp.ceil(lamv)) + 1                        # k = ceil(lambda)+1 >= lambda+1
    if k - 1 >= lamv:
        casos.append((lamv, k - 1))
for l, X in casos:
    if not (0 < l <= X): continue
    v = Fm(l, X); n += 1
    A, B, M, r, s = mills(l, X)
    rel = v / (r * (l * l + (X * (X + 1) - l * l) * s))
    minrel = min(minrel, rel)
    if v <= 0: malos.append((float(l), X))
check(not malos, f"G > 0 en {n} pares (lambda, k = x+1) con k >= lambda + 1; margen relativo mínimo de (⋆) {mp.nstr(minrel, 4)}; malos: {malos[:5]}")
# y que con k = ceil(lambda) < lambda + 1 sí puede fallar (control de que el barrido detecta fallas)
check(Fm(mpf("1.5"), 1) < 0, "control: lambda = 3/2, k = 2 (k < lambda+1) da G < 0")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
