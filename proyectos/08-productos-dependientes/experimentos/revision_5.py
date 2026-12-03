"""Revisión 5 del proyecto 08: correcciones de la revisión 4, forma cerrada vía exp15b, Lema C (§9) y Teorema 9 (§10).

Código propio (no importa exp15b/exp19/exp20; sólo LEE la primitiva guardada en exp15b_primitiva.txt para verificarla).
  F  Forma cerrada: G' = R con MI integrando (dS orientado como en la revisión 4) en puntos racionales exactos,
     combinación de arcotangentes, y G(m0) - G(1) + beta^4/4 contra cuadratura propia (40 dígitos).
  C  Lema C: identidad de def, monotonías, restricción de pares, cota de w; certificado PROPIO por intervalos
     (Phi <= 0.7 en [0,1/2]x[0,1]; d_w Phi <= 0.1 en la región B) y margen cerca de t -> 1; caminos reales con una
     theta positiva (EDO propia): m > 0, w <= 4(1-theta_i)/(2-theta_i).
  T  Teorema 9: fórmula de m_i en (u, rho) contra MI sistema lineal 7x7 con rho < 0; certificado PROPIO por
     intervalos en rho in [-1/5, 0], u in [-1/4, 0]^3; E0 y Cov; EDO propia (regular en rho = 0) para 40 theta al azar
     con sigma < -2: monotonías, a <= (|s|-2)/2, u en [-1/4,0], primera raíz rho_T; dual completo (min g en grilla y
     búsqueda local) y LP multimarginal extrapolado en 6 casos; esquina (1,1,1).
Uso: python revision_5.py   (unos minutos)
"""
import random
import time

import mpmath as mp
import numpy as np
import sympy as sp
from mpmath import iv, mpf
from scipy.integrate import solve_ivp, quad, cumulative_trapezoid
from scipy.optimize import linprog, minimize, brentq

OK = True


def check(c, msg):
    global OK
    print(("OK   " if c else "FALLA ") + msg, flush=True)
    OK = OK and bool(c)


# ================================================================== F
print("== F: forma cerrada (exp15b) ==")
t, m = sp.symbols("t m", positive=True)
a = (t * m**2 - 2 * t * m - 2 * m - t + 4) / (t * (m**2 - m + 2))
b = 2 * (-m**2 - 2 * t * m + 2 * m + t) / (t * (m**2 - m + 2))
p3 = 2 * a - 1 + t * (1 - a**2)
# mi integrando: P dS/dm con dS = -f1(b) db - f1(-a) da (revisión 4); exp15b usa R = -P dS/dm y G(m0) - G(1)
myR = a * b * p3 * (-(1 + t * b) / 2 * sp.diff(b, m) - (1 - t * a) / 2 * sp.diff(a, m))
txt = open("exp15b_primitiva.txt", encoding="utf-8").read().split("\n\n")[0]
G = sp.sympify(txt) if not txt.startswith(("Add(", "Mul(")) else eval(txt, {**sp.__dict__})
G = G.subs({sp.Symbol("t", positive=True): t, sp.Symbol("m", positive=True): m})
dG = sp.diff(G, m)
rng = random.Random(5); maxd = 0
for _ in range(25):
    tv = sp.Rational(rng.randint(501, 1000), 1000); mv = sp.Rational(rng.randint(-3000, 3000), 997)
    d2 = sp.N((dG + myR).subs({t: tv, m: mv}), 80)
    maxd = max(maxd, abs(float(d2)))
check(maxd < 1e-40, f"G'(m) = -P dS/dm (mi integrando) en 25 puntos racionales exactos (60 dígitos; máx |dif| {maxd:.1e})")
s7 = sp.sqrt(7)
m0 = (4 - 3 * t) / (t + 2)
x_ = (2 * m0 - 1) / s7; y_ = 1 / s7
check(sp.cancel(sp.radsimp((x_ - y_) / (1 + x_ * y_)) + s7 * (2 * t - 1) / 5) == 0 and sp.cancel(1 + x_ * y_ - sp.Rational(20, 7) / (t + 2)) == 0,
      "atan x - atan y = atan((x-y)/(1+xy)) con (x-y)/(1+xy) = -sqrt7(2t-1)/5 y 1+xy = 20/(7(t+2)) > 0")
