"""exp05 — Verificación numérica, paso por paso, de TEOREMA.md.

(1) Lema 0: c*Gamma_g(c) >= 1 (sup en grilla) para varias g.
(2) Lema 2(i): Gamma_g(c) = c^{theta0} para B cóncava (Gamma, Weibull, Lomax, Gamma generalizada);
    = infinito (crece sin cota en la grilla) para lognormal y Gamma inversa.
(3) Paso 2: T(r2) >= T(r1) para todo y  <=>  q(r2)/q(r1) >= c Gamma_g(c)  (en grilla).
(4) Paso 5: fórmula de P(S>0|h) con previa de dos puntos, simbólica (sympy).
(5) Corolario 2: identidad q_n = (1-1/(n+1)) a + (1/(n+1)) (a+b); binomial q_n = (m-n)/(n+1) * p/(1-p) (sympy).
(6) Corolario 4: a + b/(n+1) = (1-2/(n+1)) a + 2/(n+1) (a + b/2) (sympy).
(7) Proposición 4: previa Gamma, (i) BN media r con kappa = 1, 2;  (ii) Poisson(r) con kappa = 1.5:
    para y chico se viola el orden en x = 0 (mpmath), con h vacía y con h con un siniestro.
(8) Tabla BN de media lam r: umbral sup R = (1-kappa) rho/(kappa lam).
"""
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.special import gammaln

xs = np.exp(np.linspace(-40, 8, 20001))
G = {
    "gamma0.5": (lambda x: -0.5 * np.log(x) - x, -0.5),
    "gamma2": (lambda x: np.log(x) - x, 1.0),
    "weibull0.7": (lambda x: -0.3 * np.log(x) - x ** 0.7, -0.3),
    "weibull3": (lambda x: 2 * np.log(x) - x ** 3, 2.0),
    "lomax2": (lambda x: -3 * np.log1p(x), 0.0),
    "gengamma(2,0.5)": (lambda x: (2 * 0.5 - 1) * np.log(x) - x ** 0.5, 0.0),
    "lognormal": (lambda x: -np.log(x) - np.log(x) ** 2 / 2, np.inf),
    "invgamma2": (lambda x: -3 * np.log(x) - 1 / x, np.inf),
}
print("(1)-(2) Gamma_g(c) en grilla vs c^theta0")
ok = True
for name, (lg, th0) in G.items():
    for c in [1.1, 2.0, 5.0]:
        sup = np.max(lg(c * xs) - lg(xs))
        pred = th0 * np.log(c)
        # para theta0 = inf: el sup debe crecer sin cota al extender la grilla hacia 0
        sup_corta = np.max(lg(c * xs[xs > np.exp(-20)]) - lg(xs[xs > np.exp(-20)]))
        good = (np.isinf(th0) and sup > sup_corta + 1) or abs(sup - pred) < 1e-3
        ok &= good and (np.log(c) + sup >= -1e-12)
        print(f"  {name:16s} c={c}: log sup={sup:.5f}  pred={pred:.5f}  {'OK' if good else 'FALLA'}")
print("  (1)-(2):", "OK" if ok else "FALLA")

print("(3) Paso 2 en grilla: Gamma(kappa=0.5), Poisson con lam(r) = r^beta")
lg, th0 = G["gamma0.5"]
bad = 0
for beta in [0.3, 0.5, 0.7, 1.0]:
    for r1, r2 in [(0.5, 1.0), (1.0, 3.0), (0.2, 0.25)]:
        c = r2 / r1
        q = lambda r: r ** beta / 2  # q_1 de Poisson
        lhs = np.log(q(r2) / q(r1)) >= np.log(c) + th0 * np.log(c) - 1e-12
        ys = np.exp(np.linspace(-30, 5, 4001))
        T = lambda r: np.log(q(r)) - np.log(r) + lg(ys / r)
        rhs = np.all(T(r2) - T(r1) >= -1e-9)
        bad += lhs != rhs
print("  discrepancias:", bad)

print("(4) Paso 5 simbólico")
w, a1, a2 = sp.symbols("w p01 p02", positive=True)
expr = (1 - w) * (1 - a1) + w * (1 - a2)
print("  P(S>0|h) - [1-p01 + w (p01-p02)] =", sp.simplify(expr - (1 - a1 + w * (a1 - a2))))

print("(5)-(6) identidades de los corolarios")
a, b, n, m, p = sp.symbols("a b n m p")
print("  ", sp.simplify(a + b / (n + 1) - ((1 - 1 / (n + 1)) * a + (a + b) / (n + 1))))
abin, bbin = -p / (1 - p), (m + 1) * p / (1 - p)
print("  ", sp.simplify(abin + bbin / (n + 1) - (m - n) / (n + 1) * p / (1 - p)))
print("  ", sp.simplify(a + b / (n + 1) - ((1 - 2 / (n + 1)) * a + 2 / (n + 1) * (a + b / 2))))

print("(7) Proposición 4 con previa Gamma(alpha=2, escala 1/2)")
mp.mp.dps = 30
def prop4(freq, kappa, n0, s0, y):
    pri = lambda r: r * mp.e ** (-2 * r)
    p0, q = freq
    L0 = lambda r: p0(r) * (q(r) * r ** (-kappa)) ** n0 * mp.e ** (-s0 / r) if n0 else p0(r)
    T = lambda r: q(r) * r ** (-kappa) * mp.e ** (-y / r)
    I = lambda f: mp.quad(f, [0, 0.5, 2, 10, mp.inf])
    Ph = I(lambda r: pri(r) * L0(r) * p0(r)) / I(lambda r: pri(r) * L0(r))
    Pp = I(lambda r: pri(r) * L0(r) * T(r) * p0(r)) / I(lambda r: pri(r) * L0(r) * T(r))
    return Pp - Ph   # > 0  <=>  P(S>0) baja  <=> violación
nb = (lambda r: 1 / (1 + r), lambda r: r / (1 + r))          # BN rho=1 media r (q_0 = a)
po = (lambda r: mp.e ** (-r), lambda r: r)                    # Poisson(r), q_0 = r
for (nombre, fr, kap) in [("BN media r", nb, 1), ("BN media r", nb, 2), ("Poisson r", po, 1.5)]:
    for (n0, s0) in [(0, 0), (1, 1)]:
        for y in [1e-3, 1e-5]:
            d = prop4(fr, kap, n0, s0, y)
            print(f"  {nombre} kappa={kap} n0={n0} y={y}: P0(h+)-P0(h) = {mp.nstr(d, 6)}  {'VIOLA' if d > 0 else 'no viola'}")
print("   control Poisson r con kappa=1 (debe dar no viola):",
      mp.nstr(prop4(po, 1, 0, 0, 1e-3), 6))

print("(8) BN media lam r, a/r^kappa no decreciente en (0, R] <=> R <= (1-kappa) rho/(kappa lam)")
for kappa, rho, lam in [(0.5, 2, 1), (0.25, 1, 3)]:
    Rst = (1 - kappa) * rho / (kappa * lam)
    rr = np.linspace(1e-3, 2 * Rst, 100001)
    phi = lam * rr ** (1 - kappa) / (rho + lam * rr)
    imax = rr[np.argmax(phi)]
    print(f"  kappa={kappa} rho={rho} lam={lam}: umbral teórico {Rst:.4f}, máximo numérico en {imax:.4f}")
