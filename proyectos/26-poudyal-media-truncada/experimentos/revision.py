"""Revision independiente del Proyecto 26 (Conjetura 1 de Poudyal).

Un solo proceso. Correr desde la raiz del repo con:
    .venv/Scripts/python.exe proyectos/26-poudyal-media-truncada/experimentos/revision.py

Partes:
  A. Lema 1 simbolico (sympy): formula (gTt1) del paper == mezcla de uniformes,
     con p_i como variables libres (la identidad es lineal en p), en los casos
     l<r, l=r, t=c_l, T=c_{r+1} y combinaciones. Caso degenerado t=c_l, r=l.
  B. Lema 3: identidad de doble suma (sympy, n=4) y pruebas al azar exactas.
  C. Lema 2: TP2 de probabilidades de grupo para familias MLR (y falla lognormal).
  D. Numerica independiente: g calculada integrando la densidad de la ojiva
     poblacional (sin usar ni la formula del paper ni la mezcla), mpmath 30 digitos.
  E. Limites: theta -> infinito (simbolico) y theta -> 0 (incluido t = c_l).
  F. Lognormal sin MLR: tabla de PRUEBA.md recalculada.
  G. Ultimo grupo abierto (T > c_m, fuera del paper): monotonia numerica.
"""
import random
from fractions import Fraction as Fr

import mpmath as mp
import sympy as sp

mp.mp.dps = 30
random.seed(20261203)


# ----------------------------------------------------------------------------
# A. Lema 1 simbolico
# ----------------------------------------------------------------------------
def paper_formula(c, p, t, T, l, r):
    """(gTt1) del paper con p_j = F(c_j) (simbolos libres). Devuelve (N*, H*)."""
    A1 = (c[l] - t) / (c[l] - c[l - 1])
    B1 = (t - c[l - 1]) / (c[l] - c[l - 1])
    A2 = (c[r + 1] - T) / (c[r + 1] - c[r])
    B2 = (T - c[r]) / (c[r + 1] - c[r])
    ul = (c[l] ** 2 - t ** 2) / (2 * (c[l] - c[l - 1]))
    zr = (T ** 2 - c[r] ** 2) / (2 * (c[r + 1] - c[r]))
    P = lambda i: p[i] - p[i - 1]
    N = ul * P(l) + sum((c[i] + c[i - 1]) / 2 * P(i) for i in range(l + 1, r + 1)) + zr * P(r + 1)
    H = A2 * p[r] + B2 * p[r + 1] - A1 * p[l - 1] - B1 * p[l]
    return N, H


def mixture(c, p, t, T):
    """Mezcla de uniformes: trozos = interseccion de [t,T] con cada grupo (c_{j-1}, c_j]."""
    N = 0
    D = 0
    m = len(c) - 1
    for j in range(1, m + 1):
        a, b = sp.Max(t, c[j - 1]), sp.Min(T, c[j])
        a, b = sp.simplify(a), sp.simplify(b)
        L = sp.simplify(b - a)
        if L.is_number and L <= 0:
            continue
        alpha = L / (c[j] - c[j - 1])
        Pj = p[j] - p[j - 1]
        N += alpha * Pj * (a + b) / 2
        D += alpha * Pj
    return N, D