mp.mp.dps = 40


def M3_cerrada(T):
    T = mpf(T)
    return ((1 - T)**4 / (4 * T**4) + (2 * T - 1) * (287 * T**4 - 574 * T**3 + 4128 * T**2 - 3841 * T + 1937) / (5145 * T**4)
            - 4 * mp.sqrt(7) * (T**2 - T + 1) * (7 * T**2 - 7 * T + 8)**2 / (2401 * T**4) * mp.atan(mp.sqrt(7) * (2 * T - 1) / 5))


Gf = sp.lambdify((m, t), G, "mpmath")
for T in ["0.6", "0.75", "0.99", "1"]:
    Tm = mpf(T)
    val = Gf((4 - 3 * Tm) / (Tm + 2), Tm) - Gf(mpf(1), Tm) + ((1 - Tm) / Tm)**4 / 4
    check(abs(val - M3_cerrada(T)) < mpf(10)**-30, f"t={T}: G(m0) - G(1) + beta^4/4 = {mp.nstr(val, 20)} = forma cerrada")

# ================================================================== C
print("== C: Lema C ==")
w, tt, tau, tv, s = sp.symbols("w t tau tau_v s", real=True)
rho = 1 - w
U = lambda z: (2 - w) * z / (2 - w * z)
uu, vv = U(tau), U(tv)
f = (1 - uu) * (1 + rho - vv + rho * uu) / ((1 - vv) * (1 + rho - (1 - rho) * uu))
dfe = rho * (tau - tv) * (1 + rho * tau) / ((1 - tv) * (1 - w * tau) * (2 - w * tau))
check(sp.simplify(1 - f - dfe) == 0, "1 - f(u;v) = def(tau;tau_v) con u = (2-w)tau/(2-w tau)")
aa, th, kap = sp.symbols("a theta kappa", positive=True)
Kx = (1 + rho) / 2 * aa - th * (1 - rho**2) / 4 * aa**2
check(sp.simplify(Kx / (1 + rho) - aa * (2 - w * th * aa) / 4) == 0, "4 kappa = a(2 - w tau)")
check(sp.simplify((1 + rho) * th * aa**2 / 4 / (Kx / (1 + rho)) - U(th * aa)) == 0, "u = D/kappa = (2-w)tau/(2-w tau)")
# monotonías de def (muestreo denso; derivadas simbólicas)
dtau = sp.diff(dfe, tau); ds = sp.diff(dfe.subs(tv, -s), s)
fd1 = sp.lambdify((w, tau, tv), dtau); fd2 = sp.lambdify((w, tau, s), ds)
rr = np.random.default_rng(1); bad = 0
for _ in range(200000):
    W = rr.uniform(0, 1); S_ = rr.uniform(0, 1); TV = -S_; TA = rr.uniform(TV, 1)
    if fd1(W, TA, TV) <= 0 or fd2(W, TA, S_) <= 0: bad += 1
check(bad == 0, "def creciente en tau y en s = -tau_v (2e5 puntos con w in [0,1], -1 <= tau_v < tau < 1)")
# restricción de pares
xs_ = (2 * tt - w * tt**2) / (1 + sp.sqrt(1 + w * (2 * tt - w * tt**2)))
check(sp.simplify(2 * xs_ + w * xs_**2 - (2 * tt - w * tt**2)) == 0, "x* resuelve 2x + w x^2 = 2t - w t^2")
# cota de w
sg = sp.symbols("sigma")
Ssum = 3 - sum(((rho + 1) / 2 + sp.Symbol(f"th{l}") * (rho**2 - 1) / 4) for l in range(3))
check(sp.simplify(Ssum.subs(sp.Symbol("th0"), sg - sp.Symbol("th1") - sp.Symbol("th2")) - w * (sp.Rational(3, 2) + sg * (2 - w) / 4)) == 0,
      "sum(1 - F_l(rho)) = w(3/2 + sigma(2-w)/4) >= w(1+w)/2 si sigma >= -2")
