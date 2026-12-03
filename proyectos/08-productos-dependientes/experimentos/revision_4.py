"""Revisión 4 de TEOREMA.md, secciones 6 a 8 (Teorema 6, mapa de fases, Teorema 7, Proposición 8).

Chequeos independientes (no importa nada de exp15/exp17/exp18):
  R1  Teorema 6, álgebra simbólica: factorización de la elipse, H(a,a), H_b, -H_a, phi'(1), 2D, p3(beta)=beta,
      parametrización racional por la pendiente m.
  R2  M3(t): cuadratura propia en dps 40 por dos vías (en a, con la raíz explícita de la cuadrática en b,
      y en la pendiente m), contra la forma cerrada; incluye t = 0.99.
  R3  Teorema 6, esquina (-1,1,-1): g = -2 int phi1' > 0 en una grilla de t.
  R4  §7: reducción (a lo sumo una desigualdad falla), Bonferroni, condiciones del Teorema 1 para los signos,
      ecuación de beta, inclinaciones del bloque.
  R5  §8: Lema A (K, alpha a, gamma r, monotonía de u en theta), Lema B (sistema lineal), forma de f,
      cota 1 - f < 1/4, mu en S = 0.
  R6  §8: integración de la EDO del Lema B (en S) para casos de fase 2 y de fase 3; fin en el cruce,
      monotonías, I = -int prod(a) d rho > 0, valor contra exp17.
Uso: python revision_4.py   (unos 30 s)
"""
import itertools
import random

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp

OK = True


def check(cond, msg):
    global OK
    print(("OK   " if cond else "FALLA ") + msg)
    OK = OK and bool(cond)


# ---------------------------------------------------------------- R1
print("== R1: Teorema 6, álgebra ==")
a, b, t, m, x = sp.symbols("a b t m x", real=True)
F1 = lambda z: (z + 1) / 2 + t / 4 * (z**2 - 1)
f1 = lambda z: (1 + t * z) / 2
A = 1 - F1(b) - F1(-a)
B = F1(-a)
p3 = sp.expand(1 - 4 * B)
H = t * (2 * a**2 - a * b + b**2) - 4 * a + 2 * b + 2 - 2 * t
check(sp.expand(p3 - (2 * a - 1 + t * (1 - a**2))) == 0, "p3 = 1-4B = 2a-1+t(1-a^2)")
camino = b * (1 - 2 * A) - a * p3
check(sp.expand(camino - (a + b) / 2 * H) == 0, "b(1-2A) - a p3 = (a+b)/2 * H  (paso 1)")
check(sp.factor(H.subs(b, a) - 2 * (a - 1) * (t * a + t - 1)) == 0, "H(a,a) = 2(a-1)(ta+t-1)")
Ha, Hb = sp.diff(H, a), sp.diff(H, b)
check(sp.expand(Hb - (2 + t * (2 * b - a))) == 0, "H_b = 2 + t(2b-a)")
check(sp.expand(-Ha - (4 - 4 * t * a + t * b)) == 0, "-H_a = 4 - 4ta + tb")
check(sp.simplify((-Ha / Hb).subs({a: 1, b: 1}) - (4 - 3 * t) / (t + 2)) == 0, "phi'(1) = (4-3t)/(t+2)")
check(sp.expand(H.subs(b, 0) - (2 * t * a**2 - 4 * a + 2 - 2 * t)) == 0, "H(a,0) = 2ta^2-4a+2-2t")
D = f1(b) * (-Ha) - f1(-a) * Hb
check(sp.expand(2 * D - (2 - t * a + 3 * t * b - 2 * t**2 * a * b + t**2 * (b**2 - a**2))) == 0,
      "2D = 2 - ta + 3tb - 2t^2ab + t^2(b^2-a^2)")
dAda = sp.diff(A.subs(b, sp.Function("phi")(a)), a)
check(sp.simplify(-dAda - (f1(sp.Function("phi")(a)) * sp.diff(sp.Function("phi")(a), a) - f1(-a))) == 0,
      "-dA/da = f1(b) phi' - f1(-a)")
beta = (1 - t) / t
check(sp.simplify(p3.subs(a, beta) - beta) == 0, "p3(beta) = beta")
check(sp.simplify(F1(beta) - F1(-beta) - beta) == 0, "F1(beta) - F1(-beta) = beta (masa del bloque)")
check(sp.expand(sp.diff(a * p3, a) - (p3 + a * sp.diff(p3, a))) == 0 and
      sp.expand(sp.diff(p3, a) - 2 * (1 - t * a)) == 0, "p3' = 2(1-ta) >= 0")