def check_lemma1():
    print("== A. Lema 1 (simbolico, p_j libres) ==")
    m = 6
    p = sp.symbols("p0:%d" % (m + 1))
    # grilla simbolica con orden forzado: c_j = c_0 + d_1 + ... + d_j, d>0
    d = sp.symbols("d1:%d" % (m + 1), positive=True)
    c0 = sp.Symbol("c0", nonnegative=True)
    c = [c0] + [c0 + sum(d[:j]) for j in range(1, m + 1)]
    s, u = sp.symbols("s u", positive=True)
    ok_all = True
    cases = []
    # (l, r, t, T, descripcion) con t en (c_{l-1}, c_l], T en (c_r, c_{r+1}]
    for l in range(1, m):
        for r in range(l, m):
            # t interior: t = c_{l-1} + s*d_l con 0<s<1 -> usar fraccion simbolica
            tin = c[l - 1] + d[l - 1] * sp.Rational(1, 3)
            Tin = c[r] + d[r] * sp.Rational(2, 5)
            cases.append((l, r, tin, Tin, "t,T interiores"))
            cases.append((l, r, c[l], Tin, "t = c_l"))
            cases.append((l, r, tin, c[r + 1], "T = c_{r+1}"))
            cases.append((l, r, c[l], c[r + 1], "t = c_l y T = c_{r+1}"))
    nfail = 0
    for (l, r, t, T, desc) in cases:
        N, H = paper_formula(c, p, t, T, l, r)
        # mezcla: trozos conocidos explicitamente (evita Max/Min simbolicos)
        pieces = []
        if sp.simplify(c[l] - t) != 0:
            pieces.append((l, t, c[l]))
        for i in range(l + 1, r + 1):
            pieces.append((i, c[i - 1], c[i]))
        pieces.append((r + 1, c[r], T))
        Nm = sum((b - a) / (c[i] - c[i - 1]) * (p[i] - p[i - 1]) * (a + b) / 2 for i, a, b in pieces)
        Dm = sum((b - a) / (c[i] - c[i - 1]) * (p[i] - p[i - 1]) for i, a, b in pieces)
        e1 = sp.simplify(sp.expand(N - Nm))
        e2 = sp.simplify(sp.expand(H - Dm))
        if e1 != 0 or e2 != 0:
            nfail += 1
            ok_all = False
            print("  FALLA", l, r, desc, e1, e2)
    print("  casos (l,r,posicion de t,T) chequeados:", len(cases), " fallas:", nfail)

    # Caso degenerado admitido por los indices del paper: t = c_l y r = l
    l = r = 2
    t, T = c[l], c[l] + d[l] * sp.Rational(2, 5)
    N, H = paper_formula(c, p, t, T, l, r)
    g = sp.simplify(N / H)
    print("  t = c_l, r = l (indices validos del paper): g =", g,
          " (no depende de p, luego de theta) ; (c_l+T)/2 =", sp.simplify((c[l] + T) / 2))
    # Caso excluido por el autor (t,T en el mismo grupo: no existen l<=r) -> r = l-1
    l, r = 3, 2
    t, T = c[2] + d[2] / 4, c[2] + d[2] * 3 / 4
    try:
        N, H = paper_formula(c, p, t, T, l, r)
        print("  r = l-1 (mismo grupo): formula del paper da N/H =", sp.simplify(N / H),
              " vs verdadero (t+T)/2 =", sp.simplify((t + T) / 2))
    except Exception as ex:  # noqa
        print("  r = l-1: error", ex)
    # Chequeo exacto al azar con Fraction (grillas racionales, p libres al azar)
    nchk = 0
    for _ in range(3000):
        mm = random.randint(3, 8)
        cc = [Fr(0)]
        for _ in range(mm):
            cc.append(cc[-1] + Fr(random.randint(1, 20), random.randint(1, 5)))
        pp = sorted(Fr(random.randint(0, 10 ** 6), 10 ** 6) for _ in range(mm + 1))
        pp[0] = Fr(0)
        l = random.randint(1, mm - 1)
        r = random.randint(l, mm - 1)
        t = cc[l] if random.random() < 0.25 else cc[l - 1] + (cc[l] - cc[l - 1]) * Fr(random.randint(1, 99), 100)
        T = cc[r + 1] if random.random() < 0.25 else cc[r] + (cc[r + 1] - cc[r]) * Fr(random.randint(1, 99), 100)
        N, H = paper_formula(cc, pp, t, T, l, r)
        Nm = Dm = Fr(0)
        for j in range(1, mm + 1):
            a, b = max(t, cc[j - 1]), min(T, cc[j])
            if b > a:
                al = (b - a) / (cc[j] - cc[j - 1])
                Nm += al * (pp[j] - pp[j - 1]) * (a + b) / 2
                Dm += al * (pp[j] - pp[j - 1])
        assert N == Nm and H == Dm, (cc, l, r, t, T)
        nchk += 1
    print("  chequeo exacto (Fraction) con interseccion generica de grupos:", nchk, "ventanas, todas iguales")
    print("  Lema 1:", "OK" if ok_all else "FALLA")


