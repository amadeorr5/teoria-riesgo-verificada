"""Revisión independiente del proyecto 11 (Liang–Xia–Zou, IME 119, 2024). No reutiliza código del autor.

Uso:  python revision.py [carpeta_fuente_arxiv]
  (la carpeta es la del tar de arXiv:2405.06235, con Fig/f_lambda_1.pdf y Fig/f_lambda_2.pdf;
   si no se da, se omite R5)

R1. Desde (3.2)-(3.3) y (3.7): integrando de f_i en el equilibrio, contra el (4.1) impreso.
R2. Mejor respuesta: punto crítico de la tasa en t, contra (3.5); tasa - m como cuadrado; unicidad.
R3. Monotonías de phi y de m (numeradores con coeficientes positivos), recalculadas.
R4. Numérica: equilibrios al azar; f_i* por minimización directa (sin usar phi) contra la forma
    cerrada; signo de los incrementos en lambda_1 y lambda_2; violaciones con (4.1) impresa.
R5. Las figuras 12-13 del paper (curvas extraídas del PDF vectorial) contra (4.2) impresa y
    contra la fórmula corregida, con delta0 = 5.
"""
import re
import sys
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar

a, d, k, t, x, s = sp.symbols("delta0 delta_i k t x s", positive=True)  # t = theta_i, x = theta_j


def P(*z):
    print(*z, flush=True)


# ---------------------------------------------------------------- R1
def r1():
    P("== R1. Integrando de f_i en el equilibrio ==")
    D = a * t + a * x + 2 * t * x
    pi = a * x / D          # (3.2)-(3.3): p_i = delta0 theta_j / D
    pj = a * t / D
    # (3.7) sin sigma^2: -d (theta_i p_i^2 - k theta_j p_j^2) + 1/2 d^2 (p_i - k p_j)^2
    rate = -d * (t * pi**2 - k * x * pj**2) + sp.Rational(1, 2) * d**2 * (pi - k * pj) ** 2
    corr = d * a**2 * (x - k * t) / D**2 * (-t * x + sp.Rational(1, 2) * d * (x - k * t))
    printed = a * d * (x - k * t) / D**2 * (-a * t * x + sp.Rational(1, 2) * d * (x - k * t))
    P("  tasa - corregida      =", sp.simplify(rate - corr))
    P("  tasa - (4.1) impresa  =", sp.factor(sp.simplify(rate - printed)))
    # chequeo de la mejor respuesta del asegurador (3.2)-(3.3): FOC de min th1 p1^2 + th2 p2^2 + a/2 (1-p1-p2)^2
    p1, p2, th1, th2 = sp.symbols("p1 p2 th1 th2", positive=True)
    obj = th1 * p1**2 + th2 * p2**2 + a / 2 * (1 - p1 - p2) ** 2
    sol = sp.solve([sp.diff(obj, p1), sp.diff(obj, p2)], [p1, p2], dict=True)[0]
    P("  asegurador: p1 =", sp.factor(sol[p1]), "| p2 =", sp.factor(sol[p2]))
    return rate


# ---------------------------------------------------------------- R2
def r2(rate):
    P("\n== R2. Mejor respuesta y forma cerrada ==")
    Nu = (a + 2 * d) * x**2 + (1 + k) * a * d * x
    De = 2 * x**2 + ((1 + 2 * k) * a + 2 * k * d) * x + k * (1 + k) * a * d
    num = sp.factor(sp.numer(sp.together(sp.diff(rate, t))))
    P("  numerador de d(tasa)/dt factorizado:", num)
    P("  ¿(t De - Nu) divide al numerador?:", sp.simplify(sp.rem(sp.Poly(num, t), sp.Poly(t * De - Nu, t)).as_expr()) == 0)
    B = a * (1 + k) + 2 * x
    C = a * d * (1 + k) + 2 * (a + d) * x
    m = -a**2 * d * x**2 / (2 * B * C)
    D = a * t + a * x + 2 * t * x
    sq = a**2 * d * (t * De - Nu) ** 2 / (2 * B * D**2 * C)
    P("  tasa - m - cuadrado =", sp.simplify(rate - m - sq))
    P("  tasa(phi) - m =", sp.simplify(rate.subs(t, Nu / De) - m))
    # comportamiento en los bordes: t -> 0+ y t -> oo (el ínfimo sobre (0,oo) no se escapa al borde)
    P("  tasa(0+) =", sp.factor(sp.limit(rate, t, 0, "+")), "| tasa(oo) =", sp.factor(sp.limit(rate, t, sp.oo)))
    return Nu, De, m


# ---------------------------------------------------------------- R3
def allpos(expr, vars_):
    pol = sp.Poly(sp.expand(expr), *vars_)
    return all(c > 0 for c in pol.coeffs()), len(pol.coeffs())