am = (t * m**2 - 2 * t * m - 2 * m - t + 4) / (t * (m**2 - m + 2))
bm = 2 * (-m**2 - 2 * t * m + 2 * m + t) / (t * (m**2 - m + 2))
check(sp.simplify(H.subs({a: am, b: bm})) == 0, "a(m), b(m) están sobre la elipse")
check(sp.simplify((bm - 1) - m * (am - 1)) == 0, "(a(m), b(m)) está en la recta de pendiente m por (1,1)")
check(sp.simplify(am.subs(m, 1) - beta) == 0 and sp.simplify(bm.subs(m, 1) - beta) == 0, "m = 1 da el cruce (beta,beta)")
mt = (4 - 3 * t) / (t + 2)
check(sp.simplify(am.subs(m, mt) - 1) == 0 and sp.simplify(bm.subs(m, mt) - 1) == 0, "m = (4-3t)/(t+2) da (1,1)")
# 2D > 0: mínimo numérico en [1/2,1] x {beta<=a<=b<=1}
rng = np.random.default_rng(4)
mn = 9
for _ in range(200000):
    tt = rng.uniform(0.5, 1); bb = (1 - tt) / tt
    aa, bb2 = np.sort(rng.uniform(bb, 1, 2))
    v = 2 - tt * aa + 3 * tt * bb2 - 2 * tt**2 * aa * bb2 + tt**2 * (bb2**2 - aa**2)
    mn = min(mn, v)
check(mn > 0, f"2D > 0 en 2e5 puntos al azar con beta<=a<=b<=1 (min {mn:.4f})")

# ---------------------------------------------------------------- R2
print("== R2: M3(t), dos cuadraturas propias contra la forma cerrada ==")
mp.mp.dps = 40


def phi_mp(aa, T):
    # raíz b>=0 de T b^2 + (2 - T a) b + (2 T a^2 - 4 a + 2 - 2T) = 0
    p = 2 - T * aa
    q = 2 * T * aa**2 - 4 * aa + 2 - 2 * T
    return (-p + mp.sqrt(p * p - 4 * T * q)) / (2 * T)


def M3_quad_a(T):
    T = mp.mpf(T); be = (1 - T) / T
    def integ(aa):
        bb = phi_mp(aa, T)
        Ha_ = T * (4 * aa - bb) - 4
        Hb_ = 2 + T * (2 * bb - aa)
        dphi = -Ha_ / Hb_
        P3 = 2 * aa - 1 + T * (1 - aa**2)
        return aa * bb * P3 * ((1 + T * bb) / 2 * dphi + (1 - T * aa) / 2)
    return mp.quad(integ, [be, (be + 1) / 2, 1]) + be**4 / 4


def M3_quad_m(T):
    T = mp.mpf(T); be = (1 - T) / T
    def ab(mm):
        den = T * (mm**2 - mm + 2)
        return ((T * mm**2 - 2 * T * mm - 2 * mm - T + 4) / den,
                2 * (-mm**2 - 2 * T * mm + 2 * mm + T) / den)
    def integ(mm):
        aa, bb = ab(mm)
        da = mp.diff(lambda z: ab(z)[0], mm)
        db = mp.diff(lambda z: ab(z)[1], mm)
        P3 = 2 * aa - 1 + T * (1 - aa**2)
        # S = A + 2B, A = 1-F1(b)-F1(-a), B = F1(-a): dS = -f1(b) db - f1(-a) da
        return aa * bb * P3 * (-(1 + T * bb) / 2 * db - (1 - T * aa) / 2 * da)
    m1 = (4 - 3 * T) / (T + 2)
    return mp.quad(integ, [m1, 1]) + be**4 / 4  # de (1,1) (m = m1) al cruce (m = 1)


def M3_cerrada(T):
    T = mp.mpf(T); s7 = mp.sqrt(7)
    return ((1 - T)**4 / (4 * T**4)
            + (2 * T - 1) * (287 * T**4 - 574 * T**3 + 4128 * T**2 - 3841 * T + 1937) / (5145 * T**4)
            - 4 * s7 * (T**2 - T + 1) * (7 * T**2 - 7 * T + 8)**2 / (2401 * T**4) * mp.atan(s7 * (2 * T - 1) / 5))