# ----------------------------------------------------------------------------
# B. Lema 3
# ----------------------------------------------------------------------------
def check_lemma3():
    print("== B. Lema 3 ==")
    n = 4
    w = sp.symbols("w0:%d" % n)
    v = sp.symbols("v0:%d" % n)  # w'
    m = sp.symbols("m0:%d" % n)
    lhs = sum((v[i] * w[j] - v[j] * w[i]) * (m[i] - m[j]) for i in range(n) for j in range(n))
    rhs = 2 * (sum(v[i] * m[i] for i in range(n)) * sum(w) - sum(w[i] * m[i] for i in range(n)) * sum(v))
    print("  identidad doble suma (n=4):", sp.expand(lhs - rhs) == 0)
    # al azar exacto: pesos TP2 generados como w_i = a_i x_i, w'_i = a_i x_i y_i, y creciente
    bad = 0
    for _ in range(20000):
        k = random.randint(2, 7)
        a = [Fr(random.randint(1, 50)) for _ in range(k)]
        y = sorted(Fr(random.randint(1, 100)) for _ in range(k))
        mm = sorted(Fr(random.randint(-50, 50)) for _ in range(k))
        W = a
        V = [a[i] * y[i] for i in range(k)]
        g0 = sum(W[i] * mm[i] for i in range(k)) / sum(W)
        g1 = sum(V[i] * mm[i] for i in range(k)) / sum(V)
        strict = any(mm[i] < mm[j] and V[i] * W[j] < V[j] * W[i] for i in range(k) for j in range(i + 1, k))
        if g1 < g0 or (strict and not g1 > g0):
            bad += 1
    print("  20000 casos exactos al azar, violaciones:", bad)


# ----------------------------------------------------------------------------
# C. Lema 2: TP2 de probabilidades de grupo
# ----------------------------------------------------------------------------
def cdf_family(name):
    if name == "exp":
        return lambda x, th: 1 - mp.e ** (-x / th) if x > 0 else mp.mpf(0)
    if name == "normal_pos":
        return lambda x, th: mp.ncdf(x - th)
    if name == "gamma3_escala":
        return lambda x, th: mp.gammainc(3, 0, x / th, regularized=True) if x > 0 else mp.mpf(0)
    if name == "weibull2_escala":
        return lambda x, th: 1 - mp.e ** (-(x / th) ** 2) if x > 0 else mp.mpf(0)
    if name == "pareto_I_en_1/alpha":  # x0 = 1, theta = 1/alpha
        return lambda x, th: 1 - x ** (-1 / th) if x > 1 else mp.mpf(0)
    if name == "lognormal_sigma":
        return lambda x, th: mp.ncdf(mp.log(x) / th) if x > 0 else mp.mpf(0)
    raise ValueError(name)


def check_lemma2():
    print("== C. Lema 2 (TP2 de P_[a,b], P_[c,d] con b<=c, theta<theta') ==")
    for name in ["exp", "normal_pos", "gamma3_escala", "weibull2_escala", "pareto_I_en_1/alpha", "lognormal_sigma"]:
        F = cdf_family(name)
        viol = 0
        tot = 0
        for _ in range(1500):
            lo = 1.0 if name.startswith("pareto") else (-3.0 if name == "normal_pos" else 0.0)
            pts = sorted(lo + random.uniform(0, 6) for _ in range(4))
            a, b, c_, d = [mp.mpf(x) for x in pts]
            if random.random() < 0.3:
                c_ = b
            th = mp.mpf(random.uniform(0.1, 4))
            th2 = th + mp.mpf(random.uniform(0.01, 3))
            P = lambda x, y, s: F(y, s) - F(x, s)
            lhs = P(a, b, th) * P(c_, d, th2)
            rhs = P(a, b, th2) * P(c_, d, th)
            tot += 1
            if lhs < rhs * (1 - mp.mpf(10) ** -20):
                viol += 1
        print("  %-22s violaciones %d / %d" % (name, viol, tot))


# ----------------------------------------------------------------------------
# D. Numerica independiente: g por integracion de la ojiva poblacional
# ----------------------------------------------------------------------------
def g_ogive_direct(cgrid, F, th, t, T, fdens=None):
    """Media de X bajo la densidad de la ojiva F_G restringida a [t,T].
    Para x > c_m usa F_G = F (como el paper). Integra con mp.quad la densidad
    f_G (constante por grupo o f exacta en el ultimo grupo abierto)."""
    m = len(cgrid) - 1
    num = mp.mpf(0)
    den = mp.mpf(0)
    for j in range(1, m + 1):
        a, b = max(t, cgrid[j - 1]), min(T, cgrid[j])
        if b <= a:
            continue
        dens = (F(cgrid[j], th) - F(cgrid[j - 1], th)) / (cgrid[j] - cgrid[j - 1])
        num += mp.quad(lambda x: x * dens, [a, b])
        den += mp.quad(lambda x: dens, [a, b])
    if T > cgrid[m]:  # ultimo grupo abierto: F_G = F
        a = max(t, cgrid[m])
        f = (lambda x: fdens(x, th)) if fdens else (lambda x: mp.diff(lambda y: F(y, th), x))
        num += mp.quad(lambda x: x * f(x), [a, T])
        den += F(T, th) - F(a, th)
    return num / den


