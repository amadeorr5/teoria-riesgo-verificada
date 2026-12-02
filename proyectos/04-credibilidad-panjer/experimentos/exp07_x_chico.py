"""exp07 — Necesidad con x -> 0 cuando p_0 no separa (revisión G4/G5).

Lema 3 (TEOREMA.md): si p_0(r1) = p_0(r2) (incluido p_0 = 0, leyes truncadas) y
psi(r) = p_1(r) r^{-nu} cumple psi(r1) > psi(r2), entonces F_{r2}(x) < F_{r1}(x) para x chico, con
  [F_{r1}(x) - F_{r2}(x)] / x^nu  ->  (C/nu) mu^{-nu} [psi(r1) - psi(r2)].
Con eso, el Paso 5 vale igual: la previa de dos puntos y un siniestro chico rompen el orden en un x > 0.
Casos: (i) logarítmica con a = r/(1+r) (truncada, p_0 = 0); (ii) BN cero-truncada rho = 2, a = r/(1+r);
(iii) BN con p_0 = 1/2 constante: a = r/(1+r), rho = log 2 / log(1+r).  Severidad Gamma(kappa), escala r.
Numérico (doble precisión, scipy).
"""
import numpy as np
from scipy.special import gammainc, gammaln
NMAX = 400

def log_pmf(r):
    a = r / (1 + r); n = np.arange(1, NMAX + 1)
    p = a ** n / (n * -np.log(1 - a)); return np.concatenate([[0.0], p])
def zt_nb(r, rho=2.0):
    a = r / (1 + r); n = np.arange(0, NMAX + 1)
    lp = gammaln(n + rho) - gammaln(rho) - gammaln(n + 1) + rho * np.log(1 - a) + n * np.log(a)
    p = np.exp(lp); p[0] = 0; return p / p.sum()
def nb_p0_const(r):
    a = r / (1 + r); rho = np.log(2) / np.log(1 + r); n = np.arange(0, NMAX + 1)
    lp = gammaln(n + rho) - gammaln(rho) - gammaln(n + 1) + rho * np.log(1 - a) + n * np.log(a)
    return np.exp(lp)

def cdf(p, r, kappa, x):
    n = np.arange(1, len(p))
    return p[0] + np.sum(p[1:] * gammainc(n * kappa, x / r))

def loglik_tilt(p, r, kappa, n, y):
    # cociente p_{n+1}/p_n * densidad Gamma(kappa, r) en y
    return np.log(p[n + 1] / p[n]) - kappa * np.log(r) + (kappa - 1) * np.log(y) - y / r - gammaln(kappa)

for nombre, fam in [("logaritmica", log_pmf), ("BN cero-truncada", zt_nb), ("BN p0=1/2 const", nb_p0_const)]:
    for kappa in [0.5, 1.0]:
        r1, r2 = 1.0, 3.0
        p1, p2 = fam(r1), fam(r2)
        psi1, psi2 = p1[1] * r1 ** -kappa, p2[1] * r2 ** -kappa
        C = 1 / np.exp(gammaln(kappa))
        lims = []
        for x in [1e-2, 1e-3, 1e-4]:
            lims.append((cdf(p1, r1, kappa, x) - cdf(p2, r2, kappa, x)) / x ** kappa)
        pred = C / kappa * (psi1 - psi2)
        # testigo: historia h con n = 1 siniestro (monto 1); h' agrega y chico; previa 1/2-1/2
        n = 1
        L1 = np.log(p1[n]) - kappa*np.log(r1) - 1/r1; L2 = np.log(p2[n]) - kappa*np.log(r2) - 1/r2
        w = 1 / (1 + np.exp(L1 - L2))
        y = 1e-4
        L1p = L1 + loglik_tilt(p1, r1, kappa, n, y); L2p = L2 + loglik_tilt(p2, r2, kappa, n, y)
        wp = 1 / (1 + np.exp(L1p - L2p))
        x = 1e-3
        Fh = (1 - w) * cdf(p1, r1, kappa, x) + w * cdf(p2, r2, kappa, x)
        Fhp = (1 - wp) * cdf(p1, r1, kappa, x) + wp * cdf(p2, r2, kappa, x)
        print(f"{nombre:18s} kappa={kappa}: p0=({p1[0]:.3f},{p2[0]:.3f}) psi1>psi2: {psi1>psi2}; "
              f"(F1-F2)/x^nu = {[round(v,5) for v in lims]} pred {pred:.5f}; "
              f"w(h)={w:.4f} w(h')={wp:.4f}; P(S<=1e-3|h')-P(S<=1e-3|h) = {Fhp-Fh:.3e} {'VIOLA' if Fhp>Fh else ''}")