peor = 0
for T in ["0.5", "0.51", "0.55", "0.6", "0.65", "0.7", "0.75", "0.8", "0.85", "0.9", "0.95", "0.99", "0.999", "1",
          "0.523", "0.6789", "0.8123", "0.9371"]:
    qa = M3_quad_a(T); qc = M3_cerrada(T)
    peor = max(peor, abs(qa - qc))
    print(f"   t={T:7s} cuadratura(a) = {mp.nstr(qa, 22)}  cerrada = {mp.nstr(qc, 22)}  dif = {mp.nstr(qa - qc, 3)}")
check(peor < mp.mpf(10)**-30, f"cuadratura en a = forma cerrada en 18 valores de t (peor {mp.nstr(peor, 3)})")
for T in ["0.6", "0.99"]:
    qm = M3_quad_m(T)
    check(abs(qm - M3_cerrada(T)) < 1e-25, f"t={T}: cuadratura en m = {mp.nstr(qm, 22)}")
v099 = M3_quad_a("0.99")
check(mp.nstr(v099, 10) == "0.2398547335", f"M3(0.99) = {mp.nstr(v099, 15)} (redondeo a 10 cifras: 0.2398547335)")
v1 = mp.mpf(1937) / 5145 - 256 * mp.sqrt(7) / 2401 * mp.atan(mp.sqrt(7) / 5)
check(abs(v1 - M3_quad_a(1)) < 1e-30, f"t=1: 1937/5145 - 256 sqrt7/2401 atan(sqrt7/5) = {mp.nstr(v1, 12)}")
check(M3_cerrada("0.5") == mp.mpf(1) / 4, "t=1/2 da 1/4")
d055 = mp.mpf(1) / 4 - M3_cerrada("0.55")
check(abs(d055 - 1.1e-6) < 0.1e-6, f"déficit 1/4 - M3(0.55) = {mp.nstr(d055, 4)}")
for T, v in [("0.6", "0.2499752"), ("0.75", "0.2489918"), ("0.9", "0.2447431"), ("0.99", "0.2398547"), ("1", "0.2391874")]:
    check(mp.nstr(M3_cerrada(T), 7) == v, f"tabla del enunciado t={T}: {v}")
# suma de arcotangentes: identidad de la forma cerrada con la primitiva sin combinar no se reverifica;
# alcanza con la concordancia de cuadraturas de arriba.

# ---------------------------------------------------------------- R3
print("== R3: Teorema 6, esquina (-1,1,-1) ==")
mp.mp.dps = 20
for T in ["0.51", "0.6", "0.75", "0.9", "0.99", "1"]:
    Tm = mp.mpf(T); be = (1 - Tm) / Tm
    P3 = lambda y: 2 * y - 1 + Tm * (1 - y**2)
    N = mp.quad(lambda y: phi_mp(y, Tm) * P3(y), [be, 1])
    # parte positiva: int_beta^1 phi^{-1}(y) p3(phi^{-1}(y)) dy = int_beta^1 a p3(a) phi'(a) da
    def pos_int(aa):
        bb = phi_mp(aa, Tm)
        return aa * P3(aa) * (-(Tm * (4 * aa - bb) - 4) / (2 + Tm * (2 * bb - aa)))
    Pp = mp.quad(pos_int, [be, 1])
    g = -2 * (Pp - N)
    check(g > 0, f"t={T}: N = {mp.nstr(N, 8)}, positiva = {mp.nstr(Pp, 8)}, g(-1,1,-1) = {mp.nstr(g, 6)}")

# ---------------------------------------------------------------- R4
print("== R4: §7 ==")
eps = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
sumas = set()
for e1, e2 in itertools.combinations(eps, 2):
    sumas.add(tuple(e1[i] + e2[i] for i in range(3)))
check(all(sorted(map(abs, s)) == [0, 0, 2] for s in sumas), f"la suma de dos eps distintos es ±2 e_i: {sorted(sumas)}")
th = sp.symbols("th1:4", real=True); bt, sg = sp.symbols("beta sigma", real=True)
F = lambda z, T: (z + 1) / 2 + T / 4 * (z**2 - 1)
for i in range(3):
    expr = F(-bt, th[i]) + sum(F(bt, th[j]) for j in range(3) if j != i)
    check(sp.expand(expr - (sp.Rational(3, 2) + bt / 2 - (1 - bt**2) * sum(th) / 4)) == 0,
          f"F_{i+1}(-b)+sum_j F_j(b) = 3/2 + b/2 - (1-b^2) sigma/4")