def g_paper(cgrid, F, th, t, T, l, r):
    p = [F(x, th) for x in cgrid]
    N, H = paper_formula([mp.mpf(x) for x in cgrid], p, mp.mpf(t), mp.mpf(T), l, r)
    return N / H


def locate(cgrid, t, T):
    m = len(cgrid) - 1
    l = next(j for j in range(1, m + 1) if cgrid[j - 1] < t <= cgrid[j])
    r = next(j for j in range(0, m) if cgrid[j] < T <= cgrid[j + 1])
    return l, r


def check_numerics():
    print("== D. Numerica independiente (ojiva integrada, mpmath >= 30 dig, adaptativo) ==")
    F = cdf_family("exp")
    # Figura del paper
    for (cg, t, T, th0) in [([0, 5, 10, 15, 20, 25], 2, 12, 10), ([0, .1, .2, .3, .4, .5], .05, .45, .2)]:
        cg = [mp.mpf(x) for x in cg]
        l, r = locate(cg, mp.mpf(t), mp.mpf(T))
        vals = []
        for th in [th0 / 10, th0 / 2, th0, 2 * th0, 10 * th0]:
            gd = g_ogive_direct(cg, F, mp.mpf(th), mp.mpf(t), mp.mpf(T))
            gp = g_paper(cg, F, mp.mpf(th), t, T, l, r)
            vals.append((th, mp.nstr(gd, 10), mp.nstr(gd - gp, 3)))
        print("  figura paper, grupos", [float(x) for x in cg], "(t,T)=", (t, T), ":", vals)
    # Barrido al azar: ventanas con >=2 trozos, chequeo de monotonia estricta en grilla de theta
    nwin = 0
    nviol = 0
    maxdiff = mp.mpf(0)
    min_rel_step = mp.mpf(1)
    for _ in range(300):
        mgr = random.randint(2, 7)
        cg = [mp.mpf(0)]
        for _ in range(mgr):
            cg.append(cg[-1] + mp.mpf(random.choice([0.1, 0.5, 1, 2, 5, 10])) * mp.mpf(random.uniform(0.2, 2)))
        # t,T con t<=c_l<=c_r<T<=c_{r+1}<=c_m, a veces en bordes
        l = random.randint(1, mgr - 1)
        r = random.randint(l, mgr - 1)
        t = cg[l] if random.random() < 0.2 else cg[l - 1] + (cg[l] - cg[l - 1]) * mp.mpf(random.uniform(0.01, 0.99))
        T = cg[r + 1] if random.random() < 0.2 else cg[r] + (cg[r + 1] - cg[r]) * mp.mpf(random.uniform(0.01, 0.99))
        if t == cg[l] and r == l:
            continue  # ventana en un solo grupo: g constante (ver A)
        nwin += 1
        scale = cg[-1]
        ths = [scale * mp.mpf(10) ** (k / 4) for k in range(-12, 13)]
        prev = None
        for th in ths:
            # precision suficiente para que 1 - e^{-c/theta} no cancele
            with mp.workdps(40 + int(cg[-1] / th / 2.3)):
                gd = g_ogive_direct(cg, F, th, t, T)
                gp = g_paper(cg, F, th, t, T, l, r)
            maxdiff = max(maxdiff, abs(gd - gp))
            if prev is not None:
                if not gd > prev:
                    nviol += 1
                else:
                    min_rel_step = min(min_rel_step, (gd - prev) / (T - t))
            prev = gd
    print("  ventanas al azar con >= 2 trozos:", nwin, " violaciones de crecimiento estricto:", nviol)
    print("  max |g_ojiva_integrada - g_formula_paper| =", mp.nstr(maxdiff, 3))
    print("  menor incremento relativo observado entre thetas consecutivos:", mp.nstr(min_rel_step, 3))


