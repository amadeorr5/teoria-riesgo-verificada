"""exp06 — Teorema 5 (falla con κ < 1 para previas con densidad): verificación numérica.

BN(rho) de media lam*r, severidad Gamma(kappa < 1, escala r), previa Gamma(alpha, escala 1/alpha).
r* = (1-kappa) rho/(kappa lam) es el pico de phi(r) = a(r)/r^kappa. Se elige r0 > r* y
    s(r0) = r0 [ (rho+1) lam r0/(rho+lam r0) - (1-kappa) ],
de modo que la verosimilitud de un período con UN siniestro de monto s tenga su máximo en r0.
h_T: T períodos idénticos (un siniestro de monto s en cada uno). h_T^+: además un siniestro de monto y
en el período T. Se reporta D_T = P(N_{T+1}=0 | h_T^+) - P(N_{T+1}=0 | h_T) (> 0 = violación)
y T * Cov_{Pi_T}(phi, p0) frente al límite phi'(r0) p0'(r0) / (-ell''(r0)).
Numérico (mpmath, 40 dígitos).
"""
import mpmath as mp
mp.mp.dps = 40


def caso(alpha, rho, lam, kappa, r0, Ts, y=mp.mpf("1e-8")):
    rst = (1 - kappa) * rho / (kappa * lam)
    s = r0 * ((rho + 1) * lam * r0 / (rho + lam * r0) - (1 - kappa))
    p0 = lambda r: (rho / (rho + lam * r)) ** rho
    a = lambda r: lam * r / (rho + lam * r)
    ell = lambda r: mp.log(p0(r) * a(r)) - kappa * mp.log(r) - s / r      # log-verosimilitud de un período
    phi = lambda r: a(r) * r ** (-kappa)
    pri = lambda r: r ** (alpha - 1) * mp.e ** (-alpha * r)
    d1 = mp.diff(ell, r0)
    d2 = mp.diff(ell, r0, 2)
    lim = mp.diff(phi, r0) * mp.diff(p0, r0) / (-d2)
    print(f"alpha={alpha} rho={rho} lam={lam} kappa={kappa}: r*={mp.nstr(rst,5)} r0={r0} s={mp.nstr(s,6)} "
          f"ell'(r0)={mp.nstr(d1,3)} limite T*Cov={mp.nstr(lim,6)}")
    for T in Ts:
        lmax = ell(r0)
        w = lambda r: pri(r) * mp.e ** (T * (ell(r) - lmax))
        pts = [0, r0 / 4, r0 / 2, r0 - r0 / mp.sqrt(T), r0, r0 + r0 / mp.sqrt(T), 2 * r0, 4 * r0, mp.inf]
        I = lambda f: mp.quad(f, pts)
        Z = I(w)
        E = lambda f: I(lambda r: w(r) * f(r)) / Z
        cov = E(lambda r: phi(r) * p0(r)) - E(phi) * E(p0)
        tilt = lambda r: phi(r) * mp.e ** (-y / r)
        D = I(lambda r: w(r) * tilt(r) * p0(r)) / I(lambda r: w(r) * tilt(r)) - E(p0)
        print(f"   T={T:5d}: T*Cov={mp.nstr(T*cov,6)}  D_T={mp.nstr(D,6)}  {'VIOLA' if D > 0 else 'no viola'}")


if __name__ == "__main__":
    caso(1, 5, 1, mp.mpf("0.25"), 20, [1, 5, 20, 100, 400])     # el caso que exp03 no rompió
    caso(1, 1, 1, mp.mpf("0.5"), 3, [1, 5, 20, 100])
    caso(2, 2, 1, mp.mpf("0.1"), 30, [1, 10, 50, 200])