eq = sp.Rational(3, 2) + bt / 2 - (1 - bt**2) * sg / 4 - 2
check(sp.expand(eq - (-(1 - bt) / 2) * (1 + (1 + bt) * sg / 2)) == 0, "= 2  <=>  (1-b)(1+(1+b)sigma/2) = 0")
check(sp.simplify(eq.subs(bt, -2 / sg - 1)) == 0 and sp.simplify(eq.subs(bt, 1)) == 0 and sp.degree(sp.expand(eq * 4), bt) == 2, "raíces 1 y -2/sigma - 1 = 2/|sigma| - 1")
q = [sp.Rational(1, 2) - th[i] / 4 for i in range(3)]
g123 = sum(1 - qi for qi in q)
check(sp.expand(1 - g123 - (-sum(th) - 2) / 4) == 0, "Bonferroni / Teorema 1, S={1,2,3}: 1-g = (-sigma-2)/4")
for i in range(3):
    gi = (1 - q[i]) + sum(q[j] for j in range(3) if j != i)
    j, k = [jj for jj in range(3) if jj != i]
    check(sp.expand(1 - gi - (th[j] + th[k] - th[i] - 2) / 4) == 0,
          f"Teorema 1, S={{{i+1}}}: 1-g <= 0  <=>  th_j+th_k-th_i <= 2")
check(sp.expand(sg * (-2 / sg - 1) - (-sg - 2)) == 0, "inclinaciones del bloque: sigma*beta = |sigma| - 2")
# contraejemplo a "siempre vale" fuera del marco normalizado
tv = (-1, 1, 1)
check(tv[1] + tv[2] - tv[0] == 3, "OJO: theta=(-1,1,1) tiene th2+th3-th1 = 3 > 2; 'siempre vale' necesita el marco normalizado")

# ---------------------------------------------------------------- R5
print("== R5: §8, Lemas A y B ==")
aa, rho, T = sp.symbols("a rho theta", real=True)
Fi = lambda z: (z + 1) / 2 + T / 4 * (z**2 - 1)
fi = lambda z: (1 + T * z) / 2
K = sp.expand(Fi(rho * aa) - Fi(-aa))
check(sp.expand(K - ((1 + rho) / 2 * aa - T * (1 - rho**2) / 4 * aa**2)) == 0, "Lema A: F(r)-F(l) = K")
kap = K / (1 + rho); Di = (1 + rho) * T * aa**2 / 4
check(sp.simplify(fi(-aa) * aa - (kap - Di)) == 0, "alpha a = kappa - D")
check(sp.simplify(fi(rho * aa) * rho * aa - rho * (kap + Di)) == 0, "gamma r = rho (kappa + D)")
# u = D/kappa creciente en theta a (rho, kappa) fijos: da/dtheta > 0
dadth = -sp.diff(kap, T) / sp.diff(kap, aa)
check(sp.simplify(sp.diff(kap, aa) - (sp.Rational(1, 2) - T * (1 - rho) * aa / 2)) == 0,
      "d kappa/da = 1/2 - theta(1-rho)a/2 > 0 si |theta|<1, a<=1, rho in (0,1]")
uK = sp.symbols("kappa", positive=True)
# con kappa fijo, theta a^2 = (a/2-kappa) 4/(1-rho) => u = (1+rho)/(1-rho) (a/(2 kappa) - 1), creciente en a
u_expr = sp.simplify((Di / kap))
check(sp.simplify(u_expr - (1 + rho) / (1 - rho) * (aa / (2 * kap) - 1)) == 0, "u = (1+rho)/(1-rho)(a/(2kappa)-1)")
# Lema B: sistema lineal en (a_i', rho', m_i)
al = sp.symbols("al1:4", positive=True); ga = sp.symbols("ga1:4", positive=True)
av = sp.symbols("a1:4", positive=True); r0 = sp.symbols("r0", positive=True)
ap = sp.symbols("ap1:4"); rp = sp.symbols("rp"); mm = sp.symbols("m1:4")
eqs = [-al[i] * ap[i] + mm[i] - 1 for i in range(3)]
eqs += [mm[i] + ga[i] * (rp * av[i] + r0 * ap[i]) for i in range(3)]
eqs += [sum(mm) - 1]
sol = sp.solve(eqs, list(ap) + [rp] + list(mm), dict=True)
check(len(sol) == 1, "Lema B: el sistema lineal 7x7 tiene solución única")
sol = sol[0]
xs = [1 / (ga[i] * r0 * av[i]) for i in range(3)]; ys = [1 / (al[i] * av[i]) for i in range(3)]
hs = [1 / (xs[i] + ys[i]) for i in range(3)]
mu = (sum(xs[i] * hs[i] for i in range(3)) - 2) / sum(hs)
check(all(sp.simplify(sol[mm[i]] - (mu + ys[i]) / (xs[i] + ys[i])) == 0 for i in range(3)), "m_i = (mu+y_i)/(x_i+y_i)")
check(all(sp.simplify(sol[ap[i]] + (1 - sol[mm[i]]) / al[i]) == 0 for i in range(3)), "a_i' = -(1-m_i)/alpha_i")
check(sp.simplify(sol[rp] / r0 + mu) == 0, "(log rho)' = -mu")
check(all(sp.simplify(-sol[mm[i]] / ga[i] - (sol[rp] * av[i] + r0 * sol[ap[i]])) == 0 for i in range(3)),
      "r_i' = -m_i/gamma_i  (de ahí P = r_i a_j a_k decrece si 0<m<1)")