# ----------------------------------------------------------------------------
# E. Limites
# ----------------------------------------------------------------------------
def check_limits():
    print("== E. Limites ==")
    cl1, cl, cr, cr1, t, T = sp.symbols("c_lm1 c_l c_r c_rp1 t T", real=True)
    A1 = (cl - t) / (cl - cl1); B1 = (t - cl1) / (cl - cl1)
    A2 = (cr1 - T) / (cr1 - cr); B2 = (T - cr) / (cr1 - cr)
    ul = (cl ** 2 - t ** 2) / (2 * (cl - cl1)); zr = (T ** 2 - cr ** 2) / (2 * (cr1 - cr))
    # suma telescopica de v_i (c_{i-1} - c_i) = -(c_r^2 - c_l^2)/2
    num = ul * (cl1 - cl) - (cr ** 2 - cl ** 2) / 2 + zr * (cr - cr1)
    den = A1 * cl1 + B1 * cl - A2 * cr - B2 * cr1
    print("  L_inf del paper simplificado:", sp.factor(sp.simplify(num / den)))
    print("  u_l/A_1 =", sp.factor(sp.simplify(ul / A1)), " (0/0 si t = c_l)")
    F = cdf_family("exp")
    cg = [mp.mpf(x) for x in [0, 1, 2, 3, 5, 8]]
    for (t, T) in [(mp.mpf(2), mp.mpf(4)), (mp.mpf(2), mp.mpf("2.5")), (mp.mpf("1.5"), mp.mpf(4))]:
        l, r = locate(cg, t, T)
        with mp.workdps(80):  # evita la cancelacion en 1 - e^{-x/theta}
            g0 = g_paper(cg, F, mp.mpf("0.02"), t, T, l, r)
        ginf = g_paper(cg, F, mp.mpf(10) ** 8, t, T, l, r)
        print("  t=%s T=%s (l=%d r=%d): g(0.02)=%s  g(1e8)=%s  (t+T)/2=%s" % (
            t, T, l, r, mp.nstr(g0, 8), mp.nstr(ginf, 8), (t + T) / 2))


# ----------------------------------------------------------------------------
# F. Lognormal
# ----------------------------------------------------------------------------
def check_lognormal():
    print("== F. Lognormal(0, sigma=theta), grupos (0,1,2,4), ventana [0.5, 3.5] ==")
    F = cdf_family("lognormal_sigma")
    cg = [mp.mpf(x) for x in [0, 1, 2, 4]]
    for s in ["0.1", "0.5", "1", "2", "4", "8"]:
        print("  sigma=%s  g=%s" % (s, mp.nstr(g_ogive_direct(cg, F, mp.mpf(s), mp.mpf("0.5"), mp.mpf("3.5")), 8)))


# ----------------------------------------------------------------------------
# G. Ultimo grupo abierto (fuera del paper: alli T <= c_m)
# ----------------------------------------------------------------------------
def check_open_last_group():
    print("== G. T > c_m (ultimo grupo abierto, F_G = F alli; fuera del paper) ==")
    F = cdf_family("exp")
    nviol = 0
    nwin = 0
    for _ in range(60):
        mgr = random.randint(1, 4)
        cg = [mp.mpf(0)]
        for _ in range(mgr):
            cg.append(cg[-1] + mp.mpf(random.uniform(0.3, 3)))
        l = random.randint(1, mgr)
        t = cg[l - 1] + (cg[l] - cg[l - 1]) * mp.mpf(random.uniform(0.01, 1))
        T = cg[-1] + mp.mpf(random.uniform(0.1, 10))
        nwin += 1
        prev = None
        for k in range(-8, 9):
            th = cg[-1] * mp.mpf(10) ** (k / 4)
            with mp.workdps(40 + int(T / th / 2.3)):
                gd = g_ogive_direct(cg, F, th, t, T, fdens=lambda x, s: mp.e ** (-x / s) / s)
            if prev is not None and not gd > prev:
                nviol += 1
            prev = gd
    print("  ventanas:", nwin, " violaciones:", nviol)


if __name__ == "__main__":
    check_lemma1()
    check_lemma3()
    check_lemma2()
    check_limits()
    check_lognormal()
    check_numerics()
    check_open_last_group()
