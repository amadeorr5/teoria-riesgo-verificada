"""exp03 — Previa Gamma, BN de media lam*R, severidad Gamma(kappa<1): con historia base pesada.

h0 : t = 1, n0 siniestros de monto total s0.  h' : h0 + un siniestro de monto y.
Pregunta: con kappa < 1 (donde exp02 no encontró violación con h0 vacía),
¿aparece la violación si la historia base empuja la posterior hacia R grande?
D0 = P(S_2>0|h') - P(S_2>0|h0)  (negativo = violación).  Numérico (mpmath, 30 dígitos).
"""
import mpmath as mp
mp.mp.dps = 30

def run(alpha, rho, lam, kappa, n0, s0, y):
    pri = lambda r: r ** (alpha - 1) * mp.e ** (-alpha * r)
    p0 = lambda r: (rho / (rho + lam * r)) ** rho
    a = lambda r: lam * r / (rho + lam * r)
    # verosimilitud de h0 (constantes fuera): p_{n0}(r) * r^{-kappa n0} e^{-s0/r}
    L0 = lambda r: p0(r) * a(r) ** n0 * r ** (-kappa * n0) * mp.e ** (-s0 / r)
    tilt = lambda r: a(r) * r ** (-kappa) * mp.e ** (-y / r)
    I = lambda f: mp.quad(f, [0, 1, 10, 100, mp.inf])
    Z0 = I(lambda r: pri(r) * L0(r)); Z1 = I(lambda r: pri(r) * L0(r) * tilt(r))
    P0h = I(lambda r: pri(r) * L0(r) * p0(r)) / Z0
    P0p = I(lambda r: pri(r) * L0(r) * tilt(r) * p0(r)) / Z1
    ES = lambda r: lam * kappa * r * r
    Mh = I(lambda r: pri(r) * L0(r) * ES(r)) / Z0
    Mp = I(lambda r: pri(r) * L0(r) * tilt(r) * ES(r)) / Z1
    return P0h - P0p, Mp - Mh

if __name__ == "__main__":
    for kappa in [0.25, 0.5]:
        for (alpha, rho, lam) in [(1, 1, 1), (2, 2, 1), (1, 5, 1)]:
            for (n0, s0) in [(0, 0), (1, 5), (2, 20), (3, 60), (5, 200)]:
                for y in [1e-4, 0.01]:
                    d0, dm = run(alpha, rho, lam, kappa, n0, s0, y)
                    print(kappa, alpha, rho, lam, n0, s0, y, "|", mp.nstr(d0, 5), mp.nstr(dm, 5),
                          "VIOLA-ST" if d0 < 0 else "", "BAJA-PRIMA" if dm < 0 else "")