def r3(Nu, De, m):
    P("\n== R3. Monotonías (numeradores con todos los coeficientes > 0) ==")
    h = sp.symbols("h", positive=True)
    phi = Nu / De
    V = (a, d, k, x, h)
    chk = {
        "phi(x+h) - phi(x)": phi.subs(x, x + h) - phi,
        "phi(k) - phi(k+h)": phi - phi.subs(k, k + h),
        "phi(x)/x - phi(x+h)/(x+h)": phi / x - phi.subs(x, x + h) / (x + h),
        "m(k+h) - m(k)": m.subs(k, k + h) - m,
        "m(x) - m(x+h)": m - m.subs(x, x + h),
    }
    for nm, e in chk.items():
        n, dd = sp.fraction(sp.factor(sp.together(e)))
        okn, cn = allpos(n, V)
        okd, cd = allpos(dd, V)
        if not okd:  # el denominador puede tener signo global
            okd2, _ = allpos(-dd, V)
            okn2, _ = allpos(-n, V)
            okn, okd = okn2, okd2
        P(f"  {nm}: numerador todo positivo {okn} ({cn} términos), denominador todo positivo {okd}")


# ---------------------------------------------------------------- R4
def phi_num(dlt0, di, kk, xx):
    return ((dlt0 + 2 * di) * xx**2 + (1 + kk) * dlt0 * di * xx) / (
        2 * xx**2 + ((1 + 2 * kk) * dlt0 + 2 * kk * di) * xx + kk * (1 + kk) * dlt0 * di)


def rate_num(dlt0, di, kk, tt, xx):
    D = dlt0 * tt + dlt0 * xx + 2 * tt * xx
    pi, pj = dlt0 * xx / D, dlt0 * tt / D
    return -di * (tt * pi**2 - kk * xx * pj**2) + 0.5 * di**2 * (pi - kk * pj) ** 2


def equilibrium(d0, d1, d2, l1, l2):
    """theta1 = phi1(theta2; lambda2), theta2 = phi2(theta1; lambda1) (convención del paper: k = lambda_j)."""
    g = lambda t1: phi_num(d0, d1, l2, phi_num(d0, d2, l1, t1)) - t1
    hi = 1.0
    while g(hi) > 0:
        hi *= 2
    lo = hi
    while g(lo) <= 0 and lo > 1e-300:
        lo /= 2
    t1 = brentq(g, lo, hi, xtol=1e-15, rtol=1e-14)
    return t1, phi_num(d0, d2, l1, t1)


def fstar(d0, d1, d2, l1, l2, how):
    t1, t2 = equilibrium(d0, d1, d2, l1, l2)
    out = []
    for (di, ti, tj, kk) in ((d1, t1, t2, l2), (d2, t2, t1, l1)):
        D = d0 * ti + d0 * tj + 2 * ti * tj
        if how == "corr":
            out.append(di * d0**2 * (tj - kk * ti) / D**2 * (-ti * tj + 0.5 * di * (tj - kk * ti)))
        elif how == "impresa":
            out.append(d0 * di * (tj - kk * ti) / D**2 * (-d0 * ti * tj + 0.5 * di * (tj - kk * ti)))
        elif how == "directa":  # mínimo numérico de la tasa sobre t > 0, sin usar phi
            r = minimize_scalar(lambda u: rate_num(d0, di, kk, np.exp(u), tj), bounds=(-30, 30),
                                method="bounded", options={"xatol": 1e-12})
            out.append(r.fun)
    return out


def r4():
    P("\n== R4. Numérica ==")
    rng = np.random.default_rng(20261202)
    # (i) forma cerrada vs minimización directa
    err = 0.0
    for _ in range(300):
        d0, d1, d2 = rng.uniform(0.1, 10, 3)
        l1 = rng.uniform(0.01, 2); l2 = rng.uniform(0.01, 0.999 / l1)
        fc, fd = fstar(d0, d1, d2, l1, l2, "corr"), fstar(d0, d1, d2, l1, l2, "directa")
        t1, t2 = equilibrium(d0, d1, d2, l1, l2)
        B = lambda kk, xx: d0 * (1 + kk) + 2 * xx
        C = lambda di, kk, xx: d0 * di * (1 + kk) + 2 * (d0 + di) * xx
        mcl = [-d0**2 * d1 * t2**2 / (2 * B(l2, t2) * C(d1, l2, t2)), -d0**2 * d2 * t1**2 / (2 * B(l1, t1) * C(d2, l1, t1))]
        err = max(err, max(abs(fc[i] - fd[i]) / abs(fc[i]) for i in (0, 1)),
                  max(abs(fc[i] - mcl[i]) / abs(fc[i]) for i in (0, 1)))
    P(f"  300 equilibrios: máx. error relativo entre (3.7) en el equilibrio, mínimo directo y m cerrado = {err:.2e}")
    # (ii) monotonía en lambda_1 y lambda_2
    cnt = {"corr": 0, "impresa": 0}; tot = 0
    worst = None
    for _ in range(4000):
        d0, d1, d2 = rng.uniform(0.05, 20, 3)
        l1 = rng.uniform(0.005, 3); l2 = rng.uniform(0.005, 0.995 / l1)
        which = rng.integers(0, 2)
        eps = 1e-4 * (l1 if which == 0 else l2)
        L1, L2 = (l1 + eps, l2) if which == 0 else (l1, l2 + eps)
        if L1 * L2 >= 1:
            continue
        tot += 1
        for how in cnt:
            f0, f1 = fstar(d0, d1, d2, l1, l2, how), fstar(d0, d1, d2, L1, L2, how)
            if not (f1[0] > f0[0] and f1[1] > f0[1]):
                cnt[how] += 1
                if how == "corr":
                    worst = (d0, d1, d2, l1, l2, which)
    P(f"  {tot} perturbaciones al azar: fallas de 'f1*, f2* suben' con la fórmula corregida {cnt['corr']}, "
      f"con (4.1) impresa {cnt['impresa']}" + (f"; ejemplo {worst}" if worst else ""))
    # (iii) cerca del borde lambda1 lambda2 -> 1 y con delta0 = 1 (donde ambas coinciden)
    bad = 0
    for l1 in np.linspace(0.05, 3, 40):
        for frac in (0.9, 0.99, 0.999):
            l2 = frac / l1
            f0 = fstar(5, 4, 6, l1, l2 * 0.999, "corr"); f1 = fstar(5, 4, 6, l1, l2, "corr")
            bad += not (f1[0] > f0[0] and f1[1] > f0[1])
    P(f"  cerca del borde lambda1*lambda2 -> 1 (delta = 5,4,6): fallas {bad} de 120")
    P("  delta0 = 1: corregida - impresa =",
      max(abs(u - v) for u, v in zip(fstar(1, 4, 6, .3, .7, "corr"), fstar(1, 4, 6, .3, .7, "impresa"))))


