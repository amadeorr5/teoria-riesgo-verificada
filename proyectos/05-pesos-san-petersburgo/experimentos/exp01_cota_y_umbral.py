"""exp01 — Verificación exacta del Teorema 1 (⊆) y del umbral explícito.

Para cada theta (racional) se calcula, en fracciones exactas:
  d_i = 2^{-ceil(log2(1/theta_i))},  D = 1 - sum d_i,
  rho_i = theta_i 2^{ceil(log2(1/theta_i)) - 1},  eta = (1 - max rho_i)/(n-1),
  m0 = min{m >= 1 : 2^{-m} < 2 eta^2 D}   (umbral garantizado por la prueba),
y se verifica:
  (a) la cota  P(S >= 2^{m+1}) <= 2^{-m}(1-D) + 2^{-2m}/(2 eta^2)  para m = 1..M;
  (b) que en m0 efectivamente P(S >= 2^{m0+1}) < 2^{-m0}  (violación);
  (c) el primer m con violación (exacto) frente a m0;
  (d) los theta de Kraft no fallan para m <= M.
"""
import random
from fractions import Fraction as F
from sp import cola, es_kraft


def ceil_log2_inv(t):  # menor k con 2^{-k} <= t
    k = 0
    while F(1, 2 ** k) > t:
        k += 1
    return k


def params(theta):
    th = [t for t in theta if t > 0]
    n = len(th)
    d = [F(1, 2 ** ceil_log2_inv(t)) for t in th]
    D = 1 - sum(d)
    rho = [t * 2 ** (ceil_log2_inv(t) - 1) if t < 1 else F(1, 2) for t in th]
    eta = (1 - max(rho)) / (n - 1)
    m0 = None
    if D > 0:
        m = 1
        while not (F(1, 2 ** m) < 2 * eta ** 2 * D):
            m += 1
        m0 = m
    return D, eta, m0


random.seed(5)
casos = []
for q in [3, 4, 5, 6]:
    for k in range(1, 2 ** (q - 1) + 1):
        casos.append((F(k, 2 ** q), 1 - F(k, 2 ** q)))
for _ in range(25):
    a, b = random.randint(1, 30), random.randint(1, 30)
    casos.append((F(a, a + b), F(b, a + b)))
casos += [(F(1, 2), F(1, 4), F(1, 4)), (F(1, 2), F(3, 10), F(1, 5)), (F(9, 20), F(3, 10), F(1, 4)),
          (F(3, 8), F(3, 8), F(1, 4)), (F(1, 3), F(1, 3), F(1, 3)), (F(1, 4),) * 4,
          (F(1, 2), F(1, 4), F(1, 8), F(1, 8)), (F(2, 5), F(1, 5), F(1, 5), F(1, 5)),
          (F(1, 2), F(31, 64), F(1, 64))]

errores = 0
print("theta | kraft | D | eta | m0 (garantizado) | primer m que falla (exacto)")
for th in casos:
    th = tuple(sorted(th, reverse=True))
    D, eta, m0 = params(th)
    kr = es_kraft(th)
    M = min(14, (m0 or 12) + 1) if len(th) <= 2 else min(10, (m0 or 9) + 1)
    primer = None
    for m in range(1, M + 1):
        c = cola(th, m)
        if D > 0:
            if not c <= F(1, 2 ** m) * (1 - D) + F(1, 2 ** (2 * m)) / (2 * eta ** 2):
                errores += 1; print("  COTA (a) VIOLADA", th, m)
        if c < F(1, 2 ** m) and primer is None:
            primer = m
    if kr and primer is not None:
        errores += 1; print("  KRAFT FALLA", th)
    if m0 is not None and m0 <= M and not (cola(th, m0) < F(1, 2 ** m0)):
        errores += 1; print("  m0 NO VIOLA", th)
    if not kr and m0 is not None and m0 > M:
        # chequeo (b) separado en m0 si es razonable (n=2)
        if len(th) == 2 and m0 <= 40:
            if not (cola(th, m0) < F(1, 2 ** m0)):
                errores += 1; print("  m0 NO VIOLA", th)
    print(f"{[str(t) for t in th]} | {kr} | {D} | {float(eta):.4g} | {m0} | {primer}")
print("ERRORES:", errores)