u, v, R = sp.symbols("u v rho", real=True)
X = lambda w: 1 / (R * (1 + w)); Y = lambda w: 1 / (1 - w)   # x_i, y_i salvo el factor 1/kappa común
f = (X(u) + Y(v)) / (X(u) + Y(u))
f1f = (1 - u) * (1 + R - v + R * u) / ((1 - v) * (1 + R - (1 - R) * u))
f2f = 1 - R * (u - v) * (1 + u) / ((1 - v) * (1 + R - (1 - R) * u))
check(sp.simplify(f - f1f) == 0 and sp.simplify(f1f - f2f) == 0, "f(u;v) = (x_i+y_j)/(x_i+y_i), las dos formas")
mx = 0
for _ in range(200000):
    r_ = random.uniform(1e-6, 1); v_ = random.uniform(-1 + 1e-9, 0); u_ = random.uniform(v_, 0)
    mx = max(mx, r_ * (u_ - v_) * (1 + u_) / ((1 - v_) * (1 + r_ - (1 - r_) * u_)))
check(mx < 0.25, f"1 - f < 1/4 si v < u <= 0, rho in (0,1]: max muestreado {mx:.4f}")
ths = sp.symbols("t1:4", real=True)
xh = sum((2 / (1 + ti)) / (2 / (1 + ti) + 2 / (1 - ti)) for ti in ths)
check(sp.simplify(xh - (sp.Rational(3, 2) - sum(ths) / 2)) == 0, "S=0: sum x_i h_i = 3/2 - sigma/2")

# ---------------------------------------------------------------- R6
print("== R6: §8, EDO del Lema B ==")


def rhs(S, z, th):
    a_ = z[:3]; r_ = z[3]
    al_ = (1 - th * a_) / 2; ga_ = (1 + th * r_ * a_) / 2
    x_ = 1 / (ga_ * r_ * a_); y_ = 1 / (al_ * a_); h_ = 1 / (x_ + y_)
    mu_ = (np.sum(x_ * h_) - 2) / np.sum(h_)
    m_ = (mu_ + y_) / (x_ + y_)
    return np.concatenate([-(1 - m_) / al_, [-mu_ * r_]]), m_


def corre(th, fase):
    th = np.array(th, float); sig = th.sum(); be = 2 / abs(sig) - 1
    regs = {"m": [], "P": [], "S": [], "rho": [], "Pi": []}
    def fun(S, z):
        d, m_ = rhs(S, z, th)
        return d
    # arranque: rho = 1 es frontera; se da un paso de Euler chico (mu > 0 en S=0)
    z0 = np.array([1, 1, 1, 1.0]); h0 = 1e-9
    z0 = z0 + h0 * fun(0, z0)
    ev1 = lambda S, z: z[3] - 1; ev1.terminal = True; ev1.direction = 1
    ev0 = lambda S, z: z[3] - 1e-7; ev0.terminal = True; ev0.direction = -1
    sol = solve_ivp(fun, [h0, 1.0], z0, method="DOP853", rtol=1e-12, atol=1e-14, events=[ev1, ev0], dense_output=True)
    Ss = np.linspace(h0, sol.t[-1], 20001)
    Z = sol.sol(Ss)
    ms = np.array([rhs(s, Z[:, k], th)[1] for k, s in enumerate(Ss)])
    P = Z[3] * Z[0] * Z[1] * Z[2]
    Pi = Z[0] * Z[1] * Z[2]
    return th, sig, be, sol, Ss, Z, ms, P, Pi