# ---------------------------------------------------------------- R5
def extract_curves(pdf):
    import pypdf
    c = pypdf.PdfReader(pdf).pages[0].get_contents().get_data().decode("latin1")
    # ejes: marcas de x (vertical cortas en y=36) y de y (horizontales en x=54) con sus etiquetas
    paths = re.findall(r"((?:[-\d.]+ [-\d.]+ [ml]\n)+)\s*S", c)
    curves = [np.array([[float(u), float(v)] for u, v, _ in re.findall(r"([-\d.]+) ([-\d.]+) ([ml])", pth)])
              for pth in paths]
    curves = [cv for cv in curves if len(cv) > 20]
    xt = [float(z) for z in re.findall(r"([\d.]+) 36 m\n[\d.]+ 32.5 l", c)]
    yt = [float(z) for z in re.findall(r"54 ([\d.]+) m\n50.5 [\d.]+ l", c)]
    return curves, xt, yt


def r5(src):
    P("\n== R5. Figuras 12-13 (delta = 5, 4, 6; lambda = 0.3, 0.7) ==")
    import os
    for fig, var in (("f_lambda_1.pdf", 1), ("f_lambda_2.pdf", 2)):
        pdf = os.path.join(src, "Fig", fig)
        curves, xt, yt = extract_curves(pdf)
        # x: ticks 0.0..1.0; y: ticks de la leyenda de texto (los leemos de pdftotext a mano: ver abajo)
        x0, x1 = xt[0], xt[-1]
        # etiquetas y: -0.225,-0.200,... en fig 1 (paso 0.025); -0.26..-0.10 en fig 2 (paso 0.02)
        ylab0, ystep = (-0.225, 0.025) if var == 1 else (-0.26, 0.02)
        Y = lambda py: ylab0 + (py - yt[0]) / (yt[1] - yt[0]) * ystep
        X = lambda px: (px - x0) / (x1 - x0)
        P(f"  {fig}: {len(curves)} curvas largas extraídas")
        for ci, cv in enumerate(curves[:2]):
            lam = X(cv[:, 0]); val = Y(cv[:, 1])
            res = {}
            for how in ("impresa", "corr"):
                pred = []
                for L in lam:
                    l1, l2 = (L, 0.7) if var == 1 else (0.3, L)
                    f = fstar(5.0, 4.0, 6.0, l1, l2, how)
                    # Hallazgo: la figura grafica (4.1)/(sigma^2 delta0 (T-t)), no (4.2) (que además divide
                    # por delta_i). Se compara con esa normalización para las dos fórmulas.
                    pred.append(f[ci] / 5.0)
                pred = np.array(pred)
                res[how] = np.max(np.abs(pred - val))
            corr_curve = np.array([fstar(5.0, 4.0, 6.0, *((L, 0.7) if var == 1 else (0.3, L)), "corr")[ci] for L in lam])
            P(f"    corregida a lo largo de la curva: de {corr_curve[0]/5:.4f} a {corr_curve[-1]/5:.4f}, creciente: "
              f"{bool(np.all(np.diff(corr_curve) > 0))}")
            P(f"    curva f{ci+1}*: lambda en [{lam.min():.3f}, {lam.max():.3f}], f en [{val.min():.4f}, {val.max():.4f}]; "
              f"máx |figura - (4.1) impresa/delta0| = {res['impresa']:.2e}; máx |figura - corregida/delta0| = {res['corr']:.2e}; "
              f"monótona creciente en la figura: {bool(np.all(np.diff(val) > -1e-9))}")


if __name__ == "__main__":
    rate = r1()
    Nu, De, m = r2(rate)
    r3(Nu, De, m)
    r4()
    if len(sys.argv) > 1:
        r5(sys.argv[1])