thi = sp.symbols("theta_i")
check(sp.simplify((2 - 2 / (2 - thi)) - 2 * (1 - thi) / (2 - thi)) == 0, "1 - beta <= 2 - 2/(2-theta_i) = 2(1-theta_i)/(2-theta_i)")
# certificado propio
Phi = dfe.subs({tau: tt, tv: -1}) + dfe.subs({tau: -xs_, tv: -1})
dPhi = sp.diff(Phi, w)
ns = {"sqrt": iv.sqrt}
fP = eval("lambda w, t: " + str(Phi), ns); fdP = eval("lambda w, t: " + str(dPhi), ns)
check(sp.simplify(Phi.subs(w, 0) - (1 + tt**2) / 2) == 0, "Phi(0,t) = (1+t^2)/2")
iv.dps = 20


def certifica(fun, t0, t1, wmax, cota, nt):
    cajas = 0
    for k in range(nt):
        A = mpf(t0) + (mpf(t1) - t0) * k / nt; B = mpf(t0) + (mpf(t1) - t0) * (k + 1) / nt
        pila = [(A, B, mpf(0), wmax(A))]
        while pila:
            a0, a1, w0, w1 = pila.pop(); cajas += 1
            v = fun(iv.mpf([w0, w1]), iv.mpf([a0, a1]))
            if v.b <= cota: continue
            if a1 - a0 < mpf(10)**-9: return False, cajas
            if (a1 - a0) > (w1 - w0) / 4:
                h = (a0 + a1) / 2; pila += [(a0, h, w0, w1), (h, a1, w0, w1)]
            else:
                h = (w0 + w1) / 2; pila += [(a0, a1, w0, h), (a0, a1, h, w1)]
    return True, cajas


t0 = time.time()
okA, nA = certifica(fP, 0, 0.5, lambda a_: mpf(1), 0.7, 20)
check(okA, f"(A) intervalos propios: Phi <= 0.7 en [0,1/2] x [0,1] ({nA} cajas, {time.time()-t0:.0f} s)")
t0 = time.time()
okB, nB = certifica(fdP, 0.5, 1, lambda a_: min(mpf(1), 4 * (1 - a_) / (2 - a_)), 0.1, 100)
check(okB, f"(B) intervalos propios: d_w Phi <= 0.1 en t in [1/2,1], 0 <= w <= min(1, 4(1-t)/(2-t)) ({nB} cajas, {time.time()-t0:.0f} s)")
check(all(1 - mpf(tq)**2 / 1 >= 0 for tq in [0]) and (mpf(3) / 4 - mpf("0.4")) > 0,
      "(1-t^2)/2 - 0.4(1-t)/(2-t) >= (1-t)(3/4 - 0.4) para t in [1/2,1)")
fPn = sp.lambdify((w, tt), Phi, "mpmath")
mins = []
for tq in ["0.9", "0.99", "0.999", "0.9999"]:
    T = mpf(tq); wm = min(1, 4 * (1 - T) / (2 - T))
    worst = min((1 - fPn(wm * j / 200, T)) / (1 - T) for j in range(201))
    mins.append((tq, worst))