# |theta_i| < 1 como en el marco de §8 (con theta_i = -1, gamma_i = f_i(1) = 0 en S = 0 y la EDO es singular);
# los casos de exp17 con -1 se corren con -0.99999.
casos2 = [(-0.99999, -0.6, -0.3), (-0.5, -0.5, -0.5), (-0.95, -0.95, 0), (-0.9, -0.9, -0.1), (-0.7, -0.5, -0.1),
          (-0.99999, -0.9, -0.05), (-0.8, -0.8, 0.3), (-0.6, -0.6, 0.15)]
for c in casos2:
    th, sig, be, sol, Ss, Z, ms, P, Pi = corre(c, 2)
    fin = sol.y[:, -1]; Sfin = sol.t[-1]
    llega = (len(sol.t_events[0]) == 1 and np.allclose(fin[:3], be, atol=1e-8) and abs(Sfin - (1 - be)) < 1e-8)
    val = np.trapezoid(P, Ss) + be**4 / 4
    # valor fino: cuadratura de la salida densa
    val = quad(lambda s: np.prod(sol.sol(s)), Ss[0], Sfin, limit=400, epsabs=1e-13)[0] + be**4 / 4
    I = -np.trapezoid(Pi, Z[3])
    Ibp = (1 - be**3) + np.trapezoid(Z[3], Pi)
    mono = np.all(np.diff(Z[:3], axis=1) < 0) and np.all(np.diff(P) < 0) and np.all(np.diff(Z[3] * Z[:3], axis=1) < 0)
    check(llega and ms.min() > 0 and ms.max() < 1 and mono and I > 0,
          f"theta={c}: sigma={sig:.2f} llega al cruce S={Sfin:.10f} (1-beta={1-be:.10f}), rho_min={Z[3].min():.4f}, "
          f"m en [{ms.min():.4f},{ms.max():.4f}], P y r_i,a_i decrecen, I={I:.5f} (partes {Ibp:.5f}), M3={val:.7f}")
th, sig, be, sol, Ss, Z, ms, P, Pi = corre((-0.99999, -0.6, -0.3), 2)
val = quad(lambda s: np.prod(sol.sol(s)), Ss[0], sol.t[-1], limit=400, epsabs=1e-13)[0] + be**4 / 4
check(abs(val - 0.242679) < 2e-6, f"theta=(-0.99999,-0.6,-0.3): M3 = {val:.8f} contra 0.242679 de exp17")
for c, ref, nombre in [((-0.95, -0.95, 0), M3_cerrada("0.95"), "Teorema 6 con t=0.95 (forma cerrada)"),
                       ((-0.5, -0.5, -0.5), mp.mpf("0.2490618"), "régimen B del Teorema 3 (tabla)")]:
    th, sig, be, sol, Ss, Z, ms, P, Pi = corre(c, 2)
    val = quad(lambda s: np.prod(sol.sol(s)), Ss[0], sol.t[-1], limit=400, epsabs=1e-13)[0] + be**4 / 4
    check(abs(val - float(ref)) < 1e-7, f"theta={c}: EDO general da {val:.10f}, {nombre} {float(ref):.10f}")
print("   fase 3 (Proposición 8): el camino debe llegar a rho -> 0 sin volver a 1")
for c in [(-0.99999, -0.9, -0.3), (-0.99, -0.98, -0.97), (-0.9, -0.9, -0.5), (-0.8, -0.8, -0.5)]:
    th, sig, be, sol, Ss, Z, ms, P, Pi = corre(c, 3)
    llega0 = len(sol.t_events[1]) == 1 and len(sol.t_events[0]) == 0
    K = 1 - sol.t[-1]
    Kesp = -0.5 - sig / 4
    check(llega0 and ms.min() > 0 and ms.max() < 1 and np.all(Z[:3, -1] > 0) and abs(K - Kesp) < 1e-5,
          f"theta={c}: sigma={sig:.2f}, rho -> 1e-7 en S={sol.t[-1]:.6f}, K={K:.6f} (-1/2-sigma/4={Kesp:.6f}), "
          f"a_fin={np.round(Z[:3,-1],4)}, m en [{ms.min():.4f},{ms.max():.4f}]")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
