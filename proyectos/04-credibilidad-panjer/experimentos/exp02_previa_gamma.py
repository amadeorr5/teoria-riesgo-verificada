"""exp02 — Previa Gamma continua (el caso "estándar" del paper) con frecuencia BN de media lambda*R.

R ~ Gamma(alpha, escala 1/alpha); N|R ~ BN(rho, media lam*R); Y|R ~ Gamma(kappa, escala R).
Historia h: n_1 = 0.  Historia h': n_1 = 1 con monto y.
Se calcula con mpmath (cuadratura, 30 dígitos):
  D0(y)  = P(S_2 > 0 | h') - P(S_2 > 0 | h)    (negativo = violación del orden estocástico en x = 0)
  Dm(y)  = E[S_2 | h'] - E[S_2 | h]            (negativo = baja la prima neta)
Resultado numérico (no una prueba).
"""
import mpmath as mp

mp.mp.dps = 30


def run(alpha, rho, lam, kappa, y):
    prior = lambda r: r ** (alpha - 1) * mp.e ** (-alpha * r)
    p0 = lambda r: (rho / (rho + lam * r)) ** rho
    a = lambda r: lam * r / (rho + lam * r)
    # tilt por agregar un siniestro: p1/p0 = (a + b) = rho*a ; densidad Gamma(kappa, escala r) en y
    tilt = lambda r: rho * a(r) * r ** (-kappa) * y ** (kappa - 1) * mp.e ** (-y / r) / mp.gamma(kappa)
    ES = lambda r: lam * r * kappa * r
    I = lambda f: mp.quad(f, [0, 1, 10, mp.inf])
    Zh = I(lambda r: prior(r) * p0(r))
    Zp = I(lambda r: prior(r) * p0(r) * tilt(r))
    P0h = I(lambda r: prior(r) * p0(r) ** 2) / Zh
    P0p = I(lambda r: prior(r) * p0(r) ** 2 * tilt(r)) / Zp
    Mh = I(lambda r: prior(r) * p0(r) * ES(r)) / Zh
    Mp = I(lambda r: prior(r) * p0(r) * tilt(r) * ES(r)) / Zp
    return (P0h - P0p), (Mp - Mh)


if __name__ == "__main__":
    print("alpha rho lam kappa y | D0=P(S>0|h')-P(S>0|h) | Dm=E[S|h']-E[S|h]")
    for (alpha, rho, lam) in [(1, 1, 1), (2, 2, 1), (5, 1, 1), (1, 5, 1), (0.5, 1, 2)]:
        for kappa in [0.25, 0.5, 0.9, 1, 2]:
            for y in [1e-6, 0.01, 0.1, 0.5]:
                d0, dm = run(alpha, rho, lam, kappa, y)
                flag = ("VIOLA-ST " if d0 < 0 else "") + ("BAJA-PRIMA" if dm < 0 else "")
                print(f"{alpha} {rho} {lam} {kappa} {y} | {mp.nstr(d0, 6)} | {mp.nstr(dm, 6)} {flag}")
