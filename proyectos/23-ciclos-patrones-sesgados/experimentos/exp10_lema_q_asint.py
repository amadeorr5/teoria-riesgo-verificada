"""Lema Q asintotico (ver LEMA_Q.md).
(a) Validacion: P(V = v) = K zeta0^{v+1} + E_v, con K = F(beta0)^2 zeta0^{L-2} / (-D'(zeta0)),
    comparando con el valor exacto de exp07 (clases de L = 8, 10, 12).
(b) Cota del error relativo eps(L) = e * 6.56 / 0.0676 * L * phi(L)^2,
    phi(L) = ((L+1) L ln2 + 2) 2^{-L}, para L = 19..400 (debe ser < 0.2 y decreciente).
"""
import itertools, math
import numpy as np
from exp07_exacto import q_de_clase, bordes

for L in (8, 10, 12):
    Bs = set(bordes(s) for s in itertools.product((0, 1), repeat=L))
    peor = 0.0
    for B in Bs:
        try:
            PV = q_de_clase(L, B)
        except AssertionError:
            continue
        Ch = np.zeros(L + 1)
        for b in B:
            Ch[L - b] += 2.0 ** b            # coef de z^{L-b}
        D = np.zeros(L + 2); D[L] += 1
        D[:L + 1] += Ch; D[1:L + 2] -= Ch    # (1 - z) C
        Dp = np.polynomial.Polynomial(D)
        raices = Dp.roots()
        z0 = min((r for r in raices if abs(r.imag) < 1e-9 and r.real > 1), key=lambda r: r.real).real
        F = lambda x: x ** L / Dp(x)
        K = F(1 / z0) ** 2 * z0 ** (L - 2) / (-Dp.deriv()(z0))
        for v in range(L + 1):
            peor = max(peor, abs(float(PV(v)) / (K * z0 ** (v + 1)) - 1))
    print(f"L={L}: max |P(V=v) / (K zeta0^(v+1)) - 1| = {peor:.2e}")

ok = True; prev = None
for L in range(19, 401):
    phi = ((L + 1) * L * math.log(2) + 2) * 2.0 ** (-L)
    eps = math.e * 6.56 / 0.0676 * L * phi ** 2
    if L == 19:
        print(f"eps(19) = {eps:.3e}")
    if eps >= 0.2 or (prev is not None and eps > prev):
        ok = False
    prev = eps
print("eps(L) < 0.2 y decreciente en 19..400:", ok)