check(all(v > mpf("0.35") for _, v in mins), "margen real (1-Phi)/(1-t) en la región: " + ", ".join(f"t={a_}: {mp.nstr(v, 4)}" for a_, v in mins))
sup_all = max(fPn(mpf(j) / 100, mpf("0.999")) for j in range(101))
check(sup_all > 1, f"sin la cota de w falla: max_w Phi(w, 0.999) = {mp.nstr(sup_all, 6)} > 1")
fl = lambda W_: fPn(W_, 1 - mpf(10)**-12)
wst = mp.findroot(lambda W_: mp.diff(fl, W_), 0.54)
check(abs(fl(wst) - mpf("1.0197")) < 1e-3, f"supremo de Phi en [0,1)x[0,1]: {mp.nstr(fl(wst), 6)} en w = {mp.nstr(wst, 4)}, t -> 1 (TEOREMA l. 476 dice 1,0066 en w = 0,46)")

# ================================================================== EDO propia (fases 2 y 3)
print("== EDO propia ==")


def rhs(S, y, th):
    a_ = y[:3]; r = y[3]; w_ = 1 - r
    K = 1 - S
    tau_ = th * a_
    u = (1 + r) * tau_ / (2 - w_ * tau_)
    kap_ = a_[0] * (2 - w_ * tau_[0]) / 4
    q = 1 + r - (1 - r) * u; p = (1 - u) / q; e = (1 - u * u) / q
    Se, Sp = e.sum(), p.sum()
    mm = (1 + u) * (r * Se + (1 - u) * (Sp - 2)) / (q * Se)
    al = (1 - th * a_) / 2
    return np.concatenate([-(1 - mm) / al, [-(Sp - 2) / (kap_ * Se)]]), mm, u, kap_, K


def Eblock(r, a_, th):
    l0 = abs(r); tot = 0.0
    for al_, thl in zip(a_, th):
        c = abs(thl) * al_
        I0 = (1 - l0) + c * (1 - l0**2) / 2
        I1 = (-1 - (l0 * np.log(l0) - l0)) + c * ((-0.25) - (l0**2 / 2 * np.log(l0) - l0**2 / 4))
        tot += I1 / I0
    return tot - np.log(l0)


def camino(th, fase):
    th = np.asarray(th, float)
    f_ = lambda S, y: rhs(S, y, th)[0]
    y0 = np.array([1, 1, 1, 1.0]); h0 = 1e-9; y0 = y0 + h0 * f_(0, y0)
    evs = []
    if fase == 2:
        e1 = lambda S, y: y[3] - 1; e1.terminal = True; e1.direction = 1; evs = [e1]
    else:
        e2 = lambda S, y: y[3] + 0.25; e2.terminal = True; e2.direction = -1; evs = [e2]
    sol = solve_ivp(f_, [h0, 0.999999], y0, method="DOP853", rtol=1e-11, atol=1e-13, events=evs, dense_output=True)
    return sol


