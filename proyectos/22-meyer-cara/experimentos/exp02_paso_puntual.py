# exp02 (2026-12-03): Lema 3.2' (version puntual, sin intervalo) para PRUEBA_SUP.md.
# Paso local de tamano s construido por indiferencia de v en un punto x0:
#   pi*v(x0+s) + (1-pi)*v(x0-s) = v(x0)   (valido para toda u en U_v, Lema certainty de la fuente)
# Chequeo: CE_gamma de la forma {-s,+s} con prob pi es > 0 si gamma < R_v(x0) y s chico (submartingala),
# y la cadena uniforme alcanza P(b') >= p en finitos pasos.
import numpy as np
from scipy.integrate import quad

def logvp(x):  # R_v(x) = -sqrt(1+x^2): log v' = int_0^x sqrt(1+t^2)
    return 0.5 * (x * np.sqrt(1 + x * x) + np.arcsinh(x))
def dv(x0, h):  # v(x0+h) - v(x0), escalado por v'(x0)
    return quad(lambda t: np.exp(logvp(x0 + t) - logvp(x0)), 0.0, h, limit=200)[0]

x0 = 0.0; Rx0 = -1.0
for gam in [-1.2, -1.05, -1.01]:
    k = -gam
    for s in [0.2, 0.1, 0.05, 0.02]:
        up, dn = dv(x0, s), -dv(x0, -s)
        pi = dn / (up + dn)
        ce = np.log(pi * np.exp(k * s) + (1 - pi) * np.exp(-k * s)) / k
        print(f"gamma={gam:6.2f} s={s:5.2f} pi={pi:.6f} CE_gamma={ce: .3e}  aprox s^2(R-gamma)/2={s*s*(Rx0-gam)/2: .3e}")

# cadena uniforme: A = +-4 (p=1/2), gamma=-1.05, z = CE_gamma(A)+0.01, s=0.05
gam = -1.05; k = -gam; s = 0.05; d = 4.0
z = np.log(np.cosh(k * d)) / k + 0.01
up, dn = dv(x0, s), -dv(x0, -s); pi = dn / (up + dn)
lo = int(np.ceil((-d - z) / s)); hi = int(np.ceil((d - z) / s))   # a' >= a, b' >= b
M = hi - lo; L = np.zeros(M + 1); L[-lo] = 1.0; n = 0
while L[M] < 0.5 and n < 200000:
    Ln = np.zeros_like(L); Ln[0] += L[0]; Ln[M] += L[M]
    Ln[2:] += L[1:M] * pi; Ln[:M - 1] += L[1:M] * (1 - pi); L = Ln; n += 1
print(f"cadena: a'={z+lo*s:.4f} >= -4, b'={z+hi*s:.4f} >= 4, n={n}, P(b')={L[M]:.6f}")
