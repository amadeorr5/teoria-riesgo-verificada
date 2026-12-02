"""exp02 — n = 2, theta = (t, 1-t): primer m que falla, exacto, para t cerca de 1/2 y en general.
Busca una fórmula cerrada para el umbral testigo."""
from fractions import Fraction as F
from sp import cola, primer_m_falla
import math

print("t = 1/2 - eps")
for k in range(3, 19):
    for c in [1, 3, 5, 7]:
        eps = F(c, 2 ** k)
        if eps >= F(1, 2) or c >= 2 ** (k - 2): continue
        t = F(1, 2) - eps
        m = primer_m_falla((1 - t, t), 40)
        print(f"  eps={eps} ~2^{math.log2(eps):.3f}  primer m={m}  log2(1/eps)={math.log2(1/eps):.3f}")


# --- Verificación de la fórmula exacta (Teorema 2 de TEOREMA.md) ---
# Para 0 < eps < 1/4, theta = (1/2+eps, 1/2-eps):
#   P(S >= 2^{m+1}) = 2^{-m} - 2^{-m-2} P(X < c_m),  c_m = eps 2^{m+3}/(1+2 eps),
#   P(X < c) = 1 - 2^{-(#{j>=1 : 2^j < c})}.
#   Primer m que falla: m* = min{m >= 1 : 2^{m+2} > 2 + 1/eps}.
def P_menor_X(c):
    k = 0
    while 2 ** (k + 1) < c:
        k += 1
    return 1 - F(1, 2 ** k)

def m_estrella(eps):
    m = 1
    while not (2 ** (m + 2) > 2 + 1 / eps):
        m += 1
    return m

import random
random.seed(2)
malos = 0; n = 0
eps_list = [F(c, 2 ** k) for k in range(3, 14) for c in range(1, 2 ** (k - 2), 2)][:400]
eps_list += [F(random.randint(1, 999), 4000) for _ in range(60)]
for eps in eps_list:
    if not (0 < eps < F(1, 4)): continue
    th = (F(1, 2) + eps, F(1, 2) - eps)
    for m in range(1, 13):
        n += 1
        formula = F(1, 2 ** m) - F(1, 2 ** (m + 2)) * P_menor_X(eps * 2 ** (m + 3) / (1 + 2 * eps))
        if cola(th, m) != formula:
            malos += 1; print("FORMULA FALLA", eps, m)
    pm = primer_m_falla(th, 40)
    if pm != m_estrella(eps):
        malos += 1; print("UMBRAL FALLA", eps, pm, m_estrella(eps))
print(f"fórmula exacta y umbral: {n} comparaciones, {malos} discrepancias")

# t <= 1/4: falla en m = 1
malos = 0
for t in [F(k, 256) for k in range(1, 65)] + [F(1, 7), F(2, 9), F(1, 100)]:
    if cola((1 - t, t), 1) >= F(1, 2): malos += 1; print("t<=1/4 no falla en m=1:", t)
print("t <= 1/4 falla en m = 1: discrepancias", malos)