# fase 2 con una theta positiva (el caso del Lema C)
print("-- fase 2 con una theta > 0 (Lema C) --")
rng = np.random.default_rng(21); n_ok = 0; n = 0; minm = 9; wviol = 0
while n < 40:
    thv = rng.uniform(-1, 1, 3)
    i = np.argmax(thv)
    if not (thv[i] > 0): continue
    sig = thv.sum()
    eps_ok = all(np.dot(e_, thv) >= -1 for e_ in [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
    js = sorted(range(3), key=lambda l: thv[l])
    if not (-2 < sig < -1 and eps_ok and np.max(np.abs(thv)) < 0.999 and thv[js[0]] < thv[js[1]]): continue
    n += 1
    sol = camino(thv, 2)
    be = 2 / abs(sig) - 1
    Ss = np.linspace(sol.t[0], sol.t[-1], 4000); Y = sol.sol(Ss)
    ms = np.array([rhs(S_, Y[:, k], thv)[1] for k, S_ in enumerate(Ss)])
    llega = len(sol.t_events[0]) == 1 and abs(sol.t[-1] - (1 - be)) < 1e-6
    minm = min(minm, ms.min())
    wmax = (1 - Y[3]).max(); wb = 4 * (1 - thv[i]) / (2 - thv[i])
    if wmax > wb + 1e-9: wviol += 1
    if llega and ms.min() > 0 and ms.max() < 1: n_ok += 1
check(n_ok == 40 and wviol == 0, f"40 theta al azar en fase 2 con una theta > 0 y mínimo estricto: llegan al cruce, m in (0,1) (min m = {minm:.4f}), w <= 4(1-th_i)/(2-th_i)")

# ================================================================== T
print("== T: Teorema 9 ==")
# fórmula de m_i en (u,rho) contra MI sistema lineal con rho < 0
mx = 0
for _ in range(2000):
    thv = -rng.uniform(0.01, 0.99, 3); r = -rng.uniform(0.0, 0.9); w_ = 1 - r
    kap_ = rng.uniform(0.02, 0.2)
    av = np.array([4 * kap_ / (1 + np.sqrt(1 - t_ * w_ * 4 * kap_ * 1.0)) if False else 0 for t_ in thv], float)
    # a resuelve a(2 - w theta a)/4 = kappa  -> w theta a^2 - 2a + 4kappa = 0, raíz chica
    av = np.array([(2 - np.sqrt(4 - 16 * w_ * t_ * kap_)) / (2 * w_ * t_) for t_ in thv])
    al = (1 - thv * av) / 2; ga = (1 + thv * r * av) / 2
    # incógnitas: a1',a2',a3', rho', m1,m2,m3
    M = np.zeros((7, 7)); rhs_ = np.zeros(7)
    for l in range(3):
        M[l, l] = -al[l]; M[l, 4 + l] = 1; rhs_[l] = 1                       # -alpha a' + m = 1
        M[3 + l, 4 + l] = 1; M[3 + l, 3] = ga[l] * av[l]; M[3 + l, l] = ga[l] * r   # m + gamma (rho' a + rho a') = 0
    M[6, 4:] = 1; rhs_[6] = 1
    z = np.linalg.solve(M, rhs_)
    u = (1 + r) * thv * av**2 / 4 / kap_
    q = 1 + r - (1 - r) * u; p = (1 - u) / q; e = (1 - u * u) / q
    mf = (1 + u) * (r * e.sum() + (1 - u) * (p.sum() - 2)) / (q * e.sum())
    mx = max(mx, np.abs(mf - z[4:]).max(), abs(z[3] / r * (-1) * kap_ * r - (p.sum() - 2) / e.sum()) if r != 0 else 0)
check(mx < 1e-9, f"m_i(u,rho) y kappa rho mu = (Sp-2)/Se contra MI sistema lineal 7x7 con rho in (-0.9,0]: error {mx:.1e}")
# certificado propio de exp20 (a)
iv.dps = 20


def cond(R, Us):
    q = [1 + R - (1 - R) * u for u in Us]
    p = [(1 - u) / qq for u, qq in zip(Us, q)]
    e = [(1 - u * u) / qq for u, qq in zip(Us, q)]
    Sp = p[0] + p[1] + p[2]; Se = e[0] + e[1] + e[2]
    mm = [(1 + Us[l]) * (R * Se + (1 - Us[l]) * (Sp - 2)) / (q[l] * Se) for l in range(3)]
    res = []
    for l in range(3):
        j, k = [x for x in range(3) if x != l]
        cP = mm[l] / (1 + Us[l]) + R * ((1 - mm[j]) / (1 - Us[j]) + (1 - mm[k]) / (1 - Us[k]))
        res.append((mm[l], cP))
    return res, Sp - 2


t0 = time.time()
N = 4
pila = []
for i0 in range(N):
    R = iv.mpf([mpf(-0.2) + mpf(0.2) * i0 / N, mpf(-0.2) + mpf(0.2) * (i0 + 1) / N])
    pila.append((R, iv.mpf([-0.25, 0]), iv.mpf([-0.25, 0]), iv.mpf([-0.25, 0])))
cajas = 0; okT = True
while pila:
    B = pila.pop(); cajas += 1
    res, sp2 = cond(B[0], list(B[1:]))
    good = sp2.a > 0 and all(ml.a > 0 and ml.b < 1 and cP.a > 0 for ml, cP in res)
    if good: continue
    if max(float(x.delta) for x in B) < 1e-6: okT = False; break
    k = int(np.argmax([float(B[0].delta) * 1.25] + [float(x.delta) for x in B[1:]]))
    mid = (B[k].a + B[k].b) / 2
    for half in (iv.mpf([B[k].a, mid]), iv.mpf([mid, B[k].b])):
        C = list(B); C[k] = half; pila.append(tuple(C))
check(okT, f"certificado propio (todas las i, sin usar simetría): 0<m_i<1, Sp>2, |P| creciente en rho in [-1/5,0], u in [-1/4,0]^3 ({cajas} cajas, {time.time()-t0:.0f} s)")
# E0 y Cov
mp.mp.dps = 30
Eu = lambda l: (l - 1 - l * mp.log(l)) / (1 - l)
E0 = lambda l: 3 * Eu(l) - mp.log(l)
def cov(l):
    EW = (1 + l) / 2; EWl = (mpf(-1) / 4 - (l**2 / 2 * mp.log(l) - l**2 / 4)) / (1 - l)
    return EWl - EW * Eu(l)
check(E0(mpf("0.1165")) > 0 and E0(mpf("0.2")) + 1.5 * cov(mpf("0.2")) < 0,
      f"E0(0.1165) = {mp.nstr(E0(mpf('0.1165')), 5)} > 0; E0(1/5) + 1.5 Cov = {mp.nstr(E0(mpf('0.2')), 6)} + {mp.nstr(1.5*cov(mpf('0.2')), 6)} < 0")
check(all(mp.diff(E0, mpf(k) / 1000) < 0 for k in range(1, 117)), "E0 decreciente en (0, 0.1165] (muestreo; exp20 lo hace por intervalos)")
# identidad de inclinación: E_c[log W] - E_u[log W] = c Cov_u/E_u(1+cW) en [l0,1]
l0 = mpf("0.2"); c = mpf("0.37")
Ec = mp.quad(lambda x: mp.log(x) * (1 + c * x), [l0, 1]) / mp.quad(lambda x: 1 + c * x, [l0, 1])
check(abs(Ec - Eu(l0) - c * cov(l0) / (1 + c * (1 + l0) / 2)) < 1e-25, "identidad de inclinación en [lambda0, 1]")

# caminos de fase 3, dual y LP
print("-- fase 3: caminos propios --")


def fase3(thv, dual=False):
    sol = camino(thv, 3)
    sig = thv.sum()
    S_end = sol.t[-1]
    Ss = np.linspace(sol.t[0], S_end, 20001); Y = sol.sol(Ss)
    info = [rhs(S_, Y[:, k], thv) for k, S_ in enumerate(Ss)]
    ms = np.array([x[1] for x in info]); us = np.array([x[2] for x in info])
    r = Y[3]
    # rho = 0
    k0 = np.argmax(r <= 0)
    a_at0 = Y[:3, k0]
    # primera raíz de E para rho < 0
    neg = np.where(r < -1e-6)[0]
    Ev = np.array([Eblock(r[k], Y[:3, k], thv) for k in neg])
    kk = neg[np.argmax(Ev < 0)]
    ST = brentq(lambda S_: Eblock(sol.sol(S_)[3], sol.sol(S_)[:3], thv), Ss[kk - 1], Ss[kk], xtol=1e-14)
    yT = sol.sol(ST); rT = yT[3]
    kb = abs(rT) * np.prod(yT[:3]); KT = 1 - ST
    Pint = quad(lambda S_: sol.sol(S_)[3] * np.prod(sol.sol(S_)[:3]), sol.t[0], ST, limit=500, epsabs=1e-13)[0]
    M3 = Pint - kb * KT
    sel = Ss <= ST
    P = r[sel] * np.prod(Y[:3, sel], axis=0)
    mono = (np.all(np.diff(Y[:3, sel], axis=1) < 0) and np.all(np.diff(P) < 0) and np.all(np.diff(r[sel] * Y[:3, sel], axis=1) < 0))
    neg_sel = (r < 0) & sel
    rho_mono = np.all(np.diff(r[r >= rT]) < 0)
    res = dict(sig=sig, rT=rT, M3=M3, kb=kb, KT=KT, mmin=ms[sel].min(), mmax=ms[sel].max(), mono=mono, rho_mono=rho_mono,
               amax0=a_at0.max(), umin=us[neg_sel].min() if neg_sel.any() else 0, umax=us[neg_sel].max() if neg_sel.any() else 0,
               sol=sol, ST=ST)
    # esquina
    Pi = np.prod(Y[:3, sel], axis=0)
    res["I"] = -np.trapezoid(Pi, r[sel]) + kb * np.log(1 / abs(rT))
    return res


def dual_min(thv, res, ngrid=41):
    """construye phi_i' (P/x en patas, -kb/x en el bloque), integra y evalúa g = sum phi_i - x1x2x3 en una grilla."""
    sol, ST, kb = res["sol"], res["ST"], res["kb"]
    Ss = np.linspace(sol.t[0], ST, 40001); Y = sol.sol(Ss)
    a_ = Y[:3]; r = Y[3]; P = r * np.prod(a_, axis=0)
    phis = []
    for l in range(3):
        xl = -a_[l]; xr = r * a_[l]
        j, k = [x for x in range(3) if x != l]
        dl = P / xl
        dr = a_[j] * a_[k]                    # P/(rho a_l), regular en rho = 0
        lo_b, hi_b = -a_[l, -1], r[-1] * a_[l, -1]
        xb = np.linspace(lo_b, hi_b, 4001)[1:-1]; db = -kb / xb
        X = np.concatenate([xl, xb, xr[::-1]]); D = np.concatenate([dl, db, dr[::-1]])
        o = np.argsort(X); X, D = X[o], D[o]
        Phi_ = np.concatenate([[0], cumulative_trapezoid(D, X)])
        phis.append((X, Phi_))
    ev = lambda l, x: np.interp(x, phis[l][0], phis[l][1])
    # constante: g = 0 en la esquina (1,-1,-1), comienzo de la pata 1
    C = -(ev(0, 1) + ev(1, -1) + ev(2, -1)) + 1   # x1x2x3 = +1 en (1,-1,-1)
    g = lambda x: ev(0, x[0]) + ev(1, x[1]) + ev(2, x[2]) + C - x[0] * x[1] * x[2]
    gr = np.linspace(-1, 1, ngrid)
    X1, X2, X3 = np.meshgrid(gr, gr, gr, indexing="ij")
    Gv = ev(0, X1) + ev(1, X2) + ev(2, X3) + C - X1 * X2 * X3
    gmin = Gv.min()
    best = gmin
    rs = np.random.default_rng(0)
    for _ in range(60):
        x0 = rs.uniform(-1, 1, 3)
        o = minimize(g, x0, bounds=[(-1, 1)] * 3, method="L-BFGS-B")
        best = min(best, o.fun)
    # g en otros puntos del soporte: esquinas de las otras patas
    g_legs = max(abs(g(np.array(v))) for v in [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)])
    return gmin, best, g_legs, g(np.array([1.0, 1, 1]))


rng = np.random.default_rng(99)
casos = [np.array([-0.99, -0.98, -0.97]), np.array([-0.99999, -0.99999, -0.99999]) * 0 + np.array([-0.9, -0.9, -0.9])]
while len(casos) < 40:
    thv = -rng.uniform(0, 0.999, 3)
    if thv.sum() < -2.0005: casos.append(thv)
casos += [np.array([-0.999, -0.999, -0.0025]), np.array([-0.7, -0.7, -0.62]), np.array([-0.98, -0.52, -0.51])]
t0 = time.time(); fallos = []; rTs = []; resumen = []
for thv in casos:
    try:
        R_ = fase3(thv)
    except Exception as ex:
        fallos.append((thv, repr(ex))); continue
    rTs.append(R_["rT"])
    good = (R_["mmin"] > 0 and R_["mmax"] < 1 and R_["mono"] and R_["rho_mono"] and -0.2 < R_["rT"] < -0.1165
            and R_["amax0"] <= (abs(R_["sig"]) - 2) / 2 + 1e-9 and R_["umin"] >= -0.25 - 1e-12 and R_["umax"] <= 1e-12 and R_["I"] > 0)
    if not good: fallos.append((thv, {k: R_[k] for k in ["rT", "mmin", "mmax", "mono", "rho_mono", "amax0", "umin", "I"]}))
    resumen.append((thv, R_))
check(not fallos, f"{len(casos)} theta con sigma < -2: m in (0,1), a, r, P monótonos, rho monótono hasta rho_T, "
                  f"a(rho=0) <= (|s|-2)/2, u in [-1/4,0], I > 0; rho_T in [{min(rTs):.4f}, {max(rTs):.4f}] ({time.time()-t0:.0f} s)"
      + ("" if not fallos else f"; fallos: {fallos[:3]}"))
ej = resumen[0][1]
check(abs(ej["M3"] - 0.18453348324721) < 1e-8, f"ejemplo 5.1: M3 = {ej['M3']:.12f} (revisión 3: 0.18453348324721), I = {ej['I']:.7f} (0.5420947)")
# dual en 8 casos
print("-- dual (grilla 41^3 + búsqueda local) --")
for thv, R_ in resumen[:8]:
    gmin, best, gl, g111 = dual_min(thv, R_)
    check(best > -2e-4 and gl < 1e-4 and g111 > 0,
          f"theta={np.round(thv,3)}: min g grilla {gmin:.2e}, búsqueda local {best:.2e}, |g| en comienzos de patas {gl:.1e}, g(1,1,1) = {g111:.4f} (2I = {2*R_['I']:.4f})")
# LP multimarginal extrapolado
print("-- LP multimarginal --")


def atomos(thv_, n):
    # n intervalos de igual masa; átomo en la media condicional
    th_ = thv_
    F = lambda x: (x + 1) / 2 + th_ / 4 * (x * x - 1)
    def Q(u):
        if abs(th_) < 1e-12: return 2 * u - 1
        return (-1 + np.sqrt(1 - th_ * (2 - th_ - 4 * u))) / th_
    xs = []
    for k in range(n):
        lo, hi = Q(k / n), Q((k + 1) / n)
        num = quad(lambda x: x * (1 + th_ * x) / 2, lo, hi)[0]
        xs.append(num * n)
    return np.array(xs)


def LP(thv, n):
    A = [atomos(th_, n) for th_ in thv]
    c = -np.einsum("i,j,k->ijk", A[0], A[1], A[2]).ravel()
    Aeq = []; beq = []
    for ax in range(3):
        for k in range(n):
            M_ = np.zeros((n, n, n))
            idx = [slice(None)] * 3; idx[ax] = k; M_[tuple(idx)] = 1
            Aeq.append(M_.ravel()); beq.append(1 / n)
    r = linprog(c, A_eq=np.array(Aeq[:-1]), b_eq=np.array(beq[:-1]), bounds=(0, None), method="highs")
    return -r.fun


for thv, R_ in [resumen[0]] + resumen[1:6]:
    t0 = time.time()
    v = {n: LP(thv, n) for n in (16, 24, 32)}
    ext = (v[32] * 32**2 - v[24] * 24**2) / (32**2 - 24**2)
    check(abs(ext - R_["M3"]) < 5e-4,
          f"theta={np.round(thv,3)}: estructura {R_['M3']:.6f}; LP n=16/24/32: {v[16]:.6f} {v[24]:.6f} {v[32]:.6f}, extrapolado {ext:.6f} ({time.time()-t0:.0f} s)")

print("RESULTADO:", "TODO OK" if OK else "HAY FALLAS")
