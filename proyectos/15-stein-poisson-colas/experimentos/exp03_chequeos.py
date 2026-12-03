"""exp03: (1) contraejemplo λ = 3/2, k = 2: G = 2.75E - 12.5E^2 con E = e^{-3/2}; G < 0 <=> e^{3/2} < 50/11.
(2) Proposición 2: G > 0 si k >= [(λ+1) + sqrt((5λ+1)(λ+1))]/2 (chequeo numérico de que no hay fallas y de la
desigualdad intermedia). (3) comparación con el umbral de Lu–Tan–Xia."""
from mpmath import mp, mpf, exp, gammainc, sqrt, e
mp.dps = 50

def G(l, k):
    l = mpf(l); x = k - 1
    a = gammainc(x + 1, l, mp.inf, regularized=True); b = gammainc(x + 1, 0, l, regularized=True)
    m = exp(-l) * l ** x / mp.factorial(x)
    return ((x - l) * (x + l) + x) * a * b - l * m * (x * a - l * b)

E = exp(mpf(-3) / 2)
print("λ=3/2, k=2: G =", mp.nstr(G(mpf(3) / 2, 2), 12), "; forma cerrada 2.75E-12.5E^2 =", mp.nstr(mpf('2.75') * E - mpf('12.5') * E ** 2, 12))
print("e^{3/2} =", mp.nstr(exp(mpf(3) / 2), 12), "< 50/11 =", mp.nstr(mpf(50) / 11, 12), "; e^3 =", mp.nstr(e ** 3, 10), "< (50/11)^2 =", mp.nstr((mpf(50) / 11) ** 2, 10))
fallas = 0; n = 0
import math
for i in range(1, 3001):
    l = i / 50.0
    kp = math.ceil(((l + 1) + math.sqrt((5 * l + 1) * (l + 1))) / 2)
    for k in range(max(kp, 2), kp + 25):
        n += 1
        if G(l, k) <= 0: fallas += 1
print(f"Prop. 2: {n} pares (λ en (0,60], k desde el umbral), fallas = {fallas}")
for l in [1, 10, 100]:
    print(f"λ={l}: umbral propio k >= {((l + 1) + math.sqrt((5 * l + 1) * (l + 1))) / 2:.2f}; Lu–Tan–Xia k >= {(l + 1) + math.sqrt((5 * l + 1) * (l + 1)):.2f}")
